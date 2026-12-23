"""Download Micron (MU) daily prices into data/mu_daily.csv.

Data-download helper written with an AI assistant (see README, "Who wrote what").
Source: Yahoo Finance via the yfinance library. It is free but unofficial, so key
days are checked against a second source before being relied on.

Usage:
    python scripts/fetch_prices.py
"""
from pathlib import Path

import yfinance as yf

TICKER = "MU"
START = "2009-01-01"
OUT = Path(__file__).resolve().parents[1] / "data" / "mu_daily.csv"


def main() -> None:
    prices = yf.download(TICKER, start=START, auto_adjust=False, progress=False)
    prices.columns = [c[0] if isinstance(c, tuple) else c for c in prices.columns]
    prices = prices[["Open", "High", "Low", "Close", "Adj Close", "Volume"]]
    prices.index.name = "Date"
    OUT.parent.mkdir(exist_ok=True)
    prices.to_csv(OUT)
    print(f"Saved {len(prices)} days, {prices.index[0].date()} to {prices.index[-1].date()}, to {OUT}")


if __name__ == "__main__":
    main()
