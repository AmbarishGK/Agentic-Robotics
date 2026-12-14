"""Rebuild an edited policy from its run log, and check it matches the saved file.

    python -m wcp.replay outputs/toy_arm_run

Every kept edit is in log.jsonl with its operation and exact arguments, so the edited
policy can be rebuilt from the start policy alone. Reverting is the same: the start
policy file is never changed, and dropping a kept edit means replaying without it.
"""
import argparse
import json
import os

import numpy as np

from . import adapters, contexts, edits, proposers, rules, verifiers  # noqa: F401  (registers plug-ins)
from .registry import build


def kept_edits(run_dir):
    recs = [json.loads(line) for line in open(os.path.join(run_dir, "log.jsonl"))]
    if any(r["step"] == "validation" and not r["ok"] for r in recs):
        return []  # validation reverted every edit
    return [(r["id"], r["op"], r["args"]) for r in recs if r["step"] == "claim" and r.get("kept")]


def replay(run_dir, skip=()):
    """Start policy + every kept edit in order (minus the ids in `skip`)."""
    cfg = json.load(open(os.path.join(run_dir, "config.json")))
    policy = build("adapter", cfg["policy"])
    ctx = build("context", cfg.get("context", {"type": "none"})).as_dict()
    for cid, op, args in kept_edits(run_dir):
        if cid in skip:
            continue
        policy, _ = edits.apply(policy, ctx, op, args)
    return policy, cfg


def compare(run_dir, n=200, seed=0):
    """Largest action difference between the replayed policy and the saved edited policy."""
    policy, cfg = replay(run_dir)
    spec = dict(cfg["policy"], path=os.path.join(run_dir, "edited_policy" + cfg.get("save_ext", ".npz")))
    saved = build("adapter", spec)
    dim = saved.obs_dim
    rng = np.random.default_rng(seed)
    obs = rng.normal(size=(n, dim))
    return float(max(np.max(np.abs(policy.act(o) - saved.act(o))) for o in obs))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--skip", nargs="*", default=[], help="claim ids to leave out")
    ap.add_argument("--save", default=None, help="write the rebuilt policy to this file")
    a = ap.parse_args()
    print("kept edits:", [k[0] for k in kept_edits(a.run_dir)])
    if a.skip or a.save:
        p, _ = replay(a.run_dir, skip=set(a.skip))
        if a.save:
            p.save(a.save)
            print("wrote", a.save, "without", a.skip)
        return
    d = compare(a.run_dir)
    print(f"largest action difference, replayed vs saved: {d:.2e}  ({'MATCH' if d < 1e-6 else 'DIFFERENT'})")


if __name__ == "__main__":
    main()
