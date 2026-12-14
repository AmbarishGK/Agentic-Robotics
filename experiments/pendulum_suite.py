"""Pendulum study (torch policy, Gymnasium): edits vs random edits, 3 run seeds.

    python examples/train_pendulum_torch.py
    python experiments/pendulum_suite.py --runs 3 --out outputs/pendulum_suite
"""
import argparse
import copy
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from wcp.pipeline import run  # noqa: E402

BASE = json.load(open(os.path.join(os.path.dirname(__file__), "..", "configs", "pendulum.json")))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--out", default="outputs/pendulum_suite")
    a = ap.parse_args()
    dirs = []
    for r in range(a.runs):
        for name, props in {"edits": BASE["proposer"]["proposers"][:2],
                            "random": [{"type": "random_param_scale", "n": 20, "seed": r}]}.items():
            cfg = copy.deepcopy(BASE)
            cfg.update(label=name, proposer={"type": "chain", "proposers": props}, seed_base=100 * r)
            d = os.path.join(a.out, f"{name}_run{r}")
            print(f"=== {name} run {r}")
            run(cfg, d, quiet=True)
            dirs.append(d)
    os.system(f"{sys.executable} -m wcp.report {' '.join(dirs)} --out {a.out}/report")


if __name__ == "__main__":
    main()
