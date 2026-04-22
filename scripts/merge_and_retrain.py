#!/usr/bin/env python3
"""
增量训练脚本：合并 NVDA scope 数据并重新训练

数据源:
- 原始意图数据: config/intent_training_data.txt
- NVDA scope 模板: artifacts/nvda_scope_annotation_seed.jsonl
- 路由数据: artifacts/router_dataset/router_train.jsonl
"""

import json
import random
from pathlib import Path

# 配置
random.seed(42)

# ==================== 1. FastText 意图分类增量训练 ====================
print("=" * 60)
print("FastText 意图分类增量训练")
print("=" * 60)

# 加载原始数据
original_intent = []
with open('config/intent_training_data.txt', 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if line and not line.startswith('#') and line.startswith('__label__'):
            original_intent.append(line)

print(f"原始意图数据: {len(original_intent)} 条")

# 加载 NVDA 模板并转换为 FastText 格式
nvda_templates = []
with open('artifacts/nvda_scope_annotation_seed.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        if line.strip():
            template = json.loads(line)
            # 跳过空 passage
            context = template.get('passage') or template.get('context_snippet')
            if context:
                intent = template.get('intent_label') or "single_stock"
                
                # 生成查询模板
                if "H100" in context or "H200" in context:
                    query = f"NVDA {context[:50]}"
                elif "数据中心" in context or "Data Center" in context:
                    query = f"英伟达数据中心业务"
                else:
                    query = f"NVDA 最新动态"
                
                fasttext_line = f"__label__{intent} {query}"
                nvda_templates.append(fasttext_line)

print(f"NVDA 增量数据: {len(nvda_templates)} 条")

# 合并
all_intent_data = original_intent + nvda_templates
random.shuffle(all_intent_data)

print(f"合并后总数: {len(all_intent_data)} 条")

# 拆分
n = len(all_intent_data)
n_train = int(n * 0.8)
n_valid = int(n * 0.1)

train_data = all_intent_data[:n_train]
valid_data = all_intent_data[n_train:n_train+n_valid]
test_data = all_intent_data[n_train+n_valid:]

# 保存
with open('config/intent_train_augmented.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(train_data) + '\n')

with open('config/intent_valid_augmented.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(valid_data) + '\n')

with open('config/intent_test_augmented.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(test_data) + '\n')

print(f"训练集: {len(train_data)}")
print(f"验证集: {len(valid_data)}")
print(f"测试集: {len(test_data)}")

# 训练 FastText
print("\n训练 FastText...")
import fasttext

model = fasttext.train_supervised(
    input='config/intent_train_augmented.txt',
    lr=0.5,
    epoch=25,
    wordNgrams=2,
    dim=100,
    loss='softmax'
)

model.save_model('config/intent_classifier_augmented.bin')
print("模型保存: config/intent_classifier_augmented.bin")

# 评估
print("\n验证集评估:")
result = model.test('config/intent_valid_augmented.txt')
print(f"  Samples: {result[0]}")
print(f"  Precision: {result[1]:.4f}")
print(f"  Recall: {result[2]:.4f}")

# ==================== 2. 路由分类器增量训练 ====================
print("\n" + "=" * 60)
print("路由分类器增量训练")
print("=" * 60)

# 加载原始路由数据
original_router = []
with open('artifacts/router_dataset/router_train.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        if line.strip():
            original_router.append(json.loads(line))

print(f"原始路由数据: {len(original_router)} 条")

# 从 NVDA 模板生成路由数据
nvda_router = []
with open('artifacts/nvda_scope_annotation_seed.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        if line.strip():
            template = json.loads(line)
            context = template.get('passage') or template.get('context_snippet')
            if context:
                router_item = {
                    "query": f"NVDA {context[:30]}",
                    "expected_primary": template.get('expected_primary') or "vector",
                    "expected_entities": template.get('expected_entities') or ["NVDA"],
                    "category": template.get('category') or "nvda_scope"
                }
                nvda_router.append(router_item)

print(f"NVDA 路由增量数据: {len(nvda_router)} 条")

# 合并
all_router_data = original_router + nvda_router
random.shuffle(all_router_data)

print(f"合并后总数: {len(all_router_data)} 条")

# 保存
with open('artifacts/router_dataset/router_train_augmented.jsonl', 'w', encoding='utf-8') as f:
    for item in all_router_data:
        f.write(json.dumps(item, ensure_ascii=False) + '\n')

# 训练 LightGBM
print("\n训练 LightGBM...")
import numpy as np
import lightgbm as lgb
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

def extract_features(item):
    query = item.get("query", "")
    entities = item.get("expected_entities", [])
    return [len(query), len(entities), 1 if entities else 0]

X_train = np.array([extract_features(d) for d in all_router_data])
y_raw = [d.get("expected_primary", "vector") for d in all_router_data]

le = LabelEncoder()
y_train = le.fit_transform(y_raw)

print(f"类别: {le.classes_}")

model = lgb.LGBMClassifier(n_estimators=20, verbosity=-1, random_state=42)
model.fit(X_train, y_train)

# 在训练集上评估
y_pred = model.predict(X_train)
acc = accuracy_score(y_train, y_pred)
print(f"训练集 Accuracy: {acc:.4f}")

# 保存
model.booster_.save_model('artifacts/router_model_augmented.txt')
print("模型保存: artifacts/router_model_augmented.txt")

print("\n" + "=" * 60)
print("增量训练完成!")
print("=" * 60)
