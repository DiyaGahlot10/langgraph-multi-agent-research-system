import requests
from bs4 import BeautifulSoup
from langchain.tools import tool

from tools.schemas import ScrapeInput


@tool(args_schema=ScrapeInput)
def scrape_url(url: str) -> str:
    """
    Scrapes the main textual content from a webpage.

    This tool is useful when the agent wants to read an article in detail
    after discovering it through web search.
    """

    try:
        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": (
                    "Mozilla/5.0 "
                    "(Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 "
                    "(KHTML, like Gecko) "
                    "Chrome/138.0 Safari/537.36"
                )
            },
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.content, "html.parser")

        # Remove unnecessary elements
        for tag in soup([
            "script",
            "style",
            "header",
            "footer",
            "nav",
            "aside",
            "noscript",
            "svg",
            "form",
            "iframe",
        ]):
            tag.decompose()

        # Extract readable text
        text = soup.get_text(separator=" ", strip=True)

        # Remove excessive whitespace/newlines
        text = " ".join(text.split())

        if not text:
            return "No readable content found."

        # Keep the context compact for the LLM
        MAX_CHARS = 1200

        if len(text) > MAX_CHARS:
            text = text[:MAX_CHARS] + "..."

        return text

    except requests.exceptions.Timeout:
        return "Request timed out while fetching the webpage."

    except requests.exceptions.HTTPError as e:
        return f"HTTP Error: {e}"

    except requests.exceptions.RequestException as e:
        return f"Request failed: {e}"

    except Exception as e:
        return f"Scraping failed: {e}"