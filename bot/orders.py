from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .client import BinanceClient
from .validators import (
    normalize_order_type,
    normalize_price,
    normalize_quantity,
    normalize_side,
    normalize_symbol,
)


@dataclass
class OrderRequest:
    symbol: str
    side: str
    order_type: str
    quantity: float
    price: float | None = None

    @classmethod
    def from_inputs(
        cls,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None,
    ) -> "OrderRequest":
        clean_symbol = normalize_symbol(symbol)
        clean_side = normalize_side(side)
        clean_type = normalize_order_type(order_type)
        clean_qty = normalize_quantity(quantity)
        clean_price = normalize_price(price, clean_type)

        return cls(
            symbol=clean_symbol,
            side=clean_side,
            order_type=clean_type,
            quantity=clean_qty,
            price=clean_price,
        )


def place_order(client: BinanceClient, request: OrderRequest) -> dict[str, Any]:
    return client.place_order(
        symbol=request.symbol,
        side=request.side,
        order_type=request.order_type,
        quantity=request.quantity,
        price=request.price,
    )

