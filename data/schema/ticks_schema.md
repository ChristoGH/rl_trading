# Tick schema (prototype)

Expected columns for raw tick inputs (before conversion to parquet):

| column | type | example | notes |
|---|---:|---|---|
| `timestamp` | ISO8601 / datetime | `2024-01-02T12:34:56.789Z` | must be UTC |
| `bid` | float | `1.09432` | EURUSD bid |
| `ask` | float | `1.09435` | EURUSD ask |
| `volume` | float (optional) | `0.0` | indicative; often not usable |

Canonical internal form in code:

- `timestamp`: `datetime64[ns, UTC]`
- `bid`, `ask`: float64
