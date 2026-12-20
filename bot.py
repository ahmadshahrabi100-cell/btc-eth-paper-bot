
import time
import random

# حساب آزمایشی
balance = 1000.0
btc = 0.0
eth = 0.0

# قیمت فرضی اولیه
btc_price = 90000.0
eth_price = 3100.0

print("ربات آزمایشی BTC و ETH روشن شد")
print("سرمایه اولیه:", balance, "USDT")

while True:
    btc_price *= random.uniform(0.995, 1.005)
    eth_price *= random.uniform(0.995, 1.005)

    print("\nBTC:", round(btc_price, 2))
    print("ETH:", round(eth_price, 2))

    # فقط شبیه‌سازی؛ هیچ سفارش واقعی ثبت نمی‌شود
    if balance > 100:
        print("وضعیت: بررسی فرصت خرید")
    else:
        print("وضعیت: نگهداری دارایی")

    time.sleep(10)
