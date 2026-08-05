# OrbitDesk AI Support Agent

## Project Overview

This project implements an AI-powered customer support assistant for **OrbitDesk** using **LangGraph** and a **Retrieval-Augmented Generation (RAG)** workflow.

The application classifies incoming user queries, retrieves relevant documentation using semantic search over a local knowledge base, generates responses using a locally hosted Hugging Face language model, verifies generated answers, retries once if verification fails, and safely handles unsupported or ambiguous requests.

All AI models run locally after the initial download. No external LLM APIs are used during execution.

---

# Objective

The project aims to:

- Classify incoming user questions.
- Retrieve relevant documentation from the knowledge base.
- Generate responses using only retrieved evidence.
- Verify generated responses before returning them.
- Retry once if verification fails.
- Escalate security-related requests.
- Safely handle ambiguous and out-of-scope queries.

---

# Knowledge Base

The OrbitDesk knowledge base consists of **10 Markdown documents** covering different product features and support topics, including:

- Product Overview
- User Roles and Permissions
- Workspace Settings and Timezones
- Scheduled Exports
- API Credentials
- Connections and Refreshes
- Delivery Destinations
- Escalation and Diagnostics
- Audit Logs
- Security and Safe Responses

Each document is converted into semantic embeddings using **Sentence Transformers** and indexed with **FAISS** for efficient similarity search.

---

# Assignment Requirement Mapping

| Requirement | Status |
|-------------|--------|
| LangGraph Workflow | ✅ Implemented |
| Shared Typed State | ✅ Implemented |
| Question Triage | ✅ Implemented |
| Document Retrieval | ✅ Implemented |
| Response Generation | ✅ Implemented |
| Verification Node | ✅ Implemented |
| Retry Mechanism | ✅ Implemented |
| Human Escalation | ✅ Implemented |
| Safe Response | ✅ Implemented |
| Structured JSON Output | ✅ Implemented |
| Execution Logging | ✅ Implemented |
| Routing Tests | ✅ Implemented |

---

# Workflow

```text
                          User Question
                                │
                                ▼
                          Triage Node
        ┌───────────────┼───────────────┬───────────────┐
        ▼               ▼               ▼               ▼
 Clarification     Escalation     Out of Scope     Answerable
                                                    │
                                                    ▼
                                           Document Retrieval
                                                    │
                                                    ▼
                                            Answer Generation
                                                    │
                                                    ▼
                                               Verification
                                                    │
                                                    ▼
                                              Retry Decision
                                              ┌──────┴──────┐
                                              ▼             ▼
                                            Retry      Return Answer
                                              │
                                              ▼
                                         Safe Failure
```

---

# System Components

## 1. Triage

The triage node classifies every incoming user query into one of four categories:

- Answerable
- Clarification
- Escalation
- Out of Scope

The LangGraph workflow routes requests to the appropriate processing path based on the classification.

---

## 2. Retrieval

The retrieval module searches the OrbitDesk knowledge base using semantic similarity.

### Pipeline

```text
Markdown Documents
        │
Sentence Transformers
        │
FAISS Vector Index
        │
Top-3 Relevant Documents
```

The retrieved documents are stored in the shared state and passed to the generator.

---

## 3. Response Generation

The generator combines the retrieved documentation into a structured prompt and sends it to the **Qwen/Qwen2.5-1.5B-Instruct** language model.

Responses are generated **only** from the retrieved documentation. If sufficient information is unavailable, the application returns a predefined safe response instead of generating unsupported content.

---

## 4. Verification

Every generated answer passes through a verification stage before it is returned.

The verifier checks:

- Answer exists
- Retrieved documents exist
- Source references are available
- Required output schema is satisfied
- Unsupported speculative language is absent
- Minimum answer quality is achieved

Only verified responses are returned to the user.

---

## 5. Retry Mechanism

If verification fails, the workflow performs a single retry.

```text
Generator
    │
Verifier
    │
Retry Decision
    │
Retry Once
    │
Verifier
    │
Still Fails?
    │
Safe Failure Response
```

Only one retry is performed to prevent infinite execution loops.

---

# Shared State

All LangGraph nodes communicate through a shared `AgentState`.

The shared state stores:

- User Question
- Classification
- Retrieved Documents
- Generated Answer
- Verification Status
- Confidence Score
- Human Support Flag
- Source References
- Retry Counter
- Execution Log
---

# Models Used

| Component | Model / Library |
|-----------|-----------------|
| Embedding Model | sentence-transformers/all-MiniLM-L6-v2 |
| Language Model | Qwen/Qwen2.5-1.5B-Instruct |
| Vector Database | FAISS |
| Workflow Engine | LangGraph |
| Deep Learning Framework | PyTorch |

---

# Hardware Used

The project was developed and tested on the following hardware.

| Component | Specification |
|----------|---------------|
| Processor | Intel® Core™ Ultra 5 125H |
| RAM | 16 GB |
| Operating System | Windows 11 Home Single Language (64-bit) |
| Architecture | x64 |

---

# Performance Metrics

The following timings were observed during testing.

| Operation | Time |
|----------|------|
| Initial Model Loading | 36 seconds |
| Average Response Generation | 3 seconds |
| Knowledge Base Indexing | 8 seconds |

After the initial download and indexing process, all inference runs locally.

---

# Project Structure

