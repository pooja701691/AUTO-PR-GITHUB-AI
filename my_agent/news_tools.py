from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Iterable
from xml.etree import ElementTree

import requests


def _parse_pub_date(value: str | None) -> str | None:
    if not value:
        return None

    try:
        parsed = parsedate_to_datetime(value)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.astimezone(timezone.utc).isoformat()
    except (TypeError, ValueError):
        return None


def _google_news_feed(query: str, max_results: int) -> list[dict]:
    url = "https://news.google.com/rss/search"
    response = requests.get(
        url,
        params={"q": f"{query} when:7d", "hl": "en-US", "gl": "US", "ceid": "US:en"},
        timeout=15,
        headers={"User-Agent": "AUTOPR-AI-News/1.0"},
    )
    response.raise_for_status()

    root = ElementTree.fromstring(response.content)
    articles: list[dict] = []
    for item in root.findall(".//item")[:max_results]:
        source = item.find("source")
        articles.append(
            {
                "title": (item.findtext("title") or "").strip(),
                "url": (item.findtext("link") or "").strip(),
                "published_at": _parse_pub_date(item.findtext("pubDate")),
                "source": source.text.strip() if source is not None and source.text else None,
            }
        )

    return [article for article in articles if article["title"] and article["url"]]


def get_ai_news(topic: str = "artificial intelligence", max_results: int = 5) -> dict:
    """Fetch recent AI news from Google News RSS."""
    topic = (topic or "artificial intelligence").strip()
    if len(topic) > 120:
        return {"status": "error", "message": "Topic must be 120 characters or fewer."}

    max_results = max(1, min(int(max_results), 20))
    queries: Iterable[str] = (
        topic,
        "artificial intelligence",
        "AI",
    )

    errors: list[str] = []
    seen_urls: set[str] = set()
    articles: list[dict] = []

    for query in queries:
        try:
            for article in _google_news_feed(query, max_results):
                if article["url"] not in seen_urls:
                    articles.append(article)
                    seen_urls.add(article["url"])
                if len(articles) >= max_results:
                    break
        except requests.RequestException as error:
            errors.append(str(error))
        except ElementTree.ParseError as error:
            errors.append(str(error))

        if len(articles) >= max_results:
            break

    if articles:
        return {
            "status": "success",
            "topic": topic,
            "article_count": len(articles),
            "articles": articles,
        }

    message = "No recent news was found for the requested topic."
    if errors:
        message = f"Could not retrieve recent news. Provider error: {errors[-1]}"

    return {"status": "error", "message": message}
