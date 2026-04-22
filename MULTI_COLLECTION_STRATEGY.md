# 📚 多集合 vs 单集合策略详解

## 🎯 核心问题

**多个文档集合** = 把不同来源的文档分别存储在不同的"表"中
- 就像数据库中的不同表：`users` 表 和 `orders` 表
- 在向量数据库中就是：`ai-sdk-docs` 集合 和 `my-documents` 集合

## 📊 两种策略对比

### 策略A：多个集合（分开存储）

```
PostgreSQL 数据库
├── langchain_pg_collection
│   ├── ai-sdk-docs        ← 集合1：在线文档
│   └── my-documents       ← 集合2：本地文档
└── langchain_pg_embedding
    ├── ai-sdk-docs 的向量
    └── my-documents 的向量
```

**查询时只能查一个集合：**
```python
# 查询集合1
COLLECTION_NAME = "ai-sdk-docs"
vector_store = PGVector(collection_name=COLLECTION_NAME, ...)

# 或者查询集合2
COLLECTION_NAME = "my-documents"
vector_store = PGVector(collection_name=COLLECTION_NAME, ...)
```

---

### 策略B：单个集合（合并存储）

```
PostgreSQL 数据库
└── langchain_pg_collection
    └── all-documents       ← 所有文档混在一起
        ├── 在线文档1
        ├── 在线文档2
        ├── 本地文档1
        └── 本地文档2
```

**查询时同时搜索所有文档：**
```python
COLLECTION_NAME = "all-documents"
vector_store = PGVector(collection_name=COLLECTION_NAME, ...)
# 会检索所有文档
```

---

## ⚖️ 利弊分析

### 多集合策略（分开存储）

#### ✅ 优点

**1. 精准控制**
```python
# 只想查技术文档
COLLECTION = "tech-docs"

# 只想查客户资料
COLLECTION = "customer-data"

# 只想查内部政策
COLLECTION = "internal-policies"
```
- 用户明确知道要查哪类文档
- 减少无关结果的干扰
- 检索更快（搜索空间更小）

**2. 权限管理**
```python
# 普通用户只能访问公开文档
if user.role == "guest":
    COLLECTION = "public-docs"

# VIP 用户可以访问高级文档
elif user.role == "vip":
    COLLECTION = "premium-docs"

# 内部员工访问全部
elif user.role == "staff":
    COLLECTION = "internal-docs"
```

**3. 独立管理**
- 可以单独更新某个集合
- 删除一个集合不影响其他
- 不同集合可以用不同的分块策略

**4. 性能优化**
```python
# 小集合检索更快
small_collection = 1000 个文档  → 快
large_collection = 100000 个文档 → 慢
```

**5. 成本控制**
- 重要文档用高质量嵌入
- 不重要的用便宜嵌入
- 可以设置不同的向量维度

#### ❌ 缺点

**1. 跨集合检索困难**
```python
# 用户问："公司所有关于 AI 的文档"
# 需要分别查询：
results_tech = search(collection="tech-docs", query="AI")
results_notes = search(collection="meeting-notes", query="AI")
results_research = search(collection="research-papers", query="AI")
# 然后手动合并和排序 😓
```

**2. 重复内容**
- 同一个文档可能被放到多个集合
- 增加存储成本
- 更新时容易遗漏

**3. 用户选择负担**
- 用户需要知道查哪个集合
- 选错了集合找不到答案
- 增加系统复杂度

**4. 集合选择逻辑复杂**
```python
# 需要写复杂的路由逻辑
def choose_collection(query):
    if "技术" in query:
        return "tech-docs"
    elif "客户" in query:
        return "customer-data"
    else:
        return "general-docs"  # 不确定？
```

---

### 单集合策略（合并存储）

#### ✅ 优点

**1. 全局检索**
```python
# 一次搜索所有文档
results = vector_store.similarity_search("AI 技术")
# 自动返回最相关的，不管来源
```
- 不会遗漏任何相关文档
- 用户不需要选择
- 简单直接

**2. 自动相关性排序**
```python
# 向量相似度会自动找出最相关的
# 不管是来自在线文档还是本地文档
query = "如何使用 DeepSeek?"
results = search(query)
# 可能返回：
# 1. DeepSeek 官方文档（在线）
# 2. 你的使用笔记（本地）
# 3. 团队分享（本地）
```

**3. 简化架构**
- 只需要一套检索逻辑
- 不需要集合路由
- 代码更简洁

