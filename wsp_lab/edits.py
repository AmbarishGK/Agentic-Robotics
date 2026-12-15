"""Edit programs: each takes a policy and returns a NEW policy with changed weights.

None of these use gradient descent. Each is a small, readable change, the same kind
AgentMimic's edit agent made to SONIC:

    AgentMimic edit                         | edit here
    ----------------------------------------|----------------------------------
    ankle-roll bias of 0.06 rad             | joint_offset(): fix joint 2's zero
    hip / ankle maps fitted from robot models| fit_output_map(): least squares from
                                            |   the target's kinematic model
    PD gain scaling (1.25x)                 | scale_output(): scale the command
    input scaling (0.8)                     | scale_target_input(): shrink the goal
"""
import numpy as np

from .expert import ik_velocity
from .policy import Policy


def joint_offset(policy, joint, offset):
    """Insert a pre layer that adds `offset` to a measured joint angle.

    Use when the target robot's encoder zero differs from the source robot's.
    """
    p = policy.copy()
    W = np.eye(4)
    b = np.zeros(4)
    b[joint] = offset
    p.pre.append((W, b))
    return p


def scale_output(policy, k):
    """Multiply the velocity command by k (like scaling PD gains)."""
    p = policy.copy()
    p.post.append((k * np.eye(2), np.zeros(2)))
    return p


def scale_target_input(policy, s):
    """Shrink or grow the goal point the policy sees (like scaling the reference motion)."""
    p = policy.copy()
    W = np.diag([1.0, 1.0, s, s])
    p.pre.append((W, np.zeros(4)))
    return p


def fit_output_map(policy, target_model, n=2000, seed=0):
    """Fit a 2x2 map plus bias on the policy's output with plain least squares.

    For random joint angles and goals we ask: what joint velocity would the TARGET
    robot's kinematic model want (no actuator gain, no noise; that is all a robot
    description file gives you), and what does the policy output? Then solve for the
    linear map that best turns one into the other. No gradients, one linear solve.

    `target_model` is an Arm with the target's link lengths. Gain is left at 1,
    because the description file does not know how strong the motors really are.
    """
    rng = np.random.default_rng(seed)
    A, Y = [], []
    for _ in range(n):
        q = np.array([rng.uniform(-0.5, 2.5), rng.uniform(0.3, 2.6)])
        r, ang = rng.uniform(0.75, 1.65), rng.uniform(-0.4, 2.4)
        t = np.array([r * np.cos(ang), r * np.sin(ang)])
        m = target_model.measure(q)
        out = policy.act(np.array([m[0], m[1], t[0], t[1]]))
        A.append(np.append(out, 1.0))
        Y.append(ik_velocity(target_model, q, t))
    A, Y = np.array(A), np.array(Y)
    sol, *_ = np.linalg.lstsq(A, Y, rcond=None)
    W, b = sol[:2].T, sol[2]
    p = policy.copy()
    p.post.append((W, b))
    return p


EDITS = {
    "joint_offset": joint_offset,
    "scale_output": scale_output,
    "scale_target_input": scale_target_input,
    "fit_output_map": fit_output_map,
}
