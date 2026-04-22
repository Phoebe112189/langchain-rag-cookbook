import sys
import os
import json
import logging
from pathlib import Path
from rich.console import Console
from rich.table import Table
from langchain_core.messages import HumanMessage

# 将项目根目录添加到 sys.path
root_dir = Path(__file__).parent.parent
sys.path.append(str(root_dir))

# 抑制部分噪声
logging.getLogger("langchain").setLevel(logging.ERROR)

from rag.agentic_rag_us_stock import graph

console = Console()

class LogCaptureHandler(logging.Handler):
    def __init__(self):
        super().__init__()
        self.records = []
    def emit(self, record):
        self.records.append(self.format(record))

def run_regression_test():
    baseline_path = root_dir / "tests" / "perf_baseline.json"
    with open(baseline_path, 'r', encoding='utf-8') as f:
        test_cases = json.load(f)

    target_logger = logging.getLogger("rag.agentic_rag_us_stock")
    log_capture = LogCaptureHandler()
    log_capture.setFormatter(logging.Formatter('%(message)s'))
    target_logger.addHandler(log_capture)

    results = []
    overall_passed = True

    console.print("\n[bold blue]=== 🕵️ RAG 系统核心逻辑回归测试 (v3.5) ===[/bold blue]\n")

    for case in test_cases:
        case_id = case.get("id")
        question = case.get("question")
        expected_keywords = case.get("expected_answer_keywords", [])
        
        console.print(f"[bold yellow]▶ Case: {case_id}[/bold yellow]")
        log_capture.records = []
        
        try:
            config = {"configurable": {"thread_id": f"reg_{case_id}"}}
            state = graph.invoke({"messages": [HumanMessage(content=question)]}, config=config)
            actual_answer = state["messages"][-1].content
            
            # 标准化回答以便匹配 (统一括号和空格)
            norm_answer = actual_answer.replace("（", "(").replace("）", ")").replace(" ", "")
            norm_tag = "(基于结构化元数据)"
            
            # 1. 关键词命中
            missing_keywords = [kw for kw in expected_keywords if kw.replace(" ", "") not in norm_answer]
            kw_match = len(missing_keywords) == 0
            
            # 2. 标签命中
            tag_triggered = norm_tag in norm_answer
            
            # 3. 日志命中
            log_hit = any("[Knowledge-Aware]" in log for log in log_capture.records)
            
            passed = kw_match and tag_triggered and log_hit
            if not passed:
                overall_passed = False
            
            results.append({
                "id": case_id, "passed": passed, "kw_match": kw_match, 
                "tag_triggered": tag_triggered, "log_hit": log_hit, "answer": actual_answer
            })
            
            if passed:
                console.print("[green]✅ PASSED[/green]")
            else:
                console.print("[red]❌ FAILED[/red]")
                console.print(f"[dim]Answer: {actual_answer}[/dim]")
                if missing_keywords: console.print(f"[red]  Missing: {missing_keywords}[/red]")
                if not tag_triggered: console.print(f"[red]  Missing Tag[/red]")
                if not log_hit: console.print(f"[red]  Missing Internal Log[/red]")
            
            console.print("-" * 40)
        except Exception as e:
            console.print(f"[red]Err: {e}[/red]")
            overall_passed = False

    table = Table(title="回归测试详情")
    table.add_column("ID"); table.add_column("Pass?"); table.add_column("Keyword"); table.add_column("Tag"); table.add_column("Log")
    for r in results:
        table.add_row(r["id"], "✅" if r["passed"] else "❌", "✅" if r["kw_match"] else "❌", "✅" if r["tag_triggered"] else "❌", "✅" if r["log_hit"] else "✅")
    console.print(table)
    sys.exit(0 if overall_passed else 1)

if __name__ == "__main__":
    run_regression_test()
