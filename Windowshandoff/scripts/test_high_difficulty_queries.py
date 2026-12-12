"""
高难度问题测试脚本
测试三个场景：
1. 趋势追踪（基于 load_time）
2. 关联识别（多实体关系）
3. 细节拷问（精准检索）
"""
import json
import re
import requests
import time
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

# LangGraph 服务地址
BASE_URL = "http://127.0.0.1:2024"
ASSISTANT_ID = "agentic_rag_us_stock"
DEBUG_RAW_EVENTS = True

# 测试用例
TEST_CASES = [
    {
        "name": "趋势追踪",
        "query": "根据最新的研报（参考 load_time），分析sndk在 2026 年的核心增长驱动力是什么？",
        "description": "测试基于时间元数据的过滤和趋势分析能力"
    },
    {
        "name": "关联识别",
        "query": "文档中有提到谷歌和英伟达的竞争或合作关系吗？请引用具体的研报内容。",
        "description": "测试多实体关系识别和跨文档关联检索"
    },
    {
        "name": "细节拷问",
        "query": "该公司的毛利率在过去三个季度是如何波动的？",
        "description": "测试针对优化后的切片是否能精准命中财务指标细节"
    }
]


def _extract_entity_hints(query: str):
    hints = set()
    q = query or ""
    for t in re.findall(r"\b[A-Za-z]{2,6}\b", q):
        u = t.upper()
        if u in {"AND", "THE", "WITH", "THIS", "THAT", "WHAT", "WHEN", "WHERE", "WHY", "HOW"}:
            continue
        if len(u) >= 2:
            hints.add(u)
    cn_candidates = ["谷歌", "英伟达", "微软", "亚马逊", "苹果", "台积电", "博通", "Sandisk", "SNDK"]
    for c in cn_candidates:
        if c.lower() in q.lower():
            hints.add(c.upper())
    return sorted(hints)


def _has_entity_in_answer(answer: str, hints):
    if not hints:
        return None
    a = (answer or "").lower()
    for hint in hints:
        if hint.lower() in a:
            return True
    return False


