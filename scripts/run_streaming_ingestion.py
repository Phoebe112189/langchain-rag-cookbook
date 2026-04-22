#!/usr/bin/env python3
"""
Streaming Ingestion Pipeline V3 — CLI Entry Point

Usage:
    python scripts/run_streaming_ingestion.py --source documents/public documents/research
    python scripts/run_streaming_ingestion.py --source documents/public --resume
    python scripts/run_streaming_ingestion.py --source documents/test --dry-run

Environment variables (see .env.template):
    STREAMING_PIPELINE_V3=true         Enable V3 pipeline
    PIPELINE_PROCESS_WORKERS=2         CPU-bound worker count
    PIPELINE_THREAD_WORKERS=4          I/O-bound worker count
    PIPELINE_LLM_CONCURRENCY=5         Max concurrent LLM calls
    PIPELINE_EMBED_CONCURRENCY=3       Max concurrent embedding batches
    PIPELINE_MAX_RSS_MB=4096           Memory circuit breaker threshold
"""
from __future__ import annotations

import argparse
import asyncio
import logging
import os
import sys
from pathlib import Path

# Add project root to path
PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from dotenv import load_dotenv

load_dotenv()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Streaming Ingestion Pipeline V3"
    )
    parser.add_argument(
        "--source",
        nargs="+",
        required=True,
        help="Source directories containing Markdown files",
    )
    parser.add_argument(
        "--glob",
        default="**/*.md",
        help="Glob pattern for file matching (default: **/*.md)",
    )
    parser.add_argument(
        "--checkpoint-db",
        default=".pipeline_checkpoint.db",
        help="Path to SQLite checkpoint database",
    )
    parser.add_argument(
        "--resume",
        action="store_true",
        help="Resume from last checkpoint (skip completed files)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Scan files and show stats without processing",
    )
    parser.add_argument(
        "--no-summary",
        action="store_true",
        help="Disable LLM summary generation in chunking",
    )
    parser.add_argument(
        "--no-graph",
        action="store_true",
        help="Skip Neo4j graph sync stage",
    )
    parser.add_argument(
        "--log-level",
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        help="Logging level",
    )
    return parser.parse_args()


def setup_logging(level: str) -> None:
    logging.basicConfig(
        level=getattr(logging, level),
        format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
        datefmt="%H:%M:%S",
    )
    # Quieten noisy libraries
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)


def build_summary_llm(no_summary: bool):
    """Build the summary LLM or return None."""
    if no_summary:
        return None
    try:
        from rag.llm_factory import build_primary_llm

        api_key = os.getenv("DEEPSEEK_API_KEY")
        if not api_key:
            logging.getLogger(__name__).warning(
                "DEEPSEEK_API_KEY not set, disabling summary generation"
            )
            return None
        return build_primary_llm(
            temperature=0.1,
            deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
            deepseek_api_key=api_key,
            deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
        )
    except Exception as e:
        logging.getLogger(__name__).warning("Summary LLM init failed: %s", e)
        return None


def build_vector_store():
    """Build PGVector store or return None."""
    try:
        from langchain_community.vectorstores import PGVector

        from rag.embedding_engine import get_embeddings

        db_url = os.getenv("DATABASE_URL")
        if not db_url:
            logging.getLogger(__name__).warning(
                "DATABASE_URL not set, skipping vector store"
            )
            return None

        embeddings = get_embeddings()
        return PGVector.from_documents(
            documents=[],
            embedding=embeddings,
            connection_string=db_url,
            collection_name=os.getenv("EMBEDDING_COLLECTION", "financial-kb"),
            create_extension=True,
            use_jsonb=True,
        )
    except Exception as e:
        logging.getLogger(__name__).warning("Vector store init failed: %s", e)
        return None


def build_neo4j_driver(no_graph: bool):
    """Build Neo4j driver or return None."""
    if no_graph:
        return None
    try:
        from neo4j import GraphDatabase

        uri = os.getenv("NEO4J_URI")
        user = os.getenv("NEO4J_USER")
        pwd = os.getenv("NEO4J_PASSWORD")
        if not uri:
            return None
        return GraphDatabase.driver(uri, auth=(user, pwd))
    except Exception:
        return None


def dry_run(source_dirs: list[str], glob_pattern: str) -> None:
    """Just scan and report file counts."""
    print("\n=== DRY RUN ===\n")
    total = 0
    for src in source_dirs:
        p = Path(src)
        if not p.exists():
            print(f"  [SKIP] {src} (not found)")
            continue
        files = list(p.glob(glob_pattern))
        total += len(files)
        print(f"  {src}: {len(files)} files")
    print(f"\n  Total: {total} files to process")
    print("  (Use without --dry-run to actually process)\n")


async def main() -> None:
    args = parse_args()
    setup_logging(args.log_level)

    if args.dry_run:
        dry_run(args.source, args.glob)
        return

    from rag.pipeline.resource_governor import GovernorConfig
    from rag.pipeline.streaming_pipeline import StreamingIngestionPipeline

    config = GovernorConfig()
    summary_llm = build_summary_llm(args.no_summary)
    vector_store = build_vector_store()
    neo4j_driver = build_neo4j_driver(args.no_graph)

    pipeline = StreamingIngestionPipeline(
        source_dirs=args.source,
        config=config,
        checkpoint_db=args.checkpoint_db,
        summary_llm=summary_llm,
        vector_store=vector_store,
        neo4j_driver=neo4j_driver,
        glob_pattern=args.glob,
    )

    print("\n" + "=" * 60)
    print("  Streaming Ingestion Pipeline V3")
    print("=" * 60)
    print(f"  Sources:   {', '.join(args.source)}")
    print(f"  Pattern:   {args.glob}")
    print(f"  Summary:   {'ON' if summary_llm else 'OFF'}")
    print(f"  VectorDB:  {'ON' if vector_store else 'OFF'}")
    print(f"  Neo4j:     {'ON' if neo4j_driver else 'OFF'}")
    print(f"  Workers:   process={config.process_pool_workers}, thread={config.thread_pool_workers}")
    print(f"  LLM sem:   {config.llm_concurrency}")
    print(f"  Embed sem: {config.embed_concurrency}")
    print(f"  Max RSS:   {config.max_rss_mb}MB")
    print("=" * 60 + "\n")

    stats = await pipeline.run()

    print("\n" + "=" * 60)
    print("  Pipeline Complete!")
    print("=" * 60)
    for k, v in stats.to_dict().items():
        print(f"  {k}: {v}")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    asyncio.run(main())
