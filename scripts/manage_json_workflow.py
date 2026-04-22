"""
JSON 元数据工作流管理器 (Manage JSON Workflow)
负责扫描根目录 JSON，区分“待处理”与“已完成”，并执行双库同步与归档。
"""
import os
import json
import glob
import logging
import shutil
import time
from datetime import datetime
from dotenv import load_dotenv

# 导入现有的同步逻辑
try:
    from scripts.sync_to_graph import sync_to_neo4j, get_file_hash, normalize_name, extract_year, find_match, get_db_sources
    import psycopg2
    from psycopg2.extras import RealDictCursor
    from neo4j import GraphDatabase
    IMPORT_SUCCESS = True
except ImportError as e:
    print(f"❌ 导入依赖失败: {e}")
    IMPORT_SUCCESS = False

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

load_dotenv()

# 目录配置
DOCUMENTS_ROOT = "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/"
PROCESSED_METADATA_DIR = os.path.join(DOCUMENTS_ROOT, "processed_metadata")
DATABASE_URL = os.getenv("DATABASE_URL")
NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

def is_file_completed(data):
    """判定文件是否已完成标注"""
    if not data:
        return False
    
    # 检查状态标签
    if data.get("status") == "pending_manual_process":
        return False
    
    # 检查关键内容
    entities = data.get("entities", [])
    relations = data.get("relations", [])
    
    # 只要有任何有效的实体或关系，且不是空的，就视为已完成
    if len(entities) > 0 or len(relations) > 0:
        # 进一步检查第一个实体是否只是占位符 (可选)
        return True
        
    return False

def get_safe_archive_path(filename):
    """处理重名冲突，返回带时间戳的备份路径"""
    base_path = os.path.join(PROCESSED_METADATA_DIR, filename)
    if not os.path.exists(base_path):
        return base_path
    
    # 如果已存在，生成带时间戳的文件名
    name, ext = os.path.splitext(filename)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return os.path.join(PROCESSED_METADATA_DIR, f"{name}_{timestamp}{ext}")

def manage_workflow():
    if not IMPORT_SUCCESS:
        return

    # 1. 连接数据库
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor(cursor_factory=RealDictCursor)
        db_sources = get_db_sources(cur)
        logging.info(f"✅ 已连接数据库，加载了 {len(db_sources)} 条源路径")
    except Exception as e:
        logging.error(f"❌ 数据库连接失败: {e}")
        return

    # 尝试 Neo4j
    neo4j_driver = None
    try:
        auth = (NEO4J_USER, NEO4J_PASSWORD) if NEO4J_PASSWORD else None
        neo4j_driver = GraphDatabase.driver(NEO4J_URI, auth=auth)
        with neo4j_driver.session() as session:
            session.run("RETURN 1")
        logging.info("✅ Neo4j 已就绪")
    except:
        logging.warning("⚠️ Neo4j 未就绪，将仅执行 Supabase 同步")

    # 2. 遍历 JSON 文件
    json_files = glob.glob(os.path.join(DOCUMENTS_ROOT, "*.json"))
    if not json_files:
        logging.info("📭 documents/ 根目录下没有发现 JSON 文件。")
        return

    os.makedirs(PROCESSED_METADATA_DIR, exist_ok=True)
    
    stats = {"processed": 0, "pending": 0, "errors": 0}

    for json_path in json_files:
        filename = os.path.basename(json_path)
        
        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except Exception as e:
            logging.error(f"❌ 无法读取 {filename}: {e}")
            stats["errors"] += 1
            continue

        # 3. 判定状态
        if not is_file_completed(data):
            print(f"⏳ [等待中] 文件 {filename} 尚未标注或标记为待处理。")
            stats["pending"] += 1
            continue

        # 4. 执行同步 (逻辑同 sync_to_graph.py)
        logging.info(f"🚀 [同步中] 发现已标注文件: {filename}")
        
        json_year = extract_year(filename)
        match_source, score, _ = find_match(filename, json_year, db_sources)
        
        if not match_source or score < 0.8:
            logging.warning(f"⚠️  跳过 {filename}: 无法在数据库中找到匹配的源文件 (相似度: {score:.2f})")
            continue

        try:
            # A. 同步到 Supabase
            update_payload = {
                'entities': data.get('entities', []),
                'relations': data.get('relations', [])
            }
            cur.execute("""
                UPDATE langchain_pg_embedding 
                SET cmetadata = cmetadata || %s::jsonb 
                WHERE cmetadata->>'source' = %s
            """, (json.dumps(update_payload), match_source))
            
            if cur.rowcount > 0:
                conn.commit()
                
                # B. 同步到 Neo4j
                if neo4j_driver:
                    try:
                        sync_to_neo4j(data.get('entities', []), data.get('relations', []), neo4j_driver)
                    except Exception as ne:
                        logging.warning(f"   Neo4j 同步失败: {ne}")

                # C. 归档 (处理重名)
                archive_path = get_safe_archive_path(filename)
                shutil.move(json_path, archive_path)
                logging.info(f"   ✅ 同步成功并归档至: {os.path.basename(archive_path)}")
                stats["processed"] += 1
            else:
                conn.rollback()
                logging.warning(f"   ❌ 同步失败: 数据库中找不到 source {match_source}")

        except Exception as e:
            conn.rollback()
            logging.error(f"   🔥 同步过程出错: {e}")
            stats["errors"] += 1

    # 汇总
    print("\n" + "="*50)
    print(f"📊 工作流处理完毕汇总：")
    print(f"   ✅ 已同步并归档: {stats['processed']}")
    print(f"   ⏳ 原地保留(待标注): {stats['pending']}")
    print(f"   ❌ 处理出错: {stats['errors']}")
    print("="*50)

    cur.close()
    conn.close()
    if neo4j_driver:
        neo4j_driver.close()

if __name__ == "__main__":
    manage_workflow()
