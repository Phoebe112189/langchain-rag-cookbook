#!/usr/bin/env python3
"""标注数据质量检查"""
import json
from collections import defaultdict, Counter
from pathlib import Path

# 读取已补全的标注数据
annotations = []
with open('artifacts/annotation_pipeline/annotations_ready.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        annotations.append(json.loads(line))

print("="*80)
print("标注数据质量检查报告")
print("="*80)

# 1. 基本统计
print(f"\n【1. 基本统计】")
print(f"总数据量: {len(annotations)} 条")

# 2. 意图分布
print(f"\n【2. 意图分布】")
intent_dist = Counter(a['intent_label'] for a in annotations)
for intent, count in intent_dist.most_common():
    pct = count / len(annotations) * 100
    print(f"  {intent:15s}: {count:3d} ({pct:5.1f}%)")

# 3. 路由分布
print(f"\n【3. 路由分布】")
route_dist = Counter(a['expected_primary'] for a in annotations)
for route, count in route_dist.most_common():
    pct = count / len(annotations) * 100
    print(f"  {route:10s}: {count:3d} ({pct:5.1f}%)")

# 4. 实体统计
print(f"\n【4. 实体统计】")
entity_counts = [len(a.get('expected_entities', [])) for a in annotations]
print(f"  平均实体数: {sum(entity_counts)/len(entity_counts):.2f}")
print(f"  实体分布: {Counter(entity_counts)}")

# 5. Hard cases
print(f"\n【5. Hard Cases】")
hard_cases = [a for a in annotations if a.get('hard_cases', False)]
print(f"  Hard cases 数量: {len(hard_cases)} ({len(hard_cases)/len(annotations)*100:.1f}%)")

# 6. 质检标记
print(f"\n【6. 质检标记】")
qa_flagged = [a for a in annotations if a.get('qa_flags')]
print(f"  有质检标记的条目: {len(qa_flagged)}")

# 7. Query 长度分析
print(f"\n【7. Query 长度分析】")
query_lengths = [len(a['query']) for a in annotations]
print(f"  平均长度: {sum(query_lengths)/len(query_lengths):.1f} 字符")
print(f"  最短: {min(query_lengths)} 字符")
print(f"  最长: {max(query_lengths)} 字符")

# 8. 数据来源分布
print(f"\n【8. 数据来源分布】")
docs = [a['doc_path'].split('/')[-2] for a in annotations]
doc_dist = Counter(docs)
print(f"  来源文档数: {len(doc_dist)}")

# 9. 必填字段完整性检查
print(f"\n【9. 必填字段完整性检查】")
required_fields = ['query', 'intent_label', 'expected_primary', 'expected_entities', 'passage']
incomplete = []
for a in annotations:
    missing = [f for f in required_fields if f not in a or not a.get(f)]
    if missing:
        incomplete.append({'id': a.get('id', 'unknown'), 'missing': missing})

if incomplete:
    print(f"  ❌ 发现 {len(incomplete)} 条不完整数据")
else:
    print(f"  ✅ 所有数据字段完整")

# 10. Query 多样性
print(f"\n【10. Query 多样性】")
unique_queries = len(set(a['query'] for a in annotations))
print(f"  唯一查询数: {unique_queries}/{len(annotations)} ({unique_queries/len(annotations)*100:.1f}%)")

duplicates = [a['query'] for a in annotations]
dup_queries = [q for q, count in Counter(duplicates).items() if count > 1]
if dup_queries:
    print(f"  ⚠️ 发现 {len(dup_queries)} 个重复查询")

print("\n" + "="*80)
print("质量评分")
print("="*80)

# 计算质量评分
score = 0
max_score = 100

# 字段完整性 (30分)
if not incomplete:
    score += 30
    print("✅ 字段完整性: 30/30")
else:
    print(f"❌ 字段完整性: 0/30")

# 数据多样性 (25分)
if unique_queries / len(annotations) >= 0.95:
    score += 25
    print("✅ 查询多样性: 25/25")
elif unique_queries / len(annotations) >= 0.80:
    score += 15
    print("⚠️ 查询多样性: 15/25")
else:
    print("❌ 查询多样性: 0/25")

# 意图分布 (25分)
if len(intent_dist) >= 5:
    score += 25
    print("✅ 意图分布: 25/25 (多意图)")
elif len(intent_dist) >= 3:
    score += 15
    print("⚠️ 意图分布: 15/25 (意图较少)")
else:
    print("❌ 意图分布: 0/25 (意图单一)")

# 路由分布 (20分)
if len(route_dist) >= 3:
    score += 20
    print("✅ 路由分布: 20/20 (多路由)")
elif len(route_dist) >= 2:
    score += 10
    print("⚠️ 路由分布: 10/20 (路由较少)")
else:
    print("❌ 路由分布: 0/20 (路由单一)")

print(f"\n总分: {score}/{max_score}")
print(f"评级: {'优秀' if score >= 80 else '良好' if score >= 60 else '需改进'}")
