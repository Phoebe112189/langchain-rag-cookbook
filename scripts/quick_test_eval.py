#!/usr/bin/env python3
"""
快速测试评估系统是否正常工作
"""
import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

def test_imports():
    """测试依赖导入"""
    print("🔍 测试依赖导入...")
    try:
        import ragas
        from datasets import Dataset
        print("✅ ragas 和 datasets 导入成功")
        return True
    except ImportError as e:
        print(f"⚠️  可选依赖未安装: {e}")
        print("   继续执行（将跳过 RAGAS 指标，仅做连通性与基础能力检查）")
        return True

def test_env_vars():
    """测试环境变量"""
    print("\n🔍 测试环境变量...")
    import os
    from dotenv import load_dotenv
    
    # 加载环境变量
    env_paths = [
        Path(__file__).parent.parent / ".env",
        Path(__file__).parent.parent.parent / ".env",
    ]
    for env_path in env_paths:
        if env_path.exists():
            load_dotenv(dotenv_path=env_path, override=False)
    load_dotenv(override=False)
    
    required_vars = ["DATABASE_URL", "DEEPSEEK_API_KEY", "NVIDIA_API_KEY"]
    missing = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing.append(var)
    
    if missing:
        print(f"❌ 缺少环境变量: {', '.join(missing)}")
        return False
    else:
        print("✅ 所有必需的环境变量已设置")
        return True

def test_vector_store():
    """测试向量存储连接"""
    print("\n🔍 测试向量存储连接...")
    try:
        from langchain_community.vectorstores import PGVector
        from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings
        import os
        
        embeddings = NVIDIAEmbeddings(
            model="nvidia/nv-embedqa-e5-v5",
            api_key=os.getenv("NVIDIA_API_KEY"),
            truncate="END"
        )
        
        DATABASE_URL = os.getenv("DATABASE_URL")
        if DATABASE_URL.startswith("postgres://"):
            DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)
        
        vector_store = PGVector(
            collection_name="my-documents",
            connection_string=DATABASE_URL,
            use_jsonb=True,
            embedding_function=embeddings,
        )
        
        # 尝试检索一个测试查询
        retriever = vector_store.as_retriever(search_kwargs={"k": 1})
        docs = retriever.invoke("test")
        
        print(f"✅ 向量存储连接成功（检索到 {len(docs)} 个文档）")
        return True
    except Exception as e:
        print(f"❌ 向量存储连接失败: {e}")
        return False

def test_llm():
    """测试 LLM 连接"""
    print("\n🔍 测试 LLM 连接...")
    try:
        from langchain_core.messages import HumanMessage
        import os
        from rag.llm_factory import build_primary_llm

        if not os.getenv("DEEPSEEK_API_KEY"):
            raise RuntimeError("DEEPSEEK_API_KEY 未设置")

        llm = build_primary_llm(
            temperature=0.1,
            deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
            deepseek_api_key=os.getenv("DEEPSEEK_API_KEY"),
            deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
        )
        
        response = llm.invoke([HumanMessage(content="测试")])
        print("✅ LLM 连接成功")
        return True
    except Exception as e:
        print(f"❌ LLM 连接失败: {e}")
        return False

def test_documents_dir():
    """测试文档目录"""
    print("\n🔍 测试文档目录...")
    documents_dir = project_root / "documents"
    if documents_dir.exists():
        md_files = list(documents_dir.glob("*.md"))
        print(f"✅ 文档目录存在，找到 {len(md_files)} 个 Markdown 文件")
        return True
    else:
        print(f"❌ 文档目录不存在: {documents_dir}")
        return False

def main():
    """运行所有测试"""
    print("=" * 60)
    print("🧪 RAG 评估系统快速测试")
    print("=" * 60)
    
    tests = [
        ("依赖导入", test_imports),
        ("环境变量", test_env_vars),
        ("向量存储", test_vector_store),
        ("LLM 连接", test_llm),
        ("文档目录", test_documents_dir),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ {name} 测试异常: {e}")
            results.append((name, False))
    
    print("\n" + "=" * 60)
    print("📊 测试结果汇总")
    print("=" * 60)
    
    all_passed = True
    for name, result in results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{name}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✅ 所有测试通过！可以运行评估系统：")
        print("   python3 scripts/auto_eval_system.py")
    else:
        print("❌ 部分测试失败，请先解决上述问题")
    print("=" * 60)

if __name__ == "__main__":
    main()
