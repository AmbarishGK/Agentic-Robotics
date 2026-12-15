"""Old method vs new method, on both benchmarks, several run seeds.

    python experiments/compare_methods.py --bench toy --runs 3 --out outputs/compare_toy
    python experiments/compare_methods.py --bench pendulum --runs 3 --out outputs/compare_pendulum

Every condition shares the start policy, the tuning verifier, the seeds and the final
checks (held-out tasks or episodes with seed offset 2000000, never used while tuning).

Toy arm conditions
  v1          the method before this change: claims + plain grid over output gain, paired_se rule
  v1_bestof   v1, but the gain is picked by best_of on separate seeds (isolates best_of)
  v2          description claim + fit_residual_units (AgentMimic-style added units, on-policy
              states) + best_of gain + held-out gate in the loop
  auto        no hand-written claims: fit_residual_units + best_of gain + gate
  random      30 blind weight edits, paired_se rule (as before)
  random_gate 30 blind weight edits, paired_se rule + held-out gate
  random_weak 30 blind weight edits, weak "mean is better" rule (how much noise gets in)
  finetune    baseline: gradient fine-tuning of all weights to the same target model
  v2_search   v2, but the gain is tuned by coordinate_search instead of best_of
              (this is configs/toy_arm.json, the new default)

Pendulum conditions
  v1          the method before: plain grids over output gain and velocity input scale
  v2          the same edit types, picked by best_of on separate seeds + held-out gate
  fit         fit_residual_units to the g=14 swing-up controller + best_of gain + gate
              (uses the target's model, which v1 and v2 do not)
  finetune    baseline: fine-tune all weights to the same g=14 controller
  v2_search   torque gain and velocity input scale tuned together by coordinate_search + gate
  random / random_gate as above (20 blind edits)
  random_robust_gate  20 blind edits, gate also checks nearby robots (g=12 and g=16)
  v1_robust_gate / v2_robust_gate  the good edits under that same gate (does it block them?)
              (v1_robust_gate is configs/pendulum.json, the new default)
"""
import argparse
import copy
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from wcp.pipeline import run  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
STRICT = {"type": "paired_se", "z": 2.0, "min_effect": 0.002}


def toy_conditions(r):
    base = json.load(open(os.path.join(HERE, "..", "configs", "toy_arm_v1.json")))
    claims_v1 = {"type": "claims_file", "path": "claims/toy_arm.json"}
    grid = {"type": "grid", "op": "scale_output", "arg": "k", "values": [1.25, 1.5, 2.0],
            "why": "Motor strength is not in the description. Search the output gain."}
    best = {"type": "best_of", "op": "scale_output", "arg": "k", "values": [1.0, 1.5, 2.0, 3.0, 4.0],
            "why": "Motor strength is not in the description. Pick the output gain.", "selection_offset": 500000 + 100 * r}
    fit = {"type": "grid", "op": "fit_residual_units", "arg": "seed", "values": [r],
           "base_args": {"n_units": 64, "on_policy_episodes": 40},
           "why": "Add 64 units fitted by least squares to the target's kinematic model (random + on-policy states)."}
    claim_c2 = {"type": "claims_file", "path": "claims/toy_arm_v2_c2.json"}
    gate = {"checks": [{"type": "toy_arm", "split": "gate", "arm": "target", "seed_offset": 3000000}], "z": 1.0,
            "tolerance": {"error": 0.002}}
    rnd = {"type": "random_param_scale", "n": 30, "seed": r}
    ft = {"type": "grid", "op": "finetune_teacher", "arg": "seed", "values": [r],
          "base_args": {"n_samples": 4000, "epochs": 20}, "why": "baseline: fine-tune all weights"}
    chain = lambda *ps: {"type": "chain", "proposers": list(ps)}  # noqa: E731
    search = {"type": "coordinate_search", "op": "scale_output", "args": {"k": 1.0},
              "vars": [{"path": ["k"], "start": 1.0, "min": 0.5, "max": 8.0}], "max_evals": 20,
              "why": "Motor strength is not in the description. Tune the output gain.", "selection_offset": 500000 + 100 * r}
    return base, {
        "v1": (chain(claims_v1, grid), STRICT, None),
        "v2_search": (chain(claim_c2, fit, search), STRICT, gate),
        "v1_bestof": (chain(claims_v1, best), STRICT, None),
        "v2": (chain(claim_c2, fit, best), STRICT, gate),
        "auto": (chain(fit, best), STRICT, gate),
        "random": (chain(rnd), STRICT, None),
        "random_gate": (chain(rnd), STRICT, gate),
        "random_weak": (chain(rnd), {"type": "mean_better"}, None),
        "finetune": (ft, STRICT, None),
    }


