def retry_agent(state):

    retries = state.get(
        "retries",
        0
    )

    retries += 1

    state["retries"] = retries

    return state