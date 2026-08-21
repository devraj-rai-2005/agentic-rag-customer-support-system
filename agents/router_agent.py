from config.llm import llm


def router_agent(state):

    query = state["user_query"]

    prompt = f"""
    Classify customer query.

    Categories:
    billing
    technical
    refund
    account
    general

    Query:
    {query}

    Return only category.
    """

    response = llm.invoke(prompt)

    category = response.text.strip().lower()

    state["category"] = category

    return state