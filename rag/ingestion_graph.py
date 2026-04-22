# 伪代码：在你的新 ingestion 脚本中实现
def import_docetl_to_neo4j(json_data):
    # 1. 连接 Neo4j (你可以参考 tagblueprint.md 中的标准化逻辑)
    # 2. 遍历 DocETL 提取的 entities
    for entity in json_data['entities']:
        # 使用 MERGE 保证唯一性
        query = "MERGE (e:Entity {name: $name}) SET e.type = $type"
        session.run(query, name=entity['name'], type=entity['type'])
        
    # 3. 遍历 relations
    for rel in json_data['relations']:
        query = """
        MATCH (a:Entity {name: $source}), (b:Entity {name: $target})
        MERGE (a)-[r:RELATION {type: $rel_type}]->(b)
        """
        session.run(query, source=rel['source'], target=rel['target'], rel_type=rel['type'])