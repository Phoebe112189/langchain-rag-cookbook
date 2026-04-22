#!/usr/bin/env python3
"""路由分类器训练脚本 (简化版)"""

import json
import numpy as np
from pathlib import Path
import lightgbm as lgb
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

print("Loading data...")
train_data, test_data = [], []
for line in open("artifacts/router_dataset/router_train.jsonl"):
    train_data.append(json.loads(line.strip()))
for line in open("artifacts/router_dataset/router_test.jsonl"):
    test_data.append(json.loads(line.strip()))

print(f"Train: {len(train_data)}, Test: {len(test_data)}")

def extract_features(item):
    query = item.get("query", "")
    entities = item.get("expected_entities", [])
    return [len(query), len(entities), 1 if entities else 0]

X_train = np.array([extract_features(d) for d in train_data])
X_test = np.array([extract_features(d) for d in test_data])

y_raw_train = [d.get("expected_primary", "unknown") for d in train_data]
y_raw_test = [d.get("expected_primary", "unknown") for d in test_data]
le = LabelEncoder()
y_train = le.fit_transform(y_raw_train)
y_test = le.transform(y_raw_test)

print(f"Classes: {le.classes_}")

# 训练
print("Training...")
model = lgb.LGBMClassifier(n_estimators=10, verbosity=-1, random_state=42)
model.fit(X_train, y_train)

# 评估
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"Test Accuracy: {acc:.4f}")

# 保存
model.booster_.save_model("artifacts/router_model.txt")
print("Model saved to: artifacts/router_model.txt")
