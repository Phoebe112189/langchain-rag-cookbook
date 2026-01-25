"""
统一数据收割机 (Unified Data Harvester)
完整的数据管道编排器：MD 向量化 → JSON 元数据同步 → 双库更新 → 三向归档
"""
import os
import json
import glob
import logging
import shutil
from datetime import datetime
from pathlib import Path
from difflib import SequenceMatcher
from dotenv import load_dotenv
import psycopg2
from psycopg2.extras import RealDictCursor

# LangChain 组件
from langchain_community.document_loaders import UnstructuredMarkdownLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings
from langchain_community.vectorstores import PGVector

# Neo4j
try:
    from neo4j import GraphDatabase
    NEO4J_AVAILABLE = True
except ImportError:
    NEO4J_AVAILABLE = False
    logging.warning("Neo4j 驱动未安装，图同步将被跳过")

# RecordManager (Phase 2: Identity Closure)
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from record_manager import RecordManager

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("unified_harvester.log"),
        logging.StreamHandler()
    ]
)

load_dotenv()

# 目录配置
DOCUMENTS_ROOT = "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/"
PROCESSED_METADATA_DIR = os.path.join(DOCUMENTS_ROOT, "processed_metadata")
ORIGINAL_MD_DIR = os.path.join(DOCUMENTS_ROOT, "original_md")

# 数据库配置
DATABASE_URL = os.getenv("DATABASE_URL")
NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

# 向量化配置
NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY")
COLLECTION_NAME = "financial-kb"

# ============================================
# 工具函数
# ============================================

def normalize_filename(filename):
    """标准化文件名用于匹配（移除扩展名、特殊字符等）"""
    # 移除扩展名
    name = os.path.splitext(filename)[0]
    # 转换为小写，移除常见分隔符
    name = name.lower().replace('-', '').replace('_', '').replace(' ', '')
    # 移除常见后缀（如时间戳、ID等）
    # 这里可以根据实际情况调整
    return name

def fuzzy_match_files(json_name, md_files_list, threshold=0.6):
    """
    模糊匹配 JSON 文件名和 MD 文件名
    返回匹配度最高的 MD 文件路径，如果匹配度低于阈值则返回 None
    
    Args:
        json_name: JSON 文件名（不含路径）
        md_files_list: MD 文件路径列表
        threshold: 匹配度阈值（默认 0.6，即 60% 相似度）
    
    Returns:
        匹配的 MD 文件路径，如果未找到则返回 None
    """
    json_base = normalize_filename(json_name)
    best_match = None
    best_score = 0.0
    
    for md_path in md_files_list:
        md_name = os.path.basename(md_path)
        md_base = normalize_filename(md_name)
        
        # 使用 SequenceMatcher 计算相似度
        score = SequenceMatcher(None, json_base, md_base).ratio()
        
        if score > best_score:
            best_score = score
            best_match = md_path
    
    if best_score >= threshold:
        logging.info(f"   📎 匹配成功: {os.path.basename(json_name)} <-> {os.path.basename(best_match)} (相似度: {best_score:.2%})")
        return best_match
    else:
        logging.warning(f"   ⚠️  未找到匹配的 MD 文件: {json_name} (最高相似度: {best_score:.2%} < {threshold:.2%})")
        return None

def scan_files_recursive(directory, extension):
    """
    递归扫描目录下的所有指定扩展名文件
    
    Args:
        directory: 要扫描的目录
        extension: 文件扩展名（如 '.json' 或 '.md'）
    
    Returns:
        文件路径列表
    """
    files = []
    if not os.path.exists(directory):
        logging.warning(f"⚠️  目录不存在: {directory}")
        return files
    
    for root, dirs, filenames in os.walk(directory):
        for filename in filenames:
            if filename.endswith(extension):
                files.append(os.path.join(root, filename))
    
    return files

def get_safe_path(directory, filename):
    """处理文件名冲突，添加时间戳"""
    os.makedirs(directory, exist_ok=True)
    base_path = os.path.join(directory, filename)
    if not os.path.exists(base_path):
        return base_path
    
    name, ext = os.path.splitext(filename)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return os.path.join(directory, f"{name}_{timestamp}{ext}")

def is_file_completed(data):
    """判定 JSON 是否已完成标注"""
    if not data:
        return False
    if data.get("status") == "pending_manual_process":
        return False
    entities = data.get("entities", [])
    relations = data.get("relations", [])
    return len(entities) > 0 or len(relations) > 0

