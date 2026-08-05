from typing import TypedDict


class AgentState(TypedDict):
    """
    Shared state passed between all LangGraph nodes.
    """

    # -------------------------
    # User Input
    # -------------------------
    question: str

    # -------------------------
    # Triage
    # -------------------------
    classification: str

    # -------------------------
    # Retrieval
    # -------------------------
    retrieved_documents: list

    # -------------------------
    # Generation
    # -------------------------
    answer: str

    # -------------------------
    # Verification
    # -------------------------
    verified: bool
    confidence: float
    requires_human: bool
    reason: str

    # -------------------------
    # Sources
    # -------------------------
    sources: list

    # -------------------------
    # Graph Control
    # -------------------------
    retry_count: int
    next_step: str

    # -------------------------
    # Execution Trace
    # -------------------------
    execution_log: list