**4. 跨领域发现**
```python
# 查 "项目管理"
# 可能返回：
# - 技术文档中的敏捷开发
# - 会议记录中的项目进度
# - 客户反馈中的需求变更
# 👉 意外的关联和洞察！
```

#### ❌ 缺点

**1. 噪音问题**
```python
# 查询："Python 教程"
# 可能返回：
# ❌ 客户邮件："我不懂 Python"
# ❌ 会议记录："Python 项目延期"
# ✅ 技术文档："Python 入门指南"  ← 这才是想要的
```

**2. 性能下降**
```python
# 检索 100,000 个文档 vs 检索 1,000 个文档
# 大集合检索更慢
all_docs = 100000  # 慢
filtered_docs = 1000  # 快
```

**3. 权限控制困难**
- 无法基于集合控制访问
- 需要在文档级别过滤
- 复杂且容易出错

**4. 更新管理混乱**
- 所有文档混在一起
- 难以追踪文档来源
- 批量操作容易误伤

---

## 🎨 混合策略（最佳实践）

### 策略C：分开存储 + 智能路由

**存储：** 分开保存在不同集合
**检索：** 根据情况选择策略

```python
# 1. 单集合精准检索（默认）
def simple_search(query, collection="tech-docs"):
    return vector_store.similarity_search(query)

# 2. 多集合并行检索（高级）
def multi_search(query, collections=["tech-docs", "my-notes"]):
    results = []
    for collection in collections:
        vector_store = create_store(collection)
        results.extend(vector_store.similarity_search(query, k=3))
    
    # 重新排序所有结果
    return rerank_results(results)

# 3. 智能路由（AI 决定查哪个）
def smart_search(query):
    # 用 LLM 分析查询意图
    intent = analyze_intent(query)
    
    if intent == "technical":
        return search(collection="tech-docs")
    elif intent == "customer":
        return search(collection="customer-data")
    else:
        # 查多个集合
        return multi_search(query, ["tech-docs", "my-notes"])
```

---

## 💡 实际应用场景

### 场景1：技术文档系统

**推荐：单集合**

```python
COLLECTION = "tech-docs"
```

**原因：**
- 用户想要所有技术相关的信息
- 不同来源的技术知识可以相互补充
- 简单直接

---

### 场景2：企业知识库

**推荐：多集合**

```python
COLLECTIONS = {
    "public": "公开文档",      # 所有人可见
    "internal": "内部文档",    # 员工可见
    "confidential": "机密文档" # 管理层可见
}
```

**原因：**
- 需要严格的权限控制
- 不同部门的文档不应混在一起
- 便于管理和审计

---

### 场景3：客服系统

**推荐：多集合 + 智能路由**

```python
COLLECTIONS = {
    "product-docs": "产品文档",
    "faq": "常见问题",
    "support-tickets": "历史工单",
    "internal-kb": "内部知识库"
}

def route_query(query):
    # 分析问题类型
    if is_product_question(query):
        return search("product-docs")
    elif is_faq(query):
        return search("faq")
    else:
        # 查询多个相关集合
        return multi_search(query, ["product-docs", "faq"])
```

**原因：**
- 不同类型的问题需要不同的知识源
- 可以优化各个集合的内容
- 提供更精准的答案

---

### 场景4：个人知识管理

**推荐：单集合 + 元数据过滤**

```python
COLLECTION = "personal-kb"

# 但添加元数据区分
doc.metadata = {
    "source": "web" | "local",
    "category": "tech" | "notes" | "research",
    "date": "2024-01-05"
}

# 检索时过滤
results = vector_store.similarity_search(
    query,
    filter={"category": "tech"}  # 只查技术类
)
```

**原因：**
- 个人使用，权限不是问题
- 可以灵活过滤
- 保持检索的灵活性

---

## 🔧 技术实现

### 方案1：分开集合，分别检索

```python
# rag/agentic_rag_multi.py
import os

# 根据查询类型选择集合
def select_collection(query):
    """智能选择要查询的集合"""
    # 简单版本：关键词匹配
    if "vercel" in query.lower() or "ai sdk" in query.lower():
        return "ai-sdk-docs"
    else:
        return "my-documents"
    
    # 高级版本：用 LLM 分析
    # collection = llm.predict(f"这个问题应该查哪个集合？{query}")
    # return collection

def retriever(query: str) -> list[str]:
    collection = select_collection(query)
    
    vector_store = PGVector(
        collection_name=collection,
        connection_string=DATABASE_URL,
        embedding_function=embeddings,
    )
    
    docs = vector_store.as_retriever(search_kwargs={"k": 5}).invoke(query)
    return docs
```

