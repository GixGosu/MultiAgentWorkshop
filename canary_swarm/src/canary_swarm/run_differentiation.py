"""
Execute differentiation research workflow.
Consults all 8 agents for 2-sentence insights on competitive differentiation.
"""
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from canary_swarm.differentiation_graph import build_differentiation_graph
from canary_swarm.schema import CanaryState


def main():
    """
    Run differentiation research workflow.
    Each agent contributes insights to differentiation_plan.md
    """
    print("="*60)
    print("🎯 CANARY SWARM DIFFERENTIATION RESEARCH")
    print("="*60)
    print("Consulting all 8 agents for competitive insights...")
    print("Each agent provides 2-sentence recommendations\n")
    
    # Build the differentiation graph
    app = build_differentiation_graph()

    # Initialize state
    initial_state: CanaryState = {
        "metadata": {}
    }

    # Execute workflow
    final_state = app.invoke(initial_state)

    # Print completion
    print()
    metadata = final_state.get("metadata", {})
    status = metadata.get("differentiation_status", "unknown")
    print(f"\nFinal Status: {status}")


if __name__ == "__main__":
    main()
