from memory.redis_memory import redis_client
import json


def memory_agent(state):

    session = state["session_id"]

    history = redis_client.get(session)

    if history:

        history = json.loads(history)

    else:

        history = []

    history.append(
        state["user_query"]
    )

    redis_client.set(
        session,
        json.dumps(history)
    )

    state["memory"] = history

    return state