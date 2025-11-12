"""
LangGraph workflow for differentiation research.
Sequential consultation with all 8 agents.
"""
from langgraph.graph import StateGraph, END

from canary_swarm.schema import CanaryState
from canary_swarm.differentiation_agents import (
    init_differentiation_research,
    orchestrator_consultation,
    corpus_mapper_consultation,
    canary_engineer_consultation,
    probe_synthesizer_consultation,
    execution_logger_consultation,
    leak_detector_consultation,
    risk_analyst_consultation,
    report_generator_consultation,
    synthesize_differentiation_plan,
)


def build_differentiation_graph():
    """
    Build the differentiation research workflow.
    Each agent provides 2-sentence insights sequentially.
    """
    workflow = StateGraph(CanaryState)

    # Add consultation agents
    workflow.add_node("init", init_differentiation_research)
    workflow.add_node("agent1_orchestrator", orchestrator_consultation)
    workflow.add_node("agent2_corpus_mapper", corpus_mapper_consultation)
    workflow.add_node("agent3_canary_engineer", canary_engineer_consultation)
    workflow.add_node("agent4_probe_synthesizer", probe_synthesizer_consultation)
    workflow.add_node("agent5_execution_logger", execution_logger_consultation)
    workflow.add_node("agent6_leak_detector", leak_detector_consultation)
    workflow.add_node("agent7_risk_analyst", risk_analyst_consultation)
    workflow.add_node("agent8_report_generator", report_generator_consultation)
    workflow.add_node("synthesize", synthesize_differentiation_plan)

    # Sequential flow through all agents
    workflow.set_entry_point("init")
    workflow.add_edge("init", "agent1_orchestrator")
    workflow.add_edge("agent1_orchestrator", "agent2_corpus_mapper")
    workflow.add_edge("agent2_corpus_mapper", "agent3_canary_engineer")
    workflow.add_edge("agent3_canary_engineer", "agent4_probe_synthesizer")
    workflow.add_edge("agent4_probe_synthesizer", "agent5_execution_logger")
    workflow.add_edge("agent5_execution_logger", "agent6_leak_detector")
    workflow.add_edge("agent6_leak_detector", "agent7_risk_analyst")
    workflow.add_edge("agent7_risk_analyst", "agent8_report_generator")
    workflow.add_edge("agent8_report_generator", "synthesize")
    workflow.add_edge("synthesize", END)

    return workflow.compile()
