"""
双数据库元数据同步脚本 (Supabase + Neo4j)
支持向量检索 + 图谱关系查询的混合架构
"""
import os
import json
import glob
import logging
import re
import psycopg2
import shutil
import hashlib
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
import difflib

# 尝试导入 Neo4j（可选依赖）
try:
    from neo4j import GraphDatabase
    NEO4J_AVAILABLE = True
except ImportError:
    NEO4J_AVAILABLE = False
    logging.warning("Neo4j driver not installed. Graph sync will be skipped. Install with: pip install neo4j")

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("sync_to_graph_errors.log"),
        logging.StreamHandler()
    ]
)

load_dotenv()

# 目录配置
DOCUMENTS_ROOT = "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/"
PROCESSED_METADATA_DIR = os.path.join(DOCUMENTS_ROOT, "processed_metadata")
DATABASE_URL = os.getenv("DATABASE_URL")

# Neo4j 配置
NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

# ============================================
# 工具函数（继承自 sync_manual_metadata.py）
# ============================================

def get_file_hash(filepath):
    """计算文件内容的 MD5 哈希值，用于内容比对。"""
    hasher = hashlib.md5()
    with open(filepath, 'rb') as f:
        buf = f.read()
        hasher.update(buf)
    return hasher.hexdigest()

def normalize_name(name):
    """标准化名称：去除空格、特殊字符，转小写。"""
    base = os.path.splitext(os.path.basename(name))[0]
    if base.endswith(".metadata"):
        base = base[:-9]
    cleaned = re.sub(r'[^a-zA-Z0-9\u4e00-\u9fa5]', '', base)
    return cleaned.lower()

def extract_year(text):
    """提取 4 位年份。"""
    if not text:
        return None
    match = re.search(r'\b(20\d{2})\b', str(text))
    return match.group(1) if match else None

def get_db_sources(cur):
    """从数据库获取所有唯一的 source 路径。"""
    cur.execute("SELECT DISTINCT cmetadata->>'source' FROM langchain_pg_embedding")
    return [row["?column?"] if "?column?" in row else row["source"] for row in cur.fetchall()]

def find_match(json_name, json_year, db_sources):
    """模糊匹配逻辑。"""
    normalized_target = normalize_name(json_name)
    best_match = None
    best_score = 0
    
    for source in db_sources:
        source_filename = os.path.basename(source)
        normalized_source = normalize_name(source_filename)
        score = difflib.SequenceMatcher(None, normalized_target, normalized_source).ratio()
        if score > best_score:
            best_score = score
            best_match = source

    if best_match:
        source_year = extract_year(best_match)
        if json_year and source_year and json_year != source_year:
            return None, 0, f"日期不匹配 (JSON: {json_year}, DB: {source_year})"
            
    return best_match, best_score, None

# ============================================
# Neo4j 同步逻辑
# ============================================

def sync_to_neo4j(entities, relations, driver):
    """
    将实体和关系同步到 Neo4j 图数据库
    使用 MERGE 确保幂等性
    """
    if not NEO4J_AVAILABLE or not driver:
        return
    
    with driver.session() as session:
        # 1. 创建实体节点
        for entity in entities:
            try:
                session.run("""
                    MERGE (e:Entity {name: $name, type: $type})
                    ON CREATE SET e.created_at = timestamp()
                    ON MATCH SET e.updated_at = timestamp()
                """, name=entity.get('name'), type=entity.get('type'))
            except Exception as e:
                logging.warning(f"Failed to create entity node {entity.get('name')}: {e}")
        
        # 2. 创建关系
        for rel in relations:
            try:
                source_name = rel.get('source')
                target_name = rel.get('target')
                rel_type = rel.get('type', 'RELATED_TO').upper().replace(' ', '_')
                rel_type = re.sub(r'[^A-Z0-9_]+', '_', rel_type)
                rel_type = re.sub(r'_+', '_', rel_type).strip('_') or 'RELATED_TO'
                raw_props = rel.get('properties', {})

                # 展平关系属性：确保 evidence/confidence 为顶层字段
                rel_props = {}
                # 优先从顶层字段取 evidence/confidence
                evidence = (
                    rel.get('evidence')
                    or raw_props.get('evidence')
                    or raw_props.get('evidence_text')
                    or raw_props.get('logic')
                    or f"{source_name} {rel_type} {target_name}"
                )
                confidence = rel.get('confidence') or rel.get('confidence_rule') or raw_props.get('confidence') or raw_props.get('confidence_rule') or 0.0
                rel_props['evidence'] = str(evidence)[:500]
                rel_props['confidence'] = float(confidence) if confidence else 0.0
                rel_props['source_file'] = str(rel.get('source_file') or rel.get('file') or '')
                rel_props['raw_rel_type'] = str(rel.get('type', 'RELATED_TO'))
                # 保留其他属性
                for prop_key in ('year', 'value', 'logic'):
                    if raw_props.get(prop_key):
                        rel_props[prop_key] = str(raw_props[prop_key])

                # 确保 source 和 target 节点存在
                session.run("""
                    MERGE (source:Entity {name: $source_name})
                    MERGE (target:Entity {name: $target_name})
                """, source_name=source_name, target_name=target_name)

                # 创建关系（使用动态关系类型，顶层属性写入）
                session.run(f"""
                    MATCH (source:Entity {{name: $source_name}})
                    MATCH (target:Entity {{name: $target_name}})
                    MERGE (source)-[r:{rel_type}]->(target)
                    ON CREATE SET r += $props, r.created_at = timestamp()
                    ON MATCH SET r += $props, r.updated_at = timestamp()
                """, source_name=source_name, target_name=target_name, props=rel_props)

            except Exception as e:
                logging.warning(f"Failed to create relationship {rel.get('source')}->{rel.get('target')}: {e}")

