from src.state import AgentState


def clarification(state: AgentState) -> AgentState:
    """
    Handle ambiguous questions by asking the user for more information.
    """

    state["answer"] = (
        "Your question is unclear. "
        "Could you please provide more details so I can help you?"
    )

    state["requires_human"] = False
    state["verified"] = True
    state["confidence"] = 1.0
    state["reason"] = "Clarification requested."

    state["execution_log"].append("Clarification")

    return state