from src.state import AgentState


def verify_answer(state: AgentState) -> AgentState:
    """
    Verify that the generated response satisfies the assignment
    requirements before returning it.
    """

    state["execution_log"].append("Verifier")

    answer = state["answer"].strip()
    documents = state["retrieved_documents"]
    sources = state["sources"]

    # ---------------------------------
    # Check 1 : Answer Exists
    # ---------------------------------

    if not answer:

        state["verified"] = False
        state["confidence"] = 0.0
        state["reason"] = "No answer was generated."

        return state

    # ---------------------------------
    # Check 2 : Retrieved Evidence Exists
    # ---------------------------------

    if len(documents) == 0:

        state["verified"] = False
        state["confidence"] = 0.0
        state["reason"] = "No supporting evidence was retrieved."

        return state

    # ---------------------------------
    # Check 3 : Source References
    # ---------------------------------

    if len(sources) == 0:

        state["verified"] = False
        state["confidence"] = 0.20
        state["reason"] = "No source references available."

        return state

    # ---------------------------------
    # Check 4 : Output Schema
    # ---------------------------------

    required_fields = [
        "classification",
        "answer",
        "sources",
        "confidence",
        "verified",
        "requires_human",
        "reason"
    ]

    for field in required_fields:

        if field not in state:

            state["verified"] = False
            state["confidence"] = 0.0
            state["reason"] = f"Missing required field: {field}"

            return state

    # ---------------------------------
    # Check 5 : Unsupported Language
    # ---------------------------------

    unsupported_phrases = [
        "i think",
        "maybe",
        "probably",
        "i guess",
        "not sure"
    ]

    lower_answer = answer.lower()

    for phrase in unsupported_phrases:

        if phrase in lower_answer:

            state["verified"] = False
            state["confidence"] = 0.30
            state["reason"] = (
                "Answer contains unsupported speculative language."
            )

            return state

    # ---------------------------------
    # Check 6 : Minimum Quality
    # ---------------------------------

    if len(answer) < 20:

        state["verified"] = False
        state["confidence"] = 0.30
        state["reason"] = "Generated answer is too short."

        return state

    # ---------------------------------
    # Verification Passed
    # ---------------------------------

    state["verified"] = True
    state["confidence"] = 0.95

    state["reason"] = (
        "Answer verified using retrieved evidence and source references."
    )

    return state


if __name__ == "__main__":

    sample_state = {
        "classification": "answerable",
        "answer": "Only Workspace Admins can create API credentials.",
        "retrieved_documents": [
            {
                "filename": "05_api_credentials.md",
                "content": "Only Workspace Admins can create API credentials."
            }
        ],
        "sources": [
            "05_api_credentials.md"
        ],
        "verified": False,
        "confidence": 0.0,
        "requires_human": False,
        "reason": "",
        "execution_log": []
    }

    result = verify_answer(sample_state)

    print(result)