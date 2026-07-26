import os
from utils.config import TAVILY_API_KEY
from langchain.tools import tool
from tavily import TavilyClient
from rich import print
from tools.schemas import SearchInput

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY not found in environment variables.")


def get_tavily_client() -> TavilyClient:
    """Create a Tavily client."""
    return TavilyClient(api_key=TAVILY_API_KEY)


@tool(args_schema=SearchInput)
def web_search(query: str) -> str:
    """
    Search the web for recent and reliable information.

    Returns titles, URLs, and snippets.
    """

    try:
        client = get_tavily_client()

        response = client.search(
            query=query,
            max_results=5,
            search_depth="advanced",
        )

        results = response.get("results", [])

        if not results:
            return "No search results found."

        formatted = []

        for i, result in enumerate(results, start=1):
            formatted.append(
                f"""
Result {i}

Title: {result.get("title", "N/A")}

URL: {result.get("url", "N/A")}

Snippet:
{result.get("content", "No snippet available")}
"""
            )

        return "\n" + "-" * 80 + "\n".join(formatted)

    except Exception as e:
        return f"Search failed: {e}"

