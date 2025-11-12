from langgraph.graph import StateGraph, START, END

from .state import DnDState
from .nodes import (
    orchestrator_node,
    lore_node,
    rules_node,
    combat_balance_node,
    narrator_node,
    route_after_rules,
)

def build_graph():
    graph = StateGraph(DnDState)

    graph.add_node("orchestrator", orchestrator_node)
    graph.add_node("lore", lore_node)
    graph.add_node("rules", rules_node)
    graph.add_node("combat_balance", combat_balance_node)
    graph.add_node("narrator", narrator_node)

    graph.add_edge(START, "orchestrator")
    graph.add_edge("orchestrator", "lore")
    graph.add_edge("lore", "rules")

    graph.add_conditional_edges(
        "rules",
        route_after_rules,
        {
            "combat": "combat_balance",
            "non_combat": "narrator",
        },
    )

    graph.add_edge("combat_balance", "narrator")
    graph.add_edge("narrator", END)

    return graph.compile()
