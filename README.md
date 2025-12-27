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

## Milestones (suggested tags)

- `v0.1-repo-skeleton`: repo skeleton + configs/docs stubs + tests scaffolding
- `v0.2-data-ingest`: tick ingestion → parquet + schema validation + indexing
- `v0.3-tick-image`: image builder + leakage tests
- `v0.4-env-working`: env + execution + accounting + baselines
