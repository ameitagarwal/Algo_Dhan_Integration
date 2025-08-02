# dhan_api.py - helper methods for placing orders

import requests
from config import DHAN_API_KEY, DHAN_ACCESS_TOKEN

BASE_URL = "https://api.dhan.co"

HEADERS = {
    "access-token": DHAN_ACCESS_TOKEN,
    "Content-Type": "application/json",
    "Accept": "application/json",
    "client-id": DHAN_API_KEY,
}

def place_order(symbol, qty, order_type="SELL"):
    # Stubbed for safety (use real endpoint when live)
    print(f"[MOCK] {order_type} order placed for {symbol} - Qty: {qty}")