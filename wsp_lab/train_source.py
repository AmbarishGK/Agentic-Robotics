"""Train the SOURCE policy by copying a classical controller (behavior cloning).

This is the only gradient training in the lab, and it is for the source robot only.
It stands in for the big GPU training run that made the original policy (SONIC on G1
in AgentMimic). Runs in under a minute on a laptop CPU.

    python -m wsp_lab.train_source --out outputs/source_policy.npz
"""
import argparse
import os

import numpy as np

from .arm import source_arm
from .evaluate import DT, STEPS
from .expert import ik_velocity
from .policy import Policy, featurize
from .tasks import make_tasks


def collect(arm, n_tasks, seed):
    """States from expert rollouts (with noise) plus random states, labeled by the expert."""
    rng = np.random.default_rng(seed)
    X, Y = [], []
    for q0, target in make_tasks(n_tasks, seed):
        q = arm.reset(q0)
        for _ in range(STEPS):
            a = ik_velocity(arm, q, target)
            X.append(featurize([q[0], q[1], target[0], target[1]]))
            Y.append(a)
            # follow a noisy expert so the data covers small mistakes too
            q, _ = arm.step(q, a + rng.normal(0, 0.3, 2), DT, rng)
    for _ in range(n_tasks * 20):
        q = np.array([rng.uniform(-1.0, 3.0), rng.uniform(0.1, 3.0)])
        r, ang = rng.uniform(0.6, 1.8), rng.uniform(-0.8, 2.8)
        t = np.array([r * np.cos(ang), r * np.sin(ang)])
        X.append(featurize([q[0], q[1], t[0], t[1]]))
        Y.append(ik_velocity(arm, q, t))
    return np.array(X), np.array(Y)


def init_core(sizes, rng):
    return [
        (rng.normal(0, 1 / np.sqrt(i), size=(o, i)), np.zeros(o))
        for i, o in zip(sizes[:-1], sizes[1:])
    ]


def forward(core, X):
    acts = [X]
    h = X
    for k, (W, b) in enumerate(core):
        h = h @ W.T + b
        if k < len(core) - 1:
            h = np.tanh(h)
        acts.append(h)
    return acts


def train(X, Y, hidden=(64, 64), epochs=300, batch=256, lr=3e-3, seed=0, log=print, init=None):
    """init: start from these (W, b) layers instead of random (used for fine-tuning)."""
    rng = np.random.default_rng(seed)
    if init is not None:
        core = [(W.copy(), b.copy()) for W, b in init]
    else:
        core = init_core([X.shape[1], *hidden, Y.shape[1]], rng)
    m = [(np.zeros_like(W), np.zeros_like(b)) for W, b in core]
    v = [(np.zeros_like(W), np.zeros_like(b)) for W, b in core]
    t = 0
    for ep in range(epochs):
        idx = rng.permutation(len(X))
        for s in range(0, len(X), batch):
            bi = idx[s : s + batch]
            acts = forward(core, X[bi])
            g = 2 * (acts[-1] - Y[bi]) / len(bi)
            grads = []
            for k in range(len(core) - 1, -1, -1):
                W, _ = core[k]
                grads.append((g.T @ acts[k], g.sum(0)))
                if k > 0:
                    g = (g @ W) * (1 - acts[k] ** 2)
            grads.reverse()
            t += 1
            for k, ((W, b), (gW, gb)) in enumerate(zip(core, grads)):
                mW, mb = m[k]
                vW, vb = v[k]
                mW = 0.9 * mW + 0.1 * gW
                mb = 0.9 * mb + 0.1 * gb
                vW = 0.999 * vW + 0.001 * gW**2
                vb = 0.999 * vb + 0.001 * gb**2
                m[k], v[k] = (mW, mb), (vW, vb)
                c1, c2 = 1 - 0.9**t, 1 - 0.999**t
                W -= lr * (mW / c1) / (np.sqrt(vW / c2) + 1e-8)
                b -= lr * (mb / c1) / (np.sqrt(vb / c2) + 1e-8)
        if ep % 50 == 0 or ep == epochs - 1:
            loss = float(np.mean((forward(core, X)[-1] - Y) ** 2))
            log(f"epoch {ep:4d}  mse {loss:.4f}")
    return core


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="outputs/source_policy.npz")
    ap.add_argument("--tasks", type=int, default=400)
    ap.add_argument("--epochs", type=int, default=300)
    args = ap.parse_args()
    X, Y = collect(source_arm(), args.tasks, seed=7)
    print(f"dataset: {len(X)} samples")
    core = train(X, Y, epochs=args.epochs)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    Policy(core).save(args.out)
    print(f"saved {args.out}")


if __name__ == "__main__":
    main()
