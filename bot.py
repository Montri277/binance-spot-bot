import json
import logging
import os
import urllib.request
from datetime import datetime, timezone

COINS = ["BTCUSDT", "ETHUSDT", "BNBUSDT"]
START_BALANCE = 100.0
FEE = 0.001
TRADE_SIZE = 10.0
DATA_FILE = "trades.json"
URL = "https://data-api.binance.vision/api/v3/klines"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def get_closes(symbol):
    url = f"{URL}?symbol={symbol}&interval=5m&limit=50"
    req = urllib.request.Request(
        url, headers={"User-Agent": "PaperTradingBot"}
    )
    with urllib.request.urlopen(req, timeout=15) as res:
        data = json.load(res)
    return [float(candle[4]) for candle in data]

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {
        "cash": START_BALANCE,
        "positions": {},
        "trades": []
    }

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def run_bot():
    data = load_data()
    logging.info("PAPER TRADING STARTED")

    total_value = data["cash"]

    for coin in COINS:
        closes = get_closes(coin)
        price = closes[-1]
        ema9 = sum(closes[-9:]) / 9
        ema21 = sum(closes[-21:]) / 21

        position = data["positions"].get(coin, 0)

        logging.info(
            f"{coin} price={price:.4f} "
            f"EMA9={ema9:.4f} EMA21={ema21:.4f}"
        )

        if ema9 > ema21 and position == 0:
            cost = min(TRADE_SIZE, data["cash"])
            if cost > 1:
                qty = (cost * (1 - FEE)) / price
                data["cash"] -= cost
                data["positions"][coin] = qty
                data["trades"].append({
                    "time": datetime.now(timezone.utc).isoformat(),
                    "coin": coin,
                    "side": "BUY",
                    "price": price,
                    "qty": qty,
                    "cost": cost
                })
                logging.info(f"BUY {coin} cost={cost:.2f}")

        elif ema9 < ema21 and position > 0:
            proceeds = position * price * (1 - FEE)
            data["cash"] += proceeds
            data["trades"].append({
                "time": datetime.now(timezone.utc).isoformat(),
                "coin": coin,
                "side": "SELL",
                "price": price,
                "qty": position,
                "proceeds": proceeds
            })
            data["positions"][coin] = 0
            logging.info(f"SELL {coin} proceeds={proceeds:.2f}")

        total_value += data["positions"].get(coin, 0) * price

    profit = total_value - START_BALANCE
    profit_pct = profit / START_BALANCE * 100

    save_data(data)

    logging.info(f"Cash: {data['cash']:.2f} USDT")
    logging.info(f"Portfolio: {total_value:.2f} USDT")
    logging.info(f"Profit/Loss: {profit:+.2f} USDT ({profit_pct:+.2f}%)")
    logging.info(f"Total trades: {len(data['trades'])}")

if __name__ == "__main__":
    run_bot()
