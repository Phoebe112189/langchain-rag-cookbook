"""
Chunking A/B End-to-End 评估

同一批文档 × 同一批问题，分别经过 V1 和 V2 两套 chunking pipeline：
  1. 各自 ingest 到临时 PGVector collection
  2. 各自运行检索 + LLM 生成
  3. 各自运行 RAGAS 评分
  4. 输出对比报告

前置条件：
  - DATABASE_URL, NVIDIA_API_KEY, DEEPSEEK_API_KEY 等环境变量已配置
  - documents/ 目录下有 markdown 文档
  - 可选: 提供 testset JSON (question + ground_truth)

用法:
    python scripts/eval_chunking_ab_e2e.py
    python scripts/eval_chunking_ab_e2e.py --testset evaluation_results/testset_20260110_194127.json
    python scripts/eval_chunking_ab_e2e.py --num-questions 10 --max-docs 15
"""
import argparse
import json
import math
import os
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from dotenv import load_dotenv

load_dotenv(dotenv_path=PROJECT_ROOT / ".env", override=False)
load_dotenv(override=False)

from langchain_core.documents import Document
from langchain_core.messages import HumanMessage


# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

DATABASE_URL = os.getenv("DATABASE_URL", "")
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

COLLECTION_V1 = "chunking-ab-v1"
COLLECTION_V2 = "chunking-ab-v2"


def _get_embeddings():
    from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings
    return NVIDIAEmbeddings(
        model="nvidia/nv-embedqa-e5-v5",
        api_key=os.getenv("NVIDIA_API_KEY"),
        truncate="END",
    )


def _get_eval_llm():
    from rag.llm_factory import build_primary_llm
    return build_primary_llm(
        temperature=0.1,
        deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
        deepseek_api_key=os.getenv("DEEPSEEK_API_KEY"),
        deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
    )


# ---------------------------------------------------------------------------
# Document loading
# ---------------------------------------------------------------------------

def load_documents(documents_dir: Path, max_docs: int = 20) -> List[Document]:
    docs = []
    for md_file in sorted(documents_dir.glob("**/*.md")):
        try:
            content = md_file.read_text(encoding="utf-8")
            if len(content.strip()) < 100:
                continue
            docs.append(Document(
                page_content=content,
                metadata={"source": str(md_file), "file_name": md_file.name, "file_path": str(md_file)},
            ))
            if len(docs) >= max_docs:
                break
        except Exception:
            pass
    return docs


# ---------------------------------------------------------------------------
# Chunking
# ---------------------------------------------------------------------------

def chunk_v2(documents: List[Document]) -> List[Document]:
    from rag.chunking_engine import ChunkingEngine
    engine = ChunkingEngine(enable_summaries=False)
    return [cr.to_langchain_document() for cr in engine.process_documents(iter(documents))]


def chunk_v1(documents: List[Document]) -> List[Document]:
    """V1: Try SemanticChunker, fallback to RecursiveCharacterTextSplitter."""
    try:
        from langchain_experimental.text_splitter import SemanticChunker
        embeddings = _get_embeddings()
        splitter = SemanticChunker(
            embeddings=embeddings,
            add_start_index=True,
            breakpoint_threshold_type="gradient",
            breakpoint_threshold_amount=75,
            min_chunk_size=500,
        )
        chunks = []
        for doc in documents:
            chunks.extend(splitter.split_documents([doc]))
        return chunks
    except Exception as e:
        print(f"⚠️  V1 SemanticChunker 不可用 ({e})，使用 RecursiveCharacterTextSplitter")
        from langchain_text_splitters import RecursiveCharacterTextSplitter
        splitter = RecursiveCharacterTextSplitter(chunk_size=1200, chunk_overlap=200)
        chunks = []
        for doc in documents:
            chunks.extend(splitter.split_documents([doc]))
        return chunks


# ---------------------------------------------------------------------------
# Ingest to temporary collections
# ---------------------------------------------------------------------------

def ingest_to_collection(chunks: List[Document], collection_name: str, embeddings) -> Any:
    """Ingest chunks into a PGVector collection. Returns the vector store."""
    try:
        from langchain_postgres import PGVector
        vs = PGVector(
            collection_name=collection_name,
            connection=DATABASE_URL,
            embeddings=embeddings,
        )
    except ImportError:
        from langchain_community.vectorstores import PGVector
        vs = PGVector(
            collection_name=collection_name,
            connection_string=DATABASE_URL,
            embedding_function=embeddings,
            use_jsonb=True,
        )

    # Add in batches
    batch_size = 50
    for i in range(0, len(chunks), batch_size):
        batch = chunks[i:i + batch_size]
        vs.add_documents(batch)
        print(f"   ingested {min(i + batch_size, len(chunks))}/{len(chunks)}")

    return vs


