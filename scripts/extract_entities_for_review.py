"""
实体提取审查脚本 - 从 Neo4j 和 Supabase 中提取所有公司/实体名称
生成 Markdown 格式的审查清单，便于人工对齐

功能：
1. 从 Neo4j 提取 Company/Entity 节点
2. 从 Supabase 提取 metadata 中的 entities/target 标签
3. 与 master_entities.json 比对，标记已存在的实体
4. 生成 entity_review_list.md 审查文件
"""
import os
import json
import logging
import re
from typing import Dict, List, Set, Tuple, Any, Optional
from pathlib import Path
from datetime import datetime
from collections import Counter
from dotenv import load_dotenv

# 加载环境变量
env_paths = [Path(__file__).parent.parent / ".env", Path(__file__).parent.parent.parent / ".env"]
for env_path in env_paths:
    if env_path.exists():
        try:
            load_dotenv(dotenv_path=env_path, override=False)
        except:
            pass
load_dotenv(override=False)

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 路径配置
PROJECT_ROOT = Path(__file__).parent.parent
MASTER_ENTITIES_PATH = PROJECT_ROOT / "config" / "master_entities.json"
OUTPUT_PATH = PROJECT_ROOT / "entity_review_list.md"


class MasterEntitiesLookup:
    """Master Entities 查找器"""
    
    def __init__(self, filepath: Path = MASTER_ENTITIES_PATH):
        self.filepath = filepath
        self.entities: Dict[str, Dict] = {}  # name -> entity info
        self.all_names: Set[str] = set()  # 所有名称（包括别名）的小写形式
        self._load()
    
    def _load(self):
        """加载 master_entities.json"""
        if not self.filepath.exists():
            logger.warning(f"Master entities 文件不存在: {self.filepath}")
            return
        
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            for company in data.get("companies", []):
                ticker = company.get("ticker", "").upper()
                name = company.get("name", "")
                full_name = company.get("full_name", "")
                aliases = company.get("aliases", [])
                
                # 存储主实体
                self.entities[name.lower()] = {
                    "ticker": ticker,
                    "name": name,
                    "full_name": full_name,
                    "aliases": aliases
                }
                
                # 收集所有名称变体
                self.all_names.add(name.lower())
                self.all_names.add(ticker.lower())
                if full_name:
                    self.all_names.add(full_name.lower())
                for alias in aliases:
                    self.all_names.add(alias.lower())
            
            logger.info(f"加载了 {len(self.entities)} 个主实体，{len(self.all_names)} 个名称变体")
            
        except Exception as e:
            logger.error(f"加载 master entities 失败: {e}")
    
    def is_known(self, name: str) -> bool:
        """检查名称是否已知"""
        return name.lower() in self.all_names
    
    def get_canonical(self, name: str) -> Optional[Dict]:
        """获取标准实体信息"""
        name_lower = name.lower()
        
        # 直接匹配
        if name_lower in self.entities:
            return self.entities[name_lower]
        
        # 别名匹配
        for entity_name, info in self.entities.items():
            if name_lower == info["ticker"].lower():
                return info
            if name_lower in [a.lower() for a in info.get("aliases", [])]:
                return info
        
        return None


class Neo4jExtractor:
    """Neo4j 实体提取器"""
    
    def __init__(self):
        self.uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
        self.user = os.getenv("NEO4J_USER", "neo4j")
        self.password = os.getenv("NEO4J_PASSWORD", "")
        self.driver = None
    
    def connect(self) -> bool:
        """连接 Neo4j"""
        try:
            from neo4j import GraphDatabase
            self.driver = GraphDatabase.driver(self.uri, auth=(self.user, self.password))
            # 验证连接
            with self.driver.session() as session:
                session.run("RETURN 1")
            logger.info(f"Neo4j 连接成功: {self.uri}")
            return True
        except ImportError:
            logger.warning("neo4j 包未安装，跳过 Neo4j 提取")
            return False
        except Exception as e:
            logger.warning(f"Neo4j 连接失败: {e}")
            return False
    
    def close(self):
        """关闭连接"""
        if self.driver:
            self.driver.close()
            logger.info("Neo4j 连接已关闭")
    
    def extract_entities(self) -> List[Dict[str, Any]]:
        """
        提取所有 Company/Entity 节点
        
        Returns:
            实体列表，每个元素包含 name, label, relation_count
        """
        if not self.driver:
            return []
        
        entities = []
        
        try:
            with self.driver.session() as session:
                # 查询 Company 和 Entity 节点
                query = """
                MATCH (n)
                WHERE n:Company OR n:Entity OR n:Organization OR n:COMPANY OR n:ENTITY
                OPTIONAL MATCH (n)-[r]-()
                WITH n, count(r) as rel_count
                RETURN 
                    n.name as name,
                    labels(n) as labels,
                    rel_count as relation_count
                ORDER BY rel_count DESC
                """
                
                result = session.run(query)
                
                for record in result:
                    name = record.get("name")
                    if name:
                        entities.append({
                            "name": name,
                            "labels": record.get("labels", []),
                            "relation_count": record.get("relation_count", 0),
                            "source": "Neo4j"
                        })
                
                logger.info(f"从 Neo4j 提取了 {len(entities)} 个实体")
                
        except Exception as e:
            logger.error(f"Neo4j 实体提取失败: {e}")
        
        return entities


