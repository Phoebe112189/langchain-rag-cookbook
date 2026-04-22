"""
主入口：架构转换与增量同步
用途：替代手动运行 align.cypher，实现程序驱动的增量同步
"""

import sys
import argparse
from pathlib import Path
from migrate_align_to_db import AlignCypherMigrator
from incremental_sync import IncrementalSyncScheduler
from dynamic_topology import TopologyEngine
from record_manager import RecordManager

def run_initial_migration():
    """步骤1: 初始化迁移 - 从 align.cypher 导入黄金映射"""
    print("\n" + "=" * 70)
    print("步骤 1: 初始化迁移（从 align.cypher 导入黄金映射）")
    print("=" * 70 + "\n")
    
    migrator = AlignCypherMigrator()
    stats = migrator.run_migration()
    
    # 导出黄金映射表
    migrator.export_golden_mappings()
    
    return stats


def apply_core_topology():
    """步骤2: 应用核心拓扑关系"""
    print("\n" + "=" * 70)
    print("步骤 2: 应用核心拓扑关系")
    print("=" * 70 + "\n")
    
    manager = RecordManager()
    engine = TopologyEngine(record_manager=manager)
    
    print("📊 核心拓扑模板概览:")
    for category, relations in engine.core_templates.items():
        print(f"  - {category}: {len(relations)} 条关系")
    
    print("\n正在应用核心拓扑到 Neo4j...")
    engine.apply_core_topology()
    
    return len([rel for rels in engine.core_templates.values() for rel in rels])


def run_incremental_sync(limit: int = None):
    """步骤3: 运行增量同步"""
    print("\n" + "=" * 70)
    print("步骤 3: 运行增量同步")
    print("=" * 70 + "\n")
    
    scheduler = IncrementalSyncScheduler()
    
    # 如果指定了限制，修改解析逻辑
    if limit:
        print(f"ℹ️  限制处理前 {limit} 个待审查实体")
        # TODO: 实现限制逻辑
    
    stats = scheduler.run_incremental_sync()
    
    return stats


def verify_sync():
    """步骤4: 验证同步结果"""
    print("\n" + "=" * 70)
    print("步骤 4: 验证同步结果")
    print("=" * 70 + "\n")
    
    manager = RecordManager()
    
    # 查询 SQLite 中的实体数量
    cursor = manager.conn.execute("SELECT COUNT(*) FROM entity_registry")
    sqlite_count = cursor.fetchone()[0]
    print(f"✅ RecordManager 中的实体数量: {sqlite_count}")
    
    # 测试查询几个关键实体
    test_entities = ["TSMC", "Goldman Sachs", "NVIDIA", "台积电", "SK Hynix"]
    print("\n🔍 测试实体查询:")
    for name in test_entities:
        eid = manager.get_eid_by_name(name)
        status = "✅" if eid else "❌"
        print(f"  {status} {name} → {eid}")
    
    # 查询 Neo4j 中的实体数量
    engine = TopologyEngine(record_manager=manager)
    with engine.neo4j_driver.session() as session:
        result = session.run("MATCH (n:Entity) RETURN count(n) as count")
        neo4j_count = result.single()["count"]
        print(f"\n✅ Neo4j 中的实体数量: {neo4j_count}")
        
        # 查询关系数量
        result = session.run("MATCH ()-[r]->() RETURN count(r) as count")
        rel_count = result.single()["count"]
        print(f"✅ Neo4j 中的关系数量: {rel_count}")
    
    return {
        "sqlite_count": sqlite_count,
        "neo4j_count": neo4j_count,
        "relationship_count": rel_count
    }


def main():
    parser = argparse.ArgumentParser(description="架构转换与增量同步主程序")
    parser.add_argument(
        "--mode",
        choices=["init", "sync", "verify", "full"],
        default="full",
        help="运行模式: init(仅迁移), sync(仅同步), verify(仅验证), full(完整流程)"
    )
    parser.add_argument(
        "--limit",
        type=int,
        help="限制处理的待审查实体数量（可选）"
    )
    parser.add_argument(
        "--skip-migration",
        action="store_true",
        help="跳过初始迁移（如果已经迁移过）"
    )
    
    args = parser.parse_args()
    
    print("\n" + "=" * 70)
    print("🚀 架构转换与增量同步系统")
    print("=" * 70)
    print(f"运行模式: {args.mode}")
    if args.limit:
        print(f"实体限制: {args.limit}")
    print("=" * 70 + "\n")
    
    try:
        # 检查必要文件
        required_files = ["entity_review_list.md", "align.cypher"]
        for file in required_files:
            if not Path(file).exists():
                print(f"❌ 找不到必需文件: {file}")
                sys.exit(1)
        
        results = {}
        
        # 完整流程或初始化模式
        if args.mode in ["full", "init"] and not args.skip_migration:
            migration_stats = run_initial_migration()
            results["migration"] = migration_stats
            
            topology_count = apply_core_topology()
            results["topology_relations"] = topology_count
        
        # 完整流程或同步模式
        if args.mode in ["full", "sync"]:
            sync_stats = run_incremental_sync(limit=args.limit)
            results["sync"] = sync_stats
        
        # 完整流程或验证模式
        if args.mode in ["full", "verify"]:
            verify_stats = verify_sync()
            results["verify"] = verify_stats
        
        # 输出最终报告
        print("\n" + "=" * 70)
        print("📊 最终报告")
        print("=" * 70 + "\n")
        
        if "migration" in results:
            print("迁移统计:")
            print(f"  - 总计: {results['migration']['total']}")
            print(f"  - 成功: {results['migration']['success']}")
            print(f"  - 跳过: {results['migration']['skipped']}")
            print()
        
        if "topology_relations" in results:
            print(f"核心拓扑关系: {results['topology_relations']} 条\n")
        
        if "sync" in results:
            print("增量同步统计:")
            print(f"  - 已存在实体校验: {results['sync'].get('existing_verified', 0)}")
            print(f"  - 已存在实体变更: {results['sync'].get('existing_changed', 0)}")
            print(f"  - 新增待审查实体: {results['sync'].get('new_pending', 0)}")
            print(f"  - 新增关系: {results['sync'].get('new_relationships', 0)}")
            print(f"  - 同步时间: {results['sync'].get('timestamp', 'N/A')}")
            print()
        
        if "verify" in results:
            print("验证统计:")
            print(f"  - SQLite 实体数: {results['verify']['sqlite_count']}")
            print(f"  - Neo4j 实体数: {results['verify']['neo4j_count']}")
            print(f"  - Neo4j 关系数: {results['verify']['relationship_count']}")
            print()
        
        print("=" * 70)
        print("✅ 所有步骤完成！系统已从'手动脚本'进化为'程序驱动增量同步'")
        print("=" * 70)
        
        print("\n📝 后续操作:")
        print("1. 查看同步状态: cat sync_state.json")
        print("2. 在 Neo4j Browser 中验证: MATCH (n:Entity) RETURN n LIMIT 25")
        print("3. 查询特定实体: MATCH (n {eid: 'TSM_US'}) RETURN n")
        print("4. 查看关系: MATCH (a)-[r]->(b) RETURN a.eid, type(r), b.eid LIMIT 50")
        
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
