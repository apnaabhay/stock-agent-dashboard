from __future__ import annotations
import json
from pathlib import Path
from typing import List
from stock_agent.services.stocks import fetch_quotes
from stock_agent.services.news import get_news_for_tickers
from stock_agent.services.sentiment import attach_sentiment, summarize_sentiment
from stock_agent.services.alerts import send_email, format_price_alerts
from stock_agent.config import SETTINGS

DATA_DIR = Path(__file__).parent / "data"
PORTFOLIO_PATH = DATA_DIR / "portfolio.json"


def load_portfolio() -> List[str]:
    if not PORTFOLIO_PATH.exists():
        return []
    data = json.loads(PORTFOLIO_PATH.read_text())
    return [p.get("ticker") for p in data.get("positions", []) if p.get("ticker")]


def run_daily_check():
    tickers = load_portfolio()
    df = fetch_quotes(tickers)
    threshold = SETTINGS.pct_change_threshold

    alerts = []
    for _, row in df.iterrows():
        pct = row.get("pct_change")
        if pct is not None and abs(pct) >= threshold:
            alerts.append(row.to_dict())

    # News and sentiment
    articles = get_news_for_tickers(tickers, page_size=20)
    arts = attach_sentiment(articles)
    avg_sent = summarize_sentiment(arts)

    # Build email
    body_lines = []
    if alerts:
        body_lines.append(format_price_alerts(alerts))
        body_lines.append("")

    body_lines.append(f"Average market/news sentiment: {avg_sent:.3f}")

    # Basic suggestion
    suggestion = "Hold"
    if avg_sent > 0.2:
        suggestion = "Bullish bias: consider adding on strength"
    elif avg_sent < -0.2:
        suggestion = "Bearish bias: consider trimming or hedging"
    body_lines.append(f"Suggestion: {suggestion}")

    # Top headlines
    body_lines.append("")
    body_lines.append("Top Headlines:")
    for a in arts[:10]:
        body_lines.append(f"- {a['title']} (score {a['sentiment']:.2f})\n  {a['url']}")

    body = "\n".join(body_lines)

    # Send only when there's something to report: alerts or news
    should_send = bool(alerts) or bool(arts)
    if should_send:
        send_email(subject="Daily Stock Monitor", body=body)


if __name__ == "__main__":
    run_daily_check()