def test_query(name: str, query: str, description: str):
    """测试单个查询"""
    console.print(f"\n[bold cyan]{'='*60}[/bold cyan]")
    console.print(f"[bold cyan]测试: {name}[/bold cyan]")
    console.print(f"[bold cyan]{'='*60}[/bold cyan]")
    console.print(f"\n[bold]查询:[/bold] {query}")
    console.print(f"[bold]说明:[/bold] {description}")
    console.print("\n[bold yellow]正在发送请求...[/bold yellow]")
    
    try:
        # 发送请求
        response = requests.post(
            f"{BASE_URL}/runs/stream",
            json={
                "assistant_id": ASSISTANT_ID,
                "stream_mode": ["updates", "messages", "events"],
                "input": {
                    "messages": [
                        {
                            "role": "user",
                            "content": query
                        }
                    ]
                }
            },
            stream=True,
            timeout=240
        )
        
        if response.status_code != 200:
            console.print(f"[bold red]❌ 请求失败: {response.status_code}[/bold red]")
            console.print(response.text)
            return
        
        # 解析流式响应
        console.print("\n[bold green]📥 响应流:[/bold green]")
        console.print("-" * 60)
        
        full_response = ""
        events = []
        tool_calls = []
        in_respond_node = False
        debug_shown = 0
        debug_limit = 8

        def _extract_text_from_payload(payload: dict) -> str:
            parts = []
            # 某些 SSE 帧 data 直接是 list（如 message chunk 列表）
            if isinstance(payload, list):
                payload = payload[0] if payload else {}
            if not isinstance(payload, dict):
                return ""

            def _from_msg(msg):
                if not isinstance(msg, dict):
                    return
                content = msg.get("content")
                if isinstance(content, str):
                    parts.append(content)
                elif isinstance(content, list):
                    for p in content:
                        if isinstance(p, dict):
                            if isinstance(p.get("text"), str):
                                parts.append(p["text"])
                            elif isinstance(p.get("content"), str):
                                parts.append(p["content"])

            # Case A: {"data":{"messages":[...]}}
            data = payload.get("data")
            if isinstance(data, dict):
                msgs = data.get("messages")
                if isinstance(msgs, list):
                    for m in msgs:
                        _from_msg(m)

                # Case B: LangGraph message stream chunk format
                chunk = data.get("chunk")
                if isinstance(chunk, dict):
                    c = chunk.get("content")
                    if isinstance(c, str):
                        parts.append(c)
                    elif isinstance(c, list):
                        for p in c:
                            if isinstance(p, dict) and isinstance(p.get("text"), str):
                                parts.append(p["text"])

            # Case C: {"messages":[...]} at top-level
            msgs2 = payload.get("messages")
            if isinstance(msgs2, list):
                for m in msgs2:
                    _from_msg(m)

            return "".join(parts).strip()
        
        def _iter_event_objects(payload):
            """
            Normalize LangGraph SSE payload into a list of event-like dicts.
            Payload may be:
            - dict with event/name/input/output
            - list of message chunks
            - dict keyed by run_id with nested metadata
            """
            if isinstance(payload, dict):
                # Standard callback event envelope
                if "event" in payload or "name" in payload or "data" in payload:
                    return [payload]
                # Map-style payload, ignore non-event containers
                out = []
                for v in payload.values():
                    if isinstance(v, dict) and ("event" in v or "name" in v or "data" in v):
                        out.append(v)
                return out
            if isinstance(payload, list):
                # Message chunk list (non-event), keep for text extraction only
                return []
            return []

        current_event = None
        for line in response.iter_lines():
            if line:
                line_str = line.decode('utf-8')
                if line_str.startswith('event: '):
                    current_event = line_str[7:].strip()
                    continue
                if line_str.startswith('data: '):
                    data_str = line_str[6:]
                    if data_str == '[DONE]':
                        break
                    try:
                        data = json.loads(data_str)
                        events.append(data)
                        if DEBUG_RAW_EVENTS and debug_shown < debug_limit:
                            console.print(f"[dim]raw event: {str(data)[:220]}[/dim]")
                            debug_shown += 1
                        
                        # 显示事件（兼容 dict/list/map 三种格式）
                        for ev in _iter_event_objects(data):
                            event_type = ev.get('event') or current_event
                            if not event_type:
                                continue
                            ev_data = ev.get("data") if isinstance(ev.get("data"), dict) else {}
                            if event_type == 'on_chain_start':
                                console.print(f"[dim]→ 开始: {ev.get('name', 'unknown')}[/dim]")
                                if ev.get("name") == "respond":
                                    in_respond_node = True
                            elif event_type == 'on_chain_end':
                                console.print(f"[dim]✓ 完成: {ev.get('name', 'unknown')}[/dim]")
                                if ev.get("name") == "respond":
                                    in_respond_node = False
                                # graph 结束时优先抓取最终输出消息
                                if ev.get("name") == "agentic_rag_us_stock":
                                    output = ev_data.get("output")
                                    if isinstance(output, dict):
                                        msgs = output.get("messages")
                                        if isinstance(msgs, list):
                                            for m in msgs:
                                                if isinstance(m, dict) and m.get("type") == "ai":
                                                    c = m.get("content")
                                                    if isinstance(c, str) and c.strip():
                                                        full_response = c.strip()
                            elif event_type == 'on_tool_start':
                                tool_name = ev.get('name', 'unknown')
                                console.print(f"[yellow]🔧 工具调用: {tool_name}[/yellow]")
                                tool_calls.append(ev)
                                input_payload = ev_data.get("input", ev.get("input", {}))
                                if input_payload:
                                    input_str = str(input_payload)[:100]
                                    console.print(f"   [dim]输入: {input_str}...[/dim]")
                            elif event_type == 'on_tool_end':
                                tool_name = ev.get('name', 'unknown')
                                console.print(f"[green]✓ 工具完成: {tool_name}[/green]")
                                output_payload = ev_data.get("output", ev.get("output", ""))
                                if output_payload:
                                    output_str = str(output_payload)[:200]
                                    console.print(f"   [dim]输出: {output_str}...[/dim]")
                        
                        # 仅在 respond 节点流式输出时提取答案文本，避免混入 query_gen 的意图 JSON
                        if in_respond_node:
                            text = _extract_text_from_payload(data)
                            if text and text not in full_response:
                                full_response += text
                    except json.JSONDecodeError:
                        pass
        
        # 显示最终答案
        if full_response:
            console.print("\n[bold green]📋 最终答案:[/bold green]")
            console.print(Panel(full_response, border_style="green"))
        else:
            console.print("\n[bold yellow]⚠️  未收到完整答案[/bold yellow]")
        
        # 分析检索过程
        console.print("\n[bold blue]🔍 检索过程分析:[/bold blue]")
        has_tool_call = bool(tool_calls)
        entity_hints = _extract_entity_hints(query)
        has_entity_in_answer = _has_entity_in_answer(full_response, entity_hints)

        if tool_calls:
            table = Table(title="工具调用记录")
            table.add_column("工具", style="cyan")
            table.add_column("输入预览", style="yellow")
            
            for tool_call in tool_calls:
                tool_name = tool_call.get('name', 'unknown')
                data_payload = tool_call.get("data", {}) if isinstance(tool_call.get("data"), dict) else {}
                input_data = data_payload.get('input', tool_call.get('input', {}))
                if isinstance(input_data, dict):
                    query_preview = str(input_data.get('query', input_data))[:50]
                else:
                    query_preview = str(input_data)[:50]
                table.add_row(tool_name, query_preview)
            
            console.print(table)
        else:
            console.print("[dim]未检测到工具调用[/dim]")

        qa_table = Table(title="评测信号")
        qa_table.add_column("信号", style="cyan")
        qa_table.add_column("结果", style="yellow")
        qa_table.add_row("has_tool_call", str(has_tool_call))
        qa_table.add_row("entity_hints", ", ".join(entity_hints[:6]) if entity_hints else "N/A")
        qa_table.add_row("has_entity_in_answer", "N/A" if has_entity_in_answer is None else str(has_entity_in_answer))
        qa_table.add_row("answer_empty", str(not bool((full_response or "").strip())))
        console.print(qa_table)
        
    except requests.exceptions.ConnectionError:
        console.print("[bold red]❌ 无法连接到 LangGraph 服务[/bold red]")
        console.print("[yellow]💡 请确保已运行: langgraph dev[/yellow]")
    except Exception as e:
        console.print(f"[bold red]❌ 错误: {e}[/bold red]")
        import traceback
        console.print(traceback.format_exc())


