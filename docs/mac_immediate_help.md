# Mac 立即可用方案：不用找项目文件夹

你现在遇到的是两个独立问题：

1. `cd ~/Downloads/jesse` 失败：说明你的 Mac 上没有 `/Users/daiqiang/Downloads/jesse` 这个文件夹。
2. `/Users/daiqiang/.zshrc:1: no such file or directory: /opt/homebrew/bin/brew`：说明你的终端启动文件里写了一个 Homebrew 路径，但你的电脑上这个路径不存在。

## A. 先修复 Terminal 每次打开都报 brew 错误

如果你拿到了本项目文件夹，可以双击：

```text
FixMacTerminal.command
```

它会备份 `~/.zshrc`，然后把失效的 `/opt/homebrew/bin/brew` 那一行注释掉。修复后请关闭 Terminal，再重新打开。

如果你只想手动修复，也可以在 Terminal 里执行：

```bash
cp ~/.zshrc ~/.zshrc.backup
python3 - <<'PY'
from pathlib import Path
p = Path.home() / '.zshrc'
lines = p.read_text().splitlines()
p.write_text('\n'.join(
    '# disabled missing brew path: ' + line if '/opt/homebrew/bin/brew' in line and not line.lstrip().startswith('#') else line
    for line in lines
) + '\n')
PY
```

## B. 不用找 `~/Downloads/jesse`，直接创建一键演示软件

复制下面整段命令，粘贴到 Terminal，按回车。它会在桌面创建 `JesseQuantDemo.command` 并立即运行。

```bash
mkdir -p ~/Desktop
cat > ~/Desktop/JesseQuantDemo.command <<'JESSE_DEMO'
#!/usr/bin/env bash
set -euo pipefail
python3 - <<'PY'
from dataclasses import dataclass
from datetime import date, timedelta
@dataclass(frozen=True)
class Bar:
    date: date
    close: float
closes = [100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,111,104,97,93,98,103,108,113,118,111,104,97,91,86]
bars = [Bar(date(2025, 1, 2) + timedelta(days=i), close) for i, close in enumerate(closes)]
def ma(values, window): return sum(values[-window:]) / window
cash, position, entry_price = 10000.0, 0, None
commission, max_position_pct, stop_loss_pct = 1.0, 0.95, 0.10
equity_curve, trades, closed_pnls = [], [], []
short_window, long_window = 3, 5
for index, bar in enumerate(bars):
    history = [item.close for item in bars[:index + 1]]
    signal, reason = 'hold', 'no signal'
    if len(history) >= long_window + 1:
        previous = history[:-1]
        ps, pl = ma(previous, short_window), ma(previous, long_window)
        cs, cl = ma(history, short_window), ma(history, long_window)
        if ps <= pl and cs > cl:
            signal, reason = 'buy', f'短均线上穿长均线 {cs:.2f}>{cl:.2f}'
        elif ps >= pl and cs < cl:
            signal, reason = 'sell', f'短均线下穿长均线 {cs:.2f}<{cl:.2f}'
    if position and entry_price is not None and bar.close <= entry_price * (1 - stop_loss_pct):
        signal, reason = 'sell', '触发止损'
    if signal == 'buy' and position == 0:
        shares = int((cash * max_position_pct - commission) // bar.close)
        if shares > 0:
            cash -= shares * bar.close + commission
            position, entry_price = shares, bar.close
            trades.append((bar.date.isoformat(), 'BUY', shares, bar.close, reason))
    elif signal == 'sell' and position > 0:
        shares = position
        cash += shares * bar.close - commission
        closed_pnls.append((bar.close - entry_price) * shares - 2 * commission)
        trades.append((bar.date.isoformat(), 'SELL', shares, bar.close, reason))
        position, entry_price = 0, None
    equity_curve.append(cash + position * bar.close)
final_equity = equity_curve[-1]
total_return_pct = (final_equity / 10000.0 - 1) * 100
peak, max_drawdown = equity_curve[0], 0.0
for equity in equity_curve:
    peak = max(peak, equity)
    max_drawdown = min(max_drawdown, equity / peak - 1)
win_rate = (sum(1 for pnl in closed_pnls if pnl > 0) / len(closed_pnls) * 100) if closed_pnls else 0.0
print('✅ Jesse Quant 美股量化交易系统：一键演示版')
print('=' * 52)
print('策略：AAPL 示例数据，3/5 日均线交叉，10% 止损')
print(f'初始资金：$10,000.00')
print(f'最终权益：${final_equity:,.2f}')
print(f'总收益率：{total_return_pct:.2f}%')
print(f'最大回撤：{abs(max_drawdown) * 100:.2f}%')
print(f'胜率：{win_rate:.2f}%')
print(f'已平仓交易数：{len(closed_pnls)}')
print('\n交易记录：')
for trade_date, side, shares, price, reason in trades:
    print(f'- {trade_date} {side:4} {shares:3d} 股 @ ${price:.2f}，原因：{reason}')
print('\n当前脚本不连接券商、不下真实订单，只做本机演示。')
PY
read -r -p "按回车关闭窗口..." _ || true
JESSE_DEMO
chmod +x ~/Desktop/JesseQuantDemo.command
open ~/Desktop/JesseQuantDemo.command
```

以后你只需要双击桌面的 `JesseQuantDemo.command`。
