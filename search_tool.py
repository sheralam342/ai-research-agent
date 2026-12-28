from ddgs import DDGS
from crewai.tools import tool


@tool("DuckDuckGo Web Search")
def duckduckgo_search(query: str) -> str:
    """Search the public web with DuckDuckGo. Input should be a focused search query."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=6))

        if not results:
            return f"No search results were found for: {query}"

        formatted = []
        for number, item in enumerate(results, start=1):
            title = item.get("title", "Untitled")
            url = item.get("href", "")
            body = item.get("body", "")
            formatted.append(
                f"{number}. {title}\nURL: {url}\nSnippet: {body}"
            )

        return "\n\n".join(formatted)
    except Exception as exc:
        return f"DuckDuckGo search failed: {type(exc).__name__}: {exc}"
