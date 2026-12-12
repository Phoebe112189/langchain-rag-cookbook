## HybridRetriever 检索逻辑验证报告

### 核心结论

**HybridRetriever 的混合方式：`向量检索（PGVector） + PostgreSQL 全文检索（tsvector/tsquery）`**

**不是** `向量 + 本地 rank-bm25`（本地 BM25 仅作为 PostgreSQL 全文检索失败时的降级备选）。

---

## 1) 召回路径分析

### 1.1 主入口：`retrieve()` 方法（第 452-510 行）

```python
def retrieve(self, query: str, k: int = None, enable_bm25: bool = True, enable_rerank: bool = True) -> List[Document]:
    # 1. 并行执行向量检索和 BM25 检索
    with ThreadPoolExecutor(max_workers=2) as executor:
        vector_future = executor.submit(self._vector_search, query, self.vector_k)
        
        if enable_bm25:
            bm25_future = executor.submit(self._bm25_search_sql, query, self.bm25_k)  # ← 关键：调用的是 _bm25_search_sql
        
        vector_docs = vector_future.result()
        
        if enable_bm25:
            bm25_docs = bm25_future.result()
```

**关键发现**：
- 第 483 行：`bm25_future = executor.submit(self._bm25_search_sql, ...)` 
- **默认调用的是 `_bm25_search_sql()`，不是 `_bm25_search_local()`**

### 1.2 `_bm25_search_sql()`：PostgreSQL 全文检索（第 186-229 行）

```python
def _bm25_search_sql(self, query: str, k: int = None) -> List[Document]:
    """使用 PostgreSQL 全文检索（ts_rank + to_tsvector）"""
    # ...
    with self.db_engine.connect() as conn:
        result = conn.execute(text("""
            SELECT document, cmetadata,
                   ts_rank(to_tsvector('english', document), plainto_tsquery('english', :query)) as rank
            FROM langchain_pg_embedding
            WHERE to_tsvector('english', document) @@ plainto_tsquery('english', :query)
            ORDER BY rank DESC
            LIMIT :k
        """), {"query": query, "k": k}).fetchall()
```

**技术栈**：
- 使用 PostgreSQL 内置的 `to_tsvector('english', document)` 构建全文索引向量
- 使用 `plainto_tsquery('english', :query)` 构建查询
- 使用 `ts_rank()` 计算相关性分数
- 使用 `@@` 操作符进行全文匹配

**降级逻辑**（第 227-229 行）：
```python
except Exception as e:
    logger.warning(f"PostgreSQL 全文检索失败: {e}，尝试使用本地 BM25")
    return self._bm25_search_local(query, k)
```

只有在 PostgreSQL 全文检索**失败**时，才会降级到本地 BM25。

### 1.3 `_bm25_search_local()`：本地 rank-bm25（第 231-271 行）

```python
def _bm25_search_local(self, query: str, k: int = None) -> List[Document]:
    """使用本地 BM25 索引检索"""
    if not BM25_AVAILABLE:
        logger.warning("rank_bm25 未安装，跳过 BM25 检索")
        return []
    
    # 构建或使用缓存的 BM25 索引
    if self._bm25_index is None:
        self._build_bm25_index()
```

**初始化逻辑**（第 273-295 行）：
- `_build_bm25_index()` 从 PostgreSQL 的 `langchain_pg_embedding` 表读取最多 10000 条文档
- 使用 `rank_bm25.BM25Okapi` 构建本地索引
- 索引缓存在 `self._bm25_index` 和 `self._bm25_docs`

**使用场景**：
- 仅在 `_bm25_search_sql()` 失败时作为备选
- 或当 PostgreSQL 全文检索功能不可用时

---

## 2) 融合算法：RRF (Reciprocal Rank Fusion)

### 2.1 RRF 实现位置（第 297-340 行）

```python
def _rrf_fusion(
    self,
    vector_docs: List[Document],
    bm25_docs: List[Document],
    k: int = 60
) -> List[Tuple[Document, float]]:
    """RRF (Reciprocal Rank Fusion) 算法合并两路结果"""
    doc_scores: Dict[str, Tuple[Document, float]] = {}
    
    # 处理向量检索结果
    for rank, doc in enumerate(vector_docs):
        doc_key = doc.page_content[:200]  # 使用内容前 200 字符作为 key
        rrf_score = 1.0 / (k + rank + 1)  # ← RRF 公式
        # ...
    
    # 处理 BM25 检索结果
    for rank, doc in enumerate(bm25_docs):
        doc_key = doc.page_content[:200]
        rrf_score = 1.0 / (k + rank + 1)  # ← RRF 公式
        # ...
    
    # 按 RRF 分数排序
    sorted_docs = sorted(doc_scores.values(), key=lambda x: x[1], reverse=True)
```

### 2.2 RRF 公式

- **标准公式**：`RRF_score = 1.0 / (k + rank + 1)`
- **k 参数**：默认 60（可通过 `rrf_k` 配置）
- **融合方式**：如果同一文档在两路结果中都出现，分数累加

### 2.3 调用位置

