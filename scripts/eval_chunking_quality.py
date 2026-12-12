"""
Chunking 质量诊断工具

独立于 RAGAS 的 chunking 层专项评估，不需要 LLM API 或向量库连接。
直接读取文档、运行两套 chunking pipeline，生成对比报告。

评估维度：
1. Chunk 长度分布（min/max/mean/median/std）
2. 信息完整性：testset 中 ground_truth 是否能在某个 chunk 中找到关键片段
3. 跨 chunk 割裂率：需要组合多个 chunk 才能回答的比例
4. 层级统计：parent/child/summary 数量分布
5. 去重率：content_hash 重复比例

用法:
    python scripts/eval_chunking_quality.py --documents-dir documents --testset evaluation_results/testset_*.json
    python scripts/eval_chunking_quality.py --documents-dir documents  # 无 testset 时仅输出分布统计
"""
import argparse
import json
import math
import os
import re
import statistics
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Generator, List, Optional, Tuple

# 确保项目根目录在 sys.path 中
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from langchain_core.documents import Document


# ---------------------------------------------------------------------------
# Document loading (lightweight, no external deps)
# ---------------------------------------------------------------------------

def load_markdown_documents(documents_dir: Path, glob_pattern: str = "**/*.md") -> Generator[Document, None, None]:
    """Stream markdown documents from disk."""
    for md_file in sorted(documents_dir.glob(glob_pattern)):
        try:
            content = md_file.read_text(encoding="utf-8")
            if len(content.strip()) < 50:
                continue
            yield Document(
                page_content=content,
                metadata={
                    "source": str(md_file),
                    "file_name": md_file.name,
                    "file_path": str(md_file),
                },
            )
        except Exception as e:
            print(f"  跳过 {md_file.name}: {e}")


# ---------------------------------------------------------------------------
# Chunking pipelines
# ---------------------------------------------------------------------------

def run_v2_chunking(documents: List[Document]) -> List[Dict[str, Any]]:
    """Run V2 ChunkingEngine (header-aware + semantic + parent/child)."""
    from rag.chunking_engine import ChunkingEngine

    engine = ChunkingEngine(enable_summaries=False)  # 诊断时关闭 LLM summary
    chunks = []
    for cr in engine.process_documents(iter(documents)):
        chunks.append({
            "content": cr.content,
            "chunk_type": cr.chunk_type.value,
            "content_hash": cr.content_hash,
            "section_path": cr.section_path,
            "chunk_index": cr.chunk_index,
            "total_siblings": cr.total_siblings,
            "doc_id": cr.doc_id,
            "length": len(cr.content),
        })
    return chunks


def run_v1_chunking(documents: List[Document]) -> List[Dict[str, Any]]:
    """Run V1 SemanticChunker (gradient breakpoint).

    Falls back to RecursiveCharacterTextSplitter if SemanticChunker
    is unavailable (requires NVIDIA API key for embeddings).
    """
    try:
        from langchain_experimental.text_splitter import SemanticChunker
        from rag.embedding_engine import get_embeddings

        embeddings = get_embeddings()
        splitter = SemanticChunker(
            embeddings=embeddings,
            add_start_index=True,
            breakpoint_threshold_type="gradient",
            breakpoint_threshold_amount=75,
            min_chunk_size=500,
        )
        chunks = []
        for doc in documents:
            for chunk in splitter.split_documents([doc]):
                chunks.append({
                    "content": chunk.page_content,
                    "chunk_type": "leaf",
                    "content_hash": "",
                    "section_path": "",
                    "chunk_index": 0,
                    "total_siblings": 0,
                    "doc_id": chunk.metadata.get("source", ""),
                    "length": len(chunk.page_content),
                })
        return chunks
    except Exception as e:
        print(f"⚠️  V1 SemanticChunker 不可用 ({e})，使用 RecursiveCharacterTextSplitter 替代")
        from langchain_text_splitters import RecursiveCharacterTextSplitter

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1200,
            chunk_overlap=200,
            separators=["\n\n", "\n", ". ", " ", ""],
        )
        chunks = []
        for doc in documents:
            for chunk in splitter.split_documents([doc]):
                chunks.append({
                    "content": chunk.page_content,
                    "chunk_type": "leaf",
                    "content_hash": "",
                    "section_path": "",
                    "chunk_index": 0,
                    "total_siblings": 0,
                    "doc_id": chunk.metadata.get("source", ""),
                    "length": len(chunk.page_content),
                })
        return chunks


