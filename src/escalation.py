from src.state import AgentState


def escalation(state: AgentState) -> AgentState:
    """
    Handle issues that require human support.
    """

    state["answer"] = (
        "This issue requires human assistance. "
        "Please contact your Workspace Administrator or OrbitDesk Support."
    )

    state["requires_human"] = True
    state["verified"] = True
    state["confidence"] = 1.0
    state["reason"] = "Escalated to human support."

    state["execution_log"].append("Escalation")

    return state