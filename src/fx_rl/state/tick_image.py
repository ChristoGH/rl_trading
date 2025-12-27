from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class TickImageConfig:
    lookback_seconds: int = 7200
    time_bins: int = 120
    price_bins: int = 64
    price_range_pips: float = 20.0
    normalize: str = "count"  # "count" or "none"


def build_tick_image(ticks: pd.DataFrame, end_ts: pd.Timestamp, cfg: TickImageConfig) -> np.ndarray:
    """
    Build a time×price histogram over the window [end_ts-lookback, end_ts).

    No-leakage: ticks with timestamp >= end_ts are excluded.
    """
    end_ts = pd.to_datetime(end_ts, utc=True)
    start_ts = end_ts - pd.Timedelta(seconds=int(cfg.lookback_seconds))

    window = ticks[(ticks["timestamp"] >= start_ts) & (ticks["timestamp"] < end_ts)]
    img = np.zeros((cfg.time_bins, cfg.price_bins), dtype=np.float32)
    if window.empty:
        return img

    # Reference price = last mid before end_ts (from the filtered window).
    last = window.iloc[-1]
    ref_mid = (float(last["bid"]) + float(last["ask"])) / 2.0

    mid = (window["bid"].to_numpy(dtype=float) + window["ask"].to_numpy(dtype=float)) / 2.0
    ts = window["timestamp"].to_numpy()
    # Convert to seconds-from-start
    t_sec = (ts - np.datetime64(start_ts.to_datetime64())) / np.timedelta64(1, "s")
    t_sec = np.asarray(t_sec, dtype=float)

    pip_size = 1e-4
    delta_pips = (mid - ref_mid) / pip_size

    t_edges = np.linspace(0.0, float(cfg.lookback_seconds), num=cfg.time_bins + 1)
    p_edges = np.linspace(
        -float(cfg.price_range_pips), float(cfg.price_range_pips), num=cfg.price_bins + 1
    )

    hist, _, _ = np.histogram2d(t_sec, delta_pips, bins=[t_edges, p_edges])
    hist = hist.astype(np.float32)

    if cfg.normalize == "count":
        denom = float(hist.sum())
        if denom > 0:
            hist = hist / denom

    # histogram2d returns shape (x_bins, y_bins) == (time_bins, price_bins)
    return hist
