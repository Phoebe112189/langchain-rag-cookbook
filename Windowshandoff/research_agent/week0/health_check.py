from __future__ import annotations

from typing import Dict

from research_agent.storage import storage_healthcheck


def run_health_check() -> Dict[str, str]:
    results: Dict[str, str] = {}

    # Storage
    results["storage"] = storage_healthcheck()

    # Neo4j
    try:
        from research_agent.graph.delta import _run_neo4j_query
        r = _run_neo4j_query("RETURN 1 AS ok", {})
        results["neo4j"] = "ok" if r else "unreachable"
    except Exception as e:
        results["neo4j"] = f"error:{e}"

    # DeepSeek
    import os
    if os.environ.get("DEEPSEEK_API_KEY"):
        results["deepseek"] = "configured"
    else:
        results["deepseek"] = "missing_api_key"

    return results


if __name__ == "__main__":
    import json
    print(json.dumps(run_health_check(), indent=2, ensure_ascii=False))