class SupabaseExtractor:
    """Supabase (PostgreSQL) 实体提取器"""
    
    def __init__(self):
        self.database_url = os.getenv("DATABASE_URL", "")
        if self.database_url.startswith("postgres://"):
            self.database_url = self.database_url.replace("postgres://", "postgresql://", 1)
        self.engine = None
    
    def connect(self) -> bool:
        """连接 Supabase"""
        try:
            from sqlalchemy import create_engine
            self.engine = create_engine(self.database_url, pool_size=5, max_overflow=10)
            # 验证连接
            with self.engine.connect() as conn:
                conn.execute("SELECT 1")
            logger.info("Supabase 连接成功")
            return True
        except Exception as e:
            logger.error(f"Supabase 连接失败: {e}")
            return False
    
    def close(self):
        """关闭连接"""
        if self.engine:
            self.engine.dispose()
            logger.info("Supabase 连接已关闭")
    
    def extract_entities(self) -> List[Dict[str, Any]]:
        """
        从 metadata 中提取 entities/target 标签
        
        Returns:
            实体列表，每个元素包含 name, field, count
        """
        if not self.engine:
            return []
        
        entities = []
        entity_counter: Counter = Counter()
        
        try:
            from sqlalchemy import text
            
            with self.engine.connect() as conn:
                # 查询所有 metadata
                query = text("""
                    SELECT cmetadata FROM langchain_pg_embedding
                    WHERE cmetadata IS NOT NULL
                """)
                
                result = conn.execute(query)
                total_rows = 0
                
                for row in result:
                    total_rows += 1
                    metadata = row[0]
                    
                    if not isinstance(metadata, dict):
                        try:
                            metadata = json.loads(metadata) if isinstance(metadata, str) else {}
                        except:
                            continue
                    
                    # 提取 entities 字段
                    if "entities" in metadata:
                        entities_data = metadata["entities"]
                        if isinstance(entities_data, list):
                            for ent in entities_data:
                                if isinstance(ent, dict):
                                    name = ent.get("name") or ent.get("entity") or ent.get("text")
                                    if name:
                                        entity_counter[("entities", str(name))] += 1
                                elif isinstance(ent, str):
                                    entity_counter[("entities", ent)] += 1
                        elif isinstance(entities_data, str):
                            entity_counter[("entities", entities_data)] += 1
                    
                    # 提取 target 字段
                    if "target" in metadata:
                        target = metadata["target"]
                        if isinstance(target, str) and target:
                            entity_counter[("target", target)] += 1
                        elif isinstance(target, list):
                            for t in target:
                                if isinstance(t, str) and t:
                                    entity_counter[("target", t)] += 1
                    
                    # 提取 ticker 字段
                    if "ticker" in metadata:
                        ticker = metadata["ticker"]
                        if isinstance(ticker, str) and ticker:
                            entity_counter[("ticker", ticker.upper())] += 1
                    
                    # 提取 company 字段
                    if "company" in metadata:
                        company = metadata["company"]
                        if isinstance(company, str) and company:
                            entity_counter[("company", company)] += 1
                    
                    # 提取 source 中可能包含的公司名
                    if "source" in metadata:
                        source = metadata["source"]
                        if isinstance(source, str):
                            # 尝试从文件名提取公司名
                            match = re.search(r'([A-Z]{2,5})[-_]', source)
                            if match:
                                entity_counter[("source_ticker", match.group(1))] += 1
                
                logger.info(f"扫描了 {total_rows} 条向量记录")
                
                # 转换为列表
                for (field, name), count in entity_counter.most_common():
                    entities.append({
                        "name": name,
                        "field": field,
                        "count": count,
                        "source": "Supabase"
                    })
                
                logger.info(f"从 Supabase 提取了 {len(entities)} 个唯一实体")
                
        except Exception as e:
            logger.error(f"Supabase 实体提取失败: {e}")
            import traceback
            traceback.print_exc()
        
        return entities


