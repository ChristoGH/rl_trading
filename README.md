# fx-rl-tickstate (inside `rl_trading`)

Reinforcement-learning trading research repo for **FX tick data** using a **2-hour tick “image” state** and **15-minute decision cadence**, with a conservative **bid/ask execution + spread cost model**.

## Quickstart

### Using `uv` (recommended)

```bash
cd /Users/christostrydom/github_repos/rl_trading

# optional: ensure a compatible python is available
uv python install 3.11
uv venv --python 3.11

uv sync --extra dev

# install git hooks
uv run pre-commit install
```

Run tests:

```bash
uv run pytest -q
```

Run all pre-commit hooks on all files:

```bash
uv run pre-commit run -a
```

### Using pip (alternative)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e ".[dev]"
pytest -q
```

## Repo layout (milestone-friendly)

```text
.
├─ configs/                  # yaml configs (env/state/train)
├─ data/                     # gitignored (raw/processed); keep only schema/sample
│  └─ schema/
├─ docs/                     # specs + assumptions
├─ scripts/                  # CLI entrypoints for ingest/features/baselines
├─ src/fx_rl/                # python package
└─ tests/                    # unit tests + leakage checks
```

## Exploring raw tick CSVs

Raw tick files under `data/` can be very large (the included local file
`data/EURUSD_Ticks_2024.01.01_2024.12.31.csv` is ~1GB). That file is in a common MT5-style schema:

- `Time (EET)`, `Ask`, `Bid`, `AskVolume`, `BidVolume`

The codebase’s **canonical internal tick schema** is documented in `data/schema/ticks_schema.md` and
uses:

- `timestamp` (UTC), `bid`, `ask` (and optional `volume`)

### Streaming explorer (does not load the full file)

```bash
python src/fx_rl/train/explore.py --path data/EURUSD_Ticks_2024.01.01_2024.12.31.csv --head 20 --sample-rows 20000
```

Notes:
- `--tail N` is supported but will scan the whole file (slow on 1GB+ CSVs).
- `explore.py` is intentionally stdlib-only so it can run even when your project env isn’t active.

### Loading MT5 CSV into canonical form

Use `src/fx_rl/data/load_ticks.py:load_ticks_mt5_csv()` to map MT5 columns into canonical
`timestamp/bid/ask` and convert time to UTC.

Timezone note: MT exports often label the time column as “EET”; if your data spans DST (EEST), you
may want a real tz database name (e.g. `Europe/Athens`) instead of a fixed offset.

## Milestones (suggested tags)

- `v0.1-repo-skeleton`: repo skeleton + configs/docs stubs + tests scaffolding
- `v0.2-data-ingest`: tick ingestion → parquet + schema validation + indexing
- `v0.3-tick-image`: image builder + leakage tests
- `v0.4-env-working`: env + execution + accounting + baselines
