from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Protocol

from .data import Bar


class Signal(str, Enum):
    """Trading signal emitted by a strategy."""

    BUY = "buy"
    SELL = "sell"
    HOLD = "hold"


@dataclass(frozen=True, slots=True)
class StrategyDecision:
    """A strategy signal with context for audit logs."""

    signal: Signal
    reason: str


class Strategy(Protocol):
    """Interface every strategy must implement."""

    def on_bar(self, history: list[Bar]) -> StrategyDecision:
        """Return a trading decision after receiving the latest bar."""


@dataclass(slots=True)
class MovingAverageCrossStrategy:
    """Long-only moving-average crossover strategy."""

    short_window: int = 5
    long_window: int = 20

    def __post_init__(self) -> None:
        if self.short_window <= 0 or self.long_window <= 0:
            raise ValueError("Moving average windows must be positive")
        if self.short_window >= self.long_window:
            raise ValueError("short_window must be smaller than long_window")

    def on_bar(self, history: list[Bar]) -> StrategyDecision:
        if len(history) < self.long_window + 1:
            return StrategyDecision(Signal.HOLD, "not enough history")

        previous = history[:-1]
        current = history
        previous_short = _simple_moving_average(previous, self.short_window)
        previous_long = _simple_moving_average(previous, self.long_window)
        current_short = _simple_moving_average(current, self.short_window)
        current_long = _simple_moving_average(current, self.long_window)

        if previous_short <= previous_long and current_short > current_long:
            return StrategyDecision(
                Signal.BUY,
                f"short MA crossed above long MA ({current_short:.2f}>{current_long:.2f})",
            )
        if previous_short >= previous_long and current_short < current_long:
            return StrategyDecision(
                Signal.SELL,
                f"short MA crossed below long MA ({current_short:.2f}<{current_long:.2f})",
            )
        return StrategyDecision(Signal.HOLD, "no crossover")


def _simple_moving_average(bars: list[Bar], window: int) -> float:
    if len(bars) < window:
        raise ValueError("not enough bars for moving average")
    closes = [bar.close for bar in bars[-window:]]
    return sum(closes) / window
