#!/usr/bin/env python3
"""
Claude Code Stop Hook — auto-import session into UCB.

Reads hook input from stdin, imports the session transcript
via import_claude_session.py. Best-effort, never blocks exit.
"""
import json
import os
import subprocess
import sys


def main() -> None:
    try:
        hook_input = json.load(sys.stdin)
    except (json.JSONDecodeError, EOFError):
        sys.exit(0)

    # Prevent infinite loops
    if hook_input.get("stop_hook_active"):
        sys.exit(0)

    transcript_path = hook_input.get("transcript_path", "")
    if not transcript_path:
        sys.exit(0)

    cwd = hook_input.get("cwd", "")
    project_dir = os.environ.get("CLAUDE_PROJECT_DIR", cwd)
    script = os.path.join(project_dir, "scripts", "import_claude_session.py")

    if not os.path.exists(script):
        sys.exit(0)

    try:
        subprocess.run(
            [sys.executable, script, transcript_path, "--workspace", cwd],
            timeout=25,
            capture_output=True,
        )
    except Exception:
        pass


if __name__ == "__main__":
    main()
