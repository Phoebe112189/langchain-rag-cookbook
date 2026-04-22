"""
金融投研场景的数据摄取脚本
支持多维度元数据：公司、日期、文档类型、来源等
"""
import os
from pathlib import Path
from datetime import datetime
import re
from typing import Dict, Generator, List, Optional, Set

from langchain.indexes import SQLRecordManager, index
from langchain_community.vectorstores import PGVector
from langchain_experimental.text_splitter import SemanticChunker
from rich import print

from rag.embedding_engine import get_embeddings
from rag.document_loader import load_documents_streaming
from rag.pipeline.date_metadata import resolve_date_metadata

# ============================================
# 配置区域 - 根据你的需求修改
# ============================================

# 文档路径配置
DOCUMENT_CONFIGS = [
    {
        "path": "documents/public",  # 公开文档路径
        "source": "public",          # 来源标记
        "glob": "**/*.md",           # 文件匹配模式
    },
    {
        "path": "documents/research",  # 内部研报路径
        "source": "internal",
        "glob": "**/*.md",
    },
    # 可以添加更多配置
]

# 集合名称（统一存储）
COLLECTION_NAME = "financial-kb"

# ============================================
# 元数据提取函数
# ============================================

_TRADING_DOC_TYPE_RULES = [
    (r"tmtb.*(morning|eod|早盘|早间|日终|wrap)", "tmtb_wrap"),
    (r"(外资)?交易台|trading\s*desk", "trading_desk"),
    (r"flow\s*show|资金流向|bull\s*&\s*bear", "flow_show"),
    (r"周报|weekly", "weekly"),
]

_TICKER_STOPWORDS: Set[str] = {
    "THE", "AND", "FOR", "WITH", "FROM", "THIS", "THAT", "WEEK", "YEAR",
    "USD", "US", "CHINA", "ASIA", "AUM", "CPI", "GDP",
}


def _date_filename_context(file_path: str) -> str:
    p = Path(file_path)
    try:
        p = p.resolve()
    except Exception:
        pass
    return f"{p.parent.name}/{p.name}"


def _extract_date_metadata(text: str) -> dict:
    # Backward-compatible wrapper used by older call sites.
    return resolve_date_metadata("", text or "")


def _infer_doc_type_from_text(text: str, fallback: Optional[str] = None) -> str:
    s = (text or "").lower()
    for pat, dtype in _TRADING_DOC_TYPE_RULES:
        if re.search(pat, s, flags=re.IGNORECASE):
            return dtype
    return fallback or "equity_research"


def _extract_tickers(text: str) -> List[str]:
    out: List[str] = []
    seen: Set[str] = set()
    for m in re.finditer(r"(?<![A-Za-z0-9])\$?([A-Z]{1,5})(?![A-Za-z0-9])", text or ""):
        t = m.group(1).upper()
        if t in _TICKER_STOPWORDS:
            continue
        if t not in seen:
            seen.add(t)
            out.append(t)
    return out

def extract_metadata_from_filename(file_path: str) -> dict:
    """
    从文件名或路径提取元数据
    
    示例文件名格式：
    - 腾讯_2023Q3_财报.md
    - TENCENT_2023_Q3_earnings.md
    - 阿里巴巴_2024_年报.md
    
    你可以根据实际文件命名规则修改此函数
    """
    filename = Path(file_path).stem  # 不含扩展名的文件名
    parts = filename.split("_")
    
    metadata = {
        "file_name": filename,
        "file_path": file_path,
    }
    
    # 交易台文档优先规则（路径 + 文件名）
    joined_path = str(Path(file_path).as_posix())
    inferred_doc_type = _infer_doc_type_from_text(f"{joined_path} {filename}")
    if inferred_doc_type:
        metadata["doc_type"] = inferred_doc_type
    metadata.update(resolve_date_metadata("", _date_filename_context(file_path)))

    # 示例：简单的解析逻辑
    if len(parts) >= 2:
        metadata["company"] = parts[0]  # 第一部分：公司名
        
        # 尝试提取年份
        for part in parts:
            if part.isdigit() and len(part) == 4:
                metadata["year"] = int(part)
            elif "Q" in part.upper():
                metadata["quarter"] = part.upper()
            elif "年报" in part:
                metadata["doc_type"] = "年报"
            elif "财报" in part or "earnings" in part.lower():
                metadata["doc_type"] = "财报"
            elif "研报" in part or "research" in part.lower():
                metadata["doc_type"] = metadata.get("doc_type", "研报")

    return metadata


