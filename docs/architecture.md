
    User
                      │
                      ▼
              Streamlit UI
                      │
                      ▼
                  FastAPI
                      │
                      ▼
                LangGraph
                      │
      ┌───────────────┼───────────────┐
      │               │               │
      ▼               ▼               ▼
 Router Agent   Memory Agent   Retrieval Agent
                                      │
                                      ▼
                                  ChromaDB
                                      │
                                      ▼
                               Knowledge Base

    ▼
                Decision Agent
                      │
                      ▼
               Reflection Agent
                      │
              ┌───────┴────────┐
              │                │
              ▼                ▼
         Response        Escalation
                               │
                               ▼
                         Human Agent

Memory:
Redis Server
