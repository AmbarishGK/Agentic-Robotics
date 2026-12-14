# How to run AgentMimic yourself

AgentMimic (Chen, Nguyen, Wang, Seita, USC, arXiv 2612.12289, 8 Dec 2026) takes NVIDIA SONIC, a
humanoid whole-body controller trained on the Unitree G1, and edits its weights so it can control
the Unitree H2. No training is done: the weights are changed directly, by code that LLM agents wrote.

This guide has two parts:
- Part A: rebuild the released H2 policy from the authors' code (CPU only, no agents, no LLM cost).
- Part B: test it, and what you need to build yourself, because the release has no test script.
- Part C: what I tried to make it better, on the problems I can run here, with real numbers.

I could not run Part A in this cloud environment: the download from huggingface.co is blocked here
(the network proxy returns 403). So the commands below come from reading the code, not from a run.
Every place where I did not see something myself says so.

## What the release is

Sources I read: the paper (notes in our 13 Dec research doc), the upstream repo
github.com/jasoon-chen/AgentMimic, and your fork AmbarishGK/AgentMimic (same single commit,
b2baf96 "Initial release of AgentMimic").

- Upstream repo on 14 Dec 2026: 1 commit, MIT license, 0 open issues, 0 forks. No follow-up papers
  or outside replications found.
- What is in it: the final edits as plain Python (`agentmimic/edits/`), a build script, and the
  agent prompts (`prompts/`).
- What is NOT in it: the agent loop that searched for the edits, any test or evaluation script,
  motion data, the edited weights themselves, and an expected sha256 to compare your build with.
- So the release lets you rebuild the final H2 policy. It does not let you rerun the agent search
  or check the paper's numbers without writing your own test.

## Part A: rebuild the H2 policy

Hardware: any CPU. The build only loads two ONNX files and two MuJoCo robot models, then does
numpy math (no simulation, no GPU). I could not time it here.

Network: you need github.com and huggingface.co. In a Claude cloud environment, add
`huggingface.co` under Network access (github.com is usually allowed already). Hugging Face may
send the file through its own storage hosts; if the download still fails after that, the error
line names the host to add.

Step 1. Get the code and install (Python 3.10 or newer):
```
git clone https://github.com/AmbarishGK/AgentMimic
cd AgentMimic
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt          # numpy>=1.26, mujoco>=3.2, onnx>=1.16
pip install -U "huggingface_hub[cli]"    # gives the hf command
```

Step 2. Get SONIC and the two robot models:
```
hf download nvidia/GEAR-SONIC model_encoder.onnx model_decoder.onnx --local-dir assets/sonic
git clone https://github.com/NVlabs/GR00T-WholeBodyControl third_party/GR00T-WholeBodyControl
git clone https://github.com/QinnyuLan/GMR_unitree_h2 third_party/GMR_unitree_h2
```
- `nvidia/GEAR-SONIC`: the model weights are under the NVIDIA Open Model License (commercial use
  allowed with attribution, per the model page); the code is Apache-2.0.
- GR00T-WholeBodyControl gives the G1 model
  (`gear_sonic_deploy/g1/scene_29dof.xml`), Apache-2.0.
- GMR_unitree_h2 gives the H2 model (`assets/unitree_h2/physics_scene.xml`), MIT, 1 star. The
  README says the H2 model and settings come from the TRACE release. The repo's default branch is
  `dev`; the AgentMimic README does not pin a commit, so your H2 model may differ from the authors'.

Step 3. Build:
```
python scripts/build_h2_policy.py
```
Output, from the code:
- `outputs/h2_policy.npz`: the edited encoder and decoder weights (keys like `encoder.0.weight`,
  `decoder.0.weight`, and the quantizer values).
- `outputs/h2_gains.json`: joint names, PD gains (kp, kd), default pose, action scale, effort
  limits and gain scales for the H2.
- The script prints the file names, the parameter count, and `weights sha256 <digest>`. The
  authors did not publish the digest, so you cannot check your build against theirs. Write yours
  down so your own reruns can be checked.

The edits are applied in this order: reference_frame, exact_hip_map, exact_ankle_map,
lean_correction, ankle_damping (changes gains), ankle_roll_offset, time_scaling. The tuned numbers
are in `agentmimic/edits/h2_release.py` (for example time_scale 1.1976, leg_reference_scale 0.8984,
ankle_roll_offset 0.06, ankle_pitch_damping 1.25).

Robot caution: the H2 joint list in `agentmimic/robots.py` has 31 joints (legs, waist, head, arms,
wrists) and no gripper joints. Your H2 Plus with grippers is a different model. Expect to keep the
grippers out of the policy (hold them with their own controller) or to extend the joint list.

## Part B: test the policy (you have to build this part)

The paper's numbers (H2 normalized return 0.795, vs 0.758 for TRACE and 0.162 for unchanged SONIC)
come from one agent run, 190 tuning clips (LaFAN1 and AMASS) and a test on 67,953 held-out motions,
run once, with no error bars. The release has no script for this. To test it yourself:

1. Motions: SONIC was trained on Bones-SEED (Hugging Face `bones-studio/seed`).
   GR00T-WholeBodyControl has `download_from_hf.py --sample` for sample motions. Keep the motions
   you use for checking separate from any you use for tuning.
2. A player: load `h2_policy.npz` and run the encoder and decoder forward pass. The input layout is
   in `agentmimic/layout.py`: the encoder reads 10 future reference frames (positions, velocities,
   orientation); the decoder reads a 64-number token plus 10 past frames of angular velocity, joint
   positions, joint speeds, last action and gravity. Take the activation and quantizer steps from
   the ONNX graph. Apply `h2_gains.json` as the PD gains in MuJoCo.
   - A working CPU example of the same idea for another robot is
     `scripts/eval_x2_mujoco_onnx.py` in github.com/meetsitaram/sonic-x2 (SONIC on the AgiBot X2,
     MuJoCo, 50 Hz).
   - An eval script with a normalized return is `scripts/eval_benchmark.py` in
     github.com/CuboiLeo/SuperMimic-Reproduced.
