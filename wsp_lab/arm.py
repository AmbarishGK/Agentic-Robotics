"""Planar 2-link arm. The 'robot body' that changes between source and target."""
from dataclasses import dataclass, field

import numpy as np


@dataclass
class Arm:
    """A 2-link planar arm driven by joint-velocity commands.

    l1, l2      link lengths (m)
    gain        actuator gain: commanded velocity is multiplied by this
                (a weaker or heavier robot has a lower gain)
    q2_offset   calibration offset on joint 2 (rad): the encoder reads
                q2_true - q2_offset, like a different joint zero
    delay       actions are applied this many steps late
    noise       std of joint noise added every step
    """

    l1: float = 1.0
    l2: float = 1.0
    gain: float = 1.0
    q2_offset: float = 0.0
    delay: int = 0
    noise: float = 0.01
    q_limits: tuple = ((-np.pi, np.pi), (0.05, np.pi - 0.05))
    max_speed: float = 2.0
    name: str = "arm"
    _queue: list = field(default_factory=list, repr=False)

    def fk(self, q):
        """End-effector position for true joint angles q (shape (..., 2))."""
        q = np.asarray(q)
        q1, q2 = q[..., 0], q[..., 1]
        x = self.l1 * np.cos(q1) + self.l2 * np.cos(q1 + q2)
        y = self.l1 * np.sin(q1) + self.l2 * np.sin(q1 + q2)
        return np.stack([x, y], axis=-1)

    def jacobian(self, q):
        q1, q2 = q
        s1, c1 = np.sin(q1), np.cos(q1)
        s12, c12 = np.sin(q1 + q2), np.cos(q1 + q2)
        return np.array(
            [
                [-self.l1 * s1 - self.l2 * s12, -self.l2 * s12],
                [self.l1 * c1 + self.l2 * c12, self.l2 * c12],
            ]
        )

    def measure(self, q):
        """What the robot's sensors report (true angles minus calibration offset)."""
        return np.array([q[0], q[1] - self.q2_offset])

    def reset(self, q0):
        self._queue = [np.zeros(2)] * self.delay
        return np.array(q0, dtype=float)

    def step(self, q, action, dt, rng):
        """Apply a joint-velocity command. Returns (new_q, hit_limit)."""
        action = np.clip(np.asarray(action, dtype=float), -self.max_speed, self.max_speed)
        self._queue.append(action)
        applied = self._queue.pop(0)
        q = q + dt * self.gain * applied + rng.normal(0.0, self.noise, size=2)
        hit = False
        for i, (lo, hi) in enumerate(self.q_limits):
            if q[i] < lo or q[i] > hi:
                hit = True
                q[i] = np.clip(q[i], lo, hi)
        return q, hit


def source_arm():
    """The robot the policy was trained on (think: Unitree G1)."""
    return Arm(name="source")


def target_arm():
    """A bigger, weaker, differently calibrated robot (think: Unitree H2)."""
    return Arm(l1=1.28, l2=1.22, gain=0.5, q2_offset=0.25, name="target")


def target_arm_second_sim():
    """Same target robot, but in a 'second simulator' with different physics.

    Used only once at the end, to check whether edits were tuned to one simulator.
    Different noise, one step of actuation delay, slightly different gain.
    """
    return Arm(l1=1.28, l2=1.22, gain=0.45, q2_offset=0.25, delay=1, noise=0.02, name="target_sim2")


def robot_description(arm):
    """What a robot description file (URDF / MJCF) would tell you: geometry and joint zeros.

    It does NOT include the real motor strength (gain), delay or noise. Those have to be
    found by testing, which is what the verify loop is for.
    """
    return {"l1": arm.l1, "l2": arm.l2, "q2_offset": arm.q2_offset}


def model_from_description(desc):
    return Arm(l1=desc["l1"], l2=desc["l2"], q2_offset=desc["q2_offset"], noise=0.0, name="model")
