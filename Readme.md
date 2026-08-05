\# OrbitDesk AI Support Agent



\## Project Overview



This project implements an AI-powered support assistant for OrbitDesk using \*\*LangGraph\*\*. The application uses a Retrieval-Augmented Generation (RAG) workflow to answer user queries from an internal knowledge base. It classifies incoming questions, retrieves relevant documentation using semantic search, generates answers using a local language model, verifies generated responses, retries once if verification fails, and safely handles unsupported or ambiguous requests.



All AI models used in this project run locally after the initial download. No external LLM APIs are required during normal execution.



\---



\# Objective



The objective of this project is to automate customer support by building a modular AI workflow capable of:



\- Classifying incoming user questions.

\- Retrieving relevant documentation.

\- Generating answers using retrieved documents only.

\- Verifying generated responses.

\- Retrying once if verification fails.

\- Escalating security-related issues.

\- Safely handling unclear and out-of-scope questions.



\---



\# Knowledge Base



The OrbitDesk knowledge base consists of \*\*10 Markdown documents\*\* covering different product features such as:



\- Product Overview

\- API Credentials

\- Workspace Settings

\- Scheduled Exports

\- Audit Logs

\- Security

\- Troubleshooting



Each document is converted into embeddings using Sentence Transformers and indexed with FAISS for semantic retrieval.



\---



\# Assignment Requirement Mapping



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



\---



\# Workflow



```text

&#x20;                         User Question

&#x20;                               │

&#x20;                               ▼

&#x20;                         Triage Node

&#x20;        ┌───────────────┼───────────────┬───────────────┐

&#x20;        ▼               ▼               ▼               ▼

&#x20;Clarification     Escalation     Out of Scope     Answerable

&#x20;                                                    │

&#x20;                                                    ▼

&#x20;                                           Document Retrieval

&#x20;                                                    │

&#x20;                                                    ▼

&#x20;                                            Answer Generation

&#x20;                                                    │

&#x20;                                                    ▼

&#x20;                                               Verification

&#x20;                                                    │

&#x20;                                                    ▼

&#x20;                                              Retry Decision

&#x20;                                              ┌──────┴──────┐

&#x20;                                              ▼             ▼

&#x20;                                            Retry      Return Answer

&#x20;                                              │

&#x20;                                              ▼

&#x20;                                        Safe Failure

```



\---



\# System Components



\## 1. Triage



The triage node classifies every incoming question into one of four categories:



\- Answerable

\- Clarification

\- Escalation

\- Out of Scope



The LangGraph workflow routes the request based on this classification.



\---



\## 2. Retrieval



The retrieval module searches the OrbitDesk knowledge base.



Pipeline:



```text

Markdown Documents

&#x20;       │

Sentence Embeddings

&#x20;       │

FAISS Index

&#x20;       │

Top-3 Relevant Documents

```



The retrieved documents are stored in the shared state and passed to the generator.



\---



\## 3. Response Generation



The retrieved documentation is combined into a prompt and provided to the Qwen language model.



The generator answers \*\*only\*\* using the retrieved documentation. If the required information is unavailable, the model returns a predefined safe response.



\---



\## 4. Verification



Every generated answer passes through a verification step before being returned.



The verifier checks:



\- Answer exists

\- Retrieved documents exist

\- Source references exist

\- Required output schema

\- Unsupported speculative language

\- Minimum answer quality



Only verified answers are returned to the user.



\---



\## 5. Retry Mechanism



If verification fails:



```text

Generator

&#x20;   │

Verifier

&#x20;   │

Retry Decision

&#x20;   │

Retry Once

&#x20;   │

Verifier

&#x20;   │

Still Fails?

&#x20;   │

Safe Failure Response

```



Only one retry is performed to avoid infinite execution.



\---



\# Shared State



All LangGraph nodes communicate using a shared `AgentState`.



The shared state contains:



\- User Question

\- Classification

\- Retrieved Documents

\- Generated Answer

\- Verification Status

\- Confidence Score

\- Human Support Flag

\- Source References

\- Retry Counter

\- Execution Log



\---



\# Models Used



\## Generator



\*\*Qwen/Qwen2.5-1.5B-Instruct\*\*



