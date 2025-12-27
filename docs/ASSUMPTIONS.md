# Assumptions (prototype)

These are intentionally conservative defaults to reduce “paper alpha”.

## Data assumptions

- Ticks contain **bid/ask** and a reliable UTC timestamp.
- Missing ticks around decision times are handled by taking the last tick before the decision time.

## Execution assumptions

- Market fill at top-of-book bid/ask (no price improvement).
- Spread cost is naturally incurred through bid/ask fills.
- No slippage/latency in v0; add later.

## Modeling assumptions

- Stationarity is not assumed; use walk-forward splits and out-of-sample validation.
- Keep a strict anti-leakage policy for state construction.
