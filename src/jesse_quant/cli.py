from __future__ import annotations

import argparse

from .backtest import BacktestConfig, Backtester
from .data import CsvBarDataProvider
from .risk import RiskConfig
from .strategy import MovingAverageCrossStrategy


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run Jesse Quant workflows")
    subparsers = parser.add_subparsers(dest="command", required=True)

    backtest = subparsers.add_parser("backtest", help="Run a moving-average crossover backtest")
    backtest.add_argument("--csv", required=True, help="Path to OHLCV CSV data")
    backtest.add_argument("--symbol", required=True, help="US equity ticker, e.g. AAPL")
    backtest.add_argument("--initial-cash", type=float, default=100_000.0)
    backtest.add_argument("--short-window", type=int, default=5)
    backtest.add_argument("--long-window", type=int, default=20)
    backtest.add_argument("--max-position-pct", type=float, default=0.95)
    backtest.add_argument("--stop-loss-pct", type=float, default=0.08)
    backtest.add_argument("--commission", type=float, default=1.0)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "backtest":
        result = Backtester(
            data_provider=CsvBarDataProvider(args.csv),
            strategy=MovingAverageCrossStrategy(args.short_window, args.long_window),
            config=BacktestConfig(
                symbol=args.symbol,
                initial_cash=args.initial_cash,
                risk=RiskConfig(
                    max_position_pct=args.max_position_pct,
                    stop_loss_pct=args.stop_loss_pct,
                    commission_per_trade=args.commission,
                ),
            ),
        ).run()
        print(f"Final equity: ${result.final_equity:,.2f}")
        print(f"Total return: {result.metrics.total_return_pct:.2f}%")
        print(f"Max drawdown: {result.metrics.max_drawdown_pct:.2f}%")
        print(f"Win rate: {result.metrics.win_rate_pct:.2f}%")
        print(f"Closed trades: {result.metrics.trade_count}")
        return 0
    raise AssertionError(f"Unhandled command: {args.command}")


if __name__ == "__main__":
    raise SystemExit(main())
