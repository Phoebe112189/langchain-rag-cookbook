#!/usr/bin/env python3
"""FastText 意图分类训练脚本"""

import fasttext
import json
from pathlib import Path

# 训练
print("Training FastText model...")
model = fasttext.train_supervised(
    input='config/intent_train.txt',
    lr=0.5,
    epoch=25,
    wordNgrams=2,
    dim=100,
    loss='softmax'
)

# 保存模型
model.save_model('config/intent_classifier.bin')
print("Model saved to config/intent_classifier.bin")

# 验证集评估
print("\nValidation set evaluation:")
result = model.test('config/intent_valid.txt')
print(f"  Samples: {result[0]}")
print(f"  Precision: {result[1]:.4f}")
print(f"  Recall: {result[2]:.4f}")

# 测试集评估
print("\nTest set evaluation:")
result = model.test('config/intent_test.txt')
print(f"  Samples: {result[0]}")
print(f"  Precision: {result[1]:.4f}")
print(f"  Recall: {result[2]:.4f}")

# 测试预测
print("\nSample predictions:")
test_queries = [
    "AAPL 最新股价",
    "美联储加息影响",
    "茅台和五粮液对比"
]
for q in test_queries:
    labels, probs = model.predict(q, k=1)
    import numpy as np
    print(f"  '{q}' -> {labels[0]} ({float(probs[0]):.4f})")

print("\nTraining completed!")
