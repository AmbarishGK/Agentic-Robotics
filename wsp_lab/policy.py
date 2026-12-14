"""A small MLP policy whose weights we can read, edit and insert layers into.

Observation (raw): [q1, q2, target_x, target_y], joint angles as the robot measures them.

Network:
    raw obs -> pre layers (insertable affine maps, empty at first)
            -> fixed featurizer [sin q1, cos q1, sin q2, cos q2, tx, ty]
            -> core MLP (tanh hidden layers, linear output)  <- the trained weights
            (+ added units fed by the raw obs, summed into the core output; empty at first)
            -> post layers (insertable affine maps, empty at first)
            -> joint velocity command [dq1, dq2]
"""
import copy

import numpy as np


def featurize(x):
    q1, q2, tx, ty = x
    return np.array([np.sin(q1), np.cos(q1), np.sin(q2), np.cos(q2), tx, ty])


class Policy:
    def __init__(self, core):
        self.core = core  # list of (W, b); W has shape (out, in)
        self.pre = []  # list of (W, b) on the 4-d raw obs
        self.post = []  # list of (W, b) on the 2-d action
        self.branches = []  # added units: list of (Wf, bf, R, L, c); core output += R.T tanh(Wf raw_obs + bf) + L.T raw_obs + c

    # ---- running the network -------------------------------------------
    def act(self, obs):
        x = np.asarray(obs, dtype=float)
        for W, b in self.pre:
            x = W @ x + b
        h = featurize(x)
        for i, (W, b) in enumerate(self.core):
            h = W @ h + b
            if i < len(self.core) - 1:
                h = np.tanh(h)
        raw = np.asarray(obs, dtype=float)
        for Wf, bf, R, L, c in self.branches:  # added units, summed into the core output
            h = h + R.T @ np.tanh(Wf @ raw + bf) + L.T @ raw + c
        for W, b in self.post:
            h = W @ h + b
        return h

    def hidden(self, obs, layer):
        """Activations of core layer `layer` (after tanh). Used to study the network."""
        x = np.asarray(obs, dtype=float)
        for W, b in self.pre:
            x = W @ x + b
        h = featurize(x)
        for i, (W, b) in enumerate(self.core[: layer + 1]):
            h = W @ h + b
            if i < len(self.core) - 1:
                h = np.tanh(h)
        return h

    # ---- bookkeeping ----------------------------------------------------
    def copy(self):
        return copy.deepcopy(self)

    def n_core_params(self):
        return sum(W.size + b.size for W, b in self.core)

    def changed_fraction(self, original, tol=1e-12):
        """Fraction of the original (core) weights that differ from `original`."""
        changed = 0
        for (W, b), (W0, b0) in zip(self.core, original.core):
            changed += int(np.sum(np.abs(W - W0) > tol)) + int(np.sum(np.abs(b - b0) > tol))
        return changed / original.n_core_params()

    def save(self, path):
        arrays = {}
        for name, layers in (("core", self.core), ("pre", self.pre), ("post", self.post)):
            arrays[f"n_{name}"] = np.array(len(layers))
            for i, (W, b) in enumerate(layers):
                arrays[f"{name}_{i}_W"] = W
                arrays[f"{name}_{i}_b"] = b
        arrays["n_branches"] = np.array(len(self.branches))
        for i, br in enumerate(self.branches):
            for k, v in zip(("Wf", "bf", "R", "L", "c"), br):
                arrays[f"branch_{i}_{k}"] = v
        np.savez(path, **arrays)

    @classmethod
    def load(cls, path):
        d = np.load(path)

        def layers(name):
            return [(d[f"{name}_{i}_W"].copy(), d[f"{name}_{i}_b"].copy()) for i in range(int(d[f"n_{name}"]))]

        p = cls(layers("core"))
        p.pre = layers("pre")
        p.post = layers("post")
        n_br = int(d["n_branches"]) if "n_branches" in d else 0
        p.branches = [tuple(d[f"branch_{i}_{k}"].copy() for k in ("Wf", "bf", "R", "L", "c")) for i in range(n_br)]
        return p
