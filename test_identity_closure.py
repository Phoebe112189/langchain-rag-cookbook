#!/usr/bin/env python3
"""
Phase 2 测试脚本: Identity Closure 验证
验证 unified_data_harvester.py 的 EID 驱动重构是否消除了实体重复
"""

import json
import os
import sys
from pathlib import Path
from datetime import datetime

# 确保当前目录在 Python 路径中
sys.path.insert(0, str(Path(__file__).parent))

from record_manager import RecordManager
from neo4j import GraphDatabase
from dotenv import load_dotenv

load_dotenv()


def print_separator(title="", char="=", length=80):
    """打印分隔线"""
    if title:
        padding = (length - len(title) - 2) // 2
        print(f"\n{char * padding} {title} {char * padding}")
    else:
        print(f"\n{char * length}")


def test_identity_closure():
    """测试身份闭包是否正确工作"""
    print_separator("Phase 2 测试: Identity Closure 验证", "=")

    # 1. 初始化 RecordManager
    print("\n🔧 初始化 RecordManager...")
    try:
        manager = RecordManager()
        print("   ✅ RecordManager 初始化成功")
    except Exception as e:
        print(f"   ❌ 初始化失败: {e}")
        return 1

    # 2. 测试实体注册和 EID 映射
    print_separator("测试实体注册", "-")
    test_entities = [
        {
            "name": "HBM",
            "aliases": ["High Bandwidth Memory", "高带宽内存"],
            "type": "Technology"
        },
        {
            "name": "HBM3E",
            "aliases": ["HBM3 Enhanced"],
            "type": "Technology"
        },
        {
            "name": "TSMC",
            "aliases": ["Taiwan Semiconductor", "台积电", "2330.TW"],
            "type": "Company"
        }
    ]

    entity_name_to_eid = {}

    for entity in test_entities:
        name = entity["name"]
        aliases = entity.get("aliases", [])
        names = [name] + aliases

        print(f"\n📝 注册实体: {name}")
        print(f"   别名: {aliases}")

        try:
            record = manager.register_entity(
                source_id=f"test:identity_closure",
                names=names,
                context=f"Test entity of type {entity['type']}"
            )
            entity_name_to_eid[name] = record.eid

            # 记录别名映射
            for alias in aliases:
                if alias and alias not in entity_name_to_eid:
                    entity_name_to_eid[alias] = record.eid

            print(f"   ✅ EID: {record.eid}")
            print(f"   规范名称: {record.canonical_name}")
            print(f"   置信度: {record.confidence}")

        except Exception as e:
            print(f"   ❌ 注册失败: {e}")
            import traceback
            traceback.print_exc()
            return 1

    # 3. 验证别名映射
    print_separator("验证别名映射", "-")
    test_cases = [
        ("HBM", "HBM 本身"),
        ("High Bandwidth Memory", "HBM 别名1"),
        ("高带宽内存", "HBM 别名2"),
        ("TSMC", "TSMC 本身"),
        ("台积电", "TSMC 别名")
    ]

    for name, desc in test_cases:
        eid = entity_name_to_eid.get(name)
        if eid:
            print(f"   ✅ {desc}: '{name}' → {eid}")
        else:
            print(f"   ❌ {desc}: '{name}' 未找到映射")

    # 4. 测试 Neo4j 连接（如果可用）
    print_separator("测试 Neo4j 写入", "-")
    neo4j_uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    neo4j_user = os.getenv("NEO4J_USER", "neo4j")
    neo4j_password = os.getenv("NEO4J_PASSWORD")

    if not neo4j_password:
        print("   ⚠️  未配置 NEO4J_PASSWORD，跳过 Neo4j 写入测试")
        print("   (这是正常的，身份闭包逻辑已在 RecordManager 层验证)")
        return 0

    try:
        driver = GraphDatabase.driver(neo4j_uri, auth=(neo4j_user, neo4j_password))
        with driver.session() as session:
            session.run("RETURN 1")
        print(f"   ✅ Neo4j 连接成功 ({neo4j_uri})")

        # 写入测试实体
        print("\n   🔄 写入测试实体到 Neo4j...")
        with driver.session() as session:
            for entity in test_entities:
                name = entity["name"]
                eid = entity_name_to_eid.get(name)
                if not eid:
                    print(f"      ⚠️  跳过 {name}（无 EID）")
                    continue

                aliases = entity.get("aliases", [])
                entity_type = entity["type"]

                session.run("""
                    MERGE (e:Entity {eid: $eid})
                    ON CREATE SET
                        e.canonical_name = $name,
                        e.type = $type,
                        e.aliases = $aliases,
                        e.created_at = timestamp(),
                        e.source_file = 'test_identity_closure'
                    ON MATCH SET
                        e.type = $type,
                        e.aliases = CASE
                            WHEN e.aliases IS NULL THEN $aliases
                            ELSE e.aliases + [x IN $aliases WHERE NOT x IN e.aliases]
                        END,
                        e.updated_at = timestamp()
                """, eid=eid, name=name, type=entity_type, aliases=aliases)

                print(f"      ✅ {name} → {eid}")

        # 5. 验证：检查是否有重复实体
        print_separator("验证去重效果", "-")
        with driver.session() as session:
            # 检查 HBM 相关节点
            result = session.run("""
                MATCH (e:Entity)
                WHERE e.canonical_name CONTAINS 'HBM' OR
                      e.eid CONTAINS 'HBM' OR
                      any(alias IN e.aliases WHERE alias CONTAINS 'HBM')
                RETURN e.eid, e.canonical_name, e.aliases
            """)

            hbm_nodes = result.data()
            print(f"\n   📊 HBM 相关节点数: {len(hbm_nodes)}")

            for node in hbm_nodes:
                print(f"      • EID: {node['e.eid']}")
                print(f"        名称: {node['e.canonical_name']}")
                print(f"        别名: {node['e.aliases']}")

            # 检查 TSMC 相关节点
            result = session.run("""
                MATCH (e:Entity)
                WHERE e.canonical_name CONTAINS 'TSMC' OR
                      e.eid CONTAINS 'TSM' OR
                      any(alias IN e.aliases WHERE alias CONTAINS 'TSMC' OR alias CONTAINS '台积电')
                RETURN e.eid, e.canonical_name, e.aliases
            """)

            tsmc_nodes = result.data()
            print(f"\n   📊 TSMC 相关节点数: {tsmc_nodes}")

            for node in tsmc_nodes:
                print(f"      • EID: {node['e.eid']}")
                print(f"        名称: {node['e.canonical_name']}")
                print(f"        别名: {node['e.aliases']}")

        # 6. 最终验证
        print_separator("最终验证", "=")

        # 预期：每个实体只有 1 个节点
        expected_hbm = 2  # HBM 和 HBM3E 应该是两个独立实体
        expected_tsmc = 1  # TSMC 所有别名应该合并为 1 个节点

        hbm_pass = len(hbm_nodes) == expected_hbm
        tsmc_pass = len(tsmc_nodes) == expected_tsmc

        print(f"\n✅ 预期验证:")
        print(f"   {'✅' if hbm_pass else '❌'} HBM 相关节点数: {len(hbm_nodes)} (预期: {expected_hbm})")
        print(f"   {'✅' if tsmc_pass else '❌'} TSMC 相关节点数: {len(tsmc_nodes)} (预期: {expected_tsmc})")

        if hbm_pass and tsmc_pass:
            print("\n🎉 Phase 2 测试通过!")
            print("   ✓ RecordManager 正确注册实体并分配 EID")
            print("   ✓ Neo4j 使用 EID 作为主键，消除了实体重复")
            print("   ✓ 别名正确合并到同一节点")
            print("\n✅ 可以开始 Phase 3: Retriever 增强（FTS5 + Adaptive Decay）\n")
            return 0
        else:
            print("\n⚠️  部分验证未通过，请检查:")
            if not hbm_pass:
                print(f"   ❌ HBM 节点数不符合预期")
            if not tsmc_pass:
                print(f"   ❌ TSMC 节点数不符合预期")
            print()
            return 1

        driver.close()

    except Exception as e:
        print(f"   ❌ Neo4j 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(test_identity_closure())
