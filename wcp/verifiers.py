"""Verifiers run a policy and return metrics, one dict per seed.

Contract:
    v.metrics          dict name -> "min" or "max" (which way is better)
    v.primary          name of the metric that decides
    v.evaluate(policy, seeds) -> list of {metric: value}, same order as seeds

The SAME seed is used for the before and after runs, so the pipeline can compare
them pair by pair (a paired test removes most of the noise that the seed adds).

Seed sets do not overlap: a verifier turns (seed_offset, seed[, episode]) into a random
stream with numpy's SeedSequence, so different offsets give different streams however
many seeds are used (a clash would need a 64-bit hash collision). Give tuning, selection, gate, validation and final checks
different offsets (the default configs do).

Register your own, for example one that runs Isaac Lab or MuJoCo, or a real-robot
script that asks you to record success:

    @register("verifier", "isaac_h2")
    class IsaacH2Verifier: ...
"""
import numpy as np

from .registry import register


@register("verifier", "toy_arm")
class ToyArmVerifier:
    """The 2-link arm from wsp_lab. split: tuning | validation | gate | test. arm: target | target_sim2 | source."""

    metrics = {"error": "min", "fails": "min"}
    primary = "error"

    def __init__(self, split="tuning", arm="target", seed_offset=0):
        self.seed_offset = int(seed_offset)
        from wsp_lab import arm as arms
        from wsp_lab import tasks

        self.split = split
        self.tasks = {"tuning": tasks.tuning_tasks, "validation": tasks.validation_tasks, "gate": tasks.gate_tasks,
                      "test": tasks.test_tasks}[split]()
        self.arm = {"target": arms.target_arm, "target_sim2": arms.target_arm_second_sim, "source": arms.source_arm}[arm]()
        self.name = f"toy_arm/{arm}/{split}/seeds+{self.seed_offset}"

    def evaluate(self, policy, seeds):
        from wsp_lab.evaluate import evaluate

        out = []
        for s in seeds:
            r = evaluate(policy, self.arm, self.tasks, [self.seed_offset, int(s)])
            out.append({"error": r["error"], "fails": float(r["fails"])})
        return out


@register("verifier", "gym")
class GymVerifier:
    """Any Gymnasium env with a Box action space. Metric: mean episode return (higher is better).

    env_id: e.g. "Pendulum-v1"; env_kwargs: passed to gymnasium.make (e.g. {"g": 12.0}).
    Uses only gymnasium.make, env.reset(seed=...), env.step, env.action_space.
    """

    metrics = {"return": "max"}
    primary = "return"

    def __init__(self, env_id, env_kwargs=None, episodes=5, max_steps=None, seed_offset=0):
        """seed_offset: shifts every episode seed. Give held-out checks a large offset
        (e.g. 1000000) so they never reuse a start state the tuning runs saw."""
        self.seed_offset = int(seed_offset)
        import gymnasium as gym

        self.gym = gym
        self.env_id, self.env_kwargs = env_id, dict(env_kwargs or {})
        self.episodes, self.max_steps = episodes, max_steps
        self.name = f"gym/{env_id}/{self.env_kwargs}/seeds+{self.seed_offset}"

    def evaluate(self, policy, seeds):
        out = []
        for s in seeds:
            env = self.gym.make(self.env_id, **self.env_kwargs)
            lo, hi = env.action_space.low, env.action_space.high
            rets = []
            for ep in range(self.episodes):
                key = np.random.SeedSequence([self.seed_offset, int(s), ep]).generate_state(1, np.uint64)[0]
                obs, _ = env.reset(seed=int(key))
                total, t, done = 0.0, 0, False
                while not done:
                    a = np.clip(policy.act(np.asarray(obs, float)), lo, hi)
                    obs, r, term, trunc, _ = env.step(a.astype(env.action_space.dtype))
                    total += float(r)
                    t += 1
                    done = term or trunc or (self.max_steps is not None and t >= self.max_steps)
                rets.append(total)
            env.close()
            out.append({"return": float(np.mean(rets))})
        return out
