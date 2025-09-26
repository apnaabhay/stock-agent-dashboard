from __future__ import annotations
import yfinance as yf
import pandas as pd
from typing import List, Dict


def fetch_quote(ticker: str) -> Dict:
    tk = yf.Ticker(ticker)
    info = tk.fast_info
    price = info.last_price
    prev_close = info.previous_close
    pct = None
    if price is not None and prev_close not in (None, 0):
        pct = (price - prev_close) / prev_close * 100.0
    return {
        "ticker": ticker,
        "price": float(price) if price is not None else None,
        "prev_close": float(prev_close) if prev_close is not None else None,
        "pct_change": pct,
        "currency": info.currency,
        "exchange": info.exchange,
    }


def fetch_quotes(tickers: List[str]) -> pd.DataFrame:
    rows = [fetch_quote(t) for t in tickers]
    df = pd.DataFrame(rows)
    return df
