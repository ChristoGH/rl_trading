#!/usr/bin/env bash
set -euo pipefail

uv run python -m fx_rl.eval.baselines --ticks-csv data/schema/sample_1000_rows.csv