def cleanup_collection(collection_name: str):
    """Best-effort cleanup of temporary collection."""
    try:
        import psycopg2
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor()
        # Delete collection entries
        cur.execute(
            "DELETE FROM langchain_pg_embedding WHERE collection_id IN "
            "(SELECT uuid FROM langchain_pg_collection WHERE name = %s)",
            (collection_name,),
        )
        cur.execute("DELETE FROM langchain_pg_collection WHERE name = %s", (collection_name,))
        conn.commit()
        cur.close()
        conn.close()
        print(f"   已清理临时 collection: {collection_name}")
    except Exception as e:
        print(f"   ⚠️  清理 {collection_name} 失败: {e}")


# ---------------------------------------------------------------------------
# Retrieval + Generation
# ---------------------------------------------------------------------------

def retrieval_test(vector_store, question: str, eval_llm, k: int = 10) -> Dict[str, Any]:
    """Run retrieval + answer generation for a single question."""
    retriever = vector_store.as_retriever(search_kwargs={"k": k})
    docs = retriever.invoke(question)
    contexts = [doc.page_content for doc in docs]
    context_metadata = [doc.metadata for doc in docs]

    context_text = "\n\n".join(contexts[:5])  # limit context for LLM
    prompt = f"""基于以下上下文回答问题。如果上下文不足以回答问题，请说明。

问题：{question}

上下文：
{context_text}

答案："""
    response = eval_llm.invoke([HumanMessage(content=prompt)])
    answer = response.content if hasattr(response, "content") else str(response)

    return {
        "contexts": contexts,
        "context_metadata": context_metadata,
        "answer": answer,
    }


# ---------------------------------------------------------------------------
# RAGAS scoring
# ---------------------------------------------------------------------------

def _nan_safe_avg(values: List[Any]) -> float:
    clean = []
    for v in values:
        if v is None:
            continue
        try:
            fv = float(v)
            if not (math.isnan(fv) or math.isinf(fv)):
                clean.append(fv)
        except (TypeError, ValueError):
            continue
    return round(sum(clean) / len(clean), 4) if clean else 0.0


def compute_ragas_scores(results: List[Dict[str, Any]], eval_llm, embeddings) -> List[Dict[str, Any]]:
    """Compute RAGAS metrics for a batch of results. Returns scored results."""
    try:
        from ragas import evaluate
        from ragas.metrics import Faithfulness, ContextRecall, AnswerRelevancy
        from datasets import Dataset

        # Try v0.2+ wrappers
        ragas_llm = eval_llm
        ragas_emb = embeddings
        try:
            from ragas.llms import LangchainLLMWrapper
            from ragas.embeddings import LangchainEmbeddingsWrapper
            ragas_llm = LangchainLLMWrapper(eval_llm)
            ragas_emb = LangchainEmbeddingsWrapper(embeddings)
        except ImportError:
            pass

        # Try v0.2+ column names
        try:
            dataset = Dataset.from_dict({
                "user_input": [r["question"] for r in results],
                "response": [r["answer"] for r in results],
                "retrieved_contexts": [r["contexts"] for r in results],
                "reference": [r["ground_truth"] for r in results],
            })
        except Exception:
            dataset = Dataset.from_dict({
                "question": [r["question"] for r in results],
                "answer": [r["answer"] for r in results],
                "contexts": [r["contexts"] for r in results],
                "ground_truth": [r["ground_truth"] for r in results],
            })

        metrics = [Faithfulness(), ContextRecall(), AnswerRelevancy()]

        try:
            from ragas.run_config import RunConfig
            run_cfg = RunConfig(timeout=90, max_retries=1, max_wait=90)
        except ImportError:
            run_cfg = None

        kwargs = {"dataset": dataset, "metrics": metrics, "llm": ragas_llm, "embeddings": ragas_emb}
        if run_cfg:
            kwargs["run_config"] = run_cfg

        eval_result = evaluate(**kwargs)
        df = eval_result.to_pandas()
        records = df.to_dict("records")

        # Merge back
        scored = []
        for i, r in enumerate(results):
            rec = records[i] if i < len(records) else {}
            scored.append({
                **r,
                "faithfulness": _safe_float(rec.get("faithfulness")),
                "context_recall": _safe_float(rec.get("context_recall")),
                "answer_relevancy": _safe_float(rec.get("answer_relevancy")),
            })
        return scored

    except Exception as e:
        print(f"⚠️  RAGAS 评估失败: {e}，使用 baseline 分数")
        return [{**r, "faithfulness": None, "context_recall": None, "answer_relevancy": None} for r in results]


