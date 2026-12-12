#!/usr/bin/env bash
set -euo pipefail

python /Users/phoebewong/.codex/worktrees/c313/langchain-rag-cookbook/scripts/wechat_smart_triage.py \
  --input-dirs "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/AI产业链/AGI小咖" \
  --use-llm \
  --workers 4 \
  --verbose
