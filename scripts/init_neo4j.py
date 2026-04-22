"""
Neo4j 图数据库初始化脚本
创建约束、索引和基础架构
"""
from neo4j import GraphDatabase
import os
from dotenv import load_dotenv

load_dotenv()

NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

def init_neo4j_schema():
    """初始化 Neo4j 数据库架构"""
    
    try:
        # 支持无密码模式（auth_enabled=false）
        auth = (NEO4J_USER, NEO4J_PASSWORD) if NEO4J_PASSWORD else None
        driver = GraphDatabase.driver(NEO4J_URI, auth=auth)
        auth_mode = "with authentication" if NEO4J_PASSWORD else "without authentication (auth disabled)"
        print(f"✅ 成功连接到 Neo4j: {NEO4J_URI} ({auth_mode})")
        
        with driver.session() as session:
            # 1. 创建唯一性约束
            print("\n📋 创建唯一性约束...")
            session.run("""
                CREATE CONSTRAINT entity_unique IF NOT EXISTS
                FOR (e:Entity) REQUIRE (e.name, e.type) IS UNIQUE
            """)
            print("   ✅ Entity (name, type) 唯一性约束已创建")

            # EID 唯一性约束（Phase 2 Identity Closure）
            session.run("""
                CREATE CONSTRAINT entity_eid_unique IF NOT EXISTS
                FOR (e:Entity) REQUIRE e.eid IS UNIQUE
            """)
            print("   ✅ Entity.eid 唯一性约束已创建")

            # 2. 创建索引
            print("\n📋 创建索引...")
            session.run("""
                CREATE INDEX entity_name IF NOT EXISTS
                FOR (e:Entity) ON (e.name)
            """)
            print("   ✅ Entity.name 索引已创建")

            session.run("""
                CREATE INDEX entity_type IF NOT EXISTS
                FOR (e:Entity) ON (e.type)
            """)
            print("   ✅ Entity.type 索引已创建")

            session.run("""
                CREATE INDEX entity_canonical_name IF NOT EXISTS
                FOR (e:Entity) ON (e.canonical_name)
            """)
            print("   ✅ Entity.canonical_name 索引已创建")

            session.run("""
                CREATE INDEX entity_source_file IF NOT EXISTS
                FOR (e:Entity) ON (e.source_file)
            """)
            print("   ✅ Entity.source_file 索引已创建")

            # 3. 验证架构
            print("\n📋 验证数据库架构...")
            constraints = session.run("SHOW CONSTRAINTS").data()
            indexes = session.run("SHOW INDEXES").data()

            print(f"\n   约束数量: {len(constraints)}")
            for c in constraints:
                print(f"   - {c.get('name', 'unnamed')}: {c.get('type', 'unknown')}")

            print(f"\n   索引数量: {len(indexes)}")
            for idx in indexes:
                print(f"   - {idx.get('name', 'unnamed')}: {idx.get('type', 'unknown')}")

            # 4. 显示当前数据统计
            print("\n📊 当前数据统计...")
            stats = session.run("""
                MATCH (e:Entity)
                RETURN count(e) as node_count
            """).single()

            rel_stats = session.run("""
                MATCH ()-[r]->()
                RETURN count(r) as rel_count
            """).single()

            print(f"   节点数: {stats['node_count'] if stats else 0}")
            print(f"   关系数: {rel_stats['rel_count'] if rel_stats else 0}")

            # 5. 显示关系类型分布与属性覆盖
            print("\n📊 关系类型分布...")
            rel_type_stats = session.run("""
                MATCH ()-[r]->()
                RETURN type(r) AS rel_type, count(r) AS cnt
                ORDER BY cnt DESC
            """).data()
            for rt in rel_type_stats:
                print(f"   - {rt['rel_type']}: {rt['cnt']}")

            print("\n📊 关系属性覆盖率（evidence/confidence）...")
            coverage = session.run("""
                MATCH ()-[r]->()
                WITH count(r) AS total,
                     count(r.evidence) AS has_evidence,
                     count(r.confidence) AS has_confidence
                RETURN total, has_evidence, has_confidence,
                       CASE WHEN total > 0 THEN round(100.0 * has_evidence / total) ELSE 0 END AS evidence_pct,
                       CASE WHEN total > 0 THEN round(100.0 * has_confidence / total) ELSE 0 END AS confidence_pct
            """).single()
            if coverage:
                print(f"   总关系数: {coverage['total']}")
                print(f"   evidence 覆盖: {coverage['has_evidence']}/{coverage['total']} ({coverage['evidence_pct']}%)")
                print(f"   confidence 覆盖: {coverage['has_confidence']}/{coverage['total']} ({coverage['confidence_pct']}%)")
            
        driver.close()
        print("\n✅ Neo4j 架构初始化完成！")
        print("\n下一步:")
        print("  1. 运行同步脚本: python3 scripts/sync_to_graph.py")
        print("  2. 访问 Neo4j Browser: http://localhost:7474")
        print("  3. 查看验证指南: scripts/NEO4J_SETUP_GUIDE.md")
        
    except Exception as e:
        print(f"\n❌ 初始化失败: {e}")
        print("\n请检查:")
        print("  1. Neo4j 是否正在运行")
        print("  2. .env 中的连接信息是否正确")
        print("  3. 是否已安装: pip install neo4j")

if __name__ == "__main__":
    init_neo4j_schema()
