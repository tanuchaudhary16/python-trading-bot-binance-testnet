from __future__ import annotations

import argparse
import logging
import os
import sys

from dotenv import load_dotenv

from bot.client import BinanceAPIError, BinanceClient
from bot.logging_config import configure_logging
from bot.orders import OrderRequest, place_order


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Place Binance Futures Testnet orders (USDT-M)."
    )
    parser.add_argument("--symbol", required=True, help="Trading pair, e.g., BTCUSDT")
    parser.add_argument("--side", required=True, help="Order side: BUY or SELL")
    parser.add_argument(
        "--type", required=True, dest="order_type", help="Order type: MARKET or LIMIT"
    )
    parser.add_argument(
        "--quantity", required=True, type=float, help="Order quantity (must be > 0)"
    )
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")
    parser.add_argument(
        "--base-url",
        default="https://testnet.binancefuture.com",
        help="Binance Futures base URL",
    )
    parser.add_argument(
        "--log-file",
        default="logs/trading_bot.log",
        help="Path to log file",
    )
    return parser.parse_args()


def print_order_summary(request: OrderRequest) -> None:
    print("\nOrder Request Summary")
    print("---------------------")
    print(f"symbol   : {request.symbol}")
    print(f"side     : {request.side}")
    print(f"type     : {request.order_type}")
    print(f"quantity : {request.quantity}")
    print(f"price    : {request.price if request.price is not None else 'N/A'}")


def print_order_response(response: dict) -> None:
    avg_price = response.get("avgPrice") or response.get("price") or "N/A"
    print("\nOrder Response")
    print("--------------")
    print(f"orderId     : {response.get('orderId', 'N/A')}")
    print(f"status      : {response.get('status', 'N/A')}")
    print(f"executedQty : {response.get('executedQty', 'N/A')}")
    print(f"avgPrice    : {avg_price}")


def main() -> int:
    args = parse_args()
    configure_logging(args.log_file)
    logger = logging.getLogger("cli")

    load_dotenv()
    api_key = os.getenv("BINANCE_API_KEY", "")
    api_secret = os.getenv("BINANCE_API_SECRET", "")

    try:
        order_request = OrderRequest.from_inputs(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
        )
    except ValueError as exc:
        logger.error("Input validation failed: %s", exc)
        print(f"Validation error: {exc}")
        return 2

    print_order_summary(order_request)

    try:
        client = BinanceClient(
            api_key=api_key,
            api_secret=api_secret,
            base_url=args.base_url,
        )
        response = place_order(client, order_request)
    except ValueError as exc:
        logger.error("Configuration error: %s", exc)
        print(f"Configuration error: {exc}")
        return 2
    except ConnectionError as exc:
        logger.error("Network error: %s", exc)
        print(f"Failure: network error -> {exc}")
        return 1
    except BinanceAPIError as exc:
        logger.error("Binance API error: %s", exc)
        print(f"Failure: Binance API error -> {exc}")
        return 1
    except Exception as exc:  # pragma: no cover
        logger.exception("Unexpected error")
        print(f"Failure: unexpected error -> {exc}")
        return 1

    print_order_response(response)
    print("\nSuccess: order placed on Binance Futures Testnet.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

