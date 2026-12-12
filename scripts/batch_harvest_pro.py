#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
batch_harvest_pro.py — 批处理版统一数据收割

- 遍历指定目录下所有 .md 和 .json
- 使用 harvest_progress.log 记录已成功文件，跳过已处理
- 复用 unified_data_harvester 的 process_json_file / ingest_markdown_file / check_md_in_database
- 捕获 API 超时等异常，记录到 harvest_errors.log 且不中断批处理
- 终端实时显示 [当前/总数] 正在处理: 文件名
"""

import os
import sys
import argparse
from pathlib import Path
from datetime import datetime
from typing import List, Set, Tuple

# 保证可导入同目录的 unified_data_harvester 与项目根目录的 record_manager
_SCRIPTS = Path(__file__).resolve().parent
_PROJECT_ROOT = _SCRIPTS.parent
sys.path.insert(0, str(_PROJECT_ROOT))
sys.path.insert(0, str(_SCRIPTS))

import unified_data_harvester as harv

# 常用超时相关异常（按名称兼容不同环境）
def _is_likely_timeout(e):
    t = type(e).__name__
    if "Timeout" in t or "timeout" in str(e).lower():
        return True
    try:
        import requests
        if isinstance(e, (requests.exceptions.Timeout, requests.exceptions.ConnectTimeout, requests.exceptions.ReadTimeout)):
            return True
    except Exception:
        pass
    try:
        import urllib3
        if isinstance(e, (urllib3.exceptions.TimeoutError, urllib3.exceptions.ReadTimeoutError)):
            return True
    except Exception:
        pass
    return False


def _collect_md_and_json(root: Path) -> Tuple[List[str], List[str]]:
    """递归收集 root 下所有 .md 和 .json 的绝对路径，排序后返回 (md_list, json_list)。"""
    root = Path(root).resolve()
    if not root.is_dir():
        return [], []
    md_list, json_list = [], []
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        s = str(p.resolve())
        if p.suffix.lower() == ".md":
            md_list.append(s)
        elif p.suffix.lower() == ".json":
            json_list.append(s)
    md_list.sort()
    json_list.sort()
    return md_list, json_list


def _load_done_set(log_path: Path) -> Set[str]:
    """从 harvest_progress.log 读取已成功路径集合（每行一条绝对路径，忽略空行和 # 注释）。"""
    out = set()
    if not log_path.exists():
        return out
    try:
        with open(log_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    out.add(line)
    except Exception:
        pass
    return out


def _append_progress(log_path: Path, path: str, fh=None) -> None:
    """向 progress log 追加一行并立即落盘。若传入 fh 则写入 fh 并 flush，否则按路径打开追加。"""
    line = Path(path).resolve().as_posix() + "\n"
    if fh is not None:
        fh.write(line)
        fh.flush()
        try:
            os.fsync(fh.fileno())
        except Exception:
            pass
        return
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(line)
        f.flush()
        try:
            os.fsync(f.fileno())
        except Exception:
            pass


def _append_error(err_path: Path, path: str, message: str) -> None:
    """向 harvest_errors.log 追加一行：path \t message \t iso_ts。"""
    with open(err_path, "a", encoding="utf-8") as f:
        f.write(f"{path}\t{message}\t{datetime.now().isoformat()}\n")
        f.flush()


def main():
    ap = argparse.ArgumentParser(description="批量执行 unified_data_harvester 逻辑，支持进度日志与异常记录")
    ap.add_argument(
        "--dir",
        default=getattr(harv, "DOCUMENTS_ROOT", str(_PROJECT_ROOT / "documents")),
        help="遍历此目录下的 .md 和 .json（默认: DOCUMENTS_ROOT）",
    )
    ap.add_argument(
        "--log-dir",
        default=str(_PROJECT_ROOT),
        help="harvest_progress.log 与 harvest_errors.log 所在目录（默认: 项目根目录）",
    )
    ap.add_argument(
        "--dry-run",
        action="store_true",
        help="只列出待处理文件，不初始化 DB/API 且不执行处理",
    )
    args = ap.parse_args()

    root = Path(args.dir).resolve()
    log_dir = Path(args.log_dir).resolve()
    progress_log = log_dir / "harvest_progress.log"
    errors_log = log_dir / "harvest_errors.log"

    # 1) 收集文件与已处理集合
    md_list, json_list = _collect_md_and_json(root)
    all_paths = sorted(md_list + json_list)
    done = _load_done_set(progress_log)
    # 与 progress 中 as_posix 格式一致，避免 Windows 下反斜杠与正斜杠不一致
    to_process = [p for p in all_paths if Path(p).resolve().as_posix() not in done]

    print(f"📂 扫描目录: {root}")
    print(f"   .md: {len(md_list)}, .json: {len(json_list)}, 合计: {len(all_paths)}")
    print(f"   已在 harvest_progress.log: {len(done)}, 待处理: {len(to_process)}")
    print(f"   进度日志: {progress_log}")
    print(f"   错误日志: {errors_log}")

    if not to_process:
        print("   无待处理文件，退出。")
        return 0

    if args.dry_run:
        print("\n[--dry-run] 待处理列表:")
        for i, p in enumerate(to_process, 1):
            print(f"   [{i}/{len(to_process)}] {os.path.basename(p)}")
        return 0

    # 2) 初始化 harvester 依赖（与 run_harvester 一致）
    try:
        record_manager = harv.RecordManager()
    except Exception as e:
        print(f"❌ RecordManager 初始化失败: {e}")
        return 1
    try:
        from rag.embedding_engine import get_embeddings
        embeddings = get_embeddings()
        vector_store = harv.PGVector(
            collection_name=harv.COLLECTION_NAME,
            connection_string=harv.DATABASE_URL,
            embedding_function=embeddings,
            use_jsonb=True,
        )
    except Exception as e:
        print(f"❌ 向量化/ PGVector 初始化失败: {e}")
        return 1
    try:
        import psycopg2
        from psycopg2.extras import RealDictCursor
        conn = psycopg2.connect(harv.DATABASE_URL)
        cur = conn.cursor(cursor_factory=RealDictCursor)
    except Exception as e:
        print(f"❌ 数据库连接失败: {e}")
        return 1

    neo4j_driver = None
    if getattr(harv, "NEO4J_AVAILABLE", False) and harv.NEO4J_PASSWORD:
        try:
            auth = (harv.NEO4J_USER, harv.NEO4J_PASSWORD)
            neo4j_driver = harv.GraphDatabase.driver(harv.NEO4J_URI, auth=auth)
            with neo4j_driver.session() as s:
                s.run("RETURN 1")
        except Exception as e:
            print(f"⚠️ Neo4j 连接失败，仅做 Supabase 同步: {e}")
            neo4j_driver = None

    # 3) 逐个处理
    total = len(to_process)
    stats = {"success": 0, "skip": 0, "error": 0}
    progress_fh = open(progress_log, "a", encoding="utf-8")

    try:
        for i, path in enumerate(to_process):
            base = os.path.basename(path)
            print(f"[{i+1}/{total}] 正在处理: {base}")

            try:
                if Path(path).suffix.lower() == ".json":
                    res = harv.process_json_file(
                        path, md_list, cur, conn, neo4j_driver,
                        embeddings, vector_store, record_manager,
                    )
                    if res == "success":
                        _append_progress(progress_log, path, progress_fh)
                        stats["success"] += 1
                    elif res in ("pending", "missing_md"):
                        stats["skip"] += 1
                    else:
                        _append_error(errors_log, path, res)
                        stats["error"] += 1
                        print(f"   ⚠️ 结果: {res}（已记入 {errors_log.name}）")

                else:
                    # .md: 仅做向量化（若库中已有则视为成功并记入 progress，避免重复检查）
                    if harv.check_md_in_database(base, cur):
                        _append_progress(progress_log, path, progress_fh)
                        stats["success"] += 1
                    else:
                        harv.ingest_markdown_file(path, embeddings, vector_store)
                        _append_progress(progress_log, path, progress_fh)
                        stats["success"] += 1

            except Exception as e:
                _append_error(errors_log, path, f"{type(e).__name__}: {e}")
                stats["error"] += 1
                tag = "（疑似 API 超时）" if _is_likely_timeout(e) else ""
                print(f"   ❌ 报错（已记录，继续）{tag}: {e}")

    finally:
        progress_fh.close()
        cur.close()
        conn.close()
        if neo4j_driver:
            try:
                neo4j_driver.close()
            except Exception:
                pass

    print("\n" + "=" * 50)
    print("📊 批处理汇总：")
    print(f"   成功/跳过: {stats['success']}, 跳过(pending/missing_md): {stats['skip']}, 报错: {stats['error']}")
    print("=" * 50)
    return 0 if stats["error"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
