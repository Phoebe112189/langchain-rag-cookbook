
import os
import glob
import re
import json
import psycopg2
from psycopg2.extras import Json, RealDictCursor
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 配置路径
CONFIG_PATH = "config/master_entities.json"
DOCS_DIR = "documents"

def check_env():
    """检查必要的环境变量"""
    if not os.getenv("DATABASE_URL"):
        print("❌ 错误: 未设置 DATABASE_URL 环境变量")
        return False
    return True

def load_master_config():
    """加载实体配置文件"""
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ 读取配置文件失败: {e}")
        return {}

def build_regex_map(config):
    """构建 Ticker 的正则映射 (复用 enrich_metadata.py 的逻辑)"""
    ticker_map = {}
    tickers = config.get("tickers", {})
    if not tickers:
        print("⚠️  Warning: No tickers found in config")
        return {}
        
    for ticker, aliases in tickers.items():
        if not aliases:
            continue
        # 将别名转为正则模式，支持忽略大小写
        # 此时处理特殊字符转义
        pattern = "|".join([re.escape(str(a)) for a in aliases])
        ticker_map[ticker] = re.compile(pattern, re.IGNORECASE)
    return ticker_map

def extract_tables(content):
    """
    从 Markdown 内容中提取表格部分。
    支持 HTML 表格 (<table>...</table>) 和 Markdown 原生表格。
    """
    tables = []
    
    # 1. 提取 HTML 表格 (MinerU 常用格式)
    # 使用 DOTALL 模式匹配跨行的 table 标签
    html_tables = re.findall(r'<table.*?>.*?</table>', content, re.DOTALL | re.IGNORECASE)
    tables.extend(html_tables)
    
    # 2. 提取 Markdown 表格
    # 简单启发式：连续多行包含 '|' 的文本块
    lines = content.split('\n')
    current_table = []
    in_table = False
    
    for line in lines:
        stripped = line.strip()
        # 判断是否类似表格行: 包含 '|' 且长度适中
        if '|' in line:
            # 排除简单的行内代码或正文误判，通常表格行会有多个 '|' 或者以 '|' 开头/结尾
            if stripped.startswith('|') or stripped.endswith('|') or line.count('|') >= 2:
                current_table.append(line)
                in_table = True
            else:
                if in_table:
                    tables.append('\n'.join(current_table))
                    current_table = []
                    in_table = False
        else:
            if in_table:
                # 表格中断（空行或其他文本）
                tables.append('\n'.join(current_table))
                current_table = []
                in_table = False
                
    # 处理文件末尾还在表格中的情况
    if in_table and current_table:
        tables.append('\n'.join(current_table))
        
    return tables

def find_tickers_in_text(text, regex_map):
    """在文本中查找匹配的 Ticker"""
    found = set()
    for ticker, regex in regex_map.items():
        if regex.search(text):
            found.add(ticker)
    return list(found)

def clean_html(text):
    """Remove HTML tags and collapse whitespace."""
    text = re.sub(r'<[^>]+>', ' ', text)
    return " ".join(text.split())

