"""
Phase 4.5: HyperEdge Extraction 测试脚本

测试场景：
1. 核心链主识别（is_master_entity）
2. 槽位提取（EXPECTATION_GAP, WHISPER_NUMBER 等）
3. JSON 解析与验证
4. Neo4j 存储（MERGE 逻辑折叠）

Author: Phase 4.5 Team
Date: 2026-02-01
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

import os
import json
from dotenv import load_dotenv
from neo4j import GraphDatabase
from langchain_openai import ChatOpenAI

# 导入测试模块
from config.master_entities2 import (
    is_master_entity,
    get_eid_by_text,
    get_slots_by_eid,
    MASTER_ENTITIES2
)
from scripts.hyperedge_extractor import HyperEdgeExtractor, HyperEdgeStorage

load_dotenv()

# ============================================
# 测试 1: 核心链主识别
# ============================================

def test_master_entity_detection():
    """测试核心链主识别"""
    print("\n" + "="*80)
    print("📊 测试 1: 核心链主识别")
    print("="*80 + "\n")

    test_cases = [
        ("NVDA", True, "NVDA"),
        ("英伟达", True, "NVDA"),
        ("Nvidia", True, "NVDA"),
        ("TSMC", True, "TSMC"),
        ("台积电", True, "TSMC"),
        ("Fed", True, "FED"),
        ("美联储", True, "FED"),
        ("AMD", False, None),  # 不是核心链主
        ("Intel", False, None),
    ]

    for text, expected_is_master, expected_eid in test_cases:
        is_master = is_master_entity(text)
        eid = get_eid_by_text(text) if is_master else None

        status = "✅" if (is_master == expected_is_master and eid == expected_eid) else "❌"
        print(f"{status} '{text}' → is_master={is_master}, eid={eid}")

        if is_master:
            slots = get_slots_by_eid(eid)
            print(f"   槽位数: {len(slots)}, 示例: {slots[:3]}")

    print("\n" + "="*80)
    print("✅ 核心链主识别测试完成")
    print("="*80 + "\n")


# ============================================
# 测试 2: 槽位提取（模拟文本）
# ============================================

def test_slot_extraction():
    """测试槽位提取功能"""
    print("\n" + "="*80)
    print("📊 测试 2: 槽位提取（EXPECTATION_GAP）")
    print("="*80 + "\n")

    # 模拟文本
    test_text = """
    高盛科技硬件组内部周报 - 2024年11月26日

    **NVIDIA (NVDA) 2024Q4 业绩预期更新**

    市场一致预期（Consensus）：
    - Q4营收: $350亿
    - EPS: $5.2

    买方私下预期（Whisper Number）：
    高盛内部传闻，NVDA Q4营收可能超出共识10%，达到$370亿左右。
    主要驱动因素是 Hopper H200 和 GB200 提前出货。

    我们的判断：
    基于供应链跟踪，NVDA Q4营收大概率在 $365-370亿区间，
    将超出市场一致预期约 4-6%。这是一个 BEAT（超预期）的信号。
    """

    # 初始化提取器
    llm = ChatOpenAI(
        model="deepseek-chat",
        temperature=0.1,
        base_url="https://api.deepseek.com",
        api_key=os.getenv("DEEPSEEK_API_KEY")
    )

    extractor = HyperEdgeExtractor(llm=llm)

    # 模拟实体列表
    entities = [
        {"name": "NVDA", "type": "Company"},
        {"name": "高盛", "type": "Institution"}
    ]

    # 提取超边事实
    print("🔍 开始提取超边事实...\n")

    try:
        hyperedge_facts = extractor.extract_from_text(
            text=test_text,
            entities=entities,
            source_file="test_高盛内部周报_20241126.md"
        )

        print(f"\n✅ 提取到 {len(hyperedge_facts)} 个超边事实\n")

        for i, fact in enumerate(hyperedge_facts, 1):
            print(f"{'─'*80}")
            print(f"事实 {i}:")
            print(f"  EID: {fact.get('eid')}")
            print(f"  槽位: {fact.get('slot')}")
            print(f"  周期: {fact.get('period')}")
            print(f"  一致预期: {fact.get('consensus_value')}")
            print(f"  私下预期: {fact.get('whisper_value')}")
            print(f"  预期差方向: {fact.get('gap_direction')}")
            print(f"  预期差幅度: {fact.get('gap_magnitude')}%")
            print(f"  置信度: {fact.get('confidence')}")
            print(f"  证据摘录: {fact.get('evidence_text')[:100]}...")
            print(f"{'─'*80}\n")

    except Exception as e:
        print(f"❌ 提取失败: {e}")
        import traceback
        traceback.print_exc()

    print("\n" + "="*80)
    print("✅ 槽位提取测试完成")
    print("="*80 + "\n")


# ============================================
# 测试 3: Neo4j 存储与逻辑折叠
# ============================================

def test_neo4j_storage():
    """测试 Neo4j 存储和逻辑折叠"""
    print("\n" + "="*80)
    print("📊 测试 3: Neo4j 存储与逻辑折叠")
    print("="*80 + "\n")

    # 连接 Neo4j
    NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
    NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

    try:
        driver = GraphDatabase.driver(
            NEO4J_URI,
            auth=(NEO4J_USER, NEO4J_PASSWORD) if NEO4J_PASSWORD else None
        )

        # 验证连接
        with driver.session() as session:
            session.run("RETURN 1")
        print("✅ Neo4j 连接成功\n")

    except Exception as e:
        print(f"❌ Neo4j 连接失败: {e}")
        print("跳过存储测试")
        return

    # 模拟超边事实（两次提交同一 UID，测试折叠逻辑）
    test_facts = [
        {
            "eid": "NVDA",
            "slot": "EXPECTATION_GAP",
            "period": "2024Q4",
            "priority": 1,
            "consensus_value": "Q4营收 $350亿",
            "whisper_value": "Q4营收 $370亿",
            "actual_value": "Q4营收 $365亿",
            "gap_direction": "BEAT",
            "gap_magnitude": 4.3,
            "evidence_text": "高盛内部传闻，NVDA Q4营收可能超出共识10%",
            "confidence": 0.85,
            "source_file": "test_v1.md"
        },
        {
            # 相同 UID (NVDA_EXPECTATION_GAP_2024Q4)，测试折叠
            "eid": "NVDA",
            "slot": "EXPECTATION_GAP",
            "period": "2024Q4",
            "priority": 1,
            "consensus_value": "Q4营收 $350亿",
            "whisper_value": "Q4营收 $375亿",  # 更新的私下预期
            "actual_value": None,
            "gap_direction": "BEAT",
            "gap_magnitude": 5.0,
            "evidence_text": "摩根士丹利同样认为 NVDA Q4 将超预期",
            "confidence": 0.80,
            "source_file": "test_v2.md"
        }
    ]

    # 初始化存储器
    storage = HyperEdgeStorage(driver=driver)

    # 第一次存储
    print("🔄 第一次存储（CREATE）...")
    storage.store_hyperedges([test_facts[0]])

    # 查询验证
    with driver.session() as session:
        result = session.run("""
            MATCH (he:HyperEdge {uid: 'NVDA_EXPECTATION_GAP_2024Q4'})
            RETURN he.occurrence_count AS count,
                   he.whisper_value AS whisper,
                   he.consensus_value AS consensus
        """)
        record = result.single()
        if record:
            print(f"   ✅ HyperEdge 已创建: occurrence_count={record['count']}, whisper={record['whisper']}")
        else:
            print(f"   ❌ HyperEdge 创建失败")

    # 第二次存储（测试 MERGE 逻辑折叠）
    print("\n🔄 第二次存储（MERGE 折叠）...")
    storage.store_hyperedges([test_facts[1]])

    # 查询验证
    with driver.session() as session:
        result = session.run("""
            MATCH (he:HyperEdge {uid: 'NVDA_EXPECTATION_GAP_2024Q4'})
            OPTIONAL MATCH (he)-[:HAS_EVIDENCE]->(ev:Evidence)
            RETURN he.occurrence_count AS count,
                   he.whisper_value AS whisper,
                   COUNT(ev) AS evidence_count
        """)
        record = result.single()
        if record:
            print(f"   ✅ HyperEdge 已折叠: occurrence_count={record['count']} (期望2)")
            print(f"   ✅ whisper_value={record['whisper']} (应更新为 $375亿)")
            print(f"   ✅ evidence_count={record['evidence_count']} (期望2)")

            if record['count'] == 2 and record['evidence_count'] == 2:
                print("\n   ✅ 逻辑折叠测试通过！")
            else:
                print("\n   ⚠️  折叠逻辑可能有问题")
        else:
            print(f"   ❌ HyperEdge 查询失败")

    # 清理测试数据
    print("\n🧹 清理测试数据...")
    with driver.session() as session:
        session.run("""
            MATCH (he:HyperEdge {uid: 'NVDA_EXPECTATION_GAP_2024Q4'})
            OPTIONAL MATCH (he)-[:HAS_EVIDENCE]->(ev:Evidence)
            DETACH DELETE he, ev
        """)
    print("   ✅ 测试数据已清理")

    driver.close()

    print("\n" + "="*80)
    print("✅ Neo4j 存储测试完成")
    print("="*80 + "\n")


# ============================================
# 测试 4: 端到端工作流
# ============================================

def test_end_to_end():
    """测试端到端工作流（提取 + 存储）"""
    print("\n" + "="*80)
    print("📊 测试 4: 端到端工作流（提取 + 存储）")
    print("="*80 + "\n")

    # 模拟完整文档
    test_text = """
    台积电（TSMC）2026年扩产计划分析报告

    **产能瓶颈更新**

    根据供应链调研，台积电 CoWoS-L 先进封装产能在 2026Q1 将达到月产能 5 万片，
    环比 2025Q4 增长约 30%。然而，这仍然无法满足 NVIDIA GB200 和 AMD MI300 的
    需求。预计 CoWoS 产能瓶颈将持续至 2026Q2。

    目前台积电已将产能分配优先级设定为：Apple > NVIDIA > AMD。

    **业绩预期**

    华尔街一致预期台积电 FY2026 营收为 $850亿，但高盛内部私下预期可能达到 $900亿，
    主要驱动因素是 N2 制程的超预期采用率。
    """

    entities = [
        {"name": "TSMC", "type": "Company"},
        {"name": "NVIDIA", "type": "Company"}
    ]

    # 连接 Neo4j
    NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
    NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

    try:
        driver = GraphDatabase.driver(
            NEO4J_URI,
            auth=(NEO4J_USER, NEO4J_PASSWORD) if NEO4J_PASSWORD else None
        )
        print("✅ Neo4j 连接成功\n")
    except Exception as e:
        print(f"❌ Neo4j 连接失败: {e}")
        return

    # 初始化 LLM
    llm = ChatOpenAI(
        model="deepseek-chat",
        temperature=0.1,
        base_url="https://api.deepseek.com",
        api_key=os.getenv("DEEPSEEK_API_KEY")
    )

    # 初始化提取器和存储器
    extractor = HyperEdgeExtractor(llm=llm)
    storage = HyperEdgeStorage(driver=driver)

    # 提取
    print("🔍 提取超边事实...\n")
    hyperedge_facts = extractor.extract_from_text(
        text=test_text,
        entities=entities,
        source_file="test_TSMC_2026扩产计划.md"
    )

    print(f"✅ 提取到 {len(hyperedge_facts)} 个超边事实\n")

    for fact in hyperedge_facts:
        print(f"  - {fact['eid']} | {fact['slot']} | {fact['period']}")

    # 存储
    if hyperedge_facts:
        print("\n🔄 存储到 Neo4j...\n")
        storage.store_hyperedges(hyperedge_facts)

        # 验证
        with driver.session() as session:
            result = session.run("""
                MATCH (he:HyperEdge)
                WHERE he.eid = 'TSMC'
                RETURN he.uid AS uid, he.slot AS slot, he.occurrence_count AS count
                ORDER BY he.created_at DESC
                LIMIT 5
            """)

            print("✅ Neo4j 中的 TSMC 超边:\n")
            for record in result:
                print(f"  - {record['uid']} (count: {record['count']})")

    driver.close()

    print("\n" + "="*80)
    print("✅ 端到端工作流测试完成")
    print("="*80 + "\n")


# ============================================
# 主函数
# ============================================

def main():
    """运行所有测试"""
    print("\n" + "🚀" + "="*78 + "🚀")
    print("   Phase 4.5 HyperEdge Extraction 测试套件")
    print("   测试核心链主识别、槽位提取、Neo4j 存储")
    print("🚀" + "="*78 + "🚀")

    tests = [
        ("核心链主识别", test_master_entity_detection),
        ("槽位提取", test_slot_extraction),
        ("Neo4j 存储", test_neo4j_storage),
        ("端到端工作流", test_end_to_end)
    ]

    print("\n可用测试:")
    for i, (name, _) in enumerate(tests, 1):
        print(f"   {i}. {name}")

    print("\n请选择测试 (输入数字 1-4，或 'all' 运行全部):")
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
        print("\n❌ 无效选择，默认运行测试 1（核心链主识别）")
        test_master_entity_detection()

    print("\n" + "="*80)
    print("✅ 测试完成!")
    print("="*80 + "\n")


if __name__ == "__main__":
    main()
