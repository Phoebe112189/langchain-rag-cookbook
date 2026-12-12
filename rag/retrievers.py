"""
高性能混合检索工具 - HybridRetriever
整合 Vector + BM25 + RRF Fusion + Reranker

Features:
1. Vector Part: 使用 PGVector + NVIDIA Embeddings
2. BM25 Part: 基于 PostgreSQL 全文检索或本地 BM25
3. Fusion: 使用 RRF (Reciprocal Rank Fusion) 算法合并
4. Reranker: 使用 FlashRank 或 LLM Scoring 精排
"""
import os
import json
import re
import logging
from typing import List, Dict, Any, Optional, Tuple
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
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

from langchain.tools import tool
from langchain_core.documents import Document
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings
from rag.llm_factory import build_primary_llm
from langchain_core.messages import HumanMessage
from sqlalchemy import create_engine, text

# 针对 LangChain 依赖环境的优化
try:
    from langchain_postgres import PGVector
    USE_LANGCHAIN_POSTGRES = True
except ImportError:
    from langchain_community.vectorstores import PGVector
    USE_LANGCHAIN_POSTGRES = False

# 尝试导入 FlashRank
try:
    from flashrank import Ranker, RerankRequest
    FLASHRANK_AVAILABLE = True
except ImportError:
    FLASHRANK_AVAILABLE = False

# 尝试导入 BM25
try:
    from rank_bm25 import BM25Okapi
    BM25_AVAILABLE = True
