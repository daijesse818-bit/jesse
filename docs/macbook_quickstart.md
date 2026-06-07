# MacBook 上把项目跑成一个可用软件

这份指南面向没有 Python 项目经验的 MacBook 用户。当前项目已经是一个**命令行软件**：安装后会得到 `jesse-quant` 命令，可以用它读取行情 CSV 并运行回测。

## 1. 准备工具

打开 macOS 自带的 **Terminal（终端）**，先检查 Python：

```bash
python3 --version
```

如果提示找不到 `python3`，推荐先安装 Homebrew，再安装 Python：

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install python
```

## 2. 最简单：双击一键运行

如果你只想马上看到效果，双击这个独立演示文件：

```text
JesseQuantDemo.command
```

它不依赖项目路径，不需要你先输入 `cd`，也不需要先安装项目依赖。

如果你已经在 Finder 里打开了完整项目文件夹，也可以双击：

```text
start.command
```

看到类似下面的输出，就说明软件已经跑起来了：

```text
Final equity: $9,041.00
Total return: -9.59%
Max drawdown: 16.82%
Win rate: 0.00%
Closed trades: 1
```

如果 macOS 提示安全限制，可以右键点击 `.command` 文件，选择“打开”，再确认运行。

如果你执行 `cd ~/Downloads/jesse` 失败，说明项目不在 Downloads 的 `jesse` 文件夹里。请改用 Finder 双击 `JesseQuantDemo.command`，或者阅读 `docs/no_folder_troubleshooting.md`。

## 3. 如果想用终端运行

先进入项目目录。下面的 `/path/to/jesse` 要换成你电脑上项目所在的位置：

```bash
cd /path/to/jesse
./start.command
```

如果你是从 Downloads 解压的，常见命令可能是：

```bash
cd ~/Downloads/jesse
./start.command
```

如果你不知道项目在哪，可以在 Finder 里找到项目文件夹，把文件夹拖进终端，终端会自动填入路径。

你之前执行的 `/scripts/run_macbook.sh` 会失败，是因为开头的 `/` 表示从 macOS 系统根目录开始找，不是从当前项目开始找。正确写法通常是 `./start.command` 或 `./scripts/run_macbook.sh`。

## 4. 完整安装成命令行软件

如果你想把它安装成 `jesse-quant` 命令，可以在项目目录里一步步执行：

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
jesse-quant backtest --csv examples/sample_data/aapl_daily.csv --symbol AAPL --short-window 3 --long-window 5 --initial-cash 10000
```

以后每次重新打开终端，只需要先进入项目目录并激活环境：

```bash
source .venv/bin/activate
```

然后就可以继续使用：

```bash
jesse-quant backtest --csv examples/sample_data/aapl_daily.csv --symbol AAPL
```

## 5. 用自己的美股数据

准备一个 CSV 文件，字段至少包含：

```csv
date,open,high,low,close,volume
2025-01-02,187.0,190.0,186.0,189.0,1000000
```

然后把命令里的 `--csv` 换成你的文件路径，把 `--symbol` 换成股票代码：

```bash
jesse-quant backtest --csv ~/Downloads/my_aapl_daily.csv --symbol AAPL
```

## 6. 这离“真正的软件”还差什么

当前版本是命令行 MVP，适合本机研究和回测。要变成更完整的交易软件，建议按这个顺序做：

1. **本机命令行版**：当前已完成，可以在 MacBook 终端运行。
2. **数据接入版**：接入稳定行情源，处理复权、拆股、分红和数据质量。
3. **研究工作台版**：增加策略参数配置、批量回测、报告导出和图表。
4. **纸面交易版**：接入券商 paper trading，不碰真实资金先验证流程。
5. **实盘交易版**：增加密钥管理、风控开关、审计日志、告警、异常恢复和人工确认机制。

建议先长期使用纸面交易验证，稳定后再考虑真实资金。
