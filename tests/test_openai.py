import json
from types import SimpleNamespace

import pytest

from experiment import openai_backend as backend
from experiment.openai_extension import jobs_from_original, score


def transcript(answer: str, guard: bool = True) -> str:
    events = [{"type": "thread.started"}, {"type": "turn.started"}]
    if guard:
        events.append(
            {
                "type": "item.completed",
                "item": {
                    "type": "error",
                    "message": backend.GUARD + " Code mode will fail closed.",
                },
            }
        )
    events += [
        {"type": "item.completed", "item": {"type": "agent_message", "text": answer}},
        {"type": "turn.completed", "usage": {"input_tokens": 1}},
    ]
    return "\n".join(json.dumps(e) for e in events)


def test_guard_and_tool_attempts() -> None:
    assert backend.extract(transcript('{"diagnoses": []}'), "")[0] == '{"diagnoses": []}'
    with pytest.raises(ValueError, match="guard"):
        backend.extract(transcript("{}", guard=False), "")
    with pytest.raises(ValueError, match="tool was attempted"):
        backend.extract(transcript("{}"), "ERROR codex_core::tools::router disabled")
    with pytest.raises(ValueError, match="Unexpected CLI"):
        backend.extract(
            transcript("{}") + '\n{"type":"item.started","item":{"type":"command_execution"}}', ""
        )


def test_completed_bad_json_is_not_retried(tmp_path, monkeypatch) -> None:
    calls = []

    def fake_run(*args, **kwargs):
        calls.append(1)
        return SimpleNamespace(returncode=0, stdout=transcript("not json"), stderr="")

    monkeypatch.setattr(backend.subprocess, "run", fake_run)
    first = backend.call("dummy", backend.MODELS[0], tmp_path)
    second = backend.call("dummy", backend.MODELS[0], tmp_path)
    assert first == second
    assert first["terminal"] and first["status"] == "error"
    assert len(calls) == 1


def test_recovered_transport_keeps_first_completed_answer() -> None:
    warning = json.dumps({"type": "error", "message": "Reconnecting... 2/5 (403)"})
    fallback = json.dumps(
        {
            "type": "item.completed",
            "item": {
                "type": "error",
                "message": "Falling back from WebSockets to HTTPS transport. 403",
            },
        }
    )
    stdout = warning + "\n" + fallback + "\n" + transcript("bad JSON")
    assert backend.extract(stdout, "")[0] == "bad JSON"
    with pytest.raises(ValueError, match="guard"):
        backend.extract(warning, "")


def test_original_prompts_and_invalid_scoring() -> None:
    jobs = jobs_from_original()
    assert len(jobs) == 2786
    assert len({r["case_id"] for r in jobs}) == 199
    assert all(jobs[i]["prompt"] == jobs[i + 1]["prompt"] for i in range(0, len(jobs), 2))
    # No model call occurs in this test. Every invalid answer stays in its denominator.
    records = [{**r, "status": "error", "output": {}} for r in jobs]
    summary = score(records)
    assert all(r["top1_pct"] == r["top3_pct"] == 0 for r in summary["results"])
    assert all(r["invalid"] == r["responses"] for r in summary["results"])
    assert {r["responses"] for r in summary["results"]} == {199, 398}
