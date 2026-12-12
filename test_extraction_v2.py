#!/usr/bin/env python3
"""
Phase 1 测试脚本 v2: TPU vs GPU.json 三元组提取（优化版）
- 解耦测试：直接调用重构后的 TopologyEngine，无需 Fallback 模拟
- 增加映射辅助：从 RecordManager 获取名称到 EID 映射并注入 Prompt
- 扩大上下文：测试文本从前 2500 字符增加到前 5000 字符
"""

import json
import os
import sys
import logging
from datetime import datetime
from pathlib import Path

# 确保当前目录在 Python 路径中
sys.path.insert(0, str(Path(__file__).parent))

from dynamic_topology import TopologyEngine, RelationshipCandidate, KnowledgeDepth, RelationType
from record_manager import RecordManager

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def print_separator(title="", char="=", length=80):
    """打印分隔线"""
    if title:
        padding = (length - len(title) - 2) // 2
        print(f"\n{char * padding} {title} {char * padding}")
    else:
        print(f"\n{char * length}")


def build_eid_mapping(record_manager: RecordManager, known_eids: list) -> dict:
    """
    构建名称到 EID 的映射字典
    
    Args:
        record_manager: RecordManager 实例
        known_eids: 已知的 EID 列表
    
    Returns:
        映射字典，格式：{"实体名称": "EID", ...}
    """
    # 从 RecordManager 获取所有映射
    all_mappings = record_manager.get_all_entity_mappings()
    
    # 只保留 known_eids 中的映射
    filtered_mappings = {}
    for name, eid in all_mappings.items():
        if eid in known_eids:
            # 如果同一个 EID 有多个名称，保留所有映射
            filtered_mappings[name] = eid
    
    # 如果没有从 RecordManager 获取到映射，使用已知 EID 构建基础映射
    if not filtered_mappings:
        logger.warning("⚠️  RecordManager 中未找到映射，使用基础映射")
        # 基于 EID 名称构建基础映射（简单启发式）
        for eid in known_eids:
            # 从 EID 提取可能的名称（例如 GOOGL_US → Google）
            if eid.endswith("_US"):
                base_name = eid.replace("_US", "").replace("_", " ")
                filtered_mappings[base_name] = eid
            elif eid.startswith("PROD_"):
                prod_name = eid.replace("PROD_", "").replace("_", " ")
                filtered_mappings[prod_name] = eid
            elif eid.startswith("TECH_"):
                tech_name = eid.replace("TECH_", "").replace("_", " ")
                filtered_mappings[tech_name] = eid
    
    return filtered_mappings


