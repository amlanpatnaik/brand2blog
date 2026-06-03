import httpx
from bs4 import BeautifulSoup
from typing import Tuple
from app.core.config import settings
from app.core.security import validate_url
from app.schemas.extractor import SourceSignals

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; Brand2Blog/2.0)",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}


async def fetch_url(url: str) -> Tuple[str, SourceSignals]:
    """Fetch a URL and return (clean_content_text, source_signals)."""
    validate_url(url)

    async with httpx.AsyncClient(follow_redirects=True, timeout=settings.REQUEST_TIMEOUT) as client:
        response = await client.get(url, headers=HEADERS)
        response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")

    # Remove noise elements
    for tag in soup.find_all(["script", "style", "iframe", "noscript"]):
        tag.decompose()

    # Collect source signals before further destructive parsing
    title_tag = soup.find("title")
    meta_desc = soup.find("meta", attrs={"name": "description"})
    canonical_tag = soup.find("link", rel="canonical")
    h1_tags = [h.get_text(strip=True) for h in soup.find_all("h1")][:5]
    h2_tags = [h.get_text(strip=True) for h in soup.find_all("h2")][:10]
    nav_labels = list(dict.fromkeys(
        a.get_text(strip=True) for a in soup.find_all("a", href=True)
        if 2 < len(a.get_text(strip=True)) < 35
    ))[:25]
    has_json_ld = bool(soup.find("script", type="application/ld+json"))

    # Extract deduplicated text
    seen: set = set()
    paragraphs = []
    for tag in soup.find_all(["p", "li", "h1", "h2", "h3", "h4", "td"]):
        text = tag.get_text(separator=" ", strip=True)
        if len(text) > 30 and text not in seen:
            paragraphs.append(text)
            seen.add(text)

    content = "\n".join(paragraphs)[: settings.MAX_CONTENT_CHARS]

    source_signals = SourceSignals(
        page_title=title_tag.get_text(strip=True) if title_tag else None,
        meta_description=meta_desc.get("content") if meta_desc else None,
        canonical_url=canonical_tag.get("href") if canonical_tag else None,
        h1_tags=h1_tags,
        h2_tags=h2_tags,
        nav_labels=nav_labels,
        has_json_ld=has_json_ld,
        word_count=len(content.split()),
        fetch_status="ok",
    )

    return content, source_signals
