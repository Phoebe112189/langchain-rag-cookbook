"""
核心链主 (Master Entities) 静态定义 — 投研 RAG 超边 (Hyperedge) 场景槽位

用于 Indexing 阶段：标识「核心链主」实体并为其分配预设场景槽位 (Slots)，
便于后续超边提取与检索增强。

数据结构：原生 Python 字典，保证高频访问时的内存驻留与 O(1) 查找。
"""

from typing import List, Optional

# ---------------------------------------------------------------------------
# 场景槽位 (Slots) 金融含义说明 — 全大写英文标识符
# ---------------------------------------------------------------------------
# M7 科技巨头相关:
#   CAPEX_ALLOCATION  - 资本开支投向（数据中心/芯片/产能等）及边际变化
#   AI_ROI            - AI 投入与回报、算力变现节奏
#   REGULATORY        - 反垄断、数据/隐私、行业监管风险
#
# 半导体/制造相关:
#   CAPACITY_BOTTLENECK - 产能瓶颈、产能分配、稼动率
#   NODE_TRANSITION     - 制程演进（N3/N2、GAA、先进封装）
#   EQUIPMENT_ORDER     - 设备订单、交付周期、资本开支
#
# 存储/连接相关:
#   HBM_ROADMAP     - HBM 路线图、量产节奏、良率
#   INVENTORY_CYCLE - 库存周期、渠道库存、补库/去库
#   ASP_TREND       - 单价趋势、定价权、产品结构
#
# 宏观相关:
#   RATE_PATH            - 利率路径、加息/降息节奏、点阵图
#   INFLATION_EXPECTATION - 通胀预期、PCE/CPI 与政策锚定
#
# M7 供应链相关:
#   SUPPLY_CHAIN_CONSTRAINT - 先进封装（CoWoS）/HBM 短缺导致的算力交付延迟或订单调整
#
# 业绩博弈与预期差 (M7 / 半导体及存储龙头):
#   EXPECTATION_GAP       - 预期差：市场一致预期与实际/传闻之间的落差
#   EARNINGS_EXPECTATION  - 业绩预期：一致预期 (Consensus) 的具体财务数值
#   WHISPER_NUMBER        - 私下预期：买方 (Buy-side) 内部流传的非公开预期门槛
#   GUIDANCE_SURPRISE     - 指引预期差：管理层下季/年度指引与市场预期的落差
#
# 宏观博弈 (FED / PCE 专用):
#   POLICY_EXPECTATION_GAP - 政策预期差：市场对降息/加息节奏的博弈
# ---------------------------------------------------------------------------

# 行业/板块常量（供 get_entities_by_sector 等使用）
SECTOR_BIG_TECH = "Big Tech / AI Software"
SECTOR_SEMI_MFG = "Semiconductor Manufacturing"
SECTOR_MEMORY = "Memory Storage"
SECTOR_MACRO = "Macroeconomics"

