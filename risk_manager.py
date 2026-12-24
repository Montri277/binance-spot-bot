def calculate_position_size(balance, risk=0.01):
    return balance * risk


def can_open_trade(open_trades, max_trades=1):
    return open_trades < max_trades


def calculate_stop_loss(entry_price, percent=0.02):
    return entry_price * (1 - percent)


def calculate_take_profit(entry_price, percent=0.03):
    return entry_price * (1 + percent)
