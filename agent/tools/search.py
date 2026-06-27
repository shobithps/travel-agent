"""Web search tool backed by Tavily."""

from langchain_tavily import TavilySearch

search_web = TavilySearch(
    max_results=5,
    topic="general",
    search_depth="basic",
    name="search_web",
    description=(
        "Search the web for travel information: attractions, restaurants, "
        "local transport, cultural tips, opening hours, typical costs. "
        "Input is a natural-language query string."
    ),
)
