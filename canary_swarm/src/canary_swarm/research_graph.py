"""
LangGraph workflow for research phase.
Sequential execution of research agents.
"""
from langgraph.graph import StateGraph, END

from canary_swarm.schema import CanaryState
from canary_swarm.research_agents import (
    research_orchestrator,
    research_competitors,
    research_techniques,
    research_kpis,
    research_finalizer,
)


def build_research_graph():
    """
    Build and compile the research workflow.
    Executes agents sequentially: orchestrator -> competitors -> techniques -> kpis -> finalizer
    """
    workflow = StateGraph(CanaryState)

    # Add research agents
    workflow.add_node("orchestrator", research_orchestrator)
    workflow.add_node("competitors", research_competitors)
    workflow.add_node("techniques", research_techniques)
    workflow.add_node("kpis", research_kpis)
    workflow.add_node("finalizer", research_finalizer)

    # Set entry point
    workflow.set_entry_point("orchestrator")

    # Sequential flow
    workflow.add_edge("orchestrator", "competitors")
    workflow.add_edge("competitors", "techniques")
    workflow.add_edge("techniques", "kpis")
    workflow.add_edge("kpis", "finalizer")
    workflow.add_edge("finalizer", END)

    return workflow.compile()
