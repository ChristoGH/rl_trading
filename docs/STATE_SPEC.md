# State specification (tick-image + context)

The state is a combination of:

- **Tick image**: a 2D time × price histogram over the last 2 hours
- **Context vector**: small numeric features (position/spread/time)

## Tick image

### Inputs

- ticks with columns: timestamp, bid, ask
- reference time \(t\) (decision time)
- lookback window: \([t-\text{lookback}, t)\)

### Construction (prototype)

- Convert ticks to:
  - time axis: seconds-from-\(t-\text{lookback}\) (range \([0, \text{lookback})\))
  - price axis: mid-price delta in pips relative to the last mid-price before \(t\)
- Build a 2D histogram \(\text{hist}[time\_bin, price\_bin]\)
- Normalize by count (optional)

### No leakage rule

The image must never include ticks \(\ge t\).

## Context vector (prototype)

- position: -1/0/+1
- spread (pips): ask - bid
- time-of-day encoding (UTC): sin/cos of seconds in day
