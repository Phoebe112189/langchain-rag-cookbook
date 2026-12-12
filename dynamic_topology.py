"""
动态拓扑演化引擎: 处理新实体与关系的自动发现
核心思想: 预定义核心关系模板 + NLP 自动抽取增量关系
"""

import os
import re
import json
import logging
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
from enum import Enum
import anthropic
from neo4j import GraphDatabase
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

# 加载环境变量
load_dotenv()


def _clean_json_text(text: str) -> str:
    """洗去 Markdown 代码块、前后空白等非 JSON 前缀/后缀。"""
    s = (text or "").strip()
    if s.startswith("```json"):
        s = s[7:].lstrip()
    elif s.startswith("```"):
        s = s[3:].lstrip()
    if s.rstrip().endswith("```"):
        s = s[: s.rstrip().rindex("```")].rstrip()
    return s


class RelationType(Enum):
    """预定义关系类型骨架"""
    # 供应链关系
    SUPPLIES = "SUPPLIES"                    # 供应关系 (SK Hynix → HBM)
    MANUFACTURES = "MANUFACTURES"            # 制造关系 (TSMC → CoWoS)
    CONSUMES = "CONSUMES"                    # 消费关系 (AI DC → Uranium)

    # 产品/技术关系
    DEVELOPED = "DEVELOPED"                  # 开发关系 (NVIDIA → H200)
    USES_TECHNOLOGY = "USES_TECHNOLOGY"      # 技术使用 (NVIDIA → CoWoS)
    ENABLES = "ENABLES"                      # 使能关系 (EUV → 1c Node)

    # 组织关系
    INVESTS_IN = "INVESTS_IN"               # 投资关系 (MSFT → OpenAI)
    COMPETES_WITH = "COMPETES_WITH"         # 竞争关系 (NVDA ↔ AMD)

    # 时态关系
    REPLACES = "REPLACES"                    # 替代关系 (DDR5 → DDR4)
    EVOLVED_FROM = "EVOLVED_FROM"            # 演化关系 (HBM4 ← HBM3)

    # 成本效益关系
    COST_BENEFIT = "COST_BENEFIT"            # 成本效益对比 (A 在成本效益上优于/劣于 B)

class KnowledgeDepth(Enum):
    """知识稳定性分类 (用于时间衰减)"""
    STATIC = "static"      # 底层架构、物理参数、技术定义 (衰减极慢)
    DYNAMIC = "dynamic"    # 市场预测、良率动态、股价波动 (标准衰减)

@dataclass
class RelationshipCandidate:
    """关系候选"""
    source_eid: str
    target_eid: str
    rel_type: RelationType
    confidence: float
    observation_time: int   # Unix 时间戳
    evidence: str           # 证据文本
    knowledge_depth: KnowledgeDepth = KnowledgeDepth.DYNAMIC  # 知识深度分类
    temporal_tag: str = ""  # 如 "valid_from: 2025-Q1"
    