except ImportError:
    BM25_AVAILABLE = False

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class HybridRetriever:
    """
    高性能混合检索器
    
    检索流程：
    1. Vector Search: 语义相似度检索
    2. BM25/Full-Text Search: 关键词精准匹配
    3. RRF Fusion: 合并两路结果
    4. Reranker: 精排返回 Top-K
    """
    
    def __init__(
        self,
        collection_name: str = "financial-kb",
        database_url: Optional[str] = None,
        embeddings: Optional[Any] = None,
        reranker_model: str = "ms-marco-MultiBERT-L-12",
        use_flashrank: bool = True,
        use_llm_rerank: bool = False,
        llm: Optional[Any] = None,
        vector_k: int = 10,
        bm25_k: int = 10,
        final_k: int = 5,
        rrf_k: int = 60
    ):
        """
        初始化 HybridRetriever
        
        Args:
            collection_name: PGVector 集合名称
            database_url: 数据库连接 URL
            embeddings: Embedding 模型
            reranker_model: FlashRank 模型名称
            use_flashrank: 是否使用 FlashRank 重排序
            use_llm_rerank: 是否使用 LLM 重排序（备选方案）
            llm: LLM 实例（用于 LLM 重排序）
            vector_k: 向量检索返回数量
            bm25_k: BM25 检索返回数量
            final_k: 最终返回数量
            rrf_k: RRF 算法的 k 参数
        """
        self.collection_name = collection_name
        self.database_url = database_url or os.getenv("DATABASE_URL")
        if self.database_url and self.database_url.startswith("postgres://"):
            self.database_url = self.database_url.replace("postgres://", "postgresql://", 1)
        
        # 初始化 Embeddings
        if embeddings is not None:
            self.embeddings = embeddings
        elif (os.getenv("EMBEDDING_PROVIDER", "local") or "local").strip().lower() in {
            "local", "lmstudio", "llama_cpp", "openai_compatible"
        }:
            from rag.embeddings_local import OpenAICompatibleEmbeddings

            self.embeddings = OpenAICompatibleEmbeddings()
        else:
            self.embeddings = NVIDIAEmbeddings(
                model="nvidia/nv-embedqa-e5-v5",
                api_key=os.getenv("NVIDIA_API_KEY"),
                truncate="END"
            )
        
        # 数据库引擎
        self.db_engine = create_engine(self.database_url, pool_size=5, max_overflow=10)
        
        # 初始化 VectorStore
        self._init_vector_store()
        
        # Reranker 配置
        self.reranker_provider = (os.getenv("RERANKER_PROVIDER", "auto") or "auto").strip().lower()
        if self.reranker_provider == "auto":
            try:
                import sentence_transformers  # noqa: F401

                self.reranker_provider = "bge"
            except ImportError:
                self.reranker_provider = "flashrank"
        self.local_reranker = None
        if self.reranker_provider in {"bge", "local", "cross_encoder"}:
            from rag.local_reranker import LocalCrossEncoderReranker

            self.local_reranker = LocalCrossEncoderReranker()
        self.use_flashrank = use_flashrank and FLASHRANK_AVAILABLE
        self.use_llm_rerank = use_llm_rerank
        self.llm = llm
        
        if self.use_flashrank:
            try:
                self.reranker = Ranker(model_name=reranker_model)
                logger.info(f"FlashRank Reranker 初始化成功: {reranker_model}")
            except Exception as e:
                logger.warning(f"FlashRank 初始化失败: {e}，将使用 LLM Rerank")
                self.use_flashrank = False
                self.use_llm_rerank = True
        
        if self.use_llm_rerank and self.llm is None:
            if not os.getenv("DEEPSEEK_API_KEY"):
                logger.warning("LLM rerank enabled but no DEEPSEEK_API_KEY; disabling LLM rerank.")
                self.use_llm_rerank = False
            else:
                self.llm = build_primary_llm(
                    temperature=0.0,
                    deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
                    deepseek_api_key=os.getenv("DEEPSEEK_API_KEY"),
                    deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
                )

        # 检索参数（默认值）
        self.vector_k = vector_k
        self.bm25_k = bm25_k
        self.final_k = final_k
        self.rrf_k = rrf_k
        # 保存初始值，供 override 后恢复
        self._default_vector_k = vector_k
        self._default_bm25_k = bm25_k
        self._default_final_k = final_k
        self._default_rrf_k = rrf_k
        # 上一次检索的 profile（供 telemetry 使用）
        self.last_retrieval_profile: Dict[str, Any] = {}

        # BM25 索引缓存
        self._bm25_index = None
        self._bm25_docs = None

        logger.info(f"HybridRetriever 初始化完成: vector_k={vector_k}, bm25_k={bm25_k}, final_k={final_k}")
    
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
    
    def _vector_search(self, query: str, k: int = None) -> List[Document]:
        """
        向量语义检索
        
        Args:
            query: 查询文本
            k: 返回数量
        
        Returns:
            文档列表
        """
        k = k or self.vector_k
        try:
            docs = self.vector_store.similarity_search(query, k=k)
            logger.debug(f"Vector Search: 返回 {len(docs)} 个文档")
            return docs
        except Exception as e:
            logger.error(f"Vector Search 失败: {e}")
            return []
    
    @staticmethod
    def _bm25_tokens(text: str) -> List[str]:
        """中文用 jieba 分词（装不上则退化为二元组），英文按词切。"""
        text = (text or "").lower()
        out = re.findall(r"[a-z0-9_]+", text)
        try:
            import jieba

            for word in jieba.lcut(text):
                word = word.strip()
                if len(word) >= 2 and re.fullmatch(r"[\u4e00-\u9fff]+", word):
                    out.append(word)
        except Exception:  # noqa: BLE001
            for run in re.findall(r"[\u4e00-\u9fff]+", text):
                if len(run) > 1:
                    out.extend(run[i:i + 2] for i in range(len(run) - 1))
                else:
                    out.append(run)
        return out

    def _bm25_search_sql(self, query: str, k: int = None) -> List[Document]:
        """PostgreSQL 全文检索：中文二元组词元（bm25_tsv）+ collection 过滤。"""
        k = k or self.bm25_k
        tokens = self._bm25_tokens(query)[:64]
        if not tokens:
            return []

        ts_query = " | ".join(tokens)
        try:
            with self.db_engine.connect() as conn:
                result = conn.execute(text("""
                    SELECT document, cmetadata,
                           ts_rank(bm25_tsv, to_tsquery('simple', :query)) as rank
                    FROM langchain_pg_embedding
                    WHERE collection_id = (
                        SELECT uuid FROM langchain_pg_collection WHERE name = :collection
                    )
                      AND bm25_tsv @@ to_tsquery('simple', :query)
                    ORDER BY rank DESC
                    LIMIT :k
                """), {"query": ts_query, "collection": self.collection_name, "k": k}).fetchall()

                docs = []
                for row in result:
                    metadata = row[1] if isinstance(row[1], dict) else {}
                    docs.append(Document(page_content=row[0], metadata=metadata))
                logger.debug(f"BM25 SQL Search: 返回 {len(docs)} 个文档")
                return docs
        except Exception as e:
            logger.warning(f"PostgreSQL 全文检索失败: {e}，尝试使用本地 BM25")
            return self._bm25_search_local(query, k)

    def _bm25_search_local(self, query: str, k: int = None) -> List[Document]:
        """
        使用本地 BM25 索引检索
        
        Args:
            query: 查询文本
            k: 返回数量
        
        Returns:
            文档列表
        """
        if not BM25_AVAILABLE:
            logger.warning("rank_bm25 未安装，跳过 BM25 检索")
            return []
        
        k = k or self.bm25_k
        
        # 构建或使用缓存的 BM25 索引
        if self._bm25_index is None:
            self._build_bm25_index()
        
        if self._bm25_index is None or not self._bm25_docs:
            return []
        
        try:
            # 分词
            query_tokens = query.lower().split()
            
            # BM25 检索
            scores = self._bm25_index.get_scores(query_tokens)
            
            # 获取 Top-K
            top_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:k]
            
            docs = [self._bm25_docs[i] for i in top_indices if scores[i] > 0]
            logger.debug(f"BM25 Local Search: 返回 {len(docs)} 个文档")
            return docs
            
        except Exception as e:
            logger.error(f"BM25 本地检索失败: {e}")
            return []
    
    def _build_bm25_index(self):
        """构建本地 BM25 索引"""
        try:
            with self.db_engine.connect() as conn:
                result = conn.execute(text("""
                    SELECT document, cmetadata FROM langchain_pg_embedding LIMIT 10000
                """)).fetchall()
                
                self._bm25_docs = []
                corpus = []
                
                for row in result:
                    metadata = row[1] if isinstance(row[1], dict) else {}
                    doc = Document(page_content=row[0], metadata=metadata)
                    self._bm25_docs.append(doc)
                    corpus.append(row[0].lower().split())
                
                if corpus:
                    self._bm25_index = BM25Okapi(corpus)
                    logger.info(f"BM25 索引构建完成: {len(corpus)} 个文档")
                    
        except Exception as e:
            logger.error(f"BM25 索引构建失败: {e}")
    
    def _rrf_fusion(
        self,
        vector_docs: List[Document],
        bm25_docs: List[Document],
        k: int = 60
    ) -> List[Tuple[Document, float]]:
        """
        RRF (Reciprocal Rank Fusion) 算法合并两路结果
        
        Args:
            vector_docs: 向量检索结果
            bm25_docs: BM25 检索结果
            k: RRF 参数（默认 60）
        
        Returns:
            融合后的文档列表，每个元素为 (Document, score) 元组
        """
        doc_scores: Dict[str, Tuple[Document, float]] = {}
        
        # 向量路权重 1.0，BM25 路可调（默认 0.35，避免中文词法噪声压过语义命中）
        vector_weight = 1.0
        bm25_weight = float(os.getenv("HYBRID_BM25_WEIGHT", "0.35"))

        # 处理向量检索结果
        for rank, doc in enumerate(vector_docs):
            doc_key = doc.page_content[:200]  # 使用内容前 200 字符作为 key
            rrf_score = vector_weight * 1.0 / (k + rank + 1)
            
            if doc_key in doc_scores:
                doc_scores[doc_key] = (doc, doc_scores[doc_key][1] + rrf_score)
            else:
                doc_scores[doc_key] = (doc, rrf_score)
        
        # 处理 BM25 检索结果
        for rank, doc in enumerate(bm25_docs):
            doc_key = doc.page_content[:200]
            rrf_score = bm25_weight * 1.0 / (k + rank + 1)
            
            if doc_key in doc_scores:
                doc_scores[doc_key] = (doc, doc_scores[doc_key][1] + rrf_score)
            else:
                doc_scores[doc_key] = (doc, rrf_score)
        
        # 按 RRF 分数排序
        sorted_docs = sorted(doc_scores.values(), key=lambda x: x[1], reverse=True)
        
        logger.debug(f"RRF Fusion: 合并后 {len(sorted_docs)} 个文档")
        return sorted_docs
    
    def _flashrank_rerank(
        self,
        query: str,
        docs: List[Tuple[Document, float]],
        top_k: int = None
    ) -> List[Document]:
        """
        使用 FlashRank 进行重排序
        
        Args:
            query: 原始查询
            docs: 待重排序的文档列表
            top_k: 返回数量
        
        Returns:
            重排序后的文档列表
        """
        top_k = top_k or self.final_k
        
        if not docs:
            return []
        
        try:
            # 准备 FlashRank 输入
            passages = [{"id": i, "text": doc.page_content} for i, (doc, _) in enumerate(docs)]
            
            rerank_request = RerankRequest(query=query, passages=passages)
            rerank_results = self.reranker.rerank(rerank_request)
            
            # 按重排序分数返回
            reranked_docs = []
            for result in rerank_results[:top_k]:
                raw_idx = result.get("id", result.get("index"))
                try:
                    idx = int(raw_idx)
                except (TypeError, ValueError):
                    logger.debug(f"FlashRank 返回无效索引，已跳过: {result}")
                    continue

                if 0 <= idx < len(docs):
                    doc = docs[idx][0]
                    doc.metadata["rerank_score"] = result["score"]
                    reranked_docs.append(doc)
            
            logger.info(f"FlashRank Rerank: 返回 {len(reranked_docs)} 个文档")
            return reranked_docs
            
        except Exception as e:
            logger.error(f"FlashRank Rerank 失败: {e}")
            return [doc for doc, _ in docs[:top_k]]
    
    def _llm_rerank(
        self,
        query: str,
        docs: List[Tuple[Document, float]],
        top_k: int = None
    ) -> List[Document]:
        """
        使用 LLM 进行重排序评分
        
        Args:
            query: 原始查询
            docs: 待重排序的文档列表
            top_k: 返回数量
        
        Returns:
            重排序后的文档列表
        """
        top_k = top_k or self.final_k
        
        if not docs or not self.llm:
            return [doc for doc, _ in docs[:top_k]]
        
        # 限制评分文档数量（避免 token 过多）
        docs_to_score = docs[:10]
        
        prompt = f"""请评估以下文档与查询的相关性。

查询: {query}

文档列表:
"""
        for i, (doc, _) in enumerate(docs_to_score):
            content_preview = doc.page_content[:300]
            prompt += f"\n[文档 {i}]: {content_preview}...\n"
        
        prompt += """
请为每个文档打分（0-10），10 表示最相关。
以 JSON 格式返回: {"scores": [分数1, 分数2, ...]}

Response must be a valid JSON object.
"""
        
        try:
            response = self.llm.invoke([HumanMessage(content=prompt)])
            
            # 解析分数
            import re
            json_match = re.search(r'\{.*\}', response.content, re.DOTALL)
            if json_match:
                scores_data = json.loads(json_match.group(0))
                scores = scores_data.get("scores", [])
                
                # 按分数排序
                scored_docs = list(zip(docs_to_score, scores))
                scored_docs.sort(key=lambda x: x[1] if len(x) > 1 else 0, reverse=True)
                
                reranked_docs = [doc for (doc, _), _ in scored_docs[:top_k]]
                logger.info(f"LLM Rerank: 返回 {len(reranked_docs)} 个文档")
                return reranked_docs
                
        except Exception as e:
            logger.error(f"LLM Rerank 失败: {e}")
        
        return [doc for doc, _ in docs[:top_k]]
    
    def reset_k_to_defaults(self) -> None:
        """将 k 参数恢复为初始默认值。"""
        self.vector_k = self._default_vector_k
        self.bm25_k = self._default_bm25_k
        self.final_k = self._default_final_k
        self.rrf_k = self._default_rrf_k

    def retrieve(
        self,
        query: str,
        k: int = None,
        enable_bm25: bool = True,
        enable_rerank: bool = True,
        k_override: Optional[Dict[str, int]] = None,
    ) -> List[Document]:
        """
        执行混合检索

        Args:
            query: 查询文本
            k: 返回数量
            enable_bm25: 是否启用 BM25
            enable_rerank: 是否启用重排序
            k_override: 运行期临时 override，如 {"vector_k": 15, "final_k": 8}

        Returns:
            检索到的文档列表
        """
        # 临时应用 k_override
        if k_override:
            if "vector_k" in k_override:
                self.vector_k = k_override["vector_k"]
            if "bm25_k" in k_override:
                self.bm25_k = k_override["bm25_k"]
            if "final_k" in k_override:
                self.final_k = k_override["final_k"]
            if "rrf_k" in k_override:
                self.rrf_k = k_override["rrf_k"]

        k = k or self.final_k

        logger.info(f"HybridRetriever 开始检索: {query[:50]}...")
        
        # 1. 并行执行向量检索和 BM25 检索
        vector_docs = []
        bm25_docs = []
        
        with ThreadPoolExecutor(max_workers=2) as executor:
            vector_future = executor.submit(self._vector_search, query, self.vector_k)
            
            if enable_bm25:
                bm25_future = executor.submit(self._bm25_search_sql, query, self.bm25_k)
            
            vector_docs = vector_future.result()
            
            if enable_bm25:
                bm25_docs = bm25_future.result()
        
        logger.info(f"检索完成: Vector={len(vector_docs)}, BM25={len(bm25_docs)}")
        
        # 2. RRF 融合
        if bm25_docs:
            fused_docs = self._rrf_fusion(vector_docs, bm25_docs, self.rrf_k)
        else:
            fused_docs = [(doc, 1.0 / (self.rrf_k + i + 1)) for i, doc in enumerate(vector_docs)]
        
        # 3. 重排序：只对向量路召回的文档重排，BM25 独有文档作为尾部补充。
        #    中文场景下 FlashRank 会把词法噪声排到语义命中前面，这里从结构上隔离。
        vector_keys = {doc.page_content[:200] for doc in vector_docs}
        rerank_pool = [(doc, score) for doc, score in fused_docs if doc.page_content[:200] in vector_keys]
        bm25_only = [doc for doc, _ in fused_docs if doc.page_content[:200] not in vector_keys]

        if enable_rerank and fused_docs:
            if self.local_reranker is not None:
                # 强 reranker 可以直接吃全量融合候选（含 BM25 独有文档）
                try:
                    final_docs = self.local_reranker.rerank(query, [doc for doc, _ in fused_docs], k)
                except Exception as exc:  # noqa: BLE001 —— 模型缺失/加载失败时退回 FlashRank
                    logger.warning(f"本地 reranker 失败，回退 FlashRank: {exc}")
                    self.local_reranker = None
                    final_docs = (
                        self._flashrank_rerank(query, rerank_pool, k)
                        if self.use_flashrank
                        else [doc for doc, _ in rerank_pool[:k]]
                    )
            elif self.use_flashrank:
                final_docs = self._flashrank_rerank(query, rerank_pool, k)
            elif self.use_llm_rerank and self.llm:
                final_docs = self._llm_rerank(query, rerank_pool, k)
            else:
                final_docs = [doc for doc, _ in rerank_pool[:k]]
        else:
            final_docs = [doc for doc, _ in rerank_pool[:k]]

        if len(final_docs) < k:
            seen = {d.page_content[:200] for d in final_docs}
            for doc in bm25_only:
                if len(final_docs) >= k:
                    break
                if doc.page_content[:200] not in seen:
                    final_docs.append(doc)
                    seen.add(doc.page_content[:200])
        
        logger.info(f"HybridRetriever 返回 {len(final_docs)} 个文档")

        # 记录 retrieval_profile 供 telemetry
        self.last_retrieval_profile = {
            "effective_vector_k": self.vector_k,
            "effective_bm25_k": self.bm25_k,
            "effective_final_k": self.final_k,
            "effective_rrf_k": self.rrf_k,
            "vector_doc_count": len(vector_docs),
            "bm25_doc_count": len(bm25_docs),
            "final_doc_count": len(final_docs),
            "enable_bm25": enable_bm25,
            "enable_rerank": enable_rerank,
            "had_k_override": bool(k_override),
        }

        # 若使用了 override，恢复默认值
        if k_override:
            self.reset_k_to_defaults()

        return final_docs

    def retrieve_multi_query(
        self,
        queries: List[str],
        k: int = None,
        enable_bm25: bool = True,
        enable_rerank: bool = True
    ) -> List[Document]:
        """
        多查询并行检索后合并去重
        
        Args:
            queries: 查询列表
            k: 返回数量
            enable_bm25: 是否启用 BM25
            enable_rerank: 是否启用重排序
        
        Returns:
            去重后的文档列表
        """
        k = k or self.final_k
        
        if not queries:
            return []
        
        logger.info(f"Multi-Query 检索: {len(queries)} 个查询")
        
        # 并行检索
        all_docs: Dict[str, Tuple[Document, float]] = {}
        
        with ThreadPoolExecutor(max_workers=min(len(queries), 4)) as executor:
            futures = {
                executor.submit(self.retrieve, q, k * 2, enable_bm25, False): q
                for q in queries
            }
            
            for future in as_completed(futures):
                query = futures[future]
                try:
                    docs = future.result()
                    for rank, doc in enumerate(docs):
                        doc_key = doc.page_content[:200]
                        rrf_score = 1.0 / (self.rrf_k + rank + 1)
                        
                        if doc_key in all_docs:
                            all_docs[doc_key] = (doc, all_docs[doc_key][1] + rrf_score)
                        else:
                            all_docs[doc_key] = (doc, rrf_score)
                except Exception as e:
                    logger.error(f"查询 '{query}' 检索失败: {e}")
        
        # 排序并重排序
        sorted_docs = sorted(all_docs.values(), key=lambda x: x[1], reverse=True)
        
        if enable_rerank and sorted_docs:
            # 使用第一个查询作为重排序的主查询
            main_query = queries[0]
            if self.use_flashrank:
                final_docs = self._flashrank_rerank(main_query, sorted_docs, k)
            elif self.use_llm_rerank and self.llm:
                final_docs = self._llm_rerank(main_query, sorted_docs, k)
            else:
                final_docs = [doc for doc, _ in sorted_docs[:k]]
        else:
            final_docs = [doc for doc, _ in sorted_docs[:k]]
        
        logger.info(f"Multi-Query 返回 {len(final_docs)} 个去重文档")
        return final_docs


