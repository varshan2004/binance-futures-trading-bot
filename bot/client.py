import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

class BinanceFuturesClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValueError("API credentials not found in environment.")

        self.client = Client(
    self.api_key,
    self.api_secret,
    testnet=True
)

        self.client.FUTURES_URL = "https://demo-fapi.binance.com/fapi"

        # Sync time automatically
        self.client.futures_ping()
        self.client.timestamp_offset = self.client.get_server_time()['serverTime'] - int(__import__('time').time() * 1000)

    def get_client(self):
        return self.client