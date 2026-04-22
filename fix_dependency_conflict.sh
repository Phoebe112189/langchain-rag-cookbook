#!/bin/bash
# 修复依赖冲突的脚本

cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook

VENV_PYTHON="/Users/phoebewong/Documents/langchainRAG/.venv/bin/python"

echo "=== 修复依赖冲突 ==="
echo ""
echo "问题：langchain-core被升级到1.2.6，但其他langchain包需要<1.0.0版本"
echo ""

# 方案1: 降级langchain-core到与requirements.txt兼容的版本
echo "方案1: 降级langchain-core到0.3.68（推荐）"
echo "执行命令:"
echo "  $VENV_PYTHON -m pip install 'langchain-core==0.3.68' --force-reinstall"
echo ""

# 方案2: 但这可能会与langgraph-api冲突，检查一下
echo "注意：降级langchain-core可能会与langgraph-api 0.6.17冲突"
echo "如果需要使用最新的langgraph-cli，可能需要升级所有langchain包"
echo ""

echo "建议方案："
echo "1. 如果只需要基本功能，降级langchain-core:"
echo "   $VENV_PYTHON -m pip install 'langchain-core==0.3.68' --force-reinstall"
echo ""
echo "2. 如果需要最新的langgraph功能，升级所有langchain包:"
echo "   $VENV_PYTHON -m pip install --upgrade langchain langchain-openai langchain-community langchain-experimental langchain-postgres langchain-text-splitters"
echo ""
echo "3. 或者降级langgraph-cli到兼容版本:"
echo "   $VENV_PYTHON -m pip install 'langgraph-cli[inmem]==0.3.3' --force-reinstall"