# 全局实例（延迟初始化）
_hybrid_retriever: Optional[HybridRetriever] = None


def get_hybrid_retriever(**kwargs) -> HybridRetriever:
    """获取或创建 HybridRetriever 单例"""
    global _hybrid_retriever
    if _hybrid_retriever is None:
        _hybrid_retriever = HybridRetriever(**kwargs)
    return _hybrid_retriever


def init_hybrid_retriever(
    llm: Optional[Any] = None,
    **kwargs
) -> HybridRetriever:
    """
    初始化 HybridRetriever
    
    Args:
        llm: LLM 实例（用于 LLM Rerank 备选方案）
        **kwargs: 其他 HybridRetriever 参数
    
    Returns:
        HybridRetriever 实例
    """
    global _hybrid_retriever
    _hybrid_retriever = HybridRetriever(llm=llm, **kwargs)
    return _hybrid_retriever


# ==================== Tool 封装 ====================

@tool
def hybrid_retriever(query: str, k: int = 5) -> List[str]:
    """
    高性能混合检索工具 - 整合 Vector + BM25 + RRF Fusion + Reranker
    
    Args:
        query: 查询文本
        k: 返回文档数量
    
    Returns:
        检索到的文档内容列表
    """
    retriever = get_hybrid_retriever()
    docs = retriever.retrieve(query, k=k)
    
    # 格式化输出
    results = []
    seen_facts = []
    
    for doc in docs:
        meta = doc.metadata or {}
        relations = meta.get('relations', [])
        
        # 收集结构化事实
        for rel in relations:
            if rel not in seen_facts:
                seen_facts.append(rel)
        
        source = meta.get('source', '未知')
        results.append(f"[来源: {source}]\n{doc.page_content}")
    
    # 构建输出
    fact_block = ""
    if seen_facts:
        fact_block = "[结构化事实汇总]:\n" + json.dumps(seen_facts, ensure_ascii=False, indent=1) + "\n\n"
    
    return [fact_block + "\n---\n".join(results)]


@tool
def hybrid_multi_query_retriever(queries: List[str], k: int = 5) -> List[str]:
    """
    多查询混合检索工具 - 并行检索后合并去重
    
    Args:
        queries: 查询列表
        k: 返回文档数量
    
    Returns:
        检索到的文档内容列表
    """
    retriever = get_hybrid_retriever()
    docs = retriever.retrieve_multi_query(queries, k=k)
    
    # 格式化输出
    results = []
    seen_facts = []
    
    for doc in docs:
        meta = doc.metadata or {}
        relations = meta.get('relations', [])
        
        for rel in relations:
            if rel not in seen_facts:
                seen_facts.append(rel)
        
        source = meta.get('source', '未知')
        results.append(f"[来源: {source}]\n{doc.page_content}")
    
    fact_block = ""
    if seen_facts:
        fact_block = "[结构化事实汇总]:\n" + json.dumps(seen_facts, ensure_ascii=False, indent=1) + "\n\n"
    
    return [fact_block + "\n---\n".join(results)]
