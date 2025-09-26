from __future__ import annotations
import json
import sys
from pathlib import Path
import pandas as pd
import streamlit as st

# Ensure project root is on sys.path when running via Streamlit
_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from stock_agent.services.stocks import fetch_quotes
from stock_agent.services.news import get_news_for_tickers
from stock_agent.services.sentiment import attach_sentiment, summarize_sentiment
from stock_agent.config import SETTINGS

DATA_DIR = Path(__file__).parent / "data"
PORTFOLIO_PATH = DATA_DIR / "portfolio.json"

st.set_page_config(page_title="Stock Agent Dashboard", layout="wide")


def load_portfolio():
    if not PORTFOLIO_PATH.exists():
        return {"owner": "", "positions": []}
    return json.loads(PORTFOLIO_PATH.read_text())


def save_portfolio(data):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    PORTFOLIO_PATH.write_text(json.dumps(data, indent=2))


with st.sidebar:
    st.title("Stock Agent")
    page = st.radio("Pages", ["Portfolio", "Prices & Alerts", "News & Sentiment", "Settings"], index=0)

if page == "Portfolio":
    st.header("Portfolio")
    pf = load_portfolio()
    owner = st.text_input("Owner", value=pf.get("owner", ""))

    positions = pf.get("positions", [])
    st.subheader("Positions")

    # Editable table
    df = pd.DataFrame(positions)
    edited = st.data_editor(df, num_rows="dynamic")
    if st.button("Save Portfolio"):
        new_pf = {"owner": owner, "positions": edited.fillna("").to_dict(orient="records")}
        save_portfolio(new_pf)
        st.success("Saved!")

elif page == "Prices & Alerts":
    st.header("Live Prices & Alerts")
    pf = load_portfolio()
    tickers = [p["ticker"] for p in pf.get("positions", []) if p.get("ticker")]
    if not tickers:
        st.info("Add positions in the Portfolio page to see prices.")
    else:
        col1, col2 = st.columns([3, 1])
        with col2:
            threshold = st.number_input("Alert threshold %", value=float(SETTINGS.pct_change_threshold), step=0.5)
            refresh = st.button("Refresh")
        if refresh:
            quotes = fetch_quotes(tickers)
            st.dataframe(quotes, use_container_width=True)
            alerts = quotes[quotes["pct_change"].abs() >= threshold]
            if not alerts.empty:
                st.warning("Alerts triggered:")
                st.dataframe(alerts, use_container_width=True)
            else:
                st.success("No alerts at current threshold")


elif page == "News & Sentiment":
    st.header("Market News & Sentiment")
    pf = load_portfolio()
    tickers = [p["ticker"] for p in pf.get("positions", []) if p.get("ticker")]
    if not tickers:
        st.info("Add positions in the Portfolio page to see news.")
    else:
        articles = get_news_for_tickers(tickers, page_size=25)
        arts = attach_sentiment(articles)
        avg_sent = summarize_sentiment(arts)
        st.metric("Average Sentiment", f"{avg_sent:.3f}")
        for a in arts:
            st.write(f"### {a['title']}")
            st.caption(f"{a.get('source','')} • {a.get('publishedAt','')}")
            if a.get('description'):
                st.write(a['description'])
            st.write(f"Sentiment: {a['sentiment']:.2f}")
            st.write(f"[Link]({a['url']})")
            st.divider()

elif page == "Settings":
    st.header("Settings")
    st.write("Environment-based settings are read from `.env`. Use the values below as references.")
    st.code("""
SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS
ALERT_EMAIL_TO
NEWS_API_KEY
PCT_CHANGE_THRESHOLD
NEWS_LANG, NEWS_COUNTRY
""", language="bash")
    st.write("Current threshold:", SETTINGS.pct_change_threshold)
    st.info("To enable news and email, copy stock_agent/.env.example to stock_agent/.env and fill in values.")
