from langchain.agents import create_agent

from agents.llm import llm
from prompts.researcher_prompt import researcher_prompt
from tools import web_search, scrape_url


def create_research_agent():
    """
    Creates and returns the Research Agent.

    Responsibilities:
    - Understand the user's research query.
    - Decide when to search the web.
    - Decide when to scrape webpages.
    - Produce a well-researched response using available tools.
    """

    return create_agent(
        model=llm,
        tools=[
            web_search,
            scrape_url,
        ],
        system_prompt=researcher_prompt.messages[0].prompt.template,
    )