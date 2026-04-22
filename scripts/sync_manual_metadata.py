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

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("sync_errors.log"),
        logging.StreamHandler()
    ]
)

load_dotenv()

# 目录配置
DOCUMENTS_ROOT = "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/"
PROCESSED_METADATA_DIR = os.path.join(DOCUMENTS_ROOT, "processed_metadata")
DATABASE_URL = os.getenv("DATABASE_URL")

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

def sync_metadata():
    if not DATABASE_URL:
        logging.error("未找到 DATABASE_URL 环境变量。")
        return

    try:
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor(cursor_factory=RealDictCursor)
        logging.info("成功连接到数据库。")
    except Exception as e:
        logging.error(f"数据库连接失败: {e}")
        return

    try:
        db_sources = get_db_sources(cur)
        logging.info(f"已加载 {len(db_sources)} 条数据库源路径。")
    except Exception as e:
        logging.error(f"加载数据库源失败: {e}")
        conn.close()
        return

    # --- 增量同步：仅扫描根目录下的 JSON ---
    json_files = glob.glob(os.path.join(DOCUMENTS_ROOT, "*.json"))
    if not json_files:
        logging.info(f"在根目录 {DOCUMENTS_ROOT} 中未发现待同步的 JSON 文件。")
        conn.close()
        return

    logging.info(f"检测到 {len(json_files)} 个待确认文件，开始增量同步逻辑...")

    os.makedirs(PROCESSED_METADATA_DIR, exist_ok=True)
    total_files_processed = 0
    total_chunks_updated = 0

    for json_path in json_files:
        filename = os.path.basename(json_path)
        archive_path = os.path.join(PROCESSED_METADATA_DIR, filename)
        
        # --- 策略 1: 幂等性保障 (检查归档中是否已有同核文件) ---
        if os.path.exists(archive_path):
            if get_file_hash(json_path) == get_file_hash(archive_path):
                logging.info(f"⏭️  跳过已归档项: {filename} 与归档内容一致，直接清理副本。")
                os.remove(json_path)
                continue

        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                metadata_content = json.load(f)
            
            # --- 策略 2: 智能过滤 ---
            if not metadata_content or \
               metadata_content.get("status") == "pending_manual_process" or \
               'entities' not in metadata_content:
                # 占位符静默跳过
                continue

            # 匹配逻辑
            json_year = extract_year(filename)
            if not json_year:
                json_year = extract_year(str(metadata_content.get("company_focus", "")))
            
            match_source, score, error_msg = find_match(filename, json_year, db_sources)
            if not match_source or score < 0.85:
                # 降级处理：匹配失败或分数过低不自动同步，留给人工处理
                logging.warning(f"⚠️  匹配不足: {filename} (分值: {score:.2f})，请手动确认。")
                continue

            # --- 策略 3: 原子化更新与归档 ---
            update_payload = {
                'entities': metadata_content.get('entities', []),
                'relations': metadata_content.get('relations', [])
            }

            # 执行更新
            # 注意：这里我们覆盖同步，确保最新的 JSON 事实生效
            query = """
                UPDATE langchain_pg_embedding 
                SET cmetadata = cmetadata || %s::jsonb 
                WHERE cmetadata->>'source' = %s
            """
            cur.execute(query, (json.dumps(update_payload), match_source))
            
            updated_count = cur.rowcount
            if updated_count > 0:
                conn.commit()
                # 立即移动（原子化归档）
                if os.path.exists(archive_path):
                    os.remove(archive_path)
                shutil.move(json_path, archive_path)
                
                logging.info(f"✅ 同步完成并归档: {filename} -> {match_source} ({updated_count} 个切片)")
                total_chunks_updated += updated_count
                total_files_processed += 1
            else:
                conn.rollback()
                logging.warning(f"❌ 数据库未找到匹配 source 的记录: {match_source}")

        except Exception as e:
            logging.error(f"🔥 处理文件 {filename} 时发生严重错误: {e}")
            conn.rollback()

    logging.info(f"🎉 增量同步完成！成功处理: {total_files_processed}, 总计更新切片: {total_chunks_updated}")
    
    cur.close()
    conn.close()

if __name__ == "__main__":
    sync_metadata()
