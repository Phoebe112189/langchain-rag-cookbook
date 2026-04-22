#!/usr/bin/env python3
"""
probe_markdown.py
=================
探针：扫描研报子文件夹，检测 Markdown 质量问题，并将问题文件夹移入复核区。

判定规则：
  1. MD缺失      — 子文件夹内不存在任何 .md 文件
  2. MD空文件    — .md 文件存在但字节数为 0
  3. MD内容过短  — 去除空白后字符数 < MIN_CHARS（默认200）
  4. MD无实质内容 — 去除标题行(#开头)、空行后，正文段落数 < MIN_PARAGRAPHS（默认1）

用法：
  python3 probe_markdown.py            # dry-run，只打印报告
  python3 probe_markdown.py --move     # 实际移动问题文件夹
  python3 probe_markdown.py --min-chars 500   # 自定义内容最短阈值
"""

import os
import sys
import shutil
import argparse
import re
from pathlib import Path
from datetime import datetime

# ─── 配置 ───────────────────────────────────────────────────────────────────
BASE_DIR = Path("/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/研报")
REVIEW_DIR = BASE_DIR / "复核区" / "Markdown" / "复核区"

# 排除不需要扫描的顶层特殊目录
EXCLUDE_DIRS = {
    "复核区",
    ".workbuddy",
    ".git",
    "__pycache__",
}

MIN_CHARS = 200          # 去空白后内容低于此字符数视为"过短"
MIN_PARAGRAPHS = 1       # 正文段落数（非标题、非空行）低于此视为"无实质内容"


# ─── 核心探针逻辑 ────────────────────────────────────────────────────────────
def check_folder(folder: Path, min_chars: int = MIN_CHARS) -> dict:
    """
    检测单个子文件夹，返回结果 dict：
      {
        "path": Path,
        "problem": str | None,   # None 表示正常
        "detail": str,
        "md_files": list[str],
      }
    """
    all_files = list(folder.iterdir()) if folder.is_dir() else []
    md_files = [f for f in all_files if f.suffix.lower() == ".md" and f.is_file()]

    # 规则1：无 MD 文件
    if not md_files:
        return {
            "path": folder,
            "problem": "MD缺失",
            "detail": f"子文件夹内无任何 .md 文件（共 {len(all_files)} 个文件/目录）",
            "md_files": [],
        }

    # 对所有 md 文件逐一检测，取最严重问题
    problems = []
    for md in md_files:
        size = md.stat().st_size

        # 规则2：空文件
        if size == 0:
            problems.append(("MD空文件", md.name, "文件字节数为 0"))
            continue

        # 读取内容
        try:
            text = md.read_text(encoding="utf-8", errors="ignore")
        except Exception as e:
            problems.append(("MD读取失败", md.name, str(e)))
            continue

        stripped = text.strip()

        # 规则3：内容过短
        if len(stripped) < min_chars:
            problems.append((
                "MD内容过短",
                md.name,
                f"去空白后仅 {len(stripped)} 字符（阈值 {min_chars}）",
            ))
            continue

        # 规则4：无实质内容（仅有标题/空行，无正文段落）
        lines = stripped.splitlines()
        body_lines = [
            l for l in lines
            if l.strip()
            and not l.strip().startswith("#")
            and not l.strip().startswith("!")   # 图片引用行
            and not re.match(r"^\s*[\|\-]{2,}", l)  # 表格分隔行
        ]
        # 将连续正文行合并为段落
        paragraphs = []
        current = []
        for l in body_lines:
            if l.strip():
                current.append(l.strip())
            else:
                if current:
                    paragraphs.append(" ".join(current))
                    current = []
        if current:
            paragraphs.append(" ".join(current))

        if len(paragraphs) < MIN_PARAGRAPHS:
            problems.append((
                "MD无实质内容",
                md.name,
                f"正文段落数 {len(paragraphs)}（阈值 {MIN_PARAGRAPHS}）",
            ))

    if not problems:
        return {"path": folder, "problem": None, "detail": "正常", "md_files": [f.name for f in md_files]}

    # 取最严重问题（优先级：空文件 > 读取失败 > 过短 > 无实质）
    priority = {"MD空文件": 0, "MD读取失败": 1, "MD内容过短": 2, "MD无实质内容": 3}
    problems.sort(key=lambda x: priority.get(x[0], 9))
    worst = problems[0]
    return {
        "path": folder,
        "problem": worst[0],
        "detail": f"[{worst[1]}] {worst[2]}",
        "md_files": [f.name for f in md_files],
    }


