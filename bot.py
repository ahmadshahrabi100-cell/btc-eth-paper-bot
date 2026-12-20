
import json
import urllib.request
from datetime import datetime, timezone

balance = 1000.0

url = (
    "https://api.coingecko.com/api/v3/simple/price"
    "?ids=bitcoin,ethereum&vs_currencies=usd"
)

try:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "PaperTradingBot/1.0"}
    )

    with urllib.request.urlopen(req, timeout=20) as response:
        prices = json.loads(response.read().decode())

    btc = prices["bitcoin"]["usd"]
    eth = prices["ethereum"]["usd"]

    print("ربات آزمایشی BTC و ETH")
    print("زمان:", datetime.now(timezone.utc).isoformat())
    print("سرمایه مجازی:", balance, "USDT")
    print("قیمت BTC:", btc, "USD")
    print("قیمت ETH:", eth, "USD")
    print("وضعیت: دریافت قیمت موفق")
    print("معامله واقعی: غیرفعال")

except Exception as error:
    print("خطا در دریافت قیمت:", repr(error))