# ---------------------------------------------------------------------------
# Evaluation metrics
# ---------------------------------------------------------------------------

def compute_length_stats(chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Compute chunk length distribution statistics."""
    lengths = [c["length"] for c in chunks]
    if not lengths:
        return {"count": 0}
    return {
        "count": len(lengths),
        "min": min(lengths),
        "max": max(lengths),
        "mean": round(statistics.mean(lengths), 1),
        "median": round(statistics.median(lengths), 1),
        "stdev": round(statistics.stdev(lengths), 1) if len(lengths) > 1 else 0,
        "p10": round(sorted(lengths)[max(0, len(lengths) // 10)], 1),
        "p90": round(sorted(lengths)[min(len(lengths) - 1, len(lengths) * 9 // 10)], 1),
    }


def compute_type_distribution(chunks: List[Dict[str, Any]]) -> Dict[str, int]:
    """Count chunks by type."""
    return dict(Counter(c["chunk_type"] for c in chunks))


def compute_dedup_rate(chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Measure content duplication via exact content matching."""
    contents = [c["content"] for c in chunks]
    unique = set(contents)
    total = len(contents)
    duplicates = total - len(unique)
    return {
        "total_chunks": total,
        "unique_chunks": len(unique),
        "duplicate_chunks": duplicates,
        "dedup_rate": round(duplicates / total, 4) if total > 0 else 0,
    }


def evaluate_information_completeness(
    chunks: List[Dict[str, Any]],
    testset: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Evaluate whether ground_truth answers can be found within chunks.

    For each test case, extract key phrases from ground_truth and check:
    1. single_chunk_hit: at least one chunk contains ALL key phrases
    2. multi_chunk_hit: key phrases are spread across multiple chunks
    3. miss: key phrases not found in any chunk

    Returns per-question results and aggregated stats.
    """
    if not testset:
        return {"skip_reason": "no testset provided"}

    def extract_key_phrases(text: str) -> List[str]:
        """Extract meaningful phrases (numbers, entities, key terms) from ground_truth."""
        phrases = []
        # Extract numbers with context (e.g. "540亿", "32%", "3.8%")
        number_patterns = re.findall(r'[\d,]+\.?\d*[%亿万美元]?', text)
        phrases.extend(number_patterns)
        # Extract English proper nouns / tickers
        eng_entities = re.findall(r'\b[A-Z][A-Za-z]{2,}\b', text)
        phrases.extend(eng_entities)
        # Extract Chinese key terms (4+ char segments between punctuation)
        cn_segments = re.findall(r'[\u4e00-\u9fff]{4,}', text)
        phrases.extend(cn_segments[:3])  # limit to avoid over-matching
        return list(set(phrases)) if phrases else [text[:30]]

    results = []
    for item in testset:
        gt = item.get("ground_truth", "")
        if not gt:
            results.append({"question": item.get("question", ""), "status": "no_ground_truth"})
            continue

        key_phrases = extract_key_phrases(gt)
        if not key_phrases:
            results.append({"question": item.get("question", ""), "status": "no_key_phrases"})
            continue

        # Check each chunk for phrase hits
        chunk_hits = []  # (chunk_idx, matched_phrases)
        for ci, chunk in enumerate(chunks):
            matched = [p for p in key_phrases if p in chunk["content"]]
            if matched:
                chunk_hits.append((ci, matched))

        all_matched = set()
        for _, matched in chunk_hits:
            all_matched.update(matched)

        if len(all_matched) == len(key_phrases) and any(
            len(m) == len(key_phrases) for _, m in chunk_hits
        ):
            status = "single_chunk_hit"
        elif len(all_matched) >= len(key_phrases) * 0.5:
            status = "multi_chunk_hit"
        elif all_matched:
            status = "partial_hit"
        else:
            status = "miss"

        results.append({
            "question": item.get("question", "")[:80],
            "status": status,
            "key_phrases": key_phrases,
            "matched_phrases": list(all_matched),
            "hit_chunk_count": len(chunk_hits),
        })

    # Aggregate
    status_counts = Counter(r["status"] for r in results)
    total = len(results)
    return {
        "total_questions": total,
        "single_chunk_hit": status_counts.get("single_chunk_hit", 0),
        "multi_chunk_hit": status_counts.get("multi_chunk_hit", 0),
        "partial_hit": status_counts.get("partial_hit", 0),
        "miss": status_counts.get("miss", 0),
        "completeness_rate": round(
            (status_counts.get("single_chunk_hit", 0) + status_counts.get("multi_chunk_hit", 0)) / total, 4
        ) if total > 0 else 0,
        "single_chunk_rate": round(
            status_counts.get("single_chunk_hit", 0) / total, 4
        ) if total > 0 else 0,
        "fragmentation_rate": round(
            status_counts.get("multi_chunk_hit", 0) / total, 4
        ) if total > 0 else 0,
        "details": results,
    }


# ---------------------------------------------------------------------------
# Report generation
# ---------------------------------------------------------------------------

def generate_chunking_report(
    pipeline_name: str,
    chunks: List[Dict[str, Any]],
    testset: Optional[List[Dict[str, Any]]],
) -> Dict[str, Any]:
    """Generate a full diagnostic report for one chunking pipeline."""
    report = {
        "pipeline": pipeline_name,
        "timestamp": datetime.now().isoformat(),
        "length_stats": compute_length_stats(chunks),
        "type_distribution": compute_type_distribution(chunks),
        "dedup": compute_dedup_rate(chunks),
    }
    if testset:
        report["information_completeness"] = evaluate_information_completeness(chunks, testset)
    return report


def format_comparison_markdown(v1_report: Dict, v2_report: Dict) -> str:
    """Format side-by-side comparison as Markdown."""
    lines = [
        "# Chunking A/B 评估报告",
        f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "## 1. Chunk 长度分布",
        "",
        "| 指标 | V1 (SemanticChunker) | V2 (HeaderAware+Semantic) |",
        "|------|---------------------|--------------------------|",
    ]
    v1_len = v1_report["length_stats"]
    v2_len = v2_report["length_stats"]
    for key in ["count", "min", "max", "mean", "median", "stdev", "p10", "p90"]:
        lines.append(f"| {key} | {v1_len.get(key, 'N/A')} | {v2_len.get(key, 'N/A')} |")

    lines.extend([
        "",
        "## 2. Chunk 类型分布",
        "",
        "| 类型 | V1 | V2 |",
        "|------|-----|-----|",
    ])
    all_types = sorted(set(list(v1_report["type_distribution"].keys()) + list(v2_report["type_distribution"].keys())))
    for t in all_types:
        lines.append(f"| {t} | {v1_report['type_distribution'].get(t, 0)} | {v2_report['type_distribution'].get(t, 0)} |")

    lines.extend([
        "",
        "## 3. 去重统计",
        "",
        "| 指标 | V1 | V2 |",
        "|------|-----|-----|",
    ])
    for key in ["total_chunks", "unique_chunks", "duplicate_chunks", "dedup_rate"]:
        lines.append(f"| {key} | {v1_report['dedup'].get(key, 'N/A')} | {v2_report['dedup'].get(key, 'N/A')} |")

    if "information_completeness" in v1_report and "information_completeness" in v2_report:
        v1_ic = v1_report["information_completeness"]
        v2_ic = v2_report["information_completeness"]
        lines.extend([
            "",
            "## 4. 信息完整性（基于 Testset）",
            "",
            "| 指标 | V1 | V2 | 说明 |",
            "|------|-----|-----|------|",
            f"| total_questions | {v1_ic.get('total_questions', 'N/A')} | {v2_ic.get('total_questions', 'N/A')} | 测试问题总数 |",
            f"| single_chunk_hit | {v1_ic.get('single_chunk_hit', 'N/A')} | {v2_ic.get('single_chunk_hit', 'N/A')} | 答案完整在单个 chunk 中 |",
            f"| multi_chunk_hit | {v1_ic.get('multi_chunk_hit', 'N/A')} | {v2_ic.get('multi_chunk_hit', 'N/A')} | 答案分散在多个 chunk 中 |",
            f"| partial_hit | {v1_ic.get('partial_hit', 'N/A')} | {v2_ic.get('partial_hit', 'N/A')} | 部分命中 |",
            f"| miss | {v1_ic.get('miss', 'N/A')} | {v2_ic.get('miss', 'N/A')} | 完全未命中 |",
            f"| completeness_rate | {v1_ic.get('completeness_rate', 'N/A')} | {v2_ic.get('completeness_rate', 'N/A')} | 完整性比率 |",
            f"| single_chunk_rate | {v1_ic.get('single_chunk_rate', 'N/A')} | {v2_ic.get('single_chunk_rate', 'N/A')} | 单 chunk 命中率（越高越好） |",
            f"| fragmentation_rate | {v1_ic.get('fragmentation_rate', 'N/A')} | {v2_ic.get('fragmentation_rate', 'N/A')} | 跨 chunk 割裂率（越低越好） |",
        ])

        # Detail missed questions
        v1_details = v1_ic.get("details", [])
        v2_details = v2_ic.get("details", [])
        v1_misses = [d for d in v1_details if d.get("status") == "miss"]
        v2_misses = [d for d in v2_details if d.get("status") == "miss"]
        if v1_misses or v2_misses:
            lines.extend(["", "### 未命中问题详情", ""])
            if v1_misses:
                lines.append("**V1 未命中：**")
                for d in v1_misses[:5]:
                    lines.append(f"- {d['question']}")
            if v2_misses:
                lines.append("\n**V2 未命中：**")
                for d in v2_misses[:5]:
                    lines.append(f"- {d['question']}")

    lines.extend([
        "",
        "## 5. 结论",
        "",
        "| 维度 | 胜出 | 说明 |",
        "|------|------|------|",
    ])

    # Auto-determine winners
    v1_mean = v1_len.get("mean", 0)
    v2_mean = v2_len.get("mean", 0)
    lines.append(f"| 平均 chunk 长度 | {'V1' if v1_mean < v2_mean else 'V2'} | V1={v1_mean}, V2={v2_mean}（适中为佳） |")

    v1_dedup = v1_report["dedup"].get("dedup_rate", 0)
    v2_dedup = v2_report["dedup"].get("dedup_rate", 0)
    lines.append(f"| 去重率（越低越好） | {'V1' if v1_dedup <= v2_dedup else 'V2'} | V1={v1_dedup}, V2={v2_dedup} |")

    if "information_completeness" in v1_report:
        v1_sc = v1_report["information_completeness"].get("single_chunk_rate", 0)
        v2_sc = v2_report["information_completeness"].get("single_chunk_rate", 0)
        lines.append(f"| 单 chunk 命中率（越高越好） | {'V1' if v1_sc >= v2_sc else 'V2'} | V1={v1_sc}, V2={v2_sc} |")

        v1_miss = v1_report["information_completeness"].get("miss", 0)
        v2_miss = v2_report["information_completeness"].get("miss", 0)
        lines.append(f"| 未命中数（越低越好） | {'V1' if v1_miss <= v2_miss else 'V2'} | V1={v1_miss}, V2={v2_miss} |")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args():
    parser = argparse.ArgumentParser(description="Chunking 质量诊断与 V1/V2 A/B 评估")
    parser.add_argument(
        "--documents-dir",
        default=str(PROJECT_ROOT / "documents"),
        help="文档目录路径",
    )
    parser.add_argument(
        "--testset",
        default=None,
        help="testset JSON 文件路径（含 question + ground_truth）",
    )
    parser.add_argument(
        "--output-dir",
        default=str(PROJECT_ROOT / "evaluation_results"),
        help="报告输出目录",
    )
    parser.add_argument(
        "--pipeline",
        choices=["v1", "v2", "both"],
        default="both",
        help="运行哪个 chunking pipeline (默认: both)",
    )
    parser.add_argument(
        "--max-docs",
        type=int,
        default=20,
        help="最大文档数（避免过慢，默认 20）",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    documents_dir = Path(args.documents_dir)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Load documents
    print(f"📂 加载文档: {documents_dir}")
    documents = list(load_markdown_documents(documents_dir))[:args.max_docs]
    if not documents:
        print("❌ 未找到文档，退出")
        return
    print(f"✅ 加载 {len(documents)} 个文档")

    # Load testset
    testset = None
    if args.testset:
        testset_path = Path(args.testset)
        if testset_path.exists():
            testset = json.loads(testset_path.read_text(encoding="utf-8"))
            print(f"✅ 加载 testset: {len(testset)} 个问题")
        else:
            print(f"⚠️  testset 文件不存在: {testset_path}")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    reports = {}

    # Run V2
    if args.pipeline in ("v2", "both"):
        print("\n🔧 运行 V2 ChunkingEngine...")
        v2_chunks = run_v2_chunking(documents)
        print(f"   生成 {len(v2_chunks)} 个 chunks")
        reports["v2"] = generate_chunking_report("V2_HeaderAware_Semantic", v2_chunks, testset)

    # Run V1
    if args.pipeline in ("v1", "both"):
        print("\n🔧 运行 V1 SemanticChunker...")
        v1_chunks = run_v1_chunking(documents)
        print(f"   生成 {len(v1_chunks)} 个 chunks")
        reports["v1"] = generate_chunking_report("V1_SemanticChunker", v1_chunks, testset)

    # Save JSON reports
    for name, report in reports.items():
        json_path = output_dir / f"chunking_diag_{name}_{timestamp}.json"
        json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"💾 {name} JSON 报告: {json_path}")

    # Generate comparison markdown if both pipelines ran
    if "v1" in reports and "v2" in reports:
        md_content = format_comparison_markdown(reports["v1"], reports["v2"])
        md_path = output_dir / f"chunking_ab_comparison_{timestamp}.md"
        md_path.write_text(md_content, encoding="utf-8")
        print(f"📊 A/B 对比报告: {md_path}")

        # Print summary to console
        print("\n" + "=" * 60)
        print("📋 快速摘要")
        print("=" * 60)
        for name in ["v1", "v2"]:
            r = reports[name]
            ls = r["length_stats"]
            print(f"\n  [{name.upper()}] chunks={ls['count']}, mean_len={ls.get('mean', 'N/A')}, "
                  f"median={ls.get('median', 'N/A')}, dedup_rate={r['dedup']['dedup_rate']}")
            if "information_completeness" in r:
                ic = r["information_completeness"]
                print(f"         single_chunk_hit={ic.get('single_chunk_rate', 'N/A')}, "
                      f"miss={ic.get('miss', 'N/A')}/{ic.get('total_questions', 'N/A')}")

    print("\n✅ Chunking 诊断完成")


if __name__ == "__main__":
    main()
