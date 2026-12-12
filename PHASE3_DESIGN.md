# Phase 3 设计稿: HybridRetriever 类结构与 RRF 融合逻辑

## 类结构概览

```python
class HybridRetriever:
    """
    三路混合检索器 (Phase 3)

    召回路径:
    1. Vector Search (PGVector): 语义相似度
    2. Causal NEAR Search (SQLite FTS5): 因果邻近性
    3. Graph Hop Search (Neo4j): 关系跳跃（1-hop COST_BENEFIT）

    融合策略:
    - Reciprocal Rank Fusion (RRF)
    - Adaptive Temporal Decay (基于 knowledge_depth)
    - FlashRank Re-ranking
    """

    def __init__(
        self,
        # 现有参数（Phase 1-2）
        vector_store: PGVector,
        db_engine: Engine,
        embeddings: NVIDIAEmbeddings,
        reranker: Optional[FlashRanker] = None,

        # Phase 3 新增参数
        record_manager: RecordManager,           # SQLite FTS5 支持
        neo4j_driver: Optional[GraphDatabase.driver] = None,  # 关系跳跃

        # 配置参数
        vector_k: int = 10,
        bm25_k: int = 10,
        fts5_k: int = 5,                         # FTS5 召回数量
        graph_hop_k: int = 3,                    # 图跳跃召回数量
        rrf_k: int = 60,                         # RRF 常数

        # 时间衰减参数
        decay_lambda_static: float = 0.0003,     # STATIC 知识衰减率（0.03%/天 ≈ 10%/年）
        decay_lambda_dynamic: float = 0.1,       # DYNAMIC 知识衰减率（标准）
        entity_density_threshold: float = 0.1,   # 高密度阈值
        entity_density_decay_factor: float = 0.5 # 高密度衰减折扣
    ):
        """初始化混合检索器"""
        ...

    # ==================== 三路召回 ====================

    def _vector_search(self, query: str, k: int) -> List[Tuple[Document, float]]:
        """
        路径 1: 向量召回（语义相似度）

        Returns:
            [(Document, similarity_score), ...]
        """
        ...

    def _fts5_causal_search(self, query: str, k: int, near_distance: int = 5) -> List[Tuple[Document, float]]:
        """
        路径 2: 因果邻近搜索（FTS5 NEAR）

        流程:
        1. 提取因果关键词（如 "成本"、"良率"、"优于"）
        2. 构建 NEAR 查询（如 "TPU NEAR(成本, 5)"）
        3. 从 RecordManager.fts5_search() 获取匹配 EID
        4. 从 PGVector 查询 EID 对应的文档片段
        5. 返回带 fts5_rank 的结果

        Args:
            near_distance: NEAR 操作符距离（3-10）

        Returns:
            [(Document, fts5_rank), ...]
        """
        ...

    def _graph_hop_search(self, query: str, k: int) -> List[Tuple[Document, float]]:
        """
        路径 3: 关系跳跃搜索（1-hop COST_BENEFIT）

        流程:
        1. 从 query 中识别核心实体（如 "TPU"、"GB200"）
        2. 在 RecordManager 中查找对应 EID
        3. 在 Neo4j 中执行 Cypher:
           MATCH (s:Entity {eid: $eid})-[r:COST_BENEFIT]-(t:Entity)
           RETURN t.eid, r.evidence, r.confidence
        4. 从 PGVector 获取相关文档
        5. 返回带 graph_confidence 的结果

        Returns:
            [(Document, graph_confidence), ...]
        """
        ...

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

        其中:
        - rank_r(doc): doc 在结果集 r 中的排名（从 1 开始）
        - k: RRF 常数（默认 60，避免头部文档过度主导）

        实现:
        1. 为每个文档构建 {doc_id: {source: rank}} 映射
        2. 计算 RRF 分数: 1/(k+rank_vector) + 1/(k+rank_fts5) + 1/(k+rank_graph)
        3. 按 RRF 分数降序排列

        Returns:
            [(Document, rrf_score), ...] 按 RRF 分数降序
        """
        ...

    # ==================== 时间衰减 ====================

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
          - STATIC: λ = 0.0003 (0.03%/天，约 10%/年衰减)
          - DYNAMIC: λ = 0.1 (标准衰减)
        - 如果 entity_density > threshold，λ_effective *= entity_density_decay_factor
        - Δt_days = (current_time - observation_time) / 86400

        流程:
        1. 从 doc.metadata 读取 observation_time 和 knowledge_depth
        2. 计算时间差（天数）
        3. 根据 knowledge_depth 选择 λ
        4. 计算 entity_density，如果高密度则降低 λ
        5. 应用指数衰减: score *= exp(-λ * Δt)
        6. 返回衰减后的结果

        Returns:
            [(Document, decayed_score), ...] 按衰减后分数降序
        """
        ...

    def _compute_entity_density(self, text: str) -> float:
        """
        计算实体密度（实体数 / 总词数）

        启发式:
        - 提取大写开头的词（简单实体识别）
        - density > 0.1 → 技术深度文章
        - density < 0.05 → 浅层评论

        Returns:
            实体密度 (0.0 - 1.0)
        """
        import re
        entities = re.findall(r'\b[A-Z][A-Za-z0-9_]+\b', text)
        words = text.split()
        return len(entities) / len(words) if words else 0.0

    # ==================== 主检索接口 ====================

    def retrieve(
        self,
        query: str,
        k: int = 5,
        enable_fts5: bool = True,
        enable_graph_hop: bool = True,
        fts5_near_distance: int = 5,
        enable_rerank: bool = True,
        enable_temporal_decay: bool = True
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
        from concurrent.futures import ThreadPoolExecutor
        import time

        # 1. 并行召回
        with ThreadPoolExecutor(max_workers=3) as executor:
            vector_future = executor.submit(self._vector_search, query, self.vector_k)

            fts5_future = None
            if enable_fts5:
                fts5_future = executor.submit(
                    self._fts5_causal_search, query, self.fts5_k, fts5_near_distance
                )

            graph_future = None
            if enable_graph_hop and self.neo4j_driver:
                graph_future = executor.submit(self._graph_hop_search, query, self.graph_hop_k)

            # 收集结果
            vector_results = vector_future.result()
            fts5_results = fts5_future.result() if fts5_future else []
            graph_results = graph_future.result() if graph_future else []

        # 2. RRF 融合
        fused_docs = self._rrf_fusion_three_way(
            vector_results, fts5_results, graph_results, self.rrf_k
        )

        # 3. 时间衰减
        if enable_temporal_decay:
            fused_docs = self._apply_adaptive_temporal_decay(
                fused_docs, current_time=int(time.time())
            )

        # 4. 重排序
        if enable_rerank and self.reranker:
            docs_only = [doc for doc, score in fused_docs]
            reranked = self.reranker.rerank(query, docs_only)
            return reranked[:k]

        # 5. 返回 top-k
        return [doc for doc, score in fused_docs[:k]]
```

