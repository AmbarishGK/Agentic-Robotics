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


@register("edit", "fit_residual_units")
def fit_residual_units(policy, ctx, n_units=64, ridge=1e-4, n_samples=3000, on_policy_episodes=0,
                       feature_scale=1.0, seed=0):
    """Add new hidden units, fitted by least squares, so that policy(obs) ~= teacher(obs).

    This is the AgentMimic method (agentmimic/edits/fits.py, FeatureFit): random tanh
    features of the observation plus a linear term, with only the readout solved by ridge
    least squares. No gradients. The trained weights stay as they are; the new units are
    summed into the net's output before the output wrappers, so later gain edits scale them too.

    Where the fit happens matters. on_policy_episodes > 0 also fits on states that the
    CURRENT policy visits on the tuning robot (ctx["rollout_obs"]), labelled by the teacher.
    This is DAgger's idea (Ross et al. 2011) used without gradients.

    Needs ctx["sample_obs"](rng) and ctx["teacher"](obs); ctx["rollout_obs"](policy, rng, n)
    for on-policy states.
    """
    if "teacher" not in ctx or "sample_obs" not in ctx:
        raise ValueError("fit_residual_units needs ctx['teacher'] and ctx['sample_obs']")
    rng = np.random.default_rng(seed)
    X = [ctx["sample_obs"](rng) for _ in range(n_samples)]
    n_on_policy = 0
    if on_policy_episodes:
        if "rollout_obs" not in ctx:
            raise ValueError("on_policy_episodes needs ctx['rollout_obs']")
        visited = ctx["rollout_obs"](policy, rng, on_policy_episodes)
        n_on_policy = len(visited)
        X += list(visited)
    X = np.array(X, float)
    # residual wanted at the FINAL action, mapped back through the output wrappers
    W_post, _ = policy.post_affine()
    W_inv = np.linalg.pinv(W_post)
    Y = np.array([W_inv @ (ctx["teacher"](x) - policy.act(x)) for x in X])
    n, d = X.shape
    mu, sd = X.mean(0), X.std(0) + 1e-8
    Wf = rng.normal(size=(n_units, d)) * feature_scale / sd
    bf = rng.uniform(-1.5, 1.5, n_units) - Wf @ mu
    D = np.c_[np.tanh(X @ Wf.T + bf), X, np.ones(n)]
    reg = ridge * n * np.eye(D.shape[1])
    reg[n_units:, n_units:] = 0.0  # like AgentMimic: no penalty on the linear and constant terms
    sol = np.linalg.solve(D.T @ D + reg, D.T @ Y)
    R, L, c = sol[:n_units], sol[n_units:n_units + d], sol[-1]
    p = policy.clone()
    p.add_output_branch(Wf, bf, R, L, c)
    rms_before = float(np.sqrt(np.mean(Y**2)))
    rms_after = float(np.sqrt(np.mean((Y - D @ sol) ** 2)))
    return p, {"n_units": n_units, "n_fit_states": n, "n_on_policy_states": n_on_policy,
               "fit_rms_before": round(rms_before, 5), "fit_rms_after": round(rms_after, 5)}


@register("edit", "fit_pinned_units")
def fit_pinned_units(policy, ctx, n_units=64, ridge=1e-4, n_samples=3000, on_policy_episodes=0,
                     feature_scale=1.0, seed=0, fd_step=1e-4):
    """fit_residual_units plus AgentMimic's pin constraint.

    AgentMimic's fit_pinned_features (agentmimic/edits/fits.py) solves the same ridge least
    squares, but adds equality constraints so the fitted map is EXACT, in value and in slope,
    at one chosen point (the standing pose there). It solves them with a KKT system. Here the
    point is ctx["pin_obs"] (toy arm: arm resting at its goal; pendulum: upright and still),
    and the target at that point is the teacher's residual and its Jacobian (finite
    differences). Features are tanh, not SiLU, to fit the branch format of this repo.
    """
    if "pin_obs" not in ctx:
        raise ValueError("fit_pinned_units needs ctx['pin_obs']")
    rng = np.random.default_rng(seed)
    X = [ctx["sample_obs"](rng) for _ in range(n_samples)]
    n_on_policy = 0
    if on_policy_episodes:
        visited = ctx["rollout_obs"](policy, rng, on_policy_episodes)
        n_on_policy = len(visited)
        X += list(visited)
    X = np.array(X, float)
    W_post, _ = policy.post_affine()
    W_inv = np.linalg.pinv(W_post)

    def resid(x):
        return W_inv @ (ctx["teacher"](x) - policy.act(x))

    Y = np.array([resid(x) for x in X])
    n, d = X.shape
    mu, sd = X.mean(0), X.std(0) + 1e-8
    Wf = rng.normal(size=(n_units, d)) * feature_scale / sd
    bf = rng.uniform(-1.5, 1.5, n_units) - Wf @ mu
    D = np.c_[np.tanh(X @ Wf.T + bf), X, np.ones(n)]
    reg = ridge * n * np.eye(D.shape[1])
    reg[n_units:, n_units:] = 0.0
    A = D.T @ D + reg
    B = D.T @ Y
    # pin: value and Jacobian of the fitted residual equal the target's at p
    pnt = np.asarray(ctx["pin_obs"], float)
    h = np.tanh(Wf @ pnt + bf)
    rows, vals = [np.r_[h, pnt, 1.0]], [resid(pnt)]
    for i in range(d):
        e = np.zeros(d)
        e[i] = 1.0
        rows.append(np.r_[(1 - h**2) * Wf[:, i], e, 0.0])
        vals.append((resid(pnt + fd_step * e) - resid(pnt - fd_step * e)) / (2 * fd_step))
    C, V = np.array(rows), np.array(vals)
    m = A.shape[0]
    K = np.block([[A, C.T], [C, np.zeros((len(C), len(C)))]])
    sol = np.linalg.solve(K, np.r_[B, V])[:m]
    R, L, c = sol[:n_units], sol[n_units:n_units + d], sol[-1]
    p = policy.clone()
    p.add_output_branch(Wf, bf, R, L, c)
    pin_err = float(np.max(np.abs(np.r_[h, pnt, 1.0] @ sol - resid(pnt))))
    return p, {"n_units": n_units, "n_fit_states": n, "n_on_policy_states": n_on_policy,
               "fit_rms_before": round(float(np.sqrt(np.mean(Y**2))), 5),
               "fit_rms_after": round(float(np.sqrt(np.mean((Y - D @ sol) ** 2))), 5),
               "pin_error": pin_err}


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
