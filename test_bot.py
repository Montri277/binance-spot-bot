from risk_manager import (
    calculate_position_size,
    can_open_trade,
    calculate_stop_loss,
    calculate_take_profit
)

# Test risk calculation
assert calculate_position_size(3000, 0.01) == 30

# Test trade limit
assert can_open_trade(0, 1) is True
assert can_open_trade(1, 1) is False

# Test stop loss
assert calculate_stop_loss(100, 0.02) == 98

# Test take profit
assert calculate_take_profit(100, 0.03) == 103

print("ALL TESTS PASSED")
