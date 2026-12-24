"""Fast tests: run on every push, no LLM key needed."""
import json

import numpy as np

import product
from monitoring.drift import psi
from monitoring.logs import log_event
from product import answer, execute_action


def _fake_run_agent(question, history=None, confirm=False):
    q = question.lower()
    if "save" in q or "remind" in q:
        if not confirm:
            return {
                "answer": "Please confirm before I save this note.",
                "trace": [],
                "pending_action": {
                    "tool": "save_calculation_note",
                    "args": {"note": question},
                    "summary": f"Save this note: {question}",
                },
                "tokens_in": 10,
                "tokens_out": 8,
            }
        note = question.replace("Save the following note: ", "", 1)
        return {
            "answer": f"Saved. Save this note: {note}",
            "trace": [],
            "pending_action": None,
            "tokens_in": 10,
            "tokens_out": 8,
        }
    if "vice chancellor" in q:
        return {
            "answer": "I could not find this information in the documents.",
            "trace": [],
            "pending_action": None,
            "tokens_in": 12,
            "tokens_out": 10,
        }
    return {
        "answer": "The HC-SR04 operates at 5V DC.",
        "trace": [
            {
                "tool": "search_documents",
                "result": json.dumps(
                    {"results": [{"source": "HC_SR04_Datasheet.pdf", "page": 1}]}
                ),
            }
        ],
        "pending_action": None,
        "tokens_in": 15,
        "tokens_out": 9,
    }


def test_answer_contract(monkeypatch):
    monkeypatch.setattr(product, "run_agent_async", _fake_async_agent)
    out = answer("What is the HC-SR04 operating voltage?", [])
    assert set(out) >= {"answer", "sources", "pending_action"}
    assert isinstance(out["sources"], list)


def test_side_effects_are_never_executed_by_answer(monkeypatch):
    monkeypatch.setattr(product, "run_agent_async", _fake_async_agent)
    out = answer("Save a note: remind me to check 5V regulator", [])
    assert out["pending_action"] is not None  # proposed, not done
    assert "summary" in out["pending_action"]


def test_unanswerable_is_refused(monkeypatch):
    monkeypatch.setattr(product, "run_agent_async", _fake_async_agent)
    out = answer("Who is the vice chancellor?", [])
    assert "could not find" in out["answer"].lower()


def test_execute_action_reports_what_it_did(monkeypatch):
    monkeypatch.setattr(product, "run_agent_async", _fake_async_agent)
    act = answer("Save a note: remind me to check 5V regulator", [])["pending_action"]
    assert act["summary"] in execute_action(act)


def test_psi_is_zero_for_identical_samples():
    x = np.random.default_rng(0).normal(size=2000)
    assert psi(x, x) < 1e-6


def test_logs_are_json_and_have_no_raw_phone():
    rec = log_event("answer", question_len=42, latency_ms=812)
    serialized = json.dumps(rec)
    assert json.loads(serialized)["event"] == "answer"
    assert "03001234567" not in serialized


async def _fake_async_agent(question, history=None, confirm=False):
    return _fake_run_agent(question, history=history, confirm=confirm)
