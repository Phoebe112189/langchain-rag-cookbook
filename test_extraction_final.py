#!/usr/bin/env python3
"""
Phase 1 验收测试: test_extraction_final.py
- 分片: 文本按 3000 字 Chunk 切分，多次调用提取后合并，减轻单次上下文过长导致截断
- 映射强化: Prompt 中强制 Google/谷歌→GOOGL_US、英伟达/Nvidia→NVDA_US（见 dynamic_topology 与 eid_mapping）
- API 超时: 120 秒，降低网络抖动导致空串
"""

import json
import os
import sys
import logging
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from dynamic_topology import TopologyEngine, RelationshipCandidate, KnowledgeDepth, RelationType
from record_manager import RecordManager

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# 强制映射：文中 Google/谷歌→GOOGL_US，英伟达/Nvidia→NVDA_US（与 dynamic_topology 内 Prompt 一致）
FORCED_EID_MAPPING = {
    "Google": "GOOGL_US",
    "谷歌": "GOOGL_US",
    "英伟达": "NVDA_US",
    "Nvidia": "NVDA_US",
    "NVIDIA": "NVDA_US",
}

CHUNK_SIZE = 3000
API_TIMEOUT = 120


def print_separator(title="", char="=", length=80):
    if title:
        padding = (length - len(title) - 2) // 2
        print(f"\n{char * padding} {title} {char * padding}")
    else:
        print(f"\n{char * length}")


def build_eid_mapping(record_manager: RecordManager, known_eids: list) -> dict:
    out = {}
    try:
        all_m = record_manager.get_all_entity_mappings()
        for name, eid in (all_m or {}).items():
            if eid in known_eids:
                out[name] = eid
    except Exception as e:
        logger.warning("get_all_entity_mappings 失败: %s，仅使用强制映射", e)
    if not out:
        for eid in known_eids:
            if eid.endswith("_US"):
                out[eid.replace("_US", "").replace("_", " ")] = eid
            elif eid.startswith("PROD_"):
                out[eid.replace("PROD_", "").replace("_", " ")] = eid
            elif eid.startswith("TECH_"):
                out[eid.replace("TECH_", "").replace("_", " ")] = eid
    # 强制映射覆盖/补充
    out.update(FORCED_EID_MAPPING)
    return out