3. Measure the same things the paper does: falls, tracking error, normalized return. Use several
   seeds and report mean and standard error. The paper's edit agent kept an edit only with fewer
   falls and smaller tracking error than the best so far, using at least 8 repeated rollouts.
4. Check a second simulator before a real robot (the 13 Dec doc suggests Isaac Lab; SONIC's own
   eval is `eval_agent_trl.py` in Isaac Lab).

Time and hardware for Part B: MuJoCo on CPU is enough for a few hundred motions. The full 67,953
motion test is large; I have no time number for it.

## Part C: can it be made better? What I tested

I cannot run SONIC here, so I took three ideas from AgentMimic's code and prompts and tested each
inside our wcp pipeline on the two problems that do run here (toy 2-link arm, PyTorch pendulum),
10 runs each, compared run by run on the same seeds, on held-out seeds. An idea counts as better
only if the gain is more than 2 standard errors. Script: `experiments/agentmimic_ideas.py`.
Saved results: `results/agentmimic_ideas_toy/`, `results/agentmimic_ideas_pendulum/`.

Three ideas, taken from AgentMimic:

1. Pinned fit (`fit_pinned_units`). AgentMimic's `fit_pinned_features` (in `agentmimic/edits/fits.py`)
   fits a small add-on network by least squares, but forces the result to be exact, in value and in
   slope, at one standing pose. I copied this into our fitted edit. The pin itself works (error
   about 1e-15), but it costs fit quality: with 32 add-on units the fit error went from 0.186 to
   0.227 (worse than no fit), while the unpinned fit gave 0.147. With 128 units: 0.104 vs 0.093.
2. AgentMimic's keep rule (`all_means_better`): keep an edit if the main mean is better and no
   other mean is worse, with no noise test. Ours (`paired_se`) needs the gain to beat 2 standard
   errors on paired seeds.
3. A size cap (`"limits": {"max_rel_action_change": 0.05}`): reject an edit before testing it if it
   changes the actions by more than 5% (RMS) on sample states. This is our version of "keep edits
   small"; AgentMimic changed 7.09% of SONIC's weights.

Results, 10 runs each, held-out seeds (toy: reach error, lower is better; pendulum: return,
higher is better). "z" is the paired gain over its standard error; better than 2 counts as real.

| idea | compared with | robot the edit is for | other robots | keep? |
|---|---|---|---|---|
| pinned fit | plain fit, toy (auto) | 0.0700 to 0.0722, worse (z -2.0) | second sim 0.1159 to 0.1133 (z +0.7) | no |
| pinned fit | plain fit, toy (default search) | 0.0378 to 0.0376 (z +0.7) | no change | no gain |
| pinned fit | plain fit, pendulum g = 14 | -192.10 to -191.93 (z +1.1) | g = 10 and 13: no change | no gain |
| AgentMimic keep rule | our paired rule, toy default | identical | identical | no gain |
| AgentMimic keep rule | our paired rule, pendulum default | same within 0.01 | same | no gain |
| AgentMimic keep rule | our paired rule, random edits, toy | 0.1362 to 0.1342, better (z +3.4) | start robot 0.0722 to 0.0777, worse (z -3.9) | no |
| AgentMimic keep rule | our paired rule, random edits, pendulum | -747.2 to -741.9 (z +1.4) | no change | no gain |
| 5% action cap | no cap, random edits, toy | 0.1362 to 0.1397, worse (z -2.3) | start robot 0.0722 to 0.0563, better (z +6.0); second sim worse (z -4.4) | no |
| 5% action cap | no cap, random edits, pendulum | -747.2 to -952.8, worse (z -2.8) | g = 10 and 13: no broken runs (std 4.7 vs 181) | no |

What this means, in plain words:
- None of the three ideas made the edit better for the robot it was meant for, so I did not change
  any default. They stay in the code as options, with tests.
- The looser AgentMimic keep rule keeps more edits (11.6 vs 4.8 per run on random edits). That helped
  the target a little and hurt the start robot more. This is the same overfitting we saw before
  with a weak rule: without a noise test, lucky edits get kept.
- The size cap protects the robots you are not editing for, but it also blocks the big change the
  new robot needs. The held-out gate we already have does the protecting without this cost.
- The pin only makes sense when one pose really matters (a humanoid standing still). Our toy
  problems have no such pose, so this test cannot show its value. On SONIC it may matter; test it
  there with Part B.

Things I did not test: a cheaper agent search (it needs LLM agents writing edits; our search
proposers already replace the agent with a fixed grid), and AgentMimic's real edits (blocked).

Run it yourself (about 20 minutes for both on 4 CPU cores: 9 min pendulum, 10 min toy here):
```
python experiments/agentmimic_ideas.py --bench pendulum --runs 10 --out outputs/agentmimic_ideas_pendulum
python experiments/agentmimic_ideas.py --bench toy --runs 10 --out outputs/agentmimic_ideas_toy
```

## What to do next with the real model

1. Allow huggingface.co, run Part A, and record the sha256.
2. Build the player from Part B on a small motion set and check that the unchanged SONIC falls a
   lot on the H2 (paper: 1,672 falls in 1,800 rollouts) and the edited one much less. This is the
   first real check of the paper.
3. Only then add our checks around their edits: paired seeds, a held-out motion set, and a second
   robot or simulator as a gate.
