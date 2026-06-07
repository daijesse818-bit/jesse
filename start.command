#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

if ! command -v python3 >/dev/null 2>&1; then
  echo "❌ 没找到 python3。请先安装 Python："
  echo "   brew install python"
  echo
  echo "如果你还没安装 Homebrew，请先看 docs/macbook_quickstart.md"
  read -r -p "按回车退出..." _
  exit 1
fi

export PYTHONPATH="$(pwd)/src${PYTHONPATH:+:$PYTHONPATH}"

echo "✅ Jesse Quant 一键演示启动"
echo "当前目录: $(pwd)"
echo
echo "正在使用示例 AAPL 日线数据运行均线策略回测..."
echo
python3 -m jesse_quant.cli backtest \
  --csv examples/sample_data/aapl_daily.csv \
  --symbol AAPL \
  --short-window 3 \
  --long-window 5 \
  --initial-cash 10000

echo
echo "✅ 运行完成。"
echo "下一步：把 examples/sample_data/aapl_daily.csv 换成你自己的美股 CSV 数据。"
echo "详细说明见 README.md 和 docs/macbook_quickstart.md。"

if [ -t 0 ]; then
  echo
  read -r -p "按回车关闭窗口..." _
fi
