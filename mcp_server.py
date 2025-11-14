from fastapi import FastAPI
from crypto_service import CryptoService
from cache import SimpleCache

app = FastAPI()
service = CryptoService()
cache = SimpleCache(ttl=10)

@app.get("/price")
def get_price(symbol="BTC/USDT"):
    cache_key = f"price-{symbol}"
    cached = cache.get(cache_key)
    if cached:
        return {"data": cached, "cached": True}

    data = service.fetch_price(symbol)
    cache.set(cache_key, data)
    return {"data": data, "cached": False}

@app.get("/historical")
def get_history(symbol="BTC/USDT", timeframe="1h", limit: int = 50):
    key = f"history-{symbol}-{timeframe}-{limit}"
    cached = cache.get(key)
    if cached:
        return {"data": cached, "cached": True}

    data = service.fetch_historical(symbol, timeframe, limit)
    cache.set(key, data)
    return {"data": data, "cached": False}
