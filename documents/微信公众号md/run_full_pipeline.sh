#!/usr/bin/env bash
set -euo pipefail

read -r -p "请输入根目录绝对路径(回车默认全量): " ROOT
if [[ -z "${ROOT}" ]]; then
  ROOT="/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md"
fi

read -r -p "请输入作者目录绝对路径(回车则使用ROOT): " AUTHOR_DIR
if [[ -z "${AUTHOR_DIR}" ]]; then
  AUTHOR_DIR="${ROOT}"
fi

PY_BIN="/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/venv/bin/python"
BASE="/Users/phoebewong/.codex/worktrees/c313/langchain-rag-cookbook/scripts"

# 1) triage
printf "y\n%s\n" "${ROOT}" | "${PY_BIN}" "${BASE}/wechat_smart_triage.py"

# 2) screen
printf "y\n%s\n" "${AUTHOR_DIR}" | "${PY_BIN}" "${BASE}/wechat_value_screen.py"

# 3) audit
printf "y\n%s\n" "${AUTHOR_DIR}" | "${PY_BIN}" "${BASE}/wechat_value_audit.py"

# 4) cluster (use ROOT scope)
printf "%s\n" "${ROOT}" | "${PY_BIN}" "${BASE}/wechat_cluster_coarse.py"

# 5) disagreement + facts/opinions (use AUTHOR_DIR)
printf "%s\n" "${AUTHOR_DIR}" | "${PY_BIN}" "${BASE}/wechat_disagreement_and_extract.py"

echo "完成：triage -> screen -> audit -> cluster -> disagreement/extract"
