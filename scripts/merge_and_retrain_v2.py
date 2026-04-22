#!/usr/bin/env python3
"""
增量训练脚本 V2：正确读取 NVDA scope 模板并训练

数据源:
- 原始意图数据: config/intent_training_data.txt
- NVDA scope 模板: artifacts/nvda_scope_annotation_seed.jsonl
- 路由数据: tests/router_golden_set.json
"""

import json
import random
from pathlib import Path
from collections import Counter

# 配置
random.seed(42)

print("=" * 70)
print("NVDA Scope 增量训练 V2")
print("=" * 70)

# ==================== 1. 加载 NVDA 模板 ====================
print("\n[1] 加载 NVDA 标注模板...")

nvda_templates = []
with open('artifacts/nvda_scope_annotation_seed.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        if line.strip():
            template = json.loads(line)
            # 检查必要字段
            passage = template.get('passage', '')
            intent = template.get('intent_label', '')
            primary = template.get('expected_primary', '')
            
            if passage and intent and primary:
                nvda_templates.append(template)

print(f"有效 NVDA 模板数: {len(nvda_templates)}")

# 统计
intent_dist = Counter(t['intent_label'] for t in nvda_templates)
primary_dist = Counter(t['expected_primary'] for t in nvda_templates)
print(f"意图分布: {dict(intent_dist)}")
print(f"路由分布: {dict(primary_dist)}")

# ==================== 2. FastText 意图分类增量训练 ====================
print("\n[2] FastText 意图分类增量训练...")

# 加载原始数据
original_intent = []
with open('config/intent_training_data.txt', 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if line and not line.startswith('#') and line.startswith('__label__'):
            original_intent.append(line)

print(f"原始意图数据: {len(original_intent)} 条")

# 从 NVDA 模板生成 FastText 格式
nvda_intent_data = []
for t in nvda_templates:
    passage = t['passage']
    intent = t['intent_label']
    
    # 从 passage 生成查询（取前50字符作为查询）
    query = passage[:50].replace('\n', ' ').strip()
    
    # FastText 格式
    fasttext_line = f"__label__{intent} {query}"
    nvda_intent_data.append(fasttext_line)

print(f"NVDA 增量意图数据: {len(nvda_intent_data)} 条")

# 合并
all_intent_data = original_intent + nvda_intent_data
random.shuffle(all_intent_data)

print(f"合并后总数: {len(all_intent_data)} 条")

# 拆分 80/10/10
n = len(all_intent_data)
n_train = int(n * 0.8)
n_valid = int(n * 0.1)

train_data = all_intent_data[:n_train]
valid_data = all_intent_data[n_train:n_train+n_valid]
test_data = all_intent_data[n_train+n_valid:]

# 保存
with open('config/intent_train_v2.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(train_data) + '\n')

with open('config/intent_valid_v2.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(valid_data) + '\n')

with open('config/intent_test_v2.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(test_data) + '\n')

print(f"训练集: {len(train_data)}, 验证集: {len(valid_data)}, 测试集: {len(test_data)}")

# 训练 FastText
print("\n训练 FastText...")
import fasttext

model = fasttext.train_supervised(
    input='config/intent_train_v2.txt',
    lr=0.5,
    epoch=25,
    wordNgrams=2,
    dim=100,
    loss='softmax'
)

model.save_model('config/intent_classifier_v2.bin')
print("模型保存: config/intent_classifier_v2.bin")

# 验证集评估
print("\n验证集评估:")
result = model.test('config/intent_valid_v2.txt')
print(f"  Samples: {result[0]}")
print(f"  Precision: {result[1]:.4f}")
print(f"  Recall: {result[2]:.4f}")

# ==================== 3. 路由分类器增量训练 ====================
print("\n[3] 路由分类器增量训练...")

# 加载原始路由数据
with open('tests/router_golden_set.json', 'r', encoding='utf-8') as f:
    original_router = json.load(f)

print(f"原始路由数据: {len(original_router)} 条")

# 从 NVDA 模板生成路由数据
nvda_router_data = []
for t in nvda_templates:
    passage = t['passage']
    primary = t['expected_primary']
    entities = t['expected_entities']
    
    # 从 passage 生成查询
    query = passage[:30].replace('\n', ' ').strip()
    
    router_item = {
        "query": query,
        "expected_primary": primary,
        "expected_entities": entities,
        "category": "nvda_scope"
    }
    nvda_router_data.append(router_item)

print(f"NVDA 路由数据: {len(nvda_router_data)} 条")

# 合并
all_router_data = original_router + nvda_router_data
random.shuffle(all_router_data)

print(f"合并后总数: {len(all_router_data)} 条")

# 保存
with open('artifacts/router_dataset/router_train_v2.jsonl', 'w', encoding='utf-8') as f:
    for item in all_router_data:
        f.write(json.dumps(item, ensure_ascii=False) + '\n')

# 训练 LightGBM
print("\n训练 LightGBM...")
import numpy as np
import lightgbm as lgb
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report

def extract_features(item):
    query = item.get("query", "")
    entities = item.get("expected_entities", [])
    return [
        len(query),
        len(entities),
        1 if entities else 0,
        1 if "NVDA" in query else 0,
        1 if "英伟达" in query else 0
    ]

X_train = np.array([extract_features(d) for d in all_router_data])
y_raw = [d.get("expected_primary", "vector") for d in all_router_data]

le = LabelEncoder()
y_train = le.fit_transform(y_raw)

print(f"类别: {le.classes_}")
print(f"类别分布: {Counter(y_raw)}")

model = lgb.LGBMClassifier(n_estimators=50, verbosity=-1, random_state=42)
model.fit(X_train, y_train)

# 评估
y_pred = model.predict(X_train)
acc = accuracy_score(y_train, y_pred)
print(f"训练集 Accuracy: {acc:.4f}")

# 详细报告
print("\n分类报告:")
print(classification_report(y_train, y_pred, target_names=le.classes_, zero_division=0))

# 保存
model.booster_.save_model('artifacts/router_model_v2.txt')
print("模型保存: artifacts/router_model_v2.txt")

# ==================== 4. 汇总 ====================
print("\n" + "=" * 70)
print("增量训练完成!")
print("=" * 70)

print(f"\nFastText:")
print(f"  原始数据: {len(original_intent)} 条")
print(f"  NVDA 增量: {len(nvda_intent_data)} 条")
print(f"  合并后: {len(all_intent_data)} 条")
print(f"  验证集 Precision: {result[1]:.4f}")

print(f"\n路由分类器:")
print(f"  原始数据: {len(original_router)} 条")
print(f"  NVDA 增量: {len(nvda_router_data)} 条")
print(f"  合并后: {len(all_router_data)} 条")
print(f"  训练集 Accuracy: {acc:.4f}")