# ============================================
# 主同步逻辑
# ============================================

def sync_metadata():
    if not DATABASE_URL:
        logging.error("未找到 DATABASE_URL 环境变量。")
        return

    # 连接 Supabase
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor(cursor_factory=RealDictCursor)
        logging.info("✅ 成功连接到 Supabase (PostgreSQL)")
    except Exception as e:
        logging.error(f"❌ Supabase 连接失败: {e}")
        return

    # 连接 Neo4j（可选）
    neo4j_driver = None
    if NEO4J_AVAILABLE:
        try:
            # 支持无密码模式（auth_enabled=false）
            auth = (NEO4J_USER, NEO4J_PASSWORD) if NEO4J_PASSWORD else None
            neo4j_driver = GraphDatabase.driver(NEO4J_URI, auth=auth)
            # 测试连接
            with neo4j_driver.session() as session:
                session.run("RETURN 1")
            auth_mode = "with authentication" if NEO4J_PASSWORD else "without authentication (auth disabled)"
            logging.info(f"✅ 成功连接到 Neo4j 图数据库 ({auth_mode})")
        except Exception as e:
            logging.warning(f"⚠️ Neo4j 连接失败（非阻塞）: {e}")
            logging.warning("将仅同步到 Supabase，跳过图数据库同步")
            neo4j_driver = None
    else:
        logging.info("ℹ️ Neo4j 驱动未安装，跳过图同步。安装命令: pip install neo4j")

    # 获取数据库源列表
    try:
        db_sources = get_db_sources(cur)
        logging.info(f"已加载 {len(db_sources)} 条数据库源路径")
    except Exception as e:
        logging.error(f"加载数据库源失败: {e}")
        conn.close()
        if neo4j_driver:
            neo4j_driver.close()
        return

    # 扫描 JSON 文件（仅根目录，增量同步）
    json_files = glob.glob(os.path.join(DOCUMENTS_ROOT, "*.json"))
    if not json_files:
        logging.info(f"在根目录 {DOCUMENTS_ROOT} 中未发现待同步的 JSON 文件")
        conn.close()
        if neo4j_driver:
            neo4j_driver.close()
        return

    logging.info(f"检测到 {len(json_files)} 个待确认文件，开始双数据库同步...")

    os.makedirs(PROCESSED_METADATA_DIR, exist_ok=True)
    total_files_processed = 0
    total_chunks_updated = 0
    total_graph_synced = 0

    for json_path in json_files:
        filename = os.path.basename(json_path)
        archive_path = os.path.join(PROCESSED_METADATA_DIR, filename)
        
        # 幂等性检查
        if os.path.exists(archive_path):
            if get_file_hash(json_path) == get_file_hash(archive_path):
                logging.info(f"⏭️ 跳过已归档项: {filename}")
                os.remove(json_path)
                continue

        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                metadata_content = json.load(f)
            
            # 智能过滤
            if not metadata_content or \
               metadata_content.get("status") == "pending_manual_process" or \
               'entities' not in metadata_content:
                continue

            # 匹配逻辑
            json_year = extract_year(filename)
            if not json_year:
                json_year = extract_year(str(metadata_content.get("company_focus", "")))
            
            match_source, score, error_msg = find_match(filename, json_year, db_sources)
            if not match_source or score < 0.85:
                logging.warning(f"⚠️ 匹配不足: {filename} (分值: {score:.2f})")
                continue

            # === 关键：双数据库同步 ===
            
            # 1. Supabase 同步（关键路径）
            update_payload = {
                'entities': metadata_content.get('entities', []),
                'relations': metadata_content.get('relations', [])
            }

            query = """
                UPDATE langchain_pg_embedding 
                SET cmetadata = cmetadata || %s::jsonb 
                WHERE cmetadata->>'source' = %s
            """
            cur.execute(query, (json.dumps(update_payload), match_source))
            
            updated_count = cur.rowcount
            if updated_count > 0:
                conn.commit()
                total_chunks_updated += updated_count
                total_files_processed += 1
                
                # 2. Neo4j 同步（可选路径）
                if neo4j_driver:
                    try:
                        sync_to_neo4j(
                            metadata_content.get('entities', []),
                            metadata_content.get('relations', []),
                            neo4j_driver
                        )
                        total_graph_synced += 1
                        logging.info(f"✅ 双库同步完成: {filename} -> {match_source} ({updated_count} 个切片)")
                    except Exception as neo4j_error:
                        logging.warning(f"⚠️ Neo4j 同步失败（非阻塞）: {neo4j_error}")
                        logging.info(f"✅ Supabase 同步成功: {filename} ({updated_count} 个切片)")
                else:
                    logging.info(f"✅ Supabase 同步完成: {filename} ({updated_count} 个切片)")
                
                # 3. 归档
                if os.path.exists(archive_path):
                    os.remove(archive_path)
                shutil.move(json_path, archive_path)
                
            else:
                conn.rollback()
                logging.warning(f"❌ 数据库未找到匹配 source: {match_source}")

        except Exception as e:
            logging.error(f"🔥 处理文件 {filename} 时发生错误: {e}")
            conn.rollback()

    # 汇总报告
    logging.info("=" * 60)
    logging.info("🎉 同步完成！")
    logging.info("=" * 60)
    logging.info(f"✅ 成功处理文件: {total_files_processed}")
    logging.info(f"📊 Supabase 更新切片: {total_chunks_updated}")
    if neo4j_driver:
        logging.info(f"🕸️ Neo4j 图同步文件: {total_graph_synced}")
    logging.info("=" * 60)
    
    cur.close()
    conn.close()
    if neo4j_driver:
        neo4j_driver.close()

if __name__ == "__main__":
    sync_metadata()
