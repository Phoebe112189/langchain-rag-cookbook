#!/usr/bin/env python3
"""重新训练 FastText 模型"""

import fasttext
import os

print("Training FastText model...")

# 标准配置训练
model = fasttext.train_supervised(
    input='config/intent_train.txt',
    lr=0.5,
    epoch=25,
    wordNgrams=2,
    dim=100,
    loss='softmax'
)

# 保存
model.save_model('config/intent_classifier.bin')

# 检查
size = os.path.getsize('config/intent_classifier.bin') / 1024 / 1024
print(f"Model size: {size:.2f} MB")
print(f"Words: {len(model.words)}")
print(f"Labels: {model.labels}")
print(f"Dimension: {model.get_dimension()}")

# 简单测试
print("\nTest predictions:")
test_queries = ["AAPL 股价", "美联储加息"]
for q in test_queries:
    try:
        pred = model.predict(q)
        print(f"  {q} -> {pred[0][0]}")
    except:
        print(f"  {q} -> prediction error (numpy issue)")

print("\nModel saved!")
