#!/usr/bin/env python3
"""
微信研报元数据注入脚本 v2

将微信导出 Excel 中的元数据（时间、链接、摘要）注入到对应 Markdown 文件中：
- 自动 xlsx -> csv 转换并构建标题索引
- 标准化 MD 文件名与 CSV 匹配后重命名为 YYYYMMDD_原标题.md
- 注入/更新 YAML Front-matter（update 模式保留原有字段）
- 重名冲突的 MD 移入 trash_bin 并记录到 failed_scrapes.md
- 未匹配的 MD 记录到 unmatched_metadata.md

依赖: pandas, openpyxl, PyYAML
"""

import os
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    import pandas as pd
    import yaml
except ImportError as e:
    print("依赖缺失，请安装: pip install pandas openpyxl PyYAML")
    sys.exit(1)

# ---------------------------------------------------------------------------
# 配置
# ---------------------------------------------------------------------------

ROOT_DIR = Path("/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md")
MAINTENANCE_DIR = ROOT_DIR / "维护清单"
TRASH_BIN = MAINTENANCE_DIR / "trash_bin"
FAILED_SCRAPES_MD = MAINTENANCE_DIR / "failed_scrapes.md"
UNMATCHED_METADATA_MD = MAINTENANCE_DIR / "unmatched_metadata.md"

# Excel/CSV 列名（支持多种写法，脚本会做首列匹配）
COL_TITLE = "标题"
COL_PUBLISHED = "发布时间"
COL_LINK = "链接"
COL_DIGEST = "摘要"

# 排除的目录名（不视为作者文件夹）
EXCLUDE_DIRS = {"维护清单", "trash_bin", ".git", "__pycache__"}


def ensure_dirs() -> None:
    """确保维护目录与 trash_bin 存在。"""
    MAINTENANCE_DIR.mkdir(parents=True, exist_ok=True)
    TRASH_BIN.mkdir(parents=True, exist_ok=True)


def normalize_title(s: str) -> str:
    """
    标题标准化：去除特殊字符与空格，仅保留字母、数字和中文，并转小写。
    用作匹配 Key。
    """
    if not s or not isinstance(s, str):
        return ""
    # 保留字母、数字、中文（\w 在 Python3 含 Unicode 字母/数字，含中文）
    t = re.sub(r"[^\w]", "", s)
    return t.lower()


def sanitize_filename(name: str) -> str:
    """去除文件名非法字符（Windows / \\ : * ? \" < > |）。"""
    return re.sub(r'[\\/:*?"<>|]', "_", name).strip() or "untitled"


def parse_published_to_yyyymmdd(value: Any) -> str:
    """从 发布时间 解析出 YYYYMMDD 字符串。"""
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return ""
    if isinstance(value, str):
        value = value.strip()
        if not value:
            return ""
        try:
            # 常见格式: "2024-01-01 17:17:43" 或 "2024-01-01"
            for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d", "%Y/%m/%d %H:%M:%S", "%Y/%m/%d"):
                try:
                    dt = datetime.strptime(value[:19], fmt)
                    return dt.strftime("%Y%m%d")
                except ValueError:
                    continue
        except Exception:
            pass
        return ""
    if hasattr(value, "strftime"):
        return value.strftime("%Y%m%d")
    return ""


def parse_published_to_datetime_str(value: Any) -> str:
    """将 发布时间 转为 Front-matter 用的字符串 'YYYY-MM-DD HH:MM:SS'。"""
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return ""
    if isinstance(value, str):
        value = value.strip()
        if not value:
            return ""
        try:
            for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d", "%Y/%m/%d %H:%M:%S", "%Y/%m/%d"):
                try:
                    dt = datetime.strptime(value[:19], fmt)
                    return dt.strftime("%Y-%m-%d %H:%M:%S")
                except ValueError:
                    continue
        except Exception:
            pass
        return value[:19] if len(value) >= 19 else value
    if hasattr(value, "strftime"):
        return value.strftime("%Y-%m-%d %H:%M:%S")
    return str(value)[:19]


