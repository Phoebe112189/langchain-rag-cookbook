"""
Phase 4 - Step 2: Generate Topic Cluster Summaries

功能:
1. 从 Neo4j 获取大社区（成员数 > 5）
2. 为每个社区提取 Top 15 关键三元组（优先 COST_BENEFIT, COMPETITIVE_LANDSCAPE, VALUATION）
3. 使用 LLM 生成专业投研综述（资深华尔街分析师视角）
4. 创建 TopicCluster 节点并建立 REPRESENTS 关系
"""

import os
import json
import logging
from typing import Dict, List, Optional, Tuple
from neo4j import GraphDatabase
from rag.llm_factory import build_primary_llm
from dotenv import load_dotenv
from datetime import datetime

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 加载环境变量
load_dotenv()


class TopicClusterGenerator:
    """社区主题摘要生成器"""

    def __init__(self, uri: str = None, auth: tuple = None):
        """初始化连接"""
        self.uri = uri or os.getenv("NEO4J_URI", "bolt://localhost:7687")
        self.user = auth[0] if auth else os.getenv("NEO4J_USER", "neo4j")
        self.password = auth[1] if auth else os.getenv("NEO4J_PASSWORD")

        if not self.password:
            raise ValueError("未找到 NEO4J_PASSWORD 环境变量")

        self.driver = GraphDatabase.driver(self.uri, auth=(self.user, self.password))

        # 初始化 LLM（STEP 优先 + DeepSeek 回退）
        if not os.getenv("DEEPSEEK_API_KEY"):
            raise ValueError("未找到 DEEPSEEK_API_KEY")

        self.llm = build_primary_llm(
            temperature=0.3,
            json_mode_for_deepseek=True,
            deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
            deepseek_api_key=os.getenv("DEEPSEEK_API_KEY"),
            deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
        )
        logger.info("✅ 使用 DeepSeek API")

        logger.info(f"✅ Neo4j 连接成功: {self.uri}")

    def close(self):
        """关闭连接"""
        if self.driver:
            self.driver.close()
            logger.info("✅ Neo4j 连接已关闭")

    def get_large_communities(self, min_size: int = 5) -> List[Dict]:
        """
        获取大社区列表

        Args:
            min_size: 最小社区成员数

        Returns:
            [{"community_id": int, "members": [{"name": str, "type": str}, ...], "size": int}, ...]
        """
        with self.driver.session() as session:
            query = """
            MATCH (e:Entity)
            WHERE e.community_id IS NOT NULL
            WITH e.community_id AS cid, collect({name: e.name, type: e.type}) AS members
            WHERE size(members) > $min_size
            RETURN cid AS community_id, members, size(members) AS size
            ORDER BY size DESC
            """

            result = session.run(query, min_size=min_size)
            communities = [dict(record) for record in result]

            logger.info(f"📊 找到 {len(communities)} 个大社区（成员数 > {min_size}）")
            return communities

    def extract_top_relations(
        self,
        community_id: int,
        top_k: int = 15
    ) -> List[Dict]:
        """
        提取社区的 Top K 关键三元组

        优先级策略:
        1. 核心关系类型（COST_BENEFIT, COMPETITIVE_LANDSCAPE, VALUATION 等）
        2. 关系的 confidence 分数
        3. observation_time（最新优先）

        Returns:
            [{
                "source": str,
                "relation_type": str,
                "target": str,
                "confidence": float,
                "observation_time": int,
                "evidence": str
            }, ...]
        """
        with self.driver.session() as session:
            # 定义核心关系类型（投资分析优先级）
            priority_relations = [
                "COST_BENEFIT",           # 最高优先级：成本效益分析
                "COMPETITIVE_LANDSCAPE",  # 竞争格局
                "VALUATION",              # 估值
                "STOCK_RATING",           # 股票评级
                "TARGET_PRICE_FORECAST",  # 目标价
                "EQUITY_VALUATION",       # 权益估值
                "MARGIN_FORECAST",        # 毛利预测
                "REVENUE_DRIVER",         # 收入驱动
                "DEMAND_DRIVER",          # 需求驱动
                "SUPPLY_CHAIN",           # 供应链
                "TECHNOLOGY_PARTNERSHIP", # 技术合作
                "MARKET_FORECAST",        # 市场预测
                "GROWTH_FORECAST",        # 增长预测
                "FINANCIAL_FORECAST"      # 财务预测
            ]

            query = """
            MATCH (e1:Entity)-[r]->(e2:Entity)
            WHERE e1.community_id = $community_id
              AND e2.community_id = $community_id
            WITH e1, r, e2,
                 CASE type(r)
                    WHEN 'COST_BENEFIT' THEN 10
                    WHEN 'COMPETITIVE_LANDSCAPE' THEN 9
                    WHEN 'VALUATION' THEN 9
                    WHEN 'EQUITY_VALUATION' THEN 8
                    WHEN 'STOCK_RATING' THEN 8
                    WHEN 'TARGET_PRICE_FORECAST' THEN 7
                    WHEN 'MARGIN_FORECAST' THEN 7
                    WHEN 'REVENUE_DRIVER' THEN 6
                    WHEN 'DEMAND_DRIVER' THEN 6
                    WHEN 'SUPPLY_CHAIN' THEN 5
                    WHEN 'TECHNOLOGY_PARTNERSHIP' THEN 5
                    WHEN 'MARKET_FORECAST' THEN 4
                    WHEN 'GROWTH_FORECAST' THEN 4
                    WHEN 'FINANCIAL_FORECAST' THEN 4
                    ELSE 1
                 END AS priority_score,
                 coalesce(r.confidence, 0.5) AS confidence,
                 coalesce(r.observation_time, 0) AS obs_time
            RETURN
                e1.name AS source,
                type(r) AS relation_type,
                e2.name AS target,
                confidence,
                obs_time AS observation_time,
                r.evidence AS evidence,
                priority_score
            ORDER BY priority_score DESC, confidence DESC, obs_time DESC
            LIMIT $top_k
            """

            result = session.run(query, community_id=community_id, top_k=top_k)
            relations = []

            for record in result:
                relations.append({
                    "source": record["source"],
                    "relation_type": record["relation_type"],
                    "target": record["target"],
                    "confidence": record["confidence"],
                    "observation_time": record["observation_time"],
                    "evidence": record.get("evidence", "")
                })

            logger.info(f"   提取 {len(relations)} 条关键三元组（社区 {community_id}）")
            return relations

    def generate_investment_summary(
        self,
        community_id: int,
        members: List[Dict],
        relations: List[Dict]
    ) -> Dict:
        """
        生成专业投研综述

        Returns:
            {
                "topic": str,              # 核心主题（10字内）
                "thesis": str,             # 核心投资逻辑（50字）
                "consensus": [str],        # 市场共识点（3-5个要点）
                "divergence": [str],       # 观点分歧/风险点（2-3个）
                "catalysts": [str],        # 关键催化剂（2-3个）
                "time_sensitivity": str    # 时效性评估
            }
        """
        # 构建上下文
        # 处理 name 可能为 list 的情况
        member_names = []
        for m in members:
            name = m.get("name")
            if name:
                # 如果 name 是 list，取第一个元素；否则直接使用
                if isinstance(name, list):
                    member_names.append(str(name[0]) if name else "Unknown")
                else:
                    member_names.append(str(name))
        member_names = member_names[:20]
        member_summary = f"核心实体（前20）：{', '.join(member_names)}"

        relations_text = "\n".join([
            f"• [{r['relation_type']}] {r['source']} → {r['target']}"
            + (f"\n  证据: {r['evidence'][:100]}" if r.get('evidence') else "")
            + f"\n  置信度: {r['confidence']:.2f}"
            for r in relations[:15]
        ])

        # 华尔街分析师 Prompt
        prompt = f"""你是高盛科技硬件组的资深分析师，拥有 15 年半导体与 AI 供应链研究经验。
你的任务是基于以下知识图谱三元组，提炼该技术/行业簇的核心投资逻辑。

**社区信息（Community #{community_id}）:**
{member_summary}

**关键关系网络（按投资相关性排序）:**
{relations_text}

**分析要求:**
1. **拒绝平庸**: 不要输出"该领域正在快速发展"这种废话。必须指出具体的技术瓶颈、产能限制或竞争拐点。
2. **逻辑优先**: 重点关注 COST_BENEFIT、COMPETITIVE_LANDSCAPE 和估值分歧。
3. **数据驱动**: 如果三元组中提到具体数据（如"CoWoS 产能 2026Q1 增长 30%"），必须在分析中引用。
4. **时间敏感**: 如果发现观点反转（如早期看多但最新研报转空），必须标注"观点演变"。

**输出要求（严格 JSON 格式）:**
{{
  "topic": "核心主题（10字内，如'AI 芯片封装产能博弈'）",
  "thesis": "核心投资逻辑（50字，直击要害，如'HBM3E 供给受限驱动 SK Hynix 溢价，但 Micron 2026H2 追赶将压缩利润空间'）",
  "consensus": [
    "市场共识点1（具体且可验证）",
    "市场共识点2",
    "市场共识点3"
  ],
  "divergence": [
    "分歧点1（指出不同研报的矛盾结论）",
    "分歧点2"
  ],
  "catalysts": [
    "催化剂1（如'TSMC 3nm 良率突破 90%'）",
    "催化剂2"
  ],
  "time_sensitivity": "HIGH/MEDIUM/LOW（基于最新 observation_time 距今时长）"
}}

**重要**: 输出必须是有效的 JSON 对象，不要包含任何额外文字或 Markdown 格式。"""

        try:
            response = self.llm.invoke(prompt)
            response_text = response.content.strip()

            # 清理可能的 Markdown 代码块
            if response_text.startswith("```json"):
                response_text = response_text[7:].strip()
            if response_text.startswith("```"):
                response_text = response_text[3:].strip()
            if response_text.endswith("```"):
                response_text = response_text[:-3].strip()

            summary = json.loads(response_text)

            # 验证必需字段
            required_fields = ["topic", "thesis", "consensus", "divergence", "catalysts", "time_sensitivity"]
            for field in required_fields:
                if field not in summary:
                    raise ValueError(f"缺少必需字段: {field}")

            logger.info(f"   ✅ 生成投研综述: {summary['topic']}")
            return summary

        except json.JSONDecodeError as e:
            logger.error(f"   ❌ JSON 解析失败: {e}")
            logger.error(f"   原始响应: {response_text[:500]}")
            # 返回默认摘要
            return {
                "topic": "未能生成主题",
                "thesis": "LLM 响应格式错误，无法解析",
                "consensus": [],
                "divergence": [],
                "catalysts": [],
                "time_sensitivity": "UNKNOWN"
            }
        except Exception as e:
            logger.error(f"   ❌ 生成摘要失败: {e}")
            return {
                "topic": "生成失败",
                "thesis": str(e),
                "consensus": [],
                "divergence": [],
                "catalysts": [],
                "time_sensitivity": "UNKNOWN"
            }

    def create_topic_cluster_node(
        self,
        community_id: int,
        summary: Dict,
        members: List[Dict]
    ) -> int:
        """
        在 Neo4j 中创建 TopicCluster 节点

        节点属性:
        - community_id: int
        - topic: str
        - thesis: str
        - consensus: str (JSON)
        - divergence: str (JSON)
        - catalysts: str (JSON)
        - time_sensitivity: str
        - member_count: int
        - top_entities: str (JSON，前10个实体名称)
        - created_at: timestamp
        - updated_at: timestamp

        关系:
        - (TopicCluster)-[:REPRESENTS]->(Entity) 连接所有社区成员
        """
        with self.driver.session() as session:
            # 提取前10个实体名称
            top_entity_names = [m["name"] for m in members if m.get("name")][:10]

            # 创建 TopicCluster 节点
            create_query = """
            CREATE (tc:TopicCluster {
                community_id: $community_id,
                topic: $topic,
                thesis: $thesis,
                consensus: $consensus,
                divergence: $divergence,
                catalysts: $catalysts,
                time_sensitivity: $time_sensitivity,
                member_count: $member_count,
                top_entities: $top_entities,
                created_at: timestamp(),
                updated_at: timestamp()
            })
            RETURN id(tc) AS cluster_id
            """

            result = session.run(
                create_query,
                community_id=community_id,
                topic=summary["topic"],
                thesis=summary["thesis"],
                consensus=json.dumps(summary["consensus"], ensure_ascii=False),
                divergence=json.dumps(summary["divergence"], ensure_ascii=False),
                catalysts=json.dumps(summary["catalysts"], ensure_ascii=False),
                time_sensitivity=summary["time_sensitivity"],
                member_count=len(members),
                top_entities=json.dumps(top_entity_names, ensure_ascii=False)
            )

            cluster_id = result.single()["cluster_id"]

            # 创建 REPRESENTS 关系（连接所有社区成员）
            relation_query = """
            MATCH (tc:TopicCluster)
            WHERE id(tc) = $cluster_id
            MATCH (e:Entity)
            WHERE e.community_id = $community_id
            MERGE (tc)-[:REPRESENTS]->(e)
            RETURN count(e) AS connected_count
            """

            result = session.run(
                relation_query,
                cluster_id=cluster_id,
                community_id=community_id
            )

            connected_count = result.single()["connected_count"]

            logger.info(f"   ✅ 创建 TopicCluster 节点（ID: {cluster_id}，连接 {connected_count} 个实体）")
            return cluster_id

    def process_all_communities(self, min_size: int = 5, max_communities: int = 0) -> List[Dict]:
        """
        处理所有大社区并生成摘要

        Returns:
            [{"community_id": int, "cluster_id": int, "summary": Dict}, ...]
        """
        communities = self.get_large_communities(min_size=min_size)
        if max_communities and max_communities > 0:
            communities = communities[:max_communities]
        results = []

        logger.info(f"\n{'='*80}")
        logger.info(f"开始处理 {len(communities)} 个大社区...")
        logger.info(f"{'='*80}\n")

        for i, community in enumerate(communities, 1):
            community_id = community["community_id"]
            members = community["members"]
            size = community["size"]

            logger.info(f"[{i}/{len(communities)}] 处理社区 #{community_id}（{size} 个成员）")

            # 提取关键三元组
            relations = self.extract_top_relations(community_id, top_k=15)

            if not relations:
                logger.warning(f"   ⚠️  社区 {community_id} 无关系，跳过")
                continue

            # 生成投研综述
            summary = self.generate_investment_summary(
                community_id=community_id,
                members=members,
                relations=relations
            )

            # 创建 TopicCluster 节点
            cluster_id = self.create_topic_cluster_node(
                community_id=community_id,
                summary=summary,
                members=members
            )

            results.append({
                "community_id": community_id,
                "cluster_id": cluster_id,
                "summary": summary,
                "member_count": size
            })

            # 打印摘要预览
            logger.info(f"\n   📊 社区 #{community_id} 投研综述:")
            logger.info(f"   主题: {summary['topic']}")
            logger.info(f"   核心逻辑: {summary['thesis']}")
            logger.info(f"   时效性: {summary['time_sensitivity']}")
            logger.info("")

        return results

    def export_results(self, results: List[Dict], output_path: str = "topic_clusters_report.json"):
        """导出结果报告"""
        report = {
            "timestamp": datetime.now().isoformat(),
            "total_clusters": len(results),
            "clusters": results
        }

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)

        logger.info(f"✅ TopicCluster 报告已导出: {output_path}")


