#!/bin/bash
# 双环境版本体检：.venv (stable) / venv (legacy)

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STABLE_PYTHON="$PROJECT_ROOT/.venv/bin/python"
LEGACY_PYTHON="$PROJECT_ROOT/venv/bin/python"

print_env_info() {
  local name="$1"
  local py="$2"

  echo "------------------------------------------------------------"
  echo "环境: $name"
  echo "解释器: $py"
  if [ ! -x "$py" ]; then
    echo "状态: ❌ 不存在"
    return
  fi

  "$py" - <<'PY'
import sys
from importlib import import_module
from importlib.metadata import version, PackageNotFoundError

checks = [
    ("langchain_core", "langchain-core"),
    ("langgraph", "langgraph"),
    ("ragas", "ragas"),
    ("langchain_nvidia_ai_endpoints", "langchain-nvidia-ai-endpoints"),
]

print(f"Python: {sys.version.split()[0]}")
for module_name, dist_name in checks:
    try:
        import_module(module_name)
    except Exception as e:
        print(f"{module_name}: MISSING ({e.__class__.__name__})")
        continue

    try:
        dist_version = version(dist_name)
        print(f"{module_name}: {dist_version}")
    except PackageNotFoundError:
        print(f"{module_name}: INSTALLED (dist unknown)")
PY
}

echo "============================================================"
echo "🩺 环境体检 (stable + legacy)"
echo "项目: $PROJECT_ROOT"
echo "============================================================"

print_env_info "stable (.venv)" "$STABLE_PYTHON"
print_env_info "legacy (venv)" "$LEGACY_PYTHON"

echo "------------------------------------------------------------"
echo "建议："
echo "1) 评估脚本统一使用 .venv"
echo "2) langgraph dev 旧链路继续使用 venv"
echo "3) 禁止直接使用裸 python3/langgraph"
