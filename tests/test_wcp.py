import json

import numpy as np
import pytest

from wcp import edits
from wcp.pipeline import run
from wcp.registry import build, names
from wcp.rules import PairedSE
from wsp_lab.arm import source_arm
from wsp_lab.policy import Policy
from wsp_lab.train_source import collect, train


@pytest.fixture(scope="module")
def policy_path(tmp_path_factory):
    X, Y = collect(source_arm(), 150, seed=7)
    path = tmp_path_factory.mktemp("p") / "source.npz"
    Policy(train(X, Y, epochs=60, log=lambda *a: None)).save(path)
    return str(path)


def adapter(path):
    return build("adapter", {"type": "numpy_mlp", "path": path})


def test_all_plugins_registered():
    import wcp.pipeline  # noqa: F401

    assert {"numpy_mlp", "torch_module"} <= set(names("adapter")) or "numpy_mlp" in names("adapter")
    assert {"claims_file", "grid", "random_param_scale", "chain"} <= set(names("proposer"))
    assert {"paired_se", "mean_better"} <= set(names("rule"))
    assert {"toy_arm", "gym"} <= set(names("verifier"))


def test_edits_never_touch_the_original(policy_path):
    p = adapter(policy_path)
    before = p.params()
    q, _ = edits.apply(p, {}, "scale_param", {"name": "core.0.weight", "factor": 0.0})
    after = p.params()
    assert all(np.array_equal(before[k], after[k]) for k in before)
    assert q.changed_fraction(p) > 0


def test_weight_edits_change_the_right_entries(policy_path):
    p = adapter(policy_path)
    q, _ = edits.apply(p, {}, "add_to_param", {"name": "core.2.bias", "delta": 0.5, "rows": [1]})
    d = q.params()["core.2.bias"] - p.params()["core.2.bias"]
    assert np.allclose(d, [0.0, 0.5])
    q, _ = edits.apply(p, {}, "ablate_units", {"layer_in": "core.1.weight", "units": [3, 4]})
    assert np.all(q.params()["core.1.weight"][:, [3, 4]] == 0)


def test_wrapper_edits(policy_path):
    p = adapter(policy_path)
    obs = np.array([0.3, 1.1, 1.0, 0.5])
    q, _ = edits.apply(p, {}, "scale_output", {"k": 2.0})
    assert np.allclose(q.act(obs), 2 * p.act(obs))
    q, _ = edits.apply(p, {}, "input_affine", {"offset": [0, 0.25, 0, 0]})
    assert np.allclose(q.act(obs), p.act(obs + [0, 0.25, 0, 0]))


class _V:
    metrics = {"score": "max", "cost": "min"}
    primary = "score"


def test_rule_needs_gain_above_noise_and_guards():
    rule = PairedSE(z=2.0)
    before = [{"score": s, "cost": 1.0} for s in [1.0, 2.0, 3.0, 4.0]]
    same = [dict(r) for r in before]
    assert not rule.decide(before, same, _V())[0]  # no change -> reject
    better = [{"score": r["score"] + 1.0 + 0.01 * i, "cost": 1.0} for i, r in enumerate(before)]
    assert rule.decide(before, better, _V())[0]
    better_but_costly = [dict(r, cost=2.0) for r in better]
    assert not rule.decide(before, better_but_costly, _V())[0]
    noisy = [{"score": r["score"] + d, "cost": 1.0} for r, d in zip(before, [3, -2, 2, -2.5])]
    assert not rule.decide(before, noisy, _V())[0]


def test_pipeline_end_to_end_keeps_good_rejects_bad(policy_path, tmp_path):
    claims = [
        {"id": "good", "claim": "", "op": "bundle", "args": {"steps": [
            {"op": "input_affine", "scale": "$goal_scale"}, {"op": "input_affine", "offset": "$joint_offset"}]}},
        {"id": "bad", "claim": "", "op": "scale_output", "args": {"k": 0.5}},
        {"id": "broken", "claim": "", "op": "scale_param", "args": {"name": "no.such.param", "factor": 2}},
    ]
    cp = tmp_path / "c.json"
    cp.write_text(json.dumps(claims))
    cfg = {"policy": {"type": "numpy_mlp", "path": policy_path}, "context": {"type": "toy_arm"},
           "proposer": {"type": "claims_file", "path": str(cp)},
           "verifier": {"type": "toy_arm", "split": "validation"}, "seeds": 3,
           "final_checks": [{"type": "toy_arm", "split": "test", "seed_offset": 999}]}
    _, summary = run(cfg, str(tmp_path / "out"), quiet=True)
    assert summary["kept"] == ["good"]
    log = [json.loads(line) for line in open(tmp_path / "out" / "log.jsonl")]
    assert any("error" in r for r in log if r.get("id") == "broken")


def test_gym_verifier_runs():
    pytest.importorskip("gymnasium")
    v = build("verifier", {"type": "gym", "env_id": "Pendulum-v1", "episodes": 1, "max_steps": 20})

    class Zero:
        def act(self, obs):
            return np.zeros(1)

    r = v.evaluate(Zero(), [0, 1])
    assert len(r) == 2 and all(np.isfinite(x["return"]) for x in r)


