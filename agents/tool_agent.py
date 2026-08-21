from tools.registry import TOOLS


def tool_agent(state):

    category = state["category"]

    if category in TOOLS:

        tool = TOOLS[category]

        state["tool_output"] = tool()

    else:

        state["tool_output"] = {}

    return state