"""
Phase 3: Enhanced Hybrid Retriever with FTS5 + Adaptive Temporal Decay + Graph Hop
三路混合检索器：Vector + FTS5 Causal + Graph Hop

Key Features:
1. Vector Search (PGVector): 语义相似度
2. FTS5 Causal NEAR Search (SQLite): 因果邻近性（"TPU NEAR 成本"）
3. Graph Hop Search (Neo4j): 1-hop multi-relation (COST_BENEFIT, COMPETES_WITH, etc.)
4. Three-way RRF Fusion: 合并三路结果
5. Adaptive Temporal Decay: STATIC vs DYNAMIC 知识衰减
6. FlashRank Re-ranking: 精排
"""

import os
import json
import re
import time
import math
import logging
import sqlite3
import calendar
from datetime import datetime, timedelta, timezone
from typing import List, Dict, Any, Optional, Tuple
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from dotenv import load_dotenv

from langchain_core.documents import Document
from sqlalchemy import create_engine, text

from rag.embedding_engine import UnifiedEmbeddingEngine, get_embeddings

# Import PGVector
try:
    from langchain_postgres import PGVector
    USE_LANGCHAIN_POSTGRES = True
except ImportError:
    from langchain_community.vectorstores import PGVector
    USE_LANGCHAIN_POSTGRES = False

# Import FlashRank
try:
    from flashrank import Ranker, RerankRequest
    FLASHRANK_AVAILABLE = True
except ImportError:
    FLASHRANK_AVAILABLE = False

# Import Neo4j
try:
    from neo4j import GraphDatabase
    NEO4J_AVAILABLE = True
except ImportError:
    NEO4J_AVAILABLE = False

# Import RecordManager
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))
from record_manager import RecordManager
try:
    from config.master_entities2 import get_eid_by_text
except Exception:
    get_eid_by_text = None

