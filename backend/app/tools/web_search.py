from typing import Optional
from app.core.config import settings


async def search_competitors(brand_name: str, niche: str, api_key: Optional[str] = None) -> str:
    """Search for competitor blog content using Tavily. Returns empty string if Tavily not configured."""
    key = api_key or settings.TAVILY_API_KEY
    if not key:
        return ""

    try:
        from tavily import AsyncTavilyClient

        client = AsyncTavilyClient(api_key=key)
        query = f"{niche} blog topics {brand_name} competitors content ideas"
        results = await client.search(query=query, max_results=5, search_depth="basic")

        summaries = []
        for r in results.get("results", []):
            title = r.get("title", "")
            content = (r.get("content") or r.get("snippet") or "")[:300]
            if title and content:
                summaries.append(f"- {title}: {content}")

        return "\n".join(summaries) if summaries else ""
    except Exception:
        return ""
