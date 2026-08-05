from src.verifier import verify_answer


def test_verification_failure():

    state = {
        "question": "How do I create API credentials?",

        "classification": "answerable",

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

    result = verify_answer(state)

    assert result["verified"] is False