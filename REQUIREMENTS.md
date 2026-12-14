# Requirements

What this pipeline must do, and how each point is checked. One command checks all of them:

```bash
python scripts/check_requirements.py            # about 3 to 5 minutes on a 4-core laptop CPU
python scripts/check_requirements.py --rerun    # also re-runs both comparisons first (about 30 minutes)
```

It prints one line per requirement with PASS or FAIL and the measured value, and exits
with code 1 if anything fails. Without `--rerun` the result checks (R9 to R15) read the
saved runs in `results/`; with `--rerun` they are made fresh.

"Default method" means `configs/toy_arm.json` on the toy arm and `configs/pendulum.json`
on the pendulum. A "run" is one full pipeline run with its own seeds (seed_base = 100 x run index).
"Paired" means the same run index is compared, so run-to-run noise cancels.

## Setup and code

| id | requirement | how it is checked | pass if |
|---|---|---|---|
| R1 | Every dependency is pinned | reads `requirements.txt` | every line has `==` |
| R2 | Enough seeds, and held-out checks have their own seeds | reads `configs/toy_arm.json` and `configs/pendulum.json` | `seeds` >= 8, final checks exist, and no final check shares a seed offset with tuning, gate or validation |
| R3 | Tests pass | `pytest -q tests` | exit code 0 |

## One run (made fresh every time on the toy arm)

| id | requirement | how it is checked | pass if |
|---|---|---|---|
| R4 | Reproducible | runs `configs/toy_arm.json` twice | final-check numbers identical and the edited weights files have the same sha256 |
| R5 | The acceptance step never sees the held-out set | the run records every verifier and seed it used before the final checks (`seeds_used_before_final` in `summary.json`) | no test-split verifier and no final-check verifier appears in that list |
| R6 | Every edit is logged and the log is complete | reads `log.jsonl`, then rebuilds the policy from the start file plus the logged kept edits (`python -m wcp.replay`) | every claim has id, op, args, before, after, decision, kept; rebuilt and saved policy differ by < 1e-9 |
| R7 | Every edit can be undone | replays with all kept edits dropped; hashes the start weights file before and after | same actions as the start policy, start file unchanged |
| R8 | Runs on a CPU, no GPU | runs with `CUDA_VISIBLE_DEVICES` empty and times it | finishes in under 5 minutes |

## Results (10 runs per condition, paired across runs)

T = toy arm (error, lower is better), P = pendulum (return, higher is better).
"Held-out target" is the final check on the target robot: toy arm test tasks
(300 tasks, never used while tuning), or pendulum g = 14 episodes with seed offset 2000000.

| id | requirement | pass if |
|---|---|---|
| R9 | Enough evidence | >= 10 runs of the default method, >= 8 seeds per check |
| R10 | Beats doing nothing | default method vs the start policy on held-out target: paired gain > 2 SE |
| R11 | Beats blind random edits | default method vs 30 (toy) or 20 (pendulum) random weight edits under the same rule: paired gain > 2 SE |
| R12T | Holds in a second simulator | toy arm second simulator (actuation delay, more noise, weaker motors): paired gain vs no edit > 2 SE |
| R12P | Does not break a nearby robot | pendulum at g = 13 (not used while tuning): paired gain vs no edit >= -2 SE (equal counts as not worse) |
| R13 | Not worse than the old method (v1, before Dec 14) | paired gain vs v1 >= -2 SE on held-out target |
| R14 | Not worse than ordinary fine-tuning | paired gain vs fine-tuning all weights to the same target model >= -2 SE on held-out target |
| R15 | Error bars reported | both `report.md` files give mean +- std across runs |

## What these requirements do NOT cover

- A real robot, a humanoid, a VLA or a WAM. Both benchmarks are small CPU problems.
- AgentMimic's own release edit. Its model files come from huggingface.co, which this
  build machine could not reach, so it was not run.
- Speed of improvement per robot trial on hardware.
