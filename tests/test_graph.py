from graph.workflow import graph


def test_graph():

    result = graph.invoke({

        "user_id":"u1",

        "session_id":"s1",

        "user_query":"refund",

        "category":None,

        "retrieved_docs":[],

        "citations":[],

        "tool_output":None,

        "response":None,

        "confidence":0,

        "reflection":None,

        "retries":0,

        "escalate":False,

        "escalation_ticket":None,

        "memory":[],

        "chat_history":[]
    })

    assert result