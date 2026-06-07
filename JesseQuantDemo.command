#!/usr/bin/env bash
set -euo pipefail

if ! command -v python3 >/dev/null 2>&1; then
  echo "❌ 没找到 python3。请先在 Mac 上安装 Python。"
  echo "推荐方式：打开 https://www.python.org/downloads/macos/ 下载安装。"
  echo "如果会用 Homebrew，也可以运行：brew install python"
  read -r -p "按回车退出..." _ || true
  exit 1
fi

python3 - <<'PY'
from dataclasses import dataclass
from datetime import date, timedelta

@dataclass(frozen=True)
class Bar:
    date: date
    close: float

closes = [
    100, 101, 102, 103, 104, 105, 106, 107, 108, 109,
    110, 111, 112, 113, 114, 115, 116, 117, 118, 119,
    120, 111, 104, 97, 93, 98, 103, 108, 113, 118,
    111, 104, 97, 91, 86,
]
bars = [Bar(date(2025, 1, 2) + timedelta(days=i), close) for i, close in enumerate(closes)]

def ma(values, window):
    return sum(values[-window:]) / window

cash = 10_000.0
position = 0
entry_price = None
commission = 1.0
max_position_pct = 0.95
stop_loss_pct = 0.10
equity_curve = []
trades = []
closed_pnls = []
short_window = 3
long_window = 5

for index, bar in enumerate(bars):
    history = [item.close for item in bars[: index + 1]]
    signal = "hold"
    reason = "no signal"

    if len(history) >= long_window + 1:
        previous = history[:-1]
        previous_short = ma(previous, short_window)
        previous_long = ma(previous, long_window)
        current_short = ma(history, short_window)
        current_long = ma(history, long_window)
        if previous_short <= previous_long and current_short > current_long:
            signal = "buy"
            reason = f"短均线上穿长均线 {current_short:.2f}>{current_long:.2f}"
        elif previous_short >= previous_long and current_short < current_long:
            signal = "sell"
            reason = f"短均线下穿长均线 {current_short:.2f}<{current_long:.2f}"

    if position and entry_price is not None and bar.close <= entry_price * (1 - stop_loss_pct):
        signal = "sell"
        reason = "触发止损"

    if signal == "buy" and position == 0:
        shares = int((cash * max_position_pct - commission) // bar.close)
        if shares > 0:
            cash -= shares * bar.close + commission
            position = shares
            entry_price = bar.close
            trades.append((bar.date.isoformat(), "BUY", shares, bar.close, reason))
    elif signal == "sell" and position > 0:
        shares = position
        cash += shares * bar.close - commission
        closed_pnls.append((bar.close - entry_price) * shares - 2 * commission)
        trades.append((bar.date.isoformat(), "SELL", shares, bar.close, reason))
        position = 0
        entry_price = None

    equity_curve.append(cash + position * bar.close)

final_equity = equity_curve[-1]
total_return_pct = (final_equity / 10_000.0 - 1) * 100
peak = equity_curve[0]
max_drawdown = 0.0
for equity in equity_curve:
    peak = max(peak, equity)
    max_drawdown = min(max_drawdown, equity / peak - 1)
win_rate = (sum(1 for pnl in closed_pnls if pnl > 0) / len(closed_pnls) * 100) if closed_pnls else 0.0

print("✅ Jesse Quant 美股量化交易系统：一键演示版")
print("=" * 52)
print("策略：AAPL 示例数据，3/5 日均线交叉，10% 止损")
print(f"初始资金：$10,000.00")
print(f"最终权益：${final_equity:,.2f}")
print(f"总收益率：{total_return_pct:.2f}%")
print(f"最大回撤：{abs(max_drawdown) * 100:.2f}%")
print(f"胜率：{win_rate:.2f}%")
print(f"已平仓交易数：{len(closed_pnls)}")
print()
print("交易记录：")
for trade_date, side, shares, price, reason in trades:
    print(f"- {trade_date} {side:4} {shares:3d} 股 @ ${price:.2f}，原因：{reason}")
print()
print("下一步：如果你要做成真正的软件，需要接入真实行情数据、纸面交易、风控和日志。")
print("当前脚本不连接券商、不下真实订单，只做本机演示。")
PY

echo
read -r -p "按回车关闭窗口..." _ || true
