"""
临时维护脚本：清理 Phase 4 Step 2 中因脚本中断重跑导致的重复 TopicCluster 节点

功能：
1. 识别具有相同 community_id 的重复 TopicCluster 节点
2. 保留 created_at 最晚的节点，删除旧的冗余节点
3. 确保保留节点完整连接所有 Entity 节点（通过 [:REPRESENTS] 关系）
4. 验证清理结果并打印统计信息
"""

import os
import logging
from typing import List, Dict, Tuple
from neo4j import GraphDatabase
from dotenv import load_dotenv

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 加载环境变量
load_dotenv()


class TopicClusterDeduplicator:
    """TopicCluster 去重工具"""

    def __init__(self):
        """初始化 Neo4j 连接"""
        self.uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
        self.user = os.getenv("NEO4J_USER", "neo4j")
        self.password = os.getenv("NEO4J_PASSWORD")

        # 支持无密码模式
        auth = (self.user, self.password) if self.password else None
        self.driver = GraphDatabase.driver(self.uri, auth=auth)
        
        # 测试连接
        with self.driver.session() as session:
            session.run("RETURN 1")
        
        auth_mode = "with authentication" if self.password else "without authentication"
        logger.info(f"✅ 成功连接到 Neo4j: {self.uri} ({auth_mode})")

    def close(self):
        """关闭连接"""
        if self.driver:
            self.driver.close()
            logger.info("✅ Neo4j 连接已关闭")

    def find_duplicate_clusters(self) -> Dict[int, List[Dict]]:
        """
        查找具有相同 community_id 的重复 TopicCluster 节点
        
        Returns:
            {
                community_id: [
                    {
                        "node_id": int,           # Neo4j 内部节点 ID
                        "community_id": int,      # 社区 ID
                        "created_at": int,        # 时间戳
                        "topic": str,             # 主题
                        "reps_count": int         # REPRESENTS 关系数量
                    },
                    ...
                ],
                ...
            }
        """
        with self.driver.session() as session:
            query = """
            MATCH (tc:TopicCluster)
            WHERE tc.community_id IS NOT NULL
            WITH tc.community_id AS cid, 
                 collect({
                     node_id: id(tc),
                     community_id: tc.community_id,
                     created_at: coalesce(tc.created_at, 0),
                     topic: tc.topic,
                     reps_count: size([(tc)-[:REPRESENTS]->() | 1])
                 }) AS clusters
            WHERE size(clusters) > 1
            RETURN cid AS community_id, clusters
            ORDER BY cid
            """
            
            result = session.run(query)
            duplicates = {}
            
            for record in result:
                community_id = record["community_id"]
                clusters = record["clusters"]
                # 按 created_at 降序排序（最新的在前）
                clusters_sorted = sorted(
                    clusters, 
                    key=lambda x: x["created_at"], 
                    reverse=True
                )
                duplicates[community_id] = clusters_sorted
            
            logger.info(f"📊 找到 {len(duplicates)} 组重复的 community_id")
            return duplicates

    def print_duplicates_for_confirmation(self, duplicates: Dict[int, List[Dict]]):
        """打印待删除的重复节点列表供确认"""
        logger.info("\n" + "="*80)
        logger.info("📋 待删除的重复节点列表（每组保留最新的，删除旧的）")
        logger.info("="*80)
        
        total_to_delete = 0
        
        for community_id, clusters in sorted(duplicates.items()):
            logger.info(f"\n社区 ID: {community_id}")
            logger.info(f"  共 {len(clusters)} 个重复节点:")
            
            # 第一个是最新的，保留
            keep_node = clusters[0]
            logger.info(f"  ✅ 保留节点 ID: {keep_node['node_id']}")
            logger.info(f"     创建时间: {keep_node['created_at']}")
            logger.info(f"     主题: {keep_node.get('topic', 'N/A')}")
            logger.info(f"     关系数: {keep_node['reps_count']}")
            
            # 其余都是要删除的
            delete_nodes = clusters[1:]
            total_to_delete += len(delete_nodes)
            
            for node in delete_nodes:
                logger.info(f"  ❌ 删除节点 ID: {node['node_id']}")
                logger.info(f"     创建时间: {node['created_at']}")
                logger.info(f"     主题: {node.get('topic', 'N/A')}")
                logger.info(f"     关系数: {node['reps_count']}")
        
        logger.info("\n" + "="*80)
        logger.info(f"📊 统计: 共 {len(duplicates)} 组重复，将删除 {total_to_delete} 个节点")
        logger.info("="*80 + "\n")

    def transfer_relationships(self, keep_node_id: int, delete_node_id: int, community_id: int):
        """
        将待删除节点的 REPRESENTS 关系转移到保留节点
        
        如果保留节点已经连接到某个 Entity，则跳过（避免重复关系）
        """
        with self.driver.session() as session:
            query = """
            // 找到待删除节点的所有 REPRESENTS 关系
            MATCH (delete_tc:TopicCluster)-[r:REPRESENTS]->(e:Entity)
            WHERE id(delete_tc) = $delete_node_id
            
            // 检查保留节点是否已连接到该 Entity
            MATCH (keep_tc:TopicCluster)
            WHERE id(keep_tc) = $keep_node_id
            
            // 如果保留节点未连接到该 Entity，则创建关系
            MERGE (keep_tc)-[:REPRESENTS]->(e)
            
            RETURN count(e) AS transferred_count
            """
            
            result = session.run(
                query,
                keep_node_id=keep_node_id,
                delete_node_id=delete_node_id,
                community_id=community_id
            )
            
            transferred = result.single()["transferred_count"]
            return transferred

    def delete_duplicate_clusters(self, duplicates: Dict[int, List[Dict]]) -> Dict[str, int]:
        """
        删除重复节点（保留每组中 created_at 最晚的节点）
        
        Returns:
            {
                "deleted_count": int,
                "transferred_relations": int,
                "errors": int
            }
        """
        stats = {
            "deleted_count": 0,
            "transferred_relations": 0,
            "errors": 0
        }
        
        with self.driver.session() as session:
            for community_id, clusters in sorted(duplicates.items()):
                # 第一个是最新的，保留
                keep_node = clusters[0]
                keep_node_id = keep_node["node_id"]
                
                # 其余都是要删除的
                delete_nodes = clusters[1:]
                
                logger.info(f"\n处理社区 ID: {community_id}")
                logger.info(f"  保留节点: {keep_node_id}")
                
                for delete_node in delete_nodes:
                    delete_node_id = delete_node["node_id"]
                    
                    try:
                        # 1. 转移关系
                        transferred = self.transfer_relationships(
                            keep_node_id=keep_node_id,
                            delete_node_id=delete_node_id,
                            community_id=community_id
                        )
                        stats["transferred_relations"] += transferred
                        logger.info(f"    转移了 {transferred} 条关系从节点 {delete_node_id} 到节点 {keep_node_id}")
                        
                        # 2. 删除节点（会自动删除其所有关系）
                        delete_query = """
                        MATCH (tc:TopicCluster)
                        WHERE id(tc) = $node_id
                        DETACH DELETE tc
                        RETURN count(tc) AS deleted
                        """
                        
                        result = session.run(delete_query, node_id=delete_node_id)
                        deleted = result.single()["deleted"]
                        
                        if deleted > 0:
                            stats["deleted_count"] += 1
                            logger.info(f"    ✅ 已删除节点 {delete_node_id}")
                        else:
                            logger.warning(f"    ⚠️  节点 {delete_node_id} 未找到或已被删除")
                            
                    except Exception as e:
                        stats["errors"] += 1
                        logger.error(f"    ❌ 删除节点 {delete_node_id} 时出错: {e}")
        
        return stats

    def verify_cleanup(self) -> Dict[str, any]:
        """
        验证清理结果
        
        Returns:
            {
                "total_clusters": int,
                "duplicate_groups": int,
                "duplicate_details": List[Dict]
            }
        """
        with self.driver.session() as session:
            # 1. 统计总数
            total_query = """
            MATCH (tc:TopicCluster)
            RETURN count(tc) AS total
            """
            total_result = session.run(total_query)
            total_clusters = total_result.single()["total"]
            
            # 2. 检查是否还有重复
            duplicate_query = """
            MATCH (tc:TopicCluster)
            WHERE tc.community_id IS NOT NULL
            WITH tc.community_id AS cid, count(tc) AS cnt
            WHERE cnt > 1
            RETURN cid AS community_id, cnt AS count
            ORDER BY cid
            """
            duplicate_result = session.run(duplicate_query)
            duplicate_groups = []
            
            for record in duplicate_result:
                duplicate_groups.append({
                    "community_id": record["community_id"],
                    "count": record["count"]
                })
            
            return {
                "total_clusters": total_clusters,
                "duplicate_groups": len(duplicate_groups),
                "duplicate_details": duplicate_groups
            }


