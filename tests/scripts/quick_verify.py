import json
from rich.console import Console
from rich.table import Table
# 导入你现有的检索器逻辑
from rag.agentic_rag_us_stock import get_retriever 

console = Console()

def run_benchmark():
    # 1. 加载黄金集
    with open("tests/golden_set.json", "r") as f:
        golden_set = json.json_load(f)
    
    retriever = get_retriever()
    table = Table(title="🚀 RAG 增强效果快速验证")
    table.add_column("分类", style="cyan")
    table.add_column("问题", style="white")
    table.add_column("硬核答案 (Ground Truth)", style="green")
    table.add_column("检索命中", style="magenta")

    for item in golden_set:
        # 执行检索 (k=5)
        docs = retriever.get_relevant_documents(item["question"])
        
        # 简单匹配逻辑：检查 ground_truth 中的关键数值或专有名词是否在检索到的文档中
        # 比如：'37%', 'NT$235', 'Rubin Ultra'
        context = " ".join([doc.page_content for doc in docs])
        
        # 提取关键标记进行验证 (示例逻辑)
        hit = "❌ 丢失"
        # 寻找 ground_truth 中的数字或大写字母组合
        # 这里建议根据 golden_set 的内容做更精细的 string match
        if any(keyword.lower() in context.lower() for keyword in item["ground_truth"].split() if len(keyword) > 2):
            hit = "✅ 命中"

        table.add_row(item["category"], item["question"][:30] + "...", item["ground_truth"][:30] + "...", hit)

    console.print(table)

if __name__ == "__main__":
    run_benchmark()