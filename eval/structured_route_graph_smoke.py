"""主图结构化路由 smoke（需要完整 venv，不进 CI）。

本地没有 Supabase/向量库时，用一个不连库的 PGVector 替身；没有 NVIDIA key 时
用一个不发请求的 embeddings 替身。结构化路径本身是真的：真目录、真 SQLite、
真规则规划器、真执行器、真 LangGraph。

用法（在仓库根目录，用装了完整依赖的 venv）：
    STRUCTURED_ROUTE_ENABLED=1 python eval/structured_route_graph_smoke.py
    # 本地 Supabase 已起、要跑真检索时：
    SMOKE_REAL_DEPS=1 STRUCTURED_ROUTE_ENABLED=1 python eval/structured_route_graph_smoke.py
"""
from __future__ import annotations

import json
import logging
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

os.environ.setdefault("STRUCTURED_ROUTE_ENABLED", "1")
os.environ.setdefault("ROUTER_TRACE_ENABLED", "0")
logging.disable(logging.INFO)


class _NoPGVector:
    """不连库的 PGVector 替身：只为让模块导入通过，结构化路径用不到它。"""

    def __init__(self, *args, **kwargs):
        pass

    @classmethod
    def from_existing_index(cls, *args, **kwargs):
        return cls()


def _install_stubs() -> None:
    # SMOKE_REAL_DEPS=1：不替换任何边界，直接连本地 Supabase 跑真检索。
    if os.getenv("SMOKE_REAL_DEPS") == "1":
        return

    import langchain_postgres

    langchain_postgres.PGVector = _NoPGVector

    if not os.getenv("NVIDIA_API_KEY"):
        import langchain_nvidia_ai_endpoints

        class _NoEmbeddings:
            def __init__(self, *args, **kwargs):
                pass

        langchain_nvidia_ai_endpoints.NVIDIAEmbeddings = _NoEmbeddings


CASES = [
    ("标普500市盈率现在是多少", "structured", "ok", ""),
    ("今天纳斯达克成交额多少", "local", "guarded", "zero_value_suspect"),
    ("标普500股息率现在几个点", "local", "guarded", "planner_shape_mismatch"),
]


def main() -> int:
    _install_stubs()
    from langchain_core.messages import HumanMessage
    import rag.agentic_rag_us_stock as graph_module

    failed = 0
    for question, want_route, want_status, want_reason in CASES:
        state = graph_module.graph.invoke({"messages": [HumanMessage(content=question)]})
        structured = state.get("structured_answer") or {}
        actual = (
            state.get("route_target"),
            structured.get("status"),
            structured.get("reason", ""),
        )
        ok = actual[0] == want_route and actual[1] == want_status and (
            not want_reason or actual[2] == want_reason
        )
        failed += 0 if ok else 1
        print(
            f"{'PASS' if ok else 'FAIL'} {question} -> route={actual[0]} "
            f"status={actual[1]} reason={actual[2] or '-'} "
            f"| final={str(state['messages'][-1].content)[:60]!r}"
        )
        print("   structured_answer:", json.dumps(structured, ensure_ascii=False)[:220])

    print(f"\n{len(CASES) - failed}/{len(CASES)} 通过")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
