from graph.state import ResearchState

from agents import (
    create_research_agent,
    create_verifier_agent,
    create_report_writer_agent,
)

research_agent = create_research_agent()
verifier_agent = create_verifier_agent()
report_agent = create_report_writer_agent()


def research_node(state: ResearchState):

    response = research_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": state["question"],
                }
            ]
        }
    )

    research = response["messages"][-1].content

    return {
        "research": research
    }


def verify_node(state: ResearchState):

    prompt = f"""
Question:
{state["question"]}

Research:
{state["research"]}
"""

    response = verifier_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": prompt,
                }
            ]
        }
    )

    verification = response["messages"][-1].content

    return {
        "verification": verification
    }


def report_node(state: ResearchState):

    prompt = f"""
Question:
{state["question"]}

Research:
{state["research"]}

Verification:
{state["verification"]}
"""

    response = report_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": prompt,
                }
            ]
        }
    )

    report = response["messages"][-1].content

    return {
        "report": report
    }