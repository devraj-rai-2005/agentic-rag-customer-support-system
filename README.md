# 🤖 Agentic RAG Customer Support System

> A production-oriented AI customer support platform powered by **LangGraph, Agentic RAG, Redis Memory, Tool Calling, FastAPI, and Streamlit**.

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Agentic_Workflow-orange.svg)](https://www.langchain.com/langgraph)
[![LangChain](https://img.shields.io/badge/LangChain-LLM_Framework-green.svg)](https://www.langchain.com/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688.svg)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B.svg)](https://streamlit.io/)
[![Redis](https://img.shields.io/badge/Redis-Memory-red.svg)](https://redis.io/)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED.svg)](https://www.docker.com/)

---

## 🚀 Overview

The **Agentic RAG Customer Support System** is an AI-powered customer support platform designed to automate real-world support workflows.

Instead of using a single LLM call, the system uses a **LangGraph-based agentic workflow** where specialized agents collaborate to understand requests, retrieve knowledge, access tools, maintain conversational memory, evaluate confidence, and escalate uncertain cases to human support.

The system combines:

* **Agentic workflow orchestration**
* **Retrieval-Augmented Generation**
* **Persistent conversational memory**
* **Tool calling**
* **Confidence-based decisions**
* **Human escalation**
* **FastAPI backend**
* **Streamlit interface**

---

## 🎯 Core Objective

Build an AI customer support system that can:

```text
Understand → Retrieve → Reason → Act → Reflect → Respond
                         ↓
                  Low Confidence
                         ↓
                 Human Escalation
```

The goal is not simply to generate an answer, but to create a support agent capable of **reasoning through a complete customer-support workflow**.

---

# 🧠 System Architecture

```text
                         ┌─────────────────────┐
                         │       User          │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │    Streamlit UI     │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │      FastAPI        │
                         └──────────┬──────────┘
                                    │
                                    ▼
                    ┌───────────────────────────────┐
                    │        LangGraph              │
                    │                               │
                    │   Router Agent                │
                    │        ↓                      │
                    │   Memory Agent                │
                    │        ↓                      │
                    │   Retrieval Agent             │
                    │        ↓                      │
                    │   Tool Agent                  │
                    │        ↓                      │
                    │   Decision Agent              │
                    │        ↓                      │
                    │   Reflection / Confidence     │
                    │        ↓                      │
                    │   Escalation Agent            │
                    └──────────────┬────────────────┘
                                   │
                    ┌──────────────┼───────────────┐
                    ▼              ▼               ▼
               ChromaDB         Redis          MCP / Tools
              Knowledge Base    Memory         External Actions
                    │              │               │
                    └──────────────┼───────────────┘
                                   ▼
                            Final Response
```

---

# 🤖 Agent Architecture

The system is composed of specialized agents rather than one monolithic agent.

### Router Agent

Determines the intent/category of the incoming customer request.

Example:

```text
"I want a refund"
        ↓
Refund
```

### Memory Agent

Retrieves previous conversation context from Redis to provide session-aware responses.

### Retrieval Agent

Searches the knowledge base using semantic retrieval and provides relevant context to downstream agents.

### Tool Agent

Determines when an external action is required and executes registered tools.

Examples:

* Refund processing
* Payment operations
* Customer support actions

### Decision Agent

Combines:

```text
User Query
+ Retrieved Context
+ Tool Output
```

to generate the final customer-facing response.

### Reflection Agent

Evaluates the generated response and determines whether additional reasoning or processing is required.

### Confidence Agent

Assigns a confidence score to the generated result.

```text
High confidence
      ↓
Return response

Low confidence
      ↓
Human escalation
```

### Escalation Agent

Creates an escalation path when the AI cannot confidently resolve a customer request.

---

# 📚 Agentic RAG Pipeline

The RAG subsystem follows:

```text
Documents
    ↓
Loading
    ↓
Cleaning
    ↓
Chunking
    ↓
Embeddings
    ↓
Vector Database
    ↓
Semantic Retrieval
    ↓
Context
    ↓
Agent Reasoning
    ↓
Response + Citations
```

The system uses **ChromaDB** as the vector store.

---

# 🧠 Persistent Memory

Redis is used to maintain conversational state across requests.

```text
User
 ↓
Session ID
 ↓
Redis
 ↓
Conversation History
 ↓
Memory Agent
 ↓
LangGraph
```

This enables the support system to maintain context instead of treating every message as an isolated request.

---

# 🛠️ Tool Calling

The platform includes a tool registry architecture that allows agents to invoke external actions.

Example:

```text
Customer:
"I want a refund"

        ↓

Router Agent
        ↓
Refund Intent
        ↓
Tool Agent
        ↓
Refund Tool
        ↓
REF001
        ↓
Decision Agent
        ↓
Customer Response
```

Example response:

```text
Your refund request has been successfully initiated.

Refund ID: REF001
Status: Created
```

---

# 👤 Human Escalation

Not every request should be automatically handled by AI.

The system therefore supports confidence-based escalation.

```text
             AI Response
                  │
                  ▼
           Confidence Check
             /          \
            /            \
        High              Low
         │                 │
         ▼                 ▼
     AI Response       Human Support
```

This provides a safer architecture for enterprise customer-support scenarios.

---

# 💻 Tech Stack

| Layer                | Technology           |
| -------------------- | -------------------- |
| Programming Language | Python               |
| Agent Orchestration  | LangGraph            |
| LLM Framework        | LangChain            |
| LLM                  | Google Gemini        |
| RAG                  | LangChain + ChromaDB |
| Vector Database      | ChromaDB             |
| Memory               | Redis                |
| Tool Integration     | MCP / Custom Tools   |
| Backend              | FastAPI              |
| Frontend             | Streamlit            |
| Testing              | Pytest               |
| Containerization     | Docker               |
| Configuration        | Pydantic Settings    |
| Observability        | LangSmith            |

---

# 📁 Project Structure

```text
PROJECT_03_AGENTIC_RAG_CUSTOMER_SUPPORT/
│
├── agents/
│   ├── confidence_agent.py
│   ├── decision_agent.py
│   ├── escalation_agent.py
│   ├── memory_agent.py
│   ├── reflection_agent.py
│   ├── retrieval_agent.py
│   ├── retry_agent.py
│   ├── router_agent.py
│   └── tool_agent.py
│
├── api/
│   └── routes.py
│
├── app/
│   └── main.py
│
├── config/
│   ├── langsmith.py
│   ├── llm.py
│   ├── logger.py
│   └── settings.py
│
├── data/
│   └── chroma_db/
│
├── docs/
│   ├── architecture.md
│   ├── installation.md
│   ├── structure.md
│   ├── tech_stack.md
│   └── workflow.md
│
├── frontend/
│   └── streamlit_app.py
│
├── graph/
│   ├── edges.py
│   ├── nodes.py
│   ├── state.py
│   └── workflow.py
│
├── mcp/
│   └── client.py
│
├── memory/
│   ├── conversation_memory.py
│   ├── redis_memory.py
│   └── session_manager.py
│
├── middleware/
│   ├── error_handler.py
│   └── logger.py
│
├── rag/
│   ├── chunker.py
│   ├── cleaner.py
│   ├── embeddings.py
│   ├── ingest.py
│   ├── loader.py
│   ├── query_engine.py
│   ├── reranker.py
│   ├── retriever.py
│   └── vectordb.py
│
├── tests/
│   ├── test_graph.py
│   └── test_rag.py
│
├── tools/
│   ├── customer_mcp_tool.py
│   ├── payment_tool.py
│   ├── refund_tool.py
│   └── registry.py
│
├── .env.example
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── pytest.ini
└── README.md
```

---

# ⚙️ Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>

cd PROJECT_03_AGENTIC_RAG_CUSTOMER_SUPPORT
```

### 2. Create the environment

```bash
conda create -n dev python=3.10
conda activate dev
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file based on `.env.example`.

```env
GOOGLE_API_KEY=your_google_api_key

MODEL_NAME=your_model_name

CHROMA_PATH=./data/chroma_db

REDIS_HOST=localhost
REDIS_PORT=6379

LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=PROJECT_03_CUSTOMER_SUPPORT
```

---

# 🐳 Run Redis

Start Redis using Docker:

```bash
docker run -d \
  --name redis-project3 \
  -p 6379:6379 \
  redis
```

Verify:

```bash
docker exec -it redis-project3 redis-cli ping
```

Expected:

```text
PONG
```

---

# ▶️ Run the Application

### Start FastAPI

```bash
uvicorn app.main:app --reload
```

Backend:

```text
http://localhost:8000
```

API documentation:

```text
http://localhost:8000/docs
```

### Start Streamlit

In another terminal:

```bash
streamlit run frontend/streamlit_app.py
```

Frontend:

```text
http://localhost:8501
```

---

# 🧪 Testing

Run the complete test suite:

```bash
python -m pytest
```

Current test result:

```text
2 passed
```

The test suite validates:

* LangGraph workflow execution
* RAG query functionality

---

# 🐳 Docker

The project includes Docker configuration for running the application as containerized services.

```bash
docker compose up --build
```

Services:

```text
Redis       → 6379
FastAPI     → 8000
Streamlit   → 8501
```

---

# 💬 Example Interaction

### Customer

```text
Hi, I want a refund.
```

### Agent Workflow

```text
Router Agent
      ↓
Refund Intent
      ↓
Memory Agent
      ↓
Tool Agent
      ↓
Refund Tool
      ↓
REF001
      ↓
Decision Agent
      ↓
Confidence Agent
```

### Response

```text
Hello! I have successfully initiated your refund request.

Your refund ID is REF001 and the current status is "created".
You will be notified once the process is complete.
```

---

# 🔍 Example RAG Interaction

### Customer

```text
How can I reset my password?
```

### System

```text
User Query
    ↓
Router
    ↓
Retrieval Agent
    ↓
ChromaDB
    ↓
Relevant Knowledge
    ↓
Decision Agent
    ↓
Response + Sources
```

This allows the system to answer questions using company-specific knowledge instead of relying solely on the LLM's pretrained knowledge.

---

# 📊 Key Engineering Concepts Demonstrated

This project demonstrates practical implementation of:

* Agentic AI
* Multi-agent systems
* LangGraph state machines
* Retrieval-Augmented Generation
* Vector search
* Semantic retrieval
* Conversational memory
* Redis session management
* Tool calling
* MCP integration
* Human-in-the-loop workflows
* Confidence-based routing
* Retry mechanisms
* API development
* Docker containerization
* Automated testing
* LLM observability

---

# 🔐 Production Considerations

For a production deployment, the architecture can be extended with:

* Authentication and authorization
* Rate limiting
* Production vector database
* Managed Redis
* Structured logging
* Distributed tracing
* Agent evaluation pipelines
* Prompt/version management
* Secret management
* CI/CD
* Monitoring and alerting
* Human support dashboard

---

# 📈 Future Improvements

Potential next-generation improvements include:

* Streaming responses
* Advanced reranking
* Agent evaluation
* LLM-based quality scoring
* Customer sentiment detection
* Automatic ticket prioritization
* CRM integration
* Email support integration
* WhatsApp support integration
* Multi-language customer support
* Production observability dashboard

---

# 🎯 Portfolio Value

This project was designed to demonstrate how modern AI systems can move beyond a simple chatbot architecture.

Instead of:

```text
User → LLM → Response
```

the system implements:

```text
User
 ↓
Router
 ↓
Memory
 ↓
RAG
 ↓
Tools
 ↓
Decision
 ↓
Reflection
 ↓
Confidence
 ↓
Escalation / Response
```

This demonstrates practical experience with **agent orchestration, RAG, memory, tool execution, backend APIs, and production-oriented AI system design**.

---

# 👨‍💻 Author

**DEV**

AI Engineer | Agentic AI | LLM Applications | RAG | LangGraph | Automation

---

## ⭐ If you found this project interesting

Give the repository a ⭐ and feel free to explore the architecture and implementation.
