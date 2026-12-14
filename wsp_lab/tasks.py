"""Reaching tasks: (start joint angles, target point). Split into tuning, validation and test sets."""
import numpy as np


def make_tasks(n, seed):
    rng = np.random.default_rng(seed)
    tasks = []
    for _ in range(n):
        r = rng.uniform(0.75, 1.65)
        a = rng.uniform(-0.4, 2.4)
        target = np.array([r * np.cos(a), r * np.sin(a)])
        q0 = np.array([rng.uniform(-0.5, 2.5), rng.uniform(0.4, 2.4)])
        tasks.append((q0, target))
    return tasks


# The agent may look at TUNING and VALIDATION results. TEST is used once, at the very end.
TUNING_SEED, VALIDATION_SEED, TEST_SEED, GATE_SEED = 101, 202, 303, 404


def tuning_tasks():
    return make_tasks(40, TUNING_SEED)


def validation_tasks():
    return make_tasks(40, VALIDATION_SEED)


def gate_tasks():
    """Used by the in-loop gate only, so the end-of-run validation stays unseen by it."""
    return make_tasks(40, GATE_SEED)


def test_tasks():
    return make_tasks(300, TEST_SEED)
