import os
import json
import re
import psycopg2
from psycopg2.extras import RealDictCursor, Json
from rag.llm_factory import build_primary_llm
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 检查环境变量
def check_env():
    missing = []
    if not os.getenv("DEEPSEEK_API_KEY"):
        missing.append("DEEPSEEK_API_KEY")
    
    if not os.getenv("DATABASE_URL"):
        missing.append("DATABASE_URL")
    
    if missing:
        print("\n⚠️  缺失环境变量:")
        for m in missing:
            print(f"   - {m}")
        print("\n请在项目根目录创建 .env 文件并配置以上变量。")
        print("示例:")
        print("DATABASE_URL=postgresql://user:password@localhost:5432/dbname")
        print("DEEPSEEK_API_KEY=sk-xxxx")
        return False
    return True

# 1. 加载金标准配置
CONFIG_PATH = "config/master_entities.json"
try:
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        MASTER_CONFIG = json.load(f)
except FileNotFoundError:
    print(f"❌ 错误: 找不到配置文件 {CONFIG_PATH}")
    MASTER_CONFIG = {}
except json.JSONDecodeError:
    print(f"❌ 错误: 配置文件 {CONFIG_PATH} 格式不正确")
    MASTER_CONFIG = {}

# 2. 预编译正则：实现“零成本”秒杀匹配
def build_regex_map(config):
    ticker_map = {}
    # 使用 .get() 安全访问，防止 KeyError
    tickers = config.get("tickers", {})
    if not tickers:
        print("⚠️  Master Config 中没有 'tickers' 数据")
        return {}
        
    for ticker, aliases in tickers.items():
        if not aliases:
            continue
        # 将别名转为正则模式，如 (Micron|Micron Technology|美光)
        pattern = "|".join([re.escape(str(a)) for a in aliases])
        ticker_map[ticker] = re.compile(pattern, re.IGNORECASE)
    return ticker_map

TICKER_REGEX = build_regex_map(MASTER_CONFIG)

# 3. LLM 标注逻辑：处理行业、宏观和非标实体（仅 DeepSeek）
llm = build_primary_llm(
    temperature=0.0,
    deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
    deepseek_api_key=os.getenv("DEEPSEEK_API_KEY"),
    deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
)

def get_llm_enrichment(text):
    sectors = list(MASTER_CONFIG.get('sectors', {}).keys())
    macros = list(MASTER_CONFIG.get('macro_indicators', {}).keys())
    doc_types = MASTER_CONFIG.get('document_types', [])
    
    prompt = f"""
    作为投研专家，请分析以下研报片段，并根据预设类目进行标注。
    预设行业: {sectors}
    预设宏观: {macros}
    预设文档类型: {doc_types}
    
    文本: {text[:1000]}
    
    请严格输出以下 JSON 格式，不要包含其他解释：
    {{
      "sector": "匹配到的行业名或None",
      "macro_topic": "匹配到的宏观主题或None",
      "doc_type": "从预设文档类型中选择一个最合适的",
      "confidence": 0.0-1.0
    }}
    """
    
    try:
        response = llm.invoke(prompt)
        content = response.content.strip()
        
        # 尝试提取 JSON 包裹的内容 (防止 LLM 输出 Markdown)
        json_match = re.search(r'\{.*\}', content, re.DOTALL)
        if json_match:
            content = json_match.group()
            
        data = json.loads(content)
        return {
            "sector": data.get("sector"),
            "macro_topic": data.get("macro_topic"),
            "doc_type": data.get("doc_type"),
            "confidence": data.get("confidence", 0.0)
        }
    except Exception as e:
        print(f"⚠️  LLM 解析识别失败: {e}")
        return {"sector": None, "macro_topic": None, "doc_type": "Unknown", "confidence": 0.0}

# 4. 执行刷库更新
def enrich_database():
    if not check_env():
        return

    db_url = os.getenv("DATABASE_URL")
    
    try:
        conn = psycopg2.connect(db_url)
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        print("🔍 正在查询数据库记录...")
        cur.execute("SELECT id, document, cmetadata FROM langchain_pg_embedding")
        rows = cur.fetchall()
        
        print(f"📊 发现 {len(rows)} 条记录，开始元数据增强...")
        updated_count = 0
        
        for row in rows:
            text = row["document"]
            metadata = row["cmetadata"] or {}
            
            # 保存原始内容指纹，用于判断是否真的需要更新
            original_metadata = json.dumps(metadata, sort_keys=True)
            
            # 步骤 A: 正则匹配 Ticker (确定性最高)
            found_tickers = []
            for ticker, regex in TICKER_REGEX.items():
                if regex.search(text):
                    found_tickers.append(ticker)
            
            if found_tickers:
                # 如果 cmetadata 里还没存 ticker 或者需要覆盖
                metadata["ticker"] = found_tickers[0]
            
            # 步骤 B: 只有关键缺失时调用 LLM (节省成本)
            # 我们检查是否缺少 sector 或 macro_topic
            if not metadata.get("sector") or not metadata.get("doc_type"):
                enrich = get_llm_enrichment(text)
                # 只在 LLM 返回有效数据时更新
                for k, v in enrich.items():
                    if v is not None and v != "Unknown":
                        metadata[k] = v
            
            # 步骤 C: 写回更新 (只有发生变化时才更新)
            if json.dumps(metadata, sort_keys=True) != original_metadata:
                cur.execute(
                    "UPDATE langchain_pg_embedding SET cmetadata = %s WHERE id = %s",
                    (Json(metadata), row["id"])
                )
                updated_count += 1
        
        conn.commit()
        print(f"✅ 刷库完成，共扫描 {len(rows)} 条，实际更新 {updated_count} 条记录")
        
    except psycopg2.Error as e:
        print(f"❌ 数据库连接或操作失败: {e}")
    finally:
        if 'conn' in locals() and conn:
            cur.close()
            conn.close()

if __name__ == "__main__":
    enrich_database()
