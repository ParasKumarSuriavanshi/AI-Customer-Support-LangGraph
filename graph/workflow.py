from langgraph.graph import StateGraph, END

from graph.state import SupportState
from graph.profile import extractor_profile
from graph.classify import classify_query
from graph.router import route_agent

from agents.account_agent import account_agent
from agents.billing_agent import billing_agent
from agents.sales_agent import sales_agent
from agents.technical_agent import technical_agent
from agents.memory_agent import memory_agent
from agents.supervisor_agent import supervisor_agent

from memory.checkpoint import memory


def build_graph():
    """Create and compile the customer-support workflow."""
    builder = StateGraph(SupportState)

    builder.add_node("extract_profile", extractor_profile)
    builder.add_node("classify_query", classify_query)

    builder.add_node("sales", sales_agent)
    builder.add_node("technical", technical_agent)
    builder.add_node("billing", billing_agent)
    builder.add_node("account", account_agent)
    builder.add_node("memory", memory_agent)
    builder.add_node("supervisor", supervisor_agent)

    builder.set_entry_point("extract_profile")
    builder.add_edge("extract_profile", "classify_query")

    builder.add_conditional_edges(
        "classify_query",
        route_agent,
        {
            "sales": "sales",
            "technical": "technical",
            "billing": "billing",
            "account": "account",
            "memory": "memory",
        },
    )

    builder.add_edge("sales", "supervisor")
    builder.add_edge("technical", "supervisor")
    builder.add_edge("billing", "supervisor")
    builder.add_edge("account", "supervisor")
    builder.add_edge("memory", "supervisor")

    builder.add_edge("supervisor", END)

    return builder.compile(checkpointer=memory)
