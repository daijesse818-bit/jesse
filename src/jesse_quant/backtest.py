from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from .data import Bar, BarDataProvider
from .metrics import PerformanceMetrics, calculate_metrics
from .risk import RiskConfig, shares_to_buy, stop_loss_triggered
from .strategy import Signal, Strategy


@dataclass(frozen=True, slots=True)
class BacktestConfig:
    """Top-level backtest configuration."""

    symbol: str
    initial_cash: float = 100_000.0
    risk: RiskConfig = field(default_factory=RiskConfig)

    def __post_init__(self) -> None:
        if self.initial_cash <= 0:
            raise ValueError("initial_cash must be positive")


@dataclass(frozen=True, slots=True)
class Trade:
    """Executed trade record."""

    date: date
    symbol: str
    side: Signal
    shares: int
    price: float
    reason: str
    cash_after: float


@dataclass(frozen=True, slots=True)
class BacktestResult:
    """Full backtest output."""

    trades: list[Trade]
    equity_curve: list[float]
    final_equity: float
    metrics: PerformanceMetrics


class Backtester:
    """Simple long-only event backtester for daily US equity bars."""

    def __init__(self, data_provider: BarDataProvider, strategy: Strategy, config: BacktestConfig):
        self.data_provider = data_provider
        self.strategy = strategy
        self.config = config

    def run(self) -> BacktestResult:
        bars = self.data_provider.get_bars(self.config.symbol)
        cash = self.config.initial_cash
        position = 0
        entry_price: float | None = None
        trades: list[Trade] = []
        trade_pnls: list[float] = []
        equity_curve: list[float] = []
        history: list[Bar] = []

        for bar in bars:
            history.append(bar)
            decision = self.strategy.on_bar(history)
            reason = decision.reason
            signal = decision.signal

            if position > 0 and stop_loss_triggered(entry_price, bar.close, self.config.risk):
                signal = Signal.SELL
                reason = "stop loss triggered"

            if signal == Signal.BUY and position == 0:
                shares = shares_to_buy(cash, bar.close, self.config.risk)
                if shares > 0:
                    cash -= shares * bar.close + self.config.risk.commission_per_trade
                    position = shares
                    entry_price = bar.close
                    trades.append(_trade(bar, signal, shares, reason, cash))
            elif signal == Signal.SELL and position > 0:
                proceeds = position * bar.close - self.config.risk.commission_per_trade
                cash += proceeds
                if entry_price is not None:
                    trade_pnls.append((bar.close - entry_price) * position - 2 * self.config.risk.commission_per_trade)
                trades.append(_trade(bar, signal, position, reason, cash))
                position = 0
                entry_price = None

            equity_curve.append(cash + position * bar.close)

        final_equity = equity_curve[-1] if equity_curve else self.config.initial_cash
        metrics = calculate_metrics(self.config.initial_cash, equity_curve, trade_pnls)
        return BacktestResult(trades=trades, equity_curve=equity_curve, final_equity=final_equity, metrics=metrics)


def _trade(bar: Bar, signal: Signal, shares: int, reason: str, cash_after: float) -> Trade:
    return Trade(
        date=bar.date,
        symbol=bar.symbol,
        side=signal,
        shares=shares,
        price=bar.close,
        reason=reason,
        cash_after=cash_after,
    )