---

## RRF 融合数学逻辑审核点

### 1. RRF 公式验证

**标准 RRF 公式:**
```
RRF(d) = Σ_{r ∈ R} 1 / (k + rank_r(d))
```

**参数选择:**
- **k = 60**: 标准推荐值（来源: Cormack et al. 2009）
- **作用**: 降低头部文档的主导性，避免"赢者通吃"效应

**示例计算:**

假设文档 D1 在三路召回中的排名为:
- Vector: rank=1
- FTS5: rank=3
- Graph: rank=2

则:
```
RRF(D1) = 1/(60+1) + 1/(60+3) + 1/(60+2)
        = 1/61 + 1/63 + 1/62
        = 0.0164 + 0.0159 + 0.0161
        = 0.0484
```

**验证点 1: 是否需要归一化？**
- **不需要**。RRF 本身已经是相对分数，只用于排序，不需要归一化到 [0, 1]。

**验证点 2: 如何处理缺失文档？**
- 如果文档只在 Vector 路径出现（FTS5 和 Graph 未召回），则:
  ```
  RRF(d) = 1/(60+rank_vector) + 0 + 0
  ```
- **合理性**: 单路召回的文档自动获得较低的 RRF 分数，符合"多路印证更可信"的逻辑。

---

### 2. 时间衰减逻辑验证

**公式:**
```
final_score = base_score × exp(-λ × Δt_days)
```

**衰减率选择:**

| knowledge_depth | λ (每天) | 半衰期 | 1年衰减 | 适用场景 |
|-----------------|----------|--------|---------|----------|
| STATIC          | 0.0003   | 2310天 (6.3年) | 约10% | "3D Torus 拓扑" |
| DYNAMIC         | 0.1      | 6.9天  | 约99.9995% | "2026 HBM供给预测" |

**验证点 3: STATIC 知识是否真的"近零衰减"？**