load_dotenv()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class HybridRetrieverV3:
    """
    Phase 3: 三路混合检索器 + 自适应时间衰减

    召回路径:
    1. Vector Search (PGVector): 语义相似度
    2. FTS5 Causal NEAR Search (SQLite): 因果邻近性
    3. Graph Hop Search (Neo4j): 1-hop multi-relation (COST_BENEFIT, COMPETES_WITH, etc.)

    融合策略:
    - Reciprocal Rank Fusion (RRF)
    - Adaptive Temporal Decay (knowledge_depth aware)
    - FlashRank Re-ranking
    """

    # 类级别缓存：中→英实体映射表（从 entity_registry 动态加载）
    _entity_cn_en_map: Optional[Dict[str, str]] = None

    @classmethod
    def _load_entity_map(cls) -> Dict[str, str]:
        """从 entity_registry 动态构建中→英映射表，类缓存只加载一次。"""
        if cls._entity_cn_en_map is not None:
            return cls._entity_cn_en_map

        cn_en: Dict[str, str] = {}

        # 硬编码兜底（entity_registry 不可用时）
        _FALLBACK = {
            "台积电": "TSMC", "英伟达": "NVIDIA", "谷歌": "Google",
            "微软": "Microsoft", "三星": "Samsung", "苹果": "Apple",
            "亚马逊": "Amazon", "高盛": "Goldman Sachs",
            "摩根": "Morgan Stanley", "特斯拉": "Tesla",
            "博通": "Broadcom", "英特尔": "Intel",
            "半导体": "Semiconductor", "芯片": "chip",
        }

        try:
            import sqlite3 as _sqlite3
            db_path = os.getenv("RECORD_MANAGER_DB", "entity_identity.db")
            _conn = _sqlite3.connect(db_path)
            _cur = _conn.cursor()
            _cur.execute("SELECT canonical_name, aliases FROM entity_registry")
            for name, aliases_json in _cur.fetchall():
                if not name:
                    continue
                # 提取中文→英文对：如 "TSMC (台积电)" → 台积电→TSMC
                cn_match = re.search(r'[\u4e00-\u9fff]+', name)
                en_match = re.search(r'[A-Za-z][A-Za-z\s&]{1,30}', name)
                if cn_match and en_match:
                    cn_en[cn_match.group()] = en_match.group().strip()
                # aliases 也扫描
                try:
                    for alias in json.loads(aliases_json or "[]"):
                        cn_m = re.search(r'[\u4e00-\u9fff]+', alias)
                        en_m = re.search(r'[A-Za-z][A-Za-z\s&]{1,30}', alias)
                        if cn_m and en_m:
                            cn_en[cn_m.group()] = en_m.group().strip()
                except Exception:
                    pass
            _conn.close()
            logger.info(f"✅ Entity CN→EN 映射已从 entity_registry 加载: {len(cn_en)} 条")
        except Exception as e:
            logger.debug(f"entity_registry 加载失败，使用硬编码兜底: {e}")

        # 合并硬编码兜底（不覆盖动态加载的）
        for k, v in _FALLBACK.items():
            cn_en.setdefault(k, v)

        cls._entity_cn_en_map = cn_en
        return cn_en

    def __init__(
        self,
        collection_name: str = "financial-kb",
        database_url: Optional[str] = None,
        embeddings: Optional[Any] = None,
        record_manager: Optional[RecordManager] = None,
        neo4j_driver: Optional[Any] = None,

        # 召回数量（调整为 8:8:4）
        vector_k: int = 8,
        bm25_k: int = 8,  # 保留 BM25（用于关键词召回）
        fts5_k: int = 8,
        graph_hop_k: int = 4,

        # RRF 参数
        rrf_k: int = 60,

        # 时间衰减参数（调整 DYNAMIC 为 0.05）
        decay_lambda_static: float = 0.0003,
        decay_lambda_dynamic: float = 0.05,
        entity_density_threshold: float = 0.1,
        entity_density_decay_factor: float = 0.5,

        # FTS5 NEAR 参数
        fts5_near_distance: int = 5,
        near_distance_range: Tuple[int, int] = (3, 10),

        # Reranker
        use_flashrank: bool = True,
        reranker_model: str = "ms-marco-MultiBERT-L-12"
    ):
        """初始化 Phase 3 混合检索器"""

        # 基础配置
        self.collection_name = collection_name
        self.database_url = database_url or os.getenv("DATABASE_URL")
        if self.database_url and self.database_url.startswith("postgres://"):
            self.database_url = self.database_url.replace("postgres://", "postgresql://", 1)

        # Embeddings (unified engine with feature flag)
        self.embeddings = embeddings or get_embeddings()
        self.embedding_engine = getattr(self.embeddings, "_engine", None)
        if isinstance(self.embeddings, UnifiedEmbeddingEngine):
            self.embedding_engine = self.embeddings

        # PostgreSQL
        self.db_engine = create_engine(self.database_url, pool_size=5, max_overflow=10)
        self._init_vector_store()

        # Phase 3: RecordManager + SQLite FTS5
        # Note: Store DB path instead of connection for thread safety
        self.record_manager = record_manager
        self._record_manager_db_path = "entity_identity.db" if not record_manager else None
        logger.info("✅ RecordManager 已连接（SQLite FTS5）")

        # Phase 3: Neo4j (optional)
        self.neo4j_driver = neo4j_driver
        if not self.neo4j_driver and NEO4J_AVAILABLE:
            try:
                neo4j_uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
                neo4j_user = os.getenv("NEO4J_USER", "neo4j")
                neo4j_password = os.getenv("NEO4J_PASSWORD")
                if neo4j_password:
                    self.neo4j_driver = GraphDatabase.driver(
                        neo4j_uri, auth=(neo4j_user, neo4j_password)
                    )
                    logger.info("✅ Neo4j 已连接（Graph Hop）")
            except Exception as e:
                logger.warning(f"⚠️  Neo4j 连接失败: {e}")

        # 召回参数
        self.vector_k = vector_k
        self.bm25_k = bm25_k
        self.fts5_k = fts5_k
        self.graph_hop_k = graph_hop_k
        self.rrf_k = rrf_k
        (
            self.graph_hop_relation_types,
            self.graph_hop_prefix_allowlist,
            self.graph_hop_suffix_allowlist,
        ) = self._load_graph_relation_candidates()

        # 时间衰减参数
        self.decay_lambda_static = decay_lambda_static
        self.decay_lambda_dynamic = decay_lambda_dynamic
        self.entity_density_threshold = entity_density_threshold
        self.entity_density_decay_factor = entity_density_decay_factor

        # FTS5 NEAR 参数
        self.fts5_near_distance = max(near_distance_range[0], min(fts5_near_distance, near_distance_range[1]))
        self.near_distance_range = near_distance_range

        # Reranker (provider pattern)
        from rag.providers import get_rerank_provider_name, is_provider_disabled
        provider = get_rerank_provider_name()
        if provider == "none":
            self.use_flashrank = False
        else:
            self.use_flashrank = use_flashrank and FLASHRANK_AVAILABLE
        if provider != "flashrank":
            logger.info(f"Rerank provider selected: {provider} (flashrank={self.use_flashrank})")
        if self.use_flashrank and provider == "flashrank":
            try:
                self.reranker = Ranker(model_name=reranker_model)
                logger.info(f"✅ FlashRank Reranker 初始化成功: {reranker_model}")
            except Exception as e:
                logger.warning(f"⚠️  FlashRank 初始化失败: {e}")
                self.use_flashrank = False

        # --- V2 Pipeline: Graph Boost ---
        self.graph_feature_injector = None
        if os.getenv("ENABLE_GRAPH_BOOST", "").lower() in ("1", "true", "yes"):
            try:
                from rag.graph_feature_injector import GraphFeatureInjector
                if self.neo4j_driver:
                    self.graph_feature_injector = GraphFeatureInjector(
                        neo4j_driver=self.neo4j_driver
                    )
                    self.graph_feature_injector.precompute_all()
                    logger.info("✅ Graph Feature Injector 已启用")
            except Exception as e:
                logger.warning(f"⚠️  Graph Feature Injector 初始化失败: {e}")

        # --- V2 Pipeline: Ensemble Scorer ---
        self.ensemble_scorer = None
        if os.getenv("ENABLE_ENSEMBLE_SCORING", "").lower() in ("1", "true", "yes"):
            try:
                from rag.ensemble_scorer import EnsembleScorer, EnsembleConfig
                self.ensemble_scorer = EnsembleScorer(EnsembleConfig.from_env())
                logger.info("✅ Ensemble Scorer 已启用")
            except Exception as e:
                logger.warning(f"⚠️  Ensemble Scorer 初始化失败: {e}")

        # --- V2 Pipeline: Parent-Document Retrieval ---
        self.enable_parent_doc_retrieval = (
            os.getenv("PARENT_CHILD_RETRIEVAL_V2", "").lower() in ("1", "true", "yes")
            or os.getenv("ENABLE_PARENT_DOC_RETRIEVAL", "").lower() in ("1", "true", "yes")
        )

        # --- V2 Pipeline: MRL Coarse->Full Retrieval ---
        self.enable_mrl_coarse_filter = os.getenv(
            "ENABLE_MRL_COARSE_FILTER", ""
        ).lower() in ("1", "true", "yes")
        self.mrl_coarse_k = int(os.getenv("MRL_COARSE_K", "24"))

        # --- Entity Alignment Penalty ---
        self.enable_entity_alignment = (
            os.getenv("ENABLE_ENTITY_ALIGNMENT", "true").lower() in ("1", "true", "yes")
        )
        self.entity_alignment_penalty = float(
            os.getenv("ENTITY_ALIGNMENT_PENALTY", "0.3")
        )
        if self.enable_entity_alignment:
            logger.info(f"✅ Entity Alignment Penalty 已启用 (penalty={self.entity_alignment_penalty})")

        logger.info(f"✅ HybridRetrieverV3 初始化完成 (召回比例 {vector_k}:{fts5_k}:{graph_hop_k})")

    def _init_vector_store(self):
        """初始化 VectorStore"""
        if USE_LANGCHAIN_POSTGRES:
            from langchain_postgres import PGVector
            self.vector_store = PGVector(
                collection_name=self.collection_name,
                connection=self.database_url,
                embeddings=self.embeddings
            )
        else:
            from langchain_community.vectorstores import PGVector
            self.vector_store = PGVector(
                collection_name=self.collection_name,
                connection_string=self.database_url,
                use_jsonb=True,
                embedding_function=self.embeddings
            )

    # ==================== 三路召回 ====================

    def _vector_search(
        self,
        query: str,
        k: int = None,
        metadata_filters: Optional[Dict[str, Any]] = None,
    ) -> List[Tuple[Document, float]]:
        """
        路径 1: 向量召回（语义相似度）

        Returns:
            [(Document, score), ...]
        """
        k = k or self.vector_k
        if self.enable_mrl_coarse_filter and self.embedding_engine:
            return self._vector_search_with_mrl(query, k=k, metadata_filters=metadata_filters)

        vector_filter = self._to_vector_filter(metadata_filters)
        max_attempts = max(1, int(os.getenv("RETRIEVAL_VECTOR_MAX_RETRIES", "3") or 3))
        for attempt in range(1, max_attempts + 1):
            try:
                if vector_filter:
                    try:
                        docs_and_scores = self.vector_store.similarity_search_with_score(
                            query, k=k, filter=vector_filter
                        )
                    except TypeError:
                        docs_and_scores = self.vector_store.similarity_search_with_score(query, k=k)
                else:
                    docs_and_scores = self.vector_store.similarity_search_with_score(query, k=k)
                docs_and_scores = self._apply_metadata_filters(docs_and_scores, metadata_filters)
                logger.debug(f"Vector Search: 返回 {len(docs_and_scores)} 个文档")
                return docs_and_scores
            except Exception as e:
                err = str(e).lower()
                is_metadata_error = ("metadata" in err and "dict" in err)
                is_transient_conn_error = any(
                    token in err
                    for token in (
                        "connection reset by peer",
                        "connection aborted",
                        "read timed out",
                        "temporarily unavailable",
                    )
                )
                if is_metadata_error:
                    # Defensive fix: null cmetadata can surface as metadata=None
                    self._sanitize_null_cmetadata()
                if is_transient_conn_error and attempt < max_attempts:
                    sleep_s = min(2.0, 0.35 * attempt)
                    logger.warning(
                        "Vector Search transient failure (attempt %s/%s): %s; retry in %.2fs",
                        attempt,
                        max_attempts,
                        e,
                        sleep_s,
                    )
                    time.sleep(sleep_s)
                    continue
                if is_metadata_error:
                    try:
                        docs_and_scores = self.vector_store.similarity_search_with_score(query, k=k)
                        docs_and_scores = self._apply_metadata_filters(docs_and_scores, metadata_filters)
                        logger.debug(f"Vector Search: 返回 {len(docs_and_scores)} 个文档 (after metadata fix)")
                        return docs_and_scores
                    except Exception as retry_exc:
                        logger.error(f"Vector Search 失败: {retry_exc}")
                        return []
                logger.error(f"Vector Search 失败: {e}")
                return []
        return []

    def _vector_search_with_mrl(
        self,
        query: str,
        k: int,
        metadata_filters: Optional[Dict[str, Any]] = None,
    ) -> List[Tuple[Document, float]]:
        """
        MRL two-stage retrieval:
        1) coarse candidate recall (compact embedding through bridge)
        2) full-dimension rerank with cosine similarity
        """
        coarse_k = max(k, self.mrl_coarse_k)
        try:
            coarse_results = self.vector_store.similarity_search_with_score(
                query, k=coarse_k
            )
            if not coarse_results:
                return []
            coarse_results = self._apply_metadata_filters(coarse_results, metadata_filters)
            if not coarse_results:
                return []

            query_contract = self.embedding_engine.embed_query_mrl_contract(query)
            query_full = query_contract["full"][0]
            passage_results = self.embedding_engine.embed_passages(
                [doc.page_content for doc, _ in coarse_results],
                profile="full",
            )

            reranked: List[Tuple[Document, float]] = []
            for rank, ((doc, _coarse_raw_score), passage_result) in enumerate(
                zip(coarse_results, passage_results), start=1
            ):
                rank_score = 1.0 / rank
                full_score = self._cosine_similarity(query_full, passage_result.vector)
                fused_score = 0.35 * rank_score + 0.65 * full_score
                doc.metadata["mrl_stage"] = "coarse_full"
                doc.metadata["mrl_rank_score"] = rank_score
                doc.metadata["mrl_full_score"] = full_score
                doc.metadata["mrl_fused_score"] = fused_score
                reranked.append((doc, fused_score))

            reranked.sort(key=lambda x: x[1], reverse=True)
            return reranked[:k]
        except Exception as e:
            logger.warning(f"MRL two-stage retrieval failed, fallback to single-stage: {e}")
            try:
                docs = self.vector_store.similarity_search_with_score(query, k=k)
                return self._apply_metadata_filters(docs, metadata_filters)
            except Exception as ex:
                if "metadata" in str(ex).lower() and "dict" in str(ex).lower():
                    self._sanitize_null_cmetadata()
                    try:
                        docs = self.vector_store.similarity_search_with_score(query, k=k)
                        return self._apply_metadata_filters(docs, metadata_filters)
                    except Exception as retry_ex:
                        logger.error(f"Vector fallback failed: {retry_ex}")
                        return []
                logger.error(f"Vector fallback failed: {ex}")
                return []

    def _fts5_causal_search(
        self,
        query: str,
        k: int = None,
        near_distance: int = None,
        metadata_filters: Optional[Dict[str, Any]] = None,
    ) -> List[Tuple[Document, float]]:
        """
        路径 2: FTS5 因果邻近搜索（NEAR 操作符）

        流程:
        1. 提取因果关键词（如 "成本"、"良率"、"优于"）
        2. 构建 NEAR 查询（如 "TPU NEAR(成本, 5)"）
        3. 从 RecordManager.fts5_search() 获取匹配 EID
        4. 从 PGVector 查询 EID 对应的文档片段
        5. 返回带 fts5_rank 的结果

        Args:
            near_distance: NEAR 距离 (3-10)

        Returns:
            [(Document, fts5_rank), ...]
        """
        k = k or self.fts5_k
        distance = near_distance or self.fts5_near_distance

        # Clamp distance
        distance = max(self.near_distance_range[0], min(distance, self.near_distance_range[1]))

        # 提取因果关键词
        causal_terms = self._extract_causal_terms(query)

        # 同时提取实体名称（大写词 + 中文实体）用于 entity FTS5 匹配
        entity_names = self._extract_entity_names(query)

        # 构建 FTS5 NEAR 查询
        if len(causal_terms) >= 2:
            # 使用 NEAR 操作符
            fts5_query = f'NEAR({" ".join(causal_terms)}, {distance})'
        else:
            # 回退到普通查询
            fts5_query = " ".join(causal_terms) if causal_terms else query

        try:
            # Create thread-local RecordManager for SQLite thread safety
            thread_record_manager = RecordManager() if not self.record_manager else self.record_manager

            # 从 RecordManager FTS5 搜索 EID（先用因果词，再用实体名称补充）
            fts5_results = thread_record_manager.fts5_search(fts5_query, limit=k)

            # 如果因果词无匹配，用实体名称逐个搜索 entity FTS5
            if not fts5_results and entity_names:
                for ename in entity_names:
                    entity_hits = thread_record_manager.fts5_search(f'"{ename}"', limit=3)
                    if entity_hits:
                        fts5_results.extend(entity_hits)
                # 去重
                seen_eids = set()
                deduped = []
                for eid, score in fts5_results:
                    if eid not in seen_eids:
                        seen_eids.add(eid)
                        deduped.append((eid, score))
                fts5_results = deduped[:k]

            if not fts5_results:
                logger.debug(f"FTS5 Search: 无匹配结果（causal: {fts5_query}, entities: {entity_names}）")
                return []

            # 提取 EID 列表并解析 canonical_name（用于 PGVector 匹配）
            eids = [eid for eid, _ in fts5_results]

            # EID → canonical_name 解析（entity_fts 的 canonical_name 是文档实际使用的名称）
            eid_to_names = {}
            try:
                import sqlite3
                _rm_db = thread_record_manager.db_path if hasattr(thread_record_manager, 'db_path') else "entity_identity.db"
                _conn = sqlite3.connect(_rm_db)
                _cur = _conn.cursor()
                for eid in eids:
                    _cur.execute(
                        "SELECT canonical_name, aliases FROM entity_registry WHERE eid = ? LIMIT 1",
                        (eid,)
                    )
                    row = _cur.fetchone()
                    if row:
                        names = {row[0]}  # canonical_name
                        # Also add aliases
                        try:
                            import json as _json
                            for a in _json.loads(row[1] or "[]"):
                                names.add(a)
                        except Exception:
                            pass
                        eid_to_names[eid] = names
                _conn.close()
            except Exception as e:
                logger.debug(f"FTS5: EID→name resolution failed: {e}")
                # Fallback: use EID itself
                for eid in eids:
                    eid_to_names[eid] = {eid}

            # 从 PGVector 检索实体相关文档（向量排序替代 LIMIT 3）
            docs_with_scores = []
            seen_contents = set()  # 跨实体去重
            for i, eid in enumerate(eids):
                names = eid_to_names.get(eid, {eid})
                entity_docs_found = False

                # 尝试用 metadata filter + 向量相似度排序
                for name in list(names)[:3]:
                    for filter_field in ["primary_ticker", "eid", "primary_eid"]:
                        try:
                            entity_docs = self.vector_store.similarity_search_with_score(
                                query, k=3, filter={filter_field: name}
                            )
                            for doc, score in entity_docs:
                                content_key = hash(doc.page_content[:200])
                                if content_key not in seen_contents:
                                    seen_contents.add(content_key)
                                    doc.metadata['retrieval_source'] = 'fts5'
                                    doc.metadata['fts5_eid'] = eid
                                    doc.metadata['fts5_rank'] = i + 1
                                    # 使用向量相似度分数（越小越相似），转换为正向分数
                                    fts5_score = max(0.0, 1.0 - score) if score > 0 else 1.0 / (i + 1)
                                    docs_with_scores.append((doc, fts5_score))
                                    entity_docs_found = True
                        except Exception:
                            continue
                    if entity_docs_found:
                        break  # 找到就跳到下一个 entity

                # Fallback: 如果 metadata filter 无结果，用 SQL 文本匹配（不依赖向量）
                if not entity_docs_found:
                    try:
                        with self.db_engine.connect() as conn:
                            name_conditions = []
                            params = {"collection_name": self.collection_name}
                            for j, name in enumerate(list(names)[:3]):
                                p = f"name_{i}_{j}"
                                p_pattern = f"name_pattern_{i}_{j}"
                                name_conditions.append(
                                    f"(e.cmetadata->>'entities' LIKE :{p_pattern} OR e.document LIKE :{p_pattern})"
                                )
                                params[p] = name
                                params[p_pattern] = f"%{name}%"
                            if name_conditions:
                                sql = f"""
                                    SELECT e.document, e.cmetadata
                                    FROM langchain_pg_embedding e
                                    JOIN langchain_pg_collection c ON e.collection_id = c.uuid
                                    WHERE c.name = :collection_name
                                    AND ({' OR '.join(name_conditions)})
                                    LIMIT 3
                                """
                                result = conn.execute(text(sql), params)
                                for row in result:
                                    doc_text = row[0]
                                    metadata = row[1] if isinstance(row[1], dict) else {}
                                    content_key = hash(doc_text[:200])
                                    if content_key not in seen_contents:
                                        seen_contents.add(content_key)
                                        metadata['retrieval_source'] = 'fts5'
                                        metadata['fts5_eid'] = eid
                                        metadata['fts5_rank'] = i + 1
                                        fts5_score = 1.0 / (i + 1)
                                        docs_with_scores.append((
                                            Document(page_content=doc_text, metadata=metadata),
                                            fts5_score
                                        ))
                    except Exception as e:
                        logger.debug(f"FTS5 SQL fallback failed for {eid}: {e}")

            logger.debug(f"FTS5 Search: 返回 {len(docs_with_scores)} 个文档（NEAR distance={distance}）")
            docs_with_scores = self._apply_metadata_filters(docs_with_scores, metadata_filters)
            return docs_with_scores[:k]

        except Exception as e:
            logger.error(f"FTS5 Search 失败: {e}")
            return []

    # Candidate relationship types for Graph Hop search (base allowlist)
    BASE_GRAPH_HOP_RELATION_TYPES = [
        "COST_BENEFIT",
        "COMPETES_WITH",
        "SUPPLIES",
        "MANUFACTURES",
        "USES_TECHNOLOGY",
        "FORECAST_METRIC",
        "RATING_ACTION",
        "STOCK_RATING",
        "TARGET_PRICE_FORECAST",
        "DEMAND_DRIVER",
        "REVENUE_DRIVER",
        "SUPPLY_CHAIN",
        # NVDA scope top types with strong inference value
        "PRODUCT_REVENUE_DRIVER",
        "CUSTOMER_DEMAND",
        "TECHNOLOGY_PARTNERSHIP",
        "COMPETITIVE_LANDSCAPE",
        "PRODUCT_LAUNCH",
        "MARKET_LEADERSHIP",
        "STOCK_SENTIMENT",
        "FINANCIAL_FORECAST",
        "SHIPMENT_FORECAST",
    ]

    def _load_graph_relation_candidates(self) -> Tuple[List[str], List[str], List[str]]:
        """Load dynamic graph relation candidates and pattern allowlists from config."""
        cfg_path = Path(__file__).resolve().parent.parent / "config" / "graph_relation_candidates.json"
        if not cfg_path.exists():
            return list(self.BASE_GRAPH_HOP_RELATION_TYPES), [], []
        try:
            data = json.loads(cfg_path.read_text(encoding="utf-8"))
            stable = data.get("stable_candidates") or data.get("candidates") or []
            prefixes = data.get("prefix_allowlist") or []
            suffixes = data.get("suffix_allowlist") or []
            if isinstance(stable, list) and stable:
                stable_list = sorted({x for x in stable if isinstance(x, str) and x.strip()})
                prefix_list = [x for x in prefixes if isinstance(x, str) and x.strip()]
                suffix_list = [x for x in suffixes if isinstance(x, str) and x.strip()]
                return stable_list, prefix_list, suffix_list
        except Exception:
            pass
        return list(self.BASE_GRAPH_HOP_RELATION_TYPES), [], []

    # RecordManager 历史 EID 到当前图谱 canonical EID 的对齐规则
    GRAPH_EID_CANONICAL_MAP = {
        "NVDA_US": "NVDA",
        "TSM_US": "TSMC",
        "GOOG_US": "GOOGL",
        "GOOGL_US": "GOOGL",
        "MSFT_US": "MSFT",
        "AMZN_US": "AMZN",
        "AAPL_US": "AAPL",
        "META_US": "META",
        "AMD_US": "AMD",
        "MU_US": "MU",
    }

    def _normalize_eid_for_graph(self, eid: str) -> str:
        """将 RecordManager 风格 EID 归一化为图谱 canonical EID。"""
        if not eid:
            return ""
        base = eid.strip().upper()
        base = re.sub(r"_ALT[0-9A-F]+$", "", base)
        if base in self.GRAPH_EID_CANONICAL_MAP:
            return self.GRAPH_EID_CANONICAL_MAP[base]
        if base.endswith("_US"):
            ticker = base[:-3]
            if ticker:
                return ticker
        return base

    def _resolve_query_eids_for_graph(self, entity_names: List[str], record_manager: RecordManager) -> List[str]:
        """
        查询实体名称 -> 候选 EID（优先 canonical），并过滤到图中实际存在的 EID。
        """
        candidates = set()
        for name in entity_names:
            # 1) 先走 master_entities2 规范映射（避免被历史 registry 干扰）
            if get_eid_by_text:
                canonical = get_eid_by_text(name)
                if canonical:
                    candidates.add(canonical)

            # 2) 再走 RecordManager 别名映射（兼容历史数据）
            rm_eid = record_manager.get_eid_by_name(name)
            if rm_eid:
                candidates.add(self._normalize_eid_for_graph(rm_eid))

            # 3) 对明显 ticker 形式直接尝试
            token = name.strip().upper()
            if re.match(r"^[A-Z]{2,8}$", token):
                candidates.add(self._normalize_eid_for_graph(token))

        query_eids = [e for e in candidates if e]
        if not query_eids:
            return []

        # 4) 仅保留图中存在的 EID，避免空查
        try:
            with self.neo4j_driver.session() as session:
                found = session.run(
                    """
                    UNWIND $eids AS eid
                    MATCH (s:Entity {eid: eid})
                    RETURN collect(DISTINCT eid) AS found
                    """,
                    eids=query_eids
                ).single()
                return found["found"] if found and found["found"] else []
        except Exception:
            # 出错时退化为原始候选
            return query_eids

    def _graph_hop_search(
        self,
        query: str,
        k: int = None,
        metadata_filters: Optional[Dict[str, Any]] = None,
    ) -> List[Tuple[Document, float]]:
        """
        路径 3: 关系跳跃搜索（1-hop multi-relation）

        流程:
        1. 从 query 中识别核心实体（如 "TPU"、"GB200"）
        2. 在 RecordManager 中查找对应 EID
        3. 在 Neo4j 中执行 Cypher（支持多关系类型候选集）:
           MATCH (s:Entity {eid: $eid})-[r]-(t:Entity)
           WHERE type(r) IN $rel_types
           RETURN t.eid,
                  coalesce(r.evidence, r.evidence_text, '', '') AS evidence,
                  coalesce(r.confidence, r.confidence_rule, 0.0) AS confidence
        4. 从 PGVector 获取相关文档
        5. 返回带 graph_confidence 的结果

        Returns:
            [(Document, graph_confidence), ...]
        """
        k = k or self.graph_hop_k

        if not self.neo4j_driver:
            logger.debug("Graph Hop Search: Neo4j 未连接，跳过")
            return []

        try:
            # Create thread-local RecordManager for SQLite thread safety
            thread_record_manager = RecordManager() if not self.record_manager else self.record_manager

            # 1. 提取查询中的实体名称
            entity_names = self._extract_entity_names(query)

            if not entity_names:
                logger.debug(f"Graph Hop Search: 未识别到实体")
                return []

            # 2. 查询实体 -> 图谱可用 EID（canonical 对齐）
            query_eids = self._resolve_query_eids_for_graph(
                entity_names, thread_record_manager
            )

            if not query_eids:
                logger.debug(f"Graph Hop Search: 无匹配 EID")
                return []

            # 3. 在 Neo4j 中执行 1-hop 多关系类型查询（带字段兼容 fallback）
            related_eids = []
            with self.neo4j_driver.session() as session:
                for eid in query_eids:
                    result = session.run("""
                        MATCH (s:Entity {eid: $eid})-[r]-(t:Entity)
                        WHERE (
                            type(r) IN $rel_types
                            OR any(p IN $rel_prefixes WHERE type(r) STARTS WITH p)
                            OR any(s IN $rel_suffixes WHERE type(r) ENDS WITH s)
                        )
                        RETURN t.eid AS target_eid,
                               type(r) AS rel_type,
                               coalesce(r.evidence, '') AS evidence,
                               coalesce(r.confidence, 0.0) AS confidence,
                               coalesce(r.source_file, '') AS source_file
                        LIMIT 10
                    """,
                        eid=eid,
                        rel_types=self.graph_hop_relation_types,
                        rel_prefixes=self.graph_hop_prefix_allowlist,
                        rel_suffixes=self.graph_hop_suffix_allowlist,
                    )

                    for record in result:
                        related_eids.append({
                            'eid': record['target_eid'],
                            'rel_type': record['rel_type'],
                            'evidence': record['evidence'] or '',
                            'confidence': record['confidence'] or 0.8,
                            'source_file': record.get('source_file') or ''
                        })

            if not related_eids:
                logger.debug(f"Graph Hop Search: 无匹配关系（候选类型: {len(self.graph_hop_relation_types)}）")
                return []

            # 4. 从 PGVector 获取相关文档
            docs_with_scores = []
            with self.db_engine.connect() as conn:
                for item in related_eids[:k]:
                    eid = item['eid']
                    confidence = item['confidence']

                    where_clause, extra_params = self._build_sql_metadata_clause(metadata_filters)
                    sql = """
                        SELECT document, cmetadata
                        FROM langchain_pg_embedding
                        WHERE (cmetadata->>'eid' = :eid
                        OR cmetadata->>'entities' LIKE :eid_pattern
                        OR EXISTS (
                            SELECT 1
                            FROM jsonb_array_elements_text(
                                CASE
                                    WHEN jsonb_typeof(cmetadata->'entity_eids') = 'array'
                                        THEN cmetadata->'entity_eids'
                                    ELSE '[]'::jsonb
                                END
                            ) AS ee(eid_text)
                            WHERE ee.eid_text = :eid
                        ))
                    """
                    if where_clause:
                        sql += f" AND {where_clause} "
                    sql += """
                        LIMIT 2
                    """
                    params = {"eid": eid, "eid_pattern": f"%{eid}%"}
                    params.update(extra_params)
                    result = conn.execute(text(sql), params)

                    for row in result:
                        doc_text = row[0]
                        metadata = row[1] if isinstance(row[1], dict) else {}

                        metadata['retrieval_source'] = 'graph_hop'
                        metadata['graph_eid'] = eid
                        metadata['graph_confidence'] = confidence
                        metadata['graph_rel_type'] = item.get('rel_type', '')
                        metadata['graph_evidence'] = item.get('evidence', '')
                        metadata['graph_source_file'] = item.get('source_file', '')

                        docs_with_scores.append((
                            Document(page_content=doc_text, metadata=metadata),
                            confidence
                        ))

            logger.debug(f"Graph Hop Search: 返回 {len(docs_with_scores)} 个文档")
            docs_with_scores = self._apply_metadata_filters(docs_with_scores, metadata_filters)
            return docs_with_scores[:k]

        except Exception as e:
            logger.error(f"Graph Hop Search 失败: {e}")
            return []

    # ==================== 辅助方法 ====================

    def _extract_causal_terms(self, query: str) -> List[str]:
        """
        提取因果关键词

        因果关键词库:
        - 成本、价格、效益、ROI、TCO
        - 良率、产能、供给、短缺
        - 性能、速度、吞吐量、延迟
        - 优于、超过、落后、劣于
        """
        causal_keywords = [
            "成本", "价格", "效益", "ROI", "TCO", "cost", "benefit",
            "良率", "产能", "供给", "短缺", "yield", "capacity",
            "性能", "速度", "吞吐量", "延迟", "performance", "latency",
            "优于", "超过", "落后", "劣于", "better", "worse", "vs"
        ]

        # 提取查询中的因果词
        terms = []
        query_lower = query.lower()

        for keyword in causal_keywords:
            if keyword in query_lower:
                terms.append(keyword)

        # 如果没有因果词，回退到普通分词
        if not terms:
            terms = re.findall(r'\b\w+\b', query)[:5]

        return [f'"{term}"' for term in terms]  # FTS5 需要引号

    def _extract_entity_names(self, query: str) -> List[str]:
        """
        提取实体名称（简单启发式）

        规则:
        - 大写词（如 "NVIDIA", "TPU", "TSMC"）
        - 首字母大写词（如 "Goldman", "Meta", "Copper"）
        - 常见中文→英文实体映射
        """
        # 全大写词提取（2-8字符）
        capitalized = re.findall(r'(?<![A-Za-z0-9])[A-Z]{2,8}(?![A-Za-z0-9])', query)
        # NVIDIA/NVDA 小写也要识别
        nvda_aliases = re.findall(r'(?i)(?<![A-Za-z0-9])(nvda|nvidia)(?![A-Za-z0-9])', query)

        # 首字母大写的英文单词（如 Goldman, Microsoft, Copper）
        proper_nouns = re.findall(r'(?<![A-Za-z])[A-Z][a-z]{2,15}(?![A-Za-z])', query)

        # 中文→英文实体映射（动态加载 entity_registry + 硬编码兜底）
        cn_en_map = self._load_entity_map()
        chinese_matches = []
        for cn, en in cn_en_map.items():
            if cn in query:
                chinese_matches.append(en)

        return list(set(
            capitalized + proper_nouns + chinese_matches
            + [x.upper() for x in nvda_aliases]
        ))

    # ==================== Entity Alignment Penalty ====================

    @staticmethod
    def _check_entity_alignment(doc: Document, query_entities_upper: set) -> bool:
        """检查文档是否提及任何查询实体（metadata + 内容回退）"""
        md = doc.metadata or {}

        # a) metadata 标量字段
        for key in ("eid", "primary_eid", "primary_ticker"):
            val = md.get(key)
            if isinstance(val, str) and val.strip().upper() in query_entities_upper:
                return True

        # b) entity_eids 数组（JSON string or list）
        entity_eids = md.get("entity_eids")
        if isinstance(entity_eids, str):
            try:
                entity_eids = json.loads(entity_eids)
            except Exception:
                entity_eids = None
        if isinstance(entity_eids, list):
            for item in entity_eids:
                if isinstance(item, str) and item.strip().upper() in query_entities_upper:
                    return True

        # c) 内容回退：前 500 字符子串匹配（覆盖 eid=None 的文档）
        content_head = doc.page_content[:500].upper()
        for entity in query_entities_upper:
            if entity in content_head:
                return True

        return False

    def _apply_entity_alignment_penalty(
        self,
        query: str,
        docs: list,
        penalty_factor: float = 0.3,
    ) -> list:
        """
        实体对齐惩罚：查询实体不匹配的文档降权。
        在 FlashRank/Ensemble 重排后执行，将无关实体文档下沉。
        """
        query_entities = self._extract_entity_names(query)
        if not query_entities:
            return docs  # 无实体查询，不惩罚

        query_entities_upper = {e.upper() for e in query_entities}

        scored = []
        aligned_count = 0
        for doc in docs:
            aligned = self._check_entity_alignment(doc, query_entities_upper)
            if aligned:
                aligned_count += 1
            base_score = doc.metadata.get('rerank_score', 0.5)
            adj_score = base_score if aligned else base_score * penalty_factor
            doc.metadata['entity_aligned'] = aligned
            scored.append((doc, adj_score))

        # 安全检查：如果所有文档都不对齐，保持原序（实体提取可能有误）
        if aligned_count == 0:
            logger.debug("Entity Alignment: 所有文档都不对齐，保持原序")
            return docs

        # 按调整后分数重新排序
        scored.sort(key=lambda x: x[1], reverse=True)
        logger.debug(
            f"Entity Alignment: {aligned_count}/{len(docs)} 文档对齐, "
            f"entities={list(query_entities_upper)[:5]}"
        )
        return [doc for doc, _ in scored]

    # ==================== RRF 融合 ====================

    def _rrf_fusion_three_way(
        self,
        vector_results: List[Tuple[Document, float]],
        fts5_results: List[Tuple[Document, float]],
        graph_results: List[Tuple[Document, float]],
        k: int = 60
    ) -> List[Tuple[Document, float]]:
        """
        三路 RRF 融合

        公式:
        RRF_score(doc) = sum_{r in results} 1 / (k + rank_r(doc))

        Returns:
            [(Document, rrf_score), ...] 按 RRF 分数降序
        """
        # 构建文档 ID 映射（使用 page_content hash）
        doc_scores = {}  # {doc_hash: {"doc": Document, "ranks": {"vector": rank, ...}}}

        def add_to_scores(docs, source_name):
            for rank, (doc, score) in enumerate(docs, start=1):
                doc_hash = hash(doc.page_content[:200])  # 使用前200字符作为唯一标识

                if doc_hash not in doc_scores:
                    doc_scores[doc_hash] = {"doc": doc, "ranks": {}}

                doc_scores[doc_hash]["ranks"][source_name] = rank

        add_to_scores(vector_results, "vector")
        add_to_scores(fts5_results, "fts5")
        add_to_scores(graph_results, "graph")

        # 计算 RRF 分数
        rrf_results = []
        for doc_hash, data in doc_scores.items():
            doc = data["doc"]
            ranks = data["ranks"]

            # RRF 公式: sum(1 / (k + rank))
            rrf_score = sum(1.0 / (k + ranks.get(source, 1000)) for source in ["vector", "fts5", "graph"])

            # 添加融合来源信息到 metadata
            doc.metadata['rrf_sources'] = list(ranks.keys())
            doc.metadata['rrf_score'] = rrf_score
            rrf_score = self._apply_chunk_type_parent_boost(doc, rrf_score)

            rrf_results.append((doc, rrf_score))

        # 按 RRF 分数降序排列
        rrf_results.sort(key=lambda x: x[1], reverse=True)

        logger.debug(f"RRF Fusion: 合并 {len(rrf_results)} 个文档")
        return rrf_results

    def _apply_chunk_type_parent_boost(self, doc: Document, score: float) -> float:
        """
        Chunk-type aware score correction:
        - parent/summary receive slight uplift for context integrity
        - child receives slight downweight to avoid fragment over-dominance
        """
        chunk_type = str(doc.metadata.get("chunk_type", "leaf")).lower()
        factors = {
            "parent": 1.08,
            "summary": 1.04,
            "child": 0.98,
            "leaf": 1.0,
        }
        factor = factors.get(chunk_type, 1.0)
        boosted = score * factor
        doc.metadata["chunk_type_factor"] = factor
        doc.metadata["rrf_score_adjusted"] = boosted
        return boosted

    # ==================== 时间衰减 ====================

    def _compute_entity_density(self, text: str) -> float:
        """
        计算实体密度：当前 Chunk 中**已注册实体（EID）**命中数量 / 总词数。

        通过 self.record_manager.fts5_search 在 entity_fts 中检索 chunk 词条对应的
        已注册实体，避免用「大写字母正则」把法律免责声明等全大写文本误判为硬核架构知识。

        Returns:
            实体密度 (0.0 - 1.0)
        """
        words = (text or "").split()
        total_words = len(words)
        if total_words == 0:
            return 0.0

        rm = self.record_manager if self.record_manager is not None else RecordManager()
        # 从 chunk 提取词元作为 FTS5 查询（避免整段原文中的 FTS 操作符干扰）
        tokens = re.findall(r"\b\w{2,}\b", text)[:120]
        fts_query = " ".join(tokens) if tokens else " "

        try:
            hits = rm.fts5_search(fts_query, limit=500)
            eid_count = len(set(eid for eid, _ in hits))
            density = min(1.0, float(eid_count) / total_words)
            return density
        except Exception as e:
            logger.debug("_compute_entity_density fts5_search 失败，退回 0: %s", e)
            return 0.0

    def _apply_adaptive_temporal_decay(
        self,
        docs: List[Tuple[Document, float]],
        current_time: Optional[int] = None
    ) -> List[Tuple[Document, float]]:
        """
        自适应时间衰减

        公式:
        final_score = base_score × exp(-λ_effective × Δt_days)

        其中:
        - λ_effective 取决于 knowledge_depth:
          - STATIC: λ = 0.0003 (约 6.3 年半衰期)
          - DYNAMIC: λ = 0.05 (约 13.9 天半衰期，调整后)
        - 如果 entity_density > threshold，λ_effective *= 0.5

        Returns:
            [(Document, decayed_score), ...] 按衰减后分数降序
        """
        current_time = current_time or int(time.time())
        decayed = []
        # math.exp 在正指数过大时会抛 OverflowError；这里做硬保护，
        # 让异常时间戳样本退化为“不过度衰减”，避免整个检索流程回退到裸向量搜索。
        MAX_EXPONENT = 700.0

        for doc, score in docs:
            # 从 metadata 读取 observation_time 和 knowledge_depth
            observation_time = doc.metadata.get('observation_time') or doc.metadata.get('update_time')

            if not observation_time:
                # 无时间戳，保持原分数
                decayed.append((doc, score))
                continue

            # 计算时间差（天数）
            delta_days = (current_time - observation_time) / 86400

            # 根据 knowledge_depth 选择 λ
            knowledge_depth = doc.metadata.get('knowledge_depth', 'DYNAMIC').upper()

            if knowledge_depth == 'STATIC':
                lambda_effective = self.decay_lambda_static
            else:
                lambda_effective = self.decay_lambda_dynamic

            # 计算实体密度，高密度内容降低衰减
            entity_density = self._compute_entity_density(doc.page_content)
            if entity_density > self.entity_density_threshold:
                lambda_effective *= self.entity_density_decay_factor

            # 应用指数衰减；按 Δ=min(Δ, 700/λ) 做数值钳制，避免 math range error
            if lambda_effective > 0:
                max_delta_days = MAX_EXPONENT / lambda_effective
                if delta_days > max_delta_days:
                    delta_days = max_delta_days

            exponent = -lambda_effective * delta_days
            if not math.isfinite(exponent):
                logger.debug(
                    "Temporal Decay: 非有限指数，跳过衰减。observation_time=%s current_time=%s lambda=%s",
                    observation_time, current_time, lambda_effective
                )
                decay_factor = 1.0
            else:
                exponent = max(-MAX_EXPONENT, min(MAX_EXPONENT, exponent))
                try:
                    decay_factor = math.exp(exponent)
                except OverflowError:
                    logger.debug(
                        "Temporal Decay: exp 溢出，跳过衰减。observation_time=%s current_time=%s exponent=%s",
                        observation_time, current_time, exponent
                    )
                    decay_factor = 1.0
            final_score = score * decay_factor

            # 添加衰减信息到 metadata
            doc.metadata['decay_factor'] = decay_factor
            doc.metadata['entity_density'] = entity_density

            decayed.append((doc, final_score))

        # 按衰减后分数降序排列
        decayed.sort(key=lambda x: x[1], reverse=True)

        logger.debug(f"Temporal Decay: 应用自适应衰减，λ_static={self.decay_lambda_static}, λ_dynamic={self.decay_lambda_dynamic}")
        return decayed

    @staticmethod
    def _normalize_entity_token(raw: Any) -> str:
        token = str(raw or "").strip().upper()
        token = re.sub(r"[^A-Z0-9._-]", "", token)
        return token

    def _extract_doc_entities(self, metadata: Dict[str, Any]) -> set:
        entities: set = set()
        md = metadata or {}

        for key in ("primary_ticker", "eid", "primary_eid"):
            val = md.get(key)
            if isinstance(val, str):
                norm = self._normalize_entity_token(val)
                if norm:
                    entities.add(norm)

        list_like = []
        for key in ("tickers", "entity_eids", "scope_entities"):
            val = md.get(key)
            if isinstance(val, list):
                list_like.extend(val)
            elif isinstance(val, str):
                try:
                    parsed = json.loads(val)
                    if isinstance(parsed, list):
                        list_like.extend(parsed)
                    else:
                        list_like.extend(re.split(r"[,;|/\s]+", val))
                except Exception:
                    list_like.extend(re.split(r"[,;|/\s]+", val))
        for item in list_like:
            norm = self._normalize_entity_token(item)
            if norm:
                entities.add(norm)

        return entities

    @staticmethod
    def _extract_quality_score(metadata: Dict[str, Any]) -> Optional[float]:
        md = metadata or {}
        raw = md.get("quality_score")
        if raw is None:
            return None
        try:
            return float(raw)
        except (TypeError, ValueError):
            return None

    def _apply_scope_quality_adjustment(
        self,
        query: str,
        docs: List[Tuple[Document, float]],
    ) -> List[Tuple[Document, float]]:
        """
        Post-RRF 软重排：
        1) 单实体查询优先同实体 chunk
        2) 接入 cmetadata.quality_score 进行低质量降权
        """
        if not docs:
            return docs

        query_entities = {self._normalize_entity_token(e) for e in self._extract_entity_names(query)}
        query_entities = {e for e in query_entities if e}
        is_single_entity_query = len(query_entities) == 1
        compare_markers = ("对比", "比较", "vs", "versus", "相比", "变化了多少")
        is_compare_query = len(query_entities) >= 2 and any(m in query.lower() for m in compare_markers)

        adjusted: List[Tuple[Document, float]] = []
        for doc, score in docs:
            md = doc.metadata or {}
            doc_entities = self._extract_doc_entities(md)

            scope_weight = 1.0
            if is_single_entity_query:
                if doc_entities and (doc_entities & query_entities):
                    scope_weight = 1.25
                elif doc_entities:
                    scope_weight = 0.7
                else:
                    scope_weight = 0.7
            elif is_compare_query:
                overlap = len(doc_entities & query_entities) if doc_entities else 0
                if overlap >= 2:
                    scope_weight = 1.2
                elif overlap == 1:
                    scope_weight = 0.9
                elif doc_entities:
                    scope_weight = 0.8

            quality_weight = 1.0
            quality = self._extract_quality_score(md)
            if quality is not None:
                if quality < 0.4:
                    quality_weight = 0.3
                elif quality < 0.7:
                    quality_weight = 0.6

            final_score = score * scope_weight * quality_weight
            md["scope_weight"] = scope_weight
            md["quality_weight"] = quality_weight
            if quality is not None:
                md["quality_score"] = quality
            md["score_before_scope_quality"] = score
            md["score_after_scope_quality"] = final_score
            doc.metadata = md
            adjusted.append((doc, final_score))

        adjusted.sort(key=lambda x: x[1], reverse=True)
        return adjusted

    @staticmethod
    def _parse_observation_time(value: Any) -> Optional[int]:
        if value is None or value == "":
            return None
        if isinstance(value, (int, float)):
            return int(value)
        raw = str(value).strip()
        if not raw:
            return None
        if raw.isdigit():
            return int(raw)
        for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S"):
            try:
                dt = datetime.strptime(raw[:19], fmt)
                return int(dt.replace(tzinfo=timezone.utc).timestamp())
            except ValueError:
                continue
        return None

    @staticmethod
    def _month_bounds(year: int, month: int) -> Tuple[int, int]:
        start = datetime(year, month, 1, tzinfo=timezone.utc)
        if month == 12:
            end = datetime(year + 1, 1, 1, tzinfo=timezone.utc) - timedelta(seconds=1)
        else:
            end = datetime(year, month + 1, 1, tzinfo=timezone.utc) - timedelta(seconds=1)
        return int(start.timestamp()), int(end.timestamp())

    @staticmethod
    def _is_market_recency_query(query: str) -> bool:
        q = (query or "").lower()
        markers = (
            "最近市场",
            "市场发生了什么",
            "交易台情绪",
            "market sentiment",
            "what's been happening in the market",
        )
        return any(m in q for m in markers)

    @staticmethod
    def _doc_time_ts(md: Dict[str, Any]) -> Optional[int]:
        obs = HybridRetrieverV3._parse_observation_time(md.get("observation_time"))
        if obs is not None:
            return obs
        pub = str(md.get("publish_date_iso") or "").strip()
        if pub:
            try:
                dt = datetime.strptime(pub, "%Y-%m-%d").replace(tzinfo=timezone.utc)
                return int(dt.timestamp())
            except ValueError:
                return None
        return None

    @staticmethod
    def _is_temporary_source(md: Dict[str, Any]) -> bool:
        source = str((md or {}).get("source") or "").strip().lower()
        if not source:
            return False
        return (
            source.startswith("/var/folders/")
            or source.startswith("/private/var/folders/")
            or source.startswith("/tmp/")
            or "/p0_flowshow_" in source
            or "/output/testset_" in source
            or source.startswith("output/testset_")
        )

    def _filter_temporary_sources(
        self,
        docs_with_scores: List[Tuple[Document, float]],
    ) -> List[Tuple[Document, float]]:
        if not docs_with_scores:
            return docs_with_scores
        filtered: List[Tuple[Document, float]] = []
        dropped = 0
        for doc, score in docs_with_scores:
            md = doc.metadata or {}
            if self._is_temporary_source(md):
                dropped += 1
                continue
            filtered.append((doc, score))
        if dropped:
            logger.info("Dropped %s temporary-source hits before fusion", dropped)
        return filtered

    def _apply_market_recency_bias(
        self,
        query: str,
        docs: List[Tuple[Document, float]],
        window_days: int = 7,
    ) -> List[Tuple[Document, float]]:
        if not docs or not self._is_market_recency_query(query):
            return docs
        now_ts = int(datetime.now(timezone.utc).timestamp())
        window_sec = max(1, int(window_days)) * 86400
        adjusted: List[Tuple[Document, float]] = []
        for doc, score in docs:
            md = doc.metadata or {}
            doc_ts = self._doc_time_ts(md)
            age_sec = (now_ts - doc_ts) if doc_ts is not None else None
            weight = 1.0
            if age_sec is None:
                weight *= 0.85
            elif age_sec <= window_sec:
                weight *= 1.15
            elif age_sec <= (window_sec * 3):
                weight *= 1.0
            else:
                weight *= 0.75
            doc_type = str(md.get("doc_type") or "").lower()
            if doc_type in {"weekly", "research"} and age_sec is not None and age_sec > window_sec:
                weight *= 0.8
                md["doc_type_bias_applied"] = True
            else:
                md["doc_type_bias_applied"] = False
            md["recency_bias_applied"] = True
            md["recency_window_days"] = int(window_days)
            md["score_before_recency_bias"] = score
            md["score_after_recency_bias"] = score * weight
            doc.metadata = md
            adjusted.append((doc, score * weight))
        adjusted.sort(key=lambda x: x[1], reverse=True)
        return adjusted

    def _needs_market_recency_refill(self, docs: List[Tuple[Document, float]], top_k: int) -> bool:
        if not docs:
            return False
        subset = docs[: max(1, top_k)]
        sources = []
        old_count = 0
        now_ts = int(datetime.now(timezone.utc).timestamp())
        for doc, _ in subset:
            md = doc.metadata or {}
            src = str(md.get("source") or md.get("doc_id") or "")
            if src and src not in sources:
                sources.append(src)
            doc_ts = self._doc_time_ts(md)
            if doc_ts is None or (now_ts - doc_ts) > (7 * 86400):
                old_count += 1
        return len(sources) <= 1 and old_count >= max(1, int(len(subset) * 0.7))

    @staticmethod
    def _infer_neighbor_month_window(filters: Dict[str, Any]) -> Optional[Tuple[int, int]]:
        min_obs = filters.get("observation_time_gte")
        max_obs = filters.get("observation_time_lte")
        if min_obs is None or max_obs is None:
            return None
        try:
            min_obs_i = int(min_obs)
            max_obs_i = int(max_obs)
        except (TypeError, ValueError):
            return None
        if max_obs_i < min_obs_i:
            return None
        span = max_obs_i - min_obs_i
        # 以原窗口宽度向两侧各扩一个窗口，作为“近邻月份”近似兜底
        return max(0, min_obs_i - span), max_obs_i + span

    @staticmethod
    def _tag_temporal_retrieval(
        docs: List[Document],
        stage: str,
        reason: str,
    ) -> None:
        """
        统一标记时间过滤阶段与可信度。
        """
        for doc in docs or []:
            md = doc.metadata or {}
            obs = md.get("observation_time")
            parsed = HybridRetrieverV3._parse_observation_time(obs)
            md["temporal_fallback_stage"] = stage
            if parsed is None:
                md["temporal_untrusted"] = True
                md["temporal_fallback_reason"] = "missing_observation_time"
            else:
                md["temporal_untrusted"] = stage != "strict_window"
                md["temporal_fallback_reason"] = (
                    reason if stage != "strict_window" else "strict_window"
                )
            doc.metadata = md

    def _run_temporal_state_machine(
        self,
        query: str,
        filters: Dict[str, Any],
        temporal_constraints: Dict[str, Any],
        k: int,
        enable_fts5: bool,
        enable_graph_hop: bool,
        fts5_near_distance: int,
        enable_rerank: bool,
        enable_temporal_decay: bool,
    ) -> Optional[List[Document]]:
        """
        仅在 strict 时间过滤结果为空时触发，按阶段兜底：
        strict_window -> relaxed_window_same_doc_type -> relaxed_window_neighbor_month
        """
        has_temporal = (
            filters.get("observation_time_gte") is not None
            or filters.get("observation_time_lte") is not None
            or temporal_constraints.get("compare_windows")
        )
        if not has_temporal:
            return None
        if filters.get("_temporal_fallback_attempted"):
            return None

        inferred_doc_types = self._infer_doc_type_filters(query)
        base_filters = dict(filters)
        base_filters["_temporal_fallback_attempted"] = True
        base_filters["_disable_compare_temporal"] = True
        base_filters["strict_observation_time"] = False
        if inferred_doc_types:
            base_filters["doc_type_in"] = inferred_doc_types

        # Stage 1: relaxed_window_same_doc_type
        stage1_filters = dict(base_filters)
        stage1_filters.pop("observation_time_gte", None)
        stage1_filters.pop("observation_time_lte", None)
        docs = self.retrieve(
            query=query,
            k=k,
            enable_fts5=enable_fts5,
            enable_graph_hop=enable_graph_hop,
            fts5_near_distance=fts5_near_distance,
            enable_rerank=enable_rerank,
            enable_temporal_decay=enable_temporal_decay,
            metadata_filters=stage1_filters,
        )
        if docs:
            self._tag_temporal_retrieval(
                docs,
                stage="relaxed_window_same_doc_type",
                reason="window_relaxed",
            )
            return docs

        # Stage 2: relaxed_window_neighbor_month
        neighbor = self._infer_neighbor_month_window(filters)
        if not neighbor:
            return []
        stage2_filters = dict(base_filters)
        stage2_filters["observation_time_gte"] = neighbor[0]
        stage2_filters["observation_time_lte"] = neighbor[1]
        docs = self.retrieve(
            query=query,
            k=k,
            enable_fts5=enable_fts5,
            enable_graph_hop=enable_graph_hop,
            fts5_near_distance=fts5_near_distance,
            enable_rerank=enable_rerank,
            enable_temporal_decay=enable_temporal_decay,
            metadata_filters=stage2_filters,
        )
        if docs:
            self._tag_temporal_retrieval(
                docs,
                stage="relaxed_window_neighbor_month",
                reason="cross_month_backfill",
            )
        return docs

    def _extract_temporal_constraints(self, query: str) -> Dict[str, Any]:
        text = query or ""
        lowered = text.lower()
        constraints: Dict[str, Any] = {}
        current_year = datetime.now(timezone.utc).year
        month_name_map = {
            "january": 1, "jan": 1,
            "february": 2, "feb": 2,
            "march": 3, "mar": 3,
            "april": 4, "apr": 4,
            "may": 5,
            "june": 6, "jun": 6,
            "july": 7, "jul": 7,
            "august": 8, "aug": 8,
            "september": 9, "sep": 9, "sept": 9,
            "october": 10, "oct": 10,
            "november": 11, "nov": 11,
            "december": 12, "dec": 12,
        }

        points: List[Tuple[int, int, int]] = []
        for month_raw, day_raw in re.findall(r"(?<!\d)(\d{1,2})\s*月\s*(\d{1,2})\s*日?", text):
            month = int(month_raw)
            day = int(day_raw)
            if not (1 <= month <= 12):
                continue
            last_day = calendar.monthrange(current_year, month)[1]
            if 1 <= day <= last_day:
                points.append((current_year, month, day))

        months = sorted({
            int(m) for m in re.findall(r"(?<!\d)(\d{1,2})\s*月(?!\s*\d)", text)
            if 1 <= int(m) <= 12
        })
        english_months: List[int] = []
        for token in re.findall(r"\b(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\b", lowered):
            month_num = month_name_map.get(token)
            if month_num and month_num not in english_months:
                english_months.append(month_num)
        english_months.sort()
        if not months and english_months:
            months = english_months
        elif english_months:
            for month_num in english_months:
                if month_num not in months:
                    months.append(month_num)
            months.sort()

        if points:
            dt = datetime(points[0][0], points[0][1], points[0][2], tzinfo=timezone.utc)
            constraints["observation_time_gte"] = int((dt - timedelta(days=7)).timestamp())
            constraints["observation_time_lte"] = int((dt + timedelta(days=7)).timestamp())
            constraints["date_points"] = points
        elif len(months) == 1:
            gte, lte = self._month_bounds(current_year, months[0])
            constraints["observation_time_gte"] = gte
            constraints["observation_time_lte"] = lte
            constraints["months"] = months

        has_compare = any(
            token in lowered
            for token in (
                "对比", "比较", "相比", "vs", "versus",
                "compare", "comparing", "compared", "comparison",
                "change", "changed", "shift", "difference", "diff",
            )
        )
        if has_compare and len(months) >= 2:
            compare_windows = []
            for month in months[:2]:
                gte, lte = self._month_bounds(current_year, month)
                compare_windows.append({
                    "observation_time_gte": gte,
                    "observation_time_lte": lte,
                    "label": f"{current_year}-{month:02d}",
            })
            constraints["compare_windows"] = compare_windows
        elif has_compare and len(months) == 1:
            # 处理英文比较句里仅显式出现一个月份、但存在早晚时间锚点的情况
            if "early january" in lowered and months[0] == 1:
                constraints["compare_windows"] = [
                    {
                        "observation_time_gte": int(datetime(current_year, 1, 1, tzinfo=timezone.utc).timestamp()),
                        "observation_time_lte": int(datetime(current_year, 1, 10, 23, 59, 59, tzinfo=timezone.utc).timestamp()),
                        "label": f"{current_year}-01-early",
                    },
                    {
                        "observation_time_gte": int(datetime(current_year, 3, 20, tzinfo=timezone.utc).timestamp()),
                        "observation_time_lte": int(datetime(current_year, 3, 31, 23, 59, 59, tzinfo=timezone.utc).timestamp()),
                        "label": f"{current_year}-03-late",
                    },
                ]
            elif "late march" in lowered and months[0] == 3:
                constraints["compare_windows"] = [
                    {
                        "observation_time_gte": int(datetime(current_year, 1, 1, tzinfo=timezone.utc).timestamp()),
                        "observation_time_lte": int(datetime(current_year, 1, 10, 23, 59, 59, tzinfo=timezone.utc).timestamp()),
                        "label": f"{current_year}-01-early",
                    },
                    {
                        "observation_time_gte": int(datetime(current_year, 3, 20, tzinfo=timezone.utc).timestamp()),
                        "observation_time_lte": int(datetime(current_year, 3, 31, 23, 59, 59, tzinfo=timezone.utc).timestamp()),
                        "label": f"{current_year}-03-late",
                    },
                ]

        if "3月底" in text or "late march" in lowered:
            gte = int(datetime(current_year, 3, 20, tzinfo=timezone.utc).timestamp())
            lte = int(datetime(current_year, 3, 31, 23, 59, 59, tzinfo=timezone.utc).timestamp())
            constraints["observation_time_gte"] = gte
            constraints["observation_time_lte"] = lte
        elif "1月初" in text or "early january" in lowered:
            gte = int(datetime(current_year, 1, 1, tzinfo=timezone.utc).timestamp())
            lte = int(datetime(current_year, 1, 10, 23, 59, 59, tzinfo=timezone.utc).timestamp())
            constraints["observation_time_gte"] = gte
            constraints["observation_time_lte"] = lte

        return constraints

    # ==================== 主检索接口 ====================

    def retrieve(
        self,
        query: str,
        k: int = 5,
        enable_fts5: bool = True,
        enable_graph_hop: bool = True,
        fts5_near_distance: int = None,
        enable_rerank: bool = True,
        enable_temporal_decay: bool = True,
        metadata_filters: Optional[Dict[str, Any]] = None,
    ) -> List[Document]:
        """
        主检索入口

        流程:
        1. 并行执行三路召回
        2. RRF 融合
        3. 应用时间衰减
        4. FlashRank 重排序
        5. 返回 top-k

        Args:
            query: 用户查询
            k: 返回文档数
            enable_fts5: 是否启用 FTS5 因果搜索
            enable_graph_hop: 是否启用图跳跃
            fts5_near_distance: NEAR 距离 (3-10)
            enable_rerank: 是否使用 FlashRank 精排
            enable_temporal_decay: 是否应用时间衰减

        Returns:
            检索到的文档列表
        """
        logger.info(f"🔍 检索查询: {query}")
        filters = self._resolve_metadata_filters(metadata_filters)
        temporal_constraints = self._extract_temporal_constraints(query)
        if temporal_constraints.get("observation_time_gte") is not None:
            filters.setdefault("observation_time_gte", temporal_constraints["observation_time_gte"])
        if temporal_constraints.get("observation_time_lte") is not None:
            filters.setdefault("observation_time_lte", temporal_constraints["observation_time_lte"])

        if temporal_constraints.get("compare_windows") and not filters.get("_disable_compare_temporal"):
            compare_windows = temporal_constraints["compare_windows"]
            per_window_k = max(2, k // max(len(compare_windows), 1))
            min_per_window = 2
            inferred_doc_types = self._infer_doc_type_filters(query)
            merged_docs: List[Document] = []
            seen_keys = set()
            window_hits: List[List[Document]] = []
            for window in compare_windows:
                window_filters = dict(filters)
                window_filters.update(window)
                window_filters["_disable_compare_temporal"] = True
                if inferred_doc_types:
                    window_filters["doc_type_in"] = inferred_doc_types
                docs = self.retrieve(
                    query=query,
                    k=per_window_k,
                    enable_fts5=enable_fts5,
                    enable_graph_hop=enable_graph_hop,
                    fts5_near_distance=fts5_near_distance,
                    enable_rerank=enable_rerank,
                    enable_temporal_decay=enable_temporal_decay,
                    metadata_filters=window_filters,
                )
                window_hits.append(docs)
                for doc in docs:
                    key = (
                        str((doc.metadata or {}).get("content_hash") or ""),
                        doc.page_content[:200],
                    )
                    if key in seen_keys:
                        continue
                    seen_keys.add(key)
                    md = doc.metadata or {}
                    md["temporal_fallback_stage"] = "strict_window"
                    md["temporal_untrusted"] = False
                    md["temporal_fallback_reason"] = "strict_window"
                    md["compare_window_label"] = str(window.get("label") or "")
                    doc.metadata = md
                    merged_docs.append(doc)

            # compare 硬配额：每个窗口至少 min_per_window 条，若不足则单窗补检。
            for idx, docs in enumerate(window_hits):
                if len(docs) >= min_per_window:
                    continue
                window = compare_windows[idx]
                refill_filters = dict(filters)
                refill_filters.update(window)
                refill_filters["_disable_compare_temporal"] = True
                refill_filters["strict_observation_time"] = False
                if inferred_doc_types:
                    refill_filters["doc_type_in"] = inferred_doc_types
                refill = self.retrieve(
                    query=query,
                    k=max(min_per_window + 2, per_window_k),
                    enable_fts5=enable_fts5,
                    enable_graph_hop=enable_graph_hop,
                    fts5_near_distance=fts5_near_distance,
                    enable_rerank=enable_rerank,
                    enable_temporal_decay=enable_temporal_decay,
                    metadata_filters=refill_filters,
                )
                self._tag_temporal_retrieval(
                    refill,
                    stage="relaxed_window_same_doc_type",
                    reason="window_relaxed",
                )
                for doc in refill:
                    key = (
                        str((doc.metadata or {}).get("content_hash") or ""),
                        doc.page_content[:200],
                    )
                    if key in seen_keys:
                        continue
                    seen_keys.add(key)
                    md = doc.metadata or {}
                    md["compare_window_label"] = str(window.get("label") or "")
                    doc.metadata = md
                    merged_docs.append(doc)

            # 保证窗口均衡：优先从每个窗口取 min_per_window 条，再补齐其余结果。
            by_window: Dict[str, List[Document]] = {}
            for doc in merged_docs:
                label = str((doc.metadata or {}).get("compare_window_label") or "")
                by_window.setdefault(label, []).append(doc)

            balanced: List[Document] = []
            seen_balanced = set()
            for window in compare_windows:
                label = str(window.get("label") or "")
                picks = by_window.get(label, [])
                for doc in picks[:min_per_window]:
                    key = (
                        str((doc.metadata or {}).get("content_hash") or ""),
                        doc.page_content[:200],
                    )
                    if key in seen_balanced:
                        continue
                    seen_balanced.add(key)
                    balanced.append(doc)
            for doc in merged_docs:
                key = (
                    str((doc.metadata or {}).get("content_hash") or ""),
                    doc.page_content[:200],
                )
                if key in seen_balanced:
                    continue
                seen_balanced.add(key)
                balanced.append(doc)
            if balanced:
                return balanced[:k]

        # 0. 跨语言翻译：中文查询 → 英文（用于英文优化的 embedding 模型）
        from rag.query_expansion import translate_query_to_english
        english_query = translate_query_to_english(query)
        use_bilingual = (english_query != query)
        if use_bilingual:
            logger.info(f"   🌐 双语检索: EN='{english_query[:80]}...'")

        # 1. 并行召回
        # 当双语时，英文查询为主向量搜索（英文 embedding 模型匹配更佳）
        primary_vector_query = english_query if use_bilingual else query
        retrieval_query = english_query if use_bilingual else query

        with ThreadPoolExecutor(max_workers=4) as executor:
            # 主向量搜索（英文查询 or 原始查询）
            vector_future_primary = executor.submit(
                self._vector_search, primary_vector_query, self.vector_k, filters
            )
            # 补充向量搜索：中文原始查询（仅当双语时，补充 k/2）
            vector_future_secondary = None
            if use_bilingual:
                vector_future_secondary = executor.submit(
                    self._vector_search, query, max(self.vector_k // 2, 4), filters
                )

            fts5_future = None
            if enable_fts5:
                fts5_future = executor.submit(
                    self._fts5_causal_search, retrieval_query, self.fts5_k, fts5_near_distance, filters
                )

            graph_future = None
            if enable_graph_hop and self.neo4j_driver:
                graph_future = executor.submit(
                    self._graph_hop_search, retrieval_query, self.graph_hop_k, filters
                )

            # 收集结果：英文查询结果在前（优先级更高）
            vector_results = vector_future_primary.result()
            if vector_future_secondary:
                cn_results = vector_future_secondary.result()
                # 去重追加中文结果
                seen = {hash(doc.page_content[:200]) for doc, _ in vector_results}
                for doc, score in cn_results:
                    content_hash = hash(doc.page_content[:200])
                    if content_hash not in seen:
                        vector_results.append((doc, score))
                        seen.add(content_hash)
            fts5_results = fts5_future.result() if fts5_future else []
            graph_results = graph_future.result() if graph_future else []

        vector_results = self._filter_temporary_sources(vector_results)
        fts5_results = self._filter_temporary_sources(fts5_results)
        graph_results = self._filter_temporary_sources(graph_results)

        logger.info(f"   召回统计: Vector={len(vector_results)}, FTS5={len(fts5_results)}, Graph={len(graph_results)}")

        # 2. RRF 融合
        fused_docs = self._rrf_fusion_three_way(
            vector_results, fts5_results, graph_results, self.rrf_k
        )
        fused_docs = self._apply_metadata_filters(fused_docs, filters)
        fused_docs = self._apply_market_recency_bias(query, fused_docs, window_days=7)
        if not fused_docs:
            fallback_docs = self._run_temporal_state_machine(
                query=query,
                filters=filters,
                temporal_constraints=temporal_constraints,
                k=k,
                enable_fts5=enable_fts5,
                enable_graph_hop=enable_graph_hop,
                fts5_near_distance=fts5_near_distance,
                enable_rerank=enable_rerank,
                enable_temporal_decay=enable_temporal_decay,
            )
            if fallback_docs is not None:
                logger.warning(
                    "Temporal filter returned 0 docs; state-machine fallback stage=%s",
                    (fallback_docs[0].metadata or {}).get("temporal_fallback_stage") if fallback_docs else "none",
                )
                return fallback_docs
        elif (
            self._is_market_recency_query(query)
            and not filters.get("_market_recency_refill_attempted")
            and self._needs_market_recency_refill(fused_docs, k)
        ):
            refill_filters = dict(filters)
            refill_filters["_market_recency_refill_attempted"] = True
            refill_filters["strict_observation_time"] = False
            refill_filters["doc_type_in"] = ["trading_desk", "tmtb_wrap", "flow_show"]
            now_ts = int(datetime.now(timezone.utc).timestamp())
            refill_filters["observation_time_gte"] = now_ts - (7 * 86400)
            refill_filters["observation_time_lte"] = now_ts + 86400
            supplemental = self.retrieve(
                query=query,
                k=max(2, k // 2),
                enable_fts5=enable_fts5,
                enable_graph_hop=enable_graph_hop,
                fts5_near_distance=fts5_near_distance,
                enable_rerank=enable_rerank,
                enable_temporal_decay=enable_temporal_decay,
                metadata_filters=refill_filters,
            )
            for d in supplemental:
                md = d.metadata or {}
                md["fallback_reason"] = "single_old_source_refill"
                d.metadata = md
            seen = {(str((doc.metadata or {}).get("content_hash") or ""), doc.page_content[:200]) for doc, _ in fused_docs}
            for doc in supplemental:
                key = (str((doc.metadata or {}).get("content_hash") or ""), doc.page_content[:200])
                if key in seen:
                    continue
                seen.add(key)
                fused_docs.append((doc, float((doc.metadata or {}).get("score_after_recency_bias") or 0.01)))
            fused_docs = self._apply_market_recency_bias(query, fused_docs, window_days=7)
        elif (
            filters.get("observation_time_gte") is not None
            or filters.get("observation_time_lte") is not None
            or temporal_constraints.get("compare_windows")
        ):
            self._tag_temporal_retrieval(
                [doc for doc, _ in fused_docs],
                stage="strict_window",
                reason="strict_window",
            )
        fused_docs = self._apply_scope_quality_adjustment(query, fused_docs)

        # 3. 时间衰减
        if enable_temporal_decay:
            fused_docs = self._apply_adaptive_temporal_decay(fused_docs)

        # 3.5 Graph feature boost (V2)
        if self.graph_feature_injector:
            fused_docs = self.graph_feature_injector.apply_to_documents(fused_docs)

        # 3.7 Parent-document aggregation (V2)
        if self.enable_parent_doc_retrieval:
            fused_docs = self._parent_document_aggregation(fused_docs)

        # 4. 重排序（FlashRank 使用英文查询，因为 ms-marco-MultiBERT 也是英文优化）
        rerank_query = english_query if use_bilingual else query
        if enable_rerank and self.use_flashrank and fused_docs:
            docs_only = [doc for doc, score in fused_docs]
            try:
                rerank_request = RerankRequest(query=rerank_query, passages=[
                    {"text": doc.page_content} for doc in docs_only
                ])
                reranked = self.reranker.rerank(rerank_request)

                # 按 rerank score 重新排序
                reranked_docs = []
                for result in reranked:
                    raw_idx = result.get("index", result.get("id"))
                    try:
                        idx = int(raw_idx)
                    except (TypeError, ValueError):
                        logger.debug(f"FlashRank 返回无效索引，已跳过: {result}")
                        continue

                    if 0 <= idx < len(docs_only):
                        rerank_score = result.get("score", 0.0)
                        docs_only[idx].metadata["rerank_score"] = rerank_score
                        reranked_docs.append(docs_only[idx])
                    else:
                        logger.debug(f"FlashRank 返回越界索引，已跳过: idx={idx}, total={len(docs_only)}")

                logger.info(f"   ✅ FlashRank 重排序完成")

                # 4.5 Ensemble re-scoring (V2, after FlashRank)
                if self.ensemble_scorer:
                    reranked_with_scores = [
                        (doc, doc.metadata.get('rerank_score', 0.0))
                        for doc in reranked_docs
                    ]
                    reranked_with_scores = self.ensemble_scorer.rescore(
                        rerank_query, reranked_with_scores
                    )
                    reranked_docs = [doc for doc, _ in reranked_with_scores]
                    logger.info("   ✅ Ensemble re-scoring 完成")

                # 4.7 Entity alignment penalty
                if self.enable_entity_alignment:
                    reranked_docs = self._apply_entity_alignment_penalty(
                        query, reranked_docs, self.entity_alignment_penalty
                    )

                return reranked_docs[:k]

            except Exception as e:
                logger.warning(f"⚠️  FlashRank 重排序失败: {e}，使用原始排序")

        # 5. Ensemble re-scoring without FlashRank (V2)
        if self.ensemble_scorer and fused_docs:
            fused_docs = self.ensemble_scorer.rescore(rerank_query, fused_docs)

        # 5.5 Entity alignment penalty (non-FlashRank path)
        if self.enable_entity_alignment:
            plain_docs = [doc for doc, _ in fused_docs]
            plain_docs = self._apply_entity_alignment_penalty(
                query, plain_docs, self.entity_alignment_penalty
            )
            return plain_docs[:k]

        # 6. 返回 top-k
        return [doc for doc, score in fused_docs[:k]]

    @staticmethod
    def _infer_doc_type_filters(query: str) -> List[str]:
        q = (query or "").lower()
        out: List[str] = []
        if any(token in q for token in ("flow show", "bull & bear", "aum", "私人客户", "资金流向")):
            out.append("flow_show")
        if any(token in q for token in ("交易台", "trading desk", "morning wrap", "eod wrap", "tmtb")):
            out.extend(["trading_desk", "tmtb_wrap"])
        # stable unique order
        seen = set()
        uniq = []
        for x in out:
            if x not in seen:
                seen.add(x)
                uniq.append(x)
        return uniq

    def _resolve_metadata_filters(
        self, incoming: Optional[Dict[str, Any]]
    ) -> Dict[str, Any]:
        merged: Dict[str, Any] = {}
        if incoming:
            merged.update(incoming)

        env_defaults = {
            "source": os.getenv("RETRIEVAL_FILTER_SOURCE", "").strip(),
            "knowledge_depth": os.getenv("RETRIEVAL_FILTER_KNOWLEDGE_DEPTH", "").strip(),
            "chunk_type": os.getenv("RETRIEVAL_FILTER_CHUNK_TYPE", "").strip(),
        }
        for k, v in env_defaults.items():
            if v and k not in merged:
                merged[k] = v

        min_ut = os.getenv("RETRIEVAL_MIN_UPDATE_TIME", "").strip()
        max_ut = os.getenv("RETRIEVAL_MAX_UPDATE_TIME", "").strip()
        if min_ut and "min_update_time" not in merged:
            merged["min_update_time"] = int(min_ut)
        if max_ut and "max_update_time" not in merged:
            merged["max_update_time"] = int(max_ut)
        if "strict_observation_time" not in merged:
            merged["strict_observation_time"] = (
                os.getenv("RETRIEVAL_STRICT_OBSERVATION_TIME", "false").strip().lower()
                in ("1", "true", "yes")
            )
        else:
            val = merged["strict_observation_time"]
            if isinstance(val, str):
                merged["strict_observation_time"] = val.strip().lower() in ("1", "true", "yes")
            else:
                merged["strict_observation_time"] = bool(val)
        return merged

    @staticmethod
    def _to_vector_filter(filters: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        if not filters:
            return {}
        # PGVector JSONB filter works best with exact string matches.
        allowed = ("doc_id", "source", "chunk_type", "knowledge_depth", "parent_doc_id")
        out: Dict[str, Any] = {}
        for key in allowed:
            v = filters.get(key)
            if isinstance(v, str) and v.strip():
                out[key] = v.strip()
        return out

    def _build_sql_metadata_clause(
        self, filters: Optional[Dict[str, Any]]
    ) -> Tuple[str, Dict[str, Any]]:
        if not filters:
            return "", {}

        clauses: List[str] = []
        params: Dict[str, Any] = {}
        text_fields = ("doc_id", "source", "chunk_type", "knowledge_depth", "parent_doc_id")
        for field in text_fields:
            value = filters.get(field)
            if isinstance(value, str) and value.strip():
                pname = f"f_{field}"
                clauses.append(f"cmetadata->>'{field}' = :{pname}")
                params[pname] = value.strip()

        doc_type_in = filters.get("doc_type_in")
        if isinstance(doc_type_in, list):
            valid = [str(x).strip() for x in doc_type_in if str(x).strip()]
            if valid:
                placeholders = []
                for i, val in enumerate(valid):
                    pname = f"f_doc_type_in_{i}"
                    placeholders.append(f":{pname}")
                    params[pname] = val
                clauses.append(f"(cmetadata->>'doc_type') IN ({', '.join(placeholders)})")

        min_ut = filters.get("min_update_time")
        if min_ut is not None:
            clauses.append(
                "(cmetadata->>'update_time') ~ '^[0-9]+$' AND "
                "(cmetadata->>'update_time')::BIGINT >= :f_min_update_time"
            )
            params["f_min_update_time"] = int(min_ut)

        max_ut = filters.get("max_update_time")
        if max_ut is not None:
            clauses.append(
                "(cmetadata->>'update_time') ~ '^[0-9]+$' AND "
                "(cmetadata->>'update_time')::BIGINT <= :f_max_update_time"
            )
            params["f_max_update_time"] = int(max_ut)

        strict_obs = bool(filters.get("strict_observation_time", False))
        min_obs = filters.get("observation_time_gte")
        if min_obs is not None:
            if strict_obs:
                clauses.append(
                    "(cmetadata->>'observation_time') ~ '^[0-9]+$' AND "
                    "(cmetadata->>'observation_time')::BIGINT >= :f_observation_time_gte"
                )
            else:
                clauses.append(
                    "((cmetadata->>'observation_time') IS NULL "
                    "OR (cmetadata->>'observation_time') = '' "
                    "OR ((cmetadata->>'observation_time') ~ '^[0-9]+$' "
                    "AND (cmetadata->>'observation_time')::BIGINT >= :f_observation_time_gte))"
                )
            params["f_observation_time_gte"] = int(min_obs)

        max_obs = filters.get("observation_time_lte")
        if max_obs is not None:
            if strict_obs:
                clauses.append(
                    "(cmetadata->>'observation_time') ~ '^[0-9]+$' AND "
                    "(cmetadata->>'observation_time')::BIGINT <= :f_observation_time_lte"
                )
            else:
                clauses.append(
                    "((cmetadata->>'observation_time') IS NULL "
                    "OR (cmetadata->>'observation_time') = '' "
                    "OR ((cmetadata->>'observation_time') ~ '^[0-9]+$' "
                    "AND (cmetadata->>'observation_time')::BIGINT <= :f_observation_time_lte))"
                )
            params["f_observation_time_lte"] = int(max_obs)

        if not clauses:
            return "", {}
        return " AND ".join(f"({c})" for c in clauses), params

    def _apply_metadata_filters(
        self,
        docs_with_scores: List[Tuple[Document, float]],
        filters: Optional[Dict[str, Any]],
    ) -> List[Tuple[Document, float]]:
        # Guard against upstream metadata=None
        for doc, _ in docs_with_scores:
            if doc.metadata is None:
                doc.metadata = {}
        if not filters:
            return docs_with_scores
        return [
            (doc, score)
            for doc, score in docs_with_scores
            if self._doc_passes_metadata_filters(doc, filters)
        ]

    def _sanitize_null_cmetadata(self) -> None:
        """Best-effort cleanup for PGVector rows with NULL cmetadata."""
        try:
            with self.db_engine.begin() as conn:
                conn.execute(
                    text(
                        "UPDATE langchain_pg_embedding "
                        "SET cmetadata = '{}'::jsonb "
                        "WHERE cmetadata IS NULL"
                    )
                )
        except Exception as exc:
            logger.warning(f"Vector metadata repair skipped: {exc}")

    @staticmethod
    def _doc_passes_metadata_filters(doc: Document, filters: Dict[str, Any]) -> bool:
        md = doc.metadata or {}
        text_fields = ("doc_id", "source", "chunk_type", "knowledge_depth", "parent_doc_id")
        for field in text_fields:
            wanted = filters.get(field)
            if isinstance(wanted, str) and wanted.strip():
                if str(md.get(field, "")).strip() != wanted.strip():
                    return False

        doc_type_in = filters.get("doc_type_in")
        if isinstance(doc_type_in, list):
            valid = {str(x).strip() for x in doc_type_in if str(x).strip()}
            if valid and str(md.get("doc_type", "")).strip() not in valid:
                return False

        update_raw = md.get("update_time")
        if update_raw is not None:
            try:
                update_time = int(update_raw)
            except (TypeError, ValueError):
                update_time = None
        else:
            update_time = None

        min_ut = filters.get("min_update_time")
        if min_ut is not None:
            if update_time is None or update_time < int(min_ut):
                return False
        max_ut = filters.get("max_update_time")
        if max_ut is not None:
            if update_time is None or update_time > int(max_ut):
                return False

        observation_time = HybridRetrieverV3._parse_observation_time(md.get("observation_time"))
        strict_obs = bool(filters.get("strict_observation_time", False))
        min_obs = filters.get("observation_time_gte")
        if min_obs is not None:
            if strict_obs and (observation_time is None or observation_time < int(min_obs)):
                return False
            if (not strict_obs) and (observation_time is not None and observation_time < int(min_obs)):
                return False
        max_obs = filters.get("observation_time_lte")
        if max_obs is not None:
            if strict_obs and (observation_time is None or observation_time > int(max_obs)):
                return False
            if (not strict_obs) and (observation_time is not None and observation_time > int(max_obs)):
                return False
        return True

    # ==================== V2: Parent-Document Aggregation ====================

    def _parent_document_aggregation(
        self,
        docs_with_scores: List[Tuple[Document, float]],
        max_parents: int = 3,
    ) -> List[Tuple[Document, float]]:
        """
        Parent-Document Retrieval (V2):
        1. For each child hit, find its parent_content_hash
        2. Group children by parent
        3. For top-scoring parent groups, fetch parent + summary chunks
        4. Return: [parent, summary, child1, child2, ...] per group

        Gives the LLM both broad context (parent/summary) and
        specific evidence (children). Legacy V1 chunks without
        parent_content_hash are passed through unchanged.
        """
        from collections import defaultdict

        parent_groups: defaultdict[Tuple[str, str], List[Tuple[Document, float]]] = defaultdict(list)
        ungrouped: List[Tuple[Document, float]] = []

        for doc, score in docs_with_scores:
            parent_key = self._parent_group_key(doc)
            if parent_key:
                parent_groups[parent_key].append((doc, score))
            else:
                ungrouped.append((doc, score))

        if not parent_groups:
            return docs_with_scores  # No V2 chunks, return as-is

        # Score parents by max child score
        parent_scores = {
            parent_key: max(s for _, s in children)
            for parent_key, children in parent_groups.items()
        }
        top_parents = sorted(
            parent_scores.items(), key=lambda x: x[1], reverse=True
        )[:max_parents]

        # Fetch parent and summary chunks from DB
        aggregated: List[Tuple[Document, float]] = []
        try:
            with self.db_engine.connect() as conn:
                for (doc_id, parent_hash), parent_score in top_parents:
                    # Fetch parent chunk
                    result = conn.execute(
                        text(
                            "SELECT document, cmetadata FROM langchain_pg_embedding "
                            "WHERE cmetadata->>'content_hash' = :hash "
                            "AND cmetadata->>'doc_id' = :doc_id "
                            "AND cmetadata->>'chunk_type' = 'parent' "
                            "LIMIT 1"
                        ),
                        {"hash": parent_hash, "doc_id": doc_id},
                    )
                    for row in result:
                        meta = row[1] if isinstance(row[1], dict) else {}
                        parent_doc = Document(page_content=row[0], metadata=meta)
                        parent_doc.metadata["retrieval_role"] = "parent"
                        aggregated.append((parent_doc, parent_score))

                    # Fetch summary chunk
                    result = conn.execute(
                        text(
                            "SELECT document, cmetadata FROM langchain_pg_embedding "
                            "WHERE cmetadata->>'parent_content_hash' = :hash "
                            "AND cmetadata->>'doc_id' = :doc_id "
                            "AND cmetadata->>'chunk_type' = 'summary' "
                            "LIMIT 1"
                        ),
                        {"hash": parent_hash, "doc_id": doc_id},
                    )
                    for row in result:
                        meta = row[1] if isinstance(row[1], dict) else {}
                        summary_doc = Document(page_content=row[0], metadata=meta)
                        summary_doc.metadata["retrieval_role"] = "summary"
                        aggregated.append((summary_doc, parent_score * 0.9))

                    # Add original child hits
                    for doc, score in parent_groups[(doc_id, parent_hash)]:
                        doc.metadata["retrieval_role"] = "child"
                        aggregated.append((doc, score))
        except Exception as e:
            logger.warning(f"Parent-doc aggregation DB query failed: {e}")
            # Fall back to original results
            return docs_with_scores

        # Add ungrouped docs (legacy V1 chunks)
        for doc, score in ungrouped:
            doc.metadata["retrieval_role"] = "legacy"
            aggregated.append((doc, score))

        aggregated.sort(key=lambda x: x[1], reverse=True)
        return aggregated

    @staticmethod
    def _parent_group_key(doc: Document) -> Optional[Tuple[str, str]]:
        doc_id = str(doc.metadata.get("doc_id", "")).strip()
        parent_hash = str(doc.metadata.get("parent_content_hash", "")).strip()
        if not doc_id or not parent_hash:
            return None
        return (doc_id, parent_hash)
