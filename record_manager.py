"""
RecordManager: 金融实体的身份仲裁层
职责: 在任何数据入库前,强制分配全局唯一 EID
"""

import hashlib
import sqlite3
import os
import json
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

@dataclass
class EntityRecord:
    """实体身份记录"""
    source_id: str          # 如 "review:42" 或 "report:2025Q1:88"
    entity_hash: str        # SHA256(标准化名称)
    eid: str                # 全局唯一标识符
    canonical_name: str     # 首选名称
    aliases: List[str]      # 所有别名
    sync_timestamp: str     # 最后同步时间
    confidence: float       # 身份确定性评分 (0-1)

class RecordManager:
    def __init__(self, db_path: str = "entity_identity.db"):
        self.conn = sqlite3.connect(db_path)
        self._init_schema()
        
        # 从环境变量读取 DeepSeek API Key（仅 DeepSeek）
        deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")
        
        if deepseek_api_key:
            # 使用 DeepSeek
            base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
            self.llm = ChatOpenAI(
                model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
                api_key=deepseek_api_key,
                base_url=base_url,
                temperature=0,
                model_kwargs={"response_format": {"type": "json_object"}}  # JSON Mode
            )
            print("✅ 使用 DeepSeek API")
        else:
            raise ValueError("未找到 DEEPSEEK_API_KEY 环境变量")
        
    def _init_schema(self):
        """创建索引表 + FTS5 虚拟表 (Phase 3)"""
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS entity_registry (
                source_id TEXT NOT NULL,
                entity_hash TEXT NOT NULL,
                eid TEXT NOT NULL,
                canonical_name TEXT NOT NULL,
                aliases TEXT,  -- JSON数组
                sync_timestamp TEXT,
                confidence REAL,
                metadata TEXT,  -- JSON存储额外信息
                PRIMARY KEY (source_id, entity_hash),
                UNIQUE(eid)
            )
        """)
        self.conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_hash ON entity_registry(entity_hash)
        """)
        self.conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_eid ON entity_registry(eid)
        """)

        # Phase 3: 创建 FTS5 虚拟表（用于因果邻近搜索）
        self.conn.execute("""
            CREATE VIRTUAL TABLE IF NOT EXISTS entity_fts USING fts5(
                eid UNINDEXED,
                canonical_name,
                aliases,
                tokenize = 'porter unicode61'
            )
        """)
        
    def _normalize_name(self, name: str) -> str:
        """名称标准化: 移除空格/标点,转小写"""
        import re
        normalized = re.sub(r'[^\w]', '', name.lower())
        # 特殊处理股票代码
        if '.' in name:  # 如 "2330.TW"
            normalized = name.upper()
        return normalized
    
    def _compute_hash(self, names: List[str]) -> str:
        """计算实体哈希: 对所有别名排序后联合哈希"""
        normalized = sorted([self._normalize_name(n) for n in names])
        combined = '|'.join(normalized)
        return hashlib.sha256(combined.encode()).hexdigest()[:16]
    
    def _llm_resolve_eid(self, names: List[str], context: str = "") -> Tuple[str, float]:
        """
        使用 LLM 智能分配 EID（使用 DeepSeek SDK）
        
        策略:
        1. 如果是已知公司,返回规范代码 (如 TSM_US)
        2. 如果是新产品/概念,生成 PROD_xxx 或 CONCEPT_xxx
        3. 返回置信度评分
        
        注意: 使用 JSON Mode 确保返回结构化 JSON
        """
        prompt = f"""你是金融实体标识符分配专家。请为以下实体分配全局唯一的 EID。

**输入实体名称列表**: {names}
**上下文**: {context[:500] if context else "无"}

**分配规则**:
1. 公司实体: 使用 "TICKER_EXCHANGE" 格式 (如 TSM_US, 005930_KS)
2. 产品/技术: 使用 "PROD_NAME" 或 "TECH_NAME" (如 PROD_H200, TECH_HBM)
3. 概念: 使用 "CONCEPT_NAME" (如 CONCEPT_AI_AGENT)
4. 人物: 使用 "PERSON_LASTNAME" (如 PERSON_POWELL)
5. 地理: 使用 "GEO_NAME" (如 GEO_CHINA)

**已知映射参考** (如果适用):
- TSMC / 台积电 / 2330.TW → TSM_US
- Goldman Sachs / 高盛 → GS_US
- NVIDIA / 英伟达 → NVDA_US

