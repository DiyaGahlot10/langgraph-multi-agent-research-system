from graphs.workflow import build_graph

def main():
    graph = build_graph()

    print("=" * 60)
    print("AI Multi-Agent Research Assistant")
    print("=" * 60)

    topic = input("\nEnter a research topic: ")

    result = graph.invoke({
        "topic": topic
    })

    print("\n" + "=" * 60)
    print("FINAL REPORT")
    print("=" * 60)

    print(result["report"])


if __name__ == "__main__":
    main()