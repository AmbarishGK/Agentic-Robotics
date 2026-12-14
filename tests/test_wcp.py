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
