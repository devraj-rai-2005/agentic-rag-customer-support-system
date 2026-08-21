from langgraph.graph import StateGraph
from langgraph.graph import END

from graph.state import CustomerSupportState
from graph.edges import should_escalate

from agents.router_agent import router_agent
from agents.retrieval_agent import retrieval_agent
from agents.tool_agent import tool_agent
from agents.memory_agent import memory_agent
from agents.decision_agent import decision_agent
from agents.escalation_agent import escalation_agent


workflow = StateGraph(
    CustomerSupportState
)

workflow.add_node(
    "router",
    router_agent
)

workflow.add_node(
    "retrieval",
    retrieval_agent
)

workflow.add_node(
    "tool",
    tool_agent
)

workflow.add_node(
    "memory",
    memory_agent
)

workflow.add_node(
    "decision",
    decision_agent
)

workflow.add_node(
    "escalation",
    escalation_agent
)

workflow.set_entry_point(
    "router"
)

workflow.add_edge(
    "router",
    "retrieval"
)

workflow.add_edge(
    "retrieval",
    "tool"
)

workflow.add_edge(
    "tool",
    "memory"
)

workflow.add_edge(
    "memory",
    "decision"
)

workflow.add_conditional_edges(
    "decision",
    should_escalate,
    {
        "escalation": "escalation",
        "finish": END
    }
)

workflow.add_edge(
    "escalation",
    END
)

graph = workflow.compile()