MASTER_ENTITIES2: dict = {
    # -------- M7 科技巨头 (hyperedge_priority=1) --------
    "AAPL": {
        "eid": "AAPL",
        "canonical_name": "苹果",
        "aliases": ["Apple", "苹果", "AAPL"],
        "sector": SECTOR_BIG_TECH,
        "slots": ["CAPEX_ALLOCATION", "AI_ROI", "REGULATORY", "SUPPLY_CHAIN_CONSTRAINT", "EXPECTATION_GAP", "EARNINGS_EXPECTATION", "WHISPER_NUMBER", "GUIDANCE_SURPRISE"],
        "hyperedge_priority": 1,
    },
    "MSFT": {
        "eid": "MSFT",
        "canonical_name": "微软",
        "aliases": ["Microsoft", "微软", "MSFT"],
        "sector": SECTOR_BIG_TECH,
        "slots": ["CAPEX_ALLOCATION", "AI_ROI", "REGULATORY", "SUPPLY_CHAIN_CONSTRAINT", "EXPECTATION_GAP", "EARNINGS_EXPECTATION", "WHISPER_NUMBER", "GUIDANCE_SURPRISE"],
        "hyperedge_priority": 1,
    },
    "GOOGL": {
        "eid": "GOOGL",
        "canonical_name": "谷歌",
        "aliases": ["Google", "谷歌", "GOOGL", "Alphabet"],
        "sector": SECTOR_BIG_TECH,
        "slots": ["CAPEX_ALLOCATION", "AI_ROI", "REGULATORY", "SUPPLY_CHAIN_CONSTRAINT", "EXPECTATION_GAP", "EARNINGS_EXPECTATION", "WHISPER_NUMBER", "GUIDANCE_SURPRISE"],
        "hyperedge_priority": 1,
    },
    "AMZN": {
        "eid": "AMZN",
        "canonical_name": "亚马逊",
        "aliases": ["Amazon", "亚马逊", "AMZN"],
        "sector": SECTOR_BIG_TECH,
        "slots": ["CAPEX_ALLOCATION", "AI_ROI", "REGULATORY", "SUPPLY_CHAIN_CONSTRAINT", "EXPECTATION_GAP", "EARNINGS_EXPECTATION", "WHISPER_NUMBER", "GUIDANCE_SURPRISE"],
        "hyperedge_priority": 1,
    },
    "META": {
        "eid": "META",
        "canonical_name": "Meta",
        "aliases": ["Meta", "Facebook", "脸书", "元", "META"],
        "sector": SECTOR_BIG_TECH,
        "slots": ["CAPEX_ALLOCATION", "AI_ROI", "REGULATORY", "SUPPLY_CHAIN_CONSTRAINT", "EXPECTATION_GAP", "EARNINGS_EXPECTATION", "WHISPER_NUMBER", "GUIDANCE_SURPRISE"],
        "hyperedge_priority": 1,
    },
    "TSLA": {
        "eid": "TSLA",
        "canonical_name": "特斯拉",
        "aliases": ["Tesla", "特斯拉", "TSLA"],
        "sector": SECTOR_BIG_TECH,
        "slots": ["CAPEX_ALLOCATION", "AI_ROI", "REGULATORY", "SUPPLY_CHAIN_CONSTRAINT", "EXPECTATION_GAP", "EARNINGS_EXPECTATION", "WHISPER_NUMBER", "GUIDANCE_SURPRISE"],
        "hyperedge_priority": 1,
    },
    "NVDA": {
        "eid": "NVDA",
        "canonical_name": "英伟达",
        "aliases": ["Nvidia", "英伟达", "NVDA"],
        "sector": SECTOR_BIG_TECH,
        "slots": ["CAPEX_ALLOCATION", "AI_ROI", "REGULATORY", "SUPPLY_CHAIN_CONSTRAINT", "EXPECTATION_GAP", "EARNINGS_EXPECTATION", "WHISPER_NUMBER", "GUIDANCE_SURPRISE"],
        "hyperedge_priority": 1,
    },
    # -------- 半导体/制造 (TSMC priority=1，其余=2) --------
    "TSMC": {
        "eid": "TSMC",
        "canonical_name": "台积电",
        "aliases": ["TSMC", "台积电", "Taiwan Semiconductor"],
        "sector": SECTOR_SEMI_MFG,
        "slots": ["CAPACITY_BOTTLENECK", "NODE_TRANSITION", "EQUIPMENT_ORDER", "EXPECTATION_GAP", "EARNINGS_EXPECTATION", "WHISPER_NUMBER", "GUIDANCE_SURPRISE"],
        "hyperedge_priority": 1,
    },
    "SAMSUNG": {
        "eid": "SAMSUNG",
        "canonical_name": "三星",
        "aliases": ["Samsung", "三星", "Samsung Electronics"],
        "sector": SECTOR_SEMI_MFG,
        "slots": ["CAPACITY_BOTTLENECK", "NODE_TRANSITION", "EQUIPMENT_ORDER", "EXPECTATION_GAP", "EARNINGS_EXPECTATION", "WHISPER_NUMBER", "GUIDANCE_SURPRISE"],
        "hyperedge_priority": 2,
    },
    "SK_HYNIX": {
        "eid": "SK_HYNIX",
        "canonical_name": "SK海力士",
        "aliases": ["SK Hynix", "SK海力士", "SK Hynix", "海力士"],
        "sector": SECTOR_MEMORY,
        "slots": ["HBM_ROADMAP", "INVENTORY_CYCLE", "ASP_TREND", "EXPECTATION_GAP", "EARNINGS_EXPECTATION", "WHISPER_NUMBER", "GUIDANCE_SURPRISE"],
        "hyperedge_priority": 2,
    },
    "MU": {
        "eid": "MU",
        "canonical_name": "美光",
        "aliases": ["Micron", "美光", "MU"],
        "sector": SECTOR_MEMORY,
        "slots": ["HBM_ROADMAP", "INVENTORY_CYCLE", "ASP_TREND", "EXPECTATION_GAP", "EARNINGS_EXPECTATION", "WHISPER_NUMBER", "GUIDANCE_SURPRISE"],
        "hyperedge_priority": 2,
    },
    "SNDK": {
        "eid": "SNDK",
        "canonical_name": "西部数据",
        "aliases": ["SNDK", "SanDisk", "西部数据", "WDC", "Western Digital"],
        "sector": SECTOR_MEMORY,
        "slots": ["HBM_ROADMAP", "INVENTORY_CYCLE", "ASP_TREND", "EXPECTATION_GAP", "EARNINGS_EXPECTATION", "WHISPER_NUMBER", "GUIDANCE_SURPRISE"],
        "hyperedge_priority": 2,
    },
    "ASML": {
        "eid": "ASML",
        "canonical_name": "阿斯麦",
        "aliases": ["ASML", "阿斯麦", "ASML Holding"],
        "sector": SECTOR_SEMI_MFG,
        "slots": ["CAPACITY_BOTTLENECK", "NODE_TRANSITION", "EQUIPMENT_ORDER", "EXPECTATION_GAP", "EARNINGS_EXPECTATION", "WHISPER_NUMBER", "GUIDANCE_SURPRISE"],
        "hyperedge_priority": 2,
    },
    "AVGO": {
        "eid": "AVGO",
        "canonical_name": "博通",
        "aliases": ["Broadcom", "博通", "AVGO"],
        "sector": SECTOR_SEMI_MFG,
        "slots": ["CAPACITY_BOTTLENECK", "NODE_TRANSITION", "EQUIPMENT_ORDER", "EXPECTATION_GAP", "EARNINGS_EXPECTATION", "WHISPER_NUMBER", "GUIDANCE_SURPRISE"],
        "hyperedge_priority": 2,
    },
    # -------- 宏观 (Fed priority=1，PCE=2) --------
    "FED": {
        "eid": "FED",
        "canonical_name": "美联储",
        "aliases": ["Fed", "美联储", "FED", "Federal Reserve"],
        "sector": SECTOR_MACRO,
        "slots": ["RATE_PATH", "INFLATION_EXPECTATION", "POLICY_EXPECTATION_GAP"],
        "hyperedge_priority": 1,
    },
    "PCE": {
        "eid": "PCE",
        "canonical_name": "个人消费支出物价指数",
        "aliases": ["PCE", "个人消费支出物价指数", "PCE inflation", "PCE物价"],
        "sector": SECTOR_MACRO,
        "slots": ["RATE_PATH", "INFLATION_EXPECTATION", "POLICY_EXPECTATION_GAP"],
        "hyperedge_priority": 2,
    },
}

