# What in your other repos this pipeline can use (checked 14 Dec 2026)

I read the repos that Claude can see on your GitHub account. Only what is relevant here.

| repo | what is in it | use for this pipeline |
|---|---|---|
| AmbarishGK/AgentMimic (fork, 1 commit "Initial release of AgentMimic") | The paper's code. `scripts/build_h2_policy.py` loads NVIDIA SONIC (G1) from two ONNX files, applies the edits in `agentmimic/edits/` and writes `outputs/h2_policy.npz` and `outputs/h2_gains.json`. Needs numpy, mujoco, onnx. | Its main tool, `edits/fits.py` (`fit_pinned_features`): add new SiLU units with random input weights and solve only their readout by ridge least squares, with an equality constraint that pins the value and slope at the standing pose. `fit_residual_units` in `wcp/edits.py` is this idea without the pin. Its release edit (`edits/h2_release.py`) is a fixed list of tuned numbers; `coordinate_search` tunes numbers like these. |
| AmbarishGK/konjam-robotics (private) | Konjam Guard: an MCP server with a safety layer (joint and speed limits from `config/limits.toml`), a mock backend and a ROS2 backend, with tests. | The safety layer for any real-robot verifier: an edited policy should go through Konjam Guard limits before it moves hardware. Not wired in yet. |
| AmbarishGK/yugam | MuJoCo arm harness, safety guard, run memory, LeRobot-style dataset export. | A MuJoCo verifier for arm tasks could reuse its harness. Not wired in yet. |
| AmbarishGK/AUA, AmbarishGK/Robot-arm-teleop | Empty (no commits). | Nothing yet. |
| AmbarishGK/robot-resources | README only. | Nothing yet. |
| AmbarishGK/GR00T-WholeBodyControl, WBC-AGILE, soma-retargeter (forks) | Not read in detail. GR00T-WholeBodyControl holds the G1 model files that AgentMimic needs. | Needed to run AgentMimic's real edit. |

## Can AgentMimic's real edit run here?

Not on this build machine. Its model files come from huggingface.co (`nvidia/GEAR-SONIC`),
and that site is blocked from here. The edit itself is numpy and should run on a CPU.
The repo has no evaluation script: it writes the edited weights, but scoring them needs
SONIC's deploy runtime and motion data in MuJoCo. To try it on your laptop:

```bash
cd AgentMimic
pip install -r requirements.txt
hf download nvidia/GEAR-SONIC model_encoder.onnx model_decoder.onnx --local-dir assets/sonic
git clone https://github.com/NVlabs/GR00T-WholeBodyControl third_party/GR00T-WholeBodyControl
git clone https://github.com/QinnyuLan/GMR_unitree_h2 third_party/GMR_unitree_h2
python scripts/build_h2_policy.py
```

These steps are copied from its README. I have not run them.
