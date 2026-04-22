#!/usr/bin/env python3
"""
NVDA Scope 标注模板生成脚本

数据源路径（显式写明）:
- NVDA scope manifest: 
  /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/processed_metadata_sandbox_v32/ingestion_state.json
- NVDA scope fallback root:
  /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/研报

输出:
- 默认输出: 
  /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/nvda_scope_annotation_seed.jsonl

功能:
- 筛选 NVDA/英伟达相关段落
- 生成双任务标注模板字段（含 doc_path/title/passage）
"""

import json
import re
import os
from pathlib import Path
from typing import List, Dict, Any, Iterable

# ==================== 显式写明数据源路径 ====================
NVDA_MANIFEST_PATH = "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/processed_metadata_sandbox_v32/ingestion_state.json"
NVDA_FALLBACK_ROOT = "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/研报"
OUTPUT_PATH = "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/nvda_scope_annotation_seed.jsonl"

# NVDA 关键词
NVDA_KEYWORDS = [
    "NVDA", "NVIDIA", "英伟达", 
    "H100", "H200", "B100", "B200", "GB200",
    "Blackwell", "Hopper", "Grace", "Rubin",
    "数据中心收入", "Data Center revenue",
    "GPU需求", "GPU demand",
    "AI芯片", "AI chip"
]

def load_manifest() -> Dict[str, Any]:
    """加载 ingestion_state.json"""
    manifest_path = Path(NVDA_MANIFEST_PATH)
    if not manifest_path.exists():
        print(f"Manifest not found: {manifest_path}")
        return {}
    
    with open(manifest_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def find_nvda_documents() -> List[Path]:
    """从研报目录查找 NVDA 相关文档"""
    fallback_root = Path(NVDA_FALLBACK_ROOT)
    if not fallback_root.exists():
        print(f"Fallback root not found: {fallback_root}")
        return []
    
    md_files = list(fallback_root.rglob("*.md"))
    nvda_files = []
    
    for md_file in md_files:
        try:
            content = md_file.read_text(encoding='utf-8')
            # 检查是否包含 NVDA 关键词
            if any(kw.lower() in content.lower() for kw in NVDA_KEYWORDS):
                nvda_files.append(md_file)
        except Exception as e:
            continue
    
    return nvda_files

def extract_nvda_paragraphs(content: str, min_len: int = 150, max_len: int = 1200) -> List[str]:
    """提取 NVDA 相关段落"""
    paragraphs: List[str] = []
    paras = re.split(r'\n\s*\n', content)
    for para in paras:
        para = para.strip()
        if len(para) < min_len or len(para) > max_len:
            continue
        para_lower = para.lower()
        if any(kw.lower() in para_lower for kw in NVDA_KEYWORDS):
            paragraphs.append(para)
    return paragraphs

def generate_annotation_template(paragraph: str, doc_path: Path, title: str) -> Dict[str, Any]:
    """生成标注模板"""
    content = paragraph
    para_lower = content.lower()
    keywords = [kw for kw in NVDA_KEYWORDS if kw.lower() in para_lower]
    
    # 推断意图标签
    intent_label = "single_stock"  # 默认
    if any(kw in keywords for kw in ["H100", "H200", "B100", "B200", "Blackwell", "Hopper"]):
        intent_label = "single_stock"
    elif "AI芯片" in keywords or "AI chip" in keywords:
        intent_label = "single_stock"
    elif "数据中心" in content or "Data Center" in content:
        intent_label = "single_stock"
    
    # 推断路由
    expected_primary = "vector"  # 默认语义检索
    if "对比" in content or "比较" in content:
        expected_primary = "hybrid"
        intent_label = "compare"
    elif "影响" in content or "趋势" in content:
        expected_primary = "hybrid"
    
    # 判断是否困难样本
    hard_cases = len(keywords) > 3 or any(
        kw in content for kw in ["估值", "风险", "竞争", "预期", "不确定"]
    )
    
    template = {
        "query": "",  # 待标注
        "intent_label": intent_label,
        "expected_primary": expected_primary,
        "expected_entities": ["NVDA"],
        "category": "nvda_scope",
        "hard_cases": hard_cases,
        "doc_path": str(doc_path),
        "title": title,
        "passage": content,
        "keywords_matched": keywords,
        "annotation_status": "pending",
    }
    
    return template

def main():
    print("=" * 60)
    print("NVDA Scope 标注模板生成")
    print("=" * 60)
    
    # 加载 manifest
    print(f"\n加载 manifest: {NVDA_MANIFEST_PATH}")
    manifest = load_manifest()
    print(f"Manifest 文档数: {len(manifest.get('metadata', {}))}")
    
    # 查找 NVDA 相关文档
    print(f"\n扫描研报目录: {NVDA_FALLBACK_ROOT}")
    nvda_docs = find_nvda_documents()
    print(f"NVDA 相关文档数: {len(nvda_docs)}")
    
    # 提取段落并生成模板
    all_templates = []
    
    for doc_path in nvda_docs[:50]:  # 限制前 50 个文档
        try:
            content = doc_path.read_text(encoding='utf-8')
            title = doc_path.stem
            paragraphs = extract_nvda_paragraphs(content)
            for para in paragraphs:
                template = generate_annotation_template(para, doc_path, title)
                all_templates.append(template)
        
        except Exception as e:
            print(f"Error processing {doc_path}: {e}")
    
    print(f"\n生成标注模板数: {len(all_templates)}")
    
    # 统计
    intent_dist = {}
    primary_dist = {}
    hard_count = 0
    
    for t in all_templates:
        intent = t["intent_label"]
        primary = t["expected_primary"]
        intent_dist[intent] = intent_dist.get(intent, 0) + 1
        primary_dist[primary] = primary_dist.get(primary, 0) + 1
        if t["hard_cases"]:
            hard_count += 1
    
    print(f"\n意图分布: {intent_dist}")
    print(f"路由分布: {primary_dist}")
    print(f"困难样本数: {hard_count}")
    
    # 保存
    output_path = Path(OUTPUT_PATH)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        for template in all_templates:
            f.write(json.dumps(template, ensure_ascii=False) + '\n')
    
    print(f"\n输出文件: {output_path}")
    print(f"文件大小: {output_path.stat().st_size / 1024:.1f} KB")
    print("\n完成!")

if __name__ == "__main__":
    main()
