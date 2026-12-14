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

    current = start.clone()
    cur_res = tune.evaluate(current, seeds)
    say(f"start on {tune.name}: {_fmt(cur_res)}")
    write({"step": "start", "verifier": tune.name, "seeds": seeds, "mean": _mean(cur_res), "std": _std(cur_res)})

    history, kept = [], []
    for claim in proposer.propose({"policy": current, "history": history}):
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
        cand_res = tune.evaluate(cand, seeds)
        keep, det = rule.decide(cur_res, cand_res, tune, claim)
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
            kept.append(claim.get("id"))
            if max_kept is not None and len(kept) >= max_kept:
                break

    # validation: tasks the claims were not tuned on
    if "validation" in config:
        val = build("verifier", config["validation"])
        a, b = val.evaluate(start, seeds), val.evaluate(current, seeds)
        ok, det = build("rule", {"type": "paired_se", "z": 0.0}).decide(a, b, val)
        say(f"validation on {val.name}: start {_fmt(a)}  ->  end {_fmt(b)}  ({'ok' if ok else 'WORSE: reverting all edits'})")
        write({"step": "validation", "verifier": val.name, "start": _mean(a), "end": _mean(b), "ok": bool(ok)})
        if not ok:
            current, kept = start.clone(), []

    # final checks: run once, at the end
    finals = {}
    for spec in config.get("final_checks", []):
        v = build("verifier", spec)
        a, b = v.evaluate(start, seeds), v.evaluate(current, seeds)
        finals[v.name] = {"start": _mean(a), "start_std": _std(a), "end": _mean(b), "end_std": _std(b)}
        say(f"final {v.name}: start {_fmt(a)}  ->  end {_fmt(b)}")
    summary = {"step": "final", "kept": kept, "final_checks": finals,
               "weights_changed_fraction": current.changed_fraction(start),
               "wrapper_numbers": current.n_wrapper_numbers(), "trained_weights": start.n_params()}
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
