# Agentic Robotics: weight change pipeline

A small, runnable pipeline for changing a robot policy's weights on purpose and
checking that the change really helps:

```
propose an edit -> apply it to a copy of the weights -> test before and after on the
same seeds -> keep it only if the gain beats the noise -> log everything -> repeat
-> check once at the end on held-out seeds and a second simulator
```

It copies the shape of AgentMimic (arXiv 2612.12289), where LLM agents edited the
weights of a humanoid tracking policy to move it from one robot to another without
gradient training. It adds what AgentMimic did not report: many seeds, paired tests,
a held-out check the acceptance step never sees, a second simulator, and baselines
(no edit, random edits, ordinary fine-tuning).

Everything here runs on a laptop CPU. No GPU is needed for the demos.

## Quick start

```bash
pip install -r requirements.txt            # numpy, pytest; gymnasium, torch, matplotlib optional
python -m wsp_lab.train_source             # train the toy source policy (about 15 s)
python -m wcp.run --config configs/toy_arm.json --out outputs/toy_arm_run
python -m pytest -q tests                  # 13 tests
python -m wcp.run --list                   # every plug-in you can use in a config
```

Full studies with tables and plots:

```bash
python experiments/toy_arm_suite.py --runs 3      # about 8 min on 4 CPU cores
python examples/train_pendulum_torch.py           # needs torch + gymnasium
python experiments/pendulum_suite.py --runs 3     # about 3 min
```

## What is in the repo

| Path | What it is |
|---|---|
| `wcp/` | The pipeline. `pipeline.py` is the loop (read it first, it is short). |
| `wcp/adapters/` | How the pipeline sees a policy: numpy MLP, or any PyTorch `nn.Module`. |
| `wcp/edits.py` | Edit operations: output scale, input offset/scale, least-squares output map, weight scale/add, unit ablation, bundles, and a fine-tuning baseline. |
| `wcp/proposers.py` | Where edits come from: a claims file (you or Claude Code write it), a grid search, random blind edits. |
| `wcp/verifiers.py` | How edits are tested: the toy arm, or any Gymnasium env. |
| `wcp/rules.py` | Keep or reject: paired test over seeds with guard metrics, and a weak rule for ablations. |
| `wcp/report.py` | Builds markdown tables and plots from run logs. |
| `wsp_lab/` | The toy 2-link arm: source robot, bigger/weaker target robot, and a second target simulator. |
| `configs/`, `claims/` | Every run is a config file plus a claims file. Each run saves its config next to its log. |
| `experiments/` | Scripts that run every condition with several run seeds and build the report. |
| `results/` | Reports from the runs below, made by `wcp.report`. |
| `docs/` | How to extend the pipeline, the checked paper catalog, related work, and a VLA / WAM plan. |

## Results so far (real output, run on 13 Dec 2026, 4-core CPU)

Toy arm, held-out test tasks and held-out noise seeds, 3 runs per condition, mean +- std
across runs. Lower error is better. Full tables: `results/toy_suite/report.md`.

| condition | target robot error | second simulator error | source robot error | weights changed |
|---|---|---|---|---|
| no edit | 0.160 +- 0.001 | 0.195 +- 0.003 | 0.032 +- 0.001 | 0% |
| claims + gain search (strict rule) | 0.040 +- 0.000 | 0.078 +- 0.001 | 0.132 +- 0.000 | 0% (64 numbers in added layers) |
| 30 random weight edits (strict rule) | 0.145 +- 0.006 | 0.178 +- 0.007 | 0.048 +- 0.012 | 2.79% |
| 30 random weight edits (weak rule) | 0.143 +- 0.007 | 0.176 +- 0.008 | 0.060 +- 0.014 | 4.36% |
| fine-tune all weights (same target model, 20 epochs) | 0.070 +- 0.002 | 0.129 +- 0.002 | 0.125 +- 0.003 | 100% |

Pendulum (PyTorch MLP trained at gravity 10, tuned at gravity 14, Gymnasium
`Pendulum-v1`), held-out episode seeds, 3 runs. Higher return is better.
Full tables: `results/pendulum_suite/report.md`.

| condition | g = 14 (tuned on) | g = 13 | g = 10 (original) |
|---|---|---|---|
| no edit | -941.0 +- 27.6 | -163.5 +- 6.2 | -141.2 +- 7.4 |
| gain and input-scale edits | -173.7 +- 5.6 | -163.3 +- 6.5 | -142.1 +- 6.5 |
| 20 random weight edits (strict rule) | -777.9 +- 126.5 | -358.1 +- 277.0 | -342.0 +- 283.1 |

What these show, and what they do not:
- Small, explained edits beat ordinary fine-tuning here, but the fine-tuning budget
  (4000 samples, 20 epochs) was chosen by me and not tuned. A larger budget may close the gap.
- Random weight edits can pass a strict rule on the tuning simulator and still hurt
  other conditions (pendulum at g = 10 and 13). This is why the held-out and
  second-simulator checks matter.
- Edits that help the target robot hurt the source robot. The edited policy is a new
  policy for the new robot, not a shared one.
- These are toy problems. Nothing here shows the same holds for a VLA or a humanoid.

## Where to plug in your own ideas

See `docs/pipeline.md`. In short, write one class or function, add one decorator,
and name it in a config: a new proposer (for example an LLM agent), a new edit
operation, a new verifier (Isaac Lab, MuJoCo, a real-robot trial script) or a new
acceptance rule.

## What was not run here

- No GPU, Isaac Lab, MuJoCo humanoid, VLA or real robot was used. The plan in
  `docs/plan-vla-wam.md` says what would be needed.
- AgentMimic's own repository was not run here (it needs the SONIC and GMR assets).
