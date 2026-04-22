from neo4j import GraphDatabase
import os
from dotenv import load_dotenv

load_dotenv()

# 根据你的情况，auth 设为 None (因为你关了验证)
uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
driver = GraphDatabase.driver(uri, auth=None) 

def check_graph():
    with driver.session() as session:
        # 1. 检查节点总数
        count = session.run("MATCH (n) RETURN count(n) as count").single()["count"]
        print(f"📊 Neo4j 总节点数: {count}")
        
        # 2. 检查最新的产业链关系
        print("\n🕸️ 最新同步的 5 条实体关系:")
        result = session.run("""
            MATCH (s)-[r]->(t) 
            RETURN s.name as source, type(r) as rel, t.name as target, r.logic as logic
            LIMIT 5
        """)
        for record in result:
            print(f"  [{record['source']}] --({record['rel']})--> [{record['target']}]")
            print(f"  💡 逻辑: {record['logic']}\n")

if __name__ == "__main__":
    check_graph()
    driver.close()