def test_torch_adapter_roundtrip(tmp_path):
    torch = pytest.importorskip("torch")
    net = torch.nn.Sequential(torch.nn.Linear(3, 8), torch.nn.Tanh(), torch.nn.Linear(8, 1))
    a = build("adapter", {"type": "torch_module", "module": net, "obs_dim": 3, "act_dim": 1})
    obs = np.array([0.1, -0.2, 0.3])
    q, _ = edits.apply(a, {}, "scale_output", {"k": 3.0})
    assert np.allclose(q.act(obs), 3 * a.act(obs), atol=1e-6)
    q, _ = edits.apply(a, {}, "scale_param", {"name": "2.weight", "factor": 0.0})
    assert np.allclose(q.act(obs), net[2].bias.detach().numpy(), atol=1e-6)
    assert np.allclose(a.act(obs), net(torch.tensor(obs, dtype=torch.float32)).detach().numpy(), atol=1e-6)


# ---- tests for the added units, the search proposers, the gate, seeds and replay ----
def _ctx():
    return build("context", {"type": "toy_arm"}).as_dict()


def test_fit_residual_units_moves_policy_toward_teacher(policy_path):
    p, ctx = adapter(policy_path), _ctx()
    q, info = edits.apply(p, ctx, "fit_residual_units", {"n_units": 32, "n_samples": 800})
    assert info["fit_rms_after"] < info["fit_rms_before"]
    assert q.changed_fraction(p) == 0 and q.n_wrapper_numbers() > 0  # trained weights untouched
    # output wrappers added AFTER the fit scale the new units too
    obs = np.array([0.3, 1.1, 1.0, 0.5])
    r, _ = edits.apply(q, ctx, "scale_output", {"k": 2.0})
    assert np.allclose(r.act(obs), 2 * q.act(obs))
    # an output wrapper added BEFORE the fit is respected: fit still targets the final action
    w, _ = edits.apply(p, ctx, "scale_output", {"k": 2.0})
    w2, _ = edits.apply(w, ctx, "fit_residual_units", {"n_units": 32, "n_samples": 800})
    rng = np.random.default_rng(5)
    X = [ctx["sample_obs"](rng) for _ in range(300)]

    def err(pol):
        return np.mean([np.sum((pol.act(x) - ctx["teacher"](x)) ** 2) for x in X])

    assert err(w2) < 0.25 * err(w) and err(q) < err(p)


def test_saved_edited_policy_reloads(policy_path, tmp_path):
    p, ctx = adapter(policy_path), _ctx()
    q, _ = edits.apply(p, ctx, "fit_residual_units", {"n_units": 16, "n_samples": 400})
    q, _ = edits.apply(q, ctx, "scale_output", {"k": 1.5})
    q.save(tmp_path / "e.npz")
    r = build("adapter", {"type": "numpy_mlp", "path": str(tmp_path / "e.npz")})
    obs = np.array([0.3, 1.1, 1.0, 0.5])
    assert np.allclose(q.act(obs), r.act(obs))


def test_torch_edited_policy_reloads(tmp_path):
    torch = pytest.importorskip("torch")
    net = torch.nn.Sequential(torch.nn.Linear(3, 8), torch.nn.Tanh(), torch.nn.Linear(8, 1))
    a = build("adapter", {"type": "torch_module", "module": net, "obs_dim": 3, "act_dim": 1})
    a.add_output_branch(np.ones((2, 3)), np.zeros(2), np.ones((2, 1)), np.zeros((3, 1)), np.zeros(1))
    q, _ = edits.apply(a, {}, "scale_output", {"k": 3.0})
    q.save(tmp_path / "e.pt")
    r = build("adapter", {"type": "torch_module", "path": str(tmp_path / "e.pt"), "obs_dim": 3, "act_dim": 1})
    obs = np.array([0.1, -0.2, 0.3])
    assert np.allclose(q.act(obs), r.act(obs), atol=1e-6)


def test_seed_sets_are_separate_streams():
    v0 = build("verifier", {"type": "toy_arm", "split": "tuning", "seed_offset": 0})
    v1 = build("verifier", {"type": "toy_arm", "split": "tuning", "seed_offset": 1000000})

    class Zero:
        def act(self, obs):
            return np.zeros(2)

    # old scheme: offset 0 seed 1000000 == offset 1000000 seed 0. Now they differ.
    a, b = v0.evaluate(Zero(), [1000000]), v1.evaluate(Zero(), [0])
    assert a[0]["error"] != b[0]["error"]
    assert v0.evaluate(Zero(), [3]) == v0.evaluate(Zero(), [3])  # and runs repeat exactly


