"""The claim -> predict -> test -> keep-or-reject loop, on CPU.

This copies the shape of AgentMimic's loop (study, edit, test in sim) but every step is
plain code you can read. The 'agent' here is a list of claims in a JSON file. You can
write those claims yourself, or ask an LLM (for example Claude Code) to propose them
after reading the network and the robot descriptions.

    python -m wsp_lab.loop --policy outputs/source_policy.npz --claims wsp_lab/claims_example.json

Rules the loop enforces, because these are the checks AgentMimic did not report:
  1. Every claim states its expected effect BEFORE it is tested.
  2. Each test uses several noise seeds (replicates), not one run.
  3. A claim counts as verified only if the change is bigger than 2 standard errors.
  4. An edit is kept only if it is verified AND the fail count did not get worse.
  5. Tuning and validation tasks are separate. Test tasks are used once, at the end.
  6. The end check also runs on a second, slightly different simulator, to catch
     edits that only work in the simulator you tuned on.
Everything is written to a JSON lines log.
"""
import argparse
import json
import os

import numpy as np

from .arm import model_from_description, robot_description, source_arm, target_arm, target_arm_second_sim
from .edits import fit_output_map, joint_offset, scale_output, scale_target_input
from .evaluate import evaluate_replicates, summarize
from .policy import Policy
from .tasks import test_tasks, tuning_tasks, validation_tasks


def fitted_goal_scale(src_desc, tgt_desc, n=3000, seed=0):
    """Least-squares scale s with fk_target(q) ~= s * fk_source(q), from descriptions only."""
    rng = np.random.default_rng(seed)
    Q = np.stack([rng.uniform(-0.5, 2.5, n), rng.uniform(0.3, 2.6, n)], 1)
    a = model_from_description(src_desc).fk(Q).ravel()
    b = model_from_description(tgt_desc).fk(Q).ravel()
    return float(a @ b / (a @ a))


def apply_claim(policy, claim, src_desc, tgt_desc):
    edit, args = claim["edit"], dict(claim.get("args", {}))
    if edit == "bundle":
        # several edits tested together, for changes that only help as a group
        used = []
        for step in claim["steps"]:
            policy, a = apply_claim(policy, step, src_desc, tgt_desc)
            used.append({"edit": step["edit"], "args": a})
        return policy, used
    if edit == "joint_offset":
        if args.get("from_model"):
            args = {"joint": 1, "offset": tgt_desc["q2_offset"] - src_desc["q2_offset"]}
        return joint_offset(policy, args["joint"], args["offset"]), args
    if edit == "scale_target_input":
        if args.get("from_model"):
            args = {"s": 1.0 / fitted_goal_scale(src_desc, tgt_desc)}
        return scale_target_input(policy, args["s"]), args
    if edit == "scale_output":
        return scale_output(policy, args["k"]), args
    if edit == "fit_output_map":
        return fit_output_map(policy, model_from_description(tgt_desc)), {"fitted_from": "target description"}
    raise ValueError(f"unknown edit {edit}")


def verdict(base, new, n, predict):
    """Compare two replicate sets. Returns (verified, details)."""
    diff = base["error"] - new["error"]  # positive = error went down
    se = np.sqrt(base["error_std"] ** 2 / n + new["error_std"] ** 2 / n)
    big_enough = abs(diff) > 2 * se and abs(diff) >= predict.get("min_effect", 0.0)
    direction_ok = (diff > 0) if predict["error"] == "decrease" else (diff < 0)
    return bool(big_enough and direction_ok), {"error_change": -diff, "two_se": 2 * se}


