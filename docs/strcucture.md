
PROJECT_03_AGENTIC_RAG_CUSTOMER_SUPPORT/

├── app/
│
├── agents/
│   ├── router_agent.py
│   ├── retrieval_agent.py
│   ├── tool_agent.py
│   ├── memory_agent.py
│   ├── decision_agent.py
│   └── escalation_agent.py
│
├── graph/
│   ├── state.py
│   ├── nodes.py
│   ├── edges.py
│   └── workflow.py
│
├── rag/
│   ├── loader.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── retriever.py
│   └── vectordb.py
│
├── tools/
│   ├── payment_tool.py
│   ├── order_tool.py
│   ├── refund_tool.py
│   └── customer_tool.py
│
├── memory/
│   ├── redis_memory.py
│   └── conversation_memory.py
│
├── api/
│   └── routes.py
│
├── frontend/
│   └── streamlit_app.py
│
├── prompts/
│   ├── router.txt
│   ├── retrieval.txt
│   ├── decision.txt
│   └── escalation.txt
│
├── config/
│   └── settings.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── tests/
│
├── logs/
│
├── docker/
│
├── requirements.txt
├── .env
├── main.py
└── README.md
