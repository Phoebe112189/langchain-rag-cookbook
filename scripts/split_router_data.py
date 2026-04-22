#!/usr/bin/env python3
"""路由分类器数据转换与拆分脚本"""

import json
import random
from pathlib import Path

# 配置
random.seed(42)
SPLIT_RATIO = (0.8, 0.1, 0.1)

# 路径
input_file = Path("tests/router_golden_set.json")
output_dir = Path("artifacts/router_dataset")
output_dir.mkdir(parents=True, exist_ok=True)

# 读取数据
with open(input_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"Total samples: {len(data)}")

# 统计标签分布
primary_dist = {}
for item in data:
    p = item.get('expected_primary', 'unknown')
    primary_dist[p] = primary_dist.get(p, 0) + 1
print(f"Primary distribution: {primary_dist}")

# 转换为 JSONL 格式
jsonl_data = []
for item in data:
    jsonl_item = {
        "query": item.get("query", ""),
        "expected_primary": item.get("expected_primary", ""),
        "expected_entities": item.get("expected_entities", []),
        "category": item.get("category", ""),
        "expected_hyperedge": item.get("expected_hyperedge", "")
    }
    jsonl_data.append(jsonl_item)

# 拆分
random.shuffle(jsonl_data)
n = len(jsonl_data)
n_train = int(n * SPLIT_RATIO[0])
n_valid = int(n * SPLIT_RATIO[1])

train_data = jsonl_data[:n_train]
valid_data = jsonl_data[n_train:n_train+n_valid]
test_data = jsonl_data[n_train+n_valid:]

# 写入文件
def write_jsonl(data, path):
    with open(path, 'w', encoding='utf-8') as f:
        for item in data:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')

write_jsonl(train_data, output_dir / "router_train.jsonl")
write_jsonl(valid_data, output_dir / "router_valid.jsonl")
write_jsonl(test_data, output_dir / "router_test.jsonl")

# 统计
stats = {
    "total": n,
    "train": len(train_data),
    "valid": len(valid_data),
    "test": len(test_data),
    "primary_distribution": primary_dist,
    "split_ratio": SPLIT_RATIO
}

with open(output_dir / "router_split_stats.json", 'w', encoding='utf-8') as f:
    json.dump(stats, f, indent=2, ensure_ascii=False)

print(f"\nDone! Train={len(train_data)}, Valid={len(valid_data)}, Test={len(test_data)}")
print(f"Files created in: {output_dir}")