def sync_to_neo4j_with_identity(entities, relations, driver, record_manager, source_file=""):
    """
    Phase 2: EID 驱动的 Neo4j 同步（Identity Closure）

    流程:
    1. 对每个实体调用 RecordManager.register_entity() 获取 EID
    2. 构建 name → EID 映射字典
    3. 使用 MERGE (e:Entity {eid: $eid}) 写入 Neo4j（而非 name-based）
    4. 关系写入时先将 source/target 名称解析为 EID
    5. 实现别名合并（ON MATCH SET e.aliases = ...）

    Args:
        entities: 实体列表 (from JSON)
        relations: 关系列表 (from JSON)
        driver: Neo4j driver
        record_manager: RecordManager 实例
        source_file: 来源文件标识（用于 source_id）
    """
    if not driver:
        return

    entity_name_to_eid = {}

    # Phase 1: 注册所有实体，获取 EID
    logging.info(f"   🔧 开始实体身份注册（RecordManager）...")
    for entity in entities:
        name = entity.get('name')
        if not name:
            logging.warning(f"   ⚠️  跳过无名实体: {entity}")
            continue

        # 构建别名列表（如果 JSON 中提供了 aliases 字段）
        aliases = entity.get('aliases', [])
        names = [name] + aliases if aliases else [name]

        # 构建上下文（用于 LLM 理解）
        context = entity.get('description', '') or entity.get('context', '')

        try:
            # 调用 RecordManager 注册实体
            record = record_manager.register_entity(
                source_id=f"harvester:{source_file}",
                names=names,
                context=context[:500]  # 截断避免过长
            )
            entity_name_to_eid[name] = record.eid

            # 记录别名映射（用于关系解析）
            for alias in aliases:
                if alias and alias not in entity_name_to_eid:
                    entity_name_to_eid[alias] = record.eid

            logging.debug(f"      ✓ {name} → {record.eid}")
        except Exception as e:
            logging.error(f"   ❌ 实体注册失败 {name}: {e}")
            continue

    logging.info(f"   ✅ 完成 {len(entity_name_to_eid)} 个实体的 EID 映射")

    # Phase 2: EID 驱动写入 Neo4j
    with driver.session() as session:
        # A. 创建/更新实体节点（使用 EID 作为主键）
        for entity in entities:
            name = entity.get('name')
            eid = entity_name_to_eid.get(name)

            if not eid:
                logging.warning(f"   ⚠️  跳过未映射实体: {name}")
                continue

            entity_type = entity.get('type', 'Unknown')
            aliases = entity.get('aliases', [])

            try:
                session.run("""
                    MERGE (e:Entity {eid: $eid})
                    ON CREATE SET
                        e.canonical_name = $name,
                        e.type = $type,
                        e.aliases = $aliases,
                        e.created_at = timestamp(),
                        e.source_file = $source_file
                    ON MATCH SET
                        e.type = $type,
                        e.aliases = CASE
                            WHEN e.aliases IS NULL THEN $aliases
                            ELSE e.aliases + [x IN $aliases WHERE NOT x IN e.aliases]
                        END,
                        e.updated_at = timestamp(),
                        e.source_file = CASE
                            WHEN e.source_file IS NULL THEN $source_file
                            WHEN NOT $source_file IN split(e.source_file, ',')
                                THEN e.source_file + ',' + $source_file
                            ELSE e.source_file
                        END
                """, eid=eid, name=name, type=entity_type, aliases=aliases, source_file=source_file)

            except Exception as e:
                logging.warning(f"   ❌ Neo4j 实体创建失败 {name} (EID: {eid}): {e}")

        # B. 创建关系（EID 驱动）
        for rel in relations:
            source_name = rel.get('source')
            target_name = rel.get('target')

            # 解析 source/target 到 EID
            source_eid = entity_name_to_eid.get(source_name)
            target_eid = entity_name_to_eid.get(target_name)

            if not source_eid or not target_eid:
                logging.warning(f"   ⚠️  跳过关系（缺少 EID）: {source_name} -> {target_name}")
                continue

            rel_type = rel.get('type', 'RELATED_TO').upper().replace(' ', '_')

            # 展平处理：从嵌套的 properties 中提取字段
            raw_props = rel.get('properties', {})
            rel_props = {
                "year": str(raw_props.get("year", "")),
                "value": str(raw_props.get("value", "")),
                "logic": str(raw_props.get("logic", ""))
            }

            try:
                session.run(f"""
                    MATCH (s:Entity {{eid: $source_eid}}), (t:Entity {{eid: $target_eid}})
                    MERGE (s)-[r:{rel_type}]->(t)
                    ON CREATE SET r += $props, r.created_at = timestamp()
                    ON MATCH SET r += $props, r.updated_at = timestamp()
                """, source_eid=source_eid, target_eid=target_eid, props=rel_props)

            except Exception as e:
                logging.warning(f"   ❌ Neo4j 关系创建失败 {source_name}->{target_name}: {e}")

