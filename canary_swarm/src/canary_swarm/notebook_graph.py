"""
LangGraph workflow for notebook compilation.
Orchestrated agent workflow to compile research into Jupyter notebook.
"""
from langgraph.graph import StateGraph, END

from canary_swarm.schema import CanaryState
from canary_swarm.notebook_agents import (
    notebook_orchestrator,
    corpus_mapper_notebook,
    canary_engineer_notebook,
    probe_synthesizer_notebook,
    execution_logger_notebook,
    leak_detector_notebook,
    risk_analyst_notebook,
    report_generator_notebook,
)


def build_notebook_graph():
    """
    Build notebook compilation workflow.
    Orchestrator -> agents compile sections -> execution logger writes file.
    """
    workflow = StateGraph(CanaryState)

    # Add agents in logical order
    workflow.add_node("orchestrator", notebook_orchestrator)
    workflow.add_node("corpus_mapper", corpus_mapper_notebook)
    workflow.add_node("canary_engineer", canary_engineer_notebook)
    workflow.add_node("probe_synthesizer", probe_synthesizer_notebook)
    workflow.add_node("leak_detector", leak_detector_notebook)
    workflow.add_node("risk_analyst", risk_analyst_notebook)
    workflow.add_node("report_generator", report_generator_notebook)
    workflow.add_node("execution_logger", execution_logger_notebook)

    # Set workflow
    workflow.set_entry_point("orchestrator")
    workflow.add_edge("orchestrator", "corpus_mapper")
    workflow.add_edge("corpus_mapper", "canary_engineer")
    workflow.add_edge("canary_engineer", "probe_synthesizer")
    workflow.add_edge("probe_synthesizer", "leak_detector")
    workflow.add_edge("leak_detector", "risk_analyst")
    workflow.add_edge("risk_analyst", "report_generator")
    workflow.add_edge("report_generator", "execution_logger")
    workflow.add_edge("execution_logger", END)

    return workflow.compile()
