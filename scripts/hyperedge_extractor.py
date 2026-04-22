"""
Phase 4.5: HyperEdge Extraction Module
超边提取模块 - 针对核心链主的槽位式事实提取

核心功能：
1. 条件分流：is_master_entity() → Hyper-Prompt 或普通提取
2. 槽位提取：基于 master_entities2.py 定义的 slots
3. 逻辑折叠：MERGE (HyperEdge {uid: eid+slot+period})
4. 证据挂载：[:HAS_EVIDENCE] 关系累加

Author: Phase 4.5 Team
Date: 2026-02-01
"""

import os
import json
import re
import logging
from datetime import datetime
from typing import List, Dict, Any, Optional
from dotenv import load_dotenv

# 导入 master_entities2 配置
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.master_entities2 import (
    is_master_entity,
    get_eid_by_text,
    get_slots_by_eid,
    PRESET_SCENARIOS,
    MASTER_ENTITIES2
)

# 导入 LLM
from rag.llm_factory import build_primary_llm

load_dotenv()

# ============================================
# Hyper-Prompt Templates (博弈论 + 填空式提取)
# ============================================

HYPER_PROMPTS = {
    "EXPECTATION_GAP": """你是高盛科技硬件组的资深分析师。请从以下文本中提取关于 **{entity_name} ({eid})** 的预期差信息。

**任务**：填写以下槽位（如果文本中没有明确信息，对应字段填 null）

```json
{{
  "period": "时间段（如 2024Q4 / 2026-Jan / FY2025）",
  "consensus_value": "市场一致预期的具体数值（如 'Q4营收 $350亿' / 'EPS $5.2'）",
  "whisper_value": "买方私下预期/传闻值（如 'Q4营收 $370亿'）",
  "actual_value": "实际业绩或最新传闻值",
  "gap_direction": "BEAT（超预期）| MISS（低于预期）| INLINE（符合预期）",
  "gap_magnitude": 4.3,
  "evidence_text": "支持上述判断的原文摘录（不超过200字）",
  "confidence": 0.85
}}
```

**原文**：
{text}

**输出**（严格 JSON，不要其他解释）：
""",

    "EARNINGS_EXPECTATION": """你是华尔街卖方分析师。请提取关于 **{entity_name} ({eid})** 的业绩预期（Consensus）。

**槽位**：
```json
{{
  "period": "财报周期（如 2024Q4 / FY2025）",
  "metric": "指标类型（Revenue / EPS / Gross Margin / Operating Margin 等）",
  "consensus_value": "一致预期的具体数值",
  "consensus_range": "预期区间（如 '$340-360亿' / 'EPS $5.0-5.5'）",
  "source": "预期来源（如 Bloomberg / FactSet / 高盛 / 摩根士丹利 等）",
  "evidence_text": "原文摘录（不超过200字）",
  "confidence": 0.85
}}
```

**原文**：
{text}

**输出**（严格 JSON）：
""",

    "WHISPER_NUMBER": """你是买方对冲基金分析师。请提取关于 **{entity_name} ({eid})** 的私下预期（Whisper Number）。

**定义**：Whisper Number = 买方内部流传的非公开预期门槛，通常高于/低于卖方一致预期。

**槽位**：
```json
{{
  "period": "财报周期（如 2024Q4）",
  "whisper_value": "私下预期数值",
  "vs_consensus": "相对一致预期的差距（如 '+10%' / '$20亿高于共识' / 'EPS高0.3'）",
  "source_hint": "来源暗示（如 '高盛内部' / '某对冲基金' / 'buy-side 传闻' 等，不要求具名）",
  "evidence_text": "原文摘录（不超过200字）",
  "confidence": 0.80
}}
```

**原文**：
{text}

**输出**（严格 JSON）：
""",

    "GUIDANCE_SURPRISE": """你是投资银行股票分析师。请提取 **{entity_name} ({eid})** 管理层指引与市场预期的落差。

**槽位**：
```json
{{
  "period": "指引周期（如 '2025Q1 Guidance' / 'FY2025 Guidance'）",
  "guidance_value": "管理层指引数值",
  "market_expectation": "市场预期数值（指引前）",
  "surprise_direction": "POSITIVE（指引超预期）| NEGATIVE（指引低于预期）| NEUTRAL",
  "surprise_magnitude": 5.2,
  "market_reaction": "市场反应描述（如 '盘后跌5%' / '分析师上调目标价' / '股价次日涨8%'）",
  "evidence_text": "原文摘录（不超过200字）",
  "confidence": 0.85
}}
```

**原文**：
{text}

**输出**（严格 JSON）：
""",

    "CAPEX_ALLOCATION": """你是科技硬件行业分析师。请提取 **{entity_name} ({eid})** 的资本开支投向与边际变化。

**槽位**：
```json
{{
  "period": "时间段（如 2024Q4 / FY2025）",
  "total_capex": "总资本开支金额（如 '$500亿' / '$50B'）",
  "allocation_breakdown": {{
    "datacenter": "数据中心投入（金额或占比，如 '$300亿' / '60%'）",
    "ai_chips": "AI 芯片采购（如 '$150亿'）",
    "manufacturing": "制造产能（如 '$50亿'）",
    "other": "其他（如 '$0亿'）"
  }},
  "marginal_change": "边际变化描述（如 'Q4数据中心CAPEX环比增长30%' / 'AI芯片采购同比翻倍'）",
  "evidence_text": "原文摘录（不超过200字）",
  "confidence": 0.85
}}
```

**原文**：
{text}

**输出**（严格 JSON）：
""",

    "AI_ROI": """你是科技投资分析师。请提取 **{entity_name} ({eid})** 的 AI 投入与投资回报信息。

**槽位**：
```json
{{
  "period": "时间段",
  "ai_investment": "AI 相关投入金额（如 '$200亿' / 'AI CAPEX $150亿'）",
  "roi_metrics": "回报指标（如 'AI 贡献营收 $50亿' / '算力利用率 85%' / 'AI 产品 GMV $10亿'）",
  "monetization_status": "变现进展（如 '已商业化' / '内测阶段' / '未见明确收入'）",
  "evidence_text": "原文摘录（不超过200字）",
  "confidence": 0.80
}}
```

**原文**：
{text}

**输出**（严格 JSON）：
""",

    "SUPPLY_CHAIN_CONSTRAINT": """你是供应链分析师。请提取 **{entity_name} ({eid})** 的供应链受限信息。

**槽位**：
```json
{{
  "period": "时间段",
  "constraint_type": "受限类型（CoWoS短缺 / HBM短缺 / 产能瓶颈 / 光刻机交付延迟 等）",
  "impact_description": "影响描述（如 '导致GB200交付延迟2个月' / '限制AI服务器出货'）",
  "quantified_impact": "量化影响（如 '减少30万片出货' / '损失营收$50亿' / 'GPU交付推迟至Q2'）",
  "bottleneck_entity": "瓶颈环节实体（如 'TSMC CoWoS' / 'SK海力士 HBM3E' / 'ASML EUV'）",
  "evidence_text": "原文摘录（不超过200字）",
  "confidence": 0.85
}}
```

**原文**：
{text}

**输出**（严格 JSON）：
""",

    "CAPACITY_BOTTLENECK": """你是半导体产业分析师。请提取 **{entity_name} ({eid})** 的产能瓶颈信息。

**槽位**：
```json
{{
  "period": "时间段",
  "bottleneck_node": "瓶颈制程节点（如 'N3 / N2' / 'CoWoS-L' / 'HBM3E'）",
  "capacity_status": "产能状态（如 '满载' / '稼动率 95%' / '已预订至2026Q2'）",
  "expansion_plan": "扩产计划（如 '2026Q1 新增月产能2万片' / '无明确扩产时间表'）",
  "allocation_priority": "产能分配优先级（如 'Apple > NVIDIA > AMD' / '优先AI芯片'）",
  "evidence_text": "原文摘录（不超过200字）",
  "confidence": 0.85
}}
```

**原文**：
{text}

**输出**（严格 JSON）：
""",

    "HBM_ROADMAP": """你是存储技术分析师。请提取 **{entity_name} ({eid})** 的 HBM 技术路线与量产节奏。

**槽位**：
```json
{{
  "period": "时间段",
  "current_gen": "当前量产代次（如 'HBM3E' / 'HBM3'）",
  "next_gen": "下一代技术（如 'HBM4' / 'HBM3E 12-Hi'）",
  "mass_production_timeline": "量产时间表（如 'HBM4 2026Q2 量产' / 'HBM3E 12-Hi 2025Q4'）",
  "yield_status": "良率状态（如 '良率 85%' / '良率爬坡中' / '良率未达标'）",
  "customer_allocation": "客户分配（如 'NVIDIA 占 60%' / 'AMD 占 20%'）",
  "evidence_text": "原文摘录（不超过200字）",
  "confidence": 0.85
}}
```

**原文**：
{text}

**输出**（严格 JSON）：
""",

    "RATE_PATH": """你是宏观经济分析师。请提取关于 **{entity_name} ({eid})** 的利率路径与政策指引信息。

**槽位**：
```json
{{
  "period": "时间段（如 '2026-Q1' / '2025-Dec FOMC'）",
  "current_rate": "当前利率水平（如 '5.25-5.50%'）",
  "projected_path": "预期路径（如 '2026年降息3次，每次25bp' / '维持高利率至2026Q2'）",
  "dot_plot_median": "点阵图中位数（如 '2026年底 4.5%'）",
  "policy_guidance": "政策指引（如 'data-dependent' / '倾向鸽派' / '维持鹰派'）",
  "evidence_text": "原文摘录（不超过200字）",
  "confidence": 0.85
}}
```

**原文**：
{text}

**输出**（严格 JSON）：
""",

    "POLICY_EXPECTATION_GAP": """你是宏观策略分析师。请提取市场对政策（降息/加息节奏）的预期差信息。

**槽位**：
```json
{{
  "period": "时间段",
  "market_expectation": "市场预期（如 '市场定价2026年降息4次'）",
  "fed_guidance": "Fed 指引（如 'Fed 点阵图显示降息2次'）",
  "gap_direction": "预期差方向（MORE_DOVISH / MORE_HAWKISH / ALIGNED）",
  "gap_magnitude": "落差幅度（如 '2次降息的差距' / '50bp 的差距'）",
  "market_reaction": "市场反应（如 '美债收益率上行20bp' / '股市下跌2%'）",
  "evidence_text": "原文摘录（不超过200字）",
  "confidence": 0.80
}}
```

**原文**：
{text}

**输出**（严格 JSON）：
""",

    "NODE_TRANSITION": """你是半导体制程分析师。请从以下文本中提取关于 **{entity_name} ({eid})** 的制程演进/节点切换事实。

**目标**：提取半导体核心实体的「制程演进/节点切换」事实。

**重点**：
- 节点名称：如 2nm, A16, 18A 等。
- 良率/进度：当前良率水平、试产/量产时间点。
- 客户锁定：哪些大客户（如 Apple, NVDA）已签下首批产能。
- 技术挑战：如背面供电 (Backside Power), GAA 架构切换。

**槽位**：
```json
{{
  "period": "时间段（如 2024Q4 / 2026-Jan）",
  "node": "节点名称（如 2nm / A16 / 18A）",
  "schedule": "试产/量产时间点",
  "yield_status": "当前良率水平",
  "customer_win": "已锁定的大客户（如 Apple, NVDA）",
  "tech_challenge": "技术挑战（如 Backside Power, GAA）",
  "evidence_text": "原文摘录（不超过200字）",
  "confidence": 0.85
}}
```

**原文**：
{text}

**输出**（严格 JSON）：
""",

    "EQUIPMENT_ORDER": """你是半导体设备分析师。请从以下文本中提取关于 **{entity_name} ({eid})** 对关键半导体设备的订单与资本开支事实。

**目标**：提取核心实体对关键半导体设备（如 ASML EUV）的订单与资本开支事实。

**重点**：
- 设备类型：如 High-NA EUV, 刻蚀机等。
- 订单量/金额：具体的台数或合同金额。
- 提前量：订单相比正常周期的提前或延迟情况（反映扩产意愿）。
- 交付周期：Lead Time 的变化。

**槽位**：
```json
{{
  "period": "时间段（如 2024Q4 / FY2025）",
  "equipment": "设备类型（如 High-NA EUV / 刻蚀机）",
  "order_value": "订单量/金额（台数或合同金额）",
  "delivery_timeline": "交付周期 / Lead Time",
  "expansion_intent": "提前量或扩产意愿描述",
  "evidence_text": "原文摘录（不超过200字）",
  "confidence": 0.85
}}
```

**原文**：
{text}

**输出**（严格 JSON）：
""",

    "REGULATORY": """你是半导体政策与合规分析师。请从以下文本中提取关于 **{entity_name} ({eid})** 的监管政策、出口管制或法律风险事实。

**目标**：提取影响核心实体的监管政策、出口管制或法律风险事实。

**重点**：
- 政策源：如 BIS 出口管制、反垄断调查等。
- 限制范围：具体涉及的芯片型号（如 H20, L20）或技术参数。
- 财务影响：对毛利率或区域营收（如中国区）的具体收缩预测。
- 应对策略：如特供版芯片研发进度或供应链重构。

**槽位**：
```json
{{
  "period": "时间段（如 2024Q4 / 2025）",
  "policy_source": "政策来源（如 BIS 出口管制 / 反垄断调查）",
  "impact_scope": "限制范围（涉及芯片型号或技术参数）",
  "revenue_risk": "财务影响（毛利率或区域营收收缩预测）",
  "mitigation": "应对策略（特供版芯片 / 供应链重构等）",
  "evidence_text": "原文摘录（不超过200字）",
  "confidence": 0.85
}}
```

**原文**：
{text}

**输出**（严格 JSON）：
""",
}