def _safe_float(v, default=None):
    if v is None:
        return default
    try:
        fv = float(v)
        return default if (math.isnan(fv) or math.isinf(fv)) else round(fv, 4)
    except (TypeError, ValueError):
        return default


# ---------------------------------------------------------------------------
# Testset generation
# ---------------------------------------------------------------------------

def generate_testset(documents: List[Document], eval_llm, num_questions: int = 10) -> List[Dict[str, Any]]:
    """Generate test questions from documents using LLM."""
    from scripts.auto_eval_system import generate_testset_from_documents

    docs_dir = Path(documents[0].metadata.get("source", "")).parent
    return generate_testset_from_documents(docs_dir, num_questions=num_questions)


# ---------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------

def format_ab_report(v1_scores: List[Dict], v2_scores: List[Dict]) -> str:
    """Format end-to-end A/B comparison as Markdown."""
    lines = [
        "# Chunking A/B End-to-End RAGAS 评估报告",
        f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "## 总体指标对比",
        "",
        "| 指标 | V1 (SemanticChunker) | V2 (HeaderAware) | 胜出 |",
        "|------|---------------------|------------------|------|",
    ]

    for metric in ["faithfulness", "context_recall", "answer_relevancy"]:
        v1_avg = _nan_safe_avg([r.get(metric) for r in v1_scores])
        v2_avg = _nan_safe_avg([r.get(metric) for r in v2_scores])
        winner = "V2" if v2_avg > v1_avg else ("V1" if v1_avg > v2_avg else "平手")
        lines.append(f"| {metric} | {v1_avg:.4f} | {v2_avg:.4f} | {winner} |")

    lines.extend(["", "## 逐题对比", ""])
    lines.append("| # | 问题 | V1 faithfulness | V2 faithfulness | V1 context_recall | V2 context_recall |")
    lines.append("|---|------|----------------|----------------|-------------------|-------------------|")

    for i in range(min(len(v1_scores), len(v2_scores))):
        q = v1_scores[i].get("question", "")[:50]
        v1f = v1_scores[i].get("faithfulness", "N/A")
        v2f = v2_scores[i].get("faithfulness", "N/A")
        v1c = v1_scores[i].get("context_recall", "N/A")
        v2c = v2_scores[i].get("context_recall", "N/A")
        v1f_s = f"{v1f:.3f}" if isinstance(v1f, (int, float)) and v1f is not None else "N/A"
        v2f_s = f"{v2f:.3f}" if isinstance(v2f, (int, float)) and v2f is not None else "N/A"
        v1c_s = f"{v1c:.3f}" if isinstance(v1c, (int, float)) and v1c is not None else "N/A"
        v2c_s = f"{v2c:.3f}" if isinstance(v2c, (int, float)) and v2c is not None else "N/A"
        lines.append(f"| {i+1} | {q} | {v1f_s} | {v2f_s} | {v1c_s} | {v2c_s} |")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args():
    parser = argparse.ArgumentParser(description="Chunking A/B End-to-End 评估")
    parser.add_argument("--documents-dir", default=str(PROJECT_ROOT / "documents"))
    parser.add_argument("--testset", default=None, help="现有 testset JSON 路径")
    parser.add_argument("--output-dir", default=str(PROJECT_ROOT / "evaluation_results"))
    parser.add_argument("--num-questions", type=int, default=10)
    parser.add_argument("--max-docs", type=int, default=15)
    parser.add_argument("--keep-collections", action="store_true", help="不清理临时 collection")
    return parser.parse_args()


