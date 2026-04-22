#!/usr/bin/env python3
"""
研报文件夹分流 Agent - Dry Run
根据文件夹名称进行自动分类，仅移动"高度确信"的文件夹。
原则：有任何不确定的，一律不做处理。
"""

import os
import re
import json
from datetime import datetime

BASE_DIR = "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/研报"

# 目标分类文件夹
TARGETS = {
    "美股个股": os.path.join(BASE_DIR, "美股个股"),
    "日韩股": os.path.join(BASE_DIR, "日韩股"),
    "台股": os.path.join(BASE_DIR, "台股"),
    "交易台": os.path.join(BASE_DIR, "交易台"),
    "AH股": os.path.join(BASE_DIR, "AH股"),
}

# 需要排除的目标文件夹本身（不参与分流）
EXCLUDE_FOLDERS = set(TARGETS.keys()) | {"复核区", ".workbuddy"}

# =============================================================================
# 分类规则：仅凭文件夹名字可高度确信
# =============================================================================

def classify(folder_name: str) -> str | None:
    """返回分类目标 key，或 None 表示不确定/不处理"""
    name = folder_name.strip()
    name_lower = name.lower()

    # ---- 交易台策略 ----
    # TMTB 系列交易台报告（日终/早间/盘前综述）
    if re.search(r'TMTB\s*(EOD|日终|早间|早盘)', name):
        return "交易台"
    if re.search(r'TMT\s*(交易台|盘前)', name):
        return "交易台"
    # Flow Show / Hartnett 系列交易台报告
    if re.search(r'(Flow\s*show|Hartnett)', name_lower):
        return "交易台"
    # "本周交易台"
    if name == "本周交易台":
        return "交易台"
    # "情绪回归 （交易台）"
    if "交易台" in name:
        return "交易台"
    # 外资交易台系列
    if re.search(r'外资交易台', name):
        return "交易台"
    # "美银：The Flow Show" 系列
    if re.search(r'美银：The Flow Show', name):
        return "交易台"
    # "解读 Hartnett flow show"
    if "hartnett flow show" in name_lower:
        return "交易台"

    # ---- 日韩股（仅高度确信的个股/市场报告）----
    # SK海力士（韩国）
    if re.search(r'SK\s*海力士', name):
        return "日韩股"
    # 三星电子/三星代工（韩国）
    if re.search(r'^三星', name):
        return "日韩股"
    # South Korea 专题（高盛韩国航空防务等）
    if re.search(r'South\s*Korea\s*(Aerospace|Technology|Equity|Defense)', name):
        return "日韩股"

    # ---- 台股（仅高度确信的个股/市场报告）----
    # "台湾科技" 开头的行业报告
    if re.search(r'^台湾科技', name):
        return "台股"

    # ---- 美股个股（明确指向单个美股上市公司的报告）----
    # 博通 Broadcom / AVGO
    if re.search(r'^博通', name):
        return "美股个股"
    # 甲骨文 Oracle / ORCL
    if re.search(r'^甲骨文', name):
        return "美股个股"
    # 特斯拉 Tesla
    if re.search(r'^特斯拉', name):
        return "美股个股"
    # 奈飞 Netflix
    if re.search(r'^奈飞', name):
        return "美股个股"
    # 微软 Microsoft
    if re.search(r'^微软', name):
        return "美股个股"
    # 康宁 Corning
    if re.search(r'^康宁', name):
        return "美股个股"
    # Palantir
    if re.search(r'^Palantir', name):
        return "美股个股"
    # MRVL (Marvell)
    if re.search(r'^MRVL', name):
        return "美股个股"
    # NVIDIA / NVDA
    if re.search(r'^(NVDA|NVIDIA)\b', name):
        return "美股个股"
    # AMD
    if re.search(r'^AMD\b', name):
        return "美股个股"
    # OpenAI（美国公司）
    if re.search(r'^OpenAI', name):
        return "美股个股"
    # Anthropic（美国公司）
    if re.search(r'^Anthropic', name):
        return "美股个股"
    # xAI（美国公司）
    if re.search(r'^xAI', name):
        return "美股个股"

    # ---- AH股 / A股 / H股 / 中国相关 ----
    # A股/H股明确个股（以股票名/代码开头）
    # 赣锋锂业
    if re.search(r'^赣锋锂业', name):
        return "AH股"
    # 宁德时代
    if re.search(r'^宁德时代', name):
        return "AH股"
    # 阿里巴巴
    if re.search(r'^阿里巴巴', name):
        return "AH股"
    # 哔哩哔哩
    if re.search(r'^哔哩哔哩', name):
        return "AH股"
    # 华虹半导体
    if re.search(r'^华虹半导体', name):
        return "AH股"
    # 阳光电源
    if re.search(r'^阳光电源', name):
        return "AH股"
    # 地平线机器人
    if re.search(r'^地平线机器人', name):
        return "AH股"
    # 潍柴动力
    if re.search(r'^潍柴动力', name):
        return "AH股"
    # "中国XXX" 开头的报告（明确关于中国）
    if re.search(r'^中国', name):
        return "AH股"
    # A股券商研报格式（日期_券商_股票名(代码)）
    if re.search(r'^\d{4}-\d{2}-\d{2}_\S+_(赣锋锂业|宁德时代|哔哩哔哩|华虹半导体|阳光电源|阿里巴巴)', name):
        return "AH股"
    # "投资者 - 中国" / "投资者：全国两会"
    if re.search(r'^投资者\s*[：:]\s*(全国两会|中国)', name):
        return "AH股"
    # 工作报告解读
    if name == "工作报告解读":
        return "AH股"
    # 材料板块 - 明确带 "China Materials"
    if re.search(r'China Materials', name):
        return "AH股"
    # 港股市场
    if re.search(r'^香港市场', name):
        return "AH股"
    # "每周资金流向：流向中国"
    if re.search(r'流向中国', name):
        return "AH股"
    # MiniMax（港股上市 AI 公司）
    if re.search(r'^MiniMax', name):
        return "AH股"
    # 彭博社中国相关
    if re.search(r'^彭博社：.*中国', name):
        return "AH股"
    # 专题研究（ABS 盘点等中国金融市场专题）
    if re.search(r'^专题研究', name):
        return "AH股"
    # 中金公司
    if re.search(r'^中金公司', name):
        return "AH股"
    # 汇丰中国
    if re.search(r'^汇丰：中国', name):
        return "AH股"
    # 大摩闭门会：中国相关（邢自强/Laura Wang 等）
    if re.search(r'^大摩闭门会[：:].*中国', name):
        return "AH股"
    if re.search(r'^大摩闭门会：邢自强', name):
        return "AH股"
    # 高盛闭门会：亚洲首席策略师（中国主题）
    if re.search(r'高盛闭门会-亚洲首席策略师', name):
        return "AH股"
    # "亚洲：AI 驱动下评估液化天然气风险" - 不确信，不动
    # "从日台视角" - 涉及日台但不专属于某一市场，不动

    return None


