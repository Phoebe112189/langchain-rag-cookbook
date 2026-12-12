#!/usr/bin/env python3
"""
Agent Memory CLI

Command-line interface for the AgentMemoryStore.
Enables cross-tool access to decision journals, eval runs,
task checkpoints, and project KV from any terminal session.

Usage:
    python scripts/agent_memory_cli.py briefing
    python scripts/agent_memory_cli.py log "title" --category eval --body "details"
    python scripts/agent_memory_cli.py ingest-evals
    python scripts/agent_memory_cli.py eval-trend faithfulness --last 5
    python scripts/agent_memory_cli.py tasks
    python scripts/agent_memory_cli.py task create "task-id" --description "..."
    python scripts/agent_memory_cli.py task update "task-id" --step "current step"
    python scripts/agent_memory_cli.py task complete "task-id"
    python scripts/agent_memory_cli.py kv set current_phase "phase5"
    python scripts/agent_memory_cli.py kv get current_phase
    python scripts/agent_memory_cli.py kv list
    python scripts/agent_memory_cli.py search "router"
    python scripts/agent_memory_cli.py evals
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Ensure project root is on sys.path
_PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_PROJECT_ROOT))

from rag.agent_memory import AgentMemoryStore  # noqa: E402


def cmd_briefing(args: argparse.Namespace) -> None:
    with AgentMemoryStore() as mem:
        print(mem.generate_briefing())


def cmd_log(args: argparse.Namespace) -> None:
    tags = args.tags.split(",") if args.tags else None
    refs = args.refs.split(",") if args.refs else None
    with AgentMemoryStore() as mem:
        row_id = mem.log_decision(
            category=args.category,
            title=args.title,
            body=args.body or args.title,
            outcome=args.outcome,
            tags=tags,
            refs=refs,
        )
    if args.json_output:
        print(json.dumps({"id": row_id}))
    else:
        print(f"Logged decision #{row_id}: {args.title}")


def cmd_ingest_evals(args: argparse.Namespace) -> None:
    eval_dir = _PROJECT_ROOT / "evaluation_results"
    if not eval_dir.exists():
        print("No evaluation_results/ directory found.")
        return

    files = sorted(eval_dir.glob("evaluation_results_*.json"))
    if not files:
        print("No evaluation result files found.")
        return

    ingested, skipped = 0, 0
    with AgentMemoryStore() as mem:
        for f in files:
            row_id = mem.ingest_eval_result(str(f))
            if row_id is not None:
                ingested += 1
            else:
                skipped += 1

    if args.json_output:
        print(json.dumps({"ingested": ingested, "skipped": skipped, "total": len(files)}))
    else:
        print(f"Ingested {ingested} eval runs, skipped {skipped} (already in DB), total {len(files)} files.")


def cmd_eval_trend(args: argparse.Namespace) -> None:
    with AgentMemoryStore() as mem:
        trend = mem.get_eval_trend(args.metric, last_n=args.last)

    if args.json_output:
        print(json.dumps([{"timestamp": t, "score": s} for t, s in trend]))
    else:
        if not trend:
            print(f"No eval data for metric '{args.metric}'.")
            return
        print(f"Eval trend for '{args.metric}' (last {args.last}):")
        for ts, score in trend:
            score_str = f"{score:.4f}" if score is not None else "N/A"
            print(f"  {ts}: {score_str}")


def cmd_evals(args: argparse.Namespace) -> None:
    with AgentMemoryStore() as mem:
        runs = mem.get_all_eval_runs()

    if args.json_output:
        print(json.dumps(runs, default=str))
    else:
        if not runs:
            print("No eval runs in store.")
            return
        print(f"{'Timestamp':<20} {'Tests':>5} {'Faith':>7} {'Recall':>7} {'Prec':>7} {'Relev':>7} {'Label'}")
        print("-" * 80)
        for r in runs:
            def fmt(v):
                return f"{v:.3f}" if v is not None else "  N/A"
            print(
                f"{r['timestamp']:<20} {r['total_tests']:>5} "
                f"{fmt(r['avg_faithfulness']):>7} {fmt(r['avg_context_recall']):>7} "
                f"{fmt(r['avg_context_precision']):>7} {fmt(r['avg_answer_relevancy']):>7} "
                f"{r.get('run_label') or ''}"
            )


def cmd_tasks(args: argparse.Namespace) -> None:
    with AgentMemoryStore() as mem:
        tasks = mem.get_active_tasks()

    if args.json_output:
        print(json.dumps(tasks, default=str))
    else:
        if not tasks:
            print("No active tasks.")
            return
        for t in tasks:
            print(f"[{t['status']}] {t['task_id']}: {t['description']}")
            if t["current_step"]:
                print(f"  Step: {t['current_step']}")
            if t["next_actions"]:
                actions = json.loads(t["next_actions"])
                for a in actions[:3]:
                    print(f"  Next: {a}")
            if t["blockers"]:
                blockers = json.loads(t["blockers"])
                for b in blockers:
                    print(f"  BLOCKED: {b}")


def cmd_task(args: argparse.Namespace) -> None:
    with AgentMemoryStore() as mem:
        if args.action == "create":
            next_actions = args.next.split(";") if args.next else None
            mem.upsert_task(
                task_id=args.task_id,
                description=args.description or args.task_id,
                status="in_progress",
                current_step=args.step,
                next_actions=next_actions,
            )
            print(f"Created task: {args.task_id}")

        elif args.action == "update":
            existing = mem.get_task(args.task_id)
            if not existing:
                print(f"Task not found: {args.task_id}")
                sys.exit(1)
            next_actions = args.next.split(";") if args.next else None
            blockers = args.blockers.split(";") if args.blockers else None
            mem.upsert_task(
                task_id=args.task_id,
                description=args.description or existing["description"],
                status=args.status or existing["status"],
                current_step=args.step or existing["current_step"],
                next_actions=next_actions,
                blockers=blockers,
            )
            print(f"Updated task: {args.task_id}")

        elif args.action == "complete":
            mem.complete_task(args.task_id)
            print(f"Completed task: {args.task_id}")

        elif args.action == "show":
            t = mem.get_task(args.task_id)
            if t:
                if args.json_output:
                    print(json.dumps(t, default=str))
                else:
                    print(f"[{t['status']}] {t['task_id']}: {t['description']}")
                    if t["current_step"]:
                        print(f"  Step: {t['current_step']}")
            else:
                print(f"Task not found: {args.task_id}")
                sys.exit(1)


def cmd_kv(args: argparse.Namespace) -> None:
    with AgentMemoryStore() as mem:
        if args.action == "set":
            # Try to parse as JSON, fall back to string
            try:
                val = json.loads(args.value)
            except (json.JSONDecodeError, TypeError):
                val = args.value
            mem.set_kv(args.key, val, category=args.category or "general")
            print(f"Set {args.key} = {json.dumps(val)}")

        elif args.action == "get":
            val = mem.get_kv(args.key)
            if val is None:
                print(f"Key not found: {args.key}")
                sys.exit(1)
            if args.json_output:
                print(json.dumps({args.key: val}))
            else:
                print(f"{args.key} = {json.dumps(val)}")

        elif args.action == "list":
            kvs = mem.get_all_kv(category=args.category)
            if args.json_output:
                print(json.dumps(kvs))
            else:
                if not kvs:
                    print("No KV entries.")
                    return
                for k, v in sorted(kvs.items()):
                    print(f"  {k} = {json.dumps(v)}")


def cmd_search(args: argparse.Namespace) -> None:
    with AgentMemoryStore() as mem:
        results = mem.search_decisions(args.query)

    if args.json_output:
        print(json.dumps(results, default=str))
    else:
        if not results:
            print(f"No decisions matching '{args.query}'.")
            return
        for d in results:
            ts_short = d["timestamp"][:10] if d["timestamp"] else "?"
            outcome = f" [{d['outcome']}]" if d["outcome"] else ""
            print(f"#{d['id']} [{ts_short}] ({d['category']}) {d['title']}{outcome}")
            if d["tags"]:
                tags = json.loads(d["tags"])
                print(f"    tags: {', '.join(tags)}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="agent_memory_cli",
        description="Agent Memory Store CLI — cross-session persistent memory",
    )
    parser.add_argument("--json", dest="json_output", action="store_true",
                        help="Output in JSON format")
    sub = parser.add_subparsers(dest="command", required=True)

    # briefing
    sub.add_parser("briefing", help="Generate session briefing")

    # log
    p_log = sub.add_parser("log", help="Log a decision")
    p_log.add_argument("title", help="Decision title")
    p_log.add_argument("--category", "-c", default="observation",
                       choices=["architecture", "eval", "bug_fix", "experiment", "config", "observation"])
    p_log.add_argument("--body", "-b", help="Decision body (defaults to title)")
    p_log.add_argument("--outcome", "-o", choices=["success", "failure", "partial", "pending"])
    p_log.add_argument("--tags", "-t", help="Comma-separated tags")
    p_log.add_argument("--refs", "-r", help="Comma-separated file refs")

    # ingest-evals
    sub.add_parser("ingest-evals", help="Batch import evaluation_results/*.json")

    # eval-trend
    p_trend = sub.add_parser("eval-trend", help="Show eval metric trend")
    p_trend.add_argument("metric", choices=["faithfulness", "context_recall",
                                             "context_precision", "answer_relevancy", "entity_match"])
    p_trend.add_argument("--last", "-n", type=int, default=10, help="Number of runs")

    # evals
    sub.add_parser("evals", help="List all eval runs")

    # tasks
    sub.add_parser("tasks", help="List active tasks")

    # task
    p_task = sub.add_parser("task", help="Manage a task checkpoint")
    p_task_sub = p_task.add_subparsers(dest="action", required=True)

    p_tc = p_task_sub.add_parser("create", help="Create a task")
    p_tc.add_argument("task_id")
    p_tc.add_argument("--description", "-d")
    p_tc.add_argument("--step", "-s", help="Current step")
    p_tc.add_argument("--next", help="Next actions (semicolon-separated)")

    p_tu = p_task_sub.add_parser("update", help="Update a task")
    p_tu.add_argument("task_id")
    p_tu.add_argument("--description", "-d")
    p_tu.add_argument("--step", "-s", help="Current step")
    p_tu.add_argument("--status", choices=["in_progress", "completed", "blocked", "abandoned"])
    p_tu.add_argument("--next", help="Next actions (semicolon-separated)")
    p_tu.add_argument("--blockers", help="Blockers (semicolon-separated)")

    p_td = p_task_sub.add_parser("complete", help="Complete a task")
    p_td.add_argument("task_id")

    p_ts = p_task_sub.add_parser("show", help="Show a task")
    p_ts.add_argument("task_id")

    # kv
    p_kv = sub.add_parser("kv", help="Manage project KV store")
    p_kv_sub = p_kv.add_subparsers(dest="action", required=True)

    p_kvs = p_kv_sub.add_parser("set", help="Set a key-value pair")
    p_kvs.add_argument("key")
    p_kvs.add_argument("value")
    p_kvs.add_argument("--category", help="KV category")

    p_kvg = p_kv_sub.add_parser("get", help="Get a value by key")
    p_kvg.add_argument("key")

    p_kvl = p_kv_sub.add_parser("list", help="List all KV pairs")
    p_kvl.add_argument("--category", help="Filter by category")

    # search
    p_search = sub.add_parser("search", help="Search decisions by keyword")
    p_search.add_argument("query", help="Search query")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    dispatch = {
        "briefing": cmd_briefing,
        "log": cmd_log,
        "ingest-evals": cmd_ingest_evals,
        "eval-trend": cmd_eval_trend,
        "evals": cmd_evals,
        "tasks": cmd_tasks,
        "task": cmd_task,
        "kv": cmd_kv,
        "search": cmd_search,
    }

    handler = dispatch.get(args.command)
    if handler:
        handler(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
