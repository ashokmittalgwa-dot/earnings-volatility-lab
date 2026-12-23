# Earnings-Volatility Lab

How the options market prices earnings reports, compared with what the stock actually does afterwards.

Before a company reports earnings, option prices imply how far the stock is expected to move. This lab measures that **implied move**, compares it with the **realised move**, and asks whether the gap (the volatility risk premium) is large and stable enough to matter. It starts with Micron (MU) and extends to four other stocks.

> Work in progress, started December 2026. Results are added only once the code that produces them is in this repo.

## Questions

1. For each earnings report, how big was the implied move, and how big was the realised move?
2. How often does the market overprice the move (move ratio below 1), and by how much?
3. What happens to implied volatility right after the report (IV crush)?
4. After realistic costs (bid-ask spreads, commissions), would selling or buying earnings straddles and iron condors have made money, and how bad were the losing quarters?
5. How well calibrated are my own pre-earnings forecasts, recorded before each report and never edited?

## How moves are measured

- Implied move: the at-the-money straddle price divided by the stock price, both at the close before the report.
- Realised move: the close-to-close move from that close into the first trading session after the report.

## Getting started

```bash
git clone https://github.com/ashokmittalgwa-dot/earnings-volatility-lab.git
cd earnings-volatility-lab
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python scripts/fetch_prices.py   # downloads MU daily prices into data/
jupyter lab
```

## Repo layout

| Path | What it is |
|---|---|
| `scripts/` | Data download scripts |
| `reference_data/` | Small reference tables, such as earnings dates |
| `GLOSSARY.md` | Exact meaning of every term used here |
| `requirements.txt` | Python packages needed |

Raw data files are not committed. Run the scripts in `scripts/` to download them into `data/`.

## Data sources

- Daily stock prices: Yahoo Finance via the `yfinance` library (free, unofficial; key days cross-checked).
- Historical option prices: free end-of-day option chains (2019 onward); Duke's WRDS OptionMetrics database for earlier years.
- Earnings dates and times: company press releases (69 MU after-close reports since December 2009, in `reference_data/`).

## Who wrote what

I (Ashok Mittal) write the analysis: calculations, tables, charts and backtest logic. Data-download plumbing was written with help from an AI assistant and is marked as such at the top of each file.

## Disclaimer

Research and paper trading only. Nothing here is investment advice.
