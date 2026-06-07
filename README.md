# Jesse Quant：美股量化交易系统起步模板

这是一个面向美股的量化交易系统 MVP 模板，目标是先把**数据、策略、回测、风控、执行接口**拆清楚，并默认使用纸面交易/回测，避免一开始直接接入真实资金。

> 免责声明：本项目只提供软件工程模板，不构成投资、法律、税务或财务建议。真实交易前请自行评估风险并遵守所在地和券商规则。

## 当前能力

- 从 CSV 读取 OHLCV 日线数据。
- 运行均线交叉策略（短均线上穿长均线买入，下穿卖出）。
- 基于账户现金、手续费、最大仓位比例和止损规则进行组合回测。
- 输出交易记录、最终权益、收益率、最大回撤、胜率等指标。
- 提供可扩展接口，后续可替换为真实行情源和券商执行适配器。

## 快速开始

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
jesse-quant backtest --csv examples/sample_data/aapl_daily.csv --symbol AAPL
```


## MacBook 用户一键使用

如果你终端显示 `cd: no such file or directory: /Users/daiqiang/Downloads/jesse`，说明项目并不在 Downloads 的 `jesse` 文件夹里；如果还显示 `/opt/homebrew/bin/brew` 找不到，请先看 `docs/mac_immediate_help.md`，里面有不用找项目文件夹的复制粘贴方案和终端修复方法。

最简单方式：如果你只想马上看到效果，双击根目录里的 `JesseQuantDemo.command`。这是一个独立一键演示文件，不需要你先 `cd`，也不需要先安装 Python 依赖；只要 Mac 上有 `python3`，就会直接运行一次示例回测。

如果你已经在 Finder 里打开了完整项目文件夹，也可以双击 `start.command`，它会调用项目源码运行同一个示例。

如果你想在终端运行，先 `cd` 到这个项目文件夹，再执行：

```bash
./start.command
```

注意：命令前面是 `./`，不是 `/`。例如 `/scripts/run_macbook.sh` 会让 macOS 去系统根目录找文件，所以会出现 `no such file or directory`。如果 `cd ~/Downloads/jesse` 失败，说明项目不在那个文件夹；请看 `docs/no_folder_troubleshooting.md`。需要完整安装成 `jesse-quant` 命令时，再运行 `./scripts/run_macbook.sh`。更详细的 MacBook 步骤见 `docs/macbook_quickstart.md`。

## 系统架构

```text
行情数据层  ->  策略信号层  ->  风控/仓位层  ->  回测或执行层  ->  绩效分析
CSV/券商API      MA/因子/ML       止损/限仓        Paper/Live        回撤/收益/胜率
```

核心模块：

- `jesse_quant.data`：行情数据结构与 CSV 数据源。
- `jesse_quant.strategy`：策略协议与均线交叉策略。
- `jesse_quant.risk`：风险参数和订单 sizing。
- `jesse_quant.backtest`：事件式回测引擎。
- `jesse_quant.metrics`：回测绩效指标。
- `jesse_quant.cli`：命令行入口。

## CSV 格式

CSV 至少需要以下字段：

```csv
date,open,high,low,close,volume
2025-01-02,187.0,190.0,186.0,189.0,1000000
```

## 下一步路线图

1. **数据**：增加复权、分红、拆股、幸存者偏差处理，以及多数据源适配。
2. **策略**：增加因子组合、组合再平衡、多标的回测和参数寻优。
3. **风控**：增加波动率目标、行业/单票敞口限制、熔断和订单限价保护。
4. **执行**：接入纸面交易 broker adapter；稳定后再考虑真实交易。
5. **运维**：增加定时任务、审计日志、告警、密钥管理和灾备。
