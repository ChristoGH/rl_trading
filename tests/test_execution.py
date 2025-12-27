from fx_rl.env.execution import fill_price_for_target_position, spread_pips


def test_fill_price_direction():
    bid, ask = 1.0, 1.1
    assert fill_price_for_target_position(0, 1, bid, ask) == ask
    assert fill_price_for_target_position(0, -1, bid, ask) == bid
    assert fill_price_for_target_position(1, 1, bid, ask) is None


def test_spread_pips():
    assert spread_pips(1.0000, 1.0002, pip_size=1e-4) == 2.0
