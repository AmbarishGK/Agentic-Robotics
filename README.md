# Agentic Robotics: weight change pipeline

A small, runnable pipeline for changing a robot policy's weights on purpose and
checking that the change really helps:

```
propose an edit -> apply it to a copy of the weights -> test before and after on the
same seeds -> keep it only if the gain beats the noise (and a held-out gate does not
get worse) -> log everything -> repeat -> check once at the end on held-out seeds and a
second simulator
```

It copies the shape of AgentMimic (arXiv 2612.12289), where LLM agents edited the
weights of a humanoid tracking policy to move it from one robot to another without
gradient training. It adds what AgentMimic did not report: many seeds, paired tests,
held-out checks the acceptance step never sees, a second simulator, and baselines
(no edit, random edits, ordinary fine-tuning).

Everything here runs on a laptop CPU. No GPU is needed.

## Quick start (one command)

```bash
git clone -b wsp-lab-agentmimic https://github.com/AmbarishGK/Agentic-Robotics.git
cd Agentic-Robotics
./reproduce.sh            # quick check
./reproduce.sh --full     # also reruns every method 10 times and checks the means (about 25 min more)
```

`reproduce.sh` does everything in order and prints a numbered message for each step:
checks Python (3.10 or newer), makes `.venv`, installs the pinned packages, checks the
installed versions, runs the tests, trains both start policies, runs the default edit on
the toy arm and on the pendulum, compares the new numbers with `expected/expected.json`
(with a tolerance), and checks the saved results against `REQUIREMENTS.md`. It ends with a
PASS/FAIL line per step and the list of output folders. The full log is
`outputs/reproduce/reproduce.log`. Real output from a fresh clone is in
"Checked from a fresh clone" below.

Tolerance: on the pinned versions the numbers come out exactly the same. Other CPUs can
change the last digits, so each number may differ by 2% (quick) or 5% (full means), with a
small absolute floor. The tolerances are written in `expected/expected.json`.

The install downloads about 3 GB the first time, because the torch wheel on PyPI includes
CUDA libraries. On a slow link, install the CPU wheel first:
`pip install torch==2.15.0 --index-url https://download.pytorch.org/whl/cpu`
(not tested here, because that site was blocked from the build machine).

`run_all.sh` is the older, shorter version (toy arm only, no number check).

Step by step instead:

```bash
pip install -r requirements.txt
python -m wsp_lab.train_source                                    # toy source policy, about 15 s
python -m pytest -q tests                                         # 21 tests
python -m wcp.run --config configs/toy_arm.json --out outputs/toy_arm_run   # one edit run
python -m wcp.replay outputs/toy_arm_run                          # rebuild it from the log
python scripts/check_requirements.py                              # pass/fail table
python -m wcp.run --list                                          # every plug-in you can use
```

The pendulum benchmark needs a PyTorch policy first:

```bash
python examples/train_pendulum_torch.py --out outputs/pendulum_policy.pt   # about 1 min
python -m wcp.run --config configs/pendulum.json --out outputs/pendulum_run
```

Full comparisons (every method, 10 runs each, with tables and plots):

```bash
python experiments/compare_methods.py --bench toy --runs 10 --out results/compare_toy
python experiments/compare_methods.py --bench pendulum --runs 10 --out results/compare_pendulum
```

## Checked from a fresh clone (14 Dec 2026)

Fresh `git clone` of commit f723dfd into a new folder, then `./reproduce.sh`, on a 4-core
Linux CPU with Python 3.13.18. Real output, total 5 min 26 s (the install took 109 s from
a warm download cache; a first install also downloads about 3 GB):

```
================ SUMMARY ================
  PASS  Python is 3.10 or newer                                      0s
  PASS  Make virtual environment .venv                               2s
  PASS  Install pinned packages (requirements.txt)                   109s
  PASS  Installed versions match the pins                            0s
  PASS  Unit tests (pytest)                                          32s
  PASS  Train toy arm start policy -> outputs/source_policy.npz      19s
  PASS  Train pendulum start policy -> outputs/pendulum_policy.pt    5s
  PASS  Toy arm: default weight edit run, then replay                35s
  PASS  Pendulum: default weight edit run                            30s
  PASS  New numbers match expected/expected.json                     0s
  PASS  Saved results meet REQUIREMENTS.md                           94s

RESULT: PASS. Every step worked and every number is inside its tolerance.
```

