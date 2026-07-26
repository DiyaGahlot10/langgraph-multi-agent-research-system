from pydantic import BaseModel, HttpUrl


class SearchInput(BaseModel):
    """Input schema for the Tavily search tool."""

    query: str


class ScrapeInput(BaseModel):
    """Input schema for the web scraper."""

    url: HttpUrl