def main():
    args = parse_args()
    documents_dir = Path(args.documents_dir)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Validate env
    if not DATABASE_URL:
        print("❌ DATABASE_URL 未设置"); return
    if not os.getenv("NVIDIA_API_KEY"):
        print("❌ NVIDIA_API_KEY 未设置"); return

    # Load documents
    print(f"📂 加载文档: {documents_dir}")
    documents = load_documents(documents_dir, max_docs=args.max_docs)
    if not documents:
        print("❌ 未找到文档"); return
    print(f"✅ 加载 {len(documents)} 个文档")

    # Load or generate testset
    if args.testset and Path(args.testset).exists():
        testset = json.loads(Path(args.testset).read_text(encoding="utf-8"))
        print(f"✅ 加载 testset: {len(testset)} 个问题")
    else:
        print("🤖 生成 testset...")
        eval_llm = _get_eval_llm()
        testset = generate_testset(documents, eval_llm, num_questions=args.num_questions)
        # Save testset
        ts_path = output_dir / f"testset_ab_{timestamp}.json"
        ts_path.write_text(json.dumps(testset, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"💾 testset 已保存: {ts_path}")

    embeddings = _get_embeddings()
    eval_llm = _get_eval_llm()

    # ---- Pipeline V2 ----
    print("\n" + "=" * 60)
    print("🔧 Pipeline V2: ChunkingEngine (Header-Aware + Semantic)")
    print("=" * 60)
    v2_chunks = chunk_v2(documents)
    print(f"   生成 {len(v2_chunks)} 个 chunks")
    print("   Ingesting to PGVector...")
    v2_store = ingest_to_collection(v2_chunks, COLLECTION_V2, embeddings)

    print("   Running retrieval tests...")
    v2_results = []
    for i, item in enumerate(testset, 1):
        print(f"   [{i}/{len(testset)}] {item['question'][:50]}...")
        try:
            res = retrieval_test(v2_store, item["question"], eval_llm)
            v2_results.append({**item, **res})
        except Exception as e:
            print(f"   ❌ {e}")
            v2_results.append({**item, "contexts": [], "context_metadata": [], "answer": f"Error: {e}"})

    print("   Running RAGAS scoring...")
    v2_scored = compute_ragas_scores(v2_results, eval_llm, embeddings)

    # ---- Pipeline V1 ----
    print("\n" + "=" * 60)
    print("🔧 Pipeline V1: SemanticChunker (Gradient Breakpoint)")
    print("=" * 60)
    v1_chunks = chunk_v1(documents)
    print(f"   生成 {len(v1_chunks)} 个 chunks")
    print("   Ingesting to PGVector...")
    v1_store = ingest_to_collection(v1_chunks, COLLECTION_V1, embeddings)

    print("   Running retrieval tests...")
    v1_results = []
    for i, item in enumerate(testset, 1):
        print(f"   [{i}/{len(testset)}] {item['question'][:50]}...")
        try:
            res = retrieval_test(v1_store, item["question"], eval_llm)
            v1_results.append({**item, **res})
        except Exception as e:
            print(f"   ❌ {e}")
            v1_results.append({**item, "contexts": [], "context_metadata": [], "answer": f"Error: {e}"})

    print("   Running RAGAS scoring...")
    v1_scored = compute_ragas_scores(v1_results, eval_llm, embeddings)

    # ---- Reports ----
    print("\n" + "=" * 60)
    print("📊 生成报告")
    print("=" * 60)

    # JSON detail
    detail = {
        "timestamp": timestamp,
        "documents_count": len(documents),
        "testset_count": len(testset),
        "v1": {"chunk_count": len(v1_chunks), "scores": v1_scored},
        "v2": {"chunk_count": len(v2_chunks), "scores": v2_scored},
    }
    json_path = output_dir / f"chunking_ab_e2e_{timestamp}.json"
    json_path.write_text(json.dumps(detail, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    print(f"💾 JSON 详细报告: {json_path}")

    # Markdown comparison
    md_content = format_ab_report(v1_scored, v2_scored)
    md_path = output_dir / f"chunking_ab_e2e_report_{timestamp}.md"
    md_path.write_text(md_content, encoding="utf-8")
    print(f"📊 Markdown 对比报告: {md_path}")

    # Console summary
    print("\n" + "=" * 60)
    print("📋 快速摘要")
    print("=" * 60)
    for metric in ["faithfulness", "context_recall", "answer_relevancy"]:
        v1_avg = _nan_safe_avg([r.get(metric) for r in v1_scored])
        v2_avg = _nan_safe_avg([r.get(metric) for r in v2_scored])
        winner = "V2 ✅" if v2_avg > v1_avg else ("V1 ✅" if v1_avg > v2_avg else "平手")
        print(f"  {metric:25s}  V1={v1_avg:.4f}  V2={v2_avg:.4f}  → {winner}")

    # Cleanup
    if not args.keep_collections:
        print("\n🧹 清理临时 collections...")
        cleanup_collection(COLLECTION_V1)
        cleanup_collection(COLLECTION_V2)

    print("\n✅ A/B End-to-End 评估完成！")


if __name__ == "__main__":
    main()
