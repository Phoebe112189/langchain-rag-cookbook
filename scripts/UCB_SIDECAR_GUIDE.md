# UCB Sidecar Guide

`Unified Context Bus` 现在提供三种最小 sidecar 接入方式：

## 1. Shell Wrapper

运行命令并自动采集 `terminal_command` / `terminal_output_chunk`：

```bash
python scripts/ucb_shell_wrapper.py \
  --session dev-shell-01 \
  --task nightly_eval \
  --topic-tag eval \
  --write-class auto \
  -- python scripts/eval_agent.py --mode lite
```

等价模块入口：

```bash
python -m rag.harness.cli context shell-run \
  --workspace "$PWD" \
  --session dev-shell-01 \
  --task nightly_eval \
  --topic-tag eval \
  --write-class auto \
  -- python scripts/eval_agent.py --mode lite
```

## 2. Codex / Claude Single Turn

把一轮用户消息 + assistant 回复写入 UCB：

```bash
python scripts/ucb_chat_sidecar.py emit \
  --source-app codex \
  --session codex-thread-01 \
  --user-file /tmp/user.txt \
  --assistant-file /tmp/assistant.txt \
  --task interactive_research \
  --write-class auto \
  --topic-tag nvda
```

## 3. Transcript Import

把 Markdown / JSONL transcript 导入为多个 `chat_turn`：

```bash
python scripts/ucb_chat_sidecar.py import \
  --source-app claude \
  --session claude-thread-01 \
  --file /tmp/transcript.md \
  --format markdown \
  --write-class must_full_write \
  --task interactive_research
```

支持的最小 Markdown 角色头：

- `## User`
- `## Assistant`
- `## Claude`
- `## Codex`
- `User:`
- `Assistant:`
- `Claude:`
- `Codex:`

## 4. Consume

处理 inbox:

```bash
python -m rag.harness.cli context watch-once
```

拿 bootstrap brief:

```bash
python -m rag.harness.cli context bootstrap \
  --workspace "$PWD" \
  --task interactive_research
```

## 5. Zero-Friction Session Bridge (Start/End)

桌面端会话可直接走一个统一入口：

会话开始自动 bootstrap（并写本地 state）：

```bash
python scripts/ucb_session_bridge.py start \
  --session 019d38c5-c96b-79a0-8e85-e31ea467ad8a \
  --source-app codex \
  --task interactive_research
```

会话结束自动 publish（优先 transcript）+ ingest + compact：

```bash
python scripts/ucb_session_bridge.py end \
  --session 019d38c5-c96b-79a0-8e85-e31ea467ad8a \
  --source-app codex \
  --task interactive_research \
  --transcript-file /path/to/transcript.md \
  --format markdown \
  --write-class auto
```

如果没有 transcript，也可以在结束时只写一条 summary：

```bash
python scripts/ucb_session_bridge.py end \
  --session 019d38c5-c96b-79a0-8e85-e31ea467ad8a \
  --source-app codex \
  --summary-text "本轮完成 UCB bridge 接入与存量迁移脚本验证。" \
  --write-class summary_only
```

高价值内容（plan/ADR/review findings）建议显式：

```bash
--write-class must_full_write
```
