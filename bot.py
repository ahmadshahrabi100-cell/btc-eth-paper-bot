import json
import urllib.request

coins = {
    "BTC": "btc-bitcoin",
    "ETH": "eth-ethereum"
}

for symbol, coin_id in coins.items():
    url = f"https://api.coinpaprika.com/v1/tickers/{coin_id}"
    try:
        req = urllib.request.Request(
            url, headers={"User-Agent": "PaperTradingBot/1.0"}
        )
        with urllib.request.urlopen(req, timeout=20) as response:
            data = json.loads(response.read().decode())

        print(symbol, "USD:", data["quotes"]["USD"]["price"])

    except Exception as error:
        print(symbol, "ERROR:", repr(error))

