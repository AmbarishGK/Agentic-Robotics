"""Acceptance rules: given before/after metric lists (paired by seed), keep or reject.

Contract:  rule.decide(before, after, verifier, claim) -> (keep: bool, details: dict)
"""
import numpy as np

from .registry import register


def _paired(before, after, metric, direction):
    b = np.array([r[metric] for r in before], float)
    a = np.array([r[metric] for r in after], float)
    gain = (a - b) if direction == "max" else (b - a)  # positive = better
    n = len(gain)
    se = gain.std(ddof=1) / np.sqrt(n) if n > 1 else float("inf")
    return float(gain.mean()), float(se), float(b.mean()), float(a.mean())


@register("rule", "paired_se")
class PairedSE:
    """Keep only if the primary metric improves by more than z standard errors (paired by seed),
    by at least min_effect, AND no guard metric gets worse by more than its tolerance.

    This is the check AgentMimic did not report: same seeds before and after, several seeds,
    and a clear margin over the noise.
    """

    def __init__(self, z=2.0, min_effect=0.0, guard_tolerance=None):
        """z: how many standard errors the gain must beat. min_effect: smallest gain worth keeping.
        guard_tolerance: {metric: how much worse it may get}; default 0 for every guard."""
        self.z, self.min_effect = z, min_effect
        self.guard_tolerance = dict(guard_tolerance or {})

    def decide(self, before, after, verifier, claim=None):
        m = verifier.primary
        gain, se, b, a = _paired(before, after, m, verifier.metrics[m])
        details = {"metric": m, "before": b, "after": a, "gain": gain, "se": se, "z_needed": self.z}
        # strict: an edit that changes nothing (gain 0, SE 0) must not pass
        ok = gain > max(self.z * se, self.min_effect, 1e-9)
        why = "" if ok else ("gain not larger than noise" if gain > 0 else "got worse")
        expected = (claim or {}).get("expect")
        if ok and expected == "worse":
            why = "claim said worse, but it improved"
            ok = False
        for g, direction in verifier.metrics.items():
            if g == m:
                continue
            g_gain, _, gb, ga = _paired(before, after, g, direction)
            details[f"guard_{g}"] = {"before": gb, "after": ga}
            if g_gain < -self.guard_tolerance.get(g, 0.0):
                ok, why = False, f"guard metric '{g}' got worse ({gb:.3f} -> {ga:.3f})"
        details["why_rejected"] = why
        return ok, details


@register("rule", "mean_better")
class MeanBetter:
    """Weak rule, for comparison only: keep if the average is better at all. Easy to fool."""

    def decide(self, before, after, verifier, claim=None):
        m = verifier.primary
        gain, se, b, a = _paired(before, after, m, verifier.metrics[m])
        return gain > 0, {"metric": m, "before": b, "after": a, "gain": gain, "se": se}


@register("rule", "all_means_better")
class AllMeansBetter:
    """AgentMimic's release rule as its prompts state it: keep if the primary metric is better
    and no other metric is worse, comparing means once, with no noise test. For comparison."""

    def decide(self, before, after, verifier, claim=None):
        m = verifier.primary
        gain, se, b, a = _paired(before, after, m, verifier.metrics[m])
        ok, why = gain > 0, "" if gain > 0 else "not better"
        for g, direction in verifier.metrics.items():
            if g != m and _paired(before, after, g, direction)[0] < 0:
                ok, why = False, f"guard metric '{g}' got worse"
        return ok, {"metric": m, "before": b, "after": a, "gain": gain, "se": se, "why_rejected": why}
