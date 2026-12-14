# The pipeline, and how to extend it

## The loop

`wcp/pipeline.py`, in order:

1. Load the start policy (adapter), the context, the proposer, the verifier and the rule from the config.
2. Test the start policy on the tuning verifier with seeds `seed_base .. seed_base + seeds - 1`.
3. For each claim from the proposer:
   - apply the edit to a copy (the current policy is never changed in place);
   - test the copy on the same seeds;
   - ask the rule; keep the copy or drop it;
   - write one JSON line to `log.jsonl` (claim, arguments, numbers before and after, decision, share of weights changed).
   A claim whose edit raises an error is logged and skipped.
4. Validation: compare start and end on a verifier the claims were not tuned on. If the end is worse, revert every edit.
5. Final checks: run once, start vs end, on each verifier in `final_checks`. Give them a `seed_offset` so they never reuse a tuning seed.
6. Save `edited_policy`, `summary.json` and a copy of the config.

## A claim

```json
{"id": "c2", "claim": "plain-English reason",
 "op": "bundle", "args": {"steps": [
    {"op": "input_affine", "scale": "$goal_scale"},
    {"op": "input_affine", "offset": "$joint_offset"}]},
 "expect": "better"}
```

`"$name"` is filled from the context (`wcp/contexts.py`), so numbers that come from a
robot description are computed in code, not typed by hand.

## The acceptance rule (`paired_se`)

For seed i, gain_i = after_i - before_i (sign flipped for metrics where lower is better).
Keep only if mean(gain) > max(z * SE(gain), min_effect, 1e-9) and no guard metric gets
worse by more than its tolerance. Same seeds before and after, so seed noise cancels.

## Plug-in points

Each kind lives in a registry (`wcp/registry.py`). Add a decorator, then name it in a config.

| kind | contract | example to copy |
|---|---|---|
| proposer | `propose(state) -> iterator of claims`; `state` has the current policy and the log so far | `Grid` in `wcp/proposers.py` |
| edit | `fn(policy, ctx, **args) -> (new_policy, info)`; must clone, never change `policy` | `scale_param` in `wcp/edits.py` |
| verifier | `metrics`, `primary`, `evaluate(policy, seeds) -> [dict per seed]` | `GymVerifier` in `wcp/verifiers.py` |
| rule | `decide(before, after, verifier, claim) -> (keep, details)` | `PairedSE` in `wcp/rules.py` |
| adapter | `act`, `params`, `set_param`, `add_input_affine`, `add_output_affine`, `clone`, `save` | `TorchModuleAdapter` |
| context | `as_dict()` with `values` for `$name` and anything edits need | `ToyArmContext` |

Example, a new proposer:

```python
from wcp.registry import register

@register("proposer", "my_idea")
class MyIdea:
    def __init__(self, strength=1.0):
        self.strength = strength

    def propose(self, state):
        for past in state["history"]:      # react to what was kept or rejected
            ...
        yield {"id": "m1", "claim": "why", "op": "scale_output", "args": {"k": self.strength}}
```

Import the module before `wcp.pipeline.run` (or add the import to `wcp/pipeline.py`), then use
`{"type": "my_idea", "strength": 1.3}` as the proposer in a config.

## Using Claude Code (or any LLM) as the proposer

The `claims_file` proposer is the simplest honest setup: the agent reads the network
(`adapter.params()`), the robot descriptions and past logs, then writes a claims JSON. The
pipeline does the testing, so the agent's claims never count until the numbers back them.
A proposer that calls an LLM API inside the loop is a natural next plug-in; it is not
included because it was not run here.

## For a paper: what each run gives you

- Fixed seeds: `seed_base`, `seeds`, and `seed_offset` on held-out verifiers.
- Config and log saved together in the run folder.
- Several runs per condition: the `experiments/*_suite.py` scripts change `seed_base` (and the random proposer's seed) per run.
- Tables and plots: `python -m wcp.report RUN_DIRS --out DIR` groups runs by the config's `label`, gives mean +- std across runs, and lists every claim with its gain and 2 SE.
- Baselines in the same harness: no edit (the start policy), random weight edits (`random_param_scale`), weak rule (`mean_better`), fine-tuning (`finetune_teacher`).
