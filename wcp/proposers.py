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
