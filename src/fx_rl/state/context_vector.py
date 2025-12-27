from __future__ import annotations

import math

import numpy as np
import pandas as pd


def build_context_vector(
    *,
    decision_ts: pd.Timestamp,
    position: int,
    bid: float,
    ask: float,
    pip_size: float = 1e-4,
) -> np.ndarray:
    decision_ts = pd.to_datetime(decision_ts, utc=True)

    spread = (ask - bid) / pip_size

    # time-of-day (UTC) cyclical encoding
    seconds_in_day = 24 * 60 * 60
    tod = (
        decision_ts.hour * 3600
        + decision_ts.minute * 60
        + decision_ts.second
        + decision_ts.microsecond / 1e6
    )
    angle = 2.0 * math.pi * (tod / seconds_in_day)
    sin_tod = math.sin(angle)
    cos_tod = math.cos(angle)

    return np.asarray(
        [float(position), float(spread), float(sin_tod), float(cos_tod)], dtype=np.float32
    )
