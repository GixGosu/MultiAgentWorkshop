import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage

from dnd_graph.graph import build_graph
from dnd_graph.state import DnDState

load_dotenv()

graph = build_graph()

def init_state() -> DnDState:
    return {
        "messages": [],
        "mode": None,
        "scene_spec": {},
        "lore_context": {},
        "mechanics": {},
        "balanced_encounter": {},
        "campaign_state": {
            "world": "Homebrew",
            "notes": "Seed your starting region, factions, tone, safety tools, etc."
        },
        "party_state": {
            "members": [],
            "notes": "Inject PCs, levels, HP, resources, flags from your sheet system."
        },
        "visible_output": "",
    }

def main():
    state: DnDState = init_state()
    print("DnD DM Squad online. Type your party's actions. Type 'exit' to quit.")
    while True:
        try:
            user = input("Player > ").strip()
        except EOFError:
            break
        if user.lower() in {"quit", "exit"}:
            break

        if not user:
            continue

        state["messages"].append(HumanMessage(content=user))

        state = graph.invoke(state)

        print("\nDM >", state.get("visible_output", "No output"))
        print()

if __name__ == "__main__":
    main()
