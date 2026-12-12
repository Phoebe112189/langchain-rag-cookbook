"""
Global Retriever - Phase 4 Step 3

全局视角检索器：基于 TopicCluster 节点进行主题级检索，而非碎片化文档检索

核心功能：
1. TopicCluster 向量/关键词匹配
2. 社区摘要合成（thesis, consensus, divergence）
3. 时效性穿透（HIGH sensitivity → 补充最近 14 天 DYNAMIC 信息）
4. 生成完整分析报告

Author: Phase 4 Team
Date: 2026-01-26
"""

import logging
from typing import List, Dict, Optional, Tuple
from datetime import datetime, timedelta
import os
import json
import numpy as np
from dotenv import load_dotenv

from neo4j import GraphDatabase
from rag.llm_factory import build_primary_llm
from langchain_core.documents import Document

from rag.embedding_engine import get_embeddings

load_dotenv()

# 导入 Phase 3 的 HybridRetriever（用于时效性穿透）
try:
    from rag.hybrid_retriever_v3 import HybridRetrieverV3
except ImportError:
    HybridRetrieverV3 = None
    logging.warning("HybridRetrieverV3 not available, time-sensitive updates disabled")

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class GlobalRetriever:
    """
    全局视角检索器

    与传统 chunk-based 检索的区别：
    - 传统：query → vector search → 返回 top-k 文档片段
    - 全局：query → TopicCluster matching → 社区摘要 + 时效性补充 → 完整分析报告
    """

    def __init__(
        self,
        neo4j_uri: str = None,
        neo4j_auth: Tuple[str, str] = None,
        embedding_model: str = "nvidia/nv-embedqa-e5-v5",
        llm_model: str | None = None,
        enable_time_sensitive_update: bool = True,
        time_window_days: int = 14
    ):
        """
        初始化全局检索器

        Args:
            neo4j_uri: Neo4j 连接地址
            neo4j_auth: (username, password)
            embedding_model: 向量嵌入模型（NVIDIA 模型）
            llm_model: LLM 模型（用于报告合成）
            enable_time_sensitive_update: 是否启用时效性补充
            time_window_days: 时效性窗口（天）
        """
        # Neo4j 连接
        self.uri = neo4j_uri or os.getenv("NEO4J_URI", "neo4j://127.0.0.1:7687")
        # 本地单机 Neo4j 不需要 routing，使用 bolt:// 可避免
        # "Unable to retrieve routing information"。
        if self.uri.startswith("neo4j://"):
            lowered = self.uri.lower()
            if "127.0.0.1" in lowered or "localhost" in lowered:
                self.uri = self.uri.replace("neo4j://", "bolt://", 1)
        self.auth = neo4j_auth or (
            os.getenv("NEO4J_USER", "neo4j"),
            os.getenv("NEO4J_PASSWORD", "password")
        )
        try:
            self.driver = GraphDatabase.driver(self.uri, auth=self.auth)
            self.driver.verify_connectivity()
        except Exception as e:
            raise RuntimeError(f"Neo4j connectivity check failed for {self.uri}: {e}") from e

        # 向量嵌入（统一 Embedding Engine，V2 开关由 EMBEDDING_PIPELINE_V2 控制）
        self.embeddings = get_embeddings()
        logger.info("✅ Embedding Engine 已启用")

        # LLM（用于报告合成）
        deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")
        self.llm = build_primary_llm(
            temperature=0.2,
            deepseek_model=llm_model or os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
            deepseek_api_key=deepseek_api_key,
            deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
        )

        # 时效性穿透配置
        self.enable_time_sensitive = enable_time_sensitive_update
        self.time_window_days = time_window_days
        self.hybrid_retriever = None

        if self.enable_time_sensitive and HybridRetrieverV3:
            try:
                self.hybrid_retriever = HybridRetrieverV3()
                logger.info("✅ 时效性穿透已启用（HybridRetrieverV3）")
            except Exception as e:
                logger.warning(f"⚠️  HybridRetrieverV3 初始化失败: {e}")
                self.enable_time_sensitive = False

        logger.info(f"✅ GlobalRetriever 初始化完成")
        logger.info(f"   - Neo4j: {self.uri}")
        logger.info(f"   - Embedding: {embedding_model} (NVIDIA)")
        logger.info(f"   - LLM: {llm_model}")
        logger.info(f"   - 时效性穿透: {self.enable_time_sensitive}")

    def __del__(self):
        """清理连接"""
        if hasattr(self, 'driver'):
            self.driver.close()
            logger.info("✅ Neo4j 连接已关闭")

    def _cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """计算余弦相似度"""
        vec1 = np.array(vec1)
        vec2 = np.array(vec2)
        dot_product = np.dot(vec1, vec2)
        norm1 = np.linalg.norm(vec1)
        norm2 = np.linalg.norm(vec2)
        if norm1 == 0 or norm2 == 0:
            return 0.0
        return float(dot_product / (norm1 * norm2))

    def search_topic_clusters(
        self,
        query: str,
        top_k: int = 3,
        min_member_count: int = 5
    ) -> List[Dict]:
        """
        搜索相关的 TopicCluster 节点

        策略：
        1. 使用 NVIDIAEmbeddings 对查询进行向量化
        2. 获取所有符合条件的 TopicCluster 节点
        3. 对每个 TopicCluster 的 topic + thesis 进行向量化
        4. 计算向量相似度（余弦相似度）
        5. 按相似度排序返回 top-k 社区

        Args:
            query: 用户查询
            top_k: 返回 TopicCluster 数量
            min_member_count: 最小社区成员数过滤

        Returns:
            [{"community_id": int, "topic": str, "thesis": str,
              "consensus": [str], "divergence": [str], "catalysts": [str],
              "time_sensitivity": str, "member_count": int,
              "top_entities": [str], "match_score": float}, ...]
        """
        logger.info(f"🔍 搜索 TopicCluster: {query}")

        # 1. 对查询进行向量化（V2 Engine 自动添加 query: 前缀；V1 透传）
        query_embedding = self.embeddings.embed_query(query)
        logger.info("   ✅ 查询向量化完成")

        # 2. 从 Neo4j 获取所有符合条件的 TopicCluster 节点
        with self.driver.session() as session:
            search_query = """
            MATCH (tc:TopicCluster)
            WHERE tc.member_count >= $min_member_count
            RETURN
                tc.community_id AS community_id,
                tc.topic AS topic,
                tc.thesis AS thesis,
                tc.consensus AS consensus,
                tc.divergence AS divergence,
                tc.catalysts AS catalysts,
                tc.time_sensitivity AS time_sensitivity,
                tc.member_count AS member_count,
                tc.top_entities AS top_entities
            """

            result = session.run(
                search_query,
                min_member_count=min_member_count
            )

            # 3. 解析所有集群数据
            all_clusters = []
            for record in result:
                def parse_json_field(value):
                    if not value:
                        return []
                    if isinstance(value, list):
                        return value
                    try:
                        return json.loads(value)
                    except (json.JSONDecodeError, TypeError):
                        return []

                cluster = {
                    "community_id": record["community_id"],
                    "topic": record["topic"],
                    "thesis": record["thesis"],
                    "consensus": parse_json_field(record["consensus"]),
                    "divergence": parse_json_field(record["divergence"]),
                    "catalysts": parse_json_field(record["catalysts"]),
                    "time_sensitivity": record["time_sensitivity"],
                    "member_count": record["member_count"],
                    "top_entities": parse_json_field(record["top_entities"])
                }
                all_clusters.append(cluster)

            logger.info(f"   📊 找到 {len(all_clusters)} 个符合条件的 TopicCluster 节点")

            # 4. 对每个 TopicCluster 进行向量化并计算相似度（V2 Engine 自动处理前缀）
            clusters_with_scores = []
            for cluster in all_clusters:
                # 构建用于向量化的文本：topic + thesis
                cluster_text = f"{cluster['topic']} {cluster['thesis']}"
                cluster_embedding = self.embeddings.embed_query(cluster_text)
                similarity = self._cosine_similarity(query_embedding, cluster_embedding)
                cluster["match_score"] = similarity
                clusters_with_scores.append(cluster)

            # 5. 按相似度降序排序，取 top-k
            clusters_with_scores.sort(key=lambda x: x["match_score"], reverse=True)
            top_clusters = clusters_with_scores[:top_k]

            logger.info(f"   ✅ 找到 {len(top_clusters)} 个相关社区（基于向量相似度）")
            for i, cluster in enumerate(top_clusters, 1):
                logger.info(f"      {i}. {cluster['topic']} "
                           f"(相似度: {cluster['match_score']:.4f}, "
                           f"时效性: {cluster['time_sensitivity']})")

            return top_clusters

    def get_community_core_entities(
        self,
        community_id: int,
        limit: int = 10
    ) -> List[str]:
        """
        获取社区核心实体（用于时效性穿透查询）

        Args:
            community_id: 社区 ID
            limit: 返回实体数量

        Returns:
            核心实体名称列表
        """
        with self.driver.session() as session:
            query = """
            MATCH (tc:TopicCluster {community_id: $community_id})-[:REPRESENTS]->(e:Entity)
            RETURN e.name AS name
            LIMIT $limit
            """

            result = session.run(query, community_id=community_id, limit=limit)
            entities = [record["name"] for record in result if record["name"]]

            return entities

    def fetch_time_sensitive_updates(
        self,
        cluster: Dict,
        query: str
    ) -> List[Document]:
        """
        时效性穿透：获取社区内核心实体的最近更新

        策略：
        1. 提取社区核心实体（如台积电、英伟达）
        2. 构建时效性查询："{实体} + {query}"
        3. 使用 HybridRetrieverV3 检索最近 14 天的 DYNAMIC 知识
        4. 返回补充文档

        Args:
            cluster: TopicCluster 字典
            query: 原始查询

        Returns:
            时效性补充文档列表
        """
        if not self.enable_time_sensitive or not self.hybrid_retriever:
            return []

        if cluster["time_sensitivity"] != "HIGH":
            logger.info(f"   ⏭️  社区 {cluster['topic']} 时效性为 {cluster['time_sensitivity']}，跳过补充")
            return []

        logger.info(f"   ⏱️  社区 {cluster['topic']} 时效性 HIGH，启动时效性穿透...")

        # 获取核心实体
        entities = self.get_community_core_entities(cluster["community_id"], limit=5)

        if not entities:
            logger.warning(f"   ⚠️  社区 {cluster['community_id']} 无核心实体，跳过时效性补充")
            return []

        logger.info(f"   🎯 核心实体: {', '.join(entities[:3])}...")

        # 构建时效性查询
        # 例如："台积电 CoWoS 产能瓶颈对 2026 年的影响"
        entity_query = f"{' '.join(entities[:3])} {query}"

        # 调用 HybridRetrieverV3（仅检索 DYNAMIC 知识）
        try:
            # 计算时间窗口
            cutoff_timestamp = int(
                (datetime.now() - timedelta(days=self.time_window_days)).timestamp()
            )

            docs = self.hybrid_retriever.retrieve(
                query=entity_query,
                k=5,
                enable_fts5=True,
                enable_rerank=True
            )

            # 过滤：仅保留 DYNAMIC 且在时间窗口内的文档
            recent_dynamic_docs = []
            for doc in docs:
                knowledge_depth = doc.metadata.get("knowledge_depth", "DYNAMIC")
                update_time = doc.metadata.get("update_time", 0)

                if knowledge_depth == "DYNAMIC" and update_time >= cutoff_timestamp:
                    recent_dynamic_docs.append(doc)

            logger.info(f"   ✅ 找到 {len(recent_dynamic_docs)} 条最近 {self.time_window_days} 天的 DYNAMIC 更新")

            return recent_dynamic_docs

        except Exception as e:
            logger.error(f"   ❌ 时效性穿透失败: {e}")
            return []

    def synthesize_global_report(
        self,
        query: str,
        clusters: List[Dict],
        time_sensitive_updates: Dict[int, List[Document]] = None
    ) -> str:
        """
        合成全局分析报告

        输入：
        - query: 用户原始查询
        - clusters: 匹配的 TopicCluster 列表
        - time_sensitive_updates: {community_id: [recent_docs]} 时效性补充

        输出：
        - 完整的华尔街分析师风格报告（Markdown 格式）

        报告结构：
        1. 执行摘要（Executive Summary）
        2. 核心逻辑（Core Thesis）- 综合所有 cluster.thesis
        3. 市场共识（Market Consensus）- 合并 cluster.consensus
        4. 观点分歧（Divergence & Risks）- 合并 cluster.divergence
        5. 关键催化剂（Key Catalysts）- 合并 cluster.catalysts
        6. 最新动态（Recent Updates）- 时效性补充内容
        7. 投资建议（Investment Implication）
        """
        logger.info("📝 开始合成全局分析报告...")

        # 构建报告上下文
        context_parts = []

        for i, cluster in enumerate(clusters, 1):
            context_parts.append(f"""
### 社区 {i}: {cluster['topic']} (时效性: {cluster['time_sensitivity']})

**核心逻辑:**
{cluster['thesis']}

**市场共识:**
{chr(10).join(f"- {c}" for c in cluster['consensus'])}

**观点分歧:**
{chr(10).join(f"- {d}" for d in cluster['divergence'])}

**关键催化剂:**
{chr(10).join(f"- {cat}" for cat in cluster['catalysts'])}
""")

        # 添加时效性补充
        if time_sensitive_updates:
            recent_updates_text = []
            for community_id, docs in time_sensitive_updates.items():
                if docs:
                    cluster_topic = next(
                        (c["topic"] for c in clusters if c["community_id"] == community_id),
                        f"社区 {community_id}"
                    )
                    recent_updates_text.append(f"\n**{cluster_topic} - 最近 {self.time_window_days} 天更新:**")
                    for doc in docs[:3]:  # 最多3条
                        snippet = doc.page_content[:200].replace('\n', ' ')
                        update_time = doc.metadata.get('update_time', 0)
                        update_date = datetime.fromtimestamp(update_time).strftime('%Y-%m-%d')
                        recent_updates_text.append(f"- [{update_date}] {snippet}...")

            if recent_updates_text:
                context_parts.append("\n### 时效性补充信息:\n" + "\n".join(recent_updates_text))

        context = "\n".join(context_parts)

        # 构建 Prompt
        prompt = f"""你是高盛科技硬件组的资深分析师，拥有 15 年半导体与 AI 供应链研究经验。

**用户问题:**
{query}

**知识图谱社区分析:**
{context}

**任务要求:**
基于上述知识图谱社区分析，撰写一份完整的投资研报（Markdown 格式），包含以下章节：

1. **执行摘要 (Executive Summary)** - 100字内，直击核心结论
2. **核心投资逻辑 (Core Thesis)** - 综合所有社区的核心观点，指出主要瓶颈/机会
3. **市场共识 (Market Consensus)** - 合并所有共识点，去重
4. **观点分歧与风险 (Divergence & Risks)** - 合并分歧点，标注风险等级
5. **关键催化剂 (Key Catalysts)** - 按时间紧迫性排序
6. **最新动态 (Recent Updates)** - 如有时效性补充，单独列出
7. **投资建议 (Investment Implication)** - 给出明确的多空判断和仓位建议

**写作要求:**
- 拒绝平庸：必须指出具体的产能数字、技术节点、竞争拐点
- 数据驱动：引用知识图谱中的具体数据（如"CoWoS 产能 2026Q1 增长 30%"）
- 时间敏感：如有最新动态，必须强调其对投资逻辑的影响
- 专业语言：使用华尔街分析师术语，避免口语化表达

请直接输出 Markdown 格式报告，不要额外的解释。
"""

        # 调用 LLM 生成报告
        try:
            response = self.llm.invoke(prompt)
            report = response.content

            logger.info("✅ 全局分析报告生成完成")
            return report

        except Exception as e:
            logger.error(f"❌ 报告生成失败: {e}")
            return f"# 报告生成失败\n\n错误: {str(e)}\n\n原始上下文:\n{context}"

    def retrieve(
        self,
        query: str,
        top_k_clusters: int = 3,
        enable_time_sensitive: bool = None
    ) -> Dict:
        """
        全局检索主入口

        Args:
            query: 用户查询
            top_k_clusters: 返回 TopicCluster 数量
            enable_time_sensitive: 是否启用时效性补充（None=使用初始化配置）

        Returns:
            {
                "query": str,
                "clusters": [cluster_dict],
                "time_sensitive_updates": {community_id: [docs]},
                "report": str (Markdown),
                "metadata": {
                    "cluster_count": int,
                    "total_consensus_points": int,
                    "high_sensitivity_count": int
                }
            }
        """
        logger.info("\n" + "="*80)
        logger.info("🌐 全局检索启动")
        logger.info(f"📋 查询: {query}")
        logger.info("="*80 + "\n")

        # 1. 搜索 TopicCluster
        clusters = self.search_topic_clusters(query, top_k=top_k_clusters)

        if not clusters:
            logger.warning("⚠️  未找到相关社区，返回空报告")
            return {
                "query": query,
                "clusters": [],
                "time_sensitive_updates": {},
                "report": f"# 未找到相关分析\n\n查询: {query}\n\n系统未在知识图谱中找到相关主题社区。",
                "metadata": {
                    "cluster_count": 0,
                    "total_consensus_points": 0,
                    "high_sensitivity_count": 0
                }
            }

        # 2. 时效性穿透
        enable_ts = enable_time_sensitive if enable_time_sensitive is not None else self.enable_time_sensitive
        time_sensitive_updates = {}

        if enable_ts:
            for cluster in clusters:
                updates = self.fetch_time_sensitive_updates(cluster, query)
                if updates:
                    time_sensitive_updates[cluster["community_id"]] = updates

        # 3. 合成全局报告
        report = self.synthesize_global_report(query, clusters, time_sensitive_updates)

        # 4. 生成元数据
        metadata = {
            "cluster_count": len(clusters),
            "total_consensus_points": sum(len(c["consensus"]) for c in clusters),
            "high_sensitivity_count": sum(1 for c in clusters if c["time_sensitivity"] == "HIGH"),
            "time_sensitive_updates_count": sum(len(docs) for docs in time_sensitive_updates.values())
        }

        logger.info("\n" + "="*80)
        logger.info("✅ 全局检索完成")
        logger.info(f"   - 匹配社区数: {metadata['cluster_count']}")
        logger.info(f"   - 共识点总数: {metadata['total_consensus_points']}")
        logger.info(f"   - 高时效性社区: {metadata['high_sensitivity_count']}")
        logger.info(f"   - 时效性补充: {metadata['time_sensitive_updates_count']} 条")
        logger.info("="*80 + "\n")

        return {
            "query": query,
            "clusters": clusters,
            "time_sensitive_updates": time_sensitive_updates,
            "report": report,
            "metadata": metadata
        }


if __name__ == "__main__":
    # 快速测试
    retriever = GlobalRetriever()

    test_query = "CoWoS 产能瓶颈对 2026 年的影响"
    result = retriever.retrieve(test_query, top_k_clusters=2)

    print("\n" + "="*80)
    print("📊 全局检索结果")
    print("="*80)
    print(result["report"])
    print("\n" + "="*80)
    print("📈 元数据:")
    print(json.dumps(result["metadata"], indent=2, ensure_ascii=False))
    print("="*80)
