import os
from tavily import TavilyClient


def get_tavily_client() -> TavilyClient:
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise ValueError("TAVILY_API_KEY not set. Add it in the sidebar or your .env file.")
    return TavilyClient(api_key=api_key)


def web_search_tool(query: str, max_results: int = 5) -> str:
    """Runs a live web search and returns formatted, source-attributed text."""
    client = get_tavily_client()
    response = client.search(query=query, max_results=max_results, search_depth="advanced")
    results = response.get("results", [])

    if not results:
        return "No results found."

    formatted = []
    for r in results:
        formatted.append(
            f"Source: {r.get('url')}\nTitle: {r.get('title')}\nContent: {r.get('content')}\n"
        )
    return "\n---\n".join(formatted)