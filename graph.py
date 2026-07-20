from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

from state import AgentState
from agents.researcher import researcher_node
from agents.analyst import analyst_node
from agents.writer import writer_node


def route_task(state: AgentState) -> str:
    """Entry-point router: decide which agent runs first based on task_type."""
    task_type = state["task_type"]
    if task_type == "document_analysis":
        return "analyst"
    # web_research and hybrid both start at the researcher
    return "researcher"


def after_researcher(state: AgentState) -> str:
    """After web search, hybrid tasks still need the analyst; pure web_research
    tasks go straight to the writer."""
    if state["task_type"] == "hybrid":
        return "analyst"
    return "writer"


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("researcher", researcher_node)
    graph.add_node("analyst", analyst_node)
    graph.add_node("writer", writer_node)

    graph.set_conditional_entry_point(
        route_task,
        {
            "researcher": "researcher",
            "analyst": "analyst",
        },
    )

    graph.add_conditional_edges(
        "researcher",
        after_researcher,
        {
            "analyst": "analyst",
            "writer": "writer",
        },
    )

    graph.add_edge("analyst", "writer")
    graph.add_edge("writer", END)

    checkpointer = MemorySaver()

    # Human-in-the-loop gate: execution pauses right before the researcher node
    # (i.e. before any paid/live web search call) and waits for explicit approval.
    # This gate is only hit on paths that actually route through "researcher" —
    # pure document_analysis tasks skip it entirely since they never enter that node.
    compiled = graph.compile(checkpointer=checkpointer, interrupt_before=["researcher"])
    return compiled