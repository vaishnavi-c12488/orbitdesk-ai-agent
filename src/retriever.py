from src.state import AgentState
from src.document_loader import load_knowledge_base
from src.embeddings import create_embeddings, embedding_model
from src.vector_store import create_vector_store
import numpy as np


print("Loading knowledge base...")

# -------------------------
# Load Knowledge Base Once
# -------------------------

documents = load_knowledge_base()

print(f"Loaded {len(documents)} documents.")

# -------------------------
# Create Embeddings Once
# -------------------------

embeddings = create_embeddings(documents)

print("Embeddings created.")

# -------------------------
# Build FAISS Index Once
# -------------------------

index = create_vector_store(embeddings)

print("FAISS index ready.")


def retrieve_documents(state: AgentState) -> AgentState:
    """
    Retrieve the most relevant documents from the knowledge base.
    """

    # Log execution
    state["execution_log"].append("Retriever")

    query = state["question"]

    # Convert query into embedding
    query_embedding = embedding_model.encode(query)
    query_embedding = np.array(
        [query_embedding],
        dtype="float32"
    )

    # Search top 3 documents
    distances, indices = index.search(
        query_embedding,
        3
    )

    retrieved_documents = []

    for idx in indices[0]:
        retrieved_documents.append(
            documents[idx]
        )

    state["retrieved_documents"] = retrieved_documents

    # Store source filenames
    state["sources"] = [
        doc["filename"]
        for doc in retrieved_documents
    ]

    return state


if __name__ == "__main__":

    sample_state = {
        "question": "How do I create API credentials?",
        "retrieved_documents": [],
        "sources": [],
        "execution_log": []
    }

    result = retrieve_documents(sample_state)

    print("\nRetrieved Documents:\n")

    for doc in result["retrieved_documents"]:
        print("-", doc["filename"])