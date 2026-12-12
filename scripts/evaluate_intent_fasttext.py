#!/usr/bin/env python3
"""FastText 模型评估脚本 (兼容 numpy 2.x)"""

import fasttext
import json
import numpy as np

# 加载模型
print("Loading model...")
model = fasttext.load_model('config/intent_classifier.bin')

# 验证集评估
print("\n=== Validation Set Evaluation ===")
with open('config/intent_valid.txt', 'r') as f:
    valid_lines = [l.strip() for l in f if l.strip() and not l.startswith('#')]

correct = 0
total = len(valid_lines)
for line in valid_lines:
    parts = line.split(' ', 1)
    if len(parts) == 2:
        true_label = parts[0]
        text = parts[1]
        # 使用底层 API 避免numpy问题
        prediction = model.predict(text.lower())
        pred_label = prediction[0][0]
        if pred_label == true_label:
            correct += 1

print(f"Accuracy: {correct}/{total} = {correct/total*100:.2f}%")

# 测试集评估
print("\n=== Test Set Evaluation ===")
with open('config/intent_test.txt', 'r') as f:
    test_lines = [l.strip() for l in f if l.strip() and not l.startswith('#')]

correct = 0
total = len(test_lines)
for line in test_lines:
    parts = line.split(' ', 1)
    if len(parts) == 2:
        true_label = parts[0]
        text = parts[1]
        prediction = model.predict(text.lower())
        pred_label = prediction[0][0]
        if pred_label == true_label:
            correct += 1

print(f"Accuracy: {correct}/{total} = {correct/total*100:.2f}%")

# 样本预测
print("\n=== Sample Predictions ===")
test_queries = [
    "AAPL 最新股价",
    "美联储加息影响",
    "茅台和五粮液对比",
    "特斯拉 FSD 最新进展"
]
for q in test_queries:
    pred = model.predict(q.lower())
    print(f"  '{q}' -> {pred[0][0]}")

print("\nEvaluation completed!")