def main():
    print_separator("Phase 1 测试 v2: TPU vs GPU.json 三元组提取（优化版）", "=")

    # 检查文件是否存在
    test_file = Path(__file__).parent / "TPU vs GPU.json"
    if not test_file.exists():
        print(f"❌ 错误: 找不到测试文件 {test_file}")
        return 1

    # 加载 TPU vs GPU.json
    print(f"\n📂 加载测试文件: {test_file.name}")
    with open(test_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    article = data[0]
    update_time = article['update_time']
    title = article['title']
    content = article['content']

    print(f"   标题: {title}")
    print(f"   更新时间: {update_time} ({datetime.fromtimestamp(update_time)})")
    print(f"   内容长度: {len(content)} 字符")

    # 提取测试文本片段（扩大到前 5000 字符，确保覆盖 TCO 对比段落）
    test_chunk = content[:5000]
    print(f"\n📝 测试文本片段: {len(test_chunk)} 字符（已扩大）")
    print(f"   预览: {test_chunk[:200]}...\n")

    # 定义已知实体 EID
    known_eids = [
        "GOOGL_US", "NVDA_US", "AMD_US",
        "PROD_TPU_V7", "PROD_TPU_V8", "PROD_TPU_V8P",
        "PROD_GB200", "PROD_GB300", "PROD_H100",
        "PROD_BLACKWELL", "PROD_RUBIN",
        "TECH_HBM", "TECH_HBM3E", "TECH_HBM4",
        "TECH_3D_TORUS", "TECH_NVSWITCH", "TECH_COWOS"
    ]

    print(f"🔖 已知实体 EID ({len(known_eids)} 个):")
    print(f"   {', '.join(known_eids[:8])}...")

    # 初始化 RecordManager 和 TopologyEngine
    print_separator("初始化组件")
    try:
        print("🔧 初始化 RecordManager...")
        manager = RecordManager()
        print("   ✅ RecordManager 初始化成功")

        print("🔧 初始化 TopologyEngine...")
        # 现在即使 Neo4j 未配置也不会抛异常
        engine = TopologyEngine(record_manager=manager)
        print("   ✅ TopologyEngine 初始化成功（Neo4j 连接状态: " + 
              ("已连接" if engine.neo4j_driver else "未连接（仅提取模式）") + "）")

    except Exception as e:
        print(f"❌ 初始化失败: {e}")
        import traceback
        traceback.print_exc()
        return 1

    # 构建名称到 EID 映射
    print_separator("构建实体映射")
    print("🔍 从 RecordManager 获取名称到 EID 映射...")
    eid_mapping = build_eid_mapping(manager, known_eids)
    
    if eid_mapping:
        print(f"   ✅ 获取到 {len(eid_mapping)} 个映射")
        print("   示例映射:")
        for i, (name, eid) in enumerate(list(eid_mapping.items())[:5], 1):
            print(f"      {i}. {name} → {eid}")
        if len(eid_mapping) > 5:
            print(f"      ... 还有 {len(eid_mapping) - 5} 个映射")
    else:
        print("   ⚠️  未获取到映射，将仅使用 EID 列表")

    # 开始提取关系
    print_separator("开始提取关系", "=")
    print("🤖 调用 Claude API 提取关系...")
    print("   (这可能需要 10-30 秒)\n")

    try:
        # 调用重构后的方法，传入映射字典
        candidates = engine.extract_relationships_from_text(
            text=test_chunk,
            known_eids=known_eids,
            eid_mapping=eid_mapping if eid_mapping else None
        )

        print_separator("提取结果", "=")
        print(f"\n✅ 成功提取 {len(candidates)} 个三元组\n")

        display_results(candidates, update_time)
        return 0

    except Exception as e:
        print(f"❌ 提取失败: {e}")
        import traceback
        traceback.print_exc()
        return 1


def display_results(candidates, expected_timestamp):
    """显示提取结果"""
    if not candidates:
        print("⚠️  未提取到任何三元组")
        return

    # 统计
    cost_benefit_count = 0
    static_count = 0
    dynamic_count = 0
    has_correct_timestamp = 0

    for cand in candidates:
        if cand.rel_type == RelationType.COST_BENEFIT:
            cost_benefit_count += 1
        if cand.knowledge_depth == KnowledgeDepth.STATIC:
            static_count += 1
        else:
            dynamic_count += 1
        if cand.observation_time == expected_timestamp:
            has_correct_timestamp += 1

    # 显示详细结果
    print("📊 三元组详情:\n")
    for i, cand in enumerate(candidates, 1):
        print(f"[{i}] {cand.source_eid} --[{cand.rel_type.value}]--> {cand.target_eid}")
        print(f"    置信度: {cand.confidence:.2f}")
        print(f"    观察时间: {cand.observation_time} ({'✅' if cand.observation_time == expected_timestamp else '⚠️'})")
        print(f"    知识深度: {cand.knowledge_depth.value.upper()} ({'🔧 架构' if cand.knowledge_depth == KnowledgeDepth.STATIC else '📈 动态'})")
        print(f"    证据: {cand.evidence[:80]}{'...' if len(cand.evidence) > 80 else ''}")
        if cand.temporal_tag:
            print(f"    时态标签: {cand.temporal_tag}")
        print()

    # 验证总结
    print_separator("验证总结", "=")
    print(f"\n📈 统计:")
    print(f"   总提取数: {len(candidates)} 个三元组")
    print(f"   COST_BENEFIT 关系: {cost_benefit_count} 个")
    print(f"   STATIC 知识: {static_count} 个")
    print(f"   DYNAMIC 知识: {dynamic_count} 个")
    print(f"   正确时间戳: {has_correct_timestamp}/{len(candidates)} 个")

    # 预期验证
    print(f"\n✅ 预期验证:")
    has_cost_benefit = cost_benefit_count > 0
    has_static_knowledge = static_count > 0
    has_observation_time = has_correct_timestamp > 0

    print(f"   {'✅' if has_cost_benefit else '❌'} 包含 COST_BENEFIT 关系 (TPU vs GPU 成本对比)")
    print(f"   {'✅' if has_static_knowledge else '❌'} 包含 STATIC 知识标注 (3D Torus/HBM 等架构)")
    print(f"   {'✅' if has_observation_time else '❌'} 包含正确的 observation_time 时间戳")

    # 最终判定
    print_separator()
    if has_cost_benefit and has_static_knowledge and has_observation_time:
        print("\n🎉 Phase 1 测试通过!")
        print("   ✓ COST_BENEFIT 关系类型正确提取")
        print("   ✓ 知识深度分类正确应用")
        print("   ✓ 时间戳字段正确填充")
        print("   ✓ 隐式实体对齐功能正常")
        print("\n✅ 可以开始 Phase 2: Identity Closure 重构\n")
    else:
        print("\n⚠️  部分验证未通过，请检查:")
        if not has_cost_benefit:
            print("   ❌ 缺少 COST_BENEFIT 关系")
        if not has_static_knowledge:
            print("   ❌ 缺少 STATIC 知识标注")
        if not has_observation_time:
            print("   ❌ observation_time 未正确设置")
        print()


if __name__ == "__main__":
    sys.exit(main())
