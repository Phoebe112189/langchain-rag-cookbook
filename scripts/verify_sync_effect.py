import sys
import os
import json
from pathlib import Path

# 将项目根目录添加到 sys.path 以便导入 rag 模块
root_dir = Path(__file__).parent.parent
sys.path.append(str(root_dir))

import logging
logging.getLogger("langchain").setLevel(logging.ERROR)

from rag.agentic_rag_us_stock import retriever, detect_entities_in_query

def verify():
    print("="*60)
    print("🚀 正在验证元数据同步效果与关系感知检索 (v3.4)...")
    print("="*60)

    # 测试问题集
    test_queries = [
        ("无标签/通用问题", "2026 年科技展望是什么？"),
        ("带标签/特定实体问题", "NVIDIA 2026 年的营收预测是多少？")
    ]

    for label, query in test_queries:
        print(f"\n[测试类型]: {label}")
        print(f"[用户提问]: {query}")
        
        detected = detect_entities_in_query(query)
        print(f"[检测到的实体]: {detected}")

        # 直接调用，不捕获异常以查看 traceback
        results = retriever.invoke(query, k=3)
        
        print(f"\n[检索到的 Top {len(results)} 个片段]:")
        for i, res in enumerate(results, 1):
            lines = res.split('\n', 1)
            meta_line = lines[0]
            content_preview = lines[1][:150].replace('\n', ' ') + "..."
            print(f"--- Chunk {i} ---")
            print(f"元数据: {meta_line}")
            print(f"内容预览: {content_preview}")
            print("-" * 30)

if __name__ == "__main__":
    verify()