# ============================================
# MD 入库模块
# ============================================

def check_md_in_database(md_filename, cur):
    """检查 MD 是否已在数据库中"""
    cur.execute("""
        SELECT COUNT(*) as cnt
        FROM langchain_pg_embedding
        WHERE cmetadata->>'source' LIKE %s
    """, (f"%{md_filename}%",))
    result = cur.fetchone()
    return result['cnt'] > 0

def ingest_markdown_file(md_path, embeddings, vector_store):
    """
    向量化并入库单个 MD 文件
    使用语义分隔符优先切分
    """
    logging.info(f"🔄 开始向量化: {os.path.basename(md_path)}")
    
    # 加载 MD
    loader = UnstructuredMarkdownLoader(md_path)
    docs = loader.load()
    
    # 添加元数据
    for doc in docs:
        doc.metadata['source'] = md_path
        doc.metadata['load_time'] = datetime.now().isoformat()
    
    # 使用语义分隔符进行智能分片
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", "。", ".", " ", ""]  # 优先按段落/句号切分
    )
    chunks = splitter.split_documents(docs)
    
    # 插入向量库
    vector_store.add_documents(chunks)
    logging.info(f"   ✅ 已入库 {len(chunks)} 个切片")
    return len(chunks)

# ============================================
# 主工作流
# ============================================

def process_json_file(json_path, md_files_list, cur, conn, neo4j_driver, embeddings, vector_store, record_manager):
    """
    处理单个 JSON 文件的完整流程
    包含原子性事务保护

    Args:
        json_path: JSON 文件路径
        md_files_list: 所有可用的 MD 文件路径列表（用于模糊匹配）
        record_manager: RecordManager 实例（Phase 2: Identity Closure）
    """
    filename = os.path.basename(json_path)
    
    # 1. 加载 JSON
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        logging.error(f"❌ 无法读取 {filename}: {e}")
        return "error"
    
    # 2. 状态判定
    if not is_file_completed(data):
        print(f"⏳ [等待中] {filename} 尚未标注或标记为待处理")
        return "pending"
    
    # 3. 使用模糊匹配查找对应的 MD 文件
    md_path = fuzzy_match_files(filename, md_files_list)
    if not md_path or not os.path.exists(md_path):
        logging.warning(f"⚠️ 缺少 MD 原文: {filename}")
        logging.warning(f"   请补充 MD 原文件以完成向量化")
        return "missing_md"
    
    md_filename = os.path.basename(md_path)
    
    # 4. MD 入库前置检查
    if not check_md_in_database(md_filename, cur):
        try:
            chunks_count = ingest_markdown_file(md_path, embeddings, vector_store)
        except Exception as e:
            logging.error(f"❌ MD 向量化失败: {e}")
            return "ingest_failed"
    else:
        logging.info(f"✓ MD 已在库中: {md_filename}")
    
    # 5. 开始原子性事务
    try:
        # A. 同步元数据到 Supabase
        # 计算相对于 DOCUMENTS_ROOT 的相对路径
        try:
            relative_md_path = os.path.relpath(md_path, DOCUMENTS_ROOT)
            source_path = f"documents/{relative_md_path}"
        except ValueError:
            # 如果无法计算相对路径，使用文件名
            source_path = f"documents/original_md/{md_filename}"
        
        update_payload = {
            'entities': data.get('entities', []),
            'relations': data.get('relations', []),
            'source_path': source_path  # 关联校验
        }
        
        cur.execute("""
            UPDATE langchain_pg_embedding 
            SET cmetadata = cmetadata || %s::jsonb 
            WHERE cmetadata->>'source' LIKE %s
        """, (json.dumps(update_payload), f"%{md_filename}%"))
        
        if cur.rowcount == 0:
            logging.error(f"❌ 无法更新元数据: 数据库中找不到 {md_filename}")
            conn.rollback()
            return "sync_failed"
        
        # B. 同步到 Neo4j（Phase 2: 使用 EID 驱动的身份闭包同步）
        if neo4j_driver and record_manager:
            try:
                sync_to_neo4j_with_identity(
                    entities=data.get('entities', []),
                    relations=data.get('relations', []),
                    driver=neo4j_driver,
                    record_manager=record_manager,
                    source_file=filename
                )
            except Exception as neo_error:
                logging.error(f"❌ Neo4j 同步失败: {neo_error}")
                logging.error(f"   回滚事务，文件保留原位")
                conn.rollback()
                return "neo4j_failed"
        
        # C. 提交数据库事务
        conn.commit()
        logging.info(f"✅ 双库同步成功: {filename}")
        
        # 注意：文件已经在目标目录中，不需要再次归档
        # JSON 文件已在 processed_metadata 目录
        # MD 文件已在 original_md 目录
        
        return "success"
        
    except Exception as e:
        conn.rollback()
        logging.error(f"🔥 处理失败: {e}")
        logging.error(f"   事务已回滚，文件保留原位")
        return "error"

