from __future__ import annotations

import pandas as pd


def load_ticks_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    # Standardize expected columns
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    df["bid"] = df["bid"].astype(float)
    df["ask"] = df["ask"].astype(float)
    return df[["timestamp", "bid", "ask"]].sort_values("timestamp").reset_index(drop=True)


def load_ticks_parquet(path: str) -> pd.DataFrame:
    df = pd.read_parquet(path)
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    df["bid"] = df["bid"].astype(float)
    df["ask"] = df["ask"].astype(float)
    return df[["timestamp", "bid", "ask"]].sort_values("timestamp").reset_index(drop=True)