- 第 494 行：`fused_docs = self._rrf_fusion(vector_docs, bm25_docs, self.rrf_k)`
- 如果 `bm25_docs` 为空，则只对向量结果应用 RRF 权重（第 496 行）

---

## 3) FTS5 / SQLite 接入点检查

### 3.1 结论：**不存在 SQLite/FTS5 接入点**

**证据**：
- 代码中**没有任何** `sqlite`、`SQLite`、`entity_identity`、`RecordManager` 的导入或引用
- `HybridRetriever` 只持有 `self.db_engine`（SQLAlchemy Engine），指向 **PostgreSQL**（`DATABASE_URL`）
- 没有 SQLite 连接句柄

### 3.2 如果要插入 FTS5 查询，最合适的位置

**推荐位置**：在 `retrieve()` 方法中，与 `_bm25_search_sql()` 并行执行（第 479-488 行）

```python
# 当前代码（第 479-488 行）
with ThreadPoolExecutor(max_workers=2) as executor:
    vector_future = executor.submit(self._vector_search, query, self.vector_k)
    
    if enable_bm25:
        bm25_future = executor.submit(self._bm25_search_sql, query, self.bm25_k)
    
    vector_docs = vector_future.result()
    
    if enable_bm25:
        bm25_docs = bm25_future.result()
```

**修改建议**：
1. 在 `__init__` 中添加 SQLite 连接（如果需要访问 `entity_identity.db`）
2. 新增 `_fts5_search()` 方法，执行 `SELECT ... FROM fts5_table WHERE NEAR(...)`
3. 在 `retrieve()` 中并行调用（扩展 `ThreadPoolExecutor` 为 3 个 worker）
4. 将 FTS5 结果也纳入 `_rrf_fusion()`（扩展为三路融合）

**示例代码位置**：
```python
# 在 retrieve() 方法中（约第 479 行）
with ThreadPoolExecutor(max_workers=3) as executor:  # 改为 3
    vector_future = executor.submit(self._vector_search, query, self.vector_k)
    bm25_future = executor.submit(self._bm25_search_sql, query, self.bm25_k)
    fts5_future = executor.submit(self._fts5_search, query, self.fts5_k)  # 新增
    
    vector_docs = vector_future.result()
    bm25_docs = bm25_future.result()
    fts5_docs = fts5_future.result()  # 新增
    
# 在 RRF 融合时（约第 492 行）
fused_docs = self._rrf_fusion_three_way(vector_docs, bm25_docs, fts5_docs, self.rrf_k)
```

---

## 4) 完整检索流程总结

```
用户查询
    ↓
retrieve(query)
    ↓
┌─────────────────────────────────────┐
│ 并行执行（ThreadPoolExecutor）      │
├─────────────────────────────────────┤
│ 1. _vector_search()                 │
│    → PGVector.similarity_search()   │
│                                      │
│ 2. _bm25_search_sql()               │
│    → PostgreSQL to_tsvector/        │
│      plainto_tsquery (优先)         │
│    → 失败时降级到 _bm25_search_local│
│       (rank_bm25.BM25Okapi)         │
└─────────────────────────────────────┘
    ↓
_rrf_fusion(vector_docs, bm25_docs)
    ↓
[可选] FlashRank 或 LLM Rerank
    ↓
返回 Top-K 文档
```

---

## 5) 关键发现与风险

### 5.1 混合方式确认

✅ **主要混合**：`PGVector 向量检索 + PostgreSQL 全文检索（tsvector）`
⚠️ **备选混合**：`PGVector 向量检索 + 本地 rank-bm25`（仅在 PostgreSQL 全文检索失败时）

### 5.2 rank_bm25 的使用场景

- **初始化**：`_build_bm25_index()` 从 PostgreSQL 读取最多 10000 条文档构建本地索引
- **使用时机**：仅在 `_bm25_search_sql()` 抛出异常时作为降级方案
- **限制**：本地索引最多包含 10000 条文档（第 278 行：`LIMIT 10000`）

### 5.3 RRF 融合确认

✅ **已实现**：标准的 RRF 算法（`1.0 / (k + rank + 1)`）
✅ **调用位置**：`retrieve()` 方法第 494 行
✅ **参数**：`rrf_k = 60`（默认值）

### 5.4 SQLite/FTS5 接入点

❌ **不存在**：代码中没有任何 SQLite 连接或 FTS5 查询
💡 **建议位置**：在 `retrieve()` 的并行执行块中添加（第 479-488 行）

---

## 6) 最终答案

**HybridRetriever 的混合方式：`向量检索（PGVector） + PostgreSQL 全文检索（tsvector/tsquery）`**

**不是** `向量 + 本地 BM25`（本地 BM25 仅作为 PostgreSQL 全文检索失败时的降级备选）。

**技术细节**：
- 向量部分：`PGVector.similarity_search()`（语义相似度）
- 关键词部分：PostgreSQL `to_tsvector('english', document) @@ plainto_tsquery('english', query)`（全文检索）
- 融合算法：RRF (Reciprocal Rank Fusion)，k=60
- 精排：FlashRank（优先）或 LLM Rerank（备选）
