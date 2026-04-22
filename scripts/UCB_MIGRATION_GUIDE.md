# UCB 存量迁移指南

本指南用于将历史会话/日志迁移到 Unified Context Bus (UCB)，避免手工复制上下文。

对应脚本：`/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/ucb_migrate_legacy.py`

## 1. 能迁移什么

脚本支持 5 类来源（可组合）：

- `codex_global`
  - 来源：`~/.codex/.codex-global-state.json` 的 `prompt-history`
  - 写入：`chat_turn`（user turn 形式）
- `codex_im`
  - 来源：`~/.codex-im/sessions.json` 的 workspace-thread 绑定
  - 写入：`brief_snapshot`
- `codex_rollouts`
  - 来源：`~/.codex/sessions/**/rollout-*.jsonl`（或显式指定文件/目录）
  - 写入：`chat_turn`（按 rollout 文件名解析真实 `session_id`）
- `transcripts`
  - 来源：你指定的 `md/jsonl/json` 会话导出文件
  - 写入：通过 sidecar `import_transcript` 归一化后入 UCB
- `artifacts`
  - 来源：`artifacts/router_trace.jsonl`、`config/rag_telemetry.jsonl`、`evaluation_results/*`
  - 写入：`artifact_ref`（引用 + 摘要，不复制整份原文）

## 2. 先跑 dry-run

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python scripts/ucb_migrate_legacy.py --dry-run
```

输出会写到：

- `artifacts/context_bus/export/migration_report.json`

## 3. 正式迁移

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python scripts/ucb_migrate_legacy.py \
  --sources codex_global,codex_im,codex_rollouts,transcripts,artifacts \
  --chat-write-class auto \
  --require-write
```

正式模式会执行：

1. publish 迁移事件到 UCB inbox
2. 触发 watcher `poll_once` ingest
3. 对触达 session 执行 compaction
4. 写入 cursor（避免重复导入）

## 4. 常用参数

```bash
python scripts/ucb_migrate_legacy.py \
  --workspace /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook \
  --sources codex_global,codex_im,codex_rollouts,transcripts,artifacts \
  --codex-rollout-path /path/to/rollout_or_dir \
  --transcript-path /path/to/transcripts \
  --transcript-path /path/to/one-session.md \
  --artifact-path /path/to/custom_trace.jsonl \
  --session-prefix legacy \
  --task-id legacy_migration \
  --chat-write-class auto
```

参数说明：

- `--sources`
  - 逗号分隔来源集合，默认全部开启（含 `codex_rollouts`）
- `--codex-rollout-path`
  - 可重复传入；支持文件或目录；不传时自动扫描 `~/.codex/sessions/**/rollout-*.jsonl`
- `--transcript-path`
  - 可重复传入；支持文件或目录
- `--artifact-path`
  - 可重复传入；不传则使用默认 artifact 候选路径
- `--force`
  - 忽略 cursor，强制重跑全量
- `--require-write`
  - 若本次未 ingest 新事件则返回非 0，避免“成功但空跑”
- `--cursor-file`
  - 默认 `artifacts/context_bus/export/migration_cursor.json`
- `--report-file`
  - 默认 `artifacts/context_bus/export/migration_report.json`
- `--chat-write-class`
  - `auto/must_full_write/summary_only/ignore`
  - 普通批量迁移建议 `auto`；关键 session 修复重导建议 `must_full_write`

## 5. 幂等与重跑

脚本用 `sha256(file)` + cursor 做去重：

- 文件内容没变化：默认跳过
- 文件变化：自动重导入该文件
- 需要全量重跑：加 `--force`

## 6. 迁移后验证

建议执行：

```bash
python -m rag.harness.cli context bootstrap \
  --workspace /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook \
  --task legacy_migration
```

观察是否能返回：

- 最近结论/关键命令结果
- 失败点/阻塞点
- artifact 路径引用

## 7. 与桌面端 Codex 会话衔接

迁移脚本处理的是“存量历史”。增量要靠每个新 session 的桥接动作：

- 会话开始：调用 `bootstrap`
- 会话结束（或每轮）：调用 `publish`
- 高价值 plan/ADR/审阅结论建议显式指定 `--write-class must_full_write`

这两步接上后，后续不再依赖手工粘贴。

## 8. 故障排查

- 报 `ModuleNotFoundError: rag...`
  - 确保在仓库根目录运行，或使用脚本绝对路径执行
- 报告里 `watcher_result.ingested=0`
  - 检查 `artifacts/context_bus/inbox/` 是否有事件文件
  - 检查 `agent_harness.db` 路径是否与运行环境一致
- 重复导入过多
  - 检查是否误删了 `migration_cursor.json`
  - 或是否使用了 `--force`