def main():
    # 获取所有一级文件夹
    all_folders = []
    for entry in sorted(os.listdir(BASE_DIR)):
        full_path = os.path.join(BASE_DIR, entry)
        if os.path.isdir(full_path) and entry not in EXCLUDE_FOLDERS:
            all_folders.append(entry)

    # 分类
    results = {k: [] for k in TARGETS}
    skipped = []

    for folder in all_folders:
        cat = classify(folder)
        if cat:
            results[cat].append(folder)
        else:
            skipped.append(folder)

    # 输出统计
    print(f"总文件夹数: {len(all_folders)}")
    print(f"排除文件夹: {len(EXCLUDE_FOLDERS)}")
    print()
    total_moved = 0
    for cat, folders in results.items():
        print(f"  [{cat}]: {len(folders)} 个")
        total_moved += len(folders)
    print(f"\n  合计移动: {total_moved}")
    print(f"  不处理: {len(skipped)}")
    print()

    # 输出详细列表
    for cat, folders in results.items():
        if not folders:
            continue
        print(f"\n{'='*60}")
        print(f"  → {cat} ({len(folders)} 个)")
        print(f"{'='*60}")
        for f in folders:
            print(f"  {f}")

    # 保存 JSON 结果
    report = {
        "timestamp": datetime.now().isoformat(),
        "total_folders": len(all_folders),
        "exclude_folders": list(EXCLUDE_FOLDERS),
        "classification": {k: v for k, v in results.items()},
        "skipped_count": len(skipped),
    }
    report_path = os.path.join(BASE_DIR, "classify_report.json")
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"\n分类报告已保存: {report_path}")

    return results


if __name__ == "__main__":
    main()