```text
orbitdesk-ai-agent/
│
├── data/
│   ├── knowledge_base/
│   ├── output_schema.json
│   ├── resolved_cases.json
│   └── sample_questions.json
│
├── docs/
│   ├── architecture.png
│   ├── answerable.png
│   ├── multi_document.png
│   ├── clarification.png
│   ├── escalation.png
│   ├── out_of_scope.png
│   └── tests.png
│
├── src/
│   ├── clarification.py
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── escalation.py
│   ├── generator.py
│   ├── graph.py
│   ├── llm.py
│   ├── retriever.py
│   ├── retry_decision.py
│   ├── safe_response.py
│   ├── state.py
│   ├── triage.py
│   ├── vector_store.py
│   └── verifier.py
│
├── tests/
│   ├── test_routing.py
│   └── test_verifier.py
│
├── app.py
├── config.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Sample JSON Output

Every response generated by the application follows a structured JSON format.

```json
{
  "classification": "answerable",
  "answer": "Example generated response...",
  "sources": [
    "03_workspace_settings_and_timezones.md",
    "04_scheduled_exports.md"
  ],
  "confidence": 0.95,
  "verified": true,
  "requires_human": false,
  "reason": "Answer verified using retrieved evidence."
}
```

---

# Execution Flow

```
User Question
      │
      ▼
Triage
      │
      ▼
Retriever
      │
      ▼
Generator
      │
      ▼
Verifier
      │
      ▼
Retry Decision
      │
      ▼
Return Response
```

The execution log is included in every response to improve debugging and traceability.

---
# Sample Outputs

The following screenshots demonstrate the different execution paths of the LangGraph workflow.

---

## 1. Answerable Question

A knowledge base query successfully answered using retrieved OrbitDesk documentation.

![Answerable Question](docs/answerable.png)

---

## 2. Multi-Document Retrieval

This example demonstrates retrieval and response generation using information from multiple knowledge base documents.

![Multi-Document Retrieval](docs/multi_document.png)

---

## 3. Clarification Request

An ambiguous user query that is routed to the clarification node.

![Clarification Request](docs/clarification.png)

---

## 4. Escalation

A security-related request that is automatically escalated to human support.

![Escalation](docs/escalation.png)

---

## 5. Out-of-Scope Request

A request unrelated to the OrbitDesk knowledge base that is handled safely.

![Out-of-Scope Request](docs/out_of_scope.png)

---

## 6. Automated Routing Tests

Successful execution of the automated routing tests using `pytest`.

![Routing Tests](docs/tests.png)

---

# Installation

## Clone the repository

```bash
git clone https://github.com/vaishnavi-c12488/orbitdesk-ai-agent.git
```

## Navigate to the project directory

```bash
cd orbitdesk-ai-agent
```

## Create a virtual environment

### Windows

```bash
python -m venv .venv
```

Activate it:

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

## Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Application

Run the application using:

```bash
python app.py
```

The application starts an interactive command-line interface where users can ask OrbitDesk-related questions.

---

# Running the Tests

Execute the automated tests using:

```bash
pytest -v
```

Successful execution confirms that the routing logic and verification components behave as expected.

---

# Example Questions

You can test the application using the following example queries:

- How do I create API credentials?
- My scheduled exports stopped after I changed my workspace timezone. What should I check?
- My export stopped working.
- Delete all customer data immediately.
- Tell me today's weather.

These examples demonstrate answerable, multi-document retrieval, clarification, escalation, and out-of-scope workflows respectively.

---
# Design Decisions

The following design decisions were made while implementing the OrbitDesk AI Support Agent:

- LangGraph was selected to implement a modular workflow with explicit routing between nodes.
- Sentence Transformers with FAISS were used to enable lightweight semantic document retrieval without requiring a managed vector database.
- A local Hugging Face language model was used to satisfy the assignment requirement of offline execution after the initial model download.
- Response verification was implemented as a separate stage to ensure generated answers are supported by retrieved evidence.
- The workflow allows only one retry before returning a safe failure response, preventing infinite execution loops.
- Structured JSON output was included alongside human-readable responses to simplify debugging and future integration with other applications.

---

# Challenges Faced

Some of the main challenges encountered during development included:

- Designing an effective LangGraph workflow with clear node responsibilities.
- Combining information retrieved from multiple documents into a single coherent response.
- Balancing verification logic to reject unsupported responses without blocking correct answers.
- Optimizing inference performance while running entirely on CPU.
- Preventing infinite retries while maintaining reliable answer generation.

These challenges helped improve both the robustness and maintainability of the application.

---

# Known Limitations

The current implementation has a few limitations:

- Response quality depends on the capability of the selected local language model.
- The knowledge base is static and does not support automatic updates.
- Retrieval is limited to the top three most relevant documents.
- The application currently provides a command-line interface and does not include a graphical user interface.
- Verification relies on deterministic rules and simple heuristics rather than a dedicated evaluation model.

---

# Future Improvements

Given additional development time, the following improvements could be implemented:

- Support incremental updates to the knowledge base without rebuilding the entire vector index.
- Introduce a reranking model to improve document retrieval quality.
- Add conversation memory for handling multi-turn interactions.
- Develop a web interface using Streamlit or FastAPI.
- Enhance verification using an additional local evaluation model.
- Improve retrieval performance for larger knowledge bases through document chunking and metadata filtering.

---

# AI Usage Disclosure

AI-assisted development tools were used during implementation for brainstorming, debugging assistance, documentation refinement, and code review.

All generated code and documentation were manually reviewed, modified where necessary, integrated into the application, and tested locally. The final workflow design, implementation, testing, and validation were completed before submission.

---

# Conclusion

This project demonstrates an end-to-end Retrieval-Augmented Generation (RAG) support assistant built with LangGraph and locally hosted Hugging Face models.

The workflow includes intelligent request triage, semantic document retrieval, local response generation, verification, retry handling, and safe responses while maintaining complete offline functionality after the initial model download.

The implementation satisfies the assignment requirements through a modular architecture, structured outputs, execution logging, automated routing tests, and comprehensive documentation.

---

# Author

**Vaishnavi Chavan**

B.Sc. Data Science

Symbiosis Skills and Professional University