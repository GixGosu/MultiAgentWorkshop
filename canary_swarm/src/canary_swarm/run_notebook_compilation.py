"""
Execute notebook compilation workflow.
Orchestrates all agents to compile research into Jupyter notebook.
"""
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from canary_swarm.notebook_graph import build_notebook_graph
from canary_swarm.schema import CanaryState


def main():
    """
    Run notebook compilation workflow.
    Agents compile all research into canary_swarm_research.ipynb
    """
    print("="*60)
    print("📓 CANARY SWARM NOTEBOOK COMPILATION")
    print("="*60)
    print("Orchestrating agents to compile research notebook...")
    print()
    
    # Build the notebook graph
    app = build_notebook_graph()

    # Initialize state
    initial_state: CanaryState = {
        "metadata": {}
    }

    # Execute workflow
    final_state = app.invoke(initial_state)

    # Print completion
    print()
    print("="*60)
    print("✅ NOTEBOOK COMPILATION COMPLETE!")
    print("="*60)
    print("📓 Output: canary_swarm_research.ipynb")
    print("🎯 Next: Open notebook in Jupyter/VS Code to review")
    print("="*60)


if __name__ == "__main__":
    main()
