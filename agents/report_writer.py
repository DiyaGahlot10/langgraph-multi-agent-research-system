from langchain.agents import create_agent

from agents.llm import llm
from prompts.report_writer_prompt import report_writer_prompt


def create_report_writer_agent():
    """
    Creates the Report Writer Agent.

    Responsibilities:
    - Format verified research.
    - Remove duplication.
    - Produce a clean Markdown report.
    """

    return create_agent(
        model=llm,
        tools=[],
        system_prompt=report_writer_prompt.messages[0].prompt.template,
    )