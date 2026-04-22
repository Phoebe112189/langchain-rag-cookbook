#!/usr/bin/env python3
"""Embedding 训练数据构建与拆分脚本"""

import json
import random
from pathlib import Path

# 配置
random.seed(42)
SPLIT_RATIO = (0.8, 0.1, 0.1)

# 路径
input_file = Path("evaluation_results/testset_20260304_144213.json")
output_dir = Path("artifacts/embedding_pairs")
output_dir.mkdir(parents=True, exist_ok=True)

# 读取 RAGAS 测试集
with open(input_file, 'r', encoding='utf-8') as f:
    ragas_data = json.load(f)

print(f"Total RAGAS samples: {len(ragas_data)}")

# 构建 Embedding 训练数据
# 格式: (query, passage, relevance) 配对
embedding_data = []

for item in ragas_data:
    query = item.get("question", "")
    context = item.get("context", "")
    ground_truth = item.get("ground_truth", "")
    
    if not query or not context:
        continue
    
    # 正样本 (relevance=3: 高度相关)
    positive_pair = {
        "query": query,
        "passage": context,
        "relevance": 3,
        "type": "positive",
        "source": "ground_truth_context"
    }
    embedding_data.append(positive_pair)
    
    # Q-A 配对 (relevance=3)
    if ground_truth:
        qa_pair = {
            "query": query,
            "passage": ground_truth,
            "relevance": 3,
            "type": "positive",
            "source": "ground_truth_answer"
        }
        embedding_data.append(qa_pair)
    
    # 负样本 (relevance=0: 不相关)
    other_contexts = [x.get("context", "") for x in ragas_data if x != item and x.get("context")]
    if other_contexts:
        neg_context = random.choice(other_contexts)
        negative_pair = {
            "query": query,
            "passage": neg_context,
            "relevance": 0,
            "type": "negative",
            "source": "other_context"
        }
        embedding_data.append(negative_pair)

print(f"Generated embedding pairs: {len(embedding_data)}")

# 统计
type_dist = {}
source_dist = {}
for item in embedding_data:
    t = item.get('type', 'unknown')
    s = item.get('source', 'unknown')
    type_dist[t] = type_dist.get(t, 0) + 1
    source_dist[s] = source_dist.get(s, 0) + 1
print(f"Type distribution: {type_dist}")
print(f"Source distribution: {source_dist}")

# 拆分
random.shuffle(embedding_data)
n = len(embedding_data)
n_train = int(n * SPLIT_RATIO[0])
n_valid = int(n * SPLIT_RATIO[1])

train_data = embedding_data[:n_train]
valid_data = embedding_data[n_train:n_train+n_valid]
test_data = embedding_data[n_train+n_valid:]

# 写入文件
def write_jsonl(data, path):
    with open(path, 'w', encoding='utf-8') as f:
        for item in data:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')

write_jsonl(train_data, output_dir / "embed_train.jsonl")
write_jsonl(valid_data, output_dir / "embed_valid.jsonl")
write_jsonl(test_data, output_dir / "embed_test.jsonl")

# 统计
stats = {
    "total": n,
    "train": len(train_data),
    "valid": len(valid_data),
    "test": len(test_data),
    "type_distribution": type_dist,
    "source_distribution": source_dist,
    "split_ratio": SPLIT_RATIO
}

with open(output_dir / "embed_split_stats.json", 'w', encoding='utf-8') as f:
    json.dump(stats, f, indent=2, ensure_ascii=False)

print(f"\nDone! Train={len(train_data)}, Valid={len(valid_data)}, Test={len(test_data)}")
print(f"Files created in: {output_dir}")
