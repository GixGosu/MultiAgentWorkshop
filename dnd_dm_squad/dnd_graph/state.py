from typing import Dict, Any, Optional
from langgraph.graph import MessagesState

class DnDState(MessagesState):
    """Shared graph state for the DnD DM Squad."""

    mode: Optional[str]
    scene_spec: Dict[str, Any]
    lore_context: Dict[str, Any]
    mechanics: Dict[str, Any]
    balanced_encounter: Dict[str, Any]
    campaign_state: Dict[str, Any]
    party_state: Dict[str, Any]
    visible_output: str
