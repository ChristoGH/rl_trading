from __future__ import annotations

import pandas as pd


def resample_to_15m_mid(ticks: pd.DataFrame) -> pd.DataFrame:
    """
    Convenience helper for baselines/debugging:
    resample ticks to 15m mid-price bars.
    """
    df = ticks.copy()
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    df["mid"] = (df["bid"].astype(float) + df["ask"].astype(float)) / 2.0
    df = df.set_index("timestamp").sort_index()
    out = df["mid"].resample("15min").last().to_frame("mid")
    return out.dropna()
