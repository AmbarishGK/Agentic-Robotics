"""Roll out a policy on an arm and score it: tracking error and 'falls' (failed reaches)."""
import numpy as np

STEPS, DT = 80, 0.05
FAIL_DIST = 0.10  # an episode 'falls' if the hand ends further than this from the target


def run_episode(policy, arm, q0, target, rng):
    q = arm.reset(q0)
    limit_hits = 0
    for _ in range(STEPS):
        m = arm.measure(q)
        action = policy.act(np.array([m[0], m[1], target[0], target[1]]))
        q, hit = arm.step(q, action, DT, rng)
        limit_hits += hit
    err = float(np.linalg.norm(arm.fk(q) - target))
    return err, limit_hits


def evaluate(policy, arm, tasks, seed):
    """One replicate: every task once, with noise drawn from `seed` (an int or a list of ints)."""
    rng = np.random.default_rng(seed)
    errs, hits = [], 0
    for q0, target in tasks:
        e, h = run_episode(policy, arm, q0, target, rng)
        errs.append(e)
        hits += h
    errs = np.array(errs)
    return {
        "error": float(np.mean(np.minimum(errs, 1.0))),  # capped so one wild episode can't dominate
        "fails": int(np.sum(errs > FAIL_DIST)),
        "limit_hits": int(hits),
    }


def evaluate_replicates(policy, arm, tasks, seeds):
    return [evaluate(policy, arm, tasks, s) for s in seeds]


def summarize(results):
    out = {}
    for k in ("error", "fails"):
        v = np.array([r[k] for r in results], dtype=float)
        out[k] = float(v.mean())
        out[k + "_std"] = float(v.std(ddof=1)) if len(v) > 1 else 0.0
    return out
