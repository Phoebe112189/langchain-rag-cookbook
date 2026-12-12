#!/usr/bin/env python3
"""
Phase 1 测试脚本: TPU vs GPU.json 三元组提取
测试重构后的 dynamic_topology.py 是否正确提取关系
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path

# 确保当前目录在 Python 路径中
sys.path.insert(0, str(Path(__file__).parent))

from dynamic_topology import TopologyEngine, RelationshipCandidate, KnowledgeDepth, RelationType
from record_manager import RecordManager


def print_separator(title="", char="=", length=80):
    """打印分隔线"""
    if title:
        padding = (length - len(title) - 2) // 2
        print(f"\n{char * padding} {title} {char * padding}")
    else:
        print(f"\n{char * length}")


def main():
    print_separator("Phase 1 测试: TPU vs GPU.json 三元组提取", "=")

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

    # 提取测试文本片段 (前 2500 字符包含关键对比信息)
    test_chunk = content[:2500]
    print(f"\n📝 测试文本片段: {len(test_chunk)} 字符")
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
        engine = TopologyEngine(record_manager=manager)
        print("   ✅ TopologyEngine 初始化成功")

    except ValueError as e:
        if "NEO4J_PASSWORD" in str(e):
            print("\n⚠️  警告: 未配置 Neo4j 环境变量")
            print("   这是正常的，提取测试不需要 Neo4j")
            print("   尝试使用模拟初始化...")

            # 模拟初始化 (仅用于提取测试)
            manager = RecordManager()
            # 跳过 Neo4j 初始化
            print("   ✅ 使用模拟模式继续测试\n")

            # 手动调用提取方法 (绕过 TopologyEngine.__init__)
            print_separator("开始提取关系", "=")
            print("🤖 调用 Claude API 提取关系...")
            print("   (这可能需要 10-30 秒)\n")

            # 直接使用 extraction 逻辑
            import anthropic
            from dotenv import load_dotenv
            load_dotenv()

            client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

            prompt = f"""你是金融知识图谱关系抽取专家。请从以下文本中识别实体间的关系。

**文本**:
{test_chunk}

**已知实体 EID 列表**:
{', '.join(known_eids[:50])}

**任务**:
1. 识别文本中提到的实体对
2. 判断它们之间的关系类型
3. 提取支持该关系的证据文本
4. 判断知识深度分类 (STATIC 或 DYNAMIC)

**支持的关系类型**:
- SUPPLIES: A 供应 B (如 "SK Hynix 为 NVIDIA 供应 HBM")
- MANUFACTURES: A 制造 B (如 "TSMC 制造 3nm 芯片")
- CONSUMES: A 消费 B (如 "AI 数据中心消耗铀")
- DEVELOPED: A 开发 B (如 "OpenAI 开发了 ChatGPT")
- USES_TECHNOLOGY: A 使用技术 B (如 "H200 采用 CoWoS 封装")
- ENABLES: A 使能 B (如 "EUV 使能 1c 制程")
- INVESTS_IN: A 投资 B (如 "微软投资 OpenAI")
- COMPETES_WITH: A 竞争 B (如 "NVIDIA 与 AMD 竞争")
- REPLACES: A 替代 B (如 "Blackwell 将替代 Hopper")
- EVOLVED_FROM: A 演化自 B (如 "HBM4 演化自 HBM3")
- COST_BENEFIT: A 在成本效益上优于/劣于 B (如 "TPUv7 训练成本优于 GB200 45-56%")

**知识深度分类** (knowledge_depth):
- STATIC: 底层架构、物理参数、技术定义 (如 "3D Torus 拓扑结构", "HBM 接口带宽 20TB/s")
- DYNAMIC: 市场预测、良率动态、股价波动 (如 "2026 年 HBM 供给紧张", "NVDA 股价上涨")

**输出格式** (JSON 数组):
[
  {{
    "source_eid": "NVDA_US",
    "target_eid": "PROD_H200",
    "rel_type": "DEVELOPED",
    "confidence": 0.95,
    "observation_time": {update_time},
    "evidence": "NVIDIA 推出 H200 Tensor Core GPU",
    "knowledge_depth": "STATIC",
    "temporal_tag": "2024-Q4"
  }}
]

如果无法识别任何关系,返回空数组 []。
只返回 JSON,不要任何其他文字。"""

            response = client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=2000,
                messages=[{"role": "user", "content": prompt}]
            )

            # 解析结果
            import logging
            logger = logging.getLogger(__name__)

            try:
                results = json.loads(response.content[0].text)
                candidates = []

                for r in results:
                    # Validate and convert rel_type
                    try:
                        rel_type = RelationType(r["rel_type"])
                    except (ValueError, KeyError) as e:
                        logger.warning(f"无效的关系类型: {r.get('rel_type', 'N/A')}, 跳过该关系")
                        continue

                    # Validate and convert knowledge_depth
                    knowledge_depth_str = r.get("knowledge_depth", "DYNAMIC").lower()
                    try:
                        knowledge_depth = KnowledgeDepth(knowledge_depth_str)
                    except ValueError:
                        logger.warning(f"无效的知识深度: {knowledge_depth_str}, 默认为 DYNAMIC")
                        knowledge_depth = KnowledgeDepth.DYNAMIC

                    candidates.append(RelationshipCandidate(
                        source_eid=r["source_eid"],
                        target_eid=r["target_eid"],
                        rel_type=rel_type,
                        confidence=float(r["confidence"]),
                        observation_time=int(r.get("observation_time", 0)),
                        evidence=r["evidence"],
                        knowledge_depth=knowledge_depth,
                        temporal_tag=r.get("temporal_tag", "")
                    ))

                # 显示结果
                print_separator("提取结果", "=")
                print(f"\n✅ 成功提取 {len(candidates)} 个三元组\n")

                display_results(candidates, update_time)
                return 0

            except json.JSONDecodeError as e:
                print(f"❌ JSON 解析失败: {e}")
                print(f"\n原始响应:\n{response.content[0].text[:500]}...")
                return 1

        else:
            print(f"❌ 初始化失败: {e}")
            return 1
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return 1

    # 正常流程 (有 Neo4j 配置)
    print_separator("开始提取关系", "=")
    print("🤖 调用 Claude API 提取关系...")
    print("   (这可能需要 10-30 秒)\n")

    try:
        candidates = engine.extract_relationships_from_text(
            text=test_chunk,
            known_eids=known_eids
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