def extract_metadata_from_content(content: str) -> dict:
    """
    从文档内容提取元数据
    
    如果你的 Markdown 文件有前置元数据（Front Matter），例如：
    ---
    company: 腾讯
    year: 2023
    quarter: Q3
    doc_type: 财报
    ---
    
    可以在这里解析
    """
    metadata = {}
    
    # 示例：检测文档开头的 YAML Front Matter
    if content.startswith("---"):
        try:
            import yaml
            end_idx = content.find("---", 3)
            if end_idx != -1:
                front_matter = content[3:end_idx]
                metadata = yaml.safe_load(front_matter) or {}
        except:
            pass
    
    body_head = (content or "")[:20000]
    tickers = _extract_tickers(body_head)
    if tickers:
        metadata["tickers"] = tickers

    # 通过正文再次修正 doc_type（覆盖 filename 的弱信号）
    metadata["doc_type"] = _infer_doc_type_from_text(
        body_head, fallback=str(metadata.get("doc_type", "")).strip() or None
    )
    if "publish_date_iso" not in metadata and "observation_time" not in metadata:
        metadata.update(resolve_date_metadata(body_head, ""))

    # 交易台多实体文档不强制 primary_ticker
    doc_type = str(metadata.get("doc_type", "")).strip().lower()
    if doc_type in {"tmtb_wrap", "trading_desk", "flow_show"}:
        metadata["primary_ticker"] = None
    elif tickers:
        metadata["primary_ticker"] = tickers[0]

    return metadata


def _collect_file_stats() -> int:
    """Lightweight pre-scan for operator visibility without loading file bodies."""
    total = 0
    for config in DOCUMENT_CONFIGS:
        doc_path = Path(config["path"])
        source_label = config["source"]
        glob_pattern = config["glob"]

        print(f"\n📂 扫描目录: {doc_path} (来源: {source_label})")
        if not doc_path.exists():
            print(f"⚠️  路径不存在，跳过: {doc_path}")
            continue

        count = len(list(doc_path.glob(glob_pattern)))
        total += count
        print(f"✅ 发现 {count} 个文件")
    return total


def iter_enriched_documents(
    stats: Dict[str, object],
) -> Generator:
    """
    Stream documents one-by-one and enrich metadata in-flight.
    This prevents loading all docs into memory before splitting.
    """
    for config in DOCUMENT_CONFIGS:
        doc_path = config["path"]
        source_label = config["source"]
        glob_pattern = config["glob"]

        for doc in load_documents_streaming(
            doc_path, glob_pattern=glob_pattern, source_label=source_label
        ):
            doc.metadata["source_label"] = source_label
            doc.metadata["load_time"] = datetime.now().isoformat()

            file_path = doc.metadata.get("file_path", doc.metadata.get("source", ""))
            file_metadata = extract_metadata_from_filename(file_path)
            doc.metadata.update(file_metadata)

            content_metadata = extract_metadata_from_content(doc.page_content)
            doc.metadata.update(content_metadata)

            # Resolve date metadata with dual channels (header + filename) and
            # always stamp consistency flags for downstream auditability.
            doc.metadata.update(
                resolve_date_metadata(
                    (doc.page_content or "")[:20000],
                    _date_filename_context(str(file_path or "")),
                )
            )

            stats["doc_count"] = int(stats["doc_count"]) + 1
            samples: List[dict] = stats["sample_docs"]  # type: ignore[assignment]
            if len(samples) < 3:
                samples.append(dict(doc.metadata))

            yield doc

# ============================================
# 配置嵌入模型
# ============================================

embeddings = get_embeddings()

# ============================================
# 文档分块
# ============================================

