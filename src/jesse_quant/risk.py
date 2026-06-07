from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class RiskConfig:
    """Risk and execution assumptions for a long-only backtest."""

    max_position_pct: float = 0.95
    stop_loss_pct: float = 0.08
    commission_per_trade: float = 1.0

    def __post_init__(self) -> None:
        if not 0 < self.max_position_pct <= 1:
            raise ValueError("max_position_pct must be in the range (0, 1]")
        if not 0 < self.stop_loss_pct < 1:
            raise ValueError("stop_loss_pct must be in the range (0, 1)")
        if self.commission_per_trade < 0:
            raise ValueError("commission_per_trade cannot be negative")


def shares_to_buy(cash: float, price: float, risk: RiskConfig) -> int:
    """Calculate whole shares to buy using max_position_pct and commission."""

    if cash <= risk.commission_per_trade or price <= 0:
        return 0
    deployable_cash = cash * risk.max_position_pct - risk.commission_per_trade
    return max(int(deployable_cash // price), 0)


def stop_loss_triggered(entry_price: float | None, current_price: float, risk: RiskConfig) -> bool:
    """Return True when current price breaches the configured stop loss."""

    if entry_price is None:
        return False
    return current_price <= entry_price * (1 - risk.stop_loss_pct)