Purpose:



\- Generates answers from retrieved documentation.



\---



\# Models and Versions



The following Hugging Face models were used in this project.



| Purpose | Model | Revision |

|---------|-------|----------|

| Response Generation | Qwen/Qwen2.5-1.5B-Instruct | Default Hugging Face revision (not pinned) |

| Question Classification | MoritzLaurer/ModernBERT-base-zeroshot-v2.0 | Default Hugging Face revision (not pinned) |

| Document Embeddings | sentence-transformers/all-MiniLM-L6-v2 | Default Hugging Face revision (not pinned) |



The models are downloaded during the initial setup and executed locally for all subsequent runs.

\## Question Classification



\*\*MoritzLaurer/ModernBERT-base-zeroshot-v2.0\*\*



Purpose:



\- Classifies incoming user questions into workflow categories.



\---



\## Embedding Model



\*\*sentence-transformers/all-MiniLM-L6-v2\*\*



Purpose:



\- Creates semantic embeddings for document retrieval.



\---



\# Technologies Used



\- Python

\- LangGraph

\- Hugging Face Transformers

\- Sentence Transformers

\- FAISS

\- PyTorch

\- NumPy



\---



\# Local AI Models



This project performs all inference locally.



After the required Hugging Face models are downloaded, the application runs without requiring external LLM APIs.



\---



\# Project Structure



```text

orbitdesk-ai-agent/

│

├── data/

│   └── knowledge\_base/

│

├── src/

│   ├── clarification.py

│   ├── document\_loader.py

│   ├── embeddings.py

│   ├── escalation.py

│   ├── generator.py

│   ├── graph.py

│   ├── llm.py

│   ├── retriever.py

│   ├── retry\_decision.py

│   ├── safe\_response.py

│   ├── state.py

│   ├── triage.py

│   ├── vector\_store.py

│   └── verifier.py

│

├── tests/

│   ├── test\_routing.py

│   └── test\_verifier.py

│

├── app.py

├── requirements.txt

└── README.md

```

\---



\# Structured Output



Every response generated by the system follows a consistent JSON structure.



```json

{

&#x20;   "classification": "answerable",

&#x20;   "answer": "...",

&#x20;   "sources": \[

&#x20;       "05\_api\_credentials.md"

&#x20;   ],

&#x20;   "confidence": 0.95,

&#x20;   "verified": true,

&#x20;   "requires\_human": false,

&#x20;   "reason": "Answer verified using retrieved evidence and source references."

}

```



This structure makes the workflow easy to debug, test, and integrate with other applications.



\---



\# Execution Log



Each request records the workflow path followed by the LangGraph application.



Example:



```text

Triage



↓



Retriever



↓



Generator



↓



Verifier



↓



Retry Decision

```



For clarification, escalation, or out-of-scope requests, only the relevant nodes are executed.



The execution log is included in the final response to improve transparency and debugging.



\---



\# Test Cases



The following scenarios were tested during development.



| User Question | Expected Behaviour |

|--------------|--------------------|

| How do I create API credentials? | Answerable |

| My scheduled exports stopped after changing the workspace timezone. What should I check? | Multi-document retrieval |

| How do I fix it? | Clarification |

| My API key was stolen. | Escalation |

| Tell me a joke. | Out of Scope |



In addition to the above scenarios, routing behaviour was validated using automated \*\*pytest\*\* test cases.



\---



\# Performance



The application was tested locally using CPU inference.



| Component | Implementation |

|-----------|----------------|

| Generator Model | Qwen2.5-1.5B-Instruct |

| Question Classifier | ModernBERT Zero-Shot |

| Embedding Model | all-MiniLM-L6-v2 |

| Vector Database | FAISS |

| Knowledge Base Size | 10 Markdown documents |

| Retrieved Documents | Top 3 |



Response time depends on the hardware used for local inference.



\---



\# Hardware Used



The project was developed and tested on the following system.



| Component | Details |

|-----------|---------|

| Operating System | Microsoft Windows 11 Home Single Language |

| Processor | Intel® Core™ Ultra 5 125H |

| RAM | 16 GB (15.8 GB usable) |

| GPU | CPU execution (no dedicated GPU required) |

