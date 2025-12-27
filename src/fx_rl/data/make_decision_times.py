from __future__ import annotations

import pandas as pd


def make_decision_times(
    start_ts: pd.Timestamp,
    end_ts: pd.Timestamp,
    *,
    interval_minutes: int = 15,
) -> pd.DatetimeIndex:
    start_ts = pd.to_datetime(start_ts, utc=True)
    end_ts = pd.to_datetime(end_ts, utc=True)
    start = start_ts.ceil(f"{interval_minutes}min")
    end = end_ts.floor(f"{interval_minutes}min")
    return pd.date_range(start=start, end=end, freq=f"{interval_minutes}min", tz="UTC")
