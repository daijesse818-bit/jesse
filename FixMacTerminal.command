#!/usr/bin/env bash
set -euo pipefail

ZSHRC="$HOME/.zshrc"
BACKUP="$HOME/.zshrc.jesse-quant-backup-$(date +%Y%m%d%H%M%S)"

if [ ! -f "$ZSHRC" ]; then
  echo "✅ 没有找到 ~/.zshrc，所以没有需要修复的 Homebrew 配置。"
  read -r -p "按回车关闭窗口..." _ || true
  exit 0
fi

if command -v brew >/dev/null 2>&1; then
  echo "✅ brew 命令已经可用，不需要修复 ~/.zshrc。"
  read -r -p "按回车关闭窗口..." _ || true
  exit 0
fi

if ! grep -q "/opt/homebrew/bin/brew" "$ZSHRC"; then
  echo "✅ ~/.zshrc 里没有 /opt/homebrew/bin/brew 这一行。"
  echo "如果终端仍然报错，请打开 ~/.zshrc 检查其他不存在的路径。"
  read -r -p "按回车关闭窗口..." _ || true
  exit 0
fi

cp "$ZSHRC" "$BACKUP"
python3 - "$ZSHRC" <<'PY'
from pathlib import Path
import sys
path = Path(sys.argv[1])
lines = path.read_text().splitlines()
fixed = []
for line in lines:
    if "/opt/homebrew/bin/brew" in line and not line.lstrip().startswith("#"):
        fixed.append(f"# Disabled by Jesse Quant helper because brew was not found: {line}")
    else:
        fixed.append(line)
path.write_text("\n".join(fixed) + "\n")
PY

echo "✅ 已修复 ~/.zshrc 里失效的 Homebrew 路径。"
echo "备份文件：$BACKUP"
echo "请关闭当前终端窗口，再重新打开 Terminal。"
read -r -p "按回车关闭窗口..." _ || true
