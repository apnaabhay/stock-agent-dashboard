# Stock Agent Dashboard

A Streamlit-based dashboard to monitor your portfolio, get price alerts, read market news, and receive daily email summaries with suggestions.

## Features
- Portfolio management stored in `data/portfolio.json`
- Live quotes and % change via Yahoo Finance (`yfinance`)
- Alerting on % change threshold
- News aggregation via NewsAPI with VADER sentiment scoring
- Daily summary email via SMTP (`monitor.py`)

## Setup
1. Create a virtual environment and install dependencies:
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r stock_agent/requirements.txt
```

2. Configure environment:
```
cp stock_agent/.env.example stock_agent/.env
# Edit stock_agent/.env and fill in SMTP and NEWS_API_KEY
```

3. Run the UI:
```
streamlit run stock_agent/app.py
```

4. Edit your portfolio in the UI (Portfolio tab) or edit `stock_agent/data/portfolio.json` directly.

## Daily Email Summary
Run the monitor script on a schedule (macOS example using launchd or cron):
```
python stock_agent/monitor.py
```

You can add this to cron (runs at 6pm daily):
```
crontab -e
0 18 * * * /usr/bin/env PATH=$PATH:/usr/local/bin:/opt/homebrew/bin /usr/bin/python3 /path/to/your/workspace/stock_agent/monitor.py
```

## Notes
- News requires a NewsAPI key: https://newsapi.org
- Email requires SMTP credentials (Gmail users need an App Password).
- Suggestions are heuristic based on average sentiment; this is not financial advice.
