import requests
import os

ALPHA_VANTAGE_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")

def get_rsi(data, period=14):
    deltas = [data[i+1] - data[i] for i in range(len(data)-1)]
    gains = [d if d > 0 else 0 for d in deltas]
    losses = [-d if d < 0 else 0 for d in deltas]
    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period
    for i in range(period, len(gains)):
        avg_gain = (avg_gain * (period - 1) + gains[i]) / period
        avg_loss = (avg_loss * (period - 1) + losses[i]) / period
    rs = avg_gain / avg_loss if avg_loss != 0 else 0
    rsi = 100 - (100 / (1 + rs))
    return rsi

def get_trading_signal(symbol):
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={ALPHA_VANTAGE_API_KEY}"
    response = requests.get(url)
    data = response.json()
    try:
        prices = [float(v["4. close"]) for k, v in sorted(data["Time Series (Daily)"].items(), reverse=True)]
        rsi = get_rsi(prices[:100])
        if rsi < 30:
            return "BUY (RSI below 30)"
        elif rsi > 70:
            return "SELL (RSI above 70)"
        else:
            return "HOLD (RSI neutral)"
    except Exception as e:
        return f"Error: {str(e)}"