def find_csv_or_convert_xlsx(root: Path, author_name: str) -> Optional[Path]:
    """
    在 root 下寻找 {author_name}.xlsx；若存在则转存为 .csv 并返回 csv 路径。
    若已有同名 .csv 且比 xlsx 新，则直接返回 csv 路径。
    """
    xlsx_path = root / f"{author_name}.xlsx"
    csv_path = root / f"{author_name}.csv"
    if not xlsx_path.exists():
        if csv_path.exists():
            return csv_path
        return None
    try:
        if csv_path.exists() and csv_path.stat().st_mtime >= xlsx_path.stat().st_mtime:
            return csv_path
        df = pd.read_excel(xlsx_path, engine="openpyxl")
        df.to_csv(csv_path, index=False, encoding="utf-8-sig")
        return csv_path
    except Exception as e:
        print(f"  [WARN] xlsx 转 csv 失败 {xlsx_path}: {e}")
        return None


def infer_column(df: pd.DataFrame, candidates: List[str]) -> Optional[str]:
    """在 DataFrame 列名中查找首个匹配的候选（忽略首尾空格）。"""
    cols_lower = {c.strip().lower(): c for c in df.columns if isinstance(c, str)}
    for c in candidates:
        if c.strip().lower() in cols_lower:
            return cols_lower[c.strip().lower()]
    return None


def build_index(csv_path: Path) -> Tuple[Dict[str, Dict], Optional[str]]:
    """
    读取 CSV，构建 标准化标题 -> 行信息 的索引。
    行信息包含: title, published_at, link, digest（以及原始标题用于重命名）。
    返回 (index_dict, error_message)。若列缺失则返回 ({}, "缺失列说明")。
    """
    try:
        df = pd.read_csv(csv_path, encoding="utf-8-sig")
    except Exception as e:
        return {}, f"读取 CSV 失败: {e}"
    title_col = infer_column(df, [COL_TITLE, "title", "标题"])
    pub_col = infer_column(df, [COL_PUBLISHED, "发布时间", "published_at", "时间"])
    link_col = infer_column(df, [COL_LINK, "链接", "source_url", "url"])
    digest_col = infer_column(df, [COL_DIGEST, "摘要", "digest"])
    if not title_col:
        return {}, "CSV 中未找到「标题」列"
    index: Dict[str, Dict] = {}
    for _, row in df.iterrows():
        title_val = row.get(title_col)
        if title_val is None or (isinstance(title_val, float) and pd.isna(title_val)):
            continue
        title_str = str(title_val).strip()
        if not title_str:
            continue
        key = normalize_title(title_str)
        if not key:
            continue
        index[key] = {
            "title": title_str,
            "published_at": parse_published_to_datetime_str(row.get(pub_col)) if pub_col else "",
            "published_yyyymmdd": parse_published_to_yyyymmdd(row.get(pub_col)) if pub_col else "",
            "link": str(row.get(link_col, "")).strip() if link_col else "",
            "digest": str(row.get(digest_col, "")).strip() if digest_col else "",
        }
    return index, None


def collect_md_by_normalized_key(author_dir: Path) -> Tuple[Dict[str, List[Path]], List[Path]]:
    """
    递归收集 author_dir 下所有 .md 文件，按标准化文件名（不含扩展名）分组。
    返回 (normalized_key -> [path1, path2, ...], 所有 md 路径列表)。
    """
    key_to_paths: Dict[str, List[Path]] = {}
    all_mds: List[Path] = []
    for md_path in author_dir.rglob("*.md"):
        if not md_path.is_file():
            continue
        all_mds.append(md_path)
        stem = md_path.stem
        key = normalize_title(stem)
        if key not in key_to_paths:
            key_to_paths[key] = []
        key_to_paths[key].append(md_path)
    return key_to_paths, all_mds


def move_to_trash_bin(paths: List[Path], author_name: str) -> None:
    """将多个文件移入 trash_bin（同名时加序号避免覆盖）。"""
    for i, p in enumerate(paths):
        if not p.exists():
            continue
        name = p.name
        dest = TRASH_BIN / name
        if dest.exists():
            dest = TRASH_BIN / f"{p.stem}_{i}{p.suffix}"
        try:
            shutil.move(str(p), str(dest))
        except Exception as e:
            print(f"  [WARN] 移动至 trash 失败 {p}: {e}")


