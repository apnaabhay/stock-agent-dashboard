# Stock Agent Dashboard

A Streamlit-based dashboard to monitor your stock portfolio, view live prices and alerts, read market news, and gauge sentiment. Includes a simple daily email summary script.

## Features
- Portfolio management stored in `stock_agent/data/portfolio.json`
- Live quotes and % change via Yahoo Finance (`yfinance`)
- Price alerts based on configurable % threshold
- News aggregation via NewsAPI with VADER sentiment scoring
- Daily summary email via SMTP (`stock_agent/monitor.py`)

## Quick Start

### 1) Create and activate a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r stock_agent/requirements.txt
```

### 2) Configure environment
```bash
cp stock_agent/.env.example stock_agent/.env
# Open stock_agent/.env and fill in SMTP_* and NEWS_API_KEY
```
Required variables (see `stock_agent/.env.example`):
- `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `ALERT_EMAIL_TO`
- `NEWS_API_KEY`
- Optional: `PCT_CHANGE_THRESHOLD`, `NEWS_LANG`, `NEWS_COUNTRY`

### 3) Run the Streamlit app
```bash
streamlit run stock_agent/app.py
```
Then open the local URL shown (e.g., http://localhost:8501). In the UI:
- Portfolio: add rows with a `ticker` (e.g., AAPL, MSFT, NVDA) and click Save
- Prices & Alerts: set threshold and click Refresh
- News & Sentiment: requires `NEWS_API_KEY` to load articles and scores

## Daily Email Summary
Run once manually to test after SMTP is configured:
```bash
python stock_agent/monitor.py
```
To schedule daily (macOS cron example):
```bash
crontab -e
0 18 * * * /usr/bin/env PATH=$PATH:/usr/local/bin:/opt/homebrew/bin /usr/bin/python3 /path/to/workspace/stock_agent/monitor.py
```

## Project Layout
```
stock_agent/
  app.py                 # Streamlit UI
  monitor.py             # Daily summary script (SMTP)
  config.py              # Env settings via pydantic + dotenv
  services/              # stocks, news, sentiment, alerts helpers
  data/                  # portfolio.json (gitignored)
  requirements.txt       # dependencies
  README.md              # module-level docs
```

## Development
- Python 3.9+
- Streamlit 1.37+
- See `stock_agent/requirements.txt` for pinned deps.

### Lint/Checks (optional)
A basic CI workflow is included in `.github/workflows/ci.yml` that runs a dependency install and a quick sanity import.

## Security Notes
- Never commit your `.env` or secrets. The root `.gitignore` excludes `.env` and `.venv/`.
- If deploying, use GitHub Actions secrets or your platform’s secret manager.

## License
MIT © 2025 Abhay Girwalkar
