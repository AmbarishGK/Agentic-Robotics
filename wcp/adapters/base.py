"""What the pipeline needs from a policy, whatever framework it is written in.

An adapter exposes the policy's weights as named numpy arrays and lets edits
(1) change those arrays in place on a copy, and (2) wrap the network with small
affine layers on its input or output. That is enough for every edit AgentMimic
reported: weight changes inside the net, inserted mapping layers, input scaling
and output (gain) scaling.
"""
import numpy as np


class PolicyAdapter:
    # ---- must implement -------------------------------------------------
    def act(self, obs):
        """obs (1-D numpy) -> action (1-D numpy). Deterministic."""
        raise NotImplementedError

    def params(self):
        """dict: name -> numpy array COPY of every trained weight inside the net."""
        raise NotImplementedError

    def set_param(self, name, value):
        """Overwrite one trained weight array (same shape)."""
        raise NotImplementedError

    def add_input_affine(self, W, b):
        """Wrap the net: obs -> W @ obs + b before the net. Applied in order added."""
        raise NotImplementedError

    def add_output_affine(self, W, b):
        """Wrap the net: action -> W @ action + b after the net."""
        raise NotImplementedError

    def add_output_branch(self, Wf, bf, R, L, c):
        """Add new hidden units next to the net, fed by the raw obs. Their output is summed
        into the net's output BEFORE the output wrappers:
        net_out += R.T @ tanh(Wf @ obs + bf) + L.T @ obs + c.
        The trained weights are not changed. AgentMimic adds units like this (append_units)."""
        raise NotImplementedError

    def clone(self):
        raise NotImplementedError

    def save(self, path):
        raise NotImplementedError

    # ---- shared helpers -------------------------------------------------
    obs_dim = None
    act_dim = None

    def post_affine(self):
        """The output wrappers composed into one affine map (W, b): action = W @ net_out + b."""
        W, b = np.eye(self.act_dim), np.zeros(self.act_dim)
        for Wi, bi in self._post_layers():
            W, b = Wi @ W, Wi @ b + bi
        return W, b

    def _post_layers(self):
        return []

    def n_params(self):
        return int(sum(v.size for v in self.params().values()))

    def changed_fraction(self, original, tol=1e-12):
        """Share of trained weights that differ from `original` (wrappers not counted)."""
        a, b = self.params(), original.params()
        changed = sum(int(np.sum(np.abs(a[k] - b[k]) > tol)) for k in b)
        return changed / max(1, original.n_params())

    def n_wrapper_numbers(self):
        return 0
