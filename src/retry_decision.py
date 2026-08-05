from src.state import AgentState


def retry_decision(state: AgentState) -> AgentState:
    """
    Decide whether to retry generation or finish.
    """

    state["execution_log"].append("Retry Decision")

    if state["verified"]:
        state["next_step"] = "end"
        return state

    if state["retry_count"] == 0:

        state["retry_count"] += 1
        state["next_step"] = "retry"

        return state

    state["answer"] = (
        "I couldn't generate a verified answer using the available documentation."
    )

    state["verified"] = True
    state["confidence"] = 0.0
    state["requires_human"] = True
    state["reason"] = "Returned safe failure response."

    state["next_step"] = "end"

    return state