class TopologyEngine:
    def __init__(self, record_manager, neo4j_uri=None, neo4j_auth=None, api_timeout: int = 120):
        self.record_manager = record_manager
        self.api_timeout = api_timeout

        # 从环境变量读取 Neo4j 配置（可选，失败时只记录警告）
        self.neo4j_driver = None
        if neo4j_uri is None:
            neo4j_uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
        
        if neo4j_auth is None:
            neo4j_user = os.getenv("NEO4J_USER", "neo4j")
            neo4j_password = os.getenv("NEO4J_PASSWORD")
            if neo4j_password:
                neo4j_auth = (neo4j_user, neo4j_password)
            else:
                neo4j_auth = None
        
        # 尝试连接 Neo4j（失败时只记录警告，不抛异常）
        if neo4j_auth:
            try:
                self.neo4j_driver = GraphDatabase.driver(neo4j_uri, auth=neo4j_auth)
                # 测试连接
                with self.neo4j_driver.session() as session:
                    session.run("RETURN 1")
                print("✅ Neo4j 连接成功")
            except Exception as e:
                import logging
                logger = logging.getLogger(__name__)
                logger.warning(f"⚠️  Neo4j 连接失败: {e}")
                logger.warning("   extract_relationships_from_text 仍可独立运行，但无法写入 Neo4j")
                self.neo4j_driver = None
        else:
            import logging
            logger = logging.getLogger(__name__)
            logger.warning("⚠️  未配置 NEO4J_PASSWORD，Neo4j 功能将不可用")
            logger.warning("   extract_relationships_from_text 仍可独立运行，但无法写入 Neo4j")
        
        # 从环境变量读取 API Key
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("未找到 ANTHROPIC_API_KEY 环境变量")

        self.client = anthropic.Anthropic(api_key=api_key, timeout=api_timeout)
        
        # 预定义核心拓扑模板
        self.core_templates = self._load_core_templates()
        
        # 验证所有使用的关系类型都在枚举中定义
        self._validate_relation_types()
    
    def _validate_relation_types(self):
        """
        验证核心模板中使用的所有关系类型都在 RelationType 枚举中定义
        防止 AttributeError
        """
        defined_types = set(RelationType.__members__.keys())
        used_types = set()
        
        # 收集所有使用的关系类型
        for category, relations in self.core_templates.items():
            for source_eid, target_eid, rel_type in relations:
                if isinstance(rel_type, RelationType):
                    used_types.add(rel_type.name)
                else:
                    # 如果是字符串，尝试转换为 RelationType
                    try:
                        rel_type_enum = RelationType(rel_type)
                        used_types.add(rel_type_enum.name)
                    except (ValueError, AttributeError):
                        print(f"⚠️  警告: 在 {category} 中使用了无效的关系类型: {rel_type}")
        
        # 检查是否有未定义的类型
        missing_types = used_types - defined_types
        if missing_types:
            raise AttributeError(
                f"以下关系类型在核心模板中使用但未在 RelationType 枚举中定义: {missing_types}\n"
                f"已定义的类型: {sorted(defined_types)}\n"
                f"请添加缺失的类型或修正模板中的引用。"
            )
        
        print(f"✅ 关系类型验证通过: 所有 {len(used_types)} 个使用的关系类型都已正确定义")
    
    def _load_core_templates(self) -> Dict:
        """
        加载核心关系模板 (从 align.cypher 第8节迁移)
        覆盖：NVIDIA/AMD/Google/Amazon/Huawei 产品关系、存储供应链、代工技术等
        """
        return {
            # 8.1 NVIDIA 产品关系
            "nvidia_products": [
                ("NVDA_US", "PROD_H200", RelationType.DEVELOPED),
                ("NVDA_US", "PROD_BLACKWELL", RelationType.DEVELOPED),
                ("NVDA_US", "PROD_VERARUBIN", RelationType.DEVELOPED),  # Vera Rubin
            ],
            
            # 8.2 AMD 产品关系
            "amd_products": [
                ("AMD_US", "PROD_MI300", RelationType.DEVELOPED),
                ("AMD_US", "PROD_MI500", RelationType.DEVELOPED),
                ("AMD_US", "PROD_HELIOS", RelationType.DEVELOPED),
            ],
            
            # 8.3 Google / Amazon AI 芯片
            "hyperscaler_chips": [
                ("GOOGL_US", "PROD_TPU", RelationType.DEVELOPED),
                ("AMZN_US", "PROD_TRAINIUM3", RelationType.DEVELOPED),
            ],
            
            # 8.4 Huawei AI 芯片
            "huawei_ai": [
                ("ORG_HUAWEI", "PROD_ASCEND910C", RelationType.DEVELOPED),
            ],
            
            # 8.5 存储技术供应链 (SK Hynix / Samsung / Micron → HBM)
            "memory_supply_chain": [
                ("000660_KS", "TECH_HBM", RelationType.SUPPLIES),      # SK Hynix
                ("000660_KS", "TECH_HBM4", RelationType.DEVELOPED),    # SK Hynix 开发 HBM4
                ("005930_KS", "TECH_HBM", RelationType.SUPPLIES),      # Samsung
                ("MU_US", "TECH_HBM", RelationType.SUPPLIES),          # Micron
            ],
            
            # 8.6 CoWoS 供应链 (TSMC 提供，NVIDIA/AMD 使用)
            "cowos_ecosystem": [
                ("TSM_US", "TECH_COWOS", RelationType.MANUFACTURES),
                ("NVDA_US", "TECH_COWOS", RelationType.USES_TECHNOLOGY),
                ("AMD_US", "TECH_COWOS", RelationType.USES_TECHNOLOGY),
            ],
            
            # 8.7 EUV 设备供应 (ASML 垄断，TSMC/Samsung 使用)
            "euv_supply": [
                ("ASML_US", "TECH_EUV", RelationType.MANUFACTURES),
                ("TSM_US", "TECH_EUV", RelationType.USES_TECHNOLOGY),
                ("005930_KS", "TECH_EUV", RelationType.USES_TECHNOLOGY),
            ],
            
            # 8.8 AI 模型开发关系
            "ai_models": [
                ("ORG_OPENAI", "LLM_CHATGPT", RelationType.DEVELOPED),
                ("BABA_US", "LLM_QWEN", RelationType.DEVELOPED),
                ("ORG_BYTEDANCE", "LLM_DOUBAO", RelationType.DEVELOPED),
                ("GOOGL_US", "LLM_GEMINI", RelationType.DEVELOPED),
            ],
            
            # 8.9 光模块供应链 (InnoLight → 800G/1.6T)
            "optical_transceivers": [
                ("300308_SZ", "PROD_800G", RelationType.MANUFACTURES),   # InnoLight
                ("300308_SZ", "PROD_1_6T", RelationType.MANUFACTURES),
            ],
            
            # 8.10 AI 基础设施关系
            "ai_infrastructure": [
                ("NVDA_US", "CONCEPT_AI_DC", RelationType.ENABLES),
                ("TSM_US", "CONCEPT_AI_SEMI", RelationType.ENABLES),
                ("DELL_US", "PROD_AI_SERVER", RelationType.MANUFACTURES),
                ("SMCI_US", "PROD_AI_SERVER", RelationType.MANUFACTURES),
            ],
            
            # 8.11 核能供应链 (Cameco 生产铀 → AI DC 消耗)
            "nuclear_supply": [
                ("CCJ_US", "COMM_URANIUM", RelationType.MANUFACTURES),    # Cameco
                ("CEG_US", "COMM_URANIUM", RelationType.CONSUMES),        # Constellation Energy
                ("COMM_URANIUM", "CONCEPT_AI_DC", RelationType.ENABLES),  # 铀为AI DC供电
            ],
            
            # 8.12 西部数据 (WDC) 与 SanDisk 关系（根据项目规则 SNDK → WDC）
            "wdc_storage": [
                ("WDC_US", "TECH_NAND", RelationType.MANUFACTURES),
                ("WDC_US", "TECH_ESSD", RelationType.MANUFACTURES),      # eSSD
            ]
        }
    
    def extract_relationships_from_text(
        self, 
        text: str, 
        known_eids: List[str],
        eid_mapping: Optional[Dict[str, str]] = None
    ) -> List[RelationshipCandidate]:
        """
        从研报文本中自动抽取关系
        
        Args:
            text: 研报段落
            known_eids: 当前已注册的实体 EID 列表
            eid_mapping: 可选的名称到 EID 映射字典（格式：{"Google": "GOOGL_US", "英伟达": "NVDA_US"}）
        
        Returns:
            提取的关系候选列表
        """
        # 构建 EID 映射说明字符串（用于 Prompt）
        eid_mapping_str = ""
        if eid_mapping:
            mapping_items = [f"{name} → {eid}" for name, eid in list(eid_mapping.items())[:30]]
            eid_mapping_str = "\n".join(mapping_items)
        
        # 构建已知 EID 列表字符串
        known_eids_str = ', '.join(known_eids[:50])
        
        prompt = f"""你是金融知识图谱关系抽取专家。请从以下文本中识别实体间的关系。

**文本**:
{text}

**已知实体 EID 列表**:
{known_eids_str}

**实体名称到 EID 映射参考** (用于隐式实体对齐):
{eid_mapping_str if eid_mapping_str else "无额外映射信息"}

**强制映射字典（必须遵守）**:
- Google、谷歌 → GOOGL_US
- 英伟达、Nvidia、NVIDIA → NVDA_US

**重要：隐式实体对齐规则**
如果文本中提到的实体名称（如 "Google"、"英伟达"、"NVIDIA"）不在上述 EID 列表中，请根据语义将其映射到列表中最匹配的 EID：
- 公司名称 → 查找对应的公司 EID（如 "Google" → "GOOGL_US", "NVIDIA" → "NVDA_US"）
- 产品名称 → 查找对应的产品 EID（如 "TPU v7" → "PROD_TPU_V7", "GB200" → "PROD_GB200"）
- 技术术语 → 查找对应的技术 EID（如 "HBM" → "TECH_HBM", "CoWoS" → "TECH_COWOS"）

**对齐示例**:
- 文本提到 "Google TPU v7" → 映射到 "PROD_TPU_V7" (如果存在) 或 "GOOGL_US" (如果产品 EID 不存在)
- 文本提到 "英伟达" 或 "NVIDIA" → 映射到 "NVDA_US"
- 文本提到 "HBM" 或 "High Bandwidth Memory" → 映射到 "TECH_HBM"

**任务**:
1. 识别文本中提到的实体对
2. 执行隐式实体对齐：将文本中的名称映射到最匹配的 EID
3. 判断它们之间的关系类型
4. 提取支持该关系的证据文本
5. 判断知识深度分类 (STATIC 或 DYNAMIC)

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
    "observation_time": 1768478400,
    "evidence": "NVIDIA 推出 H200 Tensor Core GPU",
    "knowledge_depth": "STATIC",
    "temporal_tag": "2024-Q4"
  }}
]

如果无法识别任何关系,返回空数组 []。
只返回 JSON,不要任何其他文字。"""

        response = self.client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )

        raw_response = (response.content[0].text or "").strip()
        cleaned = _clean_json_text(raw_response)

        # 使用正则提取 JSON 数组，避免 ```json ... ``` 等 Markdown 导致解析失败
        match = re.search(r'\[\s*\{.*\}\s*\]', cleaned, re.DOTALL)
        json_str = match.group(0) if match else cleaned

        try:
            results = json.loads(json_str)
        except json.JSONDecodeError as e:
            logger.error("JSON 解析失败: %s", e)
            print("[dynamic_topology] JSON 解析失败，raw_response 前1000字符:\n" + (raw_response[:1000] or ""))
            return []
        except Exception as e:
            logger.error("关系抽取解析异常: %s", e)
            print("[dynamic_topology] 解析异常，raw_response 前1000字符:\n" + (raw_response[:1000] or ""))
            return []

        candidates = []
        for r in (results if isinstance(results, list) else []):
            try:
                rel_type = RelationType(r["rel_type"])
            except (ValueError, KeyError):
                logger.warning("无效的关系类型: %s, 跳过该关系", r.get("rel_type", "N/A"))
                continue

            # 防御性: knowledge_depth 统一 .upper() 后映射
            kd_raw = str(r.get("knowledge_depth", "DYNAMIC")).strip().upper()
            if kd_raw in ("STATIC", "DYNAMIC"):
                knowledge_depth = KnowledgeDepth[kd_raw]
            else:
                logger.warning("无效的 knowledge_depth: %s, 默认为 DYNAMIC", kd_raw)
                knowledge_depth = KnowledgeDepth.DYNAMIC

            # 防御性: observation_time 强制执行 int()
            try:
                observation_time = int(r.get("observation_time") or 0)
            except (TypeError, ValueError):
                observation_time = 0

            candidates.append(RelationshipCandidate(
                source_eid=str(r.get("source_eid", "")),
                target_eid=str(r.get("target_eid", "")),
                rel_type=rel_type,
                confidence=float(r.get("confidence", 0)),
                observation_time=observation_time,
                evidence=str(r.get("evidence", "")),
                knowledge_depth=knowledge_depth,
                temporal_tag=str(r.get("temporal_tag", ""))
            ))
        return candidates
    
    def apply_core_topology(self):
        """
        将预定义核心拓扑写入 Neo4j (Phase 2: EID-driven with entity ensurance)

        改进:
        1. 先确保所有涉及的 Entity 节点存在 (MERGE by EID)
        2. 再创建关系
        """
        if not self.neo4j_driver:
            import logging
            logger = logging.getLogger(__name__)
            logger.warning("⚠️  Neo4j 未连接，跳过核心拓扑写入")
            return

        with self.neo4j_driver.session() as session:
            # Phase 1: 收集所有涉及的 EID
            all_eids = set()
            for category, relations in self.core_templates.items():
                for source_eid, target_eid, rel_type in relations:
                    all_eids.add(source_eid)
                    all_eids.add(target_eid)

            # Phase 2: 确保所有 Entity 节点存在 (使用 RecordManager 映射)
            for eid in all_eids:
                # 查询 RecordManager 获取 canonical_name
                canonical_name = None
                if self.record_manager:
                    cursor = self.record_manager.conn.execute(
                        "SELECT canonical_name FROM entity_registry WHERE eid = ?",
                        (eid,)
                    )
                    result = cursor.fetchone()
                    if result:
                        canonical_name = result[0]

                # MERGE Entity node (EID-driven)
                session.run("""
                    MERGE (e:Entity {eid: $eid})
                    ON CREATE SET
                        e.canonical_name = $canonical_name,
                        e.created_at = timestamp(),
                        e.source = 'core_topology'
                    ON MATCH SET
                        e.updated_at = timestamp()
                """, eid=eid, canonical_name=canonical_name or eid)

            # Phase 3: 创建关系
            for category, relations in self.core_templates.items():
                for source_eid, target_eid, rel_type in relations:
                    session.run(f"""
                        MATCH (s:Entity {{eid: $source}})
                        MATCH (t:Entity {{eid: $target}})
                        MERGE (s)-[r:{rel_type.value}]->(t)
                        SET r.core_topology = true,
                            r.last_verified = datetime()
                    """, source=source_eid, target=target_eid)

        print("✅ 核心拓扑已应用 (EID-driven)")
    
    def incremental_update(self, candidates: List[RelationshipCandidate]):
        """
        增量更新拓扑 (研报驱动)
        
        策略:
        1. 如果关系已存在,更新 confidence 和 evidence
        2. 如果是新关系,创建并标记为 research_driven
        3. 如果 confidence < 0.7,标记为待审核
        """
        if not self.neo4j_driver:
            import logging
            logger = logging.getLogger(__name__)
            logger.warning("⚠️  Neo4j 未连接，跳过增量更新")
            return
        
        with self.neo4j_driver.session() as session:
            for cand in candidates:
                # 检查是否已存在
                result = session.run(f"""
                    MATCH (s {{eid: $source}})-[r:{cand.rel_type.value}]->(t {{eid: $target}})
                    RETURN r.confidence as conf
                """, source=cand.source_eid, target=cand.target_eid)
                
                existing = result.single()
                
                if existing:
                    # 更新已有关系
                    old_conf = existing["conf"] or 0
                    new_conf = max(old_conf, cand.confidence)  # 取最高置信度
                    session.run(f"""
                        MATCH (s {{eid: $source}})-[r:{cand.rel_type.value}]->(t {{eid: $target}})
                        SET r.confidence = $conf,
                            r.last_updated = datetime(),
                            r.evidence = r.evidence + ' | ' + $evidence
                    """, source=cand.source_eid, target=cand.target_eid, 
                        conf=new_conf, evidence=cand.evidence)
                else:
                    # 创建新关系
                    status = "verified" if cand.confidence >= 0.7 else "pending_review"
                    session.run(f"""
                        MATCH (s {{eid: $source}})
                        MATCH (t {{eid: $target}})
                        CREATE (s)-[r:{cand.rel_type.value}]->(t)
                        SET r.confidence = $conf,
                            r.evidence = $evidence,
                            r.temporal_tag = $temporal,
                            r.research_driven = true,
                            r.status = $status,
                            r.created_at = datetime()
                    """, source=cand.source_eid, target=cand.target_eid,
                        conf=cand.confidence, evidence=cand.evidence,
                        temporal=cand.temporal_tag, status=status)
        
        print(f"✅ 增量更新完成: {len(candidates)} 条关系")
    
    def handle_state_transition(self, eid: str, old_state: str, new_state: str):
        """
        处理实体状态转换 (如 Rubin 从 "研发中" → "量产中")
        
        策略: 自动更新所有相关关系的 temporal_tag
        """
        if not self.neo4j_driver:
            import logging
            logger = logging.getLogger(__name__)
            logger.warning("⚠️  Neo4j 未连接，跳过状态转换")
            return
        
        with self.neo4j_driver.session() as session:
            # 更新实体本身
            session.run("""
                MATCH (e {eid: $eid})
                SET e.state = $new_state,
                    e.state_history = coalesce(e.state_history, []) + 
                        [{old: $old_state, new: $new_state, timestamp: datetime()}]
            """, eid=eid, old_state=old_state, new_state=new_state)
            
            # 更新所有关联关系的时态标签
            session.run("""
                MATCH (e {eid: $eid})-[r]-()
                WHERE r.temporal_tag CONTAINS 'development'
                SET r.temporal_tag = 'production_ready_from:' + toString(datetime())
            """, eid=eid)
        
        print(f"✅ 状态转换完成: {eid} {old_state} → {new_state}")


# ============= 使用示例 =============
if __name__ == "__main__":
    from record_manager import RecordManager
    
    manager = RecordManager()
    engine = TopologyEngine(
        record_manager=manager,
        neo4j_uri="bolt://localhost:7687",
        neo4j_auth=("neo4j", "your_password")
    )
    
    # 步骤1: 应用核心拓扑
    engine.apply_core_topology()
    
    # 步骤2: 处理新研报
    research_text = """
    NVIDIA 最新发布的 Rubin 架构将于 2026 年量产,采用 TSMC 的 2nm 工艺。
    该架构将搭载第五代 HBM (HBM4),由 SK Hynix 独家供应。
    相比前代 Blackwell,Rubin 的算力提升 3 倍。
    """
    
    known_eids = ["NVDA_US", "PROD_RUBIN", "TSM_US", "TECH_HBM4", "000660_KS", "PROD_BLACKWELL"]
    
    # 步骤3: 自动抽取关系
    candidates = engine.extract_relationships_from_text(research_text, known_eids)
    
    # 步骤4: 增量更新
    engine.incremental_update(candidates)
    
    # 步骤5: 处理状态转换
    engine.handle_state_transition(
        eid="PROD_RUBIN",
        old_state="研发中",
        new_state="量产中"
    )
