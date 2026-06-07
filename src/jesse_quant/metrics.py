from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class PerformanceMetrics:
    """Summary metrics for a backtest run."""

    total_return_pct: float
    max_drawdown_pct: float
    win_rate_pct: float
    trade_count: int


def calculate_metrics(initial_cash: float, equity_curve: list[float], trade_pnls: list[float]) -> PerformanceMetrics:
    """Calculate high-level performance metrics."""

    if not equity_curve:
        return PerformanceMetrics(0.0, 0.0, 0.0, 0)

    final_equity = equity_curve[-1]
    total_return_pct = (final_equity / initial_cash - 1) * 100
    max_drawdown_pct = _max_drawdown_pct(equity_curve)
    wins = sum(1 for pnl in trade_pnls if pnl > 0)
    win_rate_pct = (wins / len(trade_pnls) * 100) if trade_pnls else 0.0
    return PerformanceMetrics(
        total_return_pct=total_return_pct,
        max_drawdown_pct=max_drawdown_pct,
        win_rate_pct=win_rate_pct,
        trade_count=len(trade_pnls),
    )


def _max_drawdown_pct(equity_curve: list[float]) -> float:
    peak = equity_curve[0]
    max_drawdown = 0.0
    for equity in equity_curve:
        peak = max(peak, equity)
        if peak > 0:
            max_drawdown = min(max_drawdown, equity / peak - 1)
    return abs(max_drawdown) * 100
