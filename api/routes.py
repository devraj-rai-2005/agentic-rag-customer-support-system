from fastapi import APIRouter
from pydantic import BaseModel

from graph.workflow import graph


router = APIRouter()


class ChatRequest(BaseModel):

    user_id: str
    session_id: str
    message: str


@router.post("/chat")
def chat(request: ChatRequest):

    result = graph.invoke({

        "user_id":
        request.user_id,

        "session_id":
        request.session_id,

        "user_query":
        request.message,

        "category":
        None,

        "retrieved_docs":
        [],

        "citations":
        [],

        "tool_output":
        None,

        "response":
        None,

        "confidence":
        0,

        "reflection":
        None,

        "retries":
        0,

        "escalate":
        False,

        "escalation_ticket":
        None,

        "memory":
        [],

        "chat_history":
        []
    })

    return result