# 预设场景槽位中文释义（供 LLM/UI 展示与校验）
PRESET_SCENARIOS: dict = {
    "CAPEX_ALLOCATION": "资本开支投向与边际变化",
    "AI_ROI": "AI 投入与投资回报、算力变现",
    "REGULATORY": "监管与反垄断风险",
    "SUPPLY_CHAIN_CONSTRAINT": "供应链受限（CoWoS/HBM 短缺导致的算力交付延迟或订单调整）",
    "CAPACITY_BOTTLENECK": "产能瓶颈与分配",
    "NODE_TRANSITION": "制程演进与节点过渡",
    "EQUIPMENT_ORDER": "设备订单与交付",
    "HBM_ROADMAP": "HBM 技术路线与量产节奏",
    "INVENTORY_CYCLE": "库存周期与渠道库存",
    "ASP_TREND": "单价与定价趋势",
    "RATE_PATH": "利率路径与政策指引",
    "INFLATION_EXPECTATION": "通胀预期与政策锚定",
    "EXPECTATION_GAP": "预期差：市场一致预期与实际/传闻之间的落差",
    "EARNINGS_EXPECTATION": "业绩预期：一致预期 (Consensus) 的具体财务数值",
    "WHISPER_NUMBER": "私下预期：买方 (Buy-side) 内部流传的非公开预期门槛",
    "GUIDANCE_SURPRISE": "指引预期差：管理层下季/年度指引与市场预期的落差",
    "POLICY_EXPECTATION_GAP": "政策预期差：市场对降息/加息节奏的博弈",
}


