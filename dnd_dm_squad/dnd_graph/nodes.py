import json
from typing import Literal

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

from .state import DnDState
from .llm import llm
from . import prompts


def _last_player_message(state: DnDState) -> str:
    for msg in reversed(state.get("messages", [])):
        if msg.type == "human":
            return msg.content
    return ""


def orchestrator_node(state: DnDState) -> dict:
    last_user = _last_player_message(state)
    system = SystemMessage(content=prompts.ORCHESTRATOR_SYSTEM)
    user = HumanMessage(
        content=json.dumps(
            {
                "last_player_input": last_user,
                "campaign_state": state.get("campaign_state", {}),
                "party_state": state.get("party_state", {}),
            }
        )
    )
    resp = llm.invoke([system, user])
    try:
        plan = json.loads(resp.content)
    except Exception:
        plan = {
            "mode": "explore",
            "narrative_goal": ["Move the story forward."],
            "focus_npcs": [],
            "location": "unspecified",
            "stakes": "unspecified",
        }
    return {
        "mode": plan.get("mode", "explore"),
        "scene_spec": plan,
    }


def lore_node(state: DnDState) -> dict:
    system = SystemMessage(content=prompts.LORE_SYSTEM)
    user = HumanMessage(
        content=json.dumps(
            {
                "plan": state.get("scene_spec", {}),
                "campaign_state": state.get("campaign_state", {}),
                "recent_history": [m.content for m in state.get("messages", [])[-10:]],
            }
        )
    )
    resp = llm.invoke([system, user])
    try:
        lore = json.loads(resp.content)
    except Exception:
        lore = {
            "location_detail": "",
            "npc_briefs": [],
            "relevant_history": [],
            "secret_hooks": [],
        }
    return {"lore_context": lore}


def rules_node(state: DnDState) -> dict:
    system = SystemMessage(content=prompts.RULES_SYSTEM)
    user = HumanMessage(
        content=json.dumps(
            {
                "plan": state.get("scene_spec", {}),
                "lore_context": state.get("lore_context", {}),
                "party_state": state.get("party_state", {}),
            }
        )
    )
    resp = llm.invoke([system, user])
    try:
        mech = json.loads(resp.content)
    except Exception:
        mech = {"checks": [], "base_encounter": {}}
    return {"mechanics": mech}


def combat_balance_node(state: DnDState) -> dict:
    if state.get("mode") != "combat":
        # Pass mechanics through unchanged for non-combat.
        return {
            "balanced_encounter": state.get("mechanics", {}).get("base_encounter", {}),
            "mechanics": state.get("mechanics", {}),
        }

    system = SystemMessage(content=prompts.COMBAT_BALANCE_SYSTEM)
    user = HumanMessage(
        content=json.dumps(
            {
                "base_encounter": state.get("mechanics", {}).get("base_encounter", {}),
                "party_state": state.get("party_state", {}),
                "stakes": state.get("scene_spec", {}).get("stakes", ""),
            }
        )
    )
    resp = llm.invoke([system, user])
    try:
        bal = json.loads(resp.content)
    except Exception:
        bal = {
            "balanced_encounter": state.get("mechanics", {}).get("base_encounter", {}),
            "difficulty": "medium",
            "notes": "fallback",
        }

    mechanics = dict(state.get("mechanics", {}))
    if bal.get("balanced_encounter"):
        mechanics["balanced_encounter"] = bal["balanced_encounter"]
    if bal.get("difficulty"):
        mechanics["difficulty"] = bal["difficulty"]

    return {
        "balanced_encounter": bal.get(
            "balanced_encounter",
            state.get("mechanics", {}).get("base_encounter", {}),
        ),
        "mechanics": mechanics,
    }


def narrator_node(state: DnDState) -> dict:
    system = SystemMessage(content=prompts.NARRATOR_SYSTEM)
    user = HumanMessage(
        content=json.dumps(
            {
                "scene_spec": state.get("scene_spec", {}),
                "lore_context": state.get("lore_context", {}),
                "mechanics": state.get("mechanics", {}),
                "balanced_encounter": state.get("balanced_encounter", {}),
            }
        )
    )
    resp = llm.invoke([system, user])
    text = resp.content.strip()
    return {
        "visible_output": text,
        "messages": [AIMessage(content=text)],
    }


def route_after_rules(state: DnDState) -> Literal["combat", "non_combat"]:
    return "combat" if state.get("mode") == "combat" else "non_combat"
