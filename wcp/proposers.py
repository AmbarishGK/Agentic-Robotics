"""Proposers suggest edits. Each proposal is a claim: what to change, and why.

Contract:
    proposer.propose(state) -> iterator of claims
    claim = {"id": str, "claim": "plain-English reason", "op": edit name, "args": {...},
             optional "expect": "better" (default) | "worse"}
    state = {"policy": current adapter, "history": list of past log records}

A proposer can look at history, so it can react to what was kept or rejected.
Register your own (an LLM agent, a search method, your own idea):

    @register("proposer", "my_proposer")
    class MyProposer:
        def propose(self, state): yield {...}
"""
import json

import numpy as np

from .registry import register


@register("proposer", "claims_file")
class ClaimsFile:
    """Read claims from a JSON file. You, or Claude Code, write the file after studying
    the network and the robot. This is the AgentMimic setup with the agent outside the loop."""

    def __init__(self, path):
        self.path = path

    def propose(self, state):
        with open(self.path) as f:
            for c in json.load(f):
                yield c


@register("proposer", "grid")
class Grid:
    """Try one edit with each value of one argument, e.g. output scale 1.2, 1.5, 2.0.

    Only the best kept value survives, because each later value is tested against
    the policy as it stands after the last kept edit.
    """

    def __init__(self, op, arg, values, base_args=None, why=""):
        self.op, self.arg, self.values = op, arg, values
        self.base_args, self.why = dict(base_args or {}), why

    def propose(self, state):
        for v in self.values:
            args = dict(self.base_args, **{self.arg: v})
            yield {"id": f"{self.op}:{self.arg}={v}", "claim": self.why or f"try {self.arg}={v}",
                   "op": self.op, "args": args}


@register("proposer", "chain")
class Chain:
    """Run several proposers one after another."""

    def __init__(self, proposers):
        from .registry import build

        self.proposers = [build("proposer", p) for p in proposers]

    def propose(self, state):
        for p in self.proposers:
            yield from p.propose(state)


@register("proposer", "random_param_scale")
class RandomParamScale:
    """A blind baseline: scale a random slice of a random weight array by a random factor.

    Useful to measure how often blind edits get through the acceptance rule. If many do,
    the rule is too loose.
    """

    def __init__(self, n=10, factor_range=(0.5, 1.5), seed=0):
        self.n, self.lo, self.hi, self.seed = n, factor_range[0], factor_range[1], seed

    def propose(self, state):
        rng = np.random.default_rng(self.seed)
        for i in range(self.n):
            params = state["policy"].params()
            name = sorted(params)[rng.integers(len(params))]
            w = params[name]
            f = float(rng.uniform(self.lo, self.hi))
            rows = [int(rng.integers(w.shape[0]))]
            yield {"id": f"rand{i}", "claim": f"blind: scale row {rows[0]} of {name} by {f:.2f}",
                   "op": "scale_param", "args": {"name": name, "factor": f, "rows": rows}}


@register("proposer", "best_of")
class BestOf:
    """Try several values of one argument on SELECTION seeds, then propose only the best one.

    The kept-or-not test then runs on the normal tuning seeds, which the selection never
    saw. This avoids two problems of the plain grid: (1) the grid stacks every value that
    passes (1.25 then 1.5 then 2.0 is really 3.75x), and (2) picking the best of many on the
    same seeds that judge it makes the winner look better than it is (winner's curse).

    selection_seeds: how many seeds to score each value on (they start at selection_offset).
    """

    def __init__(self, op, arg, values, base_args=None, why="", selection_seeds=4, selection_offset=500000):
        self.op, self.arg, self.values = op, arg, values
        self.base_args, self.why = dict(base_args or {}), why
        self.seeds = list(range(selection_offset, selection_offset + selection_seeds))

    def propose(self, state):
        from . import edits

        evaluate, ctx, policy = state["evaluate"], state["ctx"], state["policy"]
        scores = []
        for v in self.values:
            args = dict(self.base_args, **{self.arg: v})
            cand, _ = edits.apply(policy, ctx, self.op, args)
            scores.append(evaluate(cand, self.seeds))
        best = int(np.argmax(scores))
        args = dict(self.base_args, **{self.arg: self.values[best]})
        yield {"id": f"{self.op}:{self.arg}={self.values[best]}",
               "claim": (self.why or f"best {self.arg}") + f" (picked from {self.values} on separate seeds)",
               "op": self.op, "args": args,
               "selection": {"values": self.values, "scores": [round(x, 5) for x in scores]}}


@register("proposer", "coordinate_search")
class CoordinateSearch:
    """Tune a few numbers inside one edit, then propose the tuned edit once.

    AgentMimic's release edit is a handful of tuned numbers (anchors, gains, a time scale)
    inside hand-built weight edits (agentmimic/edits/h2_release.py). This proposer tunes
    such numbers by a simple derivative-free search: change one number at a time by a
    factor exp(+-step), keep the change if the score on SELECTION seeds improves, halve the
    step when a full pass finds nothing, stop after max_evals scores.

    The result goes through the normal rule on the tuning seeds, which the search never
    saw, and then the held-out final checks.

    args:  the edit's argument template, e.g. a bundle.
    vars:  list of {"path": [keys or indexes into args], "start": x, "min": a, "max": b}.
           Values are searched in log space, so they must be positive.
    """

    def __init__(self, op, args, vars, why="", step=0.4, min_step=0.02, max_evals=40,
                 selection_seeds=4, selection_offset=500000):
        import copy

        self.op, self.template, self.vars, self.why = op, copy.deepcopy(args), vars, why
        self.step, self.min_step, self.max_evals = step, min_step, max_evals
        self.seeds = list(range(selection_offset, selection_offset + selection_seeds))

    def _args(self, theta):
        import copy

        a = copy.deepcopy(self.template)
        for spec, v in zip(self.vars, theta):
            node = a
            for k in spec["path"][:-1]:
                node = node[k]
            node[spec["path"][-1]] = float(v)
        return a

    def propose(self, state):
        from . import edits

        evaluate, ctx, policy = state["evaluate"], state["ctx"], state["policy"]

        def score(theta):
            cand, _ = edits.apply(policy, ctx, self.op, self._args(theta))
            return evaluate(cand, self.seeds)

        theta = np.array([float(v["start"]) for v in self.vars])
        lo = np.array([float(v.get("min", 1e-6)) for v in self.vars])
        hi = np.array([float(v.get("max", 1e6)) for v in self.vars])
        best, n_evals, step, trace = score(theta), 1, self.step, []
        while n_evals < self.max_evals and step >= self.min_step:
            improved = False
            for i in range(len(theta)):
                for sign in (+1, -1):
                    if n_evals >= self.max_evals:
                        break
                    t = theta.copy()
                    t[i] = np.clip(t[i] * np.exp(sign * step), lo[i], hi[i])
                    if t[i] == theta[i]:
                        continue
                    s = score(t)
                    n_evals += 1
                    if s > best:
                        theta, best, improved = t, s, True
                        trace.append([round(x, 4) for x in theta])
                        break
            if not improved:
                step /= 2
        found = {".".join(map(str, v["path"])): round(float(x), 4) for v, x in zip(self.vars, theta)}
        yield {"id": f"{self.op}:search", "claim": (self.why or "tuned numbers") + f" (search found {found} "
               f"in {n_evals} scores on separate seeds)", "op": self.op, "args": self._args(theta),
               "selection": {"found": found, "n_scores": n_evals, "trace": trace}}
