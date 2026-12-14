# Plan: a VLA experiment and a WAM experiment you can run

Everything here is a plan. None of it was run in this repo. Methods come only from the
main catalog (docs/catalog.md). Where I combine two methods in a new way, it says so.

Your hardware: laptop with RTX 5070 (8 GB per the brief I worked from; check yours), SO-101
with LeRobot, H2 Plus later, and possibly a Toborverse GPU server.

## VLA experiment

Question: how much can a small, cheap update lift a VLA on SO-101, and how does it compare
with no update, random weight edits and plain fine-tuning?

1. Reproduce first (sim). Run DSRL on LIBERO with pi0 from github.com/nakamotoo/dsrl_pi0.
   pi0 runs on a server GPU; the DSRL actor can train on the laptop, as the paper did on an
   8 GB RTX 3070. Pass mark: your curve lands inside the paper's spread for the same task.
2. Real robot baseline. LeRobot HIL-SERL: gym_hil cube task first, then an SO-101 pick-and-place
   with 20 to 30 demos. LeRobot's guide gives no result numbers, so log your own: success over
   at least 20 trials, before and after.
3. Port. Put DSRL's noise actor in front of LeRobot's PyTorch pi0 or SmolVLA on SO-101.
   This is engineering work that nobody has published, so treat its outcome as unknown.
   Reward: success detector, or Robometer (lerobot/Robometer-4B) if you have none.
4. Compare in the wcp harness: no edit, random edits, fine-tuning on the same demos, DSRL.
   Same tasks, same start states, at least 3 training runs per method, report mean and spread.

## WAM experiment

Question: can DSRL-style noise steering improve a world-action model without retraining it?

1. Reproduce UWM's LIBERO Book-Caddy fine-tune (paper: 0.91 +- 0.07 over 3 seeds) from
   github.com/WEIRDLabUW/unified-world-model. Check the repo license first; none was shown.
2. Apply DSRL-style steering to UWM's action diffusion: freeze UWM, train a small actor that
   picks its action noise. My idea, untested. DSRL's paper covers diffusion and flow policies,
   not WAMs.
3. Baselines: no change, random weight edits, plain fine-tuning, all run through wcp with
   held-out start states and 3+ runs.

Why UWM: it is the smallest open WAM with released checkpoints and seeded LIBERO results.
Cosmos Policy also releases checkpoints and fits about 7 GB for inference, but its license
is non-commercial, so check before using it at Toborlife.

## H2 Plus, later

1. Run AgentMimic's own build script and compare against its reported numbers.
2. Check whether AgentMimic's H2 model matches your H2 Plus with grippers. Not checked yet.
3. Put the edited policy through wcp with a second simulator (for example Isaac Lab if you use
   it) and several seeds, since AgentMimic reports one run in one simulator.

## What would make this paper-ready
- Same number of real-robot trials for every method, with start positions fixed and logged.
- At least 3 training runs per learned method, with spread reported.
- A held-out task or start set that no tuning step sees.
- Every result tied to a saved config and log (wcp does this for sim runs).
