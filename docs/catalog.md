# Catalog: ways robot policies change their weights to get better

Rules for this list:
- An entry is here only if I read the paper itself (or, where marked, only a release page).
- "Paper says" is the authors' claim. "My reading" is mine.
- Main catalog: code is released and the evidence has a real robot or several seeds.
- Everything else goes in "Not yet replicable", with the reason.
- Checked on 13 Dec 2026. Releases change; check the links again before you rely on them.

## Main catalog

### DSRL: Diffusion Steering via RL
- Paper: Wagenmaker et al., "Steering Your Diffusion Policy with Latent Space Reinforcement Learning", arXiv 2506.15799 (Jun 2025), CoRL 2025.
- What changes: the base diffusion or flow policy is frozen. A small actor learns which input noise to feed it. RLinf's DSRL example lists about 500K trainable parameters.
- Code: https://github.com/nakamotoo/dsrl_pi0 (MIT, JAX, pi0 via openpi; LIBERO, ALOHA sim, real Franka). Also an RLinf example for pi0 on LIBERO-Spatial.
- Hardware, paper says: real pi0 runs trained on an RTX 3070 with 8 GB, with pi0 itself on a remote server; WidowX runs on an RTX 4090; sim on an A5000.
- Evidence, paper says: sim 5 seeds with 1 standard error (online), 4 seeds (offline), 3 seeds (pi0 sim). Real pi0-DROID on Franka: toaster 5/20 to 18/20 in 80 episodes; spoon on plate 15/20 to 19/20 in 65 episodes. Real Franka diffusion policy: 2/10 to 9/10 in about 40 episodes.
- My reading: one training run per real task, no error bars on real results. Small trial counts. Still the strongest cheap option: it needs no change to the big model and ran on an 8 GB GPU.
- Verdict: best fit for your laptop and for pi0 or SmolVLA style flow and diffusion heads.

### HIL-SERL: human-in-the-loop sample-efficient RL
- Paper: Luo, Xu, Wu, Levine, arXiv 2410.21845 (Oct 2024, v3 Mar 2025).
- What changes: a small RL policy and critic trained online on the real robot, starting from 20 to 30 demos, with a human taking over through a SpaceMouse when needed.
- Code: project page https://hil-serl.github.io/ ; LeRobot has its own implementation, and its guide names SO-100 and SO-101 (https://huggingface.co/docs/lerobot/hilserl).
- Hardware, paper says: one RTX 4090.
- Evidence, paper says: 11 real tasks, 100 trials each, 100% success after 1 to 2.5 hours of training (timing belt took 6 hours). Behavior cloning averaged 49.7%.
- My reading: strong real-robot results with many trials, but no seeds or error bars, one run per task, little scene variation. It trains a small policy, not a VLA.
- Verdict: the most direct path to real RL on SO-101 today, through LeRobot.

### SimpleVLA-RL
- Paper: Li et al., arXiv 2509.09674 (Sep 2025), ICLR 2026.
- What changes: all weights of OpenVLA-OFT, with GRPO and a 0/1 success reward.
- Code: https://github.com/PRIME-RL/SimpleVLA-RL (MIT). Supports OpenVLA-OFT and OpenVLA. pi0 is only a roadmap item. SFT checkpoints are linked; RL checkpoints are not.
- Hardware, release says: 8 x A800 80 GB.
- Evidence, paper says: LIBERO 91.0 to 99.1 average; one-demo SFT 48.9 to 96.9; RoboTwin 2.0 38.3 to 68.8. Real AgileX Piper, policy trained only in sim: 17.5 to 38.5 average over 4 tasks, 50 trials each.
- My reading: sim tests were "run three times" but no variance is reported. The text and table disagree on two real-robot numbers.
- Verdict: good evidence that RL lifts a VLA a lot in sim. Needs a GPU server, not a laptop.

### WMPO: RL for a VLA inside a learned video world model
- Paper: Zhu et al., arXiv 2511.09515 (Nov 2025), ICLR 2026.
- What changes: OpenVLA-OFT weights, with GRPO on rollouts imagined by a video world model (OpenSora based). The world model is also fine-tuned on the policy's own rollouts.
- Code: https://github.com/WM-PO/WMPO (Apache-2.0). Training code, per-task world models, reward models, VLA checkpoints and data (364 GiB checkpoints, 530 GiB data, per the README).
- Hardware, paper says: 8 H100 for SFT, 32 H100 for world model and policy training.
- Evidence, paper says: MimicGen 4 tasks, 33.6% to 57.6% mean (128 start states per task). Real Cobot Mobile ALOHA peg task: 53% to 70% over 30 trials.
- My reading: no seeds or error bars; one real task; 30 trials. But it is the most complete open release of "RL inside a world model" I found.
- Verdict: the reference to copy for world-model RL; far beyond laptop compute.

