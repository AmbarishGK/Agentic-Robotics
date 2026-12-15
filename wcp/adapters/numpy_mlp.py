"""Adapter for the small numpy MLP used in the CPU lab (wsp_lab.policy.Policy)."""
import numpy as np

from wsp_lab.policy import Policy

from ..registry import register
from .base import PolicyAdapter


@register("adapter", "numpy_mlp")
class NumpyMLPAdapter(PolicyAdapter):
    def __init__(self, path=None, policy=None):
        self.p = policy if policy is not None else Policy.load(path)
        self.obs_dim = 4
        self.act_dim = self.p.core[-1][0].shape[0]

    def act(self, obs):
        return self.p.act(obs)

    def params(self):
        out = {}
        for i, (W, b) in enumerate(self.p.core):
            out[f"core.{i}.weight"] = W.copy()
            out[f"core.{i}.bias"] = b.copy()
        return out

    def set_param(self, name, value):
        _, i, kind = name.split(".")
        W, b = self.p.core[int(i)]
        value = np.asarray(value, dtype=float)
        if kind == "weight":
            assert value.shape == W.shape, (value.shape, W.shape)
            self.p.core[int(i)] = (value.copy(), b)
        else:
            assert value.shape == b.shape, (value.shape, b.shape)
            self.p.core[int(i)] = (W, value.copy())

    def add_input_affine(self, W, b):
        self.p.pre.append((np.asarray(W, float), np.asarray(b, float)))

    def add_output_affine(self, W, b):
        self.p.post.append((np.asarray(W, float), np.asarray(b, float)))

    def _post_layers(self):
        return self.p.post

    def add_output_branch(self, Wf, bf, R, L, c):
        self.p.branches.append(tuple(np.asarray(v, float) for v in (Wf, bf, R, L, c)))

    def clone(self):
        return NumpyMLPAdapter(policy=self.p.copy())

    def save(self, path):
        self.p.save(path)

    def n_wrapper_numbers(self):
        wraps = sum(W.size + b.size for W, b in self.p.pre + self.p.post)
        return int(wraps + sum(sum(v.size for v in br) for br in self.p.branches))
