
import json
import urllib.request
from datetime import datetime, timezone

# سرمایه آزمایشی
balance = 1000.0
btc = 0.0
eth = 0.0

def get_price(symbol):
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}USDT"
    request = urllib.request.Request(
        url, headers={"User-Agent": "PaperTradingBot/1.0"}
    )
    with urllib.request.urlopen(request, timeout=15) as response:
        data = json.loads(response.read().decode())
    return float(data["price"])

try:
    btc_price = get_price("BTC")
    eth_price = get_price("ETH")

    print("ربات آزمایشی BTC و ETH")
    print("زمان:", datetime.now(timezone.utc).isoformat())
    print("سرمایه اولیه:", balance, "USDT")
    print("قیمت BTC:", btc_price)
    print("قیمت ETH:", eth_price)
    print("ارزش کل حساب:", balance, "USDT")
    print("وضعیت: فقط دریافت قیمت؛ بدون معامله واقعی")

except Exception as error:
    print("دریافت قیمت ناموفق بود:", error)
