"""
Execute the research workflow to compile competitive analysis,
technique research, and KPI recommendations into research_report.md
"""
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from canary_swarm.research_graph import build_research_graph
from canary_swarm.schema import CanaryState


def main():
    """
    Run the research workflow.
    All agents execute sequentially and compile findings into research_report.md
    """
    print("="*60)
    print("🚀 CANARY SWARM RESEARCH WORKFLOW")
    print("="*60)
    print("Starting sequential agent execution...")
    print()
    
    # Build the research graph
    app = build_research_graph()

    # Initialize empty state
    initial_state: CanaryState = {
        "metadata": {}
    }

    # Execute the workflow
    final_state = app.invoke(initial_state)

    # Print completion summary
    print()
    print("="*60)
    metadata = final_state.get("metadata", {})
    print(f"Research Status: {metadata.get('research_status', 'unknown')}")
    print(f"Report File: {metadata.get('report_file', 'research_report.md')}")
    print("="*60)


if __name__ == "__main__":
    main()
