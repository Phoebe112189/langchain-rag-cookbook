#!/bin/bash
# 执行方案1：修复稳定环境(.venv)到项目推荐版本

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_ROOT"

STABLE_PYTHON="$PROJECT_ROOT/.venv/bin/python"
if [ ! -x "$STABLE_PYTHON" ]; then
  echo "❌ 未找到稳定环境解释器: $STABLE_PYTHON"
  exit 1
fi

echo "=== 执行方案1：修复 .venv 稳定环境 ==="
echo ""

echo "步骤1: 按项目清单安装依赖（含 NVIDIA）..."
"$STABLE_PYTHON" -m pip install -r requirements.txt -r requirements_nvidia.txt

echo ""
echo "步骤2: 验证关键版本..."
echo "--- python ---"
"$STABLE_PYTHON" -c "import sys; print(sys.executable)"

echo ""
echo "--- langchain-core 版本 ---"
"$STABLE_PYTHON" -m pip show langchain-core | grep "^Version:"

echo "--- langgraph-cli 版本 ---"
"$STABLE_PYTHON" -m pip show langgraph-cli | grep "^Version:"

echo "--- ragas 版本 ---"
"$STABLE_PYTHON" -m pip show ragas | grep "^Version:" || true

echo "--- langchain-nvidia-ai-endpoints 版本 ---"
"$STABLE_PYTHON" -m pip show langchain-nvidia-ai-endpoints | grep "^Version:" || true

echo ""
echo "✅ 修复完成（.venv）"
