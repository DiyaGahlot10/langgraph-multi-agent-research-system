from langgraph.graph import StateGraph, START, END

from graph.state import ResearchState

from graph.nodes import (
    research_node,
    verify_node,
    report_node,
)

builder = StateGraph(ResearchState)

builder.add_node("research", research_node)

builder.add_node("verify", verify_node)

builder.add_node("report", report_node)

builder.add_edge(START, "research")

builder.add_edge("research", "verify")

builder.add_edge("verify", "report")

builder.add_edge("report", END)

graph = builder.compile()