"""Contexts give edits the outside knowledge they need: a robot description, a teacher
for fitted maps, and named values that claims can refer to as "$name".

Contract: a context class, built from config, with .as_dict() -> dict.
"""
import numpy as np

from .registry import register


@register("context", "none")
class NoContext:
    def as_dict(self):
        return {"values": {}}


@register("context", "toy_arm")
class ToyArmContext:
    """Only uses what a robot description file would give: link lengths and joint zeros.
    Motor strength is NOT given, so it has to be found by testing."""

    def __init__(self, n_fit=3000):
        from wsp_lab.arm import model_from_description, robot_description, source_arm, target_arm

        self.src = robot_description(source_arm())
        self.tgt = robot_description(target_arm())
        self.src_model = model_from_description(self.src)
        self.tgt_model = model_from_description(self.tgt)
        rng = np.random.default_rng(0)
        Q = np.stack([rng.uniform(-0.5, 2.5, n_fit), rng.uniform(0.3, 2.6, n_fit)], 1)
        a, b = self.src_model.fk(Q).ravel(), self.tgt_model.fk(Q).ravel()
        self.size_ratio = float(a @ b / (a @ a))  # least squares: fk_target ~= ratio * fk_source

    def as_dict(self):
        from wsp_lab.expert import ik_velocity

        tgt = self.tgt_model

        def sample_obs(rng):
            q = np.array([rng.uniform(-0.5, 2.5), rng.uniform(0.3, 2.6)])
            r, ang = rng.uniform(0.75, 1.65), rng.uniform(-0.4, 2.4)
            m = tgt.measure(q)
            return np.array([m[0], m[1], r * np.cos(ang), r * np.sin(ang)])

        def teacher(obs):
            q = np.array([obs[0], obs[1] + tgt.q2_offset])  # measured -> true angles
            return ik_velocity(tgt, q, obs[2:])

        def rollout_obs(policy, rng, n_episodes):
            """States the policy visits on the target robot, on tuning tasks only."""
            from wsp_lab.arm import target_arm
            from wsp_lab.evaluate import DT, STEPS
            from wsp_lab.tasks import tuning_tasks

            arm, tasks, out = target_arm(), tuning_tasks(), []
            for i in range(n_episodes):
                q0, goal = tasks[i % len(tasks)]
                q = arm.reset(q0)
                for _ in range(STEPS):
                    m = arm.measure(q)
                    obs = np.array([m[0], m[1], goal[0], goal[1]])
                    out.append(obs)
                    q, _ = arm.step(q, policy.act(obs), DT, rng)
            return out

        d_off = self.tgt["q2_offset"] - self.src["q2_offset"]
        q_rest = np.array([1.0, 1.45])  # a mid-range pose; the goal is where the arm already is
        m_rest = tgt.measure(q_rest)
        goal_rest = np.asarray(tgt.fk(q_rest[None]), float).ravel()[:2]
        return {
            "sample_obs": sample_obs,
            "teacher": teacher,
            "rollout_obs": rollout_obs,
            "pin_obs": np.array([m_rest[0], m_rest[1], goal_rest[0], goal_rest[1]]),
            "values": {
                "size_ratio": self.size_ratio,
                "goal_scale": [1.0, 1.0, 1.0 / self.size_ratio, 1.0 / self.size_ratio],
                "joint_offset": [0.0, d_off, 0.0, 0.0],
            },
            "descriptions": {"source": self.src, "target": self.tgt},
        }


@register("context", "pendulum")
class PendulumContext:
    """Pendulum target with known gravity g (its 'description'). Teacher: the hand-written
    swing-up controller with the target's g (examples/pendulum_expert.py)."""

    def __init__(self, g=14.0):
        self.g = float(g)

    def as_dict(self):
        from examples.pendulum_expert import expert

        g = self.g

        def sample_obs(rng):
            th, w = rng.uniform(-np.pi, np.pi), rng.uniform(-8, 8)
            return np.array([np.cos(th), np.sin(th), w])

        def rollout_obs(policy, rng, n_episodes):
            import gymnasium as gym

            env, out = gym.make("Pendulum-v1", g=g), []
            for _ in range(n_episodes):
                obs, _ = env.reset(seed=int(rng.integers(5 * 10**6, 6 * 10**6)))  # never the check seeds
                done = False
                while not done:
                    out.append(np.asarray(obs, float))
                    a = np.clip(policy.act(np.asarray(obs, float)), -2, 2).astype(np.float32)
                    obs, _, term, trunc, _ = env.step(a)
                    done = term or trunc
            env.close()
            return out

        return {"sample_obs": sample_obs, "teacher": lambda o: expert(o, g=g), "rollout_obs": rollout_obs,
                "pin_obs": np.array([1.0, 0.0, 0.0]),  # upright and still
                "values": {"g": g}}