The number check from that run (the new numbers came out exactly the same as the saved ones):

```
number                                              |   expected |        got |      diff |  allowed | result
toy_arm: toy_arm/target/test/seeds+2000000          |     0.0402 |     0.0402 |   +0.0000 |   0.0020 | PASS
toy_arm: toy_arm/target_sim2/test/seeds+2000000     |     0.0749 |     0.0749 |   +0.0000 |   0.0020 | PASS
toy_arm: toy_arm/source/test/seeds+2000000          |     0.1236 |     0.1236 |   +0.0000 |   0.0025 | PASS
pendulum: gym/Pendulum-v1/{'g': 14.0}/seeds+2000000 |  -202.3410 |  -202.3410 |   +0.0000 |   4.0468 | PASS
pendulum: gym/Pendulum-v1/{'g': 13.0}/seeds+2000000 |  -181.3338 |  -181.3338 |   -0.0000 |   3.6267 | PASS
pendulum: gym/Pendulum-v1/{'g': 10.0}/seeds+2000000 |  -153.7035 |  -153.7035 |   -0.0000 |   3.0741 | PASS
```

Then `./reproduce.sh --full` in the same folder: every step PASS, the 10-run rerun of every
method took 23 min, and all 57 means matched the saved results (57 of 57). Total 26 min 48 s.

To see a FAIL, change one number in `expected/expected.json` and run again. I checked the
number check script this way: it printed "5 of 6 numbers match" and exited with code 1, which
makes that step and the final line FAIL.

## Inputs and outputs

One run is one command: `python -m wcp.run --config CONFIG.json --out RUN_DIR`.

### What goes in

| input | file and format | example |
|---|---|---|
| Start policy | Toy arm: `.npz` written by `wsp_lab.policy.Policy.save` (arrays `core_i_W`, `core_i_b`, plus `pre`, `post` and `branch` arrays that edits add). Pendulum: `.pt` file of a whole `torch.nn.Module` (`torch.save(module, path)`). | `outputs/source_policy.npz`, `outputs/pendulum_policy.pt` |
| Config | JSON. Names the policy adapter and path, the context, the proposer, the verifier, the rule, `seeds`, `seed_base`, the optional `gate`, `validation` and `final_checks`. | `configs/toy_arm.json`, `configs/pendulum.json` |
| Claims (optional) | JSON list. Each claim has `id`, `claim` (plain-English reason), `op` (edit name) and `args`. `"$name"` in args is filled from the context. | `claims/toy_arm_v2_c2.json` |
| Context | Python class named in the config. Gives edits outside knowledge: robot description numbers and a teacher (a model of the target robot) for fitted edits. | `toy_arm`, `pendulum` in `wcp/contexts.py` |
| Simulator | Toy arm: the 2-link arm in `wsp_lab/` (source, target, and a second target simulator). Pendulum: Gymnasium `Pendulum-v1` at a chosen gravity. | `"verifier": {"type": "toy_arm", "arm": "target"}` |
| Seeds | `seeds` (how many, at least 8), `seed_base` (first run seed), and a `seed_offset` per verifier. Each offset is its own random stream, so tuning, selection, gate, validation and final checks never share a seed. | offsets 0, 500000, 3000000, 1000000, 2000000 |

The policy itself: toy arm observation is 4 numbers (two joint angles, goal x, goal y),
action is 2 joint speed commands. Pendulum observation is (cos angle, sin angle, angular
speed), action is 1 torque.

### What each stage does with it

| stage | takes | gives |
|---|---|---|
| propose | the current policy and the log so far | one claim at a time: an edit name and its arguments |
| apply | the current policy, the claim, the context | an edited copy (the current policy is never changed in place) |
| verify | the copy and the current policy | per-seed metrics on the same seeds (toy: reach error and fails; pendulum: return) |
| accept | per-seed metrics before and after | keep or reject, with mean gain and its standard error, and gate results |
| report | the run folders | tables (mean +- std across runs) and plots |

### What comes out

