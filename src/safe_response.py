from src.state import AgentState


def safe_response(state: AgentState) -> AgentState:
    """
    Handle out-of-scope questions safely.
    """

    state["answer"] = (
        "I can only answer questions related to the OrbitDesk knowledge base."
    )

    state["requires_human"] = False
    state["verified"] = True
    state["confidence"] = 1.0
    state["reason"] = "Out-of-scope request."

    state["execution_log"].append("Safe Response")

    return state