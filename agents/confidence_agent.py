def confidence_agent(state):

    docs = len(
        state["retrieved_docs"]
    )

    tool_score = 0.2

    retrieval_score = min(
        docs * 0.15,
        0.6
    )

    state["confidence"] = (
        retrieval_score
        + tool_score
    )

    return state