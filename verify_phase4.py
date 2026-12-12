"""
Phase 4 验证脚本

快速验证三个核心组件：
1. Neo4j 中的社区检测结果
2. TopicCluster 节点和 REPRESENTS 关系
3. GlobalRetriever 能否正常生成报告

Author: Phase 4 Team
Date: 2026-01-26
"""

import os
import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from neo4j import GraphDatabase


def verify_community_detection():
    """验证 Step 1: 社区检测结果"""
    print("\n" + "="*80)
    print("📊 验证 Step 1: 社区检测结果")
    print("="*80 + "\n")

    uri = os.getenv('NEO4J_URI', 'neo4j://127.0.0.1:7687')
    auth = (os.getenv('NEO4J_USER', 'neo4j'), os.getenv('NEO4J_PASSWORD', 'password'))
    driver = GraphDatabase.driver(uri, auth=auth)

    with driver.session() as session:
        # 检查 Entity 节点的 community_id
        result = session.run("""
            MATCH (e:Entity)
            WHERE e.community_id IS NOT NULL
            RETURN count(e) AS entities_with_community
        """)
        entities_count = result.single()['entities_with_community']

        # 统计社区分布
        result = session.run("""
            MATCH (e:Entity)
            WHERE e.community_id IS NOT NULL
            WITH e.community_id AS cid, count(e) AS size
            RETURN
                count(cid) AS total_communities,
                avg(size) AS avg_size,
                max(size) AS max_size,
                count(CASE WHEN size > 5 THEN 1 END) AS large_communities
        """)
        stats = result.single()

        print(f"✅ Entity 节点已分配社区 ID: {entities_count}")
        print(f"✅ 总社区数: {stats['total_communities']}")
        print(f"✅ 平均社区大小: {stats['avg_size']:.2f}")
        print(f"✅ 最大社区: {stats['max_size']} 个成员")
        print(f"✅ 大社区数 (>5): {stats['large_communities']}")

        # 验证结果
        assert entities_count > 0, "❌ 未找到任何带 community_id 的实体"
        assert stats['large_communities'] >= 10, f"❌ 大社区数不足（期望 >=10，实际 {stats['large_communities']}）"

        print("\n✅ Step 1 验证通过")

    driver.close()


def verify_topic_clusters():
    """验证 Step 2: TopicCluster 节点"""
    print("\n" + "="*80)
    print("📊 验证 Step 2: TopicCluster 节点和关系")
    print("="*80 + "\n")

    uri = os.getenv('NEO4J_URI', 'neo4j://127.0.0.1:7687')
    auth = (os.getenv('NEO4J_USER', 'neo4j'), os.getenv('NEO4J_PASSWORD', 'password'))
    driver = GraphDatabase.driver(uri, auth=auth)

    with driver.session() as session:
        # 统计 TopicCluster 节点
        result = session.run("""
            MATCH (tc:TopicCluster)
            RETURN count(tc) AS cluster_count
        """)
        cluster_count = result.single()['cluster_count']

        # 统计 REPRESENTS 关系
        result = session.run("""
            MATCH (tc:TopicCluster)-[r:REPRESENTS]->(e:Entity)
            RETURN count(r) AS relation_count
        """)
        relation_count = result.single()['relation_count']

        # 检查必需字段
        result = session.run("""
            MATCH (tc:TopicCluster)
            WHERE tc.topic IS NOT NULL
              AND tc.thesis IS NOT NULL
              AND tc.time_sensitivity IS NOT NULL
            RETURN count(tc) AS valid_clusters
        """)
        valid_clusters = result.single()['valid_clusters']

        # 统计时效性分布
        result = session.run("""
            MATCH (tc:TopicCluster)
            RETURN
                tc.time_sensitivity AS sensitivity,
                count(tc) AS count
            ORDER BY count DESC
        """)
        sensitivity_dist = list(result)

        print(f"✅ TopicCluster 节点数: {cluster_count}")
        print(f"✅ REPRESENTS 关系数: {relation_count}")
        print(f"✅ 有效节点数（包含必需字段）: {valid_clusters}")

        print("\n时效性分布:")
        for record in sensitivity_dist:
            print(f"   - {record['sensitivity']}: {record['count']} 个社区")

        # 展示一个示例节点
        result = session.run("""
            MATCH (tc:TopicCluster)
            WHERE tc.time_sensitivity = 'HIGH'
            RETURN tc.topic AS topic,
                   tc.thesis AS thesis,
                   tc.member_count AS member_count
            ORDER BY tc.member_count DESC
            LIMIT 1
        """)
        sample = result.single()

        if sample:
            print("\n示例 TopicCluster (HIGH sensitivity):")
            print(f"   主题: {sample['topic']}")
            print(f"   成员数: {sample['member_count']}")
            print(f"   核心逻辑: {sample['thesis'][:80]}...")

        # 验证结果
        assert cluster_count >= 15, f"❌ TopicCluster 数量不足（期望 >=15，实际 {cluster_count}）"
        assert relation_count >= 400, f"❌ REPRESENTS 关系不足（期望 >=400，实际 {relation_count}）"
        assert valid_clusters == cluster_count, f"❌ 存在缺少必需字段的节点"

        print("\n✅ Step 2 验证通过")

    driver.close()


def verify_global_retriever():
    """验证 Step 3: GlobalRetriever"""
    print("\n" + "="*80)
    print("📊 验证 Step 3: GlobalRetriever 功能")
    print("="*80 + "\n")

    try:
        from rag.global_retriever import GlobalRetriever

        # 初始化 retriever（不启用时效性补充以加快测试）
        retriever = GlobalRetriever(enable_time_sensitive_update=False)

        # 测试查询
        test_queries = [
            "CoWoS 产能瓶颈",
            "HBM 供给短缺",
            "AI 芯片竞争格局"
        ]

        for query in test_queries:
            print(f"\n测试查询: '{query}'")
            result = retriever.retrieve(query, top_k_clusters=1)

            assert result['metadata']['cluster_count'] > 0, f"❌ 未找到匹配社区（查询: {query}）"
            assert len(result['report']) > 500, f"❌ 报告内容太短（查询: {query}）"

            print(f"   ✅ 匹配社区数: {result['metadata']['cluster_count']}")
            print(f"   ✅ 报告长度: {len(result['report'])} 字符")
            print(f"   ✅ 主要主题: {result['clusters'][0]['topic']}")

        print("\n✅ Step 3 验证通过")

    except ImportError as e:
        print(f"❌ 无法导入 GlobalRetriever: {e}")
        raise
    except Exception as e:
        print(f"❌ GlobalRetriever 测试失败: {e}")
        raise


def verify_all():
    """运行所有验证"""
    print("\n" + "🚀" + "="*78 + "🚀")
    print("   Phase 4 完整性验证")
    print("   验证社区检测、主题摘要和全局检索三大组件")
    print("🚀" + "="*78 + "🚀")

    try:
        verify_community_detection()
        verify_topic_clusters()
        verify_global_retriever()

        print("\n" + "="*80)
        print("🎉 所有验证通过！Phase 4 实现完整且功能正常")
        print("="*80 + "\n")

        return True

    except AssertionError as e:
        print("\n" + "="*80)
        print(f"❌ 验证失败: {e}")
        print("="*80 + "\n")
        return False

    except Exception as e:
        print("\n" + "="*80)
        print(f"❌ 执行错误: {e}")
        print("="*80 + "\n")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = verify_all()
    sys.exit(0 if success else 1)
