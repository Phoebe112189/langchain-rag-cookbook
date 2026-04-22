"""
Global Retriever Demo - Phase 4 Step 3

演示全局视角检索如何工作：
- 查询: "CoWoS 产能瓶颈对 2026 年的影响"
- 预期: 匹配 AI 芯片封装产能博弈相关社区
- 输出: 完整的投资分析报告（包含时效性补充）

Author: Phase 4 Team
Date: 2026-01-26
"""

import sys
import json
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from rag.global_retriever import GlobalRetriever  # 强制使用 NVIDIA Embeddings，需配置 NVIDIA_API_KEY


def demo_basic_search():
    """演示 1: 基础全局检索"""
    print("\n" + "="*80)
    print("📌 演示 1: 基础全局检索（无时效性补充）")
    print("="*80 + "\n")

    # 全局检索使用 NVIDIA Embeddings（nvidia/nv-embedqa-e5-v5），无 OpenAI 降级
    retriever = GlobalRetriever(enable_time_sensitive_update=False)

    query = "CoWoS 产能瓶颈对 2026 年的影响"
    result = retriever.retrieve(query, top_k_clusters=3)

    print(f"🔍 查询: {query}\n")
    print(f"📊 匹配社区数: {result['metadata']['cluster_count']}")
    print(f"📝 共识点总数: {result['metadata']['total_consensus_points']}")
    print(f"⚠️  高时效性社区: {result['metadata']['high_sensitivity_count']}\n")

    print("🏛️  匹配的社区:")
    for i, cluster in enumerate(result['clusters'], 1):
        print(f"\n   {i}. {cluster['topic']}")
        print(f"      - 匹配分数: {cluster['match_score']}")
        print(f"      - 时效性: {cluster['time_sensitivity']}")
        print(f"      - 成员数: {cluster['member_count']}")
        print(f"      - 核心逻辑: {cluster['thesis'][:100]}...")

    print("\n" + "="*80)
    print("📄 生成的全局分析报告:")
    print("="*80 + "\n")
    print(result['report'])

    # 保存报告
    output_path = project_root / "global_report_basic.md"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(f"# 全局检索报告\n\n")
        f.write(f"**查询:** {query}\n\n")
        f.write(f"**生成时间:** {result['metadata'].get('timestamp', 'N/A')}\n\n")
        f.write("---\n\n")
        f.write(result['report'])

    print(f"\n✅ 报告已保存至: {output_path}")


def demo_time_sensitive_search():
    """演示 2: 带时效性穿透的全局检索"""
    print("\n" + "="*80)
    print("📌 演示 2: 带时效性穿透的全局检索")
    print("="*80 + "\n")

    retriever = GlobalRetriever(
        enable_time_sensitive_update=True,
        time_window_days=14
    )

    query = "CoWoS 产能瓶颈对 2026 年的影响"
    result = retriever.retrieve(query, top_k_clusters=3)

    print(f"🔍 查询: {query}\n")
    print(f"📊 匹配社区数: {result['metadata']['cluster_count']}")
    print(f"📝 共识点总数: {result['metadata']['total_consensus_points']}")
    print(f"⚠️  高时效性社区: {result['metadata']['high_sensitivity_count']}")
    print(f"⏱️  时效性补充: {result['metadata']['time_sensitive_updates_count']} 条\n")

    if result['time_sensitive_updates']:
        print("🔥 时效性补充内容:")
        for community_id, docs in result['time_sensitive_updates'].items():
            cluster_topic = next(
                (c['topic'] for c in result['clusters'] if c['community_id'] == community_id),
                f"社区 {community_id}"
            )
            print(f"\n   社区: {cluster_topic}")
            for i, doc in enumerate(docs[:3], 1):
                update_time = doc.metadata.get('update_time', 0)
                from datetime import datetime
                update_date = datetime.fromtimestamp(update_time).strftime('%Y-%m-%d')
                snippet = doc.page_content[:150].replace('\n', ' ')
                print(f"      {i}. [{update_date}] {snippet}...")

    print("\n" + "="*80)
    print("📄 生成的全局分析报告（含时效性补充）:")
    print("="*80 + "\n")
    print(result['report'])

    # 保存报告
    output_path = project_root / "global_report_time_sensitive.md"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(f"# 全局检索报告（含时效性补充）\n\n")
        f.write(f"**查询:** {query}\n\n")
        f.write(f"**时效性窗口:** 最近 14 天\n\n")
        f.write("---\n\n")
        f.write(result['report'])

    print(f"\n✅ 报告已保存至: {output_path}")


