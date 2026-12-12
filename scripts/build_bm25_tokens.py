"""为指定 collection 生成中文 BM25 词元（bm25_text），依赖同目录 sql 里的列。

用法：
    python scripts/build_bm25_tokens.py [collection_name]
默认 collection 取环境变量 COLLECTION_NAME，否则 financial-kb-qwen3。
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

import psycopg2
from dotenv import load_dotenv
from psycopg2.extras import execute_values

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

ASCII = re.compile(r"[a-z0-9_]+")
CJK = re.compile(r"[\u4e00-\u9fff]+")


def tokens(text: str) -> list[str]:
    text = (text or "").lower()
    out = ASCII.findall(text)
    try:
        import jieba
    except ImportError:  # 退化为二元组
        for run in CJK.findall(text):
            if len(run) == 1:
                out.append(run)
            else:
                out.extend(run[i : i + 2] for i in range(len(run) - 1))
        return out
    for word in jieba.lcut(text):
        word = word.strip()
        if len(word) >= 2 and CJK.fullmatch(word):
            out.append(word)
    return out


def main() -> int:
    collection = sys.argv[1] if len(sys.argv) > 1 else os.getenv("COLLECTION_NAME", "financial-kb-qwen3")
    conn = psycopg2.connect(os.environ["DATABASE_URL"])
    conn.autocommit = False
    cur = conn.cursor()
    cur.execute("select uuid from langchain_pg_collection where name=%s", (collection,))
    row = cur.fetchone()
    if not row:
        print(f"collection 不存在: {collection}")
        return 1
    coll = row[0]

    cur.execute(
        "select count(*) from langchain_pg_embedding where collection_id=%s and bm25_text is null",
        (coll,),
    )
    total = cur.fetchone()[0]
    print(f"todo: {total}")
    done = 0
    while True:
        cur.execute(
            "select id, document from langchain_pg_embedding "
            "where collection_id=%s and bm25_text is null limit 500",
            (coll,),
        )
        rows = cur.fetchall()
        if not rows:
            break
        payload = [(" ".join(tokens(doc)), rid) for rid, doc in rows]
        execute_values(
            cur,
            "update langchain_pg_embedding set bm25_text=v.t "
            "from (values %s) as v(t,id) where langchain_pg_embedding.id=v.id",
            payload,
        )
        conn.commit()
        done += len(rows)
        print(f"{done}/{total}")
    print("done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
