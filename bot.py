
import time
import logging
import random

# Binance Spot Bot - Paper Trading
# ระบบซื้อขายจำลอง ไม่ใช้เงินจริง

COINS = ["BTC/USDT", "ETH/USDT", "BNB/USDT"]

START_BALANCE = 100.0
balance = START_BALANCE
holdings = {}

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def run_bot():
    global balance

    logging.info("SIAM Trading Bot Started")
    logging.info(f"Starting balance: {balance} USDT")

    while True:
        for coin in COINS:
            price = random.uniform(100, 1000)
            logging.info(
                f"{coin} | Simulated price: {price:.2f}"
            )

        logging.info(f"Balance: {balance:.2f} USDT")
        time.sleep(60)

if __name__ == "__main__":
    run_bot()

