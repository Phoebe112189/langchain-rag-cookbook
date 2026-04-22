#!/bin/bash
# 启动 LangGraph 服务并运行测试

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_ROOT"

LEGACY_LANGGRAPH="$PROJECT_ROOT/venv/bin/langgraph"
LEGACY_PYTHON="$PROJECT_ROOT/venv/bin/python"

if [ ! -x "$LEGACY_LANGGRAPH" ]; then
    echo "❌ 未找到兼容环境 LangGraph: $LEGACY_LANGGRAPH"
    echo "请先创建/修复 venv 环境。"
    exit 1
fi

echo "============================================================"
echo "🚀 启动 LangGraph 可视化调试环境"
echo "============================================================"
echo ""

# 检查 .env 文件
if [ ! -f ".env" ]; then
    echo "❌ 未找到 .env 文件"
    exit 1
fi

echo "✅ 环境配置检查完成"
echo "✅ 使用兼容环境: $LEGACY_PYTHON"
echo ""
echo "📋 可用的 Assistant IDs:"
echo "   - naive_rag"
echo "   - agentic_rag_us_stock (推荐用于美股投研)"
echo ""
echo "🌐 服务地址:"
echo "   - API: http://127.0.0.1:2024"
echo "   - Docs: http://127.0.0.1:2024/docs"
echo "   - LangGraph Studio: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024"
echo ""
echo "============================================================"
echo "启动 LangGraph 服务..."
echo "============================================================"
echo ""
echo "💡 提示："
echo "   1. 服务启动后，在新终端运行测试脚本："
echo "      $LEGACY_PYTHON scripts/test_high_difficulty_queries.py"
echo ""
echo "   2. 或访问 LangGraph Studio 进行可视化调试："
echo "      https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024"
echo ""
echo "   3. 按 Ctrl+C 停止服务"
echo ""
echo "============================================================"
echo ""

# 启动 LangGraph dev
"$LEGACY_LANGGRAPH" dev