# ─── 主流程 ──────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="研报 Markdown 探针")
    parser.add_argument("--move", action="store_true", help="将问题文件夹移入复核区（默认 dry-run）")
    parser.add_argument("--min-chars", type=int, default=MIN_CHARS, help=f"内容最短字符阈值（默认 {MIN_CHARS}）")
    args = parser.parse_args()

    print("=" * 70)
    print(f"  研报 Markdown 探针  |  {'🚀 执行移动' if args.move else '🔍 Dry-Run（不移动）'}")
    print(f"  扫描目录: {BASE_DIR}")
    print(f"  复核区:   {REVIEW_DIR}")
    print(f"  内容阈值: {args.min_chars} 字符")
    print("=" * 70)

    # 收集一级子文件夹
    subdirs = sorted([
        d for d in BASE_DIR.iterdir()
        if d.is_dir() and d.name not in EXCLUDE_DIRS
    ])

    total = len(subdirs)
    results = []
    ok_count = 0

    for folder in subdirs:
        result = check_folder(folder, min_chars=args.min_chars)
        results.append(result)
        if result["problem"] is None:
            ok_count += 1

    problem_results = [r for r in results if r["problem"] is not None]

    # ── 报告 ──
    print(f"\n📊 扫描摘要：共 {total} 个子文件夹，正常 {ok_count} 个，问题 {len(problem_results)} 个\n")

    if not problem_results:
        print("✅ 未发现任何问题文件夹！")
        return

    # 按问题类型分组统计
    from collections import Counter
    type_counts = Counter(r["problem"] for r in problem_results)
    print("问题类型分布：")
    for ptype, cnt in sorted(type_counts.items()):
        print(f"  {ptype:15s}  {cnt} 个")

    print("\n" + "-" * 70)
    print(f"{'#':>4}  {'问题类型':15s}  {'文件夹名称（截断）':45s}  详情")
    print("-" * 70)

    for i, r in enumerate(problem_results, 1):
        name = r["path"].name
        name_display = name[:42] + "..." if len(name) > 45 else name
        print(f"{i:>4}  {r['problem']:15s}  {name_display:45s}  {r['detail']}")

    # ── 移动 ──
    if args.move:
        print("\n" + "=" * 70)
        print("  开始移动问题文件夹 → 复核区")
        print("=" * 70)
        REVIEW_DIR.mkdir(parents=True, exist_ok=True)

        moved = 0
        failed = 0
        for r in problem_results:
            src = r["path"]
            dst = REVIEW_DIR / src.name
            # 如果目标已存在，加时间戳后缀避免冲突
            if dst.exists():
                ts = datetime.now().strftime("%Y%m%d%H%M%S")
                dst = REVIEW_DIR / f"{src.name}__{ts}"
            try:
                shutil.move(str(src), str(dst))
                print(f"  ✔ 已移动: {src.name[:60]}")
                moved += 1
            except Exception as e:
                print(f"  ✘ 失败: {src.name[:60]} | {e}")
                failed += 1

        print(f"\n  完成：已移动 {moved} 个，失败 {failed} 个")
    else:
        print(f"\n⚠️  Dry-Run 模式，未实际移动任何文件夹。")
        print("    如确认无误，请加 --move 参数重新执行。")

    # ── 输出报告文件 ──
    report_path = BASE_DIR / f"probe_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(f"研报 Markdown 探针报告\n")
        f.write(f"扫描时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"模式: {'执行移动' if args.move else 'Dry-Run'}\n")
        f.write(f"扫描目录: {BASE_DIR}\n")
        f.write(f"总计: {total} 个，正常: {ok_count} 个，问题: {len(problem_results)} 个\n\n")
        f.write(f"问题类型分布:\n")
        for ptype, cnt in sorted(type_counts.items()):
            f.write(f"  {ptype}: {cnt}\n")
        f.write("\n详情:\n")
        f.write(f"{'#':>4}  {'问题类型':15s}  文件夹名称\n")
        f.write("-" * 120 + "\n")
        for i, r in enumerate(problem_results, 1):
            f.write(f"{i:>4}  {r['problem']:15s}  {r['path'].name}\n")
            f.write(f"         详情: {r['detail']}\n\n")

    print(f"\n📄 报告已保存至: {report_path}")


if __name__ == "__main__":
    main()
