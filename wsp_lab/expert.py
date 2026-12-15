"""A classical controller used only to create training data for the source policy."""
import numpy as np


def ik_velocity(arm, q_true, target, k=3.0, damping=0.05, max_speed=2.0):
    """Damped least-squares inverse kinematics: joint velocity that moves the hand to target."""
    err = np.asarray(target) - arm.fk(q_true)
    J = arm.jacobian(q_true)
    dq = J.T @ np.linalg.solve(J @ J.T + damping**2 * np.eye(2), k * err)
    return np.clip(dq, -max_speed, max_speed)
