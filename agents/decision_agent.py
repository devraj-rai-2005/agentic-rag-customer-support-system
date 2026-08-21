from config.llm import llm


def decision_agent(state):

    prompt = f"""
You are an enterprise customer support assistant.

Customer Question:
{state['user_query']}

Retrieved Context:
{state['retrieved_docs']}

Tool Output:
{state['tool_output']}

Provide a professional and concise response.

Return only the response text.
"""

    response = llm.invoke(prompt).text

    state["response"] = response
    state["confidence"] = 0.85
    state["escalate"] = state["confidence"] < 0.7

    return state