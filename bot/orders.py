from binance.exceptions import BinanceAPIException
from requests.exceptions import RequestException
import time


class OrderService:
    def __init__(self, client, logger, max_retries=3):
        self.client = client
        self.logger = logger
        self.max_retries = max_retries

    

    def get_symbol_rules(self, symbol):
        info = self.client.futures_exchange_info()
        for s in info["symbols"]:
            if s["symbol"] == symbol:
                return s
        raise ValueError(f"Symbol {symbol} not found in exchange info.")

    def get_min_notional(self, symbol):
        symbol_info = self.get_symbol_rules(symbol)
        for f in symbol_info["filters"]:
            if f["filterType"] == "MIN_NOTIONAL":
                return float(f["notional"])
        return 100.0  # fallback

    def validate_notional(self, symbol, order_type, quantity, price):
        min_notional = self.get_min_notional(symbol)

        if order_type == "MARKET":
            mark_price = float(
                self.client.futures_mark_price(symbol=symbol)["markPrice"]
            )
            notional = mark_price * quantity

        elif order_type in ["LIMIT", "STOP_LIMIT"]:
            notional = price * quantity

        else:
            raise ValueError("Unsupported order type for validation.")

        if notional < min_notional:
            raise ValueError(
                f"Order notional {notional:.2f} USDT below minimum {min_notional} USDT."
            )

    def set_leverage(self, symbol, leverage):
        try:
            self.logger.info(f"Setting leverage {leverage}x for {symbol}")
            response = self.client.futures_change_leverage(
                symbol=symbol,
                leverage=leverage
            )
            self.logger.info(f"Leverage response: {response}")
        except Exception as e:
            self.logger.warning(
                f"Leverage change failed. Continuing with existing leverage. Error: {str(e)}"
            )
  

    def _execute_with_retry(self, func, *args, **kwargs):
        attempts = 0
        while attempts < self.max_retries:
            try:
                return func(*args, **kwargs)
            except RequestException as e:
                attempts += 1
                self.logger.warning(
                    f"Network error. Retry {attempts}/{self.max_retries}"
                )
                time.sleep(1)

        raise ConnectionError("Max retries reached due to network failure.")

   

    def place_order(
        self,
        symbol,
        side,
        order_type,
        quantity,
        price=None,
        stop_price=None,
        leverage=None
    ):
        try:
            self.logger.info(
                f"Placing order | Symbol={symbol} Side={side} "
                f"Type={order_type} Qty={quantity} Price={price} Stop={stop_price}"
            )

            # Optional leverage setup
            if leverage:
                self.set_leverage(symbol, leverage)

            # Validate notional before sending
            self.validate_notional(symbol, order_type, quantity, price)

            # ---- MARKET ----
            if order_type == "MARKET":
                order = self._execute_with_retry(
                    self.client.futures_create_order,
                    symbol=symbol,
                    side=side,
                    type="MARKET",
                    quantity=quantity
                )

            # ---- LIMIT ----
            elif order_type == "LIMIT":
                order = self._execute_with_retry(
                    self.client.futures_create_order,
                    symbol=symbol,
                    side=side,
                    type="LIMIT",
                    quantity=quantity,
                    price=price,
                    timeInForce="GTC"
                )

            # ---- STOP LIMIT ----
            elif order_type == "STOP_LIMIT":
                if not stop_price:
                    raise ValueError("STOP_LIMIT requires stop_price.")

                order = self._execute_with_retry(
                    self.client.futures_create_order,
                    symbol=symbol,
                    side=side,
                    type="STOP",
                    quantity=quantity,
                    price=price,
                    stopPrice=stop_price,
                    timeInForce="GTC"
                )

            else:
                raise ValueError("Unsupported order type.")

            self.logger.info(f"Order response: {order}")
            return order

        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error: {e.message}")

            if "timestamp" in e.message.lower():
                raise ValueError("Timestamp issue. Sync system clock.")

            raise

        except Exception as e:
            self.logger.error(f"Unexpected Error: {str(e)}")
            raise