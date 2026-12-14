"""Edit operations. Each one takes a policy adapter, returns a NEW edited adapter.

Signature:  fn(policy, ctx, **args) -> (new_policy, info_dict)

ctx is a dict the pipeline passes in. It can hold things like a teacher function
(for fitted maps) or robot descriptions. Edits never touch the original policy.

Register your own:

    from wcp.registry import register
    @register("edit", "my_edit")
    def my_edit(policy, ctx, **args):
        p = policy.clone()
        ...
        return p, {"what": "..."}
"""
import numpy as np

from .registry import get, register


# ---- edits that wrap the network (no change to trained weights) ----------
@register("edit", "scale_output")
def scale_output(policy, ctx, k):
    """Multiply the action by k (like scaling PD gains). k may be a number or a list per dim."""
    p = policy.clone()
    k = np.atleast_1d(np.asarray(k, float))
    n = policy.act_dim
    W = np.diag(np.broadcast_to(k, (n,)).astype(float))
    p.add_output_affine(W, np.zeros(n))
    return p, {"k": k.tolist()}


@register("edit", "input_affine")
def input_affine(policy, ctx, scale=None, offset=None):
    """obs -> scale * obs + offset, per dimension (a calibration offset or reference scaling)."""
    p = policy.clone()
    n = policy.obs_dim
    s = np.ones(n) if scale is None else np.broadcast_to(np.asarray(scale, float), (n,))
    o = np.zeros(n) if offset is None else np.broadcast_to(np.asarray(offset, float), (n,))
    p.add_input_affine(np.diag(s), o)
    return p, {"scale": s.tolist(), "offset": o.tolist()}


@register("edit", "fit_output_map")
def fit_output_map(policy, ctx, n_samples=2000, seed=0):
    """Least-squares affine map on the output so policy(obs) ~= teacher(obs).

    Needs ctx["sample_obs"](rng) -> obs and ctx["teacher"](obs) -> action. In AgentMimic
    the 'teacher' role was played by the target robot's kinematic model. No gradients.
    """
    if "teacher" not in ctx or "sample_obs" not in ctx:
        raise ValueError("fit_output_map needs ctx['teacher'] and ctx['sample_obs']")
    rng = np.random.default_rng(seed)
    A, Y = [], []
    for _ in range(n_samples):
        obs = ctx["sample_obs"](rng)
        A.append(np.append(policy.act(obs), 1.0))
        Y.append(ctx["teacher"](obs))
    sol, *_ = np.linalg.lstsq(np.array(A), np.array(Y), rcond=None)
    p = policy.clone()
    W, b = sol[:-1].T, sol[-1]
    p.add_output_affine(W, b)
    return p, {"W": W.round(4).tolist(), "b": b.round(4).tolist()}


# ---- edits that change trained weights inside the network ---------------
@register("edit", "scale_param")
def scale_param(policy, ctx, name, factor, rows=None, cols=None):
    """Multiply a weight array (or some of its rows / columns) by factor."""
    p = policy.clone()
    w = p.params()[name]
    idx = (slice(None) if rows is None else rows, slice(None) if cols is None else cols)
    if w.ndim == 1:
        idx = idx[0]
    w[idx] = w[idx] * factor
    p.set_param(name, w)
    return p, {"name": name, "factor": factor, "rows": rows, "cols": cols}


@register("edit", "add_to_param")
def add_to_param(policy, ctx, name, delta, rows=None, cols=None):
    """Add delta to a weight array (or some entries), e.g. a bias shift."""
    p = policy.clone()
    w = p.params()[name]
    idx = (slice(None) if rows is None else rows, slice(None) if cols is None else cols)
    if w.ndim == 1:
        idx = idx[0]
    w[idx] = w[idx] + np.asarray(delta, float)
    p.set_param(name, w)
    return p, {"name": name, "delta": delta, "rows": rows, "cols": cols}


@register("edit", "ablate_units")
def ablate_units(policy, ctx, layer_in, units):
    """Turn off hidden units by zeroing their outgoing weights (columns of `layer_in`)."""
    p = policy.clone()
    w = p.params()[layer_in]
    w[:, units] = 0.0
    p.set_param(layer_in, w)
    return p, {"layer_in": layer_in, "units": units}


# ---- combining edits -------------------------------------------------------
@register("edit", "bundle")
def bundle(policy, ctx, steps):
    """Apply several edits in order and test them as one change.

    Use when edits only help together (in the lab, fixing the size alone made
    things worse until the joint offset was fixed too).
    """
    infos = []
    for step in steps:
        step = dict(step)
        policy, info = apply(policy, ctx, step.pop("op"), step)
        infos.append(info)
    return policy, {"steps": infos}


def apply(policy, ctx, op, args):
    fn = get("edit", op)
    return fn(policy, ctx, **(args or {}))


# ---- baseline: ordinary gradient fine-tuning, for comparison ------------
@register("edit", "finetune_teacher")
def finetune_teacher(policy, ctx, n_samples=4000, epochs=20, lr=1e-3, seed=0):
    """BASELINE, not an edit program: fine-tune ALL trained weights by gradient descent
    to match ctx["teacher"] on ctx["sample_obs"]. It gets the same knowledge as
    fit_output_map (the target's model), so the comparison is fair on information.
    Works for numpy_mlp and torch_module adapters with no wrapper layers yet.
    """
    if policy.n_wrapper_numbers():
        raise ValueError("finetune_teacher expects a policy with no wrapper layers; run it on the start policy")
    rng = np.random.default_rng(seed)
    obs = np.array([ctx["sample_obs"](rng) for _ in range(n_samples)])
    Y = np.array([ctx["teacher"](o) for o in obs])
    p = policy.clone()
    if hasattr(p, "p"):  # numpy_mlp adapter
        from wsp_lab.policy import featurize
        from wsp_lab.train_source import train

        X = np.array([featurize(o) for o in obs])
        p.p.core = train(X, Y, epochs=epochs, lr=lr, seed=seed, log=lambda *a: None, init=p.p.core)
    else:  # torch_module adapter
        import torch

        torch.manual_seed(seed)
        m = p.m.train()
        dtype = next(m.parameters()).dtype
        X_t, Y_t = torch.as_tensor(obs, dtype=dtype), torch.as_tensor(Y, dtype=dtype)
        opt = torch.optim.Adam(m.parameters(), lr=lr)
        for _ in range(epochs):
            perm = torch.randperm(len(X_t))
            for i in range(0, len(X_t), 256):
                idx = perm[i : i + 256]
                loss = torch.nn.functional.mse_loss(m(X_t[idx]), Y_t[idx])
                opt.zero_grad()
                loss.backward()
                opt.step()
        m.eval()
    return p, {"n_samples": n_samples, "epochs": epochs, "lr": lr}
