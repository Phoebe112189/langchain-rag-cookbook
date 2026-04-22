# UCB 最新执行手册（存量一次性 + 增量自动）

适用项目根目录：

`/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook`

目标：

1. 一次性把历史上下文导入 UCB（存量迁移）
2. 后续每个新 session 自动做 start/bootstrap 与 end/publish（增量自动）

---

## 0) 关键文件（绝对路径）

- 存量迁移脚本：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/ucb_migrate_legacy.py`
- 迁移说明：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/UCB_MIGRATION_GUIDE.md`
- 会话自动桥接脚本（推荐入口）：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/ucb_session_bridge.py`
- sidecar 说明：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/UCB_SIDECAR_GUIDE.md`
- 全量写入分类规则：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/UCB_WRITE_POLICY.md`
- UCB 主库：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/agent_harness.db`

---

## 1) 存量一次性迁移（只做一次）

### 1.1 Dry-run

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python scripts/ucb_migrate_legacy.py \
  --sources codex_global,codex_im,codex_rollouts,transcripts,artifacts \
  --dry-run
```

### 1.2 正式迁移（默认全源）

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python scripts/ucb_migrate_legacy.py \
  --sources codex_global,codex_im,codex_rollouts,transcripts,artifacts \
  --chat-write-class auto \
  --require-write
```

### 1.3 强制重跑（需要时）

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python scripts/ucb_migrate_legacy.py \
  --sources codex_global,codex_im,codex_rollouts,transcripts,artifacts \
  --chat-write-class auto \
  --force \
  --require-write
```

### 1.4 只迁移 transcript（常用于修复性重导）

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python scripts/ucb_migrate_legacy.py \
  --sources transcripts \
  --transcript-path /path/to/transcripts_or_single_file \
  --chat-write-class must_full_write \
  --force
```

### 1.5 只迁移原始 Codex rollout（推荐的精确 session 补写方式）

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python scripts/ucb_migrate_legacy.py \
  --sources codex_rollouts \
  --codex-rollout-path /Users/phoebewong/.codex/sessions/2026/02/22/rollout-2026-02-22T20-43-37-019c8560-7844-75b1-884f-bf34b456c92b.jsonl \
  --chat-write-class must_full_write \
  --force \
  --require-write
```

说明：

- `codex_rollouts` 会从文件名解析真实 `session_id` 并按该 id 入库。
- 若不传 `--codex-rollout-path`，会自动扫描 `~/.codex/sessions/**/rollout-*.jsonl`。

迁移输出：

- 报告：`/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/context_bus/export/migration_report.json`
- cursor：`/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/context_bus/export/migration_cursor.json`

---

## 2) 后续增量自动（每个 session 都执行）

推荐统一使用 `ucb_session_bridge.py`。

### 2.1 会话开始（自动 bootstrap）

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python scripts/ucb_session_bridge.py start \
  --session <SESSION_ID> \
  --source-app codex \
  --task <TASK_ID>
```

行为：

- 自动生成 bootstrap brief
- 自动写 state 文件（用于 end 阶段复用）

默认状态目录：

`/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/context_bus/export/session_hooks`

### 2.2 会话结束（自动 publish + ingest + compact）

优先 transcript 方式：

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python scripts/ucb_session_bridge.py end \
  --session <SESSION_ID> \
  --source-app codex \
  --task <TASK_ID> \
  --transcript-file /absolute/path/to/transcript.md \
  --format markdown \
  --write-class auto
```

无 transcript 的兜底方式（写单条摘要）：

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python scripts/ucb_session_bridge.py end \
  --session <SESSION_ID> \
  --source-app codex \
  --task <TASK_ID> \
  --summary-text "本轮完成了什么、下一步做什么" \
  --write-class summary_only
```

---

## 3) 给其他 session 的最小可复制模板

把下面 2 条命令替换变量后直接执行：

```bash
# Session Start
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python scripts/ucb_session_bridge.py start --session <SESSION_ID> --source-app codex --task <TASK_ID>
```

```bash
# Session End
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python scripts/ucb_session_bridge.py end --session <SESSION_ID> --source-app codex --task <TASK_ID> --summary-text "handoff summary"
```

高价值交接（plan/ADR/review findings）建议：

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python scripts/ucb_session_bridge.py end \
  --session <SESSION_ID> \
  --source-app codex \
  --task <TASK_ID> \
  --transcript-file /absolute/path/to/transcript.md \
  --format markdown \
  --write-class must_full_write
```

---

## 4) 快速验收

### 4.1 验证 session 是否入库

```bash
sqlite3 /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/agent_harness.db \
"SELECT session_id, source_app, event_type, COUNT(*) AS cnt FROM context_events WHERE session_id='<SESSION_ID>' GROUP BY session_id, source_app, event_type;"
```

### 4.2 验证 bootstrap 是否可读

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python -m rag.harness.cli context bootstrap \
  --workspace /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook \
  --query <SESSION_ID> \
  --source-app codex
```

### 4.3 验证“不是空跑”

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python scripts/ucb_migrate_legacy.py \
  --sources codex_rollouts \
  --codex-rollout-path /path/to/one_rollout.jsonl \
  --require-write
echo $?
```

`exit code` 约定：

- `0`: 成功且满足预期
- `2`: 处理过程中有错误
- `3`: 本次没有 ingest 新事件（启用了 `--require-write`）

---

## 5) 已知约定

- UCB 是“摘要优先”，不是完整原文日志仓库。
- 对 plan/ADR/高密度 findings/可复用 artifact/昂贵探索证据，必须使用 `must_full_write`（`auto` 也会尽量识别，但关键交接建议显式指定）。
- 存量迁移建议做一次；后续靠 start/end 自动桥接完成增量。
- 对历史 Codex 会话，优先使用 `codex_rollouts` 源而不是只靠 `transcripts` 源。
- 若出现“session 命中但主线被近期迁移对话污染”，应补一条 `brief_snapshot` 主线 handoff（高 importance）并清理该 query 的 bootstrap cache。
