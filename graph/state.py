from typing import TypedDict
from typing import Optional
from typing import List


class CustomerSupportState(
    TypedDict
):

    session_id: str

    user_id: str

    user_query: str

    category: Optional[str]

    retrieved_docs: List[str]

    citations: List[str]

    tool_output: Optional[dict]

    response: Optional[str]

    confidence: float

    reflection: Optional[str]

    retries: int

    escalate: bool

    escalation_ticket: Optional[dict]

    memory: List[str]

    chat_history: List[dict]