def append_failed_scrapes(entries: List[Tuple[str, str]]) -> None:
    """在 维护清单/failed_scrapes.md 追加记录（表格式）。"""
    ensure_dirs()
    need_header = not FAILED_SCRAPES_MD.exists()
    with open(FAILED_SCRAPES_MD, "a", encoding="utf-8") as f:
        if need_header:
            f.write("# 失败抓取记录\n\n")
            f.write("| 时间 | 文件名 | 原因 |\n")
            f.write("|------|--------|------|\n")
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        for filename, reason in entries:
            f.write(f"| {now} | {filename} | {reason} |\n")


def append_unmatched(entries: List[str]) -> None:
    """在 维护清单/unmatched_metadata.md 追加未匹配文件名。"""
    ensure_dirs()
    need_header = not UNMATCHED_METADATA_MD.exists()
    with open(UNMATCHED_METADATA_MD, "a", encoding="utf-8") as f:
        if need_header:
            f.write("# 未匹配元数据记录\n\n")
            f.write("以下 MD 文件在对应作者的 Excel/CSV 中未找到元数据。\n\n")
            f.write("| 时间 | 文件路径 |\n")
            f.write("|------|----------|\n")
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        for path_str in entries:
            f.write(f"| {now} | {path_str} |\n")


def read_front_matter(content: str) -> Tuple[Dict[str, Any], str]:
    """
    解析 MD 内容，若顶部有 YAML front-matter 则返回 (dict, body)；否则返回 ({}, content)。
    """
    if not content.strip().startswith("---"):
        return {}, content
    parts = content.split("---", 2)
    if len(parts) < 3:
        return {}, content
    try:
        fm = yaml.safe_load(parts[1])
        return (fm if isinstance(fm, dict) else {}), parts[2].lstrip("\n")
    except Exception:
        return {}, content


def write_front_matter(fm: Dict[str, Any], body: str) -> str:
    """将 front-matter 与 body 拼成完整 MD 内容。"""
    yaml_str = yaml.dump(fm, allow_unicode=True, default_flow_style=False, sort_keys=False)
    return "---\n" + yaml_str.strip() + "\n---\n\n" + body


def inject_metadata(md_path: Path, meta: Dict, author_name: str) -> bool:
    """
    读取 MD，合并 meta 到已有 front-matter（update 模式），写回文件。
    meta 应包含 published_at, source_url, digest, author 等。
    """
    try:
        raw = md_path.read_text(encoding="utf-8")
    except Exception as e:
        print(f"  [WARN] 读取失败 {md_path}: {e}")
        return False
    existing_fm, body = read_front_matter(raw)
    merged = {**existing_fm, **meta}
    try:
        new_content = write_front_matter(merged, body)
        md_path.write_text(new_content, encoding="utf-8")
    except Exception as e:
        print(f"  [WARN] 写入失败 {md_path}: {e}")
        return False
    return True


