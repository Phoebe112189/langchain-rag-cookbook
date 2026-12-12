"""
Phase 4 - Step 1: Graph Community Detection using Neo4j GDS Leiden Algorithm

功能:
1. 创建内存图投影（包含所有 Entity 节点和核心投资关系）
2. 运行 Leiden 聚类算法
3. 将 community_id 写回 Neo4j Entity 节点
4. 输出社区统计信息

核心关系类型:
- COST_BENEFIT (成本效益对比)
- COMPETES_WITH (竞争关系)
- SUPPLIES (供应链)
- MANUFACTURES (制造)
- INVESTS_IN (投资)
- USES_TECHNOLOGY (技术使用)
"""

import os
import logging
from typing import Dict, List, Optional
from neo4j import GraphDatabase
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


class CommunityDetector:
    """Neo4j GDS 社区检测引擎"""

    def __init__(self, uri: str = None, auth: tuple = None):
        """初始化 Neo4j 连接"""
        self.uri = uri or os.getenv("NEO4J_URI", "bolt://localhost:7687")
        self.user = auth[0] if auth else os.getenv("NEO4J_USER", "neo4j")
        self.password = auth[1] if auth else os.getenv("NEO4J_PASSWORD")

        if not self.password:
            raise ValueError("未找到 NEO4J_PASSWORD 环境变量")

        self.driver = GraphDatabase.driver(self.uri, auth=(self.user, self.password))
        self.graph_name = "entity-investment-graph"

        logger.info(f"✅ Neo4j 连接成功: {self.uri}")

    def close(self):
        """关闭连接"""
        if self.driver:
            self.driver.close()
            logger.info("✅ Neo4j 连接已关闭")

    def check_gds_availability(self) -> str:
        """检查 GDS 插件是否可用"""
        with self.driver.session() as session:
            result = session.run("RETURN gds.version() AS version")
            version = result.single()["version"]
            logger.info(f"✅ Neo4j GDS 版本: {version}")
            return version

    def get_graph_statistics(self) -> Dict:
        """获取图统计信息（执行前）"""
        with self.driver.session() as session:
            # 统计节点数
            result = session.run("MATCH (e:Entity) RETURN count(e) AS node_count")
            node_count = result.single()["node_count"]

            # 统计关系数（与 create_graph_projection 投影配置一致的关系类型）
            core_relations = [
                "STOCK_RATING", "TARGET_PRICE_FORECAST", "DEMAND_DRIVER",
                "MACRO_FORECAST", "EQUITY_VALUATION", "REVENUE_DRIVER",
                "FINANCIAL_FORECAST", "PRICE_FORECAST", "SECTOR_RATING",
                "MARKET_FORECAST", "GROWTH_FORECAST", "PRODUCT_LAUNCH",
                "PRICING_TREND", "MARKET_OUTLOOK", "SHIPMENT_FORECAST",
                "SUPPLY_CHAIN", "TECHNOLOGY_PARTNERSHIP", "COMPETITIVE_LANDSCAPE",
                "INVESTMENT", "STRATEGIC_PARTNERSHIP",
                # Graph Hop 检索候选（确保统计覆盖）
                "COST_BENEFIT", "COMPETES_WITH", "SUPPLIES",
                "MANUFACTURES", "USES_TECHNOLOGY", "FORECAST_METRIC",
                "RATING_ACTION",
            ]
            # 去重
            core_relations = list(dict.fromkeys(core_relations))

            relation_stats = {}
            total_relations = 0

            for rel_type in core_relations:
                query = f"MATCH ()-[r:`{rel_type}`]->() RETURN count(r) AS count"
                result = session.run(query)
                count = result.single()["count"]
                relation_stats[rel_type] = count
                total_relations += count

            stats = {
                "node_count": node_count,
                "total_relations": total_relations,
                "relation_breakdown": relation_stats
            }

            logger.info(f"📊 图统计: {node_count} 个节点, {total_relations} 条核心关系")
            return stats

    def drop_existing_graph(self):
        """删除已存在的内存图投影"""
        with self.driver.session() as session:
            try:
                session.run(f"CALL gds.graph.drop('{self.graph_name}', false)")
                logger.info(f"🗑️  已删除旧图投影: {self.graph_name}")
            except Exception as e:
                if "does not exist" in str(e):
                    logger.info(f"ℹ️  图投影不存在，跳过删除")
                else:
                    logger.warning(f"⚠️  删除图投影失败: {e}")

    def create_graph_projection(self) -> Dict:
        """
        创建内存图投影

        策略:
        - 节点: 所有 Entity 节点
        - 关系: 核心投资关系（无向化处理，因为社区检测需要无向图）
        - 关系权重: 使用 confidence 作为权重（默认 1.0）

        Returns:
            投影统计信息
        """
        logger.info("🚀 开始创建内存图投影...")

        # 定义核心投资关系（用于社区检测）
        # 基于实际 Neo4j 数据的 Top 关系类型
        core_relations = [
            "STOCK_RATING",              # 股票评级
            "TARGET_PRICE_FORECAST",     # 目标价预测
            "DEMAND_DRIVER",             # 需求驱动因素
            "MACRO_FORECAST",            # 宏观预测
            "EQUITY_VALUATION",          # 股权估值
            "REVENUE_DRIVER",            # 收入驱动因素
            "FINANCIAL_FORECAST",        # 财务预测
            "PRICE_FORECAST",            # 价格预测
            "SECTOR_RATING",             # 行业评级
            "MARKET_FORECAST",           # 市场预测
            "GROWTH_FORECAST",           # 增长预测
            "PRODUCT_LAUNCH",            # 产品发布
            "PRICING_TREND",             # 定价趋势
            "MARKET_OUTLOOK",            # 市场展望
            "SHIPMENT_FORECAST",         # 出货预测
            "SUPPLY_CHAIN",              # 供应链
            "TECHNOLOGY_PARTNERSHIP",    # 技术合作
            "COMPETITIVE_LANDSCAPE",     # 竞争格局
            "INVESTMENT",                # 投资
            "STRATEGIC_PARTNERSHIP",     # 战略合作
            # Graph Hop 检索候选（确保投影覆盖）
            "COST_BENEFIT",              # 成本效益对比
            "COMPETES_WITH",             # 竞争关系
            "SUPPLIES",                  # 供应链
            "MANUFACTURES",              # 制造
            "USES_TECHNOLOGY",           # 技术使用
            "FORECAST_METRIC",           # 预测指标
            "RATING_ACTION",             # 评级行为
        ]

        with self.driver.session() as session:
            # 构建 GDS 投影查询
            # 使用 Native Projection with wildcard relationships
            # 所有关系类型都设置为 UNDIRECTED
            # 为每个关系类型动态生成配置
            rel_config = {}
            for rel_type in core_relations:
                rel_config[rel_type] = {
                    "orientation": "UNDIRECTED",
                    "properties": {
                        "weight": {
                            "property": "confidence",
                            "defaultValue": 1.0
                        }
                    }
                }

            projection_query = f"""
            CALL gds.graph.project(
                $graphName,
                'Entity',
                $relConfig
            )
            YIELD
                graphName,
                nodeCount,
                relationshipCount,
                projectMillis
            RETURN graphName, nodeCount, relationshipCount, projectMillis
            """

            result = session.run(
                projection_query,
                graphName=self.graph_name,
                relConfig=rel_config
            )
            record = result.single()

            stats = {
                "graph_name": record["graphName"],
                "node_count": record["nodeCount"],
                "relationship_count": record["relationshipCount"],
                "project_time_ms": record["projectMillis"]
            }

            logger.info(f"✅ 图投影创建成功:")
            logger.info(f"   - 图名称: {stats['graph_name']}")
            logger.info(f"   - 节点数: {stats['node_count']}")
            logger.info(f"   - 关系数: {stats['relationship_count']}")
            logger.info(f"   - 创建耗时: {stats['project_time_ms']} ms")

            return stats

    def run_leiden_clustering(
        self,
        resolution: float = 1.0,
        gamma: float = 1.0,
        max_iterations: int = 10,
        tolerance: float = 0.0001
    ) -> Dict:
        """
        运行 Leiden 社区检测算法

        参数:
            resolution: 分辨率参数（越大，社区数越多，社区越小）
                       推荐范围: 0.5-2.0
                       默认 1.0 适合中等规模社区

            gamma: 节点自环权重（影响孤立节点处理）
                   默认 1.0

            max_iterations: 最大迭代次数
                           默认 10（通常 3-5 次就收敛）

            tolerance: 收敛阈值
                      默认 0.0001

        Returns:
            聚类统计信息
        """
        logger.info("🔍 开始运行 Leiden 聚类算法...")
        logger.info(f"   参数: resolution={resolution}, gamma={gamma}, max_iterations={max_iterations}")

        with self.driver.session() as session:
            # 运行 Leiden 算法（使用 stream 模式，不写回，先统计）
            leiden_query = f"""
            CALL gds.leiden.stream('{self.graph_name}', {{
                relationshipWeightProperty: 'weight',
                includeIntermediateCommunities: false,
                maxLevels: {max_iterations},
                gamma: {gamma},
                theta: {tolerance}
            }})
            YIELD nodeId, communityId, intermediateCommunityIds
            WITH
                gds.util.asNode(nodeId) AS node,
                communityId
            RETURN
                id(node) AS nodeId,
                node.name AS name,
                communityId
            ORDER BY communityId, name
            """

            result = session.run(leiden_query)

            # 收集社区信息
            community_members = {}  # {community_id: [eid, ...]}
            node_to_community = {}  # {eid: community_id}

            for record in result:
                node_id = record["nodeId"]
                name = record["name"]
                community_id = record["communityId"]

                if community_id not in community_members:
                    community_members[community_id] = []

                community_members[community_id].append({
                    "node_id": node_id,
                    "name": name
                })
                node_to_community[node_id] = community_id

            # 统计信息
            total_communities = len(community_members)
            community_sizes = [len(members) for members in community_members.values()]
            avg_size = sum(community_sizes) / total_communities if total_communities > 0 else 0
            max_size = max(community_sizes) if community_sizes else 0
            min_size = min(community_sizes) if community_sizes else 0

            # 统计大社区（成员数 > 5）
            large_communities = {
                cid: members
                for cid, members in community_members.items()
                if len(members) > 5
            }

            stats = {
                "total_communities": total_communities,
                "large_communities_count": len(large_communities),
                "avg_community_size": round(avg_size, 2),
                "max_community_size": max_size,
                "min_community_size": min_size,
                "community_members": community_members,
                "node_to_community": node_to_community,
                "large_communities": large_communities
            }

            logger.info(f"✅ Leiden 聚类完成:")
            logger.info(f"   - 总社区数: {total_communities}")
            logger.info(f"   - 大社区数 (>5人): {len(large_communities)}")
            logger.info(f"   - 平均社区大小: {avg_size:.2f}")
            logger.info(f"   - 最大社区: {max_size} 个成员")
            logger.info(f"   - 最小社区: {min_size} 个成员")

            return stats

    def write_community_ids_to_neo4j(self, node_to_community: Dict[int, int]):
        """
        将 community_id 写回 Neo4j Entity 节点

        Args:
            node_to_community: {node_id: community_id} 映射
        """
        logger.info("💾 开始写回 community_id 到 Neo4j...")

        with self.driver.session() as session:
            # 使用 UNWIND 批量更新（性能优化）
            update_query = """
            UNWIND $mappings AS mapping
            MATCH (e:Entity)
            WHERE id(e) = mapping.node_id
            SET e.community_id = mapping.community_id,
                e.community_updated_at = timestamp()
            RETURN count(e) AS updated_count
            """

            # 准备批量数据
            mappings = [
                {"node_id": node_id, "community_id": community_id}
                for node_id, community_id in node_to_community.items()
            ]

            result = session.run(update_query, mappings=mappings)
            updated_count = result.single()["updated_count"]

            logger.info(f"✅ 成功更新 {updated_count} 个节点的 community_id")

            return updated_count

    def print_large_communities(self, large_communities: Dict, top_n: int = 10):
        """
        打印大社区的详细信息

        Args:
            large_communities: {community_id: [members]} 字典
            top_n: 显示前 N 个最大社区
        """
        logger.info("\n" + "="*80)
        logger.info(f"📊 大社区详情 (成员数 > 5, 显示前 {top_n} 个)")
        logger.info("="*80)

        # 按社区大小排序
        sorted_communities = sorted(
            large_communities.items(),
            key=lambda x: len(x[1]),
            reverse=True
        )

        for i, (community_id, members) in enumerate(sorted_communities[:top_n], 1):
            logger.info(f"\n社区 #{i} (ID: {community_id})")
            logger.info(f"   成员数: {len(members)}")
            logger.info(f"   核心成员 (前10):")

            for j, member in enumerate(members[:10], 1):
                logger.info(f"      {j}. {member['name']} (Node ID: {member['node_id']})")

            if len(members) > 10:
                logger.info(f"      ... 还有 {len(members) - 10} 个成员")

        logger.info("\n" + "="*80)

    def export_community_report(self, stats: Dict, output_path: str = "community_detection_report.json"):
        """
        导出社区检测报告（JSON 格式）

        Args:
            stats: 统计信息字典
            output_path: 输出文件路径
        """
        import json

        # 准备可序列化的报告数据
        report = {
            "timestamp": datetime.now().isoformat(),
            "gds_version": self.check_gds_availability(),
            "graph_name": self.graph_name,
            "statistics": {
                "total_communities": stats["total_communities"],
                "large_communities_count": stats["large_communities_count"],
                "avg_community_size": stats["avg_community_size"],
                "max_community_size": stats["max_community_size"],
                "min_community_size": stats["min_community_size"]
            },
            "large_communities": {
                str(cid): [{"node_id": m["node_id"], "name": m["name"]} for m in members]
                for cid, members in stats["large_communities"].items()
            }
        }

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)

        logger.info(f"✅ 社区检测报告已导出: {output_path}")


