#!/usr/bin/env python3
"""
Backfill required metadata fields for existing rows in langchain_pg_embedding.

Target fields:
- source
- doc_id
- publish_date_iso OR observation_time
- ticker_candidates (fallback to tickers/ticker if available)

Behavior:
- Only fills missing/empty fields (never overwrites existing non-empty values)
- Supports dry-run (default) and --apply
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import psycopg2
from psycopg2.extras import Json, RealDictCursor
from dotenv import load_dotenv


COLLECTION_NAME = "my-documents"
MASTER_ENTITIES_PATH = Path(__file__).resolve().parent.parent / "config" / "master_entities.json"
DATE_PATTERNS = [
    re.compile(r"(20\d{2})[-_/\.]([01]?\d)[-_/\.]([0-3]?\d)"),
    re.compile(r"(20\d{2})([01]\d)([0-3]\d)"),
]
TICKER_RE = re.compile(r"\b[A-Z]{1,5}\b")
COMMON_NON_TICKERS = {
    "THE", "AND", "FOR", "WITH", "FROM", "THIS", "THAT", "WILL", "ARE",
    "USD", "RMB", "EPS", "PE", "AI", "GPU", "CPU", "Q1", "Q2", "Q3", "Q4",
}
TRUSTED_SOURCE_DATE_RE = re.compile(r"(?<!\d)(20\d{2})[-_/\.]?([01]\d)[-_/\.]?([0-3]\d)(?!\d)")
DEFAULT_AMBIGUOUS_TICKERS = {
    "A", "IT", "ON", "ALL", "HAS", "KEY", "TEAM", "TECH", "J", "L", "V", "Q",
}


def load_env() -> None:
    project_root = Path(__file__).resolve().parent.parent
    load_dotenv(project_root / ".env", override=False)
    load_dotenv(override=False)


def normalize_database_url(url: str) -> str:
    if url.startswith("postgresql+psycopg://"):
        return url.replace("postgresql+psycopg://", "postgresql://", 1)
    if url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql://", 1)
    return url


def is_empty(value: Any) -> bool:
    if value is None:
        return True
    if isinstance(value, str) and not value.strip():
        return True
    if isinstance(value, (list, dict)) and len(value) == 0:
        return True
    return False


def parse_date_to_iso(raw: str) -> Optional[str]:
    text = (raw or "").strip()
    if not text:
        return None
    for pat in DATE_PATTERNS:
        m = pat.search(text)
        if not m:
            continue
        y, mo, d = m.group(1), m.group(2), m.group(3)
        try:
            dt = datetime(int(y), int(mo), int(d), tzinfo=timezone.utc)
            return dt.strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None


def parse_date_from_source(source: str) -> Optional[str]:
    text = (source or "").strip()
    if not text:
        return None
    m = TRUSTED_SOURCE_DATE_RE.search(text)
    if not m:
        return None
    y, mo, d = m.group(1), m.group(2), m.group(3)
    try:
        dt = datetime(int(y), int(mo), int(d), tzinfo=timezone.utc)
        return dt.strftime("%Y-%m-%d")
    except ValueError:
        return None


def load_ticker_universe() -> set[str]:
    if not MASTER_ENTITIES_PATH.exists():
        return set()
    try:
        with open(MASTER_ENTITIES_PATH, "r", encoding="utf-8") as f:
            cfg = json.load(f)
        tickers = cfg.get("tickers", {}) if isinstance(cfg, dict) else {}
        return {str(k).upper().strip() for k in tickers.keys() if str(k).strip()}
    except Exception:
        return set()


def load_ambiguous_tickers() -> set[str]:
    raw = os.getenv("BACKFILL_AMBIGUOUS_TICKERS", "")
    if not raw.strip():
        return set(DEFAULT_AMBIGUOUS_TICKERS)
    return {x.strip().upper() for x in raw.split(",") if x.strip()}


def derive_source(metadata: Dict[str, Any]) -> Optional[str]:
    for key in ("source", "source_path", "file_path", "file_name"):
        v = metadata.get(key)
        if isinstance(v, str) and v.strip():
            return v.strip()
    return None


def derive_doc_id(metadata: Dict[str, Any], source: Optional[str], doc_text: str) -> str:
    for key in ("doc_id", "parent_doc_id", "chunk_id"):
        v = metadata.get(key)
        if isinstance(v, str) and v.strip():
            return v.strip()
    if source:
        src = source.strip()
        if src:
            return f"src:{hashlib.sha1(src.encode('utf-8')).hexdigest()[:16]}"
    seed = (doc_text or "")[:400]
    return f"doc:{hashlib.sha1(seed.encode('utf-8')).hexdigest()[:16]}"


def derive_publish_date_iso(metadata: Dict[str, Any], source: Optional[str], doc_text: str) -> Optional[str]:
    # 优先信任结构化字段
    for key in ("publish_date_iso", "publish_date", "published_at", "date"):
        v = metadata.get(key)
        if isinstance(v, str):
            parsed = parse_date_to_iso(v)
            if parsed:
                return parsed
    # 仅从 source 路径/文件名推断，不再从 chunk 正文推断（误伤高）
    parsed = parse_date_from_source(source or "")
    if parsed:
        return parsed
    return None


def to_unix_ts(date_iso: str) -> Optional[int]:
    try:
        dt = datetime.strptime(date_iso, "%Y-%m-%d").replace(tzinfo=timezone.utc)
        return int(dt.timestamp())
    except Exception:
        return None


def normalize_ticker_list(value: Any) -> List[str]:
    if isinstance(value, list):
        return [str(v).upper().strip() for v in value if str(v).strip()]
    if isinstance(value, str):
        try:
            parsed = json.loads(value)
            if isinstance(parsed, list):
                return [str(v).upper().strip() for v in parsed if str(v).strip()]
        except Exception:
            parts = re.split(r"[,;/\s]+", value)
            return [p.upper().strip() for p in parts if p.strip()]
    return []


def has_explicit_ticker_signal(text: str, ticker: str) -> bool:
    if not text or not ticker:
        return False
    t = re.escape(ticker.upper())
    patterns = [
        rf"\${t}\b",
        rf"\b{t}\s+(US|UW|OQ|N|NYSE|NASDAQ)\b",
        rf"\b(TICKER|SYMBOL)\s*[:：]\s*{t}\b",
    ]
    upper_text = text.upper()
    return any(re.search(p, upper_text) for p in patterns)


def extract_ticker_candidates(
    metadata: Dict[str, Any],
    source: Optional[str],
    doc_text: str,
    ticker_universe: set[str],
    ambiguous_tickers: set[str],
    include_ambiguous: bool,
) -> List[str]:
    candidates: List[str] = []
    # 1) 结构化字段优先
    candidates.extend(normalize_ticker_list(metadata.get("ticker_candidates")))
    candidates.extend(normalize_ticker_list(metadata.get("tickers")))
    ticker = metadata.get("ticker")
    if isinstance(ticker, str) and ticker.strip():
        candidates.append(ticker.upper().strip())

    # 结构化字段已有值则直接返回（去重后）
    if candidates:
        seen = set()
        uniq: List[str] = []
        for t in candidates:
            if t and t not in seen:
                seen.add(t)
                uniq.append(t)
        return uniq[:20]

    # 2) 仅从文本提取“在 ticker universe 内”的 token，避免脏词注入
    scan_text = " ".join([source or "", doc_text[:4000]])
    for token in TICKER_RE.findall(scan_text.upper()):
        if token in COMMON_NON_TICKERS:
            continue
        if ticker_universe and token not in ticker_universe:
            continue
        # 1-2 位 ticker 在自然语言中误触发概率极高，仅允许显式证券信号
        if len(token) <= 2 and not has_explicit_ticker_signal(scan_text, token):
            continue
        if (token in ambiguous_tickers) and (not include_ambiguous):
            if not has_explicit_ticker_signal(scan_text, token):
                continue
        candidates.append(token)

    # stable unique order
    seen = set()
    uniq: List[str] = []
    for t in candidates:
        if t and t not in seen:
            seen.add(t)
            uniq.append(t)
    return uniq[:8]


def compute_patch(
    metadata: Dict[str, Any],
    document: str,
    ticker_universe: set[str],
    ambiguous_tickers: set[str],
    include_ambiguous: bool,
) -> Dict[str, Any]:
    patch: Dict[str, Any] = {}
    source = derive_source(metadata)
    if is_empty(metadata.get("source")) and source:
        patch["source"] = source

    if is_empty(metadata.get("doc_id")):
        patch["doc_id"] = derive_doc_id(metadata, source, document or "")

    has_publish = not is_empty(metadata.get("publish_date_iso"))
    has_obs = not is_empty(metadata.get("observation_time"))
    if not (has_publish or has_obs):
        pub_iso = derive_publish_date_iso(metadata, source, document or "")
        if pub_iso:
            patch["publish_date_iso"] = pub_iso
            obs = to_unix_ts(pub_iso)
            if obs is not None:
                patch["observation_time"] = obs

    has_ticker_candidates = not is_empty(metadata.get("ticker_candidates"))
    has_tickers = not is_empty(metadata.get("tickers"))
    has_ticker = not is_empty(metadata.get("ticker"))
    if not (has_ticker_candidates or has_tickers or has_ticker):
        cands = extract_ticker_candidates(
            metadata,
            source,
            document or "",
            ticker_universe,
            ambiguous_tickers,
            include_ambiguous,
        )
        if cands:
            patch["ticker_candidates"] = cands

    return patch


def main() -> None:
    parser = argparse.ArgumentParser(description="Backfill required metadata fields")
    parser.add_argument("--apply", action="store_true", help="Apply updates to database")
    parser.add_argument("--limit", type=int, default=5000, help="Max rows to scan")
    parser.add_argument("--sample", type=int, default=10, help="Max sample rows to print")
    parser.add_argument(
        "--include-ambiguous",
        action="store_true",
        help="Allow ambiguous tickers (e.g. IT/ON/ALL) without strict blocking",
    )
    args = parser.parse_args()

    load_env()
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise SystemExit("❌ DATABASE_URL not set")
    database_url = normalize_database_url(database_url)
    ticker_universe = load_ticker_universe()
    ambiguous_tickers = load_ambiguous_tickers()
    print(f"Ticker universe size: {len(ticker_universe)}")
    print(f"Ambiguous ticker guard size: {len(ambiguous_tickers)}")

    conn = psycopg2.connect(database_url)
    cur = conn.cursor(cursor_factory=RealDictCursor)

    cur.execute(
        """
        SELECT id, document, cmetadata
        FROM langchain_pg_embedding
        WHERE collection_id = (
            SELECT uuid FROM langchain_pg_collection WHERE name = %s
        )
        LIMIT %s
        """,
        (COLLECTION_NAME, args.limit),
    )
    rows = cur.fetchall()

    to_update: List[Tuple[str, Dict[str, Any], Dict[str, Any]]] = []
    patch_field_counts = {"source": 0, "doc_id": 0, "publish_date_iso": 0, "observation_time": 0, "ticker_candidates": 0}
    for row in rows:
        metadata = row["cmetadata"] or {}
        patch = compute_patch(
            metadata,
            row.get("document") or "",
            ticker_universe,
            ambiguous_tickers,
            args.include_ambiguous,
        )
        if patch:
            to_update.append((str(row["id"]), metadata, patch))
            for k in patch.keys():
                if k in patch_field_counts:
                    patch_field_counts[k] += 1

    print(f"Scanned rows: {len(rows)}")
    print(f"Rows needing patch: {len(to_update)}")
    print(f"Mode: {'APPLY' if args.apply else 'DRY-RUN'}")
    print(f"Patch field counts: {patch_field_counts}")

    for rid, meta, patch in to_update[: args.sample]:
        print(f"- id={rid}")
        print(f"  patch={json.dumps(patch, ensure_ascii=False)}")

    if args.apply and to_update:
        updated = 0
        for rid, _meta, patch in to_update:
            cur.execute(
                "UPDATE langchain_pg_embedding SET cmetadata = cmetadata || %s WHERE id = %s",
                (Json(patch), rid),
            )
            updated += 1
        conn.commit()
        print(f"✅ Updated rows: {updated}")
    else:
        conn.rollback()
        if not args.apply:
            print("ℹ️ Dry-run only. Use --apply to write changes.")

    cur.close()
    conn.close()


if __name__ == "__main__":
    main()
