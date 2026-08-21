def next_step(state):

    if state["confidence"] < 0.5:

        if state["retries"] < 2:
            return "retry"

        return "escalation"

    return "finish"


def should_escalate(state):

    if state["escalate"]:
        return "escalation"

    return "finish"