class EntityReviewGenerator:
    """实体审查报告生成器"""
    
    def __init__(self, output_path: Path = OUTPUT_PATH):
        self.output_path = output_path
        self.master_lookup = MasterEntitiesLookup()
        self.neo4j_extractor = Neo4jExtractor()
        self.supabase_extractor = SupabaseExtractor()
    
    def extract_all(self) -> Tuple[List[Dict], List[Dict]]:
        """提取所有实体"""
        neo4j_entities = []
        supabase_entities = []
        
        # Neo4j 提取
        if self.neo4j_extractor.connect():
            try:
                neo4j_entities = self.neo4j_extractor.extract_entities()
            finally:
                self.neo4j_extractor.close()
        
        # Supabase 提取
        if self.supabase_extractor.connect():
            try:
                supabase_entities = self.supabase_extractor.extract_entities()
            finally:
                self.supabase_extractor.close()
        
        return neo4j_entities, supabase_entities
    
    def merge_and_dedupe(
        self,
        neo4j_entities: List[Dict],
        supabase_entities: List[Dict]
    ) -> List[Dict]:
        """合并并去重实体"""
        merged: Dict[str, Dict] = {}
        
        # 处理 Neo4j 实体
        for ent in neo4j_entities:
            name = ent["name"]
            key = name.lower().strip()
            
            if key not in merged:
                merged[key] = {
                    "name": name,
                    "sources": set(),
                    "neo4j_count": 0,
                    "supabase_count": 0,
                    "labels": set(),
                    "fields": set()
                }
            
            merged[key]["sources"].add("Neo4j")
            merged[key]["neo4j_count"] += ent.get("relation_count", 1)
            if "labels" in ent:
                merged[key]["labels"].update(ent["labels"])
        
        # 处理 Supabase 实体
        for ent in supabase_entities:
            name = ent["name"]
            key = name.lower().strip()
            
            if key not in merged:
                merged[key] = {
                    "name": name,
                    "sources": set(),
                    "neo4j_count": 0,
                    "supabase_count": 0,
                    "labels": set(),
                    "fields": set()
                }
            
            merged[key]["sources"].add("Supabase")
            merged[key]["supabase_count"] += ent.get("count", 1)
            if "field" in ent:
                merged[key]["fields"].add(ent["field"])
        
        # 转换为列表并排序
        result = []
        for key, data in merged.items():
            total_weight = data["neo4j_count"] + data["supabase_count"]
            
            # 检查是否已在 master entities 中
            is_known = self.master_lookup.is_known(data["name"])
            canonical_info = self.master_lookup.get_canonical(data["name"])
            
            result.append({
                "name": data["name"],
                "sources": ", ".join(sorted(data["sources"])),
                "neo4j_count": data["neo4j_count"],
                "supabase_count": data["supabase_count"],
                "total_weight": total_weight,
                "labels": ", ".join(sorted(data["labels"])) if data["labels"] else "-",
                "fields": ", ".join(sorted(data["fields"])) if data["fields"] else "-",
                "is_known": is_known,
                "canonical_name": canonical_info["name"] if canonical_info else "",
                "canonical_ticker": canonical_info["ticker"] if canonical_info else ""
            })
        
        # 按权重排序（未知实体优先，然后按权重降序）
        result.sort(key=lambda x: (x["is_known"], -x["total_weight"]))
        
        return result
    
    def generate_markdown(self, entities: List[Dict]) -> str:
        """生成 Markdown 报告"""
        lines = []
        
        # 标题和元信息
        lines.append("# 待对齐实体清单")
        lines.append("")
        lines.append(f"> 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append(f"> 总计实体: {len(entities)} 个")
        
        known_count = sum(1 for e in entities if e["is_known"])
        unknown_count = len(entities) - known_count
        lines.append(f"> 已知实体: {known_count} 个 | 待审查实体: {unknown_count} 个")
        lines.append("")
        
        # 说明
        lines.append("## 使用说明")
        lines.append("")
        lines.append("1. **已知状态**: ✅ 表示该实体已在 `master_entities.json` 中定义")
        lines.append("2. **待填写列**: 对于未知实体，请填写 `建议标准名` 和 `建议 Ticker`")
        lines.append("3. **权重**: 数值越大表示该实体在数据库中出现频率越高，优先处理")
        lines.append("4. **来源**: Neo4j 表示图数据库，Supabase 表示向量数据库")
        lines.append("")
        
        # 未知实体表格
        unknown_entities = [e for e in entities if not e["is_known"]]
        if unknown_entities:
            lines.append("## 待审查实体（未在 master_entities.json 中）")
            lines.append("")
            lines.append("| 序号 | 原始名称 | 来源库 | 权重 | 字段/标签 | 建议标准名 (待填写) | 建议 Ticker (待填写) |")
            lines.append("|------|----------|--------|------|-----------|---------------------|---------------------|")
            
            for idx, ent in enumerate(unknown_entities[:500], 1):  # 限制前 500 条
                name = ent["name"].replace("|", "\\|")  # 转义表格分隔符
                sources = ent["sources"]
                weight = ent["total_weight"]
                labels = ent["labels"] if ent["labels"] != "-" else ent["fields"]
                
                lines.append(f"| {idx} | {name} | {sources} | {weight} | {labels} | | |")
            
            if len(unknown_entities) > 500:
                lines.append("")
                lines.append(f"> ⚠️ 仅显示前 500 条，共 {len(unknown_entities)} 条待审查实体")
        
        lines.append("")
        
        # 已知实体表格
        known_entities = [e for e in entities if e["is_known"]]
        if known_entities:
            lines.append("## 已存在实体（已在 master_entities.json 中）")
            lines.append("")
            lines.append("| 序号 | 原始名称 | 来源库 | 权重 | 标准名 | Ticker | 状态 |")
            lines.append("|------|----------|--------|------|--------|--------|------|")
            
            for idx, ent in enumerate(known_entities[:200], 1):  # 限制前 200 条
                name = ent["name"].replace("|", "\\|")
                sources = ent["sources"]
                weight = ent["total_weight"]
                canonical_name = ent["canonical_name"]
                canonical_ticker = ent["canonical_ticker"]
                
                lines.append(f"| {idx} | {name} | {sources} | {weight} | {canonical_name} | {canonical_ticker} | ✅ 已存在 |")
            
            if len(known_entities) > 200:
                lines.append("")
                lines.append(f"> ℹ️ 仅显示前 200 条，共 {len(known_entities)} 条已知实体")
        
        lines.append("")
        
        # 统计摘要
        lines.append("## 统计摘要")
        lines.append("")
        lines.append("### 按来源统计")
        lines.append("")
        
        neo4j_only = sum(1 for e in entities if e["sources"] == "Neo4j")
        supabase_only = sum(1 for e in entities if e["sources"] == "Supabase")
        both = sum(1 for e in entities if "Neo4j" in e["sources"] and "Supabase" in e["sources"])
        
        lines.append(f"- 仅 Neo4j: {neo4j_only}")
        lines.append(f"- 仅 Supabase: {supabase_only}")
        lines.append(f"- 两者皆有: {both}")
        lines.append("")
        
        # 高频实体
        lines.append("### 高频实体 Top 20")
        lines.append("")
        lines.append("| 排名 | 实体名称 | 总权重 | 状态 |")
        lines.append("|------|----------|--------|------|")
        
        top_entities = sorted(entities, key=lambda x: x["total_weight"], reverse=True)[:20]
        for idx, ent in enumerate(top_entities, 1):
            name = ent["name"].replace("|", "\\|")
            weight = ent["total_weight"]
            status = "✅ 已知" if ent["is_known"] else "❓ 待审查"
            lines.append(f"| {idx} | {name} | {weight} | {status} |")
        
        lines.append("")
        lines.append("---")
        lines.append("")
        lines.append("*此文件由 `extract_entities_for_review.py` 自动生成*")
        
        return "\n".join(lines)
    
    def run(self):
        """执行提取和生成"""
        logger.info("=" * 60)
        logger.info("开始实体提取审查流程")
        logger.info("=" * 60)
        
        # 提取实体
        logger.info("步骤 1/3: 从数据库提取实体...")
        neo4j_entities, supabase_entities = self.extract_all()
        
        logger.info(f"  - Neo4j: {len(neo4j_entities)} 个实体")
        logger.info(f"  - Supabase: {len(supabase_entities)} 个实体")
        
        # 合并去重
        logger.info("步骤 2/3: 合并去重实体...")
        merged_entities = self.merge_and_dedupe(neo4j_entities, supabase_entities)
        logger.info(f"  - 合并后: {len(merged_entities)} 个唯一实体")
        
        # 生成报告
        logger.info("步骤 3/3: 生成 Markdown 报告...")
        markdown_content = self.generate_markdown(merged_entities)
        
        # 写入文件
        with open(self.output_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        
        logger.info(f"报告已生成: {self.output_path}")
        logger.info("=" * 60)
        logger.info("实体提取审查完成!")
        logger.info("=" * 60)
        
        # 输出摘要
        known_count = sum(1 for e in merged_entities if e["is_known"])
        unknown_count = len(merged_entities) - known_count
        
        print("\n" + "=" * 50)
        print("📊 实体提取摘要")
        print("=" * 50)
        print(f"  总实体数: {len(merged_entities)}")
        print(f"  ✅ 已知实体: {known_count}")
        print(f"  ❓ 待审查实体: {unknown_count}")
        print(f"\n  📄 输出文件: {self.output_path}")
        print("=" * 50)


def main():
    """主函数"""
    generator = EntityReviewGenerator()
    generator.run()


if __name__ == "__main__":
    main()
