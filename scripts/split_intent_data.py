#!/usr/bin/env python3
"""FastText 意图分类数据拆分脚本"""

import json
import random
from pathlib import Path
from collections import Counter

# 配置
random.seed(42)
SPLIT_RATIO = (0.8, 0.1, 0.1)  # train/valid/test

# 路径
input_file = Path("config/intent_training_data.txt")
train_file = Path("config/intent_train.txt")
valid_file = Path("config/intent_valid.txt")
test_file = Path("config/intent_test.txt")
stats_file = Path("config/intent_split_stats.json")

# 读取数据
data_by_label = {}
total_count = 0

with open(input_file, 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith('__label__'):
            parts = line.split(' ', 1)
            if len(parts) == 2:
                label = parts[0].replace('__label__', '')
                text = parts[1]
                if label not in data_by_label:
                    data_by_label[label] = []
                data_by_label[label].append(line)
                total_count += 1

print(f"Total samples: {total_count}")
print(f"Labels: {list(data_by_label.keys())}")

# 分层拆分
train_data, valid_data, test_data = [], [], []

for label, samples in data_by_label.items():
    random.shuffle(samples)
    n = len(samples)
    n_train = int(n * SPLIT_RATIO[0])
    n_valid = int(n * SPLIT_RATIO[1])
    
    train_data.extend(samples[:n_train])
    valid_data.extend(samples[n_train:n_train+n_valid])
    test_data.extend(samples[n_train+n_valid:])

# 打乱
random.shuffle(train_data)
random.shuffle(valid_data)
random.shuffle(test_data)

# 写入文件
with open(train_file, 'w', encoding='utf-8') as f:
    f.write('\n'.join(train_data) + '\n')

with open(valid_file, 'w', encoding='utf-8') as f:
    f.write('\n'.join(valid_data) + '\n')

with open(test_file, 'w', encoding='utf-8') as f:
    f.write('\n'.join(test_data) + '\n')

# 统计
stats = {
    "total": total_count,
    "train": len(train_data),
    "valid": len(valid_data),
    "test": len(test_data),
    "labels": {label: len(samples) for label, samples in data_by_label.items()},
    "split_ratio": SPLIT_RATIO
}

with open(stats_file, 'w', encoding='utf-8') as f:
    json.dump(stats, f, indent=2, ensure_ascii=False)

print(f"\nDone! Train={len(train_data)}, Valid={len(valid_data)}, Test={len(test_data)}")
