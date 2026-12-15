"""Train a small torch MLP to copy the pendulum expert at g=10 (the 'source' robot).

    python examples/train_pendulum_torch.py --out outputs/pendulum_policy.pt
Runs on CPU in about a minute.
"""
import argparse
import os
import sys

import gymnasium as gym
import numpy as np
import torch
from torch import nn

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from examples.pendulum_expert import expert  # noqa: E402


def collect(n_episodes=60, seed=0):
    rng = np.random.default_rng(seed)
    env = gym.make("Pendulum-v1", g=10.0)
    X, Y = [], []
    for ep in range(n_episodes):
        obs, _ = env.reset(seed=seed + ep)
        done = False
        while not done:
            a = expert(obs)
            X.append(obs)
            Y.append(a)
            noisy = np.clip(a + rng.normal(0, 0.3, 1), -2, 2).astype(np.float32)
            obs, _, term, trunc, _ = env.step(noisy)
            done = term or trunc
    for _ in range(20000):  # random states, so the net sees the whole circle
        th, w = rng.uniform(-np.pi, np.pi), rng.uniform(-8, 8)
        o = np.array([np.cos(th), np.sin(th), w], dtype=np.float32)
        X.append(o)
        Y.append(expert(o))
    return torch.tensor(np.array(X), dtype=torch.float32), torch.tensor(np.array(Y), dtype=torch.float32)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="outputs/pendulum_policy.pt")
    ap.add_argument("--epochs", type=int, default=40)
    a = ap.parse_args()
    torch.manual_seed(0)
    X, Y = collect()
    net = nn.Sequential(nn.Linear(3, 64), nn.Tanh(), nn.Linear(64, 64), nn.Tanh(), nn.Linear(64, 1))
    opt = torch.optim.Adam(net.parameters(), lr=1e-3)
    for ep in range(a.epochs):
        perm = torch.randperm(len(X))
        for i in range(0, len(X), 256):
            idx = perm[i : i + 256]
            loss = nn.functional.mse_loss(net(X[idx]), Y[idx])
            opt.zero_grad()
            loss.backward()
            opt.step()
        if ep % 10 == 0 or ep == a.epochs - 1:
            with torch.no_grad():
                print(f"epoch {ep:3d}  mse {nn.functional.mse_loss(net(X), Y).item():.4f}")
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    torch.save(net, a.out)
    print("saved", a.out, "samples", len(X))


if __name__ == "__main__":
    main()
