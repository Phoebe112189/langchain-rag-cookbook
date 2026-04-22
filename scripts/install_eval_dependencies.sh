#!/bin/bash
# 安装 RAG 评估系统所需的依赖

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STABLE_PYTHON="$PROJECT_ROOT/.venv/bin/python"

echo "============================================================"
echo "📦 安装 RAG 评估系统依赖"
echo "============================================================"
echo ""

if [ ! -x "$STABLE_PYTHON" ]; then
    echo "❌ 未找到稳定环境解释器: $STABLE_PYTHON"
    echo "请先创建 .venv"
    exit 1
fi

echo "使用解释器: $STABLE_PYTHON"
echo "正在安装 requirements + nvidia 依赖..."
"$STABLE_PYTHON" -m pip install -r "$PROJECT_ROOT/requirements.txt" -r "$PROJECT_ROOT/requirements_nvidia.txt"

echo ""
echo "✅ 依赖安装成功！"
echo ""
echo "可以运行评估系统："
echo "  $STABLE_PYTHON $PROJECT_ROOT/scripts/auto_eval_system.py"
