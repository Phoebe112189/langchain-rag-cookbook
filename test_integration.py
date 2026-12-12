"""
集成测试：验证完整的架构转换闭环
"""

import os
import sqlite3
from pathlib import Path
from record_manager import RecordManager
from dynamic_topology import TopologyEngine
from incremental_sync import IncrementalSyncScheduler

def test_record_manager():
    """测试 RecordManager 基本功能"""
    print("=" * 60)
    print("测试 1: RecordManager 实体注册")
    print("=" * 60)
    
    manager = RecordManager(db_path="test_entity_identity.db")
    
    # 测试1: 注册新实体
    tsmc_record = manager.register_entity(
        source_id="test:1",
        names=["TSMC", "台积电", "Taiwan Semiconductor", "2330.TW", "TSM"],
        context="全球最大的晶圆代工厂",
        force_eid="TSM_US"
    )
    print(f"✅ 注册 TSMC: {tsmc_record.eid}")
    assert tsmc_record.eid == "TSM_US"
    
    # 测试2: 查询 EID
    eid = manager.get_eid_by_name("台积电")
    print(f"✅ 查询 '台积电': {eid}")
    assert eid == "TSM_US"
    
    # 测试3: 重复注册（应返回相同 EID）
    tsmc_record2 = manager.register_entity(
        source_id="test:2",
        names=["台积电", "TSM"],
        context="重复测试"
    )
    print(f"✅ 重复注册: {tsmc_record2.eid}")
    assert tsmc_record2.eid == tsmc_record.eid
    
    # 清理
    Path("test_entity_identity.db").unlink(missing_ok=True)
    print("✅ RecordManager 测试通过\n")


def test_cypher_syntax_validation():
    """测试 Cypher 语法校验"""
    print("=" * 60)
    print("测试 2: Cypher 语法校验")
    print("=" * 60)
    
    scheduler = IncrementalSyncScheduler()
    
    # 测试1: 正确的语句
    valid_stmt = "MERGE (m:Entity {eid: 'TEST'}) SET m.name = 'Test';"
    result = scheduler._validate_cypher_syntax(valid_stmt)
    print(f"✅ 有效语句: {result}")
    assert result == True
    
    # 测试2: 缺少分号
    invalid_stmt1 = "MERGE (m:Entity {eid: 'TEST'})"
    result = scheduler._validate_cypher_syntax(invalid_stmt1)
    print(f"✅ 缺少分号: {result}")
    assert result == False
    
    # 测试3: 包含 DELETE
    invalid_stmt2 = "MATCH (n) DELETE n;"
    result = scheduler._validate_cypher_syntax(invalid_stmt2)
    print(f"✅ 危险操作: {result}")
    assert result == False
    
    print("✅ Cypher 语法校验测试通过\n")


def test_parse_md_entities():
    """测试 Markdown 解析"""
    print("=" * 60)
    print("测试 3: Markdown 表格解析")
    print("=" * 60)
    
    scheduler = IncrementalSyncScheduler()
    
    # 解析实际的 entity_review_list.md
    entities = scheduler._parse_md_entities()
    
    print(f"✅ 解析到 {len(entities)} 个实体")
    
    # 检查是否有已存在实体
    existing = [e for e in entities if e.get('status') == '✅ 已存在']
    pending = [e for e in entities if e.get('status') == '❓ 待审查']
    
    print(f"  - 已存在实体: {len(existing)}")
    print(f"  - 待审查实体: {len(pending)}")
    
    # 显示前5个已存在实体
    print("\n前5个已存在实体:")
    for i, entity in enumerate(existing[:5]):
        print(f"  {i+1}. {entity.get('name')} → {entity.get('ticker')} ({entity.get('weight')})")
    
    # 显示前5个待审查实体
    print("\n前5个待审查实体:")
    for i, entity in enumerate(pending[:5]):
        print(f"  {i+1}. {entity.get('name')} (权重: {entity.get('weight')})")
    
    assert len(entities) > 0
    print("\n✅ Markdown 解析测试通过\n")


def test_migration():
    """测试 align.cypher 迁移"""
    print("=" * 60)
    print("测试 4: align.cypher 迁移")
    print("=" * 60)
    
    from migrate_align_to_db import AlignCypherMigrator
    
    migrator = AlignCypherMigrator()
    
    # 提取实体
    entities = migrator.extract_entity_mappings()
    print(f"✅ 从 align.cypher 提取到 {len(entities)} 个实体")
    
    # 显示前5个实体
    print("\n前5个实体:")
    for i, entity in enumerate(entities[:5]):
        print(f"  {i+1}. {entity['eid']} - {entity['canonical_name']} ({len(entity['all_names'])} 个别名)")
    
    assert len(entities) > 0
    print("\n✅ 迁移测试通过\n")


def test_full_sync_dry_run():
    """测试完整同步（干运行模式）"""
    print("=" * 60)
    print("测试 5: 完整增量同步（干运行）")
    print("=" * 60)
    
    scheduler = IncrementalSyncScheduler()
    
    # 解析实体
    entities = scheduler._parse_md_entities()
    print(f"✅ 解析到 {len(entities)} 个实体")
    
    # 计算 Hash
    hashes = [scheduler._compute_entity_hash(e) for e in entities]
    unique_hashes = set(hashes)
    print(f"✅ 唯一 Hash 数量: {len(unique_hashes)}")
    
    # 检查 Hash 冲突
    if len(hashes) != len(unique_hashes):
        print(f"⚠️ 检测到 {len(hashes) - len(unique_hashes)} 个 Hash 冲突")
    
    print("\n✅ 干运行测试通过\n")


def verify_environment():
    """验证环境变量配置"""
    print("=" * 60)
    print("环境验证")
    print("=" * 60)
    
    required_vars = [
        "ANTHROPIC_API_KEY",
        "NEO4J_PASSWORD"
    ]
    
    missing = []
    for var in required_vars:
        value = os.getenv(var)
        if value:
            masked = value[:10] + "***" if len(value) > 10 else "***"
            print(f"✅ {var}: {masked}")
        else:
            print(f"❌ {var}: 未设置")
            missing.append(var)
    
    optional_vars = ["NEO4J_URI", "NEO4J_USER"]
    for var in optional_vars:
        value = os.getenv(var)
        print(f"ℹ️  {var}: {value if value else '使用默认值'}")
    
    if missing:
        print(f"\n⚠️ 缺少必需的环境变量: {', '.join(missing)}")
        return False
    
    print("\n✅ 环境配置验证通过\n")
    return True


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("🚀 开始集成测试")
    print("=" * 60 + "\n")
    
    # 验证环境
    if not verify_environment():
        print("❌ 环境配置不完整，跳过测试")
        exit(1)
    
    try:
        # 运行测试
        test_record_manager()
        test_cypher_syntax_validation()
        test_parse_md_entities()
        test_migration()
        test_full_sync_dry_run()
        
        print("=" * 60)
        print("✅ 所有测试通过！")
        print("=" * 60)
        
        print("\n下一步:")
        print("1. 运行迁移脚本: python migrate_align_to_db.py")
        print("2. 运行增量同步: python main.py")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        exit(1)
