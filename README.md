# Simplified Trading Bot (Binance Futures Testnet)

Small Python CLI application to place `MARKET` and `LIMIT` orders on Binance Futures Testnet (USDT-M), with reusable structure, validation, logging, and error handling.

## Features

- Places `MARKET` and `LIMIT` orders
- Supports both sides: `BUY` and `SELL`
- CLI input with validation
- Structured architecture:
  - `bot/client.py`: Binance REST API wrapper (signed requests)
  - `bot/orders.py`: order request model + placement
  - `bot/validators.py`: input validation and normalization
  - `bot/logging_config.py`: file + console logging config
  - `cli.py`: CLI entry point
- Logs API requests, responses, and errors
- Handles invalid input, API failures, and network errors

## Setup

1. Create and activate a Binance Futures Testnet account.
2. Generate API key and secret.
3. Clone/extract this project and open terminal in `trading_bot`.
4. Install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

5. Create `.env` file from example:

```bash
copy .env.example .env
```

6. Fill in your testnet credentials in `.env`:

```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

## Base URL

All requests default to:

`https://testnet.binancefuture.com`

You can override with `--base-url` if needed.

## Usage

Run from the `trading_bot` folder.

### MARKET order example

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 --log-file logs/market_order.log
```

### LIMIT order example

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 75000 --log-file logs/limit_order.log
```

## CLI Arguments

- `--symbol` (required): e.g. `BTCUSDT`
- `--side` (required): `BUY` or `SELL`
- `--type` (required): `MARKET` or `LIMIT`
- `--quantity` (required): positive float
- `--price` (required for `LIMIT`)
- `--base-url` (optional): default is Binance Futures Testnet
- `--log-file` (optional): path to log file

## Output

The app prints:

- Order request summary
- Order response details (`orderId`, `status`, `executedQty`, `avgPrice` when available)
- Success/failure message

## Assumptions

- You are using Binance **Futures Testnet** credentials (not mainnet credentials).
- The selected symbol is valid on USDT-M futures testnet.
- Quantity/price comply with Binance symbol filters (step size, tick size, min notional).

## Logs

Sample logs are included:

- `logs/market_order.log`
- `logs/limit_order.log`

When you run your own orders, these files will be updated with live request/response entries.

## Sample Output

Example MARKET order output:

- Order ID: XXXXX
- Status: FILLED
- Executed Quantity: 0.001
- Average Price: XXXXX

Example LIMIT order output:

- Order ID: XXXXX
- Status: NEW / FILLED