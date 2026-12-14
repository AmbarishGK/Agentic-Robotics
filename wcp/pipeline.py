"""The loop. Read this file first: it is short on purpose.

for each claim from the proposer:
    1. apply the edit to a COPY of the current policy
    2. run the verifier on the copy and on the current policy, same seeds
    3. ask the acceptance rule: keep or reject
    4. keep -> the copy becomes the current policy; reject -> drop the copy
    5. write one log line (claim, edit, numbers, decision)
then:
    6. validation on tasks the claims never saw; if worse than the start, revert all
    7. final checks run once (held-out tasks, a second simulator), start vs end

Optional "gate" in the config: held-out checks run INSIDE the loop, after the rule says
keep. The edit is kept only if no gate check gets clearly worse: worse by more than z
paired standard errors AND by more than "tolerance" (per metric). Without a tolerance,
a harmless change of 0.3 in a return of -171 counts as "worse" when the seeds agree.
Gate checks must be different from the final checks.
"""
import json
import os
import time

import numpy as np

from . import adapters, contexts, edits, proposers, rules, verifiers  # noqa: F401  (registers plug-ins)
from .registry import build


def _resolve(args, values):
    """Replace "$name" strings in claim args with ctx values."""
    if isinstance(args, dict):
        return {k: _resolve(v, values) for k, v in args.items()}
    if isinstance(args, list):
        return [_resolve(v, values) for v in args]
    if isinstance(args, str) and args.startswith("$"):
        key = args[1:]
        if key not in values:
            raise KeyError(f"claim refers to ${key}, but the context has: {sorted(values)}")
        return values[key]
    return args


def _mean(results):
    return {k: float(np.mean([r[k] for r in results])) for k in results[0]}


def _std(results):
    return {k: float(np.std([r[k] for r in results], ddof=1)) if len(results) > 1 else 0.0 for k in results[0]}


def _edit_size(current, cand, ctx, limits, n_states=200):
    """How big one edit is. rel_weight_change: change of the trained weights relative to their
    size (wrappers and added units not counted). rel_action_change: RMS change of the actions on
    states from ctx["sample_obs"], relative to the RMS action."""
    a, b = cand.params(), current.params()
    num = sum(float(np.sum((a[k] - b[k]) ** 2)) for k in b)
    den = sum(float(np.sum(b[k] ** 2)) for k in b)
    out = {"rel_weight_change": float(np.sqrt(num / max(den, 1e-12)))}
    if "max_rel_action_change" in limits and "sample_obs" in ctx:
        rng = np.random.default_rng(limits.get("seed", 0))
        X = [ctx["sample_obs"](rng) for _ in range(n_states)]
        da = np.array([cand.act(x) - current.act(x) for x in X])
        a0 = np.array([current.act(x) for x in X])
        out["rel_action_change"] = float(np.sqrt(np.mean(da**2) / max(np.mean(a0**2), 1e-12)))
    else:
        out["rel_action_change"] = 0.0
    return out


