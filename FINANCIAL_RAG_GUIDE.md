# 📊 金融投研 RAG 系统指南

## 🎯 为什么金融场景要用元数据过滤？

### 典型的金融查询需求：

```
❓ "腾讯 2023 年 Q3 财报中的营收数据是多少？"
   → 需要精准定位：公司=腾讯, 年份=2023, 季度=Q3, 类型=财报

❓ "比较阿里和京东 2024 年的毛利率"
   → 需要多维度过滤：公司 IN [阿里, 京东], 年份=2024

❓ "最新的内部研报中关于 AI 的观点"
   → 需要过滤：来源=内部, 类型=研报, 主题=AI
```

### 与通用 RAG 的区别：

| 通用 RAG | 金融投研 RAG |
|---------|------------|
| 语义检索 | **语义检索 + 结构化过滤** |
| "相关即可" | **必须精准匹配维度** |
| 无时效要求 | **强时效性（季度/年份）** |
| 单一来源 | **多来源（公开/内部/第三方）** |

---

## 📋 元数据设计

### 核心元数据字段：

```python
doc.metadata = {
    # === 基础标识 ===
    "company": "腾讯",              # 公司名称
    "ticker": "0700.HK",           # 股票代码
    "industry": "互联网",           # 行业
    
    # === 时间维度 ===
    "year": 2023,                  # 年份
    "quarter": "Q3",               # 季度
    "date": "2023-11-15",          # 具体日期
    "fiscal_year": 2023,           # 财年
    
    # === 文档类型 ===
    "doc_type": "财报",            # 财报/年报/研报/公告/新闻
    "report_type": "earnings",     # earnings/annual/research
    
    # === 来源 ===
    "source": "public",            # public/internal/third_party
    "source_detail": "港交所",      # 具体来源
    
    # === 业务维度 ===
    "segment": "游戏",             # 业务板块
    "region": "中国",              # 地区
    
    # === 分析维度 ===
    "topic": "营收",               # 主题标签
    "analyst": "张三",             # 分析师
    "rating": "买入",              # 评级
    
    # === 系统字段 ===
    "file_path": "data/tencent_2023q3.pdf",
    "page": 5,                     # 页码
    "load_time": "2024-01-05T10:00:00"
}
```

---

## 📂 文档组织建议

### 方案A：按元数据组织文件夹

```
documents/
├── public/                    # 公开文档
│   ├── earnings/              # 财报
│   │   ├── tencent/
│   │   │   ├── 2023/
│   │   │   │   ├── Q1.md
│   │   │   │   ├── Q2.md
│   │   │   │   ├── Q3.md
│   │   │   │   └── Q4.md
│   │   │   └── 2024/
│   │   └── alibaba/
│   ├── annual_reports/        # 年报
│   └── announcements/         # 公告
└── research/                  # 内部研报
    ├── equity/                # 股票研究
    ├── industry/              # 行业研究
    └── strategy/              # 策略研究
```

### 方案B：文件命名规范

```
格式：{公司}_{年份}{季度}_{文档类型}.md

示例：
- 腾讯_2023Q3_财报.md
- 阿里巴巴_2024_年报.md
- 京东_2023Q4_研报_消费板块.md
- TENCENT_2023_Q3_earnings.md
```

### 方案C：Front Matter（推荐）

在每个 Markdown 文件开头添加元数据：

```markdown
---
company: 腾讯
ticker: 0700.HK
year: 2023
quarter: Q3
doc_type: 财报
source: public
industry: 互联网
---

# 腾讯 2023 年第三季度财报

## 财务亮点

营收：...
```

---

## 🔧 实现步骤

### 第1步：准备文档

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook

# 创建文档文件夹结构
mkdir -p documents/public/earnings
mkdir -p documents/public/annual_reports
mkdir -p documents/research