请以 JSON 格式返回（必须严格遵循以下格式，不要包含任何其他文字）:
{{
  "eid": "分配的EID",
  "canonical_name": "首选名称",
  "confidence": 0.95,
  "reasoning": "分配理由"
}}"""

        try:
            # 调用 LLM（已配置 JSON Mode）
            response = self.llm.invoke(prompt)
            response_text = response.content.strip()
            
            # 尝试提取 JSON（可能被 Markdown 代码块包裹）
            import re
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                response_text = json_match.group()
            
            # 解析 JSON
            try:
                result = json.loads(response_text)
                
                # 验证必需字段
                if "eid" not in result or "confidence" not in result:
                    raise ValueError(f"JSON 响应缺少必需字段: {result}")
                
                eid = result["eid"]
                confidence = float(result["confidence"])
                
                return eid, confidence
                
            except json.JSONDecodeError as e:
                # JSON 解析失败，打印原始响应用于调试
                print(f"❌ JSON 解析失败:")
                print(f"   错误信息: {e}")
                print(f"   原始响应内容:")
                print(f"   {'='*60}")
                print(response_text)
                print(f"   {'='*60}")
                raise ValueError(f"无法解析 LLM 返回的 JSON: {e}")
                
        except Exception as e:
            # 其他异常（API 调用失败等）
            print(f"❌ LLM 调用失败: {e}")
            print(f"   实体名称: {names}")
            print(f"   上下文: {context[:200] if context else '无'}")
            raise
    
    def register_entity(
        self, 
        source_id: str,
        names: List[str],
        context: str = "",
        force_eid: Optional[str] = None
    ) -> EntityRecord:
        """
        注册新实体或更新已有实体
        
        Args:
            source_id: 数据源标识
            names: 实体所有已知名称
            context: 研报文本片段,用于 LLM 理解
            force_eid: 人工强制指定的 EID (优先级最高)
        
        Returns:
            EntityRecord: 最终确定的身份记录
        """
        entity_hash = self._compute_hash(names)
        
        # 1. 检查是否已存在相同哈希的实体
        cursor = self.conn.execute(
            "SELECT eid, canonical_name, aliases, confidence FROM entity_registry WHERE entity_hash = ?",
            (entity_hash,)
        )
        existing = cursor.fetchone()
        
        if existing:
            # 已存在,直接返回
            eid, canonical, aliases_json, conf = existing
            return EntityRecord(
                source_id=source_id,
                entity_hash=entity_hash,
                eid=eid,
                canonical_name=canonical,
                aliases=json.loads(aliases_json),
                sync_timestamp=datetime.now().isoformat(),
                confidence=conf
            )
        
        # 2. 新实体: 分配 EID
        if force_eid:
            eid = force_eid
            confidence = 1.0
        else:
            eid, confidence = self._llm_resolve_eid(names, context)
        
        # 3. 检查 EID 是否已被占用 (处理冲突)
        cursor = self.conn.execute(
            "SELECT source_id, canonical_name FROM entity_registry WHERE eid = ?",
            (eid,)
        )
        conflict = cursor.fetchone()
        
        if conflict:
            # EID 冲突! 需要人工介入或自动降级
            print(f"⚠️ EID 冲突: {eid} 已被 {conflict[1]} 占用")
            # 自动降级策略: 添加后缀
            eid = f"{eid}_ALT{entity_hash[:4]}"
            confidence = 0.7
        
        # 4. 写入注册表
        self.conn.execute("""
            INSERT INTO entity_registry 
            (source_id, entity_hash, eid, canonical_name, aliases, sync_timestamp, confidence)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            source_id,
            entity_hash,
            eid,
            names[0],  # 使用第一个名称作为规范名
            json.dumps(names),
            datetime.now().isoformat(),
            confidence
        ))
        self.conn.commit()
        
        return EntityRecord(
            source_id=source_id,
            entity_hash=entity_hash,
            eid=eid,
            canonical_name=names[0],
            aliases=names,
            sync_timestamp=datetime.now().isoformat(),
            confidence=confidence
        )
    
    def get_eid_by_name(self, name: str) -> Optional[str]:
        """根据任意别名查询 EID"""
        normalized = self._normalize_name(name)
        cursor = self.conn.execute("""
            SELECT eid FROM entity_registry 
            WHERE aliases LIKE ? 
            ORDER BY confidence DESC 
            LIMIT 1
        """, (f'%{normalized}%',))
        result = cursor.fetchone()
        return result[0] if result else None
    
    def get_all_entity_mappings(self) -> Dict[str, str]:
        """
        获取所有实体的名称到 EID 映射

        Returns:
            字典，格式：{"实体名称": "EID", ...}
            包含 canonical_name 和所有别名
        """
        cursor = self.conn.execute("""
            SELECT eid, canonical_name, aliases FROM entity_registry
        """)

        mappings = {}
        for row in cursor.fetchall():
            eid = row[0]
            canonical = row[1]
            aliases_json = row[2]

            # 添加规范名映射
            if canonical:
                mappings[canonical] = eid

            # 添加所有别名映射
            if aliases_json:
                try:
                    aliases = json.loads(aliases_json)
                    for alias in aliases:
                        if alias and alias not in mappings:
                            mappings[alias] = eid
                except json.JSONDecodeError:
                    pass

        return mappings

    def sync_to_fts5(self):
        """
        Phase 3: 将 entity_registry 数据同步到 FTS5 虚拟表

        用途: 支持 NEAR 操作符的因果邻近搜索
        """
        # 清空 FTS5 表
        self.conn.execute("DELETE FROM entity_fts")

        # 从 entity_registry 同步数据
        cursor = self.conn.execute("""
            SELECT eid, canonical_name, aliases FROM entity_registry
        """)

        for row in cursor.fetchall():
            eid = row[0]
            canonical = row[1]
            aliases_json = row[2]

            # 解析别名 JSON
            aliases_text = ""
            if aliases_json:
                try:
                    aliases = json.loads(aliases_json)
                    aliases_text = " ".join(aliases)
                except json.JSONDecodeError:
                    pass

            # 插入 FTS5 表
            self.conn.execute("""
                INSERT INTO entity_fts (eid, canonical_name, aliases)
                VALUES (?, ?, ?)
            """, (eid, canonical, aliases_text))

        self.conn.commit()

    def fts5_search(self, query: str, limit: int = 10) -> List[Tuple[str, str]]:
        """
        Phase 3: 使用 FTS5 虚拟表 entity_fts 进行全文搜索，支持 NEAR 操作符。

        用于因果邻近检索（如 NEAR(TPU 成本, 5)）及 HybridRetrieverV3 的
        已注册实体命中统计（将 chunk 词条作为 query 传入，获取命中的 EID 列表）。

        Args:
            query: 搜索查询（支持 FTS5 语法，含 NEAR、引号短语等）
            limit: 返回结果数量

        Returns:
            [(eid, canonical_name), ...]，便于毫秒级实体命中反馈
        """
        cursor = self.conn.execute("""
            SELECT eid, canonical_name
            FROM entity_fts
            WHERE entity_fts MATCH ?
            ORDER BY rank
            LIMIT ?
        """, (query, limit))

        return [(row[0], row[1]) for row in cursor.fetchall()]
    
    def batch_register(self, entities: List[Dict]) -> List[EntityRecord]:
        """批量注册实体 (用于处理 entity_review_list.md)"""
        records = []
        for i, entity in enumerate(entities):
            record = self.register_entity(
                source_id=f"review:{i}",
                names=entity.get("names", [entity["name"]]),
                context=entity.get("context", ""),
                force_eid=entity.get("force_eid")
            )
            records.append(record)
        return records


# ============= 使用示例 =============
if __name__ == "__main__":
    manager = RecordManager()
    
    # 示例1: 注册台积电
    tsmc_record = manager.register_entity(
        source_id="review:1",
        names=["TSMC", "台积电", "Taiwan Semiconductor", "2330.TW", "TSM"],
        context="全球最大的晶圆代工厂"
    )
    print(f"✅ 台积电 EID: {tsmc_record.eid}")
    
    # 示例2: 注册新产品 Rubin
    rubin_record = manager.register_entity(
        source_id="report:2025Q1:88",
        names=["Rubin", "Vera Rubin", "VR200"],
        context="NVIDIA 下一代 AI 架构,预计 2026 年发布"
    )
    print(f"✅ Rubin EID: {rubin_record.eid}")
    
    # 示例3: 反查 EID
    eid = manager.get_eid_by_name("台积电")
    print(f"✅ '台积电' 对应 EID: {eid}")
    
    # 示例4: 冲突处理
    duplicate_record = manager.register_entity(
        source_id="review:999",
        names=["Goldman Sachs", "高盛", "GS"],
        force_eid="GS_US"  # 强制指定
    )
    print(f"✅ Goldman Sachs EID: {duplicate_record.eid}")