def pendulum_conditions(r):
    base = json.load(open(os.path.join(HERE, "..", "configs", "pendulum_v1.json")))
    old = base["proposer"]["proposers"][:2]
    sel = 500000 + 100 * r
    best_k = {"type": "best_of", "op": "scale_output", "arg": "k", "values": [1.0, 1.2, 1.5, 2.0],
              "why": "Heavier gravity: pick the torque gain.", "selection_offset": sel}
    best_in = {"type": "best_of", "op": "input_affine", "arg": "scale",
               "values": [[1.0, 1.0, 0.8], [1.0, 1.0, 1.0], [1.0, 1.0, 1.25]],
               "why": "Swing speed differs: pick the angular velocity input scale.", "selection_offset": sel}
    fit = {"type": "grid", "op": "fit_residual_units", "arg": "seed", "values": [r],
           "base_args": {"n_units": 512, "feature_scale": 3.0, "ridge": 1e-6, "on_policy_episodes": 20},
           "why": "Add 512 units fitted to the g=14 swing-up controller (random + on-policy states)."}
    gate = {"checks": [{"type": "gym", "env_id": "Pendulum-v1", "env_kwargs": {"g": 14.0}, "episodes": 5,
                        "seed_offset": 3000000}], "z": 1.0, "tolerance": {"return": 5.0}}
    rnd = {"type": "random_param_scale", "n": 20, "seed": r}
    ft = {"type": "grid", "op": "finetune_teacher", "arg": "seed", "values": [r],
          "base_args": {"n_samples": 4000, "epochs": 20}, "why": "baseline: fine-tune all weights"}
    chain = lambda *ps: {"type": "chain", "proposers": list(ps)}  # noqa: E731
    search = {"type": "coordinate_search", "op": "bundle",
              "args": {"steps": [{"op": "input_affine", "scale": [1.0, 1.0, 1.0]}, {"op": "scale_output", "k": 1.0}]},
              "vars": [{"path": ["steps", 1, "k"], "start": 1.0, "min": 0.5, "max": 8.0},
                       {"path": ["steps", 0, "scale", 2], "start": 1.0, "min": 0.2, "max": 5.0}],
              "why": "Tune torque gain and velocity input scale together.", "max_evals": 40,
              "selection_offset": sel}
    robust_gate = {"checks": gate["checks"] + [
        {"type": "gym", "env_id": "Pendulum-v1", "env_kwargs": {"g": g}, "episodes": 5, "seed_offset": 3000000}
        for g in (12.0, 16.0)], "z": 1.0, "tolerance": {"return": 5.0}}
    return base, {
        "v1": (chain(*old), base["rule"], None),
        "v2_search": (chain(search), base["rule"], gate),
        "random_robust_gate": (chain(rnd), base["rule"], robust_gate),
        "v1_robust_gate": (chain(*old), base["rule"], robust_gate),
        "v2_robust_gate": (chain(best_k, best_in), base["rule"], robust_gate),
        "v2": (chain(best_k, best_in), base["rule"], gate),
        "fit": (chain(fit, best_k), base["rule"], gate),
        "finetune": (ft, base["rule"], None),
        "random": (chain(rnd), base["rule"], None),
        "random_gate": (chain(rnd), base["rule"], gate),
    }


def _one(job):
    cfg, d = job
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    run(cfg, d, quiet=True)
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench", choices=["toy", "pendulum"], default="toy")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--out", default=None)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    out = a.out or f"outputs/compare_{a.bench}"
    jobs = []
    for r in range(a.runs):
        base, conds = (toy_conditions if a.bench == "toy" else pendulum_conditions)(r)
        for name, (proposer, rule, gate) in conds.items():
            if a.only and name not in a.only:
                continue
            cfg = copy.deepcopy(base)
            cfg.update(label=name, proposer=proposer, rule=rule, seed_base=100 * r)
            if a.bench == "pendulum":
                cfg["context"] = {"type": "pendulum", "g": 14.0}
            cfg.pop("gate", None)
            if gate:
                cfg["gate"] = gate
            jobs.append((cfg, os.path.join(out, f"{name}_run{r}")))
    with ProcessPoolExecutor(a.workers) as ex:
        dirs = list(ex.map(_one, jobs))
    os.system(f"{sys.executable} -m wcp.report {' '.join(dirs)} --out {out}/report")


if __name__ == "__main__":
    main()
