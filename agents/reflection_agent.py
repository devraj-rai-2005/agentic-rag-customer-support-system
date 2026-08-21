from config.llm import llm


def reflection_agent(state):

    prompt = f"""
    Question:
    {state['user_query']}

    Response:
    {state['response']}

    Determine:

    score:0-1
    should_retry:true/false
    """

    result = llm.invoke(
        prompt
    ).text

    state["reflection"] = result

    return state