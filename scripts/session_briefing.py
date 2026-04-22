#!/usr/bin/env python3
"""
Session Briefing Generator

Standalone script that generates a structured session briefing
from the AgentMemoryStore. Designed to be piped to clipboard
or included in a system prompt at session start.

Usage:
    python scripts/session_briefing.py
    python scripts/session_briefing.py | pbcopy   # macOS clipboard
    python scripts/session_briefing.py --json      # JSON output
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from rag.agent_memory import AgentMemoryStore  # noqa: E402


def main() -> None:
    json_mode = "--json" in sys.argv

    with AgentMemoryStore() as mem:
        if json_mode:
            data = {
                "phase": mem.get_kv("current_phase"),
                "active_tasks": mem.get_active_tasks(),
                "latest_eval": mem.get_latest_eval(),
                "recent_decisions": mem.get_recent_decisions(5),
                "known_issues": mem.get_kv("known_issues"),
                "kv": mem.get_all_kv(),
            }
            print(json.dumps(data, default=str, ensure_ascii=False, indent=2))
        else:
            print(mem.generate_briefing())


if __name__ == "__main__":
    main()