---

### 方案2：分开集合，并行检索

```python
# rag/agentic_rag_parallel.py

def multi_collection_retriever(query: str) -> list[str]:
    """从多个集合并行检索"""
    collections = ["ai-sdk-docs", "my-documents"]
    all_results = []
    
    for collection_name in collections:
        vector_store = PGVector(
            collection_name=collection_name,
            connection_string=DATABASE_URL,
            embedding_function=embeddings,
        )
        
        # 每个集合取 top 3
        results = vector_store.similarity_search(query, k=3)
        
        # 添加来源信息
        for doc in results:
            doc.metadata["collection"] = collection_name
        
        all_results.extend(results)
    
    # 重新排序（可选）
    # all_results = rerank_results(all_results)
    
    return all_results[:5]  # 返回总共 top 5
```

---

### 方案3：单集合 + 元数据

```python
# 摄取时添加元数据
for doc in online_docs:
    doc.metadata["source"] = "web"
    doc.metadata["category"] = "tech"

for doc in local_docs:
    doc.metadata["source"] = "local"
    doc.metadata["category"] = "notes"

# 统一摄取到一个集合
vector_store = PGVector(
    collection_name="all-documents",
    ...
)

# 检索时过滤
def filtered_retriever(query: str, source: str = None):
    filter_dict = {}
    if source:
        filter_dict["source"] = source
    
    results = vector_store.similarity_search(
        query,
        k=5,
        filter=filter_dict
    )
    return results

# 使用
results = filtered_retriever("Python", source="local")  # 只查本地
results = filtered_retriever("Python")  # 查所有
```

---

## 🎯 你的情况建议

基于你想"两者都要"的需求：

### 推荐方案：**多集合 + 并行检索**

**存储阶段：**
```bash
# 1. 摄取在线文档
python3 rag/ingestion.py
# → 存入集合 "ai-sdk-docs"

# 2. 摄取本地文档
python3 rag/ingestion_custom.py
# → 存入集合 "my-documents"
```

**检索阶段：**
```python
# 创建一个新的 RAG 版本
# rag/agentic_rag_all.py

def retriever(query: str) -> list[str]:
    """智能检索：自动决定查哪个或查所有"""
    
    # 策略1：总是查两个集合（简单）
    return multi_collection_search(query, ["ai-sdk-docs", "my-documents"])
    
    # 策略2：智能路由（高级）
    # if mentions_vercel(query):
    #     return search("ai-sdk-docs")
    # elif mentions_my_docs(query):
    #     return search("my-documents")
    # else:
    #     return multi_collection_search(query, ["ai-sdk-docs", "my-documents"])
```

**优点：**
- ✅ 两个集合独立管理
- ✅ 可以单独更新
- ✅ 查询时灵活组合
- ✅ 需要时可以只查一个
- ✅ 默认查所有，不遗漏信息

---

## 📊 性能对比

| 指标 | 多集合（单查） | 多集合（并行） | 单集合 |
|------|--------------|--------------|--------|
| 检索速度 | ⭐⭐⭐ 快 | ⭐⭐ 中等 | ⭐ 慢 |
| 相关性 | ⭐⭐ 可能遗漏 | ⭐⭐⭐ 全面 | ⭐⭐⭐ 全面 |
| 管理复杂度 | ⭐⭐ 中等 | ⭐⭐⭐ 复杂 | ⭐ 简单 |
| 权限控制 | ⭐⭐⭐ 容易 | ⭐⭐⭐ 容易 | ⭐ 困难 |
| 扩展性 | ⭐⭐⭐ 好 | ⭐⭐⭐ 好 | ⭐⭐ 一般 |

---

## 🎓 总结

### 多集合策略本质

**不是"人为分割"，而是"结构化组织"**

就像：
- 图书馆按主题分类书架 📚
- 超市按品类分区域 🛒  
- 电脑按文件夹组织文件 📁

### 选择建议

**用多集合，如果：**
- ✅ 文档有明确的分类
- ✅ 需要权限控制
- ✅ 不同类型文档需要不同处理
- ✅ 想要独立管理和更新

**用单集合，如果：**
- ✅ 文档类型相似
- ✅ 希望全局检索
- ✅ 追求简单
- ✅ 文档量不大

**你的情况（两者都要）：**
→ **多集合存储 + 并行检索** 🎯

这样既保持了灵活性，又能全局搜索！