_chunking_v2 = os.getenv("CHUNKING_PIPELINE_V2", "").lower() in ("1", "true", "yes")
stats: Dict[str, object] = {"doc_count": 0, "chunk_count": 0, "sample_docs": []}
discovered_file_count = _collect_file_stats()
if discovered_file_count == 0:
    print("\n❌ 没有发现任何 Markdown 文件，请检查 documents 目录")
    raise SystemExit(1)

print("\n🔪 准备流式分块（不再全量 load 到内存）...")


def iter_chunk_documents() -> Generator:
    doc_stream = iter_enriched_documents(stats)
    if _chunking_v2:
        # V2: Header-aware + Semantic + Parent/Child + Summary (generator)
        from rag.chunking_engine import ChunkingEngine
        from rag.llm_factory import build_primary_llm

        print("   - 使用 V2 ChunkingEngine")
        _summary_llm = None
        try:
            _summary_llm = build_primary_llm(
                temperature=0.1,
                deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
                deepseek_api_key=os.getenv("DEEPSEEK_API_KEY"),
                deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
            )
        except Exception as e:
            print(f"⚠️  Summary LLM 初始化失败，禁用摘要层: {e}")

        _chunking_engine = ChunkingEngine(summary_llm=_summary_llm)
        for cr in _chunking_engine.process_documents(doc_stream):
            stats["chunk_count"] = int(stats["chunk_count"]) + 1
            yield cr.to_langchain_document()
    else:
        # V1: semantic splitter per document (streaming)
        print("   - 使用 V1 SemanticChunker（按文档流式处理）")
        text_splitter = SemanticChunker(
            embeddings=embeddings,
            add_start_index=True,
            breakpoint_threshold_type="gradient",
            breakpoint_threshold_amount=75,
            min_chunk_size=500,
        )
        for doc in doc_stream:
            for chunk in text_splitter.split_documents([doc]):
                stats["chunk_count"] = int(stats["chunk_count"]) + 1
                yield chunk

# ============================================
# 配置向量数据库
# ============================================

DATABASE_URL = os.getenv("DATABASE_URL")

vector_store = PGVector.from_documents(
    documents=[],
    embedding=embeddings,
    connection_string=DATABASE_URL,
    collection_name=COLLECTION_NAME,
    create_extension=True,
    use_jsonb=True,  # 重要：使用 JSONB 存储元数据，支持复杂查询
)

# ============================================
# 建立索引
# ============================================

print("\n📊 正在建立索引...")
namespace = f"pgvector/{COLLECTION_NAME}"
record_manager = SQLRecordManager(namespace=namespace, db_url=DATABASE_URL)
record_manager.create_schema()

result = index(
    docs_source=iter_chunk_documents(),
    record_manager=record_manager,
    vector_store=vector_store,
    cleanup="incremental",
    source_id_key="source",
    key_encoder="sha512",
)

print()
print("="*60)
print("🎉 数据摄取完成！")
print("="*60)
print(f"📚 文档数: {stats['doc_count']} (扫描文件: {discovered_file_count})")
print(f"🧩 生成切片数: {stats['chunk_count']}")
print(f"✅ 新增: {result['num_added']}")
print(f"🔄 更新: {result['num_updated']}")
print(f"⏭️  跳过: {result['num_skipped']}")
print(f"🗑️  删除: {result['num_deleted']}")
print()
print(f"📦 集合名称: {COLLECTION_NAME}")
samples = stats["sample_docs"]
if samples:
    print("\n📋 示例文档元数据：")
    for i, meta in enumerate(samples, 1):
        print(f"\n文档 {i}:")
        print(f"  source: {meta.get('source', 'N/A')}")
        print(f"  source_label: {meta.get('source_label', 'N/A')}")
        print(f"  公司: {meta.get('company', 'N/A')}")
        print(f"  年份: {meta.get('year', 'N/A')}")
        print(f"  季度: {meta.get('quarter', 'N/A')}")
        print(f"  类型: {meta.get('doc_type', 'N/A')}")
print()
print("下一步：")
print("  1. 修改 RAG 配置使用此集合")
print("  2. 使用元数据过滤查询特定文档")
print("  3. 启动服务: langgraph dev")
