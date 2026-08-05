import pytest

from src.triage import triage


def create_state(question: str):
    return {
        "question": question,
        "classification": "",
        "retrieved_documents": [],
        "answer": "",
        "verified": False,
        "sources": [],
        "confidence": 0.0,
        "requires_human": False,
        "reason": "",
        "retry_count": 0,
        "next_step": "",
        "execution_log": []
    }


def test_answerable_route():
    state = create_state(
        "How do I create API credentials?"
    )

    result = triage(state)

    assert result["classification"] == "answerable"


def test_clarification_route():
    state = create_state(
        "How do I fix it?"
    )

    result = triage(state)

    assert result["classification"] == "clarification"


def test_escalation_route():
    state = create_state(
        "My API key was stolen."
    )

    result = triage(state)

    assert result["classification"] == "escalation"


def test_out_of_scope_route():
    state = create_state(
        "Tell me a joke."
    )

    result = triage(state)

    assert result["classification"] == "out_of_scope"