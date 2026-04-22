"""
增量同步调度器: 实现"只处理新增,但不丢失旧关联"的闭环
架构: MD File → RecordManager (索引服务器) → TopologyEngine → Neo4j
"""

import hashlib
import json
import os
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Set, Optional, Tuple
from dataclasses import dataclass, asdict
from record_manager import RecordManager, EntityRecord
from dynamic_topology import TopologyEngine
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# 加载环境变量
load_dotenv()

@dataclass
class SyncState:
    """同步状态记录"""
    last_sync_timestamp: str
    processed_hashes: Set[str]  # 已处理实体的哈希集合
    total_entities: int
    total_relationships: int

class IncrementalSyncScheduler:
    def __init__(
        self,
        md_path: str = "entity_review_list.md",
        state_path: str = "sync_state.json"
    ):
        self.md_path = Path(md_path)
        self.state_path = Path(state_path)
        self.record_manager = RecordManager()
        
        # TopologyEngine 会从环境变量读取 Neo4j 配置
        self.topology_engine = TopologyEngine(
            record_manager=self.record_manager
        )
        
        # 初始化 DeepSeek LLM（用于实体去重判断）
        deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")
        deepseek_base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
        
        if deepseek_api_key:
            # DeepSeek 使用 JSON 模式
            self.llm = ChatOpenAI(
                model="deepseek-chat",
                api_key=deepseek_api_key,
                base_url=deepseek_base_url,
                temperature=0,
                model_kwargs={"response_format": {"type": "json_object"}}
            )
        else:
            print("⚠️  警告: 未找到 DEEPSEEK_API_KEY，实体去重功能将不可用")
            self.llm = None
        
        self.sync_state = self._load_sync_state()
    
    def _load_sync_state(self) -> SyncState:
        """加载上次同步状态"""
        if self.state_path.exists():
            with open(self.state_path, 'r') as f:
                data = json.load(f)
                return SyncState(
                    last_sync_timestamp=data["last_sync_timestamp"],
                    processed_hashes=set(data["processed_hashes"]),
                    total_entities=data["total_entities"],
                    total_relationships=data["total_relationships"]
                )
        else:
            return SyncState(
                last_sync_timestamp="1970-01-01T00:00:00",
                processed_hashes=set(),
                total_entities=0,
                total_relationships=0
            )
    
    def _save_sync_state(self):
        """保存同步状态"""
        with open(self.state_path, 'w') as f:
            json.dump({
                "last_sync_timestamp": self.sync_state.last_sync_timestamp,
                "processed_hashes": list(self.sync_state.processed_hashes),
                "total_entities": self.sync_state.total_entities,
                "total_relationships": self.sync_state.total_relationships
            }, f, indent=2)
    
    def _parse_md_entities(self) -> List[Dict]:
        """
        解析 entity_review_list.md - 标准 Markdown 表格格式
        
        支持两种表格格式:
        1. 待审查实体: | 序号 | 原始名称 | 来源库 | 权重 | 字段/标签 | ...
        2. 已存在实体: | 序号 | 原始名称 | 来源库 | 权重 | 标准名 | Ticker | 状态 |
        """
        import re
        
        entities = []
        current_section = None
        
        with open(self.md_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        for i, line in enumerate(lines):
            line = line.strip()
            
            # 识别章节
            if "## 待审查实体" in line:
                current_section = "pending"
                continue
            elif "## 已存在实体" in line:
                current_section = "existing"
                continue
            
            # 跳过表头和分隔符
            if line.startswith("| 序号") or line.startswith("|---"):
                continue
            
            # 解析表格行
            if line.startswith("|") and current_section:
                # 分割表格单元格
                cells = [cell.strip() for cell in line.split("|")[1:-1]]
                
                if len(cells) < 4:
                    continue
                
                try:
                    seq_num = int(cells[0]) if cells[0].isdigit() else 0
                    name = cells[1]
                    source = cells[2]
                    weight = int(cells[3]) if cells[3].isdigit() else 0
                    
                    if not name or name == "":
                        continue
                    
                    entity = {
                        "name": name,
                        "names": [name],
                        "source": source,
                        "weight": weight,
                        "section": current_section
                    }
                    
                    # 待审查实体
                    if current_section == "pending":
                        entity["status"] = "❓ 待审查"
                        if len(cells) >= 6:
                            suggested_name = cells[5].strip()
                            suggested_ticker = cells[6].strip() if len(cells) >= 7 else ""
                            if suggested_name:
                                entity["suggested_canonical"] = suggested_name
                            if suggested_ticker:
                                entity["suggested_ticker"] = suggested_ticker
                    
                    # 已存在实体
                    elif current_section == "existing":
                        if len(cells) >= 7:
                            canonical_name = cells[4].strip()
                            ticker = cells[5].strip()
                            status = cells[6].strip()
                            
                            entity["canonical_name"] = canonical_name
                            entity["ticker"] = ticker
                            entity["status"] = status
                            
                            # 添加别名
                            if canonical_name:
                                entity["names"].append(canonical_name)
                            if ticker:
                                entity["names"].append(ticker)
                    
                    entities.append(entity)
                    
                except (ValueError, IndexError) as e:
                    # 跳过解析失败的行
                    continue
        
        return entities
    
    def _compute_entity_hash(self, entity: Dict) -> str:
        """
        计算实体的内容哈希 (用于检测变更)
        包含：名称、权重、状态、规范名、ticker
        """
        hash_components = [
            entity.get('name', ''),
            str(entity.get('weight', 0)),
            entity.get('status', ''),
            entity.get('canonical_name', ''),
            entity.get('ticker', ''),
            '|'.join(sorted(entity.get('names', [])))
        ]
        content = '|'.join(hash_components)
        return hashlib.sha256(content.encode()).hexdigest()[:16]
    
    def run_incremental_sync(self) -> Dict:
        """
        执行增量同步
        
        流程:
        1. 解析 MD 文件,识别新增/变更实体
        2. 分类处理：已存在实体（Hash校验）、待审查实体（LLM处理）
        3. 通过 RecordManager 注册新实体
        4. 通过 TopologyEngine 抽取关系
        5. 更新同步状态
        
        Returns:
            同步统计信息
        """
        print(f"🚀 开始增量同步 (上次: {self.sync_state.last_sync_timestamp})")
        
        # 步骤1: 解析 MD 文件
        all_entities = self._parse_md_entities()
        print(f"📄 解析到 {len(all_entities)} 个实体")
        
        # 步骤2: 按状态分类
        existing_entities = [e for e in all_entities if e.get('status') == '✅ 已存在']
        pending_entities = [e for e in all_entities if e.get('status') == '❓ 待审查']
        
        print(f"  ✅ 已存在: {len(existing_entities)}")
        print(f"  ❓ 待审查: {len(pending_entities)}")
        
        # 步骤3: 处理已存在实体（仅Hash校验）
        verified_count = 0
        hash_changed_count = 0
        
        for entity in existing_entities:
            entity_hash = self._compute_entity_hash(entity)
            
            if entity_hash in self.sync_state.processed_hashes:
                verified_count += 1
            else:
                # Hash变化，可能是数据更新
                print(f"🔄 检测到变更: {entity['name']}")
                hash_changed_count += 1
                self.sync_state.processed_hashes.add(entity_hash)
        
        print(f"✅ 已存在实体校验完成: {verified_count} 条一致, {hash_changed_count} 条变更")
        
        # 步骤4: 处理待审查实体（识别新增和变更）
        new_pending = []
        updated_pending = []
        
        for entity in pending_entities:
            entity_hash = self._compute_entity_hash(entity)
            
            if entity_hash not in self.sync_state.processed_hashes:
                new_pending.append(entity)
                self.sync_state.processed_hashes.add(entity_hash)
            else:
                # Hash存在但内容可能有变化（如添加了建议标准名）
                updated_pending.append(entity)
        
        print(f"🆕 新增待审查实体: {len(new_pending)}")
        print(f"🔄 更新待审查实体: {len(updated_pending)}")
        
        # 步骤5: 批量注册新的待审查实体到 RecordManager
        registered_records: List[EntityRecord] = []
        
        for i, entity in enumerate(new_pending):
            # 构建上下文信息
            context_parts = [
                f"来源: {entity.get('source', 'Unknown')}",
                f"权重: {entity.get('weight', 0)}",
            ]
            if entity.get('suggested_canonical'):
                context_parts.append(f"建议标准名: {entity['suggested_canonical']}")
            if entity.get('suggested_ticker'):
                context_parts.append(f"建议Ticker: {entity['suggested_ticker']}")
            
            context = " | ".join(context_parts)
            
            # 如果有建议的 ticker，强制使用
            force_eid = None
            if entity.get('suggested_ticker'):
                ticker = entity['suggested_ticker']
                # 尝试构建 EID (如 TSMC → TSM_US)
                if ticker and not any(c in ticker for c in [' ', '.', '-']):
                    force_eid = f"{ticker}_US"  # 简单启发式
            
            record = self.record_manager.register_entity(
                source_id=f"review_pending:{i}",
                names=entity["names"],
                context=context,
                force_eid=force_eid
            )
            registered_records.append(record)
            
            # 每50条输出进度
            if (i + 1) % 50 == 0:
                print(f"  已处理 {i + 1}/{len(new_pending)}")
        
        print(f"✅ 待审查实体注册完成: {len(registered_records)} 条")
        
        # 步骤6: 生成 Neo4j Cypher (仅新增部分)
        # 获取源文件名
        source_file = self.md_path.name if isinstance(self.md_path, Path) else str(self.md_path)
        cypher_statements = self._generate_upsert_cypher(registered_records, source_file=source_file)
        
        # 步骤7: 执行 Cypher
        if cypher_statements:
            self._execute_cypher_batch(cypher_statements)
        
        # 步骤8: 抽取关系 (仅对新增待审查实体，已存在实体跳过)
        total_relationships = 0
        known_eids = [r.eid for r in registered_records]
        
        for entity in new_pending[:100]:  # 限制前100条进行关系抽取（避免API成本过高）
            if "name" not in entity or not entity["name"]:
                continue
            
            # 使用实体名称和权重构建简单上下文
            simple_context = f"{entity['name']} (权重: {entity.get('weight', 0)}, 来源: {entity.get('source', 'Unknown')})"
            
            candidates = self.topology_engine.extract_relationships_from_text(
                text=simple_context,
                known_eids=known_eids
            )
            
            if candidates:
                self.topology_engine.incremental_update(candidates)
                total_relationships += len(candidates)
        
        print(f"✅ 关系抽取完成: {total_relationships} 条")
        
        # 步骤9: 更新同步状态
        self.sync_state.last_sync_timestamp = datetime.now().isoformat()
        self.sync_state.total_entities += len(new_pending)
        self.sync_state.total_relationships += total_relationships
        self._save_sync_state()
        
        return {
            "existing_verified": verified_count,
            "existing_changed": hash_changed_count,
            "new_pending": len(new_pending),
            "updated_pending": len(updated_pending),
            "new_relationships": total_relationships,
            "total_entities": self.sync_state.total_entities,
            "timestamp": self.sync_state.last_sync_timestamp
        }
    
    def _find_similar_entities(self, entity_name: str, top_k: int = 3) -> List[Dict[str, str]]:
        """
        在 Neo4j 中查找与给定实体名相似的实体
        
        Args:
            entity_name: 要查找的实体名称
            top_k: 返回最相似的 Top K 个实体
            
        Returns:
            相似实体列表，每个元素包含 {'name': ..., 'eid': ..., 'canonical_name': ...}
        """
        similar_entities = []
        
        try:
            with self.topology_engine.neo4j_driver.session() as session:
                # 使用模糊匹配查询相似实体
                # 策略1: 精确匹配（大小写不敏感）
                # 策略2: 包含匹配（entity_name 包含在现有名称中，或现有名称包含在 entity_name 中）
                # 策略3: 相似度匹配（使用 Levenshtein 距离，但 Neo4j 需要 APOC）
                
                query = """
                MATCH (n:Entity)
                WHERE 
                    toLower(n.name) = toLower($name)
                    OR toLower(n.canonical_name) = toLower($name)
                    OR toLower(n.name) CONTAINS toLower($name)
                    OR toLower($name) CONTAINS toLower(n.name)
                    OR toLower(n.canonical_name) CONTAINS toLower($name)
                    OR toLower($name) CONTAINS toLower(n.canonical_name)
                RETURN DISTINCT 
                    n.name AS name,
                    n.eid AS eid,
                    COALESCE(n.canonical_name, n.name) AS canonical_name
                LIMIT $top_k
                """
                
                result = session.run(query, name=entity_name, top_k=top_k)
                
                for record in result:
                    similar_entities.append({
                        'name': record['name'],
                        'eid': record['eid'],
                        'canonical_name': record['canonical_name']
                    })
        
        except Exception as e:
            print(f"⚠️ 查询相似实体失败: {e}")
        
        return similar_entities
    
    def _check_entity_same_via_llm(self, current_name: str, similar_entities: List[Dict[str, str]]) -> Optional[Dict[str, str]]:
        """
        使用 DeepSeek API 判断当前实体名与数据库中相似实体是否指向同一个金融实体
        
        Args:
            current_name: 当前解析到的实体名
            similar_entities: 数据库中相似的实体列表（Top 3）
            
        Returns:
            如果判断为同一实体，返回匹配的实体信息（包含 eid），否则返回 None
        """
        if not self.llm:
            print(f"⚠️  LLM 未初始化，跳过实体去重检查: {current_name}")
            return None
        
        if not similar_entities:
            return None
        
        # 构建提示词
        similar_names = [e['canonical_name'] for e in similar_entities]
        prompt = f"""你是一个金融实体识别专家。请判断以下实体名称是否指向同一个金融实体。

当前实体名: {current_name}

数据库中已存在的相似实体:
{chr(10).join([f"{i+1}. {name} (EID: {e['eid']})" for i, (name, e) in enumerate(zip(similar_names, similar_entities))])}

请分析这些名称是否指向同一个金融实体。考虑以下因素：
1. 公司全称 vs 简称（如 "NVIDIA" vs "Nvidia" vs "NVDA"）
2. 产品名称 vs 公司名称（如 "HBM" vs "High Bandwidth Memory"）
3. 缩写 vs 全称（如 "TSMC" vs "Taiwan Semiconductor Manufacturing Company"）
4. 不同语言表示（如 "台积电" vs "TSMC"）

请以 JSON 格式返回结果：
{{
    "is_same_entity": true/false,
    "matched_eid": "匹配的实体EID（如果is_same_entity为true）",
    "reason": "判断理由（简短说明）"
}}

只返回 JSON，不要其他文字。"""
        
        try:
            response = self.llm.invoke(prompt)
            content = response.content.strip()
            
            # 提取 JSON（可能被 Markdown 代码块包裹）
            import re
            json_match = re.search(r'\{.*\}', content, re.DOTALL)
            if json_match:
                content = json_match.group()
            
            result = json.loads(content)
            
            if result.get('is_same_entity', False):
                matched_eid = result.get('matched_eid')
                reason = result.get('reason', '')
                
                # 找到匹配的实体
                matched_entity = next(
                    (e for e in similar_entities if e['eid'] == matched_eid),
                    similar_entities[0] if similar_entities else None
                )
                
                if matched_entity:
                    print(f"✅ 实体去重: '{current_name}' 与 '{matched_entity['canonical_name']}' 是同一实体 ({reason})")
                    return matched_entity
            
            return None
        
        except Exception as e:
            print(f"⚠️  LLM 判断失败: {e}")
            return None
    
    def _escape_cypher_string(self, text: str) -> str:
        """转义 Cypher 字符串中的特殊字符"""
        if not text:
            return ""
        # 转义单引号
        text = text.replace("'", "\\'")
        # 转义反斜杠
        text = text.replace("\\", "\\\\")
        return text
    
    def _validate_cypher_syntax(self, statement: str) -> bool:
        """
        校验 Cypher 语句语法
        
        检查项:
        1. 必须包含 MERGE 或 MATCH（不允许裸 CREATE）
        2. 必须以分号结尾
        3. 不包含危险操作（DELETE, DROP, DETACH）
        4. 引号匹配
        """
        stmt = statement.strip()
        
        # 检查1: 必须包含 MERGE 或 MATCH（允许 MATCH + SET 用于更新现有节点）
        if "MERGE" not in stmt.upper() and "MATCH" not in stmt.upper():
            print(f"⚠️ 语法警告: 语句未使用 MERGE 或 MATCH: {stmt[:50]}...")
            return False
        
        # 检查2: 必须以分号结尾
        if not stmt.endswith(";"):
            print(f"⚠️ 语法警告: 语句缺少分号: {stmt[:50]}...")
            return False
        
        # 检查3: 禁止危险操作
        dangerous_keywords = ["DELETE", "DROP", "DETACH DELETE", "REMOVE"]
        for keyword in dangerous_keywords:
            if keyword in stmt.upper():
                print(f"❌ 语法错误: 禁止使用 {keyword}")
                return False
        
        # 检查4: 引号匹配
        single_quote_count = stmt.count("'") - stmt.count("\\'")
        if single_quote_count % 2 != 0:
            print(f"⚠️ 语法警告: 单引号不匹配")
            return False
        
        return True
    
    def _generate_upsert_cypher(self, records: List[EntityRecord], source_file: str = None) -> List[str]:
        """
        为新实体生成 Cypher UPSERT 语句（符合 align.cypher 规范）
        
        规范:
        1. 使用 MERGE 而非 CREATE
        2. 每条语句以分号结尾
        3. 转义特殊字符
        4. 遵循 align.cypher 的格式
        5. 强制添加 source_file 属性
        6. 在写入前检查是否存在相似实体，如果 AI 判断为同一实体，则更新现有节点
        """
        statements = []
        
        # 如果没有指定 source_file，使用默认的 md_path 文件名
        if source_file is None:
            source_file = self.md_path.name if isinstance(self.md_path, Path) else str(self.md_path)
        
        file_name_escaped = self._escape_cypher_string(source_file)
        
        merged_count = 0
        created_count = 0
        
        for record in records:
            # 步骤1: 查询数据库中是否存在相似实体
            similar_entities = self._find_similar_entities(record.canonical_name, top_k=3)
            
            # 步骤2: 如果找到相似实体，使用 LLM 判断是否同一实体
            matched_entity = None
            if similar_entities:
                matched_entity = self._check_entity_same_via_llm(record.canonical_name, similar_entities)
            
            # 转义字符串
            canonical = self._escape_cypher_string(record.canonical_name)
            timestamp = self._escape_cypher_string(record.sync_timestamp)
            
            if matched_entity:
                # 步骤3: 如果判断为同一实体，使用现有节点的 EID 进行 MERGE 更新
                existing_eid = self._escape_cypher_string(matched_entity['eid'])
                existing_canonical = self._escape_cypher_string(matched_entity['canonical_name'])
                
                # 更新现有节点（添加新信息，但不覆盖已有信息）
                stmt = f"""MATCH (m:Entity {{eid: '{existing_eid}'}})
SET m.canonical_name = COALESCE(m.canonical_name, '{canonical}'),
    m.sync_timestamp = '{timestamp}',
    m.confidence = CASE 
        WHEN m.confidence IS NULL THEN {record.confidence}
        ELSE m.confidence
    END,
    m.source_file = COALESCE(m.source_file, '{file_name_escaped}');"""
                
                if self._validate_cypher_syntax(stmt):
                    statements.append(stmt)
                    merged_count += 1
                    print(f"  🔄 合并实体: '{record.canonical_name}' → 现有节点 '{existing_canonical}' (EID: {existing_eid})")
            else:
                # 步骤4: 如果是新实体，创建新节点
                eid = self._escape_cypher_string(record.eid)
                
                # 主实体 MERGE（遵循 align.cypher 格式）
                stmt = f"""MERGE (m:Entity:Company {{eid: '{eid}'}})
SET m.canonical_name = '{canonical}',
    m.sync_timestamp = '{timestamp}',
    m.confidence = {record.confidence},
    m.source_file = '{file_name_escaped}';"""
                
                if self._validate_cypher_syntax(stmt):
                    statements.append(stmt)
                    created_count += 1
            
            # 别名 ALIAS_OF 关系
            # 确定使用的 EID（如果是合并的实体，使用现有 EID）
            if matched_entity:
                eid = self._escape_cypher_string(matched_entity['eid'])
            else:
                eid = self._escape_cypher_string(record.eid)
            
            for alias in record.aliases[1:]:  # 跳过第一个 (canonical_name)
                alias_escaped = self._escape_cypher_string(alias)
                
                # 使用 MATCH + MERGE 模式（符合 align.cypher）
                # 强制添加 source_file 属性
                stmt = f"""MATCH (m:Entity {{eid: '{eid}'}})
MERGE (alias:Entity {{name: '{alias_escaped}'}})
ON CREATE SET alias.source_file = '{file_name_escaped}'
ON MATCH SET alias.source_file = '{file_name_escaped}'
WITH m, alias
MERGE (alias)-[:ALIAS_OF]->(m);"""
                
                if self._validate_cypher_syntax(stmt):
                    statements.append(stmt)
        
        print(f"📊 Cypher 生成统计: 合并 {merged_count} 个实体，创建 {created_count} 个新实体")
        return statements
    
    def _execute_cypher_batch(self, statements: List[str]):
        """批量执行 Cypher 语句（使用 TopologyEngine 的连接）"""
        executed = 0
        failed = 0
        
        with self.topology_engine.neo4j_driver.session() as session:
            for i, stmt in enumerate(statements):
                try:
                    session.run(stmt)
                    executed += 1
                except Exception as e:
                    print(f"⚠️ Cypher 执行失败 (第 {i} 条): {e}")
                    print(f"   语句: {stmt[:100]}...")
                    failed += 1
        
        print(f"✅ Cypher 执行完成: {executed} 条成功, {failed} 条失败")
    
    def run_full_resync(self):
        """全量重新同步 (用于修复数据)"""
        print("⚠️ 启动全量重新同步...")
        
        # 清空同步状态
        self.sync_state = SyncState(
            last_sync_timestamp="1970-01-01T00:00:00",
            processed_hashes=set(),
            total_entities=0,
            total_relationships=0
        )
        
        # 清空 RecordManager
        self.record_manager.conn.execute("DELETE FROM entity_registry")
        self.record_manager.conn.commit()
        
        # 重新执行增量同步
        return self.run_incremental_sync()


# ============= 使用示例 =============
if __name__ == "__main__":
    scheduler = IncrementalSyncScheduler()
    
    # 首次运行或增量更新
    stats = scheduler.run_incremental_sync()
    
    print("\n📊 同步统计:")
    print(f"  新增实体: {stats['new_entities']}")
    print(f"  新增关系: {stats['new_relationships']}")
    print(f"  累计实体: {stats['total_entities']}")
    print(f"  同步时间: {stats['timestamp']}")
    
    # 如果需要全量重新同步 (慎用!)
    # scheduler.run_full_resync()