def run_pipeline(dry_run: bool = False) -> Dict[str, int]:
    """
    执行完整流水线。若 dry_run 为 True 则只打印将要执行的操作，不写文件。
    返回统计: success, conflict, converted, unmatched, error.
    """
    ensure_dirs()
    stats = {"success": 0, "conflict": 0, "converted": 0, "unmatched": 0, "error": 0}

    if not ROOT_DIR.exists():
        print(f"[ERROR] 根目录不存在: {ROOT_DIR}")
        stats["error"] += 1
        return stats

    # 作者目录：(author_name, author_dir Path)，仅包含有同名 xlsx 的目录
    # 1) 根目录下 同名.xlsx 与 同名/ 配对
    # 2) 若根下仅有一非排除目录（如 微信），则再配对 微信/XXX/ 与 XXX.xlsx
    xlsx_stems = {p.stem for p in ROOT_DIR.glob("*.xlsx")}
    author_pairs: List[Tuple[str, Path]] = []
    for d in ROOT_DIR.iterdir():
        if not d.is_dir() or d.name in EXCLUDE_DIRS:
            continue
        if d.name in xlsx_stems:
            author_pairs.append((d.name, d))
    if len([d for d in ROOT_DIR.iterdir() if d.is_dir() and d.name not in EXCLUDE_DIRS]) == 1:
        only_dir = next(d for d in ROOT_DIR.iterdir() if d.is_dir() and d.name not in EXCLUDE_DIRS)
        for sub in only_dir.iterdir():
            if sub.is_dir() and sub.name not in EXCLUDE_DIRS and sub.name in xlsx_stems:
                author_pairs.append((sub.name, sub))

    for author_name, author_dir in author_pairs:
        csv_path = find_csv_or_convert_xlsx(ROOT_DIR, author_name)
        if csv_path is None:
            continue
        index, err = build_index(csv_path)
        if err:
            print(f"  [WARN] {author_name} 索引构建失败: {err}")
            stats["error"] += 1
            continue

        key_to_paths, _ = collect_md_by_normalized_key(author_dir)

        # 1) 重名冲突：同一作者下多个 MD 标准化后 key 相同
        for key, paths in key_to_paths.items():
            if len(paths) <= 1:
                continue
            stats["conflict"] += len(paths)
            names = [p.name for p in paths]
            if not dry_run:
                move_to_trash_bin(paths, author_name)
                append_failed_scrapes([(", ".join(names), "重名冲突")])
            else:
                print(f"  [DRY] 重名冲突 -> trash: {names}")
            # 从索引中移除这些路径，后续不再处理
            key_to_paths[key] = []

        # 2) 匹配、重命名、注入
        for key, paths in key_to_paths.items():
            if not paths:
                continue
            md_path = paths[0]
            row = index.get(key)
            if row is None:
                stats["unmatched"] += 1
                rel = md_path.relative_to(ROOT_DIR)
                if not dry_run:
                    append_unmatched([str(rel)])
                else:
                    print(f"  [DRY] 未匹配: {rel}")
                continue

            date_str = row.get("published_yyyymmdd") or "00000000"
            original_title = row.get("title", md_path.stem)
            safe_title = sanitize_filename(original_title)
            new_name = f"{date_str}_{safe_title}.md"
            new_path = md_path.parent / new_name

            meta = {
                "published_at": row.get("published_at") or "",
                "source_url": row.get("link") or "",
                "digest": row.get("digest") or "",
                "author": author_name,
            }

            if not dry_run:
                target_path = md_path
                if new_path != md_path:
                    if new_path.exists() and new_path.resolve() != md_path.resolve():
                        stats["error"] += 1
                        continue
                    try:
                        md_path.rename(new_path)
                        target_path = new_path
                        stats["converted"] += 1
                    except Exception as e:
                        print(f"  [WARN] 重命名失败 {md_path}: {e}")
                        stats["error"] += 1
                        continue
                if inject_metadata(target_path, meta, author_name):
                    stats["success"] += 1
                else:
                    stats["error"] += 1
            else:
                print(f"  [DRY] 重命名 -> {new_name} 并注入 YAML")
                stats["success"] += 1
                stats["converted"] += 1

    return stats


def main() -> None:
    import argparse
    parser = argparse.ArgumentParser(description="微信研报元数据注入 v2")
    parser.add_argument("--dry-run", action="store_true", help="仅打印将要执行的操作，不写文件")
    args = parser.parse_args()

    print("根目录:", ROOT_DIR)
    print("维护目录:", MAINTENANCE_DIR)
    print("trash_bin:", TRASH_BIN)
    if args.dry_run:
        print("--- DRY RUN ---")

    stats = run_pipeline(dry_run=args.dry_run)

    print("\n========== 统计摘要 ==========")
    print(f"  成功注入: {stats['success']}")
    print(f"  重名冲突(移入 trash): {stats['conflict']}")
    print(f"  文件名转换(重命名)数: {stats['converted']}")
    print(f"  未匹配元数据: {stats['unmatched']}")
    print(f"  错误数: {stats['error']}")


if __name__ == "__main__":
    main()
