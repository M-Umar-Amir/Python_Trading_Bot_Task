from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

def get_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    client = Client(api_key, api_secret, testnet=True)

    # Explicitly set futures testnet URL
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    return client