### Robometer: a general reward model
- Paper: Liang et al., arXiv 2603.02115 (Mar 2026, v2 May 2026), RSS 2026.
- What it is: a Qwen3-VL-4B based model that predicts task progress and success from video. It does not change a policy itself; it gives the reward that RL methods need.
- Code and weights: https://robometer.github.io/ ; in LeRobot as `lerobot/Robometer-4B` (inference only).
- Evidence, paper says: with DSRL on real pi0-DROID, 20% to 85% (single stage) and 20% to 70% (two stage), 20 trials each. Offline RL on SO-101 data: 2.4x over the best baseline. Sim ablation: 5 seeds with std.
- My reading: real-robot numbers are single runs of 20 trials. I did not read the appendix with the DreamZero model-based RL result, so I leave that claim out.
- Verdict: use it when you have no success detector; it was already tested with DSRL and on SO-101 data.

## World-action models (WAM) you can start from

These are base models, not weight-change methods. They matter for the WAM plan.

| model | release | size / hardware | evidence | note |
|---|---|---|---|---|
| UWM, Zhu et al., arXiv 2504.02792 (RSS 2025) | code https://github.com/WEIRDLabUW/unified-world-model ; LIBERO-90 and DROID checkpoints (Google Drive) | 12-layer, 768-wide diffusion transformer; DROID pretraining 24 h on 4 A100 | LIBERO 3 seeds with confidence intervals; real Franka, 50 inits x 3 attempts | smallest open WAM I found; no license shown on the repo page |
| Cosmos Policy, Kim et al., arXiv 2601.16163 | code https://github.com/NVlabs/cosmos-policy ; LIBERO, RoboCasa, ALOHA and ALOHA planning checkpoints on Hugging Face | 2B; inference 6.0 to 8.9 GB; training 8 to 64 H100 | LIBERO 98.5% (3 seeds), RoboCasa 67.1% (3 seeds), ALOHA 93.6 over 101 trials; planning from its own rollouts +12.5 points on 2 ALOHA tasks | NVIDIA non-commercial license: check before company use |
| DreamZero (arXiv 2602.15922) | https://github.com/dreamzero0/dreamzero (Apache-2.0), 14B DROID and AgiBot checkpoints, LoRA scripts | inference needs 2+ large GPUs (tested GB200, H100) | I read the release README only, not the paper's results | too big for a laptop |
| OpenWAM, Yu et al., arXiv 2610.07922 | https://github.com/OpenWAM/OpenWAM ; video pretraining weights only | 5B video + 2B action; pretraining 14 days on 32 B200 | LIBERO 98.6%; real dual Franka about 92% over 3 tasks | no RL; no policy checkpoints listed |

## Not yet replicable

| work | why it is here | what it claims (paper says) |
|---|---|---|
| AgentMimic, arXiv 2612.12289 (Dec 2026) | code is MIT at github.com/jasoon-chen/AgentMimic, but one run, MuJoCo only, no error bars, real H2 shown only in videos, no outside replication | LLM agents edit 7.1% of SONIC's weights; H2 return 0.795 vs 0.758 for the best trained baseline |
| pi*0.6 / RECAP, arXiv 2511.14759 | no code or weights | throughput more than doubled on laundry and espresso; standard error bars in figures |
| RL Token, arXiv 2604.23073 (Physical Intelligence) | no code stated; no seeds or error bars | screw insertion 20% to 65%; up to 3x faster on the hardest phase |
| PLD (probe, learn, distill), arXiv 2511.00091 | no code repo, only a project page | LIBERO about 99% with OpenVLA; real Franka cube pick 30/30; RL curves 3 seeds with 95% CI |
| Self-Improving Embodied Foundation Models, arXiv 2509.15155 (NeurIPS 2025) | no code or weights; TPU scale | real LanguageTable about 62% to 87% with about 3% extra episodes |
| World-VLA-Loop, arXiv 2602.06508 | repo says code "In preparation" | real Franka 13.3% to 50.0% and 26.7% to 53.3% after two loops, 30 trials |
| RIPT-VLA, arXiv 2505.17016 | sim only; project page links no code (checkpoints appear on Hugging Face under tanshh97/RIPT_VLA, which I did not open) | QueST LIBERO 82.7 to 93.6; one-demo LIBERO-LONG 4% to 97% |
| WAM-RL, arXiv 2606.17906 | no code; sim only; no seeds | LIBERO-Object 68% to 82%; 8 A800 for 8 h |
| HINT-WAM, arXiv 2611.24789 | no code link; sim only; one training seed | Fast-WAM LIBERO-90 78.9% (SFT) to 85.2%; 8 A5000; gains on RoboTwin not significant per the authors |