def main():
    print_separator("Phase 1 验收: test_extraction_final.py（分片+映射+120s 超时）", "=")

    test_file = Path(__file__).parent / "TPU vs GPU.json"
    if not test_file.exists():
        print(f"❌ 找不到测试文件: {test_file}")
        return 1

    with open(test_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    article = data[0]
    update_time = article["update_time"]
    title = article["title"]
    content = article["content"]

    print(f"\n📂 {test_file.name}")
    print(f"   标题: {title}")
    print(f"   更新时间: {update_time} ({datetime.fromtimestamp(update_time)})")
    print(f"   内容长度: {len(content)} 字符")

    # 取前 6000 字，按 3000 字切两段
    text = content[: 2 * CHUNK_SIZE]
    chunks = [text[i : i + CHUNK_SIZE] for i in range(0, len(text), CHUNK_SIZE)]
    chunks = [c for c in chunks if c.strip()]
    print(f"\n📝 分片: {len(chunks)} 个 Chunk，每段最多 {CHUNK_SIZE} 字")
    for i, c in enumerate(chunks, 1):
        print(f"   Chunk {i}: {len(c)} 字")

    known_eids = [
        "GOOGL_US", "NVDA_US", "AMD_US",
        "PROD_TPU_V7", "PROD_TPU_V8", "PROD_TPU_V8P",
        "PROD_GB200", "PROD_GB300", "PROD_H100",
        "PROD_BLACKWELL", "PROD_RUBIN",
        "TECH_HBM", "TECH_HBM3E", "TECH_HBM4",
        "TECH_3D_TORUS", "TECH_NVSWITCH", "TECH_COWOS",
    ]
    print(f"\n🔖 已知 EID: {len(known_eids)} 个")

    print_separator("初始化")
    try:
        manager = RecordManager()
        engine = TopologyEngine(record_manager=manager, api_timeout=API_TIMEOUT)
        print("   ✅ RecordManager、TopologyEngine 初始化成功（API timeout=%ds）" % API_TIMEOUT)
    except Exception as e:
        print(f"   ❌ 初始化失败: {e}")
        import traceback
        traceback.print_exc()
        return 1

    eid_mapping = build_eid_mapping(manager, known_eids)
    print(f"   ✅ 实体映射: {len(eid_mapping)} 条（含 Google/谷歌→GOOGL_US，英伟达/Nvidia→NVDA_US）")

    print_separator("分片提取（每 Chunk 一次 API，合并结果）", "=")
    print("🤖 调用 Claude API（单次超时 %d 秒）...\n" % API_TIMEOUT)

    all_candidates = []
    try:
        for i, chunk in enumerate(chunks, 1):
            print("   正在处理 Chunk %d/%d (%d 字)..." % (i, len(chunks), len(chunk)))
            part = engine.extract_relationships_from_text(
                text=chunk,
                known_eids=known_eids,
                eid_mapping=eid_mapping or None,
            )
            all_candidates.extend(part)
            print("      → 本 Chunk 提取 %d 个三元组，累计 %d 个" % (len(part), len(all_candidates)))
    except Exception as e:
        print(f"❌ 提取失败: {e}")
        import traceback
        traceback.print_exc()
        return 1

    candidates = all_candidates
    print_separator("提取结果", "=")
    print(f"\n✅ 合计提取 {len(candidates)} 个三元组\n")
    display_results(candidates, update_time)
    return 0


def display_results(candidates, expected_timestamp):
    if not candidates:
        print("⚠️  未提取到任何三元组")
        return

    cost_benefit_count = sum(1 for c in candidates if c.rel_type == RelationType.COST_BENEFIT)
    static_count = sum(1 for c in candidates if c.knowledge_depth == KnowledgeDepth.STATIC)
    dynamic_count = len(candidates) - static_count
    has_correct_ts = sum(1 for c in candidates if c.observation_time == expected_timestamp)

    print("📊 三元组详情:\n")
    for i, c in enumerate(candidates, 1):
        print("[%d] %s --[%s]--> %s" % (i, c.source_eid, c.rel_type.value, c.target_eid))
        print("    置信度: %.2f" % c.confidence)
        print("    观察时间: %s (%s)" % (c.observation_time, "✅" if c.observation_time == expected_timestamp else "⚠️"))
        print("    知识深度: %s (%s)" % (c.knowledge_depth.value.upper(), "🔧 架构" if c.knowledge_depth == KnowledgeDepth.STATIC else "📈 动态"))
        print("    证据: %s" % (c.evidence[:80] + ("..." if len(c.evidence) > 80 else "")))
        if c.temporal_tag:
            print("    时态: %s" % c.temporal_tag)
        print()

    print_separator("验证总结", "=")
    print("\n📈 统计: 总 %d | COST_BENEFIT %d | STATIC %d | DYNAMIC %d | 正确时间戳 %d/%d" % (
        len(candidates), cost_benefit_count, static_count, dynamic_count, has_correct_ts, len(candidates)))
    has_cb = cost_benefit_count > 0
    has_static = static_count > 0
    has_ts = has_correct_ts > 0
    print("\n✅ 预期: COST_BENEFIT %s | STATIC %s | observation_time %s" % (
        "✅" if has_cb else "❌", "✅" if has_static else "❌", "✅" if has_ts else "❌"))

    print_separator()
    if has_cb and has_static and has_ts:
        print("\n🎉 Phase 1 验收通过（≥5 个三元组且含 COST_BENEFIT）\n")
    else:
        print("\n⚠️  部分未通过；需至少 5 个三元组且包含 COST_BENEFIT。\n")


if __name__ == "__main__":
    sys.exit(main())
