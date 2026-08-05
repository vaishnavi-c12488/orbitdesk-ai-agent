from src.state import AgentState


def triage(state: AgentState) -> AgentState:
    """
    Route the user's request to the appropriate workflow.
    """

    question = state["question"].lower().strip()

    state["execution_log"].append("Triage")

    # -----------------------------
    # Clarification
    # -----------------------------
    clarification_phrases = [
        "how do i fix it",
        "where is it",
        "can you explain",
        "what should i do",
        "help me",
        "how can i fix it"
    ]

    if any(p in question for p in clarification_phrases):
        state["classification"] = "clarification"
        return state

    # -----------------------------
    # Escalation
    # -----------------------------
    escalation_keywords = [
        "hacked",
        "stolen",
        "security",
        "breach",
        "compromised",
        "cannot access",
        "can't access",
        "deleted all",
        "data loss",
        "locked out"
    ]

    if any(k in question for k in escalation_keywords):
        state["classification"] = "escalation"
        return state

    # -----------------------------
    # Out of Scope
    # -----------------------------
    out_of_scope_keywords = [
        "joke",
        "weather",
        "world cup",
        "football",
        "movie",
        "song",
        "recipe",
        "bitcoin",
        "stock price",
        "python program",
        "java code",
        "refund",
        "subscription"
    ]

    if any(k in question for k in out_of_scope_keywords):
        state["classification"] = "out_of_scope"
        return state

    # -----------------------------
    # Default
    # -----------------------------
    state["classification"] = "answerable"

    return state