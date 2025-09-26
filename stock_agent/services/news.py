from __future__ import annotations
import requests
from typing import List, Dict
from stock_agent.config import SETTINGS

NEWSAPI_URL = "https://newsapi.org/v2/everything"


def get_news_for_tickers(tickers: List[str], page_size: int = 20) -> List[Dict]:
    if not SETTINGS.news_api_key:
        return []
    query = " OR ".join(tickers)
    params = {
        "q": query,
        "language": SETTINGS.news_lang,
        "pageSize": page_size,
        "sortBy": "publishedAt",
        "apiKey": SETTINGS.news_api_key,
    }
    r = requests.get(NEWSAPI_URL, params=params, timeout=20)
    r.raise_for_status()
    data = r.json()
    articles = data.get("articles", [])
    normalized = []
    for a in articles:
        normalized.append({
            "source": a.get("source", {}).get("name"),
            "title": a.get("title"),
            "description": a.get("description"),
            "url": a.get("url"),
            "publishedAt": a.get("publishedAt"),
        })
    return normalized
