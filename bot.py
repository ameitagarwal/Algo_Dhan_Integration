# bot.py - main trading loop

import time
from config import WATCHLIST, CAPITAL, MAX_RISK_PER_TRADE
from dhan_api import place_order
from strategy import should_short

def get_mock_candle(symbol):
    import random
    return {
        "symbol": symbol,
        "open": random.uniform(900, 950),
        "close": random.uniform(850, 899),
        "low": random.uniform(840, 849),
        "prev_low": random.uniform(850, 860),
        "volume": random.randint(100000, 300000),
        "avg_vol": random.randint(80000, 150000),
    }

def run():
    print("Starting bot...")
    while True:
        print("Scanning...")
        for symbol in WATCHLIST:
            candle = get_mock_candle(symbol)
            if should_short(candle):
                qty = int((CAPITAL * MAX_RISK_PER_TRADE) / candle['close'])
                place_order(symbol, qty)
        time.sleep(60 * 15)  # Wait 15 minutes

if __name__ == "__main__":
    run()