from src.state import AgentState
from src.llm import tokenizer, model
import torch


def generate_answer(state: AgentState) -> AgentState:
    """
    Generate an answer using the retrieved documents.
    """

    # Log node execution
    state["execution_log"].append("Generator")

    question = state["question"]
    documents = state["retrieved_documents"]

    # Combine retrieved documents into a single context
    context = "\n\n".join(
        doc["content"] for doc in documents
    )

    prompt = f"""
You are OrbitDesk AI Support Assistant.

You are answering support questions using ONLY the documentation provided below.

Instructions:

1. Read ALL retrieved documentation carefully before answering.
2. Combine information from multiple documents whenever necessary.
3. Base your answer ONLY on the documentation.
4. Do NOT invent facts.
5. If the documentation truly does not contain the answer, reply EXACTLY:
"I could not find this information in the knowledge base."
6. Keep your answer professional, concise, and complete.

========================
Documentation
========================

{context}

========================
Question
========================

{question}

========================
Answer
========================
"""

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=2048
    )

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=220,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id
        )

    full_response = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    # Remove the prompt from the generated text
    if full_response.startswith(prompt):
        answer = full_response[len(prompt):].strip()
    else:
        answer = full_response.split("Answer")[-1].strip()

    # Fallback if nothing meaningful is generated
    if not answer:
        answer = "I could not find this information in the knowledge base."

    state["answer"] = answer 

    
    

    # Store filenames of retrieved documents
    state["sources"] = [
        doc["filename"]
        for doc in documents
    ]

    return state


if __name__ == "__main__":

    sample_state = {
        "question": "How do I create API credentials?",
        "retrieved_documents": [
            {
                "filename": "05_api_credentials.md",
                "content": (
                    "Only Workspace Admins can create API credentials from "
                    "Settings > API Credentials."
                )
            }
        ],
        "execution_log": []
    }

    result = generate_answer(sample_state)

    print("\nGenerated Answer:\n")
    print(result["answer"])

    print("\nSources:")
    print(result["sources"])