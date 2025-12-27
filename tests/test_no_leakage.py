import pandas as pd

from fx_rl.state.tick_image import TickImageConfig, build_tick_image


def test_tick_image_excludes_ticks_at_or_after_end_ts():
    end_ts = pd.Timestamp("2024-01-01T00:10:00Z", tz="UTC")
    ticks = pd.DataFrame(
        {
            "timestamp": pd.to_datetime(
                ["2024-01-01T00:09:59Z", "2024-01-01T00:10:00Z", "2024-01-01T00:10:01Z"], utc=True
            ),
            "bid": [1.0, 1.0, 1.0],
            "ask": [1.0002, 1.0002, 1.0002],
        }
    )
    cfg = TickImageConfig(lookback_seconds=600, time_bins=10, price_bins=10, normalize="none")
    img = build_tick_image(ticks=ticks, end_ts=end_ts, cfg=cfg)

    # Only the tick at 00:09:59 should be included.
    assert float(img.sum()) == 1.0