def main():
    """主执行流程"""
    logger.info("="*80)
    logger.info("临时维护脚本：清理重复 TopicCluster 节点")
    logger.info("="*80 + "\n")
    
    deduplicator = None
    
    try:
        # 初始化
        deduplicator = TopicClusterDeduplicator()
        
        # 1. 查找重复节点
        logger.info("🔍 步骤 1: 查找重复的 TopicCluster 节点...")
        duplicates = deduplicator.find_duplicate_clusters()
        
        if not duplicates:
            logger.info("✅ 未发现重复节点，数据库状态正常！")
            return
        
        # 2. 打印待删除列表供确认
        logger.info("\n🔍 步骤 2: 显示待删除节点列表...")
        deduplicator.print_duplicates_for_confirmation(duplicates)
        
        # 3. 确认执行
        logger.info("⚠️  准备执行清理操作...")
        logger.info("   将保留每组中 created_at 最晚的节点，删除其余重复节点")
        logger.info("   并确保保留节点完整连接所有 Entity 节点\n")
        
        # 4. 执行清理
        logger.info("🔧 步骤 3: 执行清理操作...")
        stats = deduplicator.delete_duplicate_clusters(duplicates)
        
        logger.info("\n" + "="*80)
        logger.info("📊 清理统计:")
        logger.info(f"   删除节点数: {stats['deleted_count']}")
        logger.info(f"   转移关系数: {stats['transferred_relations']}")
        logger.info(f"   错误数: {stats['errors']}")
        logger.info("="*80)
        
        # 5. 验证结果
        logger.info("\n🔍 步骤 4: 验证清理结果...")
        verification = deduplicator.verify_cleanup()
        
        logger.info("\n" + "="*80)
        logger.info("✅ 验证结果:")
        logger.info(f"   当前数据库中 TopicCluster 总数: {verification['total_clusters']}")
        logger.info(f"   存在重复 ID 的组数: {verification['duplicate_groups']}")
        
        if verification['duplicate_groups'] > 0:
            logger.warning("\n⚠️  仍存在重复节点:")
            for detail in verification['duplicate_details']:
                logger.warning(f"   社区 ID {detail['community_id']}: {detail['count']} 个节点")
        else:
            logger.info("   ✅ 未发现重复节点，清理成功！")
        
        logger.info("="*80 + "\n")
        
    except Exception as e:
        logger.error(f"❌ 执行失败: {e}", exc_info=True)
        raise
    
    finally:
        if deduplicator:
            deduplicator.close()


if __name__ == "__main__":
    main()