# 放入你的文档（带 Front Matter 元数据）
```

### 第2步：运行摄取脚本

```bash
python3 rag/ingestion_financial.py
```

**脚本会自动：**
1. 扫描文档文件夹
2. 从 Front Matter 提取元数据
3. 从文件名提取元数据（备用）
4. 分块并保留元数据
5. 存入统一的 `financial-kb` 集合

### 第3步：修改 langgraph.json

编辑 `langgraph.json`，添加金融 RAG：

```json
{
  "graphs": {
    "agentic_rag": "./rag/agentic_rag.py:graph",
    "naive_rag": "./rag/naive_rag.py:graph",
    "agentic_rag_financial": "./rag/agentic_rag_financial.py:graph"
  }
}
```

### 第4步：启动服务

```bash
langgraph dev
```

### 第5步：测试查询

```bash
curl -X POST http://127.0.0.1:2024/runs/stream \
  -H "Content-Type: application/json" \
  -d '{
    "assistant_id": "agentic_rag_financial",
    "input": {
      "messages": [
        {
          "role": "user",
          "content": "腾讯 2023 年 Q3 的营收数据"
        }
      ]
    }
  }'
```

---

## 🎯 查询示例

### 示例1：单公司单季度

```python
query = "腾讯 2023 年 Q3 财报中的营收是多少？"

# 自动提取过滤条件：
filters = {
    "company": "腾讯",
    "year": 2023,
    "quarter": "Q3",
    "doc_type": "财报"
}

# 只在符合条件的文档中检索
results = retriever.invoke(query, filter=filters)
```

### 示例2：多公司对比

```python
query = "比较阿里和京东 2024 年的营收增长"

# 分别查询两家公司
alibaba_docs = retriever.invoke(
    "营收增长",
    filter={"company": "阿里巴巴", "year": 2024}
)

jd_docs = retriever.invoke(
    "营收增长", 
    filter={"company": "京东", "year": 2024}
)

# 合并分析
```

### 示例3：时间序列

```python
query = "腾讯 2023 年各季度的营收趋势"

# 查询整年数据
docs = retriever.invoke(
    "营收",
    filter={"company": "腾讯", "year": 2023}
)
# 会返回 Q1, Q2, Q3, Q4 的所有相关内容
```

### 示例4：按来源过滤

```python
query = "最新的内部研报对腾讯的看法"

docs = retriever.invoke(
    "腾讯",
    filter={
        "source": "internal",
        "doc_type": "研报"
    }
)
```

---

## 📊 元数据过滤 vs 多集合对比

### 金融场景维度：

| 维度 | 可能的值 | 组合数量 |
|-----|---------|---------|
| 公司 | 100 家 | 100 |
| 年份 | 5 年 | 5 |
| 季度 | 4 个季度 | 4 |
| 文档类型 | 5 种 | 5 |
| **总组合** | | **10,000** 🤯 |

### 如果用多集合：

```python
# 需要 10,000 个集合！
collections = [
    "tencent_2023_q1_earnings",
    "tencent_2023_q1_annual",
    "tencent_2023_q2_earnings",
    # ... 9997 more ...
]
```

❌ **完全不可行！**

### 用元数据过滤：

```python
# 单个集合
COLLECTION = "financial-kb"

# 灵活查询任意组合
filter = {
    "company": "腾讯",
    "year": 2023,
    "quarter": "Q1",
    "doc_type": "财报"
}
```

✅ **完美！**

---

## 🚀 高级功能

### 1. 动态元数据提取

```python
def extract_metadata_from_content(text: str) -> dict:
    """用 LLM 从文档内容提取元数据"""
    llm = ChatOpenAI(...)
    
    prompt = f"""
    从以下文档中提取结构化信息：
    
    {text[:1000]}
    
    返回 JSON 格式：
    {{
        "company": "公司名",
        "year": 年份,
        "quarter": "季度",
        "revenue": "营收数字",
        "profit": "利润数字"
    }}
    """
    
    metadata = llm.invoke(prompt)
    return metadata
