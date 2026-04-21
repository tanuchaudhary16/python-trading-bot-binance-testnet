from __future__ import annotations


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def normalize_symbol(symbol: str) -> str:
    clean = (symbol or "").strip().upper()
    if not clean:
        raise ValueError("symbol is required")
    if " " in clean:
        raise ValueError("symbol cannot contain spaces")
    return clean


def normalize_side(side: str) -> str:
    clean = (side or "").strip().upper()
    if clean not in VALID_SIDES:
        raise ValueError("side must be BUY or SELL")
    return clean


def normalize_order_type(order_type: str) -> str:
    clean = (order_type or "").strip().upper()
    if clean not in VALID_ORDER_TYPES:
        raise ValueError("order type must be MARKET or LIMIT")
    return clean


def normalize_quantity(quantity: float) -> float:
    if quantity is None:
        raise ValueError("quantity is required")
    if quantity <= 0:
        raise ValueError("quantity must be greater than zero")
    return float(quantity)


def normalize_price(price: float | None, order_type: str) -> float | None:
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("price is required for LIMIT orders")
        if price <= 0:
            raise ValueError("price must be greater than zero")
        return float(price)
    return None

