import os
from neo4j import GraphDatabase
from dotenv import load_dotenv

load_dotenv()

class ConflictDetector:
    def __init__(self):
        uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
        self.driver = GraphDatabase.driver(uri, auth=None)

    def close(self):
        self.driver.close()

    def find_conflicts(self, variance_threshold=0.1):
        query = """
        MATCH (s:Entity)-[r1]->(t:Entity)
        MATCH (s)-[r2]->(t)
        WHERE id(r1) < id(r2) 
          AND r1.year = r2.year 
          AND type(r1) = type(r2)
          AND r1.numeric_value IS NOT NULL 
          AND r2.numeric_value IS NOT NULL
        WITH s, t, r1, r2, 
             abs(r1.numeric_value - r2.numeric_value) / r1.numeric_value AS diff
        WHERE diff > $threshold
        RETURN s.name as company, t.name as metric, r1.year as year,
               r1.value as v1, r1.logic as l1, 
               r2.value as v2, r2.logic as l2, diff
        """
        with self.driver.session() as session:
            results = session.run(query, threshold=variance_threshold)
            conflicts = [record for record in results]
            return conflicts

if __name__ == "__main__":
    detector = ConflictDetector()
    conflicts = detector.find_conflicts()
    
    if not conflicts:
        print("✅ 未检测到明显的逻辑冲突。")
    else:
        print(f"⚠️ 警告：检测到 {len(conflicts)} 处逻辑冲突！")
        for c in conflicts:
            print(f"\n[公司: {c['company']} | 指标: {c['metric']} | 年份: {c['year']}]")
            print(f"观点 A: {c['v1']} | 逻辑: {c['l1']}")
            print(f"观点 B: {c['v2']} | 逻辑: {c['l2']}")
            print(f"偏差率: {c['diff']:.2%}")
    detector.close()