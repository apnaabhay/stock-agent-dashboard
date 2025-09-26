from __future__ import annotations
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from typing import List, Dict

_an = SentimentIntensityAnalyzer()


def score_text(text: str) -> float:
    if not text:
        return 0.0
    s = _an.polarity_scores(text)
    return s.get("compound", 0.0)


def attach_sentiment(articles: List[Dict]) -> List[Dict]:
    out = []
    for a in articles:
        text = (a.get("title") or "") + " " + (a.get("description") or "")
        score = score_text(text)
        b = dict(a)
        b["sentiment"] = score
        out.append(b)
    return out


def summarize_sentiment(articles: List[Dict]) -> float:
    if not articles:
        return 0.0
    return sum(a.get("sentiment", 0.0) for a in articles) / len(articles)
