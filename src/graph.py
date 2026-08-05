from langgraph.graph import StateGraph, END

from src.state import AgentState
from src.triage import triage
from src.retriever import retrieve_documents
from src.generator import generate_answer
from src.verifier import verify_answer
from src.retry_decision import retry_decision

from src.clarification import clarification
from src.escalation import escalation
from src.safe_response import safe_response


workflow = StateGraph(AgentState)

# --------------------
# Nodes
# --------------------

workflow.add_node("triage", triage)
workflow.add_node("retriever", retrieve_documents)
workflow.add_node("generator", generate_answer)
workflow.add_node("verifier", verify_answer)
workflow.add_node("retry", retry_decision)

workflow.add_node("clarification", clarification)
workflow.add_node("escalation", escalation)
workflow.add_node("safe_response", safe_response)

workflow.set_entry_point("triage")


# --------------------
# TRIAGE ROUTING
# --------------------

def triage_router(state):

    category = state["classification"]

    if category == "answerable":
        return "retriever"

    if category == "clarification":
        return "clarification"

    if category == "escalation":
        return "escalation"

    return "safe_response"


workflow.add_conditional_edges(
    "triage",
    triage_router,
    {
        "retriever": "retriever",
        "clarification": "clarification",
        "escalation": "escalation",
        "safe_response": "safe_response"
    }
)


# --------------------
# MAIN FLOW
# --------------------

workflow.add_edge("retriever", "generator")

workflow.add_edge("generator", "verifier")

workflow.add_edge("verifier", "retry")


# --------------------
# RETRY ROUTER
# --------------------

def retry_router(state):

    if state["next_step"] == "retry":
        return "generator"

    return END


workflow.add_conditional_edges(
    "retry",
    retry_router,
    {
        "generator": "generator",
        END: END
    }
)


workflow.add_edge("clarification", END)

workflow.add_edge("escalation", END)

workflow.add_edge("safe_response", END)


graph = workflow.compile()