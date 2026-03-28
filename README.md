# Binance Futures Testnet Trading Bot

## Features
- Place MARKET and LIMIT orders
- Supports BUY and SELL
- CLI-based input
- Logging of requests/responses/errors
- Input validation and error handling

## Setup

1. Clone repo
2. Install dependencies:
   pip install -r requirements.txt

3. Create `.env` file:
   BINANCE_API_KEY=your_key
   BINANCE_API_SECRET=your_secret

## Run Examples

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 64000

## Logs
Check `bot.log` for:
- API requests
- responses
- errors

## Assumptions
- Using Binance Futures Testnet
- Symbol exists and account has balance
