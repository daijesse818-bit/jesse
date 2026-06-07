#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 was not found. Install it with: brew install python" >&2
  exit 1
fi

if [ ! -d .venv ]; then
  python3 -m venv .venv
fi

. .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install -e '.[dev]'
python -m pytest
jesse-quant backtest --csv examples/sample_data/aapl_daily.csv --symbol AAPL --short-window 3 --long-window 5 --initial-cash 10000