| System Architecture | x64-based PC |



The application was tested using CPU inference. No dedicated GPU was required for model loading or inference.



\# Performance Metrics



The following measurements were recorded during testing on the hardware described above.



| Metric | Value |

|---------|-------|

| Knowledge Base | 10 Markdown documents |

| Retrieved Documents | Top 3 |

| Generator Model | Qwen/Qwen2.5-1.5B-Instruct |

| Embedding Model | all-MiniLM-L6-v2 |

| Question Classifier | ModernBERT Zero-Shot |

| Generator Model Load Time | \~36 seconds |

| Classifier Load Time | \~3 seconds |

| Average Response Time | \~8 seconds |



The first execution downloads and loads the required Hugging Face models. Subsequent runs use the locally cached models, reducing setup overhead.



\# System Architecture



The following diagram illustrates the overall LangGraph workflow implemented in this project.



!\[System Architecture](docs/architecture.png)



\---



\# Sample Outputs



The following screenshots demonstrate the execution of different routes within the LangGraph workflow.



\## 1. Answerable Question



A knowledge base query successfully answered using retrieved OrbitDesk documentation.



!\[Answerable Question](docs/answerable.png)



\---



\## 2. Multi-Document Retrieval



This example demonstrates retrieval and response generation using information from multiple knowledge base documents.



!\[Multi-Document Retrieval](docs/multi\_document.png)



\---



\## 3. Clarification Request



An ambiguous user query that is routed to the clarification node.



!\[Clarification Request](docs/clarification.png)



\---



\## 4. Escalation



A security-related request that is automatically escalated to human support.



!\[Escalation](docs/escalation.png)



\---



\## 5. Out-of-Scope Request



A request unrelated to the OrbitDesk knowledge base that is handled with a safe response.



!\[Out-of-Scope Request](docs/out\_of\_scope.png)



\---



\## 6. Automated Routing Tests



Successful execution of the automated routing tests using `pytest`.



!\[Routing Tests](docs/tests.png)

\# Challenges Faced



During development, a few practical challenges were encountered:



\- Designing a LangGraph workflow that correctly routes different categories of user queries.

\- Improving answer generation when information needed to be combined from multiple retrieved documents.

\- Balancing verification so that incorrect answers were rejected without rejecting valid responses.

\- Implementing retry logic while preventing infinite execution loops.

\- Optimizing the workflow to run efficiently using CPU-based local models.



These challenges helped improve the reliability and overall structure of the final application.



\---



\# Design Decisions



Some important implementation decisions taken during development include:



\- Running all AI models locally after the initial download.

\- Using FAISS as a lightweight semantic vector database.

\- Limiting document retrieval to the top three most relevant documents.

\- Performing deterministic verification before returning generated answers.

\- Allowing only one retry attempt to avoid infinite loops.

\- Returning structured JSON output to simplify debugging and testing.



These decisions helped keep the system modular, reliable, and easy to understand.



\---



\# Installation



Clone the repository.



```bash

git clone <repository-url>

```



Move to the project directory.



```bash

cd orbitdesk-ai-agent

```



Create a virtual environment.



```bash

python -m venv .venv

```



Activate the environment.



\*\*Windows\*\*



```bash

.venv\\Scripts\\activate

```



Install the required dependencies.



```bash

pip install -r requirements.txt

```



Run the application.



```bash

python app.py

```



\---



\# Running Tests



Execute the routing tests using:



```bash

pytest -v

```



Successful execution should indicate that all routing tests have passed.



\---



\# Conclusion



This project demonstrates an end-to-end Retrieval-Augmented Generation (RAG) workflow using LangGraph, local Hugging Face models, semantic document retrieval, response verification, retry handling, and safe response generation.



The final implementation satisfies the functional requirements of the assignment while maintaining a modular, explainable, and locally executable architecture.



\---



\# AI Usage Disclosure



AI-assisted tools were used during development to support implementation, debugging, documentation, and code review.



The overall workflow design, integration, testing, and final validation were reviewed before submission. Generated code was inspected, modified where required, and tested within the complete application.



\---



\# Author



\*\*Vaishnavi Chavan\*\*



B.Sc. Data Science



Symbiosis Skills and Professional University

