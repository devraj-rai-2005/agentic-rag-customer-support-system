import uuid


def escalation_agent(state):

    state["escalation_ticket"] = {

        "ticket_id":
        str(uuid.uuid4())[:8],

        "priority":
        "HIGH",

        "team":
        state["category"],

        "query":
        state["user_query"]
    }

    return state