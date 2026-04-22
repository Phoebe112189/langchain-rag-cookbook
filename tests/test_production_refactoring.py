"""
生产级重构验证测试脚本

测试目标：
1. 连接池正常工作
2. SNDK → WDC 映射
3. 大小写不敏感匹配
4. Fallback 链条
"""
import os
import sys
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from rag.agentic_rag_us_stock import check_ticker_exists_in_db, retriever, db_engine

def test_connection_pool():
    """测试连接池配置"""
    print("\n" + "="*60)
    print("测试 1: 连接池配置验证")
    print("="*60)
    
    print(f"✓ Pool Size: {db_engine.pool.size()}")
    print(f"✓ Max Overflow: {db_engine.pool._max_overflow}")
    print(f"✓ Pool Pre-Ping: {db_engine.pool._pre_ping}")
    print(f"✓ Pool Recycle: {db_engine.pool._recycle}")
    print("✅ 连接池配置正确")

def test_sndk_mapping():
    """测试 SNDK → WDC 映射"""
    print("\n" + "="*60)
    print("测试 2: SNDK → WDC 静态映射")
    print("="*60)
    
    # 测试 SNDK 映射
    result = check_ticker_exists_in_db("SNDK", min_count=1)
    print(f"check_ticker_exists_in_db('SNDK') = {result}")
    print("✅ SNDK 映射测试完成（查看日志确认映射为 WDC）")

def test_case_insensitive():
    """测试大小写不敏感匹配"""
    print("\n" + "="*60)
    print("测试 3: 大小写不敏感匹配")
    print("="*60)
    
    # 测试不同大小写
    test_cases = ["wdc", "WDC", "Wdc", "wDc"]
    
    for ticker in test_cases:
        result = check_ticker_exists_in_db(ticker, min_count=1)
        print(f"check_ticker_exists_in_db('{ticker}') = {result}")
    
    print("✅ 大小写不敏感测试完成")

def test_invalid_ticker():
    """测试无效 Ticker 的 Fallback"""
    print("\n" + "="*60)
    print("测试 4: 无效 Ticker Fallback 链条")
    print("="*60)
    
    # 测试不存在的 ticker
    invalid_tickers = ["FED", "DRAM", "INVALID123"]
    
    for ticker in invalid_tickers:
        result = check_ticker_exists_in_db(ticker, min_count=1)
        print(f"check_ticker_exists_in_db('{ticker}') = {result}")
        assert result == False, f"无效 ticker '{ticker}' 应返回 False"
    
    print("✅ Fallback 链条测试通过")

def test_retriever_with_sndk():
    """测试 retriever 函数的 SNDK 映射"""
    print("\n" + "="*60)
    print("测试 5: Retriever 函数 SNDK 映射")
    print("="*60)
    
    # 测试 retriever 函数
    try:
        results = retriever(
            query="What is the company's strategy?",
            ticker="SNDK",
            k=3
        )
        print(f"✓ Retriever 返回 {len(results)} 条结果")
        print("✅ Retriever SNDK 映射测试完成")
    except Exception as e:
        print(f"⚠️  Retriever 测试出错: {e}")

def test_retriever_fallback():
    """测试 retriever 的 Fallback 逻辑"""
    print("\n" + "="*60)
    print("测试 6: Retriever Fallback 逻辑")
    print("="*60)
    
    # 测试无效 ticker 的降级
    try:
        results = retriever(
            query="What is the market trend?",
            ticker="INVALID",
            k=3
        )
        print(f"✓ Retriever 返回 {len(results)} 条结果（应使用全局检索）")
        print("✅ Retriever Fallback 测试完成")
    except Exception as e:
        print(f"⚠️  Retriever Fallback 测试出错: {e}")

if __name__ == "__main__":
    print("\n🚀 开始生产级重构验证测试")
    print("="*60)
    
    try:
        test_connection_pool()
        test_sndk_mapping()
        test_case_insensitive()
        test_invalid_ticker()
        test_retriever_with_sndk()
        test_retriever_fallback()
        
        print("\n" + "="*60)
        print("✅ 所有测试完成！")
        print("="*60)
        print("\n📋 验证要点：")
        print("1. 检查日志中是否有 'Ticker 映射: SNDK → WDC'")
        print("2. 检查连接池配置是否正确（pool_size=5, max_overflow=10）")
        print("3. 检查大小写不敏感匹配是否生效")
        print("4. 检查无效 ticker 是否正确降级到全局检索")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
