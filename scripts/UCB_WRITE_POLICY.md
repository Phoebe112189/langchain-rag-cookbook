# UCB 全量写入分类规则（可执行）

规则实现位置：

`/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/rag/harness/ucb/classifier.py`

目标：

- 避免把“决策密度高”的内容摘要化失真
- 控制存储增长（非必要不保留 raw）

---

## 1) 三态分类

- `must_full_write`
  - 写入完整 `raw_text`（可落 blob）
  - `need_raw=true`
  - 在 `topic_tags` 增加 `must_full_write`
- `summary_only`
  - 只写摘要和短摘录
  - 默认不写 raw
- `ignore`
  - 不入 UCB（返回空 publish 路径）

---

## 2) auto 判定规则

### 2.1 must_full_write（命中任一）

- 显式标签命中：
  - `must_full_write/full_write/decision_complete_plan/adr/architecture_decision/review_findings/failure_mode/checklist/acceptance_criteria/migration/runbook/handoff/transcript_full/expensive_exploration`
- `decision-complete plan`
  - 文本命中 plan 相关词（如 `implementation plan/acceptance criteria/runbook/migration/constraint/trade-off/接口/约束/取舍/阶段`）且存在结构化条目（bullet/numbered >= 3）
- 架构/ADR
  - 命中 `adr/architecture decision/why not/为什么不用/data model/schema/trading_documents/trading_sections/trading_events/trading_chunks`
- 高信息密度审阅结论
  - 命中 `failure mode/失效模式/root cause/blocker/metadata agent/primary_ticker/markdown` 且结构化条目（bullet/numbered >= 2）
- 可复用产物
  - 命中 `transcript/checklist/acceptance criteria/runbook/migration guide/handoff`
- 昂贵探索过程
  - 命中 `repo truth/evidence chain/实跑/定位/探索` 且文本较长
- 终端故障证据
  - `exit_code != 0` 或输出含 `traceback/error/failed`

### 2.2 ignore（命中任一）

- 显式标签：`ignore/noise/chitchat/status_only/heartbeat`
- 低密度寒暄/状态（短文本 + `ok/thanks/收到/好的/继续/...`）

### 2.3 summary_only

- 除上述情况之外的默认策略

---

## 3) 手动覆盖

所有入口支持：

- `--write-class auto`
- `--write-class must_full_write`
- `--write-class summary_only`
- `--write-class ignore`

适用入口：

- `python -m rag.harness.cli context emit-chat ...`
- `python -m rag.harness.cli context import-transcript ...`
- `python -m rag.harness.cli context shell-run ...`
- `python scripts/ucb_chat_sidecar.py ...`
- `python scripts/ucb_shell_wrapper.py ...`
- `python scripts/ucb_session_bridge.py end ...`
- `python scripts/ucb_migrate_legacy.py --chat-write-class ...`

---

## 4) 读取侧行为

- bootstrap 增加 `Must-Full-Write Context` 段，优先展示带 `must_full_write` 标签的事件。
- 这样新 session 不会先看到被过度压缩的普通摘要。
