# strategy.py - simple shorting strategy logic

def should_short(candle):
    # Basic logic: red candle + volume spike + new low
    if candle['close'] < candle['open'] and candle['low'] < candle['prev_low'] and candle['volume'] > candle['avg_vol']:
        return True
    return False