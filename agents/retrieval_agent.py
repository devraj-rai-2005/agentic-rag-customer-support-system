from rag.query_engine import get_context


def retrieval_agent(state):

    result = get_context(
        state["user_query"]
    )

    state["retrieved_docs"] = [
        result["context"]
    ]

    state["citations"] = result[
        "citations"
    ]

    return state