#!/usr/bin/env python3
"""FastText 模型分析与重建"""

import fasttext
import os

print("=== 分析当前模型 ===")
model = fasttext.load_model('config/intent_classifier.bin')
print(f"Dimension: {model.get_dimension()}")
print(f"Words: {len(model.words)}")
print(f"Labels: {len(model.labels)}")

expected_size = (186 * 100 + 7 * 100) * 4 / 1024
print(f"\n预期大小: ~{expected_size:.1f} KB")
print(f"实际大小: {os.path.getsize('config/intent_classifier.bin') / 1024 / 1024:.1f} MB")

print("\n=== 重建模型（最小配置）===")
os.remove('config/intent_classifier.bin')

model = fasttext.train_supervised(
    input='config/intent_train.txt',
    lr=0.5,
    epoch=10,
    wordNgrams=1,
    dim=50,
    loss='softmax',
    minn=0,
    maxn=0
)

model.save_model('config/intent_classifier.bin')
new_size = os.path.getsize('config/intent_classifier.bin') / 1024 / 1024
print(f"新模型大小: {new_size:.2f} MB")

m = fasttext.load_model('config/intent_classifier.bin')
print(f"Words: {len(m.words)}, Dim: {m.get_dimension()}")