def run(policy_path, claims_path, log_path, n_seeds=8, quiet=False):
    say = (lambda *a: None) if quiet else print
    source = Policy.load(policy_path)
    claims = json.load(open(claims_path))
    src_desc, tgt_desc = robot_description(source_arm()), robot_description(target_arm())
    target = target_arm()
    tune, val = tuning_tasks(), validation_tasks()
    seeds = list(range(n_seeds))
    os.makedirs(os.path.dirname(log_path) or ".", exist_ok=True)
    log = open(log_path, "w")

    def write(rec):
        log.write(json.dumps(rec) + "\n")
        log.flush()

    current = source
    base = summarize(evaluate_replicates(current, target, tune, seeds))
    say(f"start (source policy on target, tuning set): error {base['error']:.3f}  fails {base['fails']:.1f}")
    write({"step": "start", **base})

    kept = []
    for c in claims:
        cand, used_args = apply_claim(current, c, src_desc, tgt_desc)
        new = summarize(evaluate_replicates(cand, target, tune, seeds))
        ok, det = verdict(base, new, n_seeds, c["predict"])
        fails_ok = new["fails"] <= base["fails"] + 1e-9
        keep = ok and fails_ok
        status = "KEPT" if keep else ("REJECTED: fails went up" if ok else "REJECTED: claim not verified")
        say(
            f"[{c['id']}] {c['claim']}\n"
            f"    predicted error {c['predict']['error']}, measured change {det['error_change']:+.3f} "
            f"(2 SE = {det['two_se']:.3f}), fails {base['fails']:.1f} -> {new['fails']:.1f}  => {status}"
        )
        write({"step": "claim", "id": c["id"], "claim": c["claim"], "edit": c["edit"], "args": used_args,
               "predict": c["predict"], "before": base, "after": new, **det, "kept": keep, "status": status})
        if keep:
            current, base = cand, new
            kept.append(c["id"])

    # validation: a different set of tasks the claims were not tuned on
    v_src = summarize(evaluate_replicates(source, target, val, seeds))
    v_new = summarize(evaluate_replicates(current, target, val, seeds))
    say(f"validation: source {v_src['error']:.3f} / {v_src['fails']:.1f} fails  ->  edited {v_new['error']:.3f} / {v_new['fails']:.1f} fails")
    write({"step": "validation", "source": v_src, "edited": v_new})
    if v_new["error"] > v_src["error"]:
        say("validation got worse: rolling back to the source policy")
        current, kept = source, []

    # final, one time only: held-out test tasks, on the tuning sim AND a second sim
    final = {}
    for arm in (target, target_arm_second_sim()):
        final[arm.name] = {
            "source": summarize(evaluate_replicates(source, arm, test_tasks(), seeds)),
            "edited": summarize(evaluate_replicates(current, arm, test_tasks(), seeds)),
        }
    final["source_robot_original"] = summarize(evaluate_replicates(source, source_arm(), test_tasks(), seeds))
    added = sum(W.size + b.size for W, b in current.pre + current.post)
    write({"step": "final", "kept": kept, "added_params": added,
           "core_params": source.n_core_params(), "core_changed_fraction": current.changed_fraction(source), **final})
    say("\nFINAL (test tasks, used once, %d seeds each, mean +- std):" % n_seeds)
    say(f"  source policy on source robot: error {final['source_robot_original']['error']:.3f}")
    for name in (target.name, "target_sim2"):
        s, e = final[name]["source"], final[name]["edited"]
        say(f"  {name:12s} source {s['error']:.3f}+-{s['error_std']:.3f} ({s['fails']:.0f} of 300 failed)"
            f"  ->  edited {e['error']:.3f}+-{e['error_std']:.3f} ({e['fails']:.0f} of 300 failed)")
    say(f"  kept edits: {kept}; added {added} numbers on top of {source.n_core_params()} trained weights")
    log.close()
    return current, final


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--policy", default="outputs/source_policy.npz")
    ap.add_argument("--claims", default=os.path.join(os.path.dirname(__file__), "claims_example.json"))
    ap.add_argument("--log", default="outputs/loop_log.jsonl")
    ap.add_argument("--seeds", type=int, default=8)
    args = ap.parse_args()
    current, _ = run(args.policy, args.claims, args.log, args.seeds)
    current.save(os.path.join(os.path.dirname(args.log) or ".", "edited_policy.npz"))


if __name__ == "__main__":
    main()