def main():
    if not check_env():
        return

    # 1. 初始化配置
    config = load_master_config()
    regex_map = build_regex_map(config)
    
    print(f"📚 已加载 {len(regex_map)} 个 Ticker 定义")
    
    # 2. 连接数据库
    db_url = os.getenv("DATABASE_URL")
    try:
        conn = psycopg2.connect(db_url)
        cur = conn.cursor(cursor_factory=RealDictCursor)
    except Exception as e:
        print(f"❌ 数据库连接失败: {e}")
        return

    # 3. 遍历 MinerU 文件
    miner_files = glob.glob(os.path.join(DOCS_DIR, "MinerU_markdown_*.md"))
    print(f"📂 发现 {len(miner_files)} 个 MinerU 文件，开始扫描...")

    total_chunks_updated = 0
    files_processed = 0

    for filepath in miner_files:
        filename = os.path.basename(filepath)
        
        # 读取文件内容
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            print(f"⚠️  无法读取文件 {filename}: {e}")
            continue

        # 提取表格并识别 Ticker
        raw_tables = extract_tables(content)
        target_tables = [] # List of (cleaned_text, [tickers])
        
        for table_text in raw_tables:
            tickers_in_table = find_tickers_in_text(table_text, regex_map)
            
            # 如果表格中包含 Ticker，我们认为这是一个“有价值的财经表格”
            if tickers_in_table:
                # 预处理表格文本以便匹配：去除 HTML 标签，标准化空白
                cleaned_tbl = clean_html(table_text)
                target_tables.append((cleaned_tbl, tickers_in_table))
        
        if not target_tables:
            continue
        
        print(f"   - {filename}: 发现 {len(target_tables)} 个含 Ticker 的表格")
        
        # 4. 在数据库中查找对应切片并更新
        cur.execute(
            "SELECT id, document, cmetadata FROM langchain_pg_embedding WHERE cmetadata->>'source' LIKE %s",
            (f"%{filename}%",)
        )
        rows = cur.fetchall()
        
        if not rows:
            print(f"   (数据库中未找到 {filename} 的切片)")
            continue

        file_updates = 0
        for row in rows:
            chunk_text = row['document']
            metadata = row['cmetadata'] or {}
            
            if len(chunk_text) < 10:
                continue

            # 匹配逻辑
            is_match = False
            matched_tickers = []
            
            chunk_norm = " ".join(chunk_text.split())

            # 由于切片可能只包含表格的一部分，或者表格被切分
            # 我们使用一种宽松的匹配：
            # 如果表格 Clean 文本的某一段（比如连续 50 个字符）出现在 Chunk 中，或者 Chunk 大部分出现在表格中
            
            for tbl_clean, tickers in target_tables:
                # 策略 1: 直接文本包含 (适用于大部分情况)
                if chunk_norm in tbl_clean or tbl_clean in chunk_norm:
                    is_match = True
                    matched_tickers.extend(tickers)
                    break
                
                # 策略 2: 如果表格太长被切分，Chunk 应该是表格的子集
                # 上面的 tbl_clean in chunk_norm 覆盖了 Chunk 包含表格
                # chunk_norm in tbl_clean 覆盖了 Chunk 是表格一部分
                
                # 策略 3: 基于 Ticker 加上关键词的 heuristic
                # 如果 Chunk 包含表格中的 Ticker 且包含一些表格特征词 (如 'Closing Price', 'EPS', 'PE')
                # 且 Chunk 看起来像数据密集型
                # (暂时不实现复杂逻辑，先看 Clean 后的匹配效果)
            
            if is_match:
                original_meta_str = json.dumps(metadata, sort_keys=True)
                
                metadata['has_table'] = True
                
                # 现有 ticker 列表
                existing_ticker = metadata.get('ticker')
                
                # 合并新发现的 ticker
                final_ticker = existing_ticker
                if matched_tickers:
                     # 简单取第一个，或者如果原来没有就赋值
                    if not final_ticker:
                        final_ticker = matched_tickers[0]
                
                if final_ticker:
                    metadata['ticker'] = final_ticker
                
                if json.dumps(metadata, sort_keys=True) != original_meta_str:
                    cur.execute(
                        "UPDATE langchain_pg_embedding SET cmetadata = %s WHERE id = %s",
                        (Json(metadata), row['id'])
                    )
                    file_updates += 1
        
        if file_updates > 0:
            print(f"✅ {filename}: 更新了 {file_updates} 个切片 (has_table=True)")
            files_processed += 1
            total_chunks_updated += file_updates

    # 提交事务
    conn.commit()
    cur.close()
    conn.close()
    
    print("\n" + "="*30)
    print(f"🎉 处理完成!")
    print(f"覆盖文件数: {files_processed}")
    print(f"更新切片数: {total_chunks_updated}")
    print("现在可以优先过滤 has_table: True 的切片了。")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n操作已取消")