def demo_multiple_queries():
    """演示 3: 多个查询对比"""
    print("\n" + "="*80)
    print("📌 演示 3: 多个查询对比")
    print("="*80 + "\n")

    retriever = GlobalRetriever(enable_time_sensitive_update=False)

    queries = [
        "CoWoS 产能瓶颈对 2026 年的影响",
        "HBM 供给短缺与 AI 芯片竞争格局",
        "NVIDIA 与 TPU 在训练场景的成本效益对比",
        "AI 半导体需求对存储行业的影响"
    ]

    results_summary = []

    for i, query in enumerate(queries, 1):
        print(f"\n{'─'*80}")
        print(f"查询 {i}/{len(queries)}: {query}")
        print('─'*80)

        result = retriever.retrieve(query, top_k_clusters=2)

        summary = {
            "query": query,
            "cluster_count": result['metadata']['cluster_count'],
            "high_sensitivity": result['metadata']['high_sensitivity_count'],
            "top_cluster": result['clusters'][0]['topic'] if result['clusters'] else "无匹配",
            "top_thesis": result['clusters'][0]['thesis'][:100] + "..." if result['clusters'] else ""
        }

        results_summary.append(summary)

        print(f"   匹配社区: {summary['cluster_count']}")
        print(f"   高时效性: {summary['high_sensitivity']}")
        print(f"   主要社区: {summary['top_cluster']}")
        print(f"   核心逻辑: {summary['top_thesis']}")

    # 导出对比表格
    print("\n" + "="*80)
    print("📊 查询对比总结:")
    print("="*80 + "\n")

    print(f"{'查询':<40} {'匹配社区':<10} {'高时效性':<10} {'主要主题':<30}")
    print("─" * 100)
    for s in results_summary:
        print(f"{s['query'][:38]:<40} {s['cluster_count']:<10} {s['high_sensitivity']:<10} {s['top_cluster'][:28]:<30}")

    # 保存 JSON
    output_path = project_root / "global_search_comparison.json"
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results_summary, f, ensure_ascii=False, indent=2)

    print(f"\n✅ 对比结果已保存至: {output_path}")


def demo_cluster_details():
    """演示 4: 展示社区详细结构"""
    print("\n" + "="*80)
    print("📌 演示 4: 社区详细结构展示")
    print("="*80 + "\n")

    retriever = GlobalRetriever()

    query = "AI 芯片封装产能"
    result = retriever.retrieve(query, top_k_clusters=1)

    if not result['clusters']:
        print("未找到匹配社区")
        return

    cluster = result['clusters'][0]

    print(f"🏛️  社区详情: {cluster['topic']}\n")
    print(f"📊 基本信息:")
    print(f"   - 社区 ID: {cluster['community_id']}")
    print(f"   - 成员数: {cluster['member_count']}")
    print(f"   - 时效性: {cluster['time_sensitivity']}")
    print(f"   - 匹配分数: {cluster['match_score']}\n")

    print(f"💡 核心投资逻辑:")
    print(f"   {cluster['thesis']}\n")

    print(f"✅ 市场共识 ({len(cluster['consensus'])} 点):")
    for i, point in enumerate(cluster['consensus'], 1):
        print(f"   {i}. {point}")

    print(f"\n⚠️  观点分歧 ({len(cluster['divergence'])} 点):")
    for i, point in enumerate(cluster['divergence'], 1):
        print(f"   {i}. {point}")

    print(f"\n🔥 关键催化剂 ({len(cluster['catalysts'])} 个):")
    for i, catalyst in enumerate(cluster['catalysts'], 1):
        print(f"   {i}. {catalyst}")

    print(f"\n🎯 核心实体 (前 10):")
    for i, entity in enumerate(cluster['top_entities'][:10], 1):
        print(f"   {i}. {entity}")


def main():
    """主函数：运行所有演示"""
    print("\n" + "🚀" + "="*78 + "🚀")
    print("   Global Retriever Demo - Phase 4 Step 3")
    print("   演示全局视角检索如何生成完整投资分析报告")
    print("🚀" + "="*78 + "🚀")

    demos = [
        ("基础全局检索", demo_basic_search),
        ("时效性穿透检索", demo_time_sensitive_search),
        ("多查询对比", demo_multiple_queries),
        ("社区详细结构", demo_cluster_details)
    ]

    print("\n可用演示:")
    for i, (name, _) in enumerate(demos, 1):
        print(f"   {i}. {name}")

    print("\n请选择演示 (输入数字 1-4，或 'all' 运行全部):")
    choice = input(">>> ").strip().lower()

    if choice == 'all':
        for name, demo_func in demos:
            try:
                demo_func()
            except Exception as e:
                print(f"\n❌ 演示 '{name}' 失败: {e}")
                import traceback
                traceback.print_exc()
    elif choice.isdigit() and 1 <= int(choice) <= len(demos):
        idx = int(choice) - 1
        name, demo_func = demos[idx]
        try:
            demo_func()
        except Exception as e:
            print(f"\n❌ 演示 '{name}' 失败: {e}")
            import traceback
            traceback.print_exc()
    else:
        print("\n❌ 无效选择，默认运行演示 1")
        demo_basic_search()

    print("\n" + "="*80)
    print("✅ 演示完成!")
    print("="*80 + "\n")


if __name__ == "__main__":
    main()