In `RUN_DIR/` after one run:

| file | format | what is in it |
|---|---|---|
| `edited_policy.npz` or `.pt` | same format as the start policy, plus the added layers and units | the final policy; load it with the same adapter |
| `log.jsonl` | one JSON object per line | the start test, every claim (id, reason, op, args, edit info, before, after, gain, SE, gate, kept), validation, final checks |
| `summary.json` | JSON | kept edits, final checks (start vs end, mean and std), share of trained weights changed, added numbers, rollout sets used, every seed each verifier used before the final checks |
| `config.json` | JSON | an exact copy of the config used |

After `python -m wcp.report RUN_DIR [RUN_DIR ...] --out REPORT_DIR`:

| file | what is in it |
|---|---|
| `REPORT_DIR/report.md` | final-check table per method (mean +- std across runs), and every claim with its gain and 2 SE |
| `REPORT_DIR/*.png` | one bar chart per final check, start vs end, per method |

`scripts/check_requirements.py` prints a table with one line per requirement
(id, PASS or FAIL, measured value) and exits with code 1 if any fail.

## What is in the repo

| Path | What it is |
|---|---|
| `wcp/` | The pipeline. `pipeline.py` is the loop (read it first, it is short). |
| `wcp/adapters/` | How the pipeline sees a policy: numpy MLP, or any PyTorch `nn.Module`. |
| `wcp/edits.py` | Edit operations: output scale, input offset/scale, least-squares output map, added units fitted by least squares (`fit_residual_units`, and `fit_pinned_units` with AgentMimic's pin), weight scale/add, unit ablation, bundles, and a fine-tuning baseline. |
| `wcp/proposers.py` | Where edits come from: a claims file (you or Claude Code write it), a grid, `best_of` and `coordinate_search` (pick numbers on separate seeds), random blind edits. |
| `wcp/verifiers.py` | How edits are tested: the toy arm, or any Gymnasium env. |
| `wcp/rules.py` | Keep or reject: paired test over seeds with guard metrics, a weak rule, and AgentMimic's rule (`all_means_better`) for comparison. |
| `wcp/replay.py` | Rebuild an edited policy from its log, or rebuild it without some edits (undo). |
| `wcp/report.py` | Builds markdown tables and plots from run folders. |
| `wsp_lab/` | The toy 2-link arm: source robot, bigger/weaker target robot, and a second target simulator. |
| `configs/`, `claims/` | Every run is a config file plus a claims file. `*_v1.json` are the configs from before 14 Dec, kept for comparison. |
| `experiments/compare_methods.py` | Runs every method with several run seeds and builds the report. |
| `experiments/agentmimic_ideas.py` | Tests three AgentMimic ideas (pinned fit, its keep rule, an edit size cap) against our defaults. |
| `reproduce.sh`, `expected/`, `scripts/compare_expected.py` | One-command rebuild and number check (see Quick start). |
| `results/` | The comparison runs below (logs, summaries, configs and reports, without the policy files). |
| `scripts/check_requirements.py` | Checks `REQUIREMENTS.md` and prints the pass/fail table. |
| `docs/agentmimic-howto.md` | How to run AgentMimic yourself, and what I tested to make it better. |
| `docs/` | How to extend the pipeline, what was found in your other repos, the checked paper catalog, related work, and a VLA / WAM plan. |

## What changed on 14 Dec 2026

New ways to change weights:
- `fit_residual_units`: adds new units next to the network and solves only their output
  weights by least squares, so the policy moves toward a model of the target robot. This is
  the main tool in AgentMimic's code (`agentmimic/edits/fits.py`), without its pin constraint.
  It can also fit states the policy itself visits.
- `best_of` and `coordinate_search`: pick or tune numbers inside an edit on separate seeds,
  then let the rule test the pick on fresh seeds.
- A held-out gate inside the loop: an edit is also rejected if it makes a separate check
  worse (toy: separate gate tasks; pendulum: nearby robots at gravity 12 and 16).

Fixes found in review:
- Seed sets could overlap (the old scheme added offsets to seed numbers). Each verifier
  now has its own random stream.
- The gate and the validation step shared toy tasks. The gate now has its own tasks.
- Search proposers never saw the updated policy. Fixed.
- An edited PyTorch policy could not be loaded back. Fixed.
- Validation said "reverting" when nothing had been kept. Fixed.
- The run now stops if a final-check verifier was used during tuning.

All results below were re-run after these fixes.

## AgentMimic ideas tested (14 Dec 2026, later)

Three ideas from AgentMimic's code, tested on both problems, 10 runs each, paired on the same
seeds, held-out checks (details and the full table in `docs/agentmimic-howto.md`, Part C;
saved runs in `results/agentmimic_ideas_toy/` and `results/agentmimic_ideas_pendulum/`):

- Pinned fit (`fit_pinned_units`): no gain. Toy default search 0.0378 to 0.0376 error
  (z +0.7); pendulum g = 14 return -192.10 to -191.93 (z +1.1). Without search it was worse
  on the toy (0.0700 to 0.0722, z -2.0), because the pin costs fit quality.
- AgentMimic's keep rule (`all_means_better`): same result as ours on the defaults. On random
  edits it kept more edits, helped the target a little (z +3.4) and hurt the start robot more
  (z -3.9).
- An action-size cap of 5% (`limits`): protects the other robots but blocks the change the
  new robot needs (toy target z -2.3; pendulum target -747 to -953, z -2.8).

None of them helped on the robot being edited for, so no default changed. They stay as options.

## Results (real output, 14 Dec 2026, 4-core CPU, 10 runs per method)

Mean +- std across 10 runs. Each run has its own seeds; held-out checks use seeds and
tasks the tuning never saw. "Paired" compares the same run index, so run noise cancels.
Full tables and every claim: `results/compare_toy/report/report.md` and
`results/compare_pendulum/report/report.md`.

Toy arm, error on held-out test tasks (lower is better). The best possible here, an exact
inverse-kinematics controller for the target, scores about 0.028.

| method | target robot | second simulator | source robot |
|---|---|---|---|
| no edit | 0.161 +- 0.001 | 0.194 +- 0.001 | 0.031 +- 0.001 |
| v1 (before 14 Dec): claims + gain grid | 0.039 +- 0.001 | 0.077 +- 0.001 | 0.135 +- 0.000 |
| new default: claim + fitted units + gain search + gate | 0.038 +- 0.004 | 0.074 +- 0.002 | 0.125 +- 0.002 |
| fitted units + gain, no hand-written claims | 0.070 +- 0.005 | 0.116 +- 0.009 | 0.119 +- 0.003 |
| fine-tune all weights to the same target model | 0.066 +- 0.002 | 0.124 +- 0.002 | 0.126 +- 0.003 |
| 30 random weight edits, same rule | 0.136 +- 0.009 | 0.167 +- 0.010 | 0.072 +- 0.020 |

New default vs v1, paired over 10 runs:
- Target robot: 0.0391 to 0.0378, gain 0.0013, SE 0.0011, better in 8 of 10 runs. Not significant.
- Second simulator: 0.0769 to 0.0742, gain 0.0027, SE 0.0009, better in 8 of 10 runs. Significant (3 SE).
- Source robot: 0.135 to 0.125, so it harms the old robot less. Significant.
- Cost: 144 rollout sets per run instead of 88.

Pendulum, return on held-out episodes (higher is better). PyTorch MLP trained at gravity 10,
edited for gravity 14. Gravity 13 and 10 are never used while tuning.

| method | g = 14 (target) | g = 13 | g = 10 (original) |
|---|---|---|---|
| no edit | -963.6 +- 18.8 | -174.3 +- 5.8 | -152.0 +- 5.0 |
| v1 (before 14 Dec): gain and input-scale grids | -183.9 +- 8.4 | -173.7 +- 5.1 | -152.9 +- 6.2 |
| new default: v1 + gate on nearby robots (g = 12, 16) | -183.9 +- 8.4 | -173.7 +- 5.1 | -152.9 +- 6.2 |
| gain and input scale tuned together (search) | -183.2 +- 7.1 | -174.6 +- 6.3 | -209.7 +- 169.2 |
| fitted units to a g = 14 controller | -192.1 +- 9.8 | -177.2 +- 6.7 | -158.8 +- 4.8 |
| fine-tune all weights | -184.4 +- 6.8 | -175.8 +- 6.2 | -152.2 +- 5.1 |
| 20 random weight edits, plain rule | -747.2 +- 220.5 | -233.1 +- 177.0 | -213.4 +- 180.7 |
| 20 random weight edits + nearby-robot gate | -779.0 +- 221.4 | -174.2 +- 6.1 | -152.6 +- 5.5 |

What this shows, and what it does not:
- On the toy arm the new default is a little better than v1, but the gain is clear only in
  the second simulator. The target is already close to the best possible (0.038 vs 0.028).
- On the pendulum the new default gives the same result as v1: the gate passed every good
  edit. Its value shows with random edits: one plain run broke the g = 10 and g = 13
  robots, and none did with the gate (spread 180 down to about 6). Across 10 runs the mean
  difference is not significant (gain about 60, SE about 60), because only one run broke.
- The gain search broke the g = 10 robot in one of 10 runs. It had no nearby-robot gate,
  which is why the default keeps the gate.
- Fitted units (the AgentMimic-style edit) helped a lot on the toy arm, but with no
  hand-written claims they ended worse than v1 (0.070 vs 0.039). On the pendulum they were
  worse than simple gains (-192 vs -184).
- Small explained edits beat fine-tuning on the toy arm. The fine-tuning budget was chosen
  by me, not tuned, so a larger budget may close the gap.
- These are toy problems. Nothing here shows the same holds for a VLA or a humanoid.

## Requirements check (real output)

`python scripts/check_requirements.py`, run on 14 Dec 2026: 21 passed, 0 failed, 88 s.

| id | requirement | result | measured |
|---|---|---|---|
| R1 | dependencies pinned | PASS | 5 listed, none unpinned |
| R2 | >= 8 seeds, own seed offset for final checks | PASS | both configs OK |
| R3 | tests pass | PASS | 21 passed |
| R4 | same config and seeds give the same result | PASS | identical final checks, same weights sha256 |
| R5 | held-out set never used before the final check | PASS | no leaks |
| R6 | every edit logged, replay rebuilds the saved policy | PASS | max difference 0 |
| R7 | every edit can be undone, start file unchanged | PASS | max difference 0, same sha256 |
| R8 | one run on CPU only, under 5 min | PASS | 29 s |
| R9 | >= 10 runs, >= 8 seeds (toy, pendulum) | PASS | 10 runs, 8 seeds |
| R10 | beats no edit, > 2 SE (toy, pendulum) | PASS | toy gain 0.123 (SE 0.001); pendulum 780 (SE 6) |
| R11 | beats random edits, > 2 SE (toy, pendulum) | PASS | toy 0.098 (SE 0.004); pendulum 563 (SE 74) |
| R12 | second sim better (toy); g = 13 not worse (pendulum) | PASS | toy 0.120 (SE 0.001); pendulum +0.6 (SE 0.5) |
| R13 | not worse than v1 (toy, pendulum) | PASS | toy +0.0013 (SE 0.0011); pendulum identical |
| R14 | not worse than fine-tuning (toy, pendulum) | PASS | toy 0.028 (SE 0.002); pendulum +0.5 (SE 0.9) |
| R15 | error bars in reports | PASS | both reports |

R13 on the pendulum first failed because the check said "gain > -2 SE" and the two methods
gave identical numbers (0 > 0 is false). Identical means not worse, so the check is now
"gain >= -2 SE". That is the only change made after seeing a result.

## Where to plug in your own ideas

See `docs/pipeline.md`. In short, write one class or function, add one decorator,
and name it in a config: a new proposer (for example an LLM agent), a new edit
operation, a new verifier (Isaac Lab, MuJoCo, a real-robot trial script) or a new
acceptance rule.

## What was not run here

- No GPU, Isaac Lab, MuJoCo humanoid, VLA or real robot was used. The plan in
  `docs/plan-vla-wam.md` says what would be needed.
- AgentMimic's own edit was not run. Its model files come from huggingface.co, which the
  build machine could not reach. `docs/agentmimic-howto.md` has the commands to try it yourself
  (allow `huggingface.co` under Network access in a Claude cloud environment).