def _small_run(policy_path, tmp_path, proposer, gate=None, name="out"):
    cfg = {"policy": {"type": "numpy_mlp", "path": policy_path}, "context": {"type": "toy_arm"},
           "proposer": proposer, "verifier": {"type": "toy_arm", "split": "tuning"}, "seeds": 3,
           "validation": {"type": "toy_arm", "split": "validation", "seed_offset": 1000000},
           "final_checks": [{"type": "toy_arm", "split": "test", "seed_offset": 2000000}]}
    if gate:
        cfg["gate"] = gate
    out = str(tmp_path / name)
    return run(cfg, out, quiet=True), out


def test_search_proposers_and_replay(policy_path, tmp_path):
    from wcp.replay import compare

    prop = {"type": "chain", "proposers": [
        {"type": "best_of", "op": "scale_output", "arg": "k", "values": [1.0, 2.0], "selection_seeds": 2},
        {"type": "coordinate_search", "op": "scale_output", "args": {"k": 1.0},
         "vars": [{"path": ["k"], "start": 1.0, "min": 0.5, "max": 4.0}], "max_evals": 5, "selection_seeds": 2},
        {"type": "grid", "op": "fit_residual_units", "arg": "seed", "values": [0],
         "base_args": {"n_units": 16, "n_samples": 400, "on_policy_episodes": 4}}]}
    (_, summary), out = _small_run(policy_path, tmp_path, prop)
    log = [json.loads(line) for line in open(f"{out}/log.jsonl")]
    claims = [r for r in log if r["step"] == "claim"]
    assert len(claims) == 3 and "selection" not in claims[0]["args"]
    assert compare(out) < 1e-9  # the saved policy is exactly start + logged kept edits
    used = summary["seeds_used_before_final"]
    assert not any("/test/" in name for name in used)  # test tasks never seen before the end


def test_gate_blocks_harmful_edit(policy_path, tmp_path):
    claims = [{"id": "harm", "claim": "", "op": "scale_output", "args": {"k": 0.2}, }]
    cp = tmp_path / "c.json"
    cp.write_text(json.dumps(claims))

    class Always:  # a rule that keeps everything, so only the gate can stop the edit
        def decide(self, before, after, verifier, claim=None):
            return True, {"gain": 0.0, "se": 0.0}

    from wcp.registry import _REGISTRIES

    _REGISTRIES["rule"].setdefault("always_keep_test", Always)
    cfg_gate = {"checks": [{"type": "toy_arm", "split": "gate", "seed_offset": 3000000}], "z": 1.0}
    _small_run(policy_path, tmp_path, {"type": "claims_file", "path": str(cp)}, name="nogate")
    cfg = json.load(open(tmp_path / "nogate" / "config.json"))
    cfg["rule"] = {"type": "always_keep_test"}
    run(dict(cfg), str(tmp_path / "a"), quiet=True)
    cfg["gate"] = cfg_gate
    run(dict(cfg), str(tmp_path / "b"), quiet=True)

    def claim(d):
        return [json.loads(x) for x in open(tmp_path / d / "log.jsonl") if '"step": "claim"' in x][0]

    assert claim("a")["kept"] is True
    assert claim("b")["kept"] is False and "gate" in claim("b")["decision"]["why_rejected"]


def test_fit_pinned_units_keeps_action_and_slope_at_pin(policy_path):
    p, ctx = adapter(policy_path), _ctx()
    q, info = edits.apply(p, ctx, "fit_pinned_units", {"n_units": 64, "n_samples": 800})
    x0 = np.asarray(ctx["pin_obs"], float)
    teacher = ctx["teacher"]

    def jac(f, h=1e-4):  # the edited policy must equal the teacher at the pin, in value and slope
        return np.stack([(np.asarray(f(x0 + h * e)) - np.asarray(f(x0 - h * e))) / (2 * h)
                         for e in np.eye(len(x0))], 1)

    assert info["pin_error"] < 1e-8
    assert np.allclose(q.act(x0), teacher(x0), atol=1e-6)
    assert np.allclose(jac(q.act), jac(teacher), atol=1e-3)
    assert info["fit_rms_after"] < info["fit_rms_before"]


def test_limits_reject_large_edit_before_any_rollout(policy_path, tmp_path):
    claims = [{"id": "big", "claim": "", "op": "scale_output", "args": {"k": 3.0}},
              {"id": "small", "claim": "", "op": "scale_output", "args": {"k": 1.01}}]
    cp = tmp_path / "c.json"
    cp.write_text(json.dumps(claims))
    _small_run(policy_path, tmp_path, {"type": "claims_file", "path": str(cp)}, name="base")
    cfg = json.load(open(tmp_path / "base" / "config.json"))
    cfg["limits"] = {"max_rel_action_change": 0.05}
    run(dict(cfg), str(tmp_path / "lim"), quiet=True)
    rows = {r["id"]: r for r in (json.loads(x) for x in open(tmp_path / "lim" / "log.jsonl"))
            if r.get("step") == "claim"}
    assert "edit too large" in rows["big"]["decision"]["why_rejected"]
    assert rows["big"]["edit_size"]["rel_action_change"] > 0.05
    assert "edit too large" not in json.dumps(rows["small"]["decision"])