# ---------------------------------------------------------------------------
# 辅助逻辑 (Indexing 阶段调用)
# ---------------------------------------------------------------------------

def _build_alias_to_eid() -> dict:
    """
    内部：构建 别名(小写) -> eid 映射，保证 is_master_entity / get_eid_by_text 高频 O(1)。
    键统一为小写，实现不区分大小写的匹配（NVDA / nvda / Nvda 均映射到 "NVDA"）。
    """
    alias_to_eid: dict = {}
    for eid, ent in MASTER_ENTITIES2.items():
        alias_to_eid[eid.lower()] = eid
        alias_to_eid[ent["canonical_name"].lower()] = eid
        for a in ent.get("aliases", []):
            k = (a or "").strip()
            if k:
                alias_to_eid[k.lower()] = eid
    return alias_to_eid


# 模块加载时构建一次，避免每次调用重复遍历
_ALIAS_TO_EID: dict = _build_alias_to_eid()


def _normalize_lookup_key(text: Optional[str]) -> str:
    """查找前统一：strip + lower，空或非字符串返回空串。"""
    if not text or not isinstance(text, str):
        return ""
    return text.strip().lower()


def is_master_entity(text: str) -> bool:
    """
    检查文本是否匹配核心链主列表中的实体或别名（不区分大小写）。

    Args:
        text: 待检字符串（通常为实体名或 ticker）。

    Returns:
        True 当且仅当 text 与某条目的 eid / canonical_name / aliases 之一匹配（忽略大小写）。
    """
    key = _normalize_lookup_key(text)
    return key != "" and key in _ALIAS_TO_EID


def get_slots_by_eid(eid: str) -> List[str]:
    """
    返回该 eid 对应的预设场景槽位列表；未找到则返回空列表。
    eid 支持不区分大小写（如 "nvda" 与 "NVDA" 等价）。

    Args:
        eid: 实体唯一标识（如 "NVDA", "TSMC"）。

    Returns:
        该实体关联的 Slot 标识符列表，全大写。
    """
    canonical = _ALIAS_TO_EID.get(_normalize_lookup_key(eid))
    ent = MASTER_ENTITIES2.get(canonical) if canonical else None
    if not ent:
        return []
    return list(ent.get("slots", []))


def get_all_master_eids() -> List[str]:
    """返回所有核心链主的 eid 列表，顺序与 MASTER_ENTITIES2 一致。"""
    return list(MASTER_ENTITIES2.keys())


def get_eid_by_text(text: str) -> Optional[str]:
    """
    若 text 匹配某核心链主（eid/别名/规范名），返回其规范 eid；否则返回 None。
    匹配不区分大小写（NVDA / nvda / Nvda 均返回 "NVDA"）。
    便于 Indexing 阶段将原文提及归一化为 eid。
    """
    key = _normalize_lookup_key(text)
    return _ALIAS_TO_EID.get(key) if key else None


def get_entities_by_sector(sector_name: str) -> List[str]:
    """
    按行业/板块返回该板块下所有核心链主的 eid 列表。
    板块名称不区分大小写（如 "big tech" 可匹配 "Big Tech / AI Software"）。

    Args:
        sector_name: 板块名称（如 SECTOR_BIG_TECH、"Memory Storage"）。

    Returns:
        该板块下实体的 eid 列表，顺序与 MASTER_ENTITIES2 一致。
    """
    target = _normalize_lookup_key(sector_name)
    if not target:
        return []
    return [
        eid
        for eid, ent in MASTER_ENTITIES2.items()
        if (ent.get("sector") or "").lower() == target
        or target in (ent.get("sector") or "").lower()
    ]
