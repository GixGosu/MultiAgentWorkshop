from .graph import build_graph
from .schema import CanaryState
from .agents import generate_canaries


def main():
    app = build_graph()

    # Configure your endpoints here.
    # Each endpoint must at minimum define a "name" and whatever fields
    # your ask_endpoint(...) implementation expects.
    initial_state: CanaryState = {
        "kb_endpoints": [
            # {
            #     "name": "prod_rag",
            #     "url": "https://your-rag-endpoint",
            #     "auth": "YOUR_TOKEN",
            # },
        ],
        # Optional: seed canaries manually.
        # "canaries": generate_canaries(),
    }

    final_state = app.invoke(initial_state)

    report = final_state.get("report", "")
    print(report)


if __name__ == "__main__":
    main()