假设一篇 1 年前（365 天）的技术架构文章（STATIC）:
```
decay_factor = exp(-0.0003 × 365) = exp(-0.1095) ≈ 0.896
```
→ **保留 89.6% 权重**，符合"架构知识长期有效"的预期。

假设一篇 1 年前的市场预测（DYNAMIC）:
```
decay_factor = exp(-0.1 × 365) = exp(-36.5) ≈ 2.3 × 10^-16
```
→ **权重几乎为 0**，符合"市场预测快速过时"的预期。

**验证点 4: 高实体密度折扣是否合理？**

如果一篇文章 entity_density = 0.15（高于 0.1 阈值），且 knowledge_depth = DYNAMIC:
```
λ_effective = 0.1 × 0.5 = 0.05
decay_factor (1年) = exp(-0.05 × 365) ≈ 3.7 × 10^-8
```
→ 衰减仍然很强，但比标准 DYNAMIC（2.3 × 10^-16）温和。

**合理性**: 高技术密度的市场分析（如详细的 TCO 对比）比浅层评论更持久。

---

### 3. 三路召回的权重平衡

**隐式权重:**

RRF 本身不直接设定权重，但可以通过 **top-k 召回数量** 间接控制:

```python
vector_k = 10      # 主力召回
fts5_k = 5         # 辅助召回（因果线索）
graph_hop_k = 3    # 辅助召回（关系推理）
```

**验证点 5: 这种比例是否合理？**

- **Vector (10)**: 捕捉广泛的语义相似性
- **FTS5 (5)**: 精准捕捉因果关键词共现（如 "TPU NEAR 成本"）
- **Graph (3)**: 深度推理（如 "查询 TPU → 跳跃到 COST_BENEFIT 关系 → 召回 GB200 对比"）

**合理性**:
- Vector 为主，确保召回覆盖面
- FTS5 和 Graph 为辅，提供**解释性增强**（用户看到结果时能理解为什么召回）

**验证点 6: 如何避免 Graph Hop 过度稀疏？**

如果查询是 "AI 芯片市场趋势"（无明确实体），Graph Hop 可能返回空:
```python
graph_results = []
fused_docs = _rrf_fusion_three_way(vector_results, fts5_results, [])
# RRF 只在 Vector + FTS5 上融合，仍然有效
```

**鲁棒性**: 即使某一路召回为空，RRF 仍能正常工作。

---

## 审核总结 - 需要您确认的设计决策

### 决策 1: RRF 常数 k

**当前设计**: k = 60

**替代方案**:
- k = 10: 更激进，头部文档权重更高
- k = 100: 更保守，扁平化排名

**推荐**: 保持 60（业界标准）

---

### 决策 2: STATIC 衰减率

**当前设计**: λ = 0.0003（半衰期 6.3 年）

**替代方案**:
- λ = 0.001（半衰期 1.9 年）：更激进
- λ = 0.0001（半衰期 19 年）：更保守

**推荐**: 0.0003（技术架构约 5 年更新周期）

---

### 决策 3: FTS5 NEAR 距离默认值

**当前设计**: near_distance = 5

**语义**:
- 3: 严格邻近（"NVIDIA HBM 良率"）
- 5: 中等邻近（"NVIDIA 由于 HBM 良率推迟"）
- 10: 松散邻近（"TPU 架构对比 GPU"）

**推荐**: 5（平衡精度与召回）

---

### 决策 4: 高实体密度折扣系数

**当前设计**: entity_density_decay_factor = 0.5

**语义**:
- 如果 density > 0.1，λ_effective *= 0.5
- 即衰减速度减半

**替代方案**:
- 0.3: 更激进的保护（技术深度文章衰减更慢）
- 0.7: 更保守

**推荐**: 0.5（适中）

---

## 请您审核

**关键审核点:**

1. **RRF 融合逻辑**: 是否同意 k=60？是否需要引入路径权重（如 Vector×0.5 + FTS5×0.3 + Graph×0.2）？

2. **时间衰减参数**:
   - STATIC λ=0.0003 是否合适？
   - DYNAMIC λ=0.1 是否合适？

3. **FTS5 NEAR 距离**: 默认 5 是否合适？是否需要根据查询类型动态调整？

4. **三路召回比例**: vector_k=10, fts5_k=5, graph_hop_k=3 是否合理？

5. **其他改进建议**: 是否有遗漏的边界情况或优化点？

---

**如果您批准此设计，我将立即开始编码实现。**
