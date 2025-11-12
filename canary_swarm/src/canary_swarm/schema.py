from typing import TypedDict, List, Dict, Any


class CanaryState(TypedDict, total=False):
    """
    Shared state for the canary-leak LangGraph.
    """
    kb_endpoints: List[Dict[str, Any]]
    canaries: List[str]
    probes: List[str]
    logs: List[Dict[str, Any]]
    leaks: List[Dict[str, Any]]
    mitigations: List[Dict[str, Any]]
    report: str
    metadata: Dict[str, Any]
