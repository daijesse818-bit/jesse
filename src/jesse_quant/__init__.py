"""Jesse Quant: a small, testable US equity quant trading starter kit."""

from .backtest import BacktestConfig, BacktestResult, Backtester
from .data import Bar, CsvBarDataProvider
from .risk import RiskConfig
from .strategy import MovingAverageCrossStrategy, Signal

__all__ = [
    "BacktestConfig",
    "BacktestResult",
    "Backtester",
    "Bar",
    "CsvBarDataProvider",
    "MovingAverageCrossStrategy",
    "RiskConfig",
    "Signal",
]