# ============================================
# HyperEdge Extractor Class
# ============================================

class HyperEdgeExtractor:
    """
    超边提取器

    职责：
    1. 识别核心链主（is_master_entity）
    2. 调用 Hyper-Prompt 提取槽位事实
    3. 解析 LLM 返回的 JSON
    4. 返回结构化的 HyperEdge 事实列表
    """

    def __init__(self, llm: Optional[Any] = None):
        """
        初始化提取器

        Args:
            llm: LangChain LLM 实例（默认使用 DeepSeek）
        """
        if llm is None:
            self.llm = build_primary_llm(
                temperature=0.1,
                deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
                deepseek_api_key=os.getenv("DEEPSEEK_API_KEY"),
                deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
            )
        else:
            self.llm = llm

        self.logger = logging.getLogger(__name__)

    def extract_from_text(
        self,
        text: str,
        entities: List[Dict[str, Any]],
        source_file: str = ""
    ) -> List[Dict[str, Any]]:
        """
        从文本中提取 HyperEdge 事实

        Args:
            text: 文档文本内容
            entities: 实体列表（来自 JSON 或 NER）
            source_file: 来源文件名

        Returns:
            List[Dict]: HyperEdge 事实列表
        """
        hyperedge_facts = []

        for entity in entities:
            entity_name = entity.get("name")
            if not entity_name:
                continue

            # 检查是否为核心链主
            if not is_master_entity(entity_name):
                self.logger.debug(f"   ⏭️  {entity_name} 不是核心链主，跳过超边提取")
                continue

            # 获取规范 EID
            eid = get_eid_by_text(entity_name)
            if not eid:
                self.logger.warning(f"   ⚠️  {entity_name} 无法映射到 EID")
                continue

            # 获取该实体的槽位列表
            slots = get_slots_by_eid(eid)
            if not slots:
                self.logger.warning(f"   ⚠️  {eid} 无槽位定义")
                continue

            # 获取规范名称和优先级
            entity_config = MASTER_ENTITIES2.get(eid, {})
            canonical_name = entity_config.get("canonical_name", entity_name)
            priority = entity_config.get("hyperedge_priority", 2)

            self.logger.info(f"   🔍 提取核心链主超边: {canonical_name} ({eid}) - 槽位数: {len(slots)}")

            # 提取每个槽位的事实
            for slot in slots:
                fact = self._extract_slot_fact(
                    text=text,
                    entity_name=canonical_name,
                    eid=eid,
                    slot=slot,
                    priority=priority,
                    source_file=source_file
                )

                if fact:
                    hyperedge_facts.append(fact)

        return hyperedge_facts

    def _extract_slot_fact(
        self,
        text: str,
        entity_name: str,
        eid: str,
        slot: str,
        priority: int,
        source_file: str
    ) -> Optional[Dict[str, Any]]:
        """
        使用 Hyper-Prompt 提取单个槽位的事实

        Returns:
            Dict 或 None（如果提取失败或无相关信息）
        """
        # 获取槽位的 Prompt 模板
        prompt_template = HYPER_PROMPTS.get(slot)
        if not prompt_template:
            self.logger.warning(f"      ⚠️  槽位 {slot} 缺少 Hyper-Prompt")
            return None

        # 填充 Prompt
        prompt = prompt_template.format(
            entity_name=entity_name,
            eid=eid,
            text=text[:4000]  # 截断避免超 token 限制
        )

        try:
            # 调用 LLM
            response = self.llm.invoke(prompt)
            response_text = response.content

            # 解析 JSON 输出
            fact_data = self._parse_json_response(response_text)

            if not fact_data:
                return None

            # 验证必填字段
            if not fact_data.get("period") or not fact_data.get("evidence_text"):
                self.logger.debug(f"      ⏭️  {slot} 无有效信息（缺少 period 或 evidence_text）")
                return None

            # 补充元数据
            fact_data["eid"] = eid
            fact_data["slot"] = slot
            fact_data["priority"] = priority
            fact_data["source_file"] = source_file
            fact_data["extraction_method"] = "hyper_prompt"

            self.logger.info(f"      ✅ {slot} 提取成功（周期: {fact_data['period']}，置信度: {fact_data.get('confidence', 0.8):.2f}）")
            return fact_data

        except Exception as e:
            self.logger.warning(f"      ⚠️  {slot} 提取失败: {e}")
            return None

    def _parse_json_response(self, response_text: str) -> Optional[Dict[str, Any]]:
        """
        解析 LLM 返回的 JSON（兼容 Markdown 代码块包裹）
        """
        if not response_text or not response_text.strip():
            return None

        text = response_text.strip()

        # 尝试提取 Markdown 代码块中的 JSON
        json_match = re.search(r'```json\s*(.*?)\s*```', text, re.DOTALL)
        if json_match:
            json_str = json_match.group(1)
        else:
            # 尝试直接解析
            json_str = text

        try:
            data = json.loads(json_str)
            return data
        except json.JSONDecodeError as e:
            self.logger.warning(f"JSON 解析失败: {e}")
            return None


