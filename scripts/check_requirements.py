"""Check the pipeline against REQUIREMENTS.md and print a pass/fail table.

    python scripts/check_requirements.py            # about 3 to 5 minutes on a 4-core laptop CPU
    python scripts/check_requirements.py --rerun    # also re-runs both comparisons first (about 30 minutes)

What it does:
  R1-R2   static checks on requirements.txt and the configs
  R3      runs the test suite
  R4-R8   runs configs/toy_arm.json twice and checks the two runs, their logs and files
  R9-R15  reads the comparison results (results/compare_toy, results/compare_pendulum) and
          runs paired tests across runs. With --rerun these are made fresh first.

Exit code is 0 only if every requirement passes.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

ROWS = []


def check(rid, text, ok, measured):
    ROWS.append((rid, text, bool(ok), measured))


# ---------------------------------------------------------------------------------------
def static_checks():
    lines = [x.strip() for x in open(os.path.join(ROOT, "requirements.txt")) if x.strip() and not x.startswith("#")]
    unpinned = [x for x in lines if "==" not in x]
    check("R1", "Every dependency in requirements.txt is pinned (==)", not unpinned,
          f"{len(lines)} listed, unpinned: {unpinned or 'none'}")

    problems = []
    for name in ("toy_arm.json", "pendulum.json"):
        cfg = json.load(open(os.path.join(ROOT, "configs", name)))
        if cfg.get("seeds", 0) < 8:
            problems.append(f"{name}: seeds < 8")
        offsets = {"tuning": cfg["verifier"].get("seed_offset", 0)}
        if "validation" in cfg:
            offsets["validation"] = cfg["validation"].get("seed_offset", 0)
        for i, g in enumerate(cfg.get("gate", {}).get("checks", [])):
            offsets[f"gate{i}"] = g.get("seed_offset", 0)
        final = {f.get("seed_offset", 0) for f in cfg.get("final_checks", [])}
        if final & set(offsets.values()):
            problems.append(f"{name}: a final check shares a seed offset with tuning/gate/validation")
        if not cfg.get("final_checks"):
            problems.append(f"{name}: no final checks")
    check("R2", "Configs use >= 8 seeds, and final checks use their own seed offset", not problems,
          "; ".join(problems) or "toy_arm.json and pendulum.json OK")


def run_tests():
    t = time.time()
    p = subprocess.run([sys.executable, "-m", "pytest", "-q", "tests"], cwd=ROOT, capture_output=True, text=True)
    last = (p.stdout.strip().splitlines() or ["no output"])[-1]
    check("R3", "All unit and integration tests pass", p.returncode == 0, f"{last} ({time.time() - t:.0f} s)")


def _digest(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:12]


def run_checks(tmp):
    from wcp.pipeline import run
    from wcp.replay import compare, kept_edits

    os.chdir(ROOT)
    if not os.path.exists("outputs/source_policy.npz"):
        subprocess.run([sys.executable, "-m", "wsp_lab.train_source"], check=True, capture_output=True)
    cfg = json.load(open("configs/toy_arm.json"))
    start_hash = _digest(cfg["policy"]["path"])
    env_gpu = os.environ.get("CUDA_VISIBLE_DEVICES")
    os.environ["CUDA_VISIBLE_DEVICES"] = ""  # no GPU may be used
    t = time.time()
    _, s1 = run(cfg, os.path.join(tmp, "a"), quiet=True)
    elapsed = time.time() - t
    _, s2 = run(cfg, os.path.join(tmp, "b"), quiet=True)
    if env_gpu is None:
        os.environ.pop("CUDA_VISIBLE_DEVICES")
    else:
        os.environ["CUDA_VISIBLE_DEVICES"] = env_gpu

    da, db = _digest(os.path.join(tmp, "a", "edited_policy.npz")), _digest(os.path.join(tmp, "b", "edited_policy.npz"))
    same = json.dumps(s1["final_checks"], sort_keys=True) == json.dumps(s2["final_checks"], sort_keys=True)
    check("R4", "Same config + same seeds gives the same result (two runs)", same and da == db,
          f"final checks identical: {same}; edited weights sha256 {da} vs {db}")

    used = s1["seeds_used_before_final"]
    finals = list(s1["final_checks"])
    leak = [n for n in used if "/test/" in n] + [n for n in finals if n in used]
    check("R5", "Held-out test tasks and seeds are never used before the final check", not leak,
          f"verifiers used while tuning: {sorted(used)}; leaks: {leak or 'none'}")

    recs = [json.loads(x) for x in open(os.path.join(tmp, "a", "log.jsonl"))]
    claims = [r for r in recs if r["step"] == "claim"]
    complete = all(all(k in r for k in ("id", "op", "args", "before", "after", "decision", "kept")) for r in claims)
    diff = compare(os.path.join(tmp, "a"))
    check("R6", "Every edit is logged with its arguments and numbers, and the kept edits rebuild "
          "the saved policy exactly", complete and diff < 1e-9,
          f"{len(claims)} claims logged, {len(kept_edits(os.path.join(tmp, 'a')))} kept; "
          f"replay vs saved max difference {diff:.1e}")

    from wcp.registry import build
    from wcp.replay import replay

    start = build("adapter", cfg["policy"])
    rev, _ = replay(os.path.join(tmp, "a"), skip=[k[0] for k in kept_edits(os.path.join(tmp, "a"))])
    obs = np.random.default_rng(0).normal(size=(100, 4))
    rdiff = max(float(np.max(np.abs(rev.act(o) - start.act(o)))) for o in obs)
    end_hash = _digest(cfg["policy"]["path"])
    check("R7", "Edits are revertible: dropping every kept edit gives back the start policy, "
          "and the start weights file is never changed", rdiff == 0.0 and start_hash == end_hash,
          f"max difference after revert {rdiff:.1e}; start file sha256 {start_hash} before, {end_hash} after")

    check("R8", "One full toy-arm run finishes on CPU only (no GPU) in under 5 minutes",
          elapsed < 300, f"{elapsed:.0f} s with CUDA_VISIBLE_DEVICES empty")
    return s1


# ---------------------------------------------------------------------------------------
def _load(results_dir, label):
    out = {}
    if not os.path.isdir(results_dir):
        return out
    for d in sorted(os.listdir(results_dir)):
        m = re.fullmatch(rf"{re.escape(label)}_run(\d+)", d)
        if m:
            out[int(m.group(1))] = json.load(open(os.path.join(results_dir, d, "summary.json")))
    return out


def _metric(summary, check_name, which):
    c = summary["final_checks"][check_name]
    return list(c[which].values())[0]  # primary metric is the first one


def _paired(a, b, sign):
    """gain of b over a, per run; sign=+1 if higher is better, -1 if lower is better."""
    d = sign * (np.array(b) - np.array(a))
    se = d.std(ddof=1) / np.sqrt(len(d)) if len(d) > 1 else float("inf")
    return float(d.mean()), float(se), int((d > 0).sum()), len(d)


def result_checks(toy_dir, pend_dir):
    benches = [
        ("toy arm", toy_dir, "v2_search", "toy_arm/target/test/seeds+2000000", "toy_arm/target_sim2/test/seeds+2000000",
         -1, "error"),
        ("pendulum", pend_dir, "v1_robust_gate", "gym/Pendulum-v1/{'g': 14.0}/seeds+2000000",
         "gym/Pendulum-v1/{'g': 13.0}/seeds+2000000", +1, "return"),
    ]
    for name, rdir, method, target, second, sign, mname in benches:
        runs = _load(rdir, method)
        tag = "T" if name == "toy arm" else "P"
        if len(runs) < 2:
            for rid in ("R9", "R10", "R11", "R12", "R13", "R14"):
                check(f"{rid}{tag}", f"{name}: result check", False, f"no results in {rdir} (run with --rerun)")
            continue
        idx = sorted(runs)
        n_seeds = min(len(runs[i]["final_check_seeds"]) for i in idx)
        check(f"R9{tag}", f"{name}: >= 10 independent runs of the default method, >= 8 seeds each",
              len(idx) >= 10 and n_seeds >= 8, f"{len(idx)} runs, {n_seeds} seeds per check")

        def compare_to(label=None, check_name=target, start=False):
            m = [_metric(runs[i], check_name, "end") for i in idx]
            if start:
                o = [_metric(runs[i], check_name, "start") for i in idx]
            else:
                other = _load(rdir, label)
                common = [i for i in idx if i in other]
                m = [_metric(runs[i], check_name, "end") for i in common]
                o = [_metric(other[i], check_name, "end") for i in common]
            return _paired(o, m, sign), np.mean(m), np.mean(o)

        def fmt(res, a, b, other):
            (g, se, wins, n) = res
            return f"{mname} {a:.4g} vs {other} {b:.4g}; paired gain {g:+.4g}, SE {se:.2g}, better in {wins}/{n} runs"

        r = compare_to(start=True)
        check(f"R10{tag}", f"{name}: beats no edit on held-out target, gain > 2 SE", r[0][0] > 2 * r[0][1],
              fmt(r[0], r[1], r[2], "no edit"))
        r = compare_to("random")
        check(f"R11{tag}", f"{name}: beats blind random edits on held-out target, gain > 2 SE", r[0][0] > 2 * r[0][1],
              fmt(r[0], r[1], r[2], "random"))
        r = compare_to(start=True, check_name=second)
        if name == "toy arm":  # same target robot, different physics: must still improve
            check(f"R12{tag}", f"{name}: holds in the second simulator (better than no edit, gain > 2 SE)",
                  r[0][0] > 2 * r[0][1], fmt(r[0], r[1], r[2], "no edit"))
        else:  # a different robot (g=13), where the start policy already works: must not get worse
            check(f"R12{tag}", f"{name}: does not hurt the nearby robot g=13 (gain >= -2 SE vs no edit)",
                  r[0][0] >= -2 * r[0][1], fmt(r[0], r[1], r[2], "no edit"))
        r = compare_to("v1")
        check(f"R13{tag}", f"{name}: not worse than the old method (v1) on held-out target (gain >= -2 SE)",
              r[0][0] >= -2 * r[0][1], fmt(r[0], r[1], r[2], "v1"))
        r = compare_to("finetune")
        check(f"R14{tag}", f"{name}: not worse than fine-tuning all weights on held-out target (gain >= -2 SE)",
              r[0][0] >= -2 * r[0][1], fmt(r[0], r[1], r[2], "fine-tune"))

    rep = [os.path.join(d, "report", "report.md") for d in (toy_dir, pend_dir)]
    ok = all(os.path.exists(p) and "+-" in open(p).read() for p in rep)
    check("R15", "Reports give mean +- std across runs for every condition", ok,
          ", ".join(os.path.relpath(p, ROOT) for p in rep if os.path.exists(p)) or "no reports")


# ---------------------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rerun", action="store_true", help="re-run both comparisons (10 runs each) first")
    ap.add_argument("--results", default=os.path.join(ROOT, "results"))
    ap.add_argument("--skip-tests", action="store_true")
    a = ap.parse_args()
    toy_dir, pend_dir = os.path.join(a.results, "compare_toy"), os.path.join(a.results, "compare_pendulum")
    if a.rerun:
        if not os.path.exists(os.path.join(ROOT, "outputs", "pendulum_policy.pt")):
            subprocess.run([sys.executable, "examples/train_pendulum_torch.py"], cwd=ROOT, check=True)
        for bench, d in (("toy", toy_dir), ("pendulum", pend_dir)):
            subprocess.run([sys.executable, "experiments/compare_methods.py", "--bench", bench, "--runs", "10",
                            "--out", d], cwd=ROOT, check=True)

    static_checks()
    if not a.skip_tests:
        run_tests()
    tmp = tempfile.mkdtemp(prefix="wcp_check_")
    try:
        run_checks(tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    result_checks(toy_dir, pend_dir)

    w = max(len(r[1]) for r in ROWS)
    print(f"\n{'id':5s} | {'requirement':{w}s} | result | measured")
    print("-" * (w + 40))
    for rid, text, ok, measured in ROWS:
        print(f"{rid:5s} | {text:{w}s} | {'PASS' if ok else 'FAIL':6s} | {measured}")
    n_fail = sum(not r[2] for r in ROWS)
    print(f"\n{len(ROWS) - n_fail} passed, {n_fail} failed")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