## Second GitHub search (14 Dec 2026)

I searched for working code on: RL fine-tuning of VLAs, residual and low-rank edits on a frozen policy,
test-time adaptation, model editing (ROME or MEMIT style) used for control, and weight-space learning.
Only repos and pages I opened are in the table. Star counts are from the page as I read it on
14 Dec 2026 (some pages were cached copies). "Last commit" says "not shown" where the page I read
did not show a date. CPU means "can the main part run without a GPU", from the README, not from my own run.

| repo | stars | license | last commit | CPU? | released model, how to run | verdict |
|---|---|---|---|---|---|---|
| RLinf/RLinf | about 5.5k | Apache-2.0 | not shown (772 commits) | not stated; built for GPU clusters | VLA examples (pi0, pi0.5, OpenVLA-OFT, GR00T) with PPO, GRPO, SAC, DSRL; Docker image and PyPI package | best single framework for VLA RL fine-tuning, including the DSRL example already in this catalog; needs GPUs |
| ankile/robust-rearrangement (ResiP, arXiv 2407.16677) | 266 | MIT | not shown (1,343 commits) | no; IsaacGym, Python 3.8 | base behavior-cloning checkpoints on S3; `python -m src.train.residual_ppo ...` | residual PPO on a frozen diffusion policy. Paper says peg task 5% to 99%. Same idea as our `fit_residual_units` (a small learned add-on, base frozen), trained with RL instead of a fitted teacher |
| amazon-far/residual-offpolicy-rl (ResFiT, arXiv 2509.19301) | 155 | no license file named on the page | not shown (7 commits) | no; CUDA | no released checkpoints; robosuite and DexMimicGen tasks | residual TD3 on an ACT base, also on a real humanoid. Good method, but no checkpoints, so not replicable on a laptop |
| CuboiLeo/SuperMimic-Reproduced | 320 | MIT | not shown (7 commits) | not stated (runs on mjlab with MuJoCo Warp); training used 4x RTX 5090 for 7.1 h | checkpoint e8-boneseed-100k (223 MB); `scripts/eval_benchmark.py` | an outside reproduction of SuperMimic, one of AgentMimic's baselines. It matched one number (BONES-SEED 0.930 vs paper above 0.90) and missed another (LAFAN1 0.56 to 0.59 vs 0.82). Useful as an eval template and as a warning: reproductions do not always match |
| meetsitaram/sonic-x2 | 76 | none shown | not shown (16 commits) | yes: `scripts/eval_x2_mujoco_onnx.py` plays ONNX policies in MuJoCo on CPU at 50 Hz | SONIC moved to the AgiBot X2 by fine-tuning and by a frozen G1 core plus LoRA; `./install.sh`, `./play_*.sh` | closest public example of moving SONIC to another humanoid, and a CPU eval player we can copy for an AgentMimic eval |
| Policy Decorator (project page policydecorator.github.io) | - | - | - | - | page only; I could not open the code repo (fetch limit), so no verdict on the code | residual policy on a frozen base with a bounded residual and slow growth; listed for later |
| Make-An-Agent (Hugging Face cheryyunl/Make-An-Agent) | GitHub repo about 50 per a listing site; I did not open the GitHub code | apache-2.0 (model page) | listing says Jul 2024 | not stated | autoencoder.pt, behavior_embedding.pt, model-best.pt | weight-space learning: a diffusion model writes policy weights from a behavior embedding. Real weight generation, but older and sim only; not added |

Searched and found nothing to list:
- Test-time RL for VLAs (arXiv 2601.06748): no code link found.
- ROME or MEMIT style model editing used for robot control: no repo found.

What went into the pipeline from this search and the AgentMimic reading:
- `fit_pinned_units` (new edit): AgentMimic's pinned fit. It fits a small add-on network like
  `fit_residual_units`, but forces the edited policy to keep the same action and the same slope
  (Jacobian) at one chosen rest state. Results in README, "AgentMimic ideas tested".
- `all_means_better` (new rule): AgentMimic's keep rule (keep an edit if the main metric mean is better
  and no other mean is worse). Kept as an option to compare with our paired test over seeds.
- `limits` (new config key): a cap on how much an edit may change the actions before it is tested.
- Not added: residual RL (ResiP, ResFiT). Our fitted add-on already covers "small add-on on a frozen
  base"; RL training needs a GPU simulator.