def main():
    """主执行流程"""
    logger.info("="*80)
    logger.info("Phase 4 - Step 2: Generate Topic Cluster Summaries")
    logger.info("="*80)

    generator = None

    try:
        # 初始化生成器
        generator = TopicClusterGenerator()

        # 处理大社区；规模与上限可配（全量图下社区数会变多）
        min_size = int(os.getenv("TOPIC_CLUSTER_MIN_SIZE", "5") or 5)
        max_communities = int(os.getenv("TOPIC_CLUSTER_MAX", "0") or 0)
        results = generator.process_all_communities(min_size=min_size, max_communities=max_communities)

        # 导出报告
        generator.export_results(results)

        # 最终统计
        logger.info("\n" + "="*80)
        logger.info("✅ Phase 4 - Step 2 完成!")
        logger.info("="*80)
        logger.info(f"总共生成 {len(results)} 个 TopicCluster 节点")
        logger.info(f"平均成员数: {sum(r['member_count'] for r in results) / len(results):.1f}")
        logger.info("\n展示第一个社区的完整摘要:")

        if results:
            first_result = results[0]
            summary = first_result["summary"]
            logger.info(f"\n社区 ID: {first_result['community_id']}")
            logger.info(f"主题: {summary['topic']}")
            logger.info(f"\n核心投资逻辑:")
            logger.info(f"  {summary['thesis']}")
            logger.info(f"\n市场共识点:")
            for j, point in enumerate(summary['consensus'], 1):
                logger.info(f"  {j}. {point}")
            logger.info(f"\n观点分歧:")
            for j, point in enumerate(summary['divergence'], 1):
                logger.info(f"  {j}. {point}")
            logger.info(f"\n关键催化剂:")
            for j, point in enumerate(summary['catalysts'], 1):
                logger.info(f"  {j}. {point}")
            logger.info(f"\n时效性评估: {summary['time_sensitivity']}")

        logger.info("\n" + "="*80)

    except Exception as e:
        logger.error(f"❌ 执行失败: {e}", exc_info=True)
        raise

    finally:
        if generator:
            generator.close()


if __name__ == "__main__":
    main()
