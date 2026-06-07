from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Iterable, Protocol


@dataclass(frozen=True, slots=True)
class Bar:
    """Single OHLCV bar for one symbol."""

    symbol: str
    date: date
    open: float
    high: float
    low: float
    close: float
    volume: int


class BarDataProvider(Protocol):
    """Interface for historical bar data providers."""

    def get_bars(self, symbol: str) -> list[Bar]:
        """Return bars sorted by ascending date."""


class CsvBarDataProvider:
    """Load OHLCV bars from a CSV file with date, open, high, low, close, volume."""

    required_columns = {"date", "open", "high", "low", "close", "volume"}

    def __init__(self, csv_path: str | Path):
        self.csv_path = Path(csv_path)

    def get_bars(self, symbol: str) -> list[Bar]:
        if not self.csv_path.exists():
            raise FileNotFoundError(f"CSV file not found: {self.csv_path}")

        with self.csv_path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames is None:
                raise ValueError("CSV file must include a header row")
            missing = self.required_columns - set(reader.fieldnames)
            if missing:
                columns = ", ".join(sorted(missing))
                raise ValueError(f"CSV file missing required columns: {columns}")
            bars = [_row_to_bar(symbol, row) for row in reader]

        return sorted(bars, key=lambda bar: bar.date)


def iter_closes(bars: Iterable[Bar]) -> list[float]:
    """Extract closing prices from a bar iterable."""

    return [bar.close for bar in bars]


def _row_to_bar(symbol: str, row: dict[str, str]) -> Bar:
    return Bar(
        symbol=symbol.upper(),
        date=date.fromisoformat(row["date"]),
        open=float(row["open"]),
        high=float(row["high"]),
        low=float(row["low"]),
        close=float(row["close"]),
        volume=int(float(row["volume"])),
    )
