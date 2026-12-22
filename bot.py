import time
import logging

# Binance Spot Bot - Paper Trading
# ทดลองซื้อขายจำลอง ไม่ใช้เงินจริง

COINS = ["BTC/USDT", "ETH/USDT", "BNB/USDT"]

START_BALANCE = 100  # USDT
balance = START_BALANCE

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(message)s"
)

def run_bot():
    logging.info("Binance Spot Bot started")
    logging.info("Mode: PAPER TRADING")
    logging.info("Coins: %s", COINS)
    logging.info("Starting balance: %s USDT", balance)

    while True:
        logging.info("Bot is running...")
        time.sleep(60)

if __name__ == "__main__":
    run_bot()
