"""Compare new results with the saved expected numbers (expected/expected.json).

    python scripts/compare_expected.py quick  OUT_DIR   # one run of each default config
    python scripts/compare_expected.py full   OUT_DIR   # every method, mean over runs
    python scripts/compare_expected.py write            # rebuild expected.json from results/

Prints one line per number (expected, got, difference, allowed, PASS or FAIL) and exits
with code 1 if any number is outside its tolerance or missing.

Tolerance: on the same pinned versions the runs are exact. Other CPUs or BLAS builds can
change the last digits, and a long run can drift more, so each number may differ by
max(abs_tol, rel_tol * |expected|). The tolerances are in expected.json.
"""
import glob
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED = os.path.join(ROOT, "expected", "expected.json")
METRIC = {"toy": "error", "pendulum": "return"}
DEFAULT = {"toy": ("v2_search", "toy_arm"), "pendulum": ("v1_robust_gate", "pendulum")}


def _final(run_dir):
    return json.load(open(os.path.join(run_dir, "summary.json")))["final_checks"]


def write():
    exp = {"note": "Made by scripts/compare_expected.py write from results/ on the build machine.",
           "tolerance": {"quick": {"error": {"abs": 0.002, "rel": 0.02}, "return": {"abs": 3.0, "rel": 0.02}},
                         "full": {"error": {"abs": 0.003, "rel": 0.05}, "return": {"abs": 10.0, "rel": 0.05}}},
           "quick": {}, "full": {}}
    for bench, metric in METRIC.items():
        method, name = DEFAULT[bench]
        fc = _final(os.path.join(ROOT, "results", f"compare_{bench}", f"{method}_run0"))
        exp["quick"][name] = {c: round(v["end"][metric], 6) for c, v in fc.items()}
        exp["full"][bench] = {}
        for d in sorted(glob.glob(os.path.join(ROOT, "results", f"compare_{bench}", "*_run*"))):
            label = os.path.basename(d).rsplit("_run", 1)[0]
            for c, v in _final(d).items():
                exp["full"][bench].setdefault(label, {}).setdefault(c, []).append(v["end"][metric])
        for label, checks in exp["full"][bench].items():
            for c, vals in checks.items():
                checks[c] = {"mean": round(float(np.mean(vals)), 6), "runs": len(vals)}
    os.makedirs(os.path.dirname(EXPECTED), exist_ok=True)
    json.dump(exp, open(EXPECTED, "w"), indent=1)
    print("wrote", EXPECTED)


def _row(rows, what, exp, got, tol):
    if got is None:
        rows.append((what, exp, None, None, None, False))
        return
    allowed = max(tol["abs"], tol["rel"] * abs(exp))
    rows.append((what, exp, got, got - exp, allowed, abs(got - exp) <= allowed))


def compare(mode, out_dir):
    exp = json.load(open(EXPECTED))
    rows = []
    if mode == "quick":
        for name, checks in exp["quick"].items():
            run_dir = os.path.join(out_dir, name)
            fc = _final(run_dir) if os.path.exists(os.path.join(run_dir, "summary.json")) else {}
            metric = "error" if name == "toy_arm" else "return"
            for c, v in checks.items():
                got = fc[c]["end"][metric] if c in fc else None
                _row(rows, f"{name}: {c}", v, got, exp["tolerance"]["quick"][metric])
    else:
        for bench, labels in exp["full"].items():
            metric = METRIC[bench]
            for label, checks in labels.items():
                dirs = sorted(glob.glob(os.path.join(out_dir, f"compare_{bench}", f"{label}_run*")))
                for c, v in checks.items():
                    vals = [_final(d)[c]["end"][metric] for d in dirs if c in _final(d)]
                    got = float(np.mean(vals)) if len(vals) == v["runs"] else None
                    _row(rows, f"{bench} {label}: {c} (mean of {v['runs']} runs)", v["mean"], got,
                         exp["tolerance"]["full"][metric])
    w = max(len(r[0]) for r in rows)
    print(f"{'number':{w}} | {'expected':>10} | {'got':>10} | {'diff':>9} | {'allowed':>8} | result")
    for what, e, g, d, a, ok in rows:
        gs = "missing" if g is None else f"{g:10.4f}"
        ds = "" if d is None else f"{d:+9.4f}"
        as_ = "" if a is None else f"{a:8.4f}"
        print(f"{what:{w}} | {e:10.4f} | {gs:>10} | {ds:>9} | {as_:>8} | {'PASS' if ok else 'FAIL'}")
    n_bad = sum(not r[-1] for r in rows)
    print(f"\n{len(rows) - n_bad} of {len(rows)} numbers match the expected values")
    return n_bad == 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("quick", "full", "write"):
        sys.exit(__doc__)
    if sys.argv[1] == "write":
        write()
    else:
        sys.exit(0 if compare(sys.argv[1], sys.argv[2]) else 1)
