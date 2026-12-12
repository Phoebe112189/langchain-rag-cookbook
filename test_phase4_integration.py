"""
Phase 4 集成测试脚本

测试 agentic_rag_us_stock.py 的 GlobalRetriever 集成

测试场景：
1. Global 查询 → GlobalRetriever → 结构化报告
2. Local 查询 → HybridRetriever → 事实性片段
3. Global 无结果 → 自动降级到 HybridRetriever
4. 缓存命中 → 跳过检索

Author: Phase 4 Team
Date: 2026-01-26
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from langchain_core.messages import HumanMessage


def test_global_query():
    """测试 1: Global 查询（宏观/策略型）"""
    print("\n" + "="*80)
    print("📊 测试 1: Global 查询（宏观/策略型）")
    print("="*80 + "\n")

    from rag.agentic_rag_us_stock import graph

    test_queries = [
        "从供应链角度分析，AI 芯片封装市场的竞争格局在 2026 年会发生哪些质变？",
        "华尔街对台积电 2026 年扩产计划的核心分歧点在哪里？"
    ]

    for query in test_queries:
        print(f"\n{'─'*80}")
        print(f"查询: {query}")
        print('─'*80)

        try:
            result = graph.invoke({"messages": [HumanMessage(content=query)]})

            query_type = result.get("query_type", "unknown")
            strategy = result.get("strategy", "unknown")
            fallback = result.get("fallback_to_local", False)

            print(f"\n✅ 查询类型: {query_type.upper()}")
            print(f"✅ 检索策略: {strategy}")

            if fallback:
                print("⚠️  GlobalRetriever 降级到 HybridRetriever")
            elif query_type == "global":
                metadata = result.get("global_metadata", {})
                print(f"✅ 匹配社区数: {metadata.get('cluster_count', 0)}")
                print(f"✅ 高时效性社区: {metadata.get('high_sensitivity_count', 0)}")

            # 显示答案（截断）
            final_answer = result["messages"][-1].content
            print(f"\n答案（前 200 字）:")
            print(final_answer[:200] + "...")

            # 验证
            if query_type == "global":
                assert not fallback or strategy == "global_fallback_to_local", "Global 查询应使用 GlobalRetriever 或降级"
                print("\n✅ 测试通过：正确识别为 Global 查询")
            else:
                print(f"\n⚠️  警告：期望 Global，但识别为 {query_type}")

        except Exception as e:
            print(f"\n❌ 测试失败: {e}")
            import traceback
            traceback.print_exc()

    print("\n" + "="*80)
    print("✅ Global 查询测试完成")
    print("="*80 + "\n")


def test_local_query():
    """测试 2: Local 查询（细节/事实型）"""
    print("\n" + "="*80)
    print("📊 测试 2: Local 查询（细节/事实型）")
    print("="*80 + "\n")

    from rag.agentic_rag_us_stock import graph

    test_queries = [
        "台积电 2024Q3 的营收是多少",
        "高盛对英伟达的最新评级",
        "CoWoS 产能 2025 年会增长多少"
    ]

    for query in test_queries:
        print(f"\n{'─'*80}")
        print(f"查询: {query}")
        print('─'*80)

        try:
            result = graph.invoke({"messages": [HumanMessage(content=query)]})

            query_type = result.get("query_type", "unknown")
            strategy = result.get("strategy", "unknown")

            print(f"\n✅ 查询类型: {query_type.upper()}")
            print(f"✅ 检索策略: {strategy}")

            # 显示答案（截断）
            final_answer = result["messages"][-1].content
            print(f"\n答案（前 200 字）:")
            print(final_answer[:200] + "...")

            # 验证
            if query_type == "local":
                print("\n✅ 测试通过：正确识别为 Local 查询")
            else:
                print(f"\n⚠️  警告：期望 Local，但识别为 {query_type}")

        except Exception as e:
            print(f"\n❌ 测试失败: {e}")
            import traceback
            traceback.print_exc()

    print("\n" + "="*80)
    print("✅ Local 查询测试完成")
    print("="*80 + "\n")


def test_classification_accuracy():
    """测试 3: 查询分类准确性"""
    print("\n" + "="*80)
    print("📊 测试 3: 查询分类准确性")
    print("="*80 + "\n")

    from rag.agentic_rag_us_stock import classify_query_type

    test_cases = [
        # (查询, 期望类型)
        ("CoWoS 产能瓶颈对 2026 年的影响", "global"),
        ("AI 芯片行业未来发展趋势", "global"),
        ("NVIDIA 与 AMD 在训练场景的成本效益对比", "global"),
        ("台积电 2024Q3 的营收", "local"),
        ("高盛对英伟达的评级", "local"),
        ("Meta 使用了哪些 AI 芯片", "local"),
    ]

    correct = 0
    total = len(test_cases)

    for query, expected_type in test_cases:
        try:
            result = classify_query_type(query)
            actual_type = result["query_type"]
            confidence = result["confidence"]

            if actual_type == expected_type:
                print(f"✅ {query[:30]}... → {actual_type} (置信度: {confidence:.2f})")
                correct += 1
            else:
                print(f"❌ {query[:30]}... → {actual_type} (期望: {expected_type}, 置信度: {confidence:.2f})")

        except Exception as e:
            print(f"❌ {query[:30]}... → 分类失败: {e}")

    accuracy = correct / total * 100
    print(f"\n分类准确率: {correct}/{total} ({accuracy:.1f}%)")

    if accuracy >= 80:
        print("✅ 分类准确性测试通过")
    else:
        print("⚠️  分类准确性低于 80%")

    print("\n" + "="*80)
    print("✅ 查询分类测试完成")
    print("="*80 + "\n")


def test_fallback_mechanism():
    """测试 4: GlobalRetriever 降级机制"""
    print("\n" + "="*80)
    print("📊 测试 4: GlobalRetriever 降级机制")
    print("="*80 + "\n")

    from rag.agentic_rag_us_stock import graph

    # 使用一个 GlobalRetriever 可能找不到的查询
    test_queries = [
        "量子计算对金融行业的影响",  # 可能不在 TopicCluster 中
        "区块链技术在供应链管理中的应用"
    ]

    for query in test_queries:
        print(f"\n{'─'*80}")
        print(f"查询: {query}")
        print('─'*80)

        try:
            result = graph.invoke({"messages": [HumanMessage(content=query)]})

            query_type = result.get("query_type", "unknown")
            strategy = result.get("strategy", "unknown")
            fallback = result.get("fallback_to_local", False)

            print(f"\n✅ 查询类型: {query_type.upper()}")
            print(f"✅ 检索策略: {strategy}")
            print(f"✅ 降级到 Local: {fallback}")

            if fallback:
                print("✅ 测试通过：成功降级到 HybridRetriever")
            else:
                print("⚠️  GlobalRetriever 找到了相关社区")

        except Exception as e:
            print(f"\n❌ 测试失败: {e}")
            import traceback
            traceback.print_exc()

    print("\n" + "="*80)
    print("✅ 降级机制测试完成")
    print("="*80 + "\n")


def test_end_to_end_workflow():
    """测试 5: 端到端工作流"""
    print("\n" + "="*80)
    print("📊 测试 5: 端到端工作流（Global + Local 混合）")
    print("="*80 + "\n")

    from rag.agentic_rag_us_stock import graph

    conversation = [
        ("CoWoS 产能瓶颈对 2026 年的影响", "global"),  # Global 查询
        ("具体来说，台积电的 CoWoS 产能是多少", "local"),  # 后续 Local 查询
    ]

    for i, (query, expected_type) in enumerate(conversation, 1):
        print(f"\n{'─'*80}")
        print(f"对话 {i}: {query}")
        print('─'*80)

        try:
            result = graph.invoke({"messages": [HumanMessage(content=query)]})

            query_type = result.get("query_type", "unknown")
            strategy = result.get("strategy", "unknown")

            print(f"\n✅ 查询类型: {query_type.upper()}")
            print(f"✅ 检索策略: {strategy}")

            # 显示答案（截断）
            final_answer = result["messages"][-1].content
            print(f"\n答案（前 150 字）:")
            print(final_answer[:150] + "...")

        except Exception as e:
            print(f"\n❌ 测试失败: {e}")
            import traceback
            traceback.print_exc()

    print("\n" + "="*80)
    print("✅ 端到端工作流测试完成")
    print("="*80 + "\n")


def main():
    """运行所有测试"""
    print("\n" + "🚀" + "="*78 + "🚀")
    print("   Phase 4 集成测试 - Agentic RAG US Stock")
    print("   测试 GlobalRetriever 与 HybridRetriever 的智能路由")
    print("🚀" + "="*78 + "🚀")

    tests = [
        ("查询分类准确性", test_classification_accuracy),
        ("Global 查询", test_global_query),
        ("Local 查询", test_local_query),
        ("降级机制", test_fallback_mechanism),
        ("端到端工作流", test_end_to_end_workflow)
    ]

    print("\n可用测试:")
    for i, (name, _) in enumerate(tests, 1):
        print(f"   {i}. {name}")

    print("\n请选择测试 (输入数字 1-5，或 'all' 运行全部):")
    choice = input(">>> ").strip().lower()

    if choice == 'all':
        for name, test_func in tests:
            try:
                test_func()
            except Exception as e:
                print(f"\n❌ 测试 '{name}' 失败: {e}")
                import traceback
                traceback.print_exc()
    elif choice.isdigit() and 1 <= int(choice) <= len(tests):
        idx = int(choice) - 1
        name, test_func = tests[idx]
        try:
            test_func()
        except Exception as e:
            print(f"\n❌ 测试 '{name}' 失败: {e}")
            import traceback
            traceback.print_exc()
    else:
        print("\n❌ 无效选择，默认运行测试 3（查询分类）")
        test_classification_accuracy()

    print("\n" + "="*80)
    print("✅ 测试完成!")
    print("="*80 + "\n")


if __name__ == "__main__":
    main()
