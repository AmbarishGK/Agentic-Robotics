"""Adapter for a PyTorch nn.Module that maps a 1-D observation vector to an action vector.

Fits small control policies (MLP locomotion or tracking policies, residual heads).
A VLA takes images and text, so for a VLA use this on the part you want to edit
(for example the action head), and write a verifier that runs the full model.

Uses only standard torch calls: state_dict, named_parameters, torch.no_grad,
copy.deepcopy, torch.save.
"""
import copy

import numpy as np
import torch

from ..registry import register
from .base import PolicyAdapter


@register("adapter", "torch_module")
class TorchModuleAdapter(PolicyAdapter):
    def __init__(self, module=None, path=None, obs_dim=None, act_dim=None):
        """module: an nn.Module, or path: a file saved with torch.save(module)."""
        saved = {}
        if module is None:
            module = torch.load(path, weights_only=False)
            if isinstance(module, dict):  # an edited policy written by save()
                saved, module = module, module["module"]
        self.m = module.eval()
        self.pre, self.post = list(saved.get("pre", [])), list(saved.get("post", []))
        self.branches = list(saved.get("branches", []))
        self.obs_dim, self.act_dim = obs_dim, act_dim

    def act(self, obs):
        x = np.asarray(obs, dtype=np.float64)
        for W, b in self.pre:
            x = W @ x + b
        with torch.no_grad():
            p = next(self.m.parameters())
            t = torch.as_tensor(x, dtype=p.dtype, device=p.device).unsqueeze(0)
            y = self.m(t)[0].detach().cpu().double().numpy()
        raw = np.asarray(obs, dtype=np.float64)
        for Wf, bf, R, L, c in self.branches:  # added units, summed into the module output
            y = y + R.T @ np.tanh(Wf @ raw + bf) + L.T @ raw + c
        for W, b in self.post:
            y = W @ y + b
        return y

    def params(self):
        return {k: v.detach().cpu().double().numpy().copy() for k, v in self.m.named_parameters()}

    def set_param(self, name, value):
        p = dict(self.m.named_parameters())[name]
        v = torch.as_tensor(np.asarray(value), dtype=p.dtype, device=p.device)
        assert v.shape == p.shape, (v.shape, p.shape)
        with torch.no_grad():
            p.copy_(v)

    def add_input_affine(self, W, b):
        self.pre.append((np.asarray(W, float), np.asarray(b, float)))

    def add_output_affine(self, W, b):
        self.post.append((np.asarray(W, float), np.asarray(b, float)))

    def _post_layers(self):
        return self.post

    def add_output_branch(self, Wf, bf, R, L, c):
        self.branches.append(tuple(np.asarray(v, float) for v in (Wf, bf, R, L, c)))

    def clone(self):
        c = TorchModuleAdapter(module=copy.deepcopy(self.m), obs_dim=self.obs_dim, act_dim=self.act_dim)
        c.pre, c.post, c.branches = list(self.pre), list(self.post), list(self.branches)
        return c

    def save(self, path):
        torch.save({"module": self.m, "pre": self.pre, "post": self.post, "branches": self.branches}, path)

    def n_wrapper_numbers(self):
        wraps = sum(W.size + b.size for W, b in self.pre + self.post)
        return int(wraps + sum(sum(v.size for v in br) for br in self.branches))