```

### 2. 智能查询路由

```python
def smart_retrieval(query: str):
    """根据查询类型选择检索策略"""
    
    # 分析查询意图
    intent = analyze_intent(query)
    
    if intent == "comparison":
        # 对比查询：分别检索再合并
        return multi_company_retrieval(query)
    
    elif intent == "trend":
        # 趋势查询：检索时间序列
        return time_series_retrieval(query)
    
    elif intent == "specific":
        # 精准查询：使用严格过滤
        return filtered_retrieval(query)
    
    else:
        # 通用查询：语义检索
        return semantic_retrieval(query)
```

### 3. 多维度排序

```python
# 结合相似度和时间排序
results = retriever.invoke(
    query,
    k=20,
    filter={"company": "腾讯"}
)

# 自定义排序：最新的文档优先
sorted_results = sorted(
    results,
    key=lambda x: (
        x.metadata.get("year", 0),
        x.metadata.get("quarter", "Q0")
    ),
    reverse=True
)[:5]
```

---

## 💡 最佳实践

### ✅ DO

1. **统一元数据规范**
   - 公司名称统一（腾讯 vs 腾讯控股 vs Tencent）
   - 日期格式统一（2023-Q3 vs 2023Q3 vs Q3 2023）

2. **Front Matter 优先**
   - 手动维护关键元数据
   - 自动提取作为补充

3. **分层过滤**
   - 先粗过滤（公司、年份）
   - 再细过滤（季度、类型）
   - 最后语义检索

4. **元数据验证**
   - 摄取时验证必填字段
   - 记录缺失元数据的文档

### ❌ DON'T

1. **不要过度细分集合**
   - ❌ 每个公司一个集合
   - ✅ 所有公司统一集合，用元数据区分

2. **不要忽略时效性**
   - ❌ 查"营收"返回 5 年前的数据
   - ✅ 默认过滤最近的时间范围

3. **不要硬编码过滤逻辑**
   - ❌ `if "腾讯" in query: filter = {"company": "腾讯"}`
   - ✅ 用 LLM 动态提取过滤条件

---

## 📈 性能优化

### 1. 索引优化

```sql
-- 为常用元数据字段创建索引
CREATE INDEX idx_company ON langchain_pg_embedding 
    ((cmetadata->>'company'));

CREATE INDEX idx_year ON langchain_pg_embedding 
    ((cmetadata->>'year'));

CREATE INDEX idx_quarter ON langchain_pg_embedding 
    ((cmetadata->>'quarter'));
```

### 2. 缓存热点数据

```python
from functools import lru_cache

@lru_cache(maxsize=100)
def cached_retrieval(query: str, company: str, year: int):
    """缓存常见查询"""
    return retriever.invoke(query, filter={"company": company, "year": year})
```

### 3. 批量查询

```python
# 一次查询多个条件
queries = [
    ("营收", {"company": "腾讯", "year": 2023}),
    ("利润", {"company": "腾讯", "year": 2023}),
    ("现金流", {"company": "腾讯", "year": 2023})
]

results = [retriever.invoke(q, filter=f) for q, f in queries]
```

---

## 🎯 总结

### 为什么金融投研要用元数据过滤？

1. **多维度结构化查询** - 公司×年份×季度×类型 = 组合爆炸
2. **精准匹配要求** - 不能混淆不同时期的数据
3. **权限和来源管理** - 公开 vs 内部文档
4. **性能和可扩展性** - 单集合 + 索引 > 上千个集合

### 架构决策：

```
❌ 多集合策略（通用场景）
   适合：来源清晰、维度单一、需要权限隔离
   
✅ 单集合+元数据策略（金融场景）
   适合：多维度、组合查询、结构化过滤
```

### 核心原则：

> **存储结构化，检索语义化**
> 
> - 存储：用元数据保留结构信息
> - 检索：结合结构化过滤 + 语义相似度

这就是 Gemini 建议的精髓！🎯

