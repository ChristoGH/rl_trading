# Environment specification

This doc defines the RL environment semantics (time, actions, fills, reward, and accounting).

## Timeline / decision cadence

- **Decision cadence**: every 15 minutes (configurable)
- **State lookback**: last 2 hours of ticks (configurable)

At each decision time \(t\):

- Observation \(s_t\) is constructed **only** from ticks with timestamps in \([t-\text{lookback}, t)\).
- Action \(a_t\) is applied at time \(t\) using **bid/ask execution**.
- Reward \(r_{t+1}\) is computed from equity change between \(t\) and \(t+\Delta\).

## Action space

Discrete actions:

- 0 = **hold** current position
- 1 = target **long** (+1)
- 2 = target **short** (-1)

Position size is unit-notional in the prototype; later we can extend to sizing.

## Execution model (bid/ask)

Market-style fills:

- Enter long: fill at **ask**
- Enter short: fill at **bid**
- Close long: fill at **bid**
- Close short: fill at **ask**

## Reward / accounting

Prototype reward: **mark-to-mid PnL** plus the implicit costs from crossing the spread on entry/exit.

Later extensions:

- commissions (if applicable)
- slippage model (volume/volatility dependent)
- latency and partial fills
