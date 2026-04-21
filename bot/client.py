from __future__ import annotations

import hashlib
import hmac
import logging
import time
from typing import Any
from urllib.parse import urlencode

import requests


class BinanceAPIError(Exception):
    """Represents Binance API-level errors."""


class BinanceClient:
    def __init__(
        self,
        api_key: str,
        api_secret: str,
        base_url: str = "https://testnet.binancefuture.com",
        timeout: int = 15,
    ) -> None:
        if not api_key or not api_secret:
            raise ValueError("API key and secret are required")

        self.api_key = api_key
        self.api_secret = api_secret.encode("utf-8")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.logger = logging.getLogger(self.__class__.__name__)

    def _sign(self, params: dict[str, Any]) -> str:
        query_string = urlencode(params, doseq=True)
        signature = hmac.new(
            self.api_secret, query_string.encode("utf-8"), hashlib.sha256
        ).hexdigest()
        return signature

    def _request(
        self, method: str, endpoint: str, signed: bool = False, **params: Any
    ) -> dict[str, Any]:
        url = f"{self.base_url}{endpoint}"
        headers = {"X-MBX-APIKEY": self.api_key}
        payload = dict(params)

        if signed:
            payload["timestamp"] = int(time.time() * 1000)
            payload["recvWindow"] = 10_000
            payload["signature"] = self._sign(payload)

        self.logger.info("API request: %s %s payload=%s", method, endpoint, payload)

        try:
            response = requests.request(
                method=method,
                url=url,
                headers=headers,
                params=payload,
                timeout=self.timeout,
            )
        except requests.RequestException as exc:
            self.logger.exception("Network failure while calling Binance")
            raise ConnectionError(f"Network failure: {exc}") from exc

        try:
            data = response.json()
        except ValueError as exc:
            self.logger.exception("Failed to decode JSON response: %s", response.text)
            raise BinanceAPIError("Binance response was not valid JSON") from exc

        self.logger.info(
            "API response: status=%s endpoint=%s body=%s",
            response.status_code,
            endpoint,
            data,
        )

        if response.status_code >= 400:
            message = data.get("msg", "Unknown Binance error")
            code = data.get("code", "N/A")
            raise BinanceAPIError(f"Binance API error (code={code}): {message}")

        return data

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None,
    ) -> dict[str, Any]:
        params: dict[str, Any] = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "newOrderRespType": "RESULT",
        }
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"
        return self._request("POST", "/fapi/v1/order", signed=True, **params)

