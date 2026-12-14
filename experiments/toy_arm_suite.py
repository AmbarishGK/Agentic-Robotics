"""Run every condition of the toy-arm study with several run seeds, then build the report.

    python experiments/toy_arm_suite.py --runs 3 --out outputs/toy_suite

Conditions (each is one config; all share verifier, seeds and held-out checks):
  agent      claims written from the robot descriptions + gain search, strict rule
  agent_weak same claims, but the weak "mean is better" rule (ablation of the rule)
  random     30 blind weight edits, strict rule  (does the rule block noise?)
  random_weak 30 blind weight edits, weak rule   (how much noise gets in without it?)
  finetune   baseline: gradient fine-tuning of all weights on the same target model
"""
import argparse
import copy
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from wcp.pipeline import run  # noqa: E402

BASE = json.load(open(os.path.join(os.path.dirname(__file__), "..", "configs", "toy_arm.json")))
STRICT = {"type": "paired_se", "z": 2.0, "min_effect": 0.002}
WEAK = {"type": "mean_better"}


def conditions(run_seed):
    agent = BASE["proposer"]["proposers"][:2]  # claims file + gain grid (no random tail)
    rnd = [{"type": "random_param_scale", "n": 30, "seed": run_seed}]
    ft = {"type": "grid", "op": "finetune_teacher", "arg": "seed", "values": [run_seed],
          "base_args": {"n_samples": 4000, "epochs": 20}, "why": "baseline: fine-tune all weights"}
    return {
        "agent": ({"type": "chain", "proposers": agent}, STRICT),
        "agent_weak": ({"type": "chain", "proposers": agent}, WEAK),
        "random": ({"type": "chain", "proposers": rnd}, STRICT),
        "random_weak": ({"type": "chain", "proposers": rnd}, WEAK),
        "finetune": (ft, STRICT),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--out", default="outputs/toy_suite")
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    dirs = []
    for r in range(a.runs):
        for name, (proposer, rule) in conditions(r).items():
            if a.only and name not in a.only:
                continue
            cfg = copy.deepcopy(BASE)
            cfg.update(label=name, proposer=proposer, rule=rule, seed_base=100 * r)
            d = os.path.join(a.out, f"{name}_run{r}")
            print(f"=== {name} run {r}")
            run(cfg, d, quiet=True)
            dirs.append(d)
    os.system(f"{sys.executable} -m wcp.report {' '.join(dirs)} --out {a.out}/report")


if __name__ == "__main__":
    main()
