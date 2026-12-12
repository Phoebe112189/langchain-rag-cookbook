#!/usr/bin/env python3
"""
训练 FastText 意图分类模型

用法：
    python scripts/train_intent_classifier.py
    python scripts/train_intent_classifier.py --input config/intent_training_data.txt --output config/intent_classifier.bin

标签集：
    single_stock, macro, event, compare, vague, compound, doc_parse

依赖：
    pip install fasttext  (可选依赖，缺失时 SemanticProbe 自动降级)
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Tuple

from scripts.dataset_utils import (
    dedupe_preserve_order,
    normalize_text,
    save_stats,
    split_indices,
    write_txt,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


def main() -> int:
    parser = argparse.ArgumentParser(description="Train FastText intent classifier for query router")
    parser.add_argument(
        "--input",
        default=str(PROJECT_ROOT / "config" / "intent_training_data.txt"),
        help="Path to training data file (FastText format)",
    )
    parser.add_argument(
        "--output",
        default=str(PROJECT_ROOT / "config" / "intent_classifier.bin"),
        help="Path to save trained model",
    )
    parser.add_argument("--epoch", type=int, default=50, help="Training epochs")
    parser.add_argument("--lr", type=float, default=0.5, help="Learning rate")
    parser.add_argument("--word-ngrams", type=int, default=2, help="Word n-grams")
    parser.add_argument("--dim", type=int, default=50, help="Embedding dimension")
    parser.add_argument("--seed", type=int, default=42, help="Random seed for split")
    parser.add_argument(
        "--split",
        default="0.8,0.1,0.1",
        help="Train/valid/test ratios (sum to 1.0)",
    )
    parser.add_argument(
        "--prepare-only",
        action="store_true",
        help="Only normalize/dedupe/split data. Do not train.",
    )
    parser.add_argument(
        "--train-out",
        default=str(PROJECT_ROOT / "config" / "intent_train.txt"),
        help="Path to write training split",
    )
    parser.add_argument(
        "--valid-out",
        default=str(PROJECT_ROOT / "config" / "intent_valid.txt"),
        help="Path to write validation split",
    )
    parser.add_argument(
        "--test-out",
        default=str(PROJECT_ROOT / "config" / "intent_test.txt"),
        help="Path to write test split",
    )
    parser.add_argument(
        "--stats-out",
        default=str(PROJECT_ROOT / "config" / "intent_split_stats.json"),
        help="Path to write split stats JSON",
    )
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"ERROR: Training data not found: {input_path}")
        return 1

    def _load_lines(path: Path) -> List[str]:
        lines: List[str] = []
        with path.open("r", encoding="utf-8") as f:
            for raw in f:
                raw = normalize_text(raw)
                if not raw or not raw.startswith("__label__"):
                    continue
                lines.append(raw)
        return dedupe_preserve_order(lines)

    print(f"Training data: {input_path}")
    print(f"Output model:  {args.output}")
    print(f"Params: epoch={args.epoch}, lr={args.lr}, wordNgrams={args.word_ngrams}, dim={args.dim}")

    # 统计标签分布
    raw_lines = _load_lines(input_path)
    label_counts: dict[str, int] = {}
    total_lines = 0
    for line in raw_lines:
        label = line.split()[0].replace("__label__", "")
        label_counts[label] = label_counts.get(label, 0) + 1
        total_lines += 1

    print(f"\nTraining samples: {total_lines}")
    print("Label distribution:")
    for label, count in sorted(label_counts.items()):
        print(f"  {label:20s} {count:4d} ({count/total_lines*100:.1f}%)")

    # Split & write
    ratios = tuple(float(x) for x in args.split.split(","))  # type: ignore[assignment]
    train_idx, valid_idx, test_idx = split_indices(len(raw_lines), ratios, args.seed)
    train_out = Path(args.train_out)
    valid_out = Path(args.valid_out)
    test_out = Path(args.test_out)
    write_txt(train_out, [raw_lines[i] for i in train_idx])
    write_txt(valid_out, [raw_lines[i] for i in valid_idx])
    write_txt(test_out, [raw_lines[i] for i in test_idx])

    stats = {
        "total": len(raw_lines),
        "train": len(train_idx),
        "valid": len(valid_idx),
        "test": len(test_idx),
        "label_distribution": label_counts,
        "split": args.split,
        "seed": args.seed,
        "train_out": str(train_out),
        "valid_out": str(valid_out),
        "test_out": str(test_out),
    }
    save_stats(Path(args.stats_out), stats)
    print(f"\nSplit stats saved: {args.stats_out}")

    if args.prepare_only:
        print("\nPrepare-only mode: skipping training.")
        return 0

    try:
        import fasttext
    except ImportError:
        print("ERROR: fasttext not installed. Install with: pip install fasttext")
        print("       This is an optional dependency. The system works without it.")
        return 1

    # 训练（使用训练集）
    model = fasttext.train_supervised(
        input=str(train_out),
        epoch=args.epoch,
        lr=args.lr,
        wordNgrams=args.word_ngrams,
        dim=args.dim,
        loss="softmax",
        verbose=2,
    )

    # 保存
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    model.save_model(str(output_path))
    print(f"\nModel saved: {output_path} ({output_path.stat().st_size / 1024:.1f} KB)")

    # 快速验证（轻量）
    print("\nQuick validation:")
    test_queries = [
        ("AAPL 最新季报分析", "single_stock"),
        ("CoWoS 产能瓶颈对 2026 年的影响", "macro"),
        ("英伟达和 AMD 成本效益对比", "compare"),
        ("最近有什么市场大事", "vague"),
        ("对比 AI 芯片和光模块毛利率走势并结合研报给出结论", "compound"),
        ("英伟达 10-K 公告全文", "doc_parse"),
        ("高盛下调评级", "event"),
    ]
    correct = 0
    for query, expected in test_queries:
        labels, probs = model.predict(query, k=1)
        predicted = labels[0].replace("__label__", "")
        ok = "✓" if predicted == expected else "✗"
        if predicted == expected:
            correct += 1
        print(f"  {ok} [{predicted:15s} {probs[0]:.2f}] expected={expected:15s} | {query[:40]}")
    print(f"\nValidation: {correct}/{len(test_queries)} correct")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
