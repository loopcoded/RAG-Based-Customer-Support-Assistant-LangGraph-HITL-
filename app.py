import argparse
from graph_workflow import build_graph

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("query", type=str)
    args = parser.parse_args()

    graph = build_graph()

    result = graph.invoke({
        "query": args.query,
        "context": [],
        "response": "",
        "confidence": 0.0,
        "decision": ""
    })

    print("\nFinal Response:\n")
    print(result["response"])

if __name__ == "__main__":
    main()