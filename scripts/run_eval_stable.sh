#!/bin/bash
# 稳定环境评估入口：强制使用 .venv

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STABLE_PYTHON="$PROJECT_ROOT/.venv/bin/python"

if [ ! -x "$STABLE_PYTHON" ]; then
  echo "❌ 未找到稳定环境解释器: $STABLE_PYTHON"
  exit 1
fi

echo "============================================================"
echo "🧪 评估入口（stable .venv）"
echo "解释器: $STABLE_PYTHON"
echo "============================================================"

"$STABLE_PYTHON" "$PROJECT_ROOT/scripts/quick_test_eval.py"
"$STABLE_PYTHON" "$PROJECT_ROOT/scripts/backfill_required_metadata.py" --apply
"$STABLE_PYTHON" "$PROJECT_ROOT/scripts/rag_quality_check.py" --strict-gate
"$STABLE_PYTHON" "$PROJECT_ROOT/scripts/auto_eval_system.py"
"$STABLE_PYTHON" "$PROJECT_ROOT/scripts/test_high_difficulty_queries.py"
