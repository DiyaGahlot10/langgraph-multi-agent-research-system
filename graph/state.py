from typing import TypedDict


class ResearchState(TypedDict):
    """
    Shared state passed between all nodes.
    """

    question: str

    research: str

    verification: str

    report: str