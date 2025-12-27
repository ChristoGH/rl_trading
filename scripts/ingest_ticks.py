from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--in-csv", type=str, required=True)
    p.add_argument("--out-parquet", type=str, required=True)
    args = p.parse_args(argv)

    df = pd.read_csv(args.in_csv)
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    df["bid"] = df["bid"].astype(float)
    df["ask"] = df["ask"].astype(float)
    df = df[["timestamp", "bid", "ask"]].sort_values("timestamp").reset_index(drop=True)

    out = Path(args.out_parquet)
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(out, index=False)
    print(f"Wrote {len(df)} rows -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
