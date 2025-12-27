from fx_rl.env.accounting import AccountState


def test_long_then_close_realizes_pnl_at_bid():
    acc = AccountState()
    # enter long at ask
    acc.set_target_position(1, bid=1.0000, ask=1.0002)
    assert acc.position == 1
    assert acc.entry_price == 1.0002

    # close long at bid
    acc.set_target_position(0, bid=1.0003, ask=1.0005)
    assert acc.position == 0
    assert abs(acc.realized_pnl - (1.0003 - 1.0002)) < 1e-12


def test_short_then_close_realizes_pnl_at_ask():
    acc = AccountState()
    # enter short at bid
    acc.set_target_position(-1, bid=2.0000, ask=2.0002)
    assert acc.position == -1
    assert acc.entry_price == 2.0000

    # close short at ask
    acc.set_target_position(0, bid=1.9996, ask=1.9998)
    assert acc.position == 0
    assert abs(acc.realized_pnl - (2.0000 - 1.9998)) < 1e-12
