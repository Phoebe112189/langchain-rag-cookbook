"""
元数据映射修复脚本 (Repair Metadata Mapping)
解决数据库中 nonspecific 命名 (如 full (n).md) 与语义化 JSON 文件之间的关联问题。
"""
import os
import json
import glob
import logging
import re
import psycopg2
import argparse
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
import difflib

# 尝试导入 Neo4j
try:
    from neo4j import GraphDatabase
    NEO4J_AVAILABLE = True
except ImportError:
    NEO4J_AVAILABLE = False

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

load_dotenv()

# 常量配置
DOCUMENTS_ROOT = "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/"
PROCESSED_METADATA_DIR = os.path.join(DOCUMENTS_ROOT, "processed_metadata")
DATABASE_URL = os.getenv("DATABASE_URL")

# Neo4j 配置
NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

def connect_db():
    return psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)

def get_neo4j_driver():
    if not NEO4J_AVAILABLE:
        return None
    try:
        auth = (NEO4J_USER, NEO4J_PASSWORD) if NEO4J_PASSWORD else None
        driver = GraphDatabase.driver(NEO4J_URI, auth=auth)
        with driver.session() as session:
            session.run("RETURN 1")
        return driver
    except Exception as e:
        logging.warning(f"Neo4j 连接失败: {e}")
        return None

def sync_to_neo4j(entities, relations, driver):
    """同步到 Neo4j 逻辑（复用自 sync_to_graph.py）"""
    if not driver:
        return
    with driver.session() as session:
        for entity in entities:
            session.run("MERGE (e:Entity {name: $name, type: $type})", 
                        name=entity.get('name'), type=entity.get('type'))
        for rel in relations:
            source = rel.get('source')
            target = rel.get('target')
            rel_type = rel.get('type', 'RELATED_TO').upper().replace(' ', '_')
            props = rel.get('properties', {})
            session.run(f"""
                MATCH (s:Entity {{name: $source}}), (t:Entity {{name: $target}})
                MERGE (s)-[r:{rel_type}]->(t)
                SET r = $props
            """, source=source, target=target, props=props)

def repair_mapping(apply=False):
    conn = connect_db()
    cur = conn.cursor()
    
    # 1. 提取数据库中类似 "full (" 的源特征
    logging.info("🧐 正在提取数据库特征 (source 包含 'full ('的记录)...")
    cur.execute("""
        SELECT DISTINCT cmetadata->>'source' as source
        FROM langchain_pg_embedding
        WHERE cmetadata->>'source' LIKE '%full (%'
    """)
    sources = [row['source'] for row in cur.fetchall()]
    
    db_features = []
    for src in sources:
        # 获取该源的前几个切片内容用于特征提取
        cur.execute("""
            SELECT document, cmetadata->'entities' as entities
            FROM langchain_pg_embedding
            WHERE cmetadata->>'source' = %s
            LIMIT 3
        """, (src,))
        chunks = cur.fetchall()
        
        # 汇总实体和文本特征
        text_sample = " ".join([c['document'][:200] for c in chunks])
        existing_entities = []
        for c in chunks:
            if c['entities']:
                existing_entities.extend([e.get('name') for e in c['entities']])
        
        db_features.append({
            'source': src,
            'text': text_sample,
            'entities': list(set(existing_entities))
        })
    
    # 2. 提取本地 JSON 特征
    json_files = glob.glob(os.path.join(PROCESSED_METADATA_DIR, "*.json"))
    json_features = []
    for jp in json_files:
        try:
            with open(jp, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            entities = [e.get('name') for e in data.get('entities', [])]
            title = data.get('company_focus', '') or os.path.basename(jp)
            
            json_features.append({
                'path': jp,
                'name': os.path.basename(jp),
                'entities': entities,
                'title': title,
                'data': data
            })
        except:
            continue

    # 3. 智能匹配
    logging.info(f"🔮 开始比对 {len(json_features)} 个 JSON 与 {len(db_features)} 个数据库源...")
    
    matches = []
    for jf in json_features:
        best_score = 0
        best_db = None
        
        for df in db_features:
            score = 0
            
            # 特征 1: 实体命中率 (权重 60)
            if jf['entities']:
                matches_count = sum(1 for e in jf['entities'] if e in df['text'] or e in df['entities'])
                score += (matches_count / len(jf['entities'])) * 60
            
            # 特征 2: 标题/焦点匹配 (权重 40)
            # 如果 JSON 文件名或标题的一部分出现在文本中
            clean_title = re.sub(r'[^\u4e00-\u9fa5a-zA-Z0-9]', '', jf['title'])
            if clean_title and clean_title in df['text']:
                score += 40
            else:
                # 模糊名字匹配
                ratio = difflib.SequenceMatcher(None, jf['name'].lower(), df['source'].lower()).ratio()
                score += ratio * 20
                
            if score > best_score:
                best_score = score
                best_db = df
        
        if best_db and best_score > 30: # 门槛分
            matches.append({
                'json': jf,
                'db_source': best_db['source'],
                'confidence': best_score
            })

    # 4. 生成报告并执行
    neo4j_driver = get_neo4j_driver() if apply else None
    
    print("\n" + "="*80)
    print(f"{'JSON 文件':<40} | {'映射到 DB Source':<20} | {'置信度'}")
    print("-" * 80)
    
    for m in sorted(matches, key=lambda x: x['confidence'], reverse=True):
        print(f"{m['json']['name']:<40} | {os.path.basename(m['db_source']):<20} | {m['confidence']:.1f}%")
        
        if apply and m['confidence'] > 70:
            logging.info(f"🛠️ 正在执行修复: {m['json']['name']} -> {m['db_source']}")
            
            # A. 更新 Supabase (注入元数据并可选更新 source)
            try:
                # 注入元数据
                update_payload = {
                    'entities': m['json']['data'].get('entities', []),
                    'relations': m['json']['data'].get('relations', [])
                }
                cur.execute("""
                    UPDATE langchain_pg_embedding 
                    SET cmetadata = cmetadata || %s::jsonb
                    WHERE cmetadata->>'source' = %s
                """, (json.dumps(update_payload), m['db_source']))
                
                # 可选：重命名数据库中的 source 为更具可读性的名称
                new_source_name = f"documents/{m['json']['name'].replace('.json', '.md')}"
                cur.execute("""
                    UPDATE langchain_pg_embedding
                    SET cmetadata = jsonb_set(cmetadata, '{source}', %s)
                    WHERE cmetadata->>'source' = %s
                """, (json.dumps(new_source_name), m['db_source']))
                
                conn.commit()
                logging.info(f"   ✅ Supabase 已更新 (影响 {cur.rowcount} 个切片)")
                
                # B. 同步 Neo4j
                if neo4j_driver:
                    sync_to_neo4j(m['json']['data'].get('entities', []), 
                                  m['json']['data'].get('relations', []), 
                                  neo4j_driver)
                    logging.info("   ✅ Neo4j 已同步")
                    
            except Exception as e:
                conn.rollback()
                logging.error(f"   ❌ 修复失败: {e}")

    if not apply:
        print("\n💡 提示: 请使用 --apply 参数正式应用这些修改。")
    
    cur.close()
    conn.close()
    if neo4j_driver:
        neo4j_driver.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="修复元数据映射问题")
    parser.add_argument("--apply", action="store_true", help="正式应用修复动作")
    args = parser.parse_args()
    
    repair_mapping(apply=args.apply)
