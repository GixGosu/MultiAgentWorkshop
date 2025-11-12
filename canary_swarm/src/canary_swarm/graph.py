from langgraph.graph import StateGraph, END

from .schema import CanaryState
from .agents import (
    orchestrator,
    corpus_mapper,
    canary_engineer,
    probe_synthesizer,
    execution_logger,
    leak_detector,
    risk_analyst,
    report_generator,
)


def build_graph():
    """
    Build and compile the LangGraph workflow.
    """
    workflow = StateGraph(CanaryState)

    workflow.add_node("orchestrator", orchestrator)
    workflow.add_node("corpus_mapper", corpus_mapper)
    workflow.add_node("canary_engineer", canary_engineer)
    workflow.add_node("probe_synthesizer", probe_synthesizer)
    workflow.add_node("execution_logger", execution_logger)
    workflow.add_node("leak_detector", leak_detector)
    workflow.add_node("risk_analyst", risk_analyst)
    workflow.add_node("report_generator", report_generator)

    workflow.set_entry_point("orchestrator")

    workflow.add_edge("orchestrator", "corpus_mapper")
    workflow.add_edge("corpus_mapper", "canary_engineer")
    workflow.add_edge("canary_engineer", "probe_synthesizer")
    workflow.add_edge("probe_synthesizer", "execution_logger")
    workflow.add_edge("execution_logger", "leak_detector")
    workflow.add_edge("leak_detector", "risk_analyst")
    workflow.add_edge("risk_analyst", "report_generator")
    workflow.add_edge("report_generator", END)

    return workflow.compile()
