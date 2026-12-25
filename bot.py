import json
import logging
import urllib.request

# Paper Trading: ดูราคาอย่างเดียว ไม่ส่งคำสั่งซื้อขาย
COINS = ["BTCUSDT", "ETHUSDT", "BNBUSDT"]
BALANCE = 100.0
URL = "https://data-api.binance.vision/api/v3/ticker/price?symbol="

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


def get_price(symbol):
    with urllib.request.urlopen(URL + symbol, timeout=15) as res:
        return float(json.load(res)["price"])


def run_bot():
    logging.info("Bot started (PAPER TRADING)")

    for coin in COINS:
        logging.info(f"{coin} | price: {get_price(coin):,.2f}")

    logging.info(f"Balance: {BALANCE:.2f} USDT")
    logging.info("Bot completed successfully")


if __name__ == "__main__":
    run_bot()
