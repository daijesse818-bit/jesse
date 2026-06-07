.PHONY: setup test run clean

PYTHON ?= python3
VENV ?= .venv
PIP := $(VENV)/bin/pip
PY := $(VENV)/bin/python
JESSE_QUANT := $(VENV)/bin/jesse-quant

setup:
	$(PYTHON) -m venv $(VENV)
	$(PIP) install --upgrade pip setuptools wheel
	$(PIP) install -e '.[dev]'

test:
	$(PY) -m pytest

run:
	$(JESSE_QUANT) backtest --csv examples/sample_data/aapl_daily.csv --symbol AAPL --short-window 3 --long-window 5 --initial-cash 10000

clean:
	rm -rf $(VENV) .pytest_cache build dist *.egg-info src/*.egg-info
	find . -type d -name '__pycache__' -prune -exec rm -rf {} +