def main():
    """主执行流程"""
    logger.info("="*80)
    logger.info("Phase 4 - Step 1: Graph Community Detection (Leiden Algorithm)")
    logger.info("="*80)

    detector = None

    try:
        # 1. 初始化检测器
        detector = CommunityDetector()

        # 2. 检查 GDS 可用性
        gds_version = detector.check_gds_availability()

        # 3. 获取图统计信息（执行前）
        pre_stats = detector.get_graph_statistics()

        # 4. 删除旧图投影（如果存在）
        detector.drop_existing_graph()

        # 5. 创建内存图投影
        projection_stats = detector.create_graph_projection()

        # 6. 运行 Leiden 聚类
        # 参数调优建议:
        # - resolution=1.0: 适合中等规模社区（10-50人）
        # - resolution=0.5: 生成更大的社区（适合宏观主题分析）
        # - resolution=2.0: 生成更小的社区（适合细粒度分析）
        clustering_stats = detector.run_leiden_clustering(
            resolution=1.0,      # 中等分辨率
            gamma=1.0,           # 标准自环权重
            max_iterations=10,   # 最大迭代次数
            tolerance=0.0001     # 收敛阈值
        )

        # 7. 写回 community_id
        updated_count = detector.write_community_ids_to_neo4j(
            clustering_stats["node_to_community"]
        )

        # 8. 打印大社区详情
        detector.print_large_communities(
            clustering_stats["large_communities"],
            top_n=10
        )

        # 9. 导出报告
        detector.export_community_report(clustering_stats)

        # 10. 最终总结
        logger.info("\n" + "="*80)
        logger.info("✅ Phase 4 - Step 1 完成!")
        logger.info("="*80)
        logger.info(f"总节点数: {pre_stats['node_count']}")
        logger.info(f"总关系数: {pre_stats['total_relations']}")
        logger.info(f"检测到社区数: {clustering_stats['total_communities']}")
        logger.info(f"大社区数 (>5人): {clustering_stats['large_communities_count']}")
        logger.info(f"已更新节点数: {updated_count}")
        logger.info("\n下一步: 运行 scripts/generate_topic_clusters.py 生成社区综述")
        logger.info("="*80)

    except Exception as e:
        logger.error(f"❌ 执行失败: {e}", exc_info=True)
        raise

    finally:
        # 清理资源
        if detector:
            # 注意: 保留图投影供后续使用，不删除
            # detector.drop_existing_graph()
            detector.close()


if __name__ == "__main__":
    main()
