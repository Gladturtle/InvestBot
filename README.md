# InvestBot

A small Python bot that collects stock price data and related news headlines, building a dataset for training a trading/prediction model. Trading runs against an **Alpaca paper-trading** account, so no real money is involved.

## What it does

- **`data.py`**: Pulls 1-minute price bars for AAPL (and NVDA) from Alpaca. Every 10 minutes it saves a row to `stock_data.csv` with:
  - open / close / high / low for 10 consecutive minutes (`min_1_open` … `min_10_low`)
  - the current news headlines for the stock
- **`news_api.py`**: The `newsAPI` class reads the Yahoo Finance RSS feed for a ticker and keeps headlines that mention the company.
  - `get_news(ticker)` returns a list of `"title | description"` strings.
  - `get_scores(ticker)` runs those headlines through the [FinSense ModernBERT](https://huggingface.co/AnkitAI/FinSense-ModernBERT-Financial-News-Sentiment-Analysis) financial sentiment model and returns sentiment probabilities.
  - Supports 15 large Nasdaq tickers (AAPL, NVDA, MSFT, AMZN, GOOGL, META, TSLA, and others).
- **`stock_data.csv`**: The dataset that has been collected so far.

## Setup

```bash
pip install alpaca-py pandas python-dotenv requests torch transformers yfinance
```

Create an `api.env` file containing your Alpaca paper-trading keys:

```
API_KEY=your_key
API_SECRET=your_secret
```

Then update the `load_dotenv(...)` path at the top of `data.py` so it points to your `api.env`.

## Run

```bash
python data.py
```

The script runs until you stop it and adds one row to `stock_data.csv` every 10 minutes. To start a fresh CSV with only headers, call `new_dataset()`.

## Notes

- The bar start date (`2026-12-06`) and the row indices (`1005–1015`) are hardcoded in `data.py`, so you need to change them for each new session.
- `get_scores` downloads the sentiment model the first time you run it.
- Keep `api.env` out of version control. Add it to `.gitignore`.
