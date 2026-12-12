#!/bin/bash
# 修复依赖冲突的脚本

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_ROOT"

STABLE_PYTHON="$PROJECT_ROOT/.venv/bin/python"
LEGACY_PYTHON="$PROJECT_ROOT/venv/bin/python"

echo "=== 依赖冲突修复方案 ==="
echo ""
echo "当前项目: $PROJECT_ROOT"
echo "稳定环境(.venv): $STABLE_PYTHON"
echo "兼容环境(venv): $LEGACY_PYTHON"
echo ""
echo "当前问题："
echo "  - langgraph-cli已升级到 0.4.11 (需要langchain-core>=1.2.6)"
echo "  - 但其他langchain包需要 langchain-core<1.0.0"
echo ""
echo "解决方案（按环境分别处理）："
echo ""
echo "方案1：修复稳定环境 .venv（推荐，匹配 requirements）"
echo "  $STABLE_PYTHON -m pip install -r requirements.txt -r requirements_nvidia.txt"
echo ""
echo "方案2：修复兼容环境 venv（保留旧链路）"
echo "  $LEGACY_PYTHON -m pip install 'langgraph-cli[inmem]==0.4.11' 'langchain-core>=1.2.6'"
echo ""
echo "方案3：只看当前两个环境的关键版本"
echo "  ./scripts/env_doctor.sh"
echo ""
echo "提示：不要再使用父目录 /Documents/langchainRAG/.venv。"
