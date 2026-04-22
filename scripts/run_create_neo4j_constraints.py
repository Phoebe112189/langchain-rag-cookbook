#!/usr/bin/env python3
"""
执行 scripts/create_neo4j_constraints.cypher
在 Neo4j 中创建 Entity.eid 唯一约束等，消除 Cartesian Product 性能警告。
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from dotenv import load_dotenv
load_dotenv()

try:
    from neo4j import GraphDatabase
except ImportError:
    print("❌ 请先安装: pip install neo4j")
    sys.exit(1)

NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")


def main():
    if not NEO4J_PASSWORD:
        print("⚠️  NEO4J_PASSWORD 未配置，跳过 Neo4j 约束创建")
        print("   在 .env 中设置 NEO4J_PASSWORD 后可执行")
        return 0

    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
    try:
        with driver.session() as session:
            session.run("RETURN 1")
        print("✅ Neo4j 连接成功")
    except Exception as e:
        print(f"❌ Neo4j 连接失败: {e}")
        return 1

    stmts = [
        ("Entity.eid 唯一约束", """
            CREATE CONSTRAINT entity_eid_unique IF NOT EXISTS
            FOR (e:Entity) REQUIRE e.eid IS UNIQUE
        """),
        ("Entity.canonical_name 索引", """
            CREATE INDEX entity_canonical_name IF NOT EXISTS
            FOR (e:Entity) ON (e.canonical_name)
        """),
        ("Entity.type 索引", """
            CREATE INDEX entity_type IF NOT EXISTS
            FOR (e:Entity) ON (e.type)
        """),
        ("Entity.source_file 索引", """
            CREATE INDEX entity_source_file IF NOT EXISTS
            FOR (e:Entity) ON (e.source_file)
        """),
    ]

    with driver.session() as session:
        for name, cypher in stmts:
            try:
                session.run(cypher)
                print(f"   ✅ {name}")
            except Exception as e:
                err = str(e).lower()
                if "equivalent" in err or "already exists" in err or "duplicate" in err:
                    print(f"   ⏭️  {name} (已存在，跳过)")
                else:
                    print(f"   ❌ {name}: {e}")

        print("\n📋 验证:")
        for row in session.run("SHOW CONSTRAINTS"):
            print(f"   约束: {row.get('name','')} ({row.get('type','')})")
        for row in session.run("SHOW INDEXES"):
            print(f"   索引: {row.get('name','')}")

    driver.close()
    print("\n✅ create_neo4j_constraints 执行完成")
    return 0


if __name__ == "__main__":
    sys.exit(main())