def run_harvester():
    """主入口函数"""
    logging.info("="*60)
    logging.info("🚀 统一数据收割机启动 (Phase 2: Identity Closure)")
    logging.info("="*60)

    # Phase 2: 初始化 RecordManager
    try:
        record_manager = RecordManager()
        logging.info("✅ RecordManager 已初始化 (SQLite entity_identity.db)")
    except Exception as e:
        logging.error(f"❌ RecordManager 初始化失败: {e}")
        return

    # 初始化向量化组件
    try:
        embeddings = NVIDIAEmbeddings(
            model="nvidia/nv-embedqa-e5-v5",
            api_key=NVIDIA_API_KEY,
            truncate="END"
        )

        vector_store = PGVector(
            collection_name=COLLECTION_NAME,
            connection_string=DATABASE_URL,
            embedding_function=embeddings,
            use_jsonb=True
        )
        logging.info("✅ 向量化组件已就绪")
    except Exception as e:
        logging.error(f"❌ 向量化组件初始化失败: {e}")
        return
    
    # 连接数据库
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor(cursor_factory=RealDictCursor)
        logging.info("✅ Supabase 已连接")
    except Exception as e:
        logging.error(f"❌ 数据库连接失败: {e}")
        return
    
    # 连接 Neo4j
    neo4j_driver = None
    if NEO4J_AVAILABLE:
        try:
            auth = (NEO4J_USER, NEO4J_PASSWORD) if NEO4J_PASSWORD else None
            neo4j_driver = GraphDatabase.driver(NEO4J_URI, auth=auth)
            with neo4j_driver.session() as session:
                session.run("RETURN 1")
            logging.info("✅ Neo4j 已连接")
        except Exception as e:
            logging.warning(f"⚠️ Neo4j 连接失败: {e}")
            logging.warning("   将仅执行 Supabase 同步")
    
    # 递归扫描 JSON 文件（从 processed_metadata 目录）
    logging.info(f"🔍 扫描 JSON 文件目录: {PROCESSED_METADATA_DIR}")
    json_files = scan_files_recursive(PROCESSED_METADATA_DIR, '.json')
    if not json_files:
        logging.info("📭 processed_metadata/ 目录下没有发现 JSON 文件")
        return
    
    logging.info(f"   ✅ 找到 {len(json_files)} 个 JSON 文件")
    
    # 递归扫描 MD 文件（从 original_md 目录）
    logging.info(f"🔍 扫描 MD 文件目录: {ORIGINAL_MD_DIR}")
    md_files = scan_files_recursive(ORIGINAL_MD_DIR, '.md')
    logging.info(f"   ✅ 找到 {len(md_files)} 个 MD 文件")
    
    if not md_files:
        logging.warning("⚠️  original_md/ 目录下没有发现 MD 文件")
    
    # 统计
    stats = {
        "success": 0,
        "pending": 0,
        "missing_md": 0,
        "errors": 0
    }
    
    # 处理每个文件 (Phase 2: 传递 RecordManager)
    for json_path in json_files:
        result = process_json_file(
            json_path, md_files, cur, conn, neo4j_driver,
            embeddings, vector_store, record_manager  # Phase 2: 新增参数
        )
        if result == "success":
            stats["success"] += 1
        elif result == "pending":
            stats["pending"] += 1
        elif result == "missing_md":
            stats["missing_md"] += 1
        else:
            # 其他错误状态（error, ingest_failed, sync_failed, neo4j_failed 等）
            stats["errors"] += 1
    
    # 汇总报告
    print("\n" + "="*60)
    print("📊 收割完成汇总：")
    print(f"   ✅ 成功处理: {stats['success']}")
    print(f"   ⏳ 待标注: {stats['pending']}")
    print(f"   ⚠️  缺少 MD: {stats['missing_md']}")
    print(f"   ❌ 处理出错: {stats['errors']}")
    print("="*60)
    
    # 清理
    cur.close()
    conn.close()
    if neo4j_driver:
        neo4j_driver.close()

if __name__ == "__main__":
    run_harvester()
