import ccxt

class CryptoService:
    def __init__(self):
        self.exchange = ccxt.binance()

    def fetch_price(self, symbol="BTC/USDT"):
        try:
            data = self.exchange.fetch_ticker(symbol)
            return {
                "symbol": symbol,
                "price": data["last"],
                "timestamp": data["timestamp"]
            }
        except Exception as e:
            return {"error": str(e)}

    def fetch_historical(self, symbol="BTC/USDT", timeframe="1h", limit=50):
        try:
            candles = self.exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
            results = []
            for c in candles:
                results.append({
                    "timestamp": c[0],
                    "open": c[1],
                    "high": c[2],
                    "low": c[3],
                    "close": c[4],
                    "volume": c[5]
                })
            return results
        except Exception as e:
            return {"error": str(e)}
