import json

import numpy as np
import pytest

from wsp_lab.arm import robot_description, source_arm, target_arm
from wsp_lab.edits import joint_offset, scale_output, scale_target_input
from wsp_lab.evaluate import evaluate_replicates, summarize
from wsp_lab.loop import run
from wsp_lab.policy import Policy
from wsp_lab.tasks import validation_tasks
from wsp_lab.train_source import collect, train


@pytest.fixture(scope="module")
def policy(tmp_path_factory):
    X, Y = collect(source_arm(), 150, seed=7)
    p = Policy(train(X, Y, epochs=60, log=lambda *a: None))
    path = tmp_path_factory.mktemp("p") / "source.npz"
    p.save(path)
    return p, path


def test_save_load_roundtrip(policy, tmp_path):
    p, _ = policy
    e = scale_output(joint_offset(p, 1, 0.25), 1.5)
    e.save(tmp_path / "e.npz")
    e2 = Policy.load(tmp_path / "e.npz")
    obs = np.array([0.3, 1.1, 1.0, 0.5])
    assert np.allclose(e.act(obs), e2.act(obs))


def test_edits_do_what_they_say(policy):
    p, _ = policy
    obs = np.array([0.3, 1.1, 1.0, 0.5])
    assert np.allclose(scale_output(p, 2.0).act(obs), 2.0 * p.act(obs))
    shifted = obs.copy()
    shifted[1] += 0.25
    assert np.allclose(joint_offset(p, 1, 0.25).act(obs), p.act(shifted))
    scaled = obs.copy()
    scaled[2:] *= 0.5
    assert np.allclose(scale_target_input(p, 0.5).act(obs), p.act(scaled))
    # trained weights are untouched: edits only add layers
    assert scale_output(p, 2.0).changed_fraction(p) == 0.0


def test_source_policy_works_and_transfer_breaks(policy):
    p, _ = policy
    V = validation_tasks()[:20]
    on_source = summarize(evaluate_replicates(p, source_arm(), V, [0, 1]))
    on_target = summarize(evaluate_replicates(p, target_arm(), V, [0, 1]))
    assert on_source["error"] < 0.08
    assert on_target["error"] > on_source["error"] + 0.05


def test_loop_rejects_bad_edit_and_keeps_good_ones(policy, tmp_path):
    _, path = policy
    claims = [
        {"id": "good", "claim": "scale + offset", "edit": "bundle",
         "steps": [{"edit": "scale_target_input", "args": {"from_model": True}},
                   {"edit": "joint_offset", "args": {"from_model": True}}],
         "predict": {"error": "decrease"}},
        {"id": "bad", "claim": "shrink output", "edit": "scale_output", "args": {"k": 0.5},
         "predict": {"error": "decrease"}},
    ]
    cp = tmp_path / "claims.json"
    cp.write_text(json.dumps(claims))
    run(path, cp, tmp_path / "log.jsonl", n_seeds=3, quiet=True)
    log = [json.loads(line) for line in open(tmp_path / "log.jsonl")]
    status = {r["id"]: r["kept"] for r in log if r["step"] == "claim"}
    assert status == {"good": True, "bad": False}


def test_description_has_no_motor_gain():
    # the loop must discover motor strength by testing, not read it from the description
    assert "gain" not in robot_description(target_arm())
