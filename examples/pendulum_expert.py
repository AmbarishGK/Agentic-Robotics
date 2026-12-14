"""A hand-written swing-up controller for Gymnasium's Pendulum-v1, used only to make
training data for a small torch policy (the 'source' policy of the pendulum demo)."""
import numpy as np


def expert(obs, g=10.0):
    c, s, w = obs
    th = np.arctan2(s, c)  # 0 = upright
    if c > 0.85:  # near the top: PD hold
        u = -12.0 * th - 2.5 * w
    else:  # pump energy: E = 0.5 w^2 + 1.5 g (cos th - 1) (m=l=1), target 0
        E = 0.5 * w**2 + 1.5 * g * (c - 1.0)
        u = -2.0 * E * w
        if abs(w) < 0.1:
            u = 2.0
    return np.array([np.clip(u, -2.0, 2.0)])
