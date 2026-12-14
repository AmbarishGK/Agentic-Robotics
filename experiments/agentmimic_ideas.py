"""Ideas taken from AgentMimic, and fixes to it, tested on what runs on a CPU here.

    python experiments/agentmimic_ideas.py --bench toy --runs 10 --out results/agentmimic_ideas_toy
    python experiments/agentmimic_ideas.py --bench pendulum --runs 10 --out results/agentmimic_ideas_pendulum

The real AgentMimic model (NVIDIA SONIC on a Unitree H2) does not run here. These runs test
the parts of AgentMimic that can be tested on the toy arm and the pendulum:

  pinned      AgentMimic's pinned least-squares fit (exact value and slope at one rest point)
              vs the plain fit (fit_residual_units)
  am_rule     AgentMimic's keep rule (means better, no noise test) vs our paired test over seeds
  size_cap    a cap on how much one edit may change the actions (RMS, relative) (AgentMimic's network
              agent prefers small edits but sets no hard limit)

Each idea is compared against its baseline with the same run seeds (paired across runs).
"""
import argparse
import copy
import os
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from experiments.compare_methods import _one, pendulum_conditions, toy_conditions  # noqa: E402

AM_RULE = {"type": "all_means_better"}


def _pin(chain):
    c = copy.deepcopy(chain)
    for p in c["proposers"]:
        if p.get("op") == "fit_residual_units":
            p["op"] = "fit_pinned_units"
            p["why"] = p["why"] + " Pinned at a rest point (AgentMimic's KKT constraint)."
    return c


def conditions(bench, r):
    if bench == "toy":
        base, c = toy_conditions(r)
        out = {
            "auto": c["auto"] + ({},),
            "auto_pinned": (_pin(c["auto"][0]),) + c["auto"][1:] + ({},),
            "v2_search": c["v2_search"] + ({},),
            "v2_search_pinned": (_pin(c["v2_search"][0]),) + c["v2_search"][1:] + ({},),
            "v2_search_am_rule": (c["v2_search"][0], AM_RULE, c["v2_search"][2], {}),
            "random": c["random"] + ({},),
            "random_am_rule": (c["random"][0], AM_RULE, None, {}),
            "random_size_cap": c["random"] + ({"max_rel_action_change": 0.05},),
        }
    else:
        base, c = pendulum_conditions(r)
        out = {
            "fit": c["fit"] + ({},),
            "fit_pinned": (_pin(c["fit"][0]),) + c["fit"][1:] + ({},),
            "v1_robust_gate": c["v1_robust_gate"] + ({},),
            "v1_robust_gate_am_rule": (c["v1_robust_gate"][0], AM_RULE, c["v1_robust_gate"][2], {}),
            "random": c["random"] + ({},),
            "random_am_rule": (c["random"][0], AM_RULE, None, {}),
            "random_size_cap": c["random"] + ({"max_rel_action_change": 0.05},),
        }
    return base, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench", choices=["toy", "pendulum"], default="toy")
    ap.add_argument("--runs", type=int, default=10)
    ap.add_argument("--out", default=None)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    out = a.out or f"outputs/agentmimic_ideas_{a.bench}"
    jobs = []
    for r in range(a.runs):
        base, conds = conditions(a.bench, r)
        for name, (proposer, rule, gate, limits) in conds.items():
            if a.only and name not in a.only:
                continue
            cfg = copy.deepcopy(base)
            cfg.update(label=name, proposer=proposer, rule=rule, seed_base=100 * r)
            if a.bench == "pendulum":
                cfg["context"] = {"type": "pendulum", "g": 14.0}
            cfg.pop("gate", None)
            if gate:
                cfg["gate"] = gate
            if limits:
                cfg["limits"] = limits
            jobs.append((cfg, os.path.join(out, f"{name}_run{r}")))
    with ProcessPoolExecutor(a.workers) as ex:
        dirs = list(ex.map(_one, jobs))
    os.system(f"{sys.executable} -m wcp.report {' '.join(dirs)} --out {out}/report")


if __name__ == "__main__":
    main()