def run(config, out_dir, quiet=False):
    say = (lambda *a: None) if quiet else print
    os.makedirs(out_dir, exist_ok=True)
    log_path = os.path.join(out_dir, "log.jsonl")
    json.dump(config, open(os.path.join(out_dir, "config.json"), "w"), indent=2)
    log = open(log_path, "w")

    def write(rec):
        rec["time"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        log.write(json.dumps(rec, default=float) + "\n")
        log.flush()

    start = build("adapter", config["policy"])
    ctx = build("context", config.get("context", {"type": "none"})).as_dict()
    proposer = build("proposer", config["proposer"])
    tune = build("verifier", config["verifier"])
    rule = build("rule", config.get("rule", {"type": "paired_se"}))
    seed_base = config.get("seed_base", 0)
    seeds = list(range(seed_base, seed_base + config.get("seeds", 8)))
    max_kept = config.get("max_kept", None)
    limits = config.get("limits", {})  # optional caps on the size of one edit

    n_rollout_sets = [0]  # how many (policy, seed) evaluations the run paid for
    seen = {}  # verifier name -> seeds used BEFORE the final checks (for the leak check)

    def evaluate(verifier, policy, seed_list):
        n_rollout_sets[0] += len(seed_list)
        seen.setdefault(verifier.name, set()).update(int(x) for x in seed_list)
        return verifier.evaluate(policy, seed_list)

    direction = 1.0 if tune.metrics[tune.primary] == "max" else -1.0

    def score(policy, seed_list):  # for proposers that search: higher is better
        res = evaluate(tune, policy, seed_list)
        return direction * float(np.mean([r[tune.primary] for r in res]))

    gate_cfg = config.get("gate")
    gates = [build("verifier", g) for g in gate_cfg["checks"]] if gate_cfg else []
    if gate_cfg:
        gb = gate_cfg.get("seed_base", seed_base)  # give each gate check its own seed_offset
        gate_seeds = list(range(gb, gb + gate_cfg.get("seeds", len(seeds))))
        gate_rule = build("rule", {"type": "paired_se", "z": 0.0})

    current = start.clone()
    cur_res = evaluate(tune, current, seeds)
    say(f"start on {tune.name}: {_fmt(cur_res)}")
    write({"step": "start", "verifier": tune.name, "seeds": seeds, "mean": _mean(cur_res), "std": _std(cur_res)})

    history, kept = [], []
    state = {"policy": current, "history": history, "evaluate": score, "ctx": ctx}
    for claim in proposer.propose(state):
        args = _resolve(claim.get("args", {}), ctx.get("values", {}))
        try:
            cand, info = edits.apply(current, ctx, claim["op"], args)
        except Exception as e:  # a broken edit is logged and skipped, never crashes the run
            rec = {"step": "claim", "id": claim.get("id"), "claim": claim.get("claim"), "op": claim["op"],
                   "error": f"{type(e).__name__}: {e}", "kept": False}
            write(rec)
            history.append(rec)
            say(f"[{claim.get('id')}] edit failed: {rec['error']}")
            continue
        size = _edit_size(current, cand, ctx, limits) if limits else {}
        too_big = [k for k, cap in (("rel_weight_change", limits.get("max_rel_weight_change")),
                                     ("rel_action_change", limits.get("max_rel_action_change")))
                   if cap is not None and size[k] > cap]
        if too_big:  # rejected before any rollout, so a too-large edit costs nothing to test
            rec = {"step": "claim", "id": claim.get("id"), "claim": claim.get("claim"), "op": claim["op"],
                   "args": args, "edit_info": info, "edit_size": size, "kept": False,
                   "decision": {"why_rejected": f"edit too large: {too_big}"}}
            write(rec)
            history.append(rec)
            say(f"[{claim.get('id')}] REJECTED before testing: edit too large {size}")
            continue
        cand_res = evaluate(tune, cand, seeds)
        keep, det = rule.decide(cur_res, cand_res, tune, claim)
        if keep and gates:
            for g in gates:
                _, gd = gate_rule.decide(evaluate(g, current, gate_seeds), evaluate(g, cand, gate_seeds), g)
                det[f"gate {g.name}"] = {"gain": gd["gain"], "se": gd["se"]}
                # worse by more than the noise AND by more than the tolerance (a harm worth caring about)
                tol = gate_cfg.get("tolerance", {}).get(g.primary, 0.0)
                if gd["gain"] < -max(gate_cfg.get("z", 1.0) * gd["se"], tol):
                    keep = False
                    det["why_rejected"] = f"held-out gate {g.name} got worse ({gd['before']:.3f} -> {gd['after']:.3f})"
                    break
        rec = {"step": "claim", "id": claim.get("id"), "claim": claim.get("claim"), "op": claim["op"],
               "args": args, "edit_info": info, "before": _mean(cur_res), "after": _mean(cand_res),
               "after_std": _std(cand_res), "decision": det, "kept": bool(keep),
               "weights_changed_fraction": cand.changed_fraction(start),
               "wrapper_numbers": cand.n_wrapper_numbers()}
        write(rec)
        history.append(rec)
        verdict = "KEPT" if keep else f"REJECTED ({det.get('why_rejected') or 'rule said no'})"
        say(f"[{claim.get('id')}] {claim.get('claim', '')}\n    {_fmt(cur_res)}  ->  {_fmt(cand_res)}"
            f"   gain {det['gain']:+.4f} vs {det.get('z_needed', 0)}x SE {det['se']:.4f}  => {verdict}")
        if keep:
            current, cur_res = cand, cand_res
            state["policy"] = current
            kept.append(claim.get("id"))
            if max_kept is not None and len(kept) >= max_kept:
                break

    # validation: tasks the claims were not tuned on
    if "validation" in config:
        val = build("verifier", config["validation"])
        a, b = evaluate(val, start, seeds), evaluate(val, current, seeds)
        _, det = build("rule", {"type": "paired_se", "z": 0.0}).decide(a, b, val)
        ok = not kept or det["gain"] >= 0.0  # revert only if the edited policy is worse on average
        say(f"validation on {val.name}: start {_fmt(a)}  ->  end {_fmt(b)}  ({'ok' if ok else 'WORSE: reverting all edits'})")
        write({"step": "validation", "verifier": val.name, "start": _mean(a), "end": _mean(b), "ok": bool(ok)})
        if not ok:
            current, kept = start.clone(), []

    # final checks: run once, at the end
    finals = {}
    for spec in config.get("final_checks", []):
        v = build("verifier", spec)
        if v.name in seen:
            raise ValueError(f"final check {v.name} reuses a verifier and seed offset used while tuning")
        a, b = v.evaluate(start, seeds), v.evaluate(current, seeds)
        finals[v.name] = {"start": _mean(a), "start_std": _std(a), "end": _mean(b), "end_std": _std(b)}
        say(f"final {v.name}: start {_fmt(a)}  ->  end {_fmt(b)}")
    summary = {"step": "final", "kept": kept, "final_checks": finals,
               "weights_changed_fraction": current.changed_fraction(start),
               "wrapper_numbers": current.n_wrapper_numbers(), "trained_weights": start.n_params(),
               "rollout_sets_used": n_rollout_sets[0],
               "seeds_used_before_final": {k: sorted(v) for k, v in seen.items()},
               "final_check_seeds": seeds}
    write(summary)
    log.close()
    current.save(os.path.join(out_dir, "edited_policy" + config.get("save_ext", ".npz")))
    json.dump(summary, open(os.path.join(out_dir, "summary.json"), "w"), indent=2, default=float)
    say(f"kept {kept}; {100 * summary['weights_changed_fraction']:.2f}% of {summary['trained_weights']} trained "
        f"weights changed; {summary['wrapper_numbers']} numbers in added wrapper layers")
    say(f"log: {log_path}")
    return current, summary


def _fmt(results):
    m, s = _mean(results), _std(results)
    return ", ".join(f"{k} {m[k]:.3f}+-{s[k]:.3f}" for k in m)