# ============================================
# Neo4j HyperEdge Storage
# ============================================

class HyperEdgeStorage:
    """
    超边存储器

    职责：
    1. 将 HyperEdge 事实写入 Neo4j
    2. 实现逻辑折叠（MERGE on uid）
    3. 创建 Evidence 节点并挂载 [:HAS_EVIDENCE]
    """

    def __init__(self, driver):
        """
        Args:
            driver: Neo4j driver 实例
        """
        self.driver = driver
        self.logger = logging.getLogger(__name__)

    def store_hyperedges(self, hyperedge_facts: List[Dict[str, Any]]):
        """
        批量存储 HyperEdge 事实到 Neo4j

        Args:
            hyperedge_facts: HyperEdge 事实列表
        """
        if not self.driver or not hyperedge_facts:
            return

        self.logger.info(f"   🔧 开始存储 {len(hyperedge_facts)} 个超边事实...")

        with self.driver.session() as session:
            for fact in hyperedge_facts:
                try:
                    self._store_single_hyperedge(session, fact)
                except Exception as e:
                    self.logger.error(f"   ❌ 超边存储失败: {e}")
                    continue

        self.logger.info(f"   ✅ 超边存储完成")

    def _store_single_hyperedge(self, session, fact: Dict[str, Any]):
        """
        存储单个 HyperEdge 事实（带逻辑折叠）
        """
        eid = fact["eid"]
        slot = fact["slot"]
        period = fact["period"]

        # 构建 HyperEdge UID
        uid = f"{eid}_{slot}_{period}"

        # 提取核心字段
        priority = fact.get("priority", 2)
        confidence = fact.get("confidence", 0.8)
        evidence_text = fact.get("evidence_text", "")
        source_file = fact.get("source_file", "")

        # 提取博弈论维度字段（针对预期差类槽位）
        consensus_value = fact.get("consensus_value")
        whisper_value = fact.get("whisper_value")
        actual_value = fact.get("actual_value")
        gap_direction = fact.get("gap_direction")
        gap_magnitude = fact.get("gap_magnitude")

        # 提取其他槽位专属字段（存为 JSON）
        slot_specific_data = {k: v for k, v in fact.items()
                              if k not in ["eid", "slot", "period", "priority", "confidence",
                                           "evidence_text", "source_file", "extraction_method",
                                           "consensus_value", "whisper_value", "actual_value",
                                           "gap_direction", "gap_magnitude"]}

        # 时间戳
        observation_time = int(datetime.now().timestamp())

        # Step 1: MERGE HyperEdge 节点（逻辑折叠）
        session.run("""
            MERGE (he:HyperEdge {uid: $uid})
            ON CREATE SET
                he.eid = $eid,
                he.slot = $slot,
                he.period = $period,
                he.occurrence_count = 1,
                he.priority = $priority,
                he.consensus_value = $consensus_value,
                he.whisper_value = $whisper_value,
                he.actual_value = $actual_value,
                he.gap_direction = $gap_direction,
                he.gap_magnitude = $gap_magnitude,
                he.slot_data = $slot_data,
                he.earliest_observation = $observation_time,
                he.latest_observation = $observation_time,
                he.created_at = timestamp()
            ON MATCH SET
                he.occurrence_count = he.occurrence_count + 1,
                he.latest_observation = $observation_time,
                he.updated_at = timestamp(),
                he.consensus_value = COALESCE($consensus_value, he.consensus_value),
                he.whisper_value = COALESCE($whisper_value, he.whisper_value),
                he.actual_value = COALESCE($actual_value, he.actual_value),
                he.gap_direction = COALESCE($gap_direction, he.gap_direction),
                he.gap_magnitude = COALESCE($gap_magnitude, he.gap_magnitude),
                he.slot_data = COALESCE($slot_data, he.slot_data)
        """,
            uid=uid, eid=eid, slot=slot, period=period,
            priority=priority,
            consensus_value=consensus_value,
            whisper_value=whisper_value,
            actual_value=actual_value,
            gap_direction=gap_direction,
            gap_magnitude=gap_magnitude,
            slot_data=json.dumps(slot_specific_data, ensure_ascii=False),
            observation_time=observation_time
        )

        # Step 2: 创建 Evidence 节点
        ev_id = f"ev_{datetime.now().strftime('%Y%m%d%H%M%S')}_{source_file}_{slot}"

        session.run("""
            CREATE (ev:Evidence {
                ev_id: $ev_id,
                text: $text,
                source_file: $source_file,
                confidence: $confidence,
                extraction_method: 'hyper_prompt',
                observation_time: $observation_time,
                extracted_at: timestamp()
            })
        """,
            ev_id=ev_id,
            text=evidence_text[:500],  # 截断避免过长
            source_file=source_file,
            confidence=confidence,
            observation_time=observation_time
        )

        # Step 3: 创建 [:HAS_EVIDENCE] 关系
        session.run("""
            MATCH (he:HyperEdge {uid: $uid})
            MATCH (ev:Evidence {ev_id: $ev_id})
            MERGE (he)-[:HAS_EVIDENCE {
                added_at: timestamp(),
                weight: 1.0
            }]->(ev)
        """, uid=uid, ev_id=ev_id)

        self.logger.debug(f"      ✓ HyperEdge 已存储: {uid}")


# ============================================
# 集成接口（供 unified_data_harvester 调用）
# ============================================

def extract_and_store_hyperedges(
    text: str,
    entities: List[Dict[str, Any]],
    source_file: str,
    neo4j_driver,
    llm: Optional[Any] = None
) -> int:
    """
    端到端：从文本提取超边事实并存储到 Neo4j

    Args:
        text: 文档文本
        entities: 实体列表
        source_file: 来源文件名
        neo4j_driver: Neo4j driver
        llm: LLM 实例（可选）

    Returns:
        int: 成功存储的超边数量
    """
    # 初始化提取器和存储器
    extractor = HyperEdgeExtractor(llm=llm)
    storage = HyperEdgeStorage(driver=neo4j_driver)

    # 提取超边事实
    hyperedge_facts = extractor.extract_from_text(
        text=text,
        entities=entities,
        source_file=source_file
    )

    if not hyperedge_facts:
        logging.info(f"   ℹ️  无超边事实提取（可能文档中无核心链主）")
        return 0

    # 存储到 Neo4j
    storage.store_hyperedges(hyperedge_facts)

    return len(hyperedge_facts)
