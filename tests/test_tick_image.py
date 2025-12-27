import pandas as pd

from fx_rl.state.tick_image import TickImageConfig, build_tick_image


def test_tick_image_shape_and_normalization():
    ticks = pd.DataFrame(
        {
            "timestamp": pd.to_datetime(
                ["2024-01-01T00:00:00Z", "2024-01-01T00:00:10Z", "2024-01-01T00:00:20Z"], utc=True
            ),
            "bid": [1.0, 1.0, 1.0],
            "ask": [1.0002, 1.0002, 1.0002],
        }
    )
    cfg = TickImageConfig(
        lookback_seconds=60, time_bins=6, price_bins=8, price_range_pips=5.0, normalize="count"
    )
    img = build_tick_image(
        ticks=ticks, end_ts=pd.Timestamp("2024-01-01T00:01:00Z", tz="UTC"), cfg=cfg
    )
    assert img.shape == (6, 8)
    assert (img >= 0.0).all()
    s = float(img.sum())
    # normalized histogram should sum to ~1 when there are ticks
    assert 0.99 <= s <= 1.01
