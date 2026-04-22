#!/usr/bin/env python3
"""Reranker 数据构建与拆分脚本"""

import json
import random
from pathlib import Path

# 配置
random.seed(42)
SPLIT_RATIO = (0.8, 0.1, 0.1)

# 路径
input_file = Path("evaluation_results/testset_20260304_144213.json")
output_dir = Path("artifacts/rerank_dataset")
output_dir.mkdir(parents=True, exist_ok=True)

# 读取 RAGAS 测试集
with open(input_file, 'r', encoding='utf-8') as f:
    ragas_data = json.load(f)

print(f"Total RAGAS samples: {len(ragas_data)}")

# 构建 Reranker 训练数据
# 格式: (query, passage, label) 三元组
rerank_data = []

for item in ragas_data:
    query = item.get("question", "")
    context = item.get("context", "")
    ground_truth = item.get("ground_truth", "")
    
    if not query or not context:
        continue
    
    # 正样本 (label=2: 强相关)
    positive_sample = {
        "query": query,
        "passage": context,
        "label": 2,
        "source": "ground_truth"
    }
    rerank_data.append(positive_sample)
    
    # 生成负样本 (label=0: 不相关)
    # 从其他样本的 context 中采样作为负样本
    other_contexts = [x.get("context", "") for x in ragas_data if x != item and x.get("context")]
    if other_contexts:
        neg_context = random.choice(other_contexts)
        negative_sample = {
            "query": query,
            "passage": neg_context,
            "label": 0,
            "source": "negative_sampling"
        }
        rerank_data.append(negative_sample)

print(f"Generated rerank samples: {len(rerank_data)}")

# 统计标签分布
label_dist = {}
for item in rerank_data:
    l = item.get('label', -1)
    label_dist[l] = label_dist.get(l, 0) + 1
print(f"Label distribution: {label_dist}")

# 拆分
random.shuffle(rerank_data)
n = len(rerank_data)
n_train = int(n * SPLIT_RATIO[0])
n_valid = int(n * SPLIT_RATIO[1])

train_data = rerank_data[:n_train]
valid_data = rerank_data[n_train:n_train+n_valid]
test_data = rerank_data[n_train+n_valid:]

# 写入文件
def write_jsonl(data, path):
    with open(path, 'w', encoding='utf-8') as f:
        for item in data:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')

write_jsonl(train_data, output_dir / "rerank_train.jsonl")
write_jsonl(valid_data, output_dir / "rerank_valid.jsonl")
write_jsonl(test_data, output_dir / "rerank_test.jsonl")

# 统计
stats = {
    "total": n,
    "train": len(train_data),
    "valid": len(valid_data),
    "test": len(test_data),
    "label_distribution": label_dist,
    "split_ratio": SPLIT_RATIO,
    "generation_method": "positive_from_ground_truth + negative_from_other_contexts"
}

with open(output_dir / "rerank_split_stats.json", 'w', encoding='utf-8') as f:
    json.dump(stats, f, indent=2, ensure_ascii=False)

print(f"\nDone! Train={len(train_data)}, Valid={len(valid_data)}, Test={len(test_data)}")
print(f"Files created in: {output_dir}")
