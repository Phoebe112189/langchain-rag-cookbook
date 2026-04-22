"""
一次性维护脚本：为所有 TopicCluster 填充 main_entities

逻辑：
1. 连接 Neo4j
2. 遍历所有 TopicCluster 节点
3. 通过 REPRESENTS 关系下钻找到所有相关 Entity 节点
4. 统计这些实体中「度」（关系数）最高或出现频率最高的 3 个，将其 eid 存回 TopicCluster 的 main_entities 属性
5. 确保 GlobalRetriever 触发时效性穿透时有实体 ID 可查
"""

import os
import json
import logging
from typing import List, Dict, Optional
from neo4j import GraphDatabase
from dotenv import load_dotenv

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

load_dotenv()


def get_driver():
    """创建 Neo4j 驱动（与项目内其他脚本一致）"""
    uri = os.getenv("NEO4J_URI", "neo4j://127.0.0.1:7687")
    user = os.getenv("NEO4J_USER", "neo4j")
    password = os.getenv("NEO4J_PASSWORD")
    if not password:
        raise ValueError("未设置 NEO4J_PASSWORD，无法连接 Neo4j")
    return GraphDatabase.driver(uri, auth=(user, password))


def fetch_all_topic_clusters(session) -> List[Dict]:
    """获取所有 TopicCluster 的 community_id（及可选 node_id）。"""
    result = session.run("""
        MATCH (tc:TopicCluster)
        WHERE tc.community_id IS NOT NULL
        RETURN tc.community_id AS community_id, id(tc) AS node_id
        ORDER BY tc.community_id
    """)
    return [dict(record) for record in result]


def top_entity_eids_by_degree(session, community_id: int, limit: int = 3) -> List[str]:
    """
    对指定 TopicCluster（按 community_id）通过 REPRESENTS 找到所有 Entity，
    按图中「度」（关系数）降序取前 limit 个实体的 eid；无 rank 属性时等价于按出现频率（度）排序。
    """
    query = """
        MATCH (tc:TopicCluster {community_id: $community_id})-[:REPRESENTS]->(e:Entity)
        WHERE e.eid IS NOT NULL AND e.eid <> ''
        OPTIONAL MATCH (e)-[r]-()
        WITH e, count(r) AS degree
        ORDER BY degree DESC, e.eid ASC
        RETURN e.eid AS eid
        LIMIT $limit
    """
    result = session.run(query, community_id=community_id, limit=limit)
    eids = [record["eid"] for record in result if record.get("eid")]
    return eids


def set_main_entities(session, community_id: int, main_entities: List[str]) -> bool:
    """将 main_entities（eid 列表）写回该 community_id 对应的 TopicCluster。"""
    if not main_entities:
        return False
    # Neo4j 支持 list 类型属性，直接传 Python list
    session.run("""
        MATCH (tc:TopicCluster {community_id: $community_id})
        SET tc.main_entities = $main_entities
        RETURN id(tc) AS node_id
    """, community_id=community_id, main_entities=main_entities)
    return True


def run_patch(dry_run: bool = False) -> Dict:
    """
    执行修补：遍历所有 TopicCluster，计算并写入 main_entities。

    Args:
        dry_run: 若为 True，只计算不写入。

    Returns:
        统计信息：updated, skipped, failed, total, samples
    """
    driver = get_driver()
    stats = {"updated": 0, "skipped": 0, "failed": 0, "total": 0, "samples": []}

    try:
        with driver.session() as session:
            clusters = fetch_all_topic_clusters(session)
            stats["total"] = len(clusters)
            logger.info("📊 找到 %d 个 TopicCluster，开始计算 main_entities", stats["total"])

            for c in clusters:
                cid = c["community_id"]
                try:
                    eids = top_entity_eids_by_degree(session, cid, limit=3)
                    if not eids:
                        stats["skipped"] += 1
                        logger.debug("   社区 %s 无有效实体 eid，跳过", cid)
                        continue
                    if not dry_run:
                        set_main_entities(session, cid, eids)
                    stats["updated"] += 1
                    if len(stats["samples"]) < 5:
                        stats["samples"].append({"community_id": cid, "main_entities": eids})
                except Exception as e:
                    stats["failed"] += 1
                    logger.warning("   社区 %s 处理失败: %s", cid, e)

        logger.info(
            "✅ 完成: 更新 %d, 跳过 %d, 失败 %d, 共 %d 个 TopicCluster",
            stats["updated"], stats["skipped"], stats["failed"], stats["total"],
        )
        if stats["samples"]:
            logger.info("   示例 main_entities: %s", json.dumps(stats["samples"], ensure_ascii=False))
    finally:
        driver.close()

    return stats


def main():
    import argparse
    parser = argparse.ArgumentParser(description="为 TopicCluster 填充 main_entities（top 3 实体 eid）")
    parser.add_argument("--dry-run", action="store_true", help="仅计算不写入 Neo4j")
    args = parser.parse_args()
    run_patch(dry_run=args.dry_run)


if __name__ == "__main__":
    main()
