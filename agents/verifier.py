from langchain.agents import create_agent

from agents.llm import llm
from prompts.verifier_prompt import VERIFIER_SYSTEM_PROMPT
from tools import web_search, scrape_url


def create_verifier_agent():
    """
    Creates an AI agent responsible for verifying
    research findings using web search and webpage scraping.
    """

    return create_agent(
        model=llm,
        tools=[
            web_search,
            scrape_url,
        ],
        system_prompt=VERIFIER_SYSTEM_PROMPT,
    )