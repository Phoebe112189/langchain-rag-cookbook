#!/bin/bash
# 快速测试所有 API 配置

cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook

echo "=========================================="
echo "🧪 测试所有 API 配置"
echo "=========================================="
echo ""

echo "📝 第1步：测试 DeepSeek..."
python3 test_deepseek.py
if [ $? -ne 0 ]; then
    echo "❌ DeepSeek 测试失败，请检查 DEEPSEEK_API_KEY"
    exit 1
fi

echo ""
echo "📝 第2步：测试 NVIDIA 嵌入..."
python3 test_nvidia_embeddings.py
if [ $? -ne 0 ]; then
    echo "❌ NVIDIA 测试失败，请检查 NVIDIA_API_KEY"
    exit 1
fi

echo ""
echo "📝 第3步：测试数据库连接..."
python3 test_database.py
if [ $? -ne 0 ]; then
    echo "❌ 数据库测试失败，请检查 DATABASE_URL"
    exit 1
fi

echo ""
echo "=========================================="
echo "🎉 所有配置测试通过！"
echo "=========================================="
echo ""
echo "下一步："
echo "  python3 rag/ingestion.py    # 运行数据摄取"
echo "  langgraph dev               # 启动 RAG 服务"