def main():
    """主函数"""
    console.print("[bold cyan]🚀 高难度问题测试套件[/bold cyan]")
    console.print("[bold cyan]=" * 60 + "[/bold cyan]")
    console.print(f"\n[bold]目标:[/bold] 测试 agentic_rag_us_stock 的关系识别和增强检索能力")
    console.print(f"[bold]服务地址:[/bold] {BASE_URL}")
    console.print(f"[bold]Assistant ID:[/bold] {ASSISTANT_ID}\n")
    
    # 检查服务是否运行
    try:
        response = requests.get(f"{BASE_URL}/openapi.json", timeout=5)
        if response.status_code == 200:
            console.print("[bold green]✅ LangGraph 服务运行正常[/bold green]\n")
        else:
            console.print("[bold yellow]⚠️  LangGraph 服务响应异常[/bold yellow]\n")
    except:
        console.print("[bold red]❌ 无法连接到 LangGraph 服务[/bold red]")
        console.print("[yellow]💡 请先运行: langgraph dev[/yellow]")
        console.print("[yellow]💡 然后在新终端运行此脚本[/yellow]\n")
        return
    
    # 运行测试
    for i, test_case in enumerate(TEST_CASES, 1):
        console.print(f"\n[bold]测试 {i}/{len(TEST_CASES)}[/bold]")
        test_query(
            test_case["name"],
            test_case["query"],
            test_case["description"]
        )
        
        if i < len(TEST_CASES):
            console.print("\n[dim]" + "-" * 60 + "[/dim]")
            time.sleep(2)  # 短暂延迟
    
    console.print("\n[bold green]" + "=" * 60 + "[/bold green]")
    console.print("[bold green]✅ 所有测试完成！[/bold green]")
    console.print("[bold green]" + "=" * 60 + "[/bold green]")


if __name__ == "__main__":
    main()
