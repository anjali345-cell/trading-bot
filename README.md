# Binance Futures Trading Bot

A Python CLI tool to place orders on Binance Futures Testnet.

## Setup
1. Clone the repo.
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file with `BINANCE_API_KEY` and `BINANCE_API_SECRET`.

## How to Run
- **Market Order:** `python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.002`
- **Limit Order:** `python cli.py --symbol BTCUSDT --side BUY --type LIMIT --qty 0.003 --price 50000`

## Logs
All trades are logged in `trading_bot.log`.