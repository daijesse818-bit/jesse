from pathlib import Path

from jesse_quant import BacktestConfig, Backtester, CsvBarDataProvider, MovingAverageCrossStrategy, RiskConfig, Signal


def test_backtester_runs_and_records_trades() -> None:
    result = Backtester(
        data_provider=CsvBarDataProvider(Path("examples/sample_data/aapl_daily.csv")),
        strategy=MovingAverageCrossStrategy(short_window=3, long_window=5),
        config=BacktestConfig(symbol="AAPL", initial_cash=10_000, risk=RiskConfig(stop_loss_pct=0.1)),
    ).run()

    assert result.final_equity > 0
    assert len(result.equity_curve) == 35
    assert any(trade.side == Signal.BUY for trade in result.trades)
    assert any(trade.side == Signal.SELL for trade in result.trades)
    assert result.metrics.trade_count >= 1


def test_strategy_rejects_invalid_windows() -> None:
    try:
        MovingAverageCrossStrategy(short_window=10, long_window=5)
    except ValueError as exc:
        assert "short_window" in str(exc)
    else:
        raise AssertionError("Expected invalid moving-average windows to fail")
