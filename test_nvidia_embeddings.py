#!/usr/bin/env python3
"""
测试 NVIDIA NV-Embed-v2 嵌入模型配置
"""
import os
from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings

# 加载环境变量
load_dotenv()

print("🔍 检查 NVIDIA API 配置...")
nvidia_api_key = os.getenv("NVIDIA_API_KEY")

if not nvidia_api_key:
    print("❌ 未配置 NVIDIA_API_KEY")
    print("\n💡 请在 .env 文件中添加：")
    print("   NVIDIA_API_KEY=nvapi-你的密钥")
    print("\n获取密钥：https://build.nvidia.com/explore/discover")
    exit(1)

print(f"✅ NVIDIA_API_KEY: 已配置 ({nvidia_api_key[:10]}...)")
print()

# 测试嵌入模型
print("🚀 测试 NVIDIA NV-Embed-v2 嵌入模型...")
try:
    embeddings = NVIDIAEmbeddings(
        model="nvidia/nv-embedqa-e5-v5",  # NV-Embed-v2
        api_key=nvidia_api_key,
        truncate="END"
    )
    
    # 测试单个文本嵌入
    print("📤 测试单个文本嵌入...")
    test_text = "这是一个关于人工智能和机器学习的测试文本。"
    embedding_result = embeddings.embed_query(test_text)
    
    print(f"✅ 嵌入成功！")
    print(f"   - 文本长度: {len(test_text)} 字符")
    print(f"   - 嵌入向量维度: {len(embedding_result)}")
    print(f"   - 向量示例（前5维）: {embedding_result[:5]}")
    print()
    
    # 测试批量文本嵌入
    print("📤 测试批量文本嵌入...")
    test_texts = [
        "深度学习是人工智能的一个分支",
        "自然语言处理技术发展迅速",
        "向量数据库用于存储和检索嵌入向量"
    ]
    batch_results = embeddings.embed_documents(test_texts)
    
    print(f"✅ 批量嵌入成功！")
    print(f"   - 文本数量: {len(test_texts)}")
    print(f"   - 每个向量维度: {len(batch_results[0])}")
    print()
    
    # 测试相似度（简单演示）
    print("🔍 测试语义相似度...")
    query = "什么是深度学习？"
    query_embedding = embeddings.embed_query(query)
    
    # 计算余弦相似度
    import numpy as np
    
    def cosine_similarity(a, b):
        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
    
    for i, text in enumerate(test_texts):
        similarity = cosine_similarity(query_embedding, batch_results[i])
        print(f"   文本 {i+1}: {text[:30]}... (相似度: {similarity:.4f})")
    
    print()
    print("="*60)
    print("🎉 NVIDIA NV-Embed-v2 配置测试通过！")
    print("="*60)
    print()
    print("📝 下一步：")
    print("   1. 确保数据库已配置: DATABASE_URL")
    print("   2. 运行数据摄取: python3 rag/ingestion.py")
    print("   3. 启动 RAG 服务: langgraph dev")
    
except ImportError as e:
    print(f"❌ 导入错误: {e}")
    print("\n💡 请安装 NVIDIA AI Endpoints:")
    print("   pip install langchain-nvidia-ai-endpoints")
    exit(1)
    
except Exception as e:
    print(f"❌ 错误: {e}")
    print("\n💡 请检查：")
    print("   1. NVIDIA_API_KEY 是否正确")
    print("   2. 网络连接是否正常")
    print("   3. API 密钥是否有权限访问 nvidia/nv-embedqa-e5-v5 模型")
    exit(1)

