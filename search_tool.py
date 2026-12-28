from ddgs import DDGS
from crewai.tools import tool
from pydantic import BaseModel, Field


class SearchInput(BaseModel):
    query: str = Field(
        ...,
        description="A focused search query to search the public web."
    )


@tool("duck_duck_go_web_search")
def duckduckgo_search(query: str) -> str:
    """Search the public web using DuckDuckGo."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=6))

        if not results:
            return f"No search results found for: {query}"

        formatted = []

        for number, item in enumerate(results, start=1):
            formatted.append(
                f"{number}. {item.get('title', 'Untitled')}\n"
                f"URL: {item.get('href', '')}\n"
                f"Snippet: {item.get('body', '')}"
            )

        return "\n\n".join(formatted)

    except Exception as exc:
        return f"DuckDuckGo search failed: {type(exc).__name__}: {exc}"

