# IntentEngine 使用指南（优化版）

## 概述

`IntentEngine` 是一个查询意图识别与改写引擎，整合了三种查询改写策略，并包含三大优化特性：

### 查询改写策略
1. **Multi-query**: 生成多个查询变体（适用于模糊/简短查询）
2. **Decomposition**: 拆解复杂问题为子问题（适用于对比、多步骤推理）
3. **Step-back**: 生成更宏观的概念性问题（适用于需要背景知识）

### 优化特性
- **A. 存量 vs 增量动态路由**: 智能缓存管理，避免重复检索
- **B. 逻辑权重排序**: 查询和文档重排序，确保核心逻辑优先
- **C. LLM 原生指代解析**: 上下文感知的查询补全，无需正则匹配

## 核心功能

### 1. 【优化 C】上下文感知的查询改写（Contextual Rewrite）
- **LLM 原生指代解析**: 不再使用正则表达式猜测，而是让 LLM 直接理解上下文
- **意图分类**: 同时完成意图识别和查询补全
- **输出清洁查询**: 自动补全指代，输出清晰明确的查询

### 2. 【优化 A】存量 vs 增量动态路由
- **智能缓存**: 对于 `specific` 类型查询，优先检查用户记忆
- **时间感知**: 24小时内的缓存答案可直接返回
- **更新检测**: 自动识别用户是否要求更新答案
- **置信度过滤**: 只使用高置信度（≥0.8）的缓存答案

### 3. 【优化 B】逻辑权重排序
- **查询重排序**: 根据查询变体与原始意图的相似度排序
- **文档重排序**: 根据文档与核心逻辑的相关性加权
- **核心逻辑优先**: 确保"核心逻辑"的权重高于"背景资料"

### 4. 查询改写（Query Rewriting）
根据意图类型自动应用相应的改写策略

### 5. 冲突预警（Collision Detection）
检测新旧知识之间的逻辑碰撞

## 快速开始

### 基本使用

```python
from rag.intent_engine import IntentEngine, create_intent_engine

# 创建 IntentEngine 实例
engine = create_intent_engine()

# 处理查询
result = engine.process_query("AI芯片怎么样？")

print(f"意图类型: {result['intent']['intent_type']}")
print(f"改写策略: {result['strategy']}")
print(f"改写后的查询: {result['rewritten_queries']}")
```

### 带对话历史的使用（优化 C：LLM 原生指代解析）

```python
from langchain_core.messages import HumanMessage, AIMessage

# 模拟对话历史
chat_history = [
    HumanMessage(content="台积电的AI芯片业务如何？"),
    AIMessage(content="台积电在AI芯片领域表现强劲...")
]

# 处理带指代的查询（LLM 会自动解析"它"为"台积电"）
result = engine.process_query("它的毛利率是多少？", chat_history)
print(f"清洁查询: {result['clean_query']}")  # 输出: "台积电的毛利率是多少？"
```

### 使用存量缓存（优化 A）

```python
# 第一次查询（会进行 RAG）
result1 = engine.process_query("台积电2026年Q1毛利率是多少？")

# 保存答案到记忆
engine.save_answer_to_memory(
    query=result1['clean_query'],
    answer="台积电2026年Q1毛利率为55.2%",
    confidence=0.9
)

# 第二次查询（24小时内，会直接使用缓存）
result2 = engine.process_query("台积电2026年Q1毛利率是多少？")
if result2.get('use_cache'):
    print(f"使用缓存答案: {result2['cached_answer']}")
```

### 查询重排序（优化 B）

```python
# 自动重排序（在 process_query 中已启用）
result = engine.process_query("AI芯片怎么样？", enable_rerank=True)
# 返回的 rewritten_queries 已经按相关性排序

# 手动重排序
queries = ["查询1", "查询2", "查询3"]
ranked = engine.rerank_queries("原始查询", queries, top_k=2)
for query, score in ranked:
    print(f"{score:.2f}: {query}")
```

## 集成到 agentic_rag_us_stock.py

### 步骤 1: 导入 IntentEngine

```python
from rag.intent_engine import IntentEngine, create_intent_engine
```

### 步骤 2: 初始化 IntentEngine

```python
# 在全局作用域初始化
intent_engine = create_intent_engine()
```

### 步骤 3: 修改 query_gen 节点

```python
def enhanced_query_gen(state: MessagesState):
    """增强的查询生成节点"""
    user_message = state["messages"][-1]
    user_input = user_message.content
    
    # 获取对话历史
    chat_history = state["messages"][:-1]
    
    # 使用 IntentEngine 处理查询
    result = intent_engine.process_query(user_input, chat_history)
    
    # 根据策略选择工具
    if result['strategy'] == 'multi_query':
        # 使用 multi_query_retriever
        return {
            "messages": [
                llm.bind_tools([multi_query_retriever]).invoke([
                    HumanMessage(content=f"请使用 multi_query_retriever 检索: {', '.join(result['rewritten_queries'])}")
                ])
            ]
        }
    elif result['strategy'] == 'decomposition':
        # 处理子问题
        queries_str = ', '.join(result['rewritten_queries'])
        return {
            "messages": [
                llm.bind_tools([retriever, multi_query_retriever]).invoke([
                    HumanMessage(content=f"请检索以下子问题: {queries_str}")
                ])
            ]
        }
    else:  # step_back
        step_back_query = result['rewritten_queries'][0] if result['rewritten_queries'] else user_input
        return {
            "messages": [
                llm.bind_tools([retriever]).invoke([
                    HumanMessage(content=step_back_query)
                ])
            ]
        }

# 替换原来的 query_gen 节点
builder.add_node("query_gen", enhanced_query_gen)
```

## API 参考

### IntentEngine 类

#### `__init__(model, api_key, base_url, temperature)`
初始化 IntentEngine

**参数:**
- `model`: LLM 模型名称（默认: "deepseek-chat"）
- `api_key`: API 密钥（默认从环境变量读取）
- `base_url`: API 基础 URL（默认从环境变量读取）
- `temperature`: 温度参数（默认: 0.3）

#### `process_query(user_input, chat_history=None, enable_memory=True, enable_rerank=True)`
核心处理函数，完整的查询处理流程（优化版）

**参数:**
- `user_input`: 用户输入
- `chat_history`: 对话历史（可选）
- `enable_memory`: 是否启用存量缓存（默认 True）
- `enable_rerank`: 是否启用重排序（默认 True）

**返回:**
```python
{
    "intent": {
        "intent_type": "vague|complex|specific",
        "confidence": 0.0-1.0,
        "reasoning": "判断理由",
        "clean_query": "补全了指代的清洁查询"
    },
    "rewritten_queries": ["查询1", "查询2", ...],  # 已重排序
    "strategy": "multi_query|decomposition|step_back|cached",
    "original_query": "原始查询",
    "clean_query": "清洁查询",
    "use_cache": False,  # 是否使用缓存
    "cached_answer": "..."  # 缓存答案（如果 use_cache=True）
}
```

#### `contextual_rewrite(user_input, chat_history=None)`
【优化 C】上下文感知的查询改写（LLM 原生指代解析 + 意图分类）

**返回:**
```python
{
    "intent_type": "vague|complex|specific",
    "confidence": 0.0-1.0,
    "reasoning": "判断理由",
    "clean_query": "补全了指代的清洁查询"
}
```

#### `rerank_queries(original_query, rewritten_queries, top_k=3)`
【优化 B】查询重排序

**返回:**
```python
[("查询1", 0.9), ("查询2", 0.7), ...]  # (query, score) 元组列表
```

#### `rerank_documents(original_query, documents, top_k=5)`
【优化 B】文档重排序

**返回:**
排序后的文档列表，每个文档包含 `weight` 字段

#### `save_answer_to_memory(query, answer, confidence=0.8, metadata=None)`
【优化 A】保存答案到记忆

#### `check_knowledge_collision(old_answer, new_delta)`
冲突检测

#### `multi_query_rewrite(query, chat_history=None)`
Multi-query 改写

#### `decomposition_rewrite(query, chat_history=None)`
Decomposition 改写

#### `step_back_rewrite(query, chat_history=None)`
Step-back 改写

#### `check_knowledge_collision(old_answer, new_delta)`
冲突检测（预留接口）

## 使用示例

### 示例 1: 模糊查询
```python
result = engine.process_query("AI芯片怎么样？")
# 策略: multi_query
# 生成多个查询变体
```

### 示例 2: 复杂查询
```python
result = engine.process_query("比较台积电和英伟达的AI战略差异")
# 策略: decomposition
# 拆解为多个子问题
```

### 示例 3: 特定查询
```python
result = engine.process_query("台积电2026年Q1毛利率是多少？")
# 策略: step_back
# 生成宏观背景查询
```

### 示例 4: 冲突检测
```python
collision = engine.check_knowledge_collision(
    old_answer="台积电2025年Q4毛利率为53.5%",
    new_delta="台积电2025年Q4毛利率为55.2%"
)
```

## 优化特性详解

### 优化 A: 存量 vs 增量动态路由

**工作原理:**
1. 对于 `specific` 类型查询，首先检查 `user_memory`
2. 如果存在缓存且满足以下条件，直接返回缓存答案：
   - 置信度 ≥ 0.8
   - 时间在 24 小时内
   - 用户未要求更新
3. 否则进行正常的 RAG 流程

**使用场景:**
- 避免重复检索相同的事实性查询
- 提高响应速度
- 减少 API 调用成本

**记忆存储:**
- 默认保存在 `user_memory.json` 文件
- 可通过 `memory_file` 参数自定义路径
- 支持持久化，重启后仍可使用

### 优化 B: 逻辑权重排序

**查询重排序:**
- 使用 LLM 评估每个查询变体与原始意图的相似度
- 返回前 k 个最相关的查询（默认 top_k=3）
- 确保核心逻辑优先

**文档重排序:**
- 基于关键词匹配和结构化事实检测
- 包含结构化事实的文档权重更高
- 返回前 k 个最相关的文档

**使用场景:**
- 减少检索的查询数量，提高效率
- 确保最相关的文档优先返回
- 提升最终答案的质量

### 优化 C: LLM 原生指代解析

**工作原理:**
- 不再使用正则表达式猜测指代
- LLM 直接理解对话上下文
- 在意图分类的同时完成指代补全
- 输出"清洁查询"（clean_query）

**优势:**
- 更准确的指代解析
- 理解复杂的上下文关系
- 支持多种指代形式（"它"、"那家公司"、"这个"等）

## 注意事项

1. **DeepSeek 模型**: 项目使用 DeepSeek 模型，必须使用 JSON 模式而非 `with_structured_output`
2. **环境变量**: 确保设置了 `DEEPSEEK_API_KEY` 和 `DEEPSEEK_BASE_URL`
3. **对话历史**: 提供对话历史可以改善指代解析的效果（优化 C）
4. **错误处理**: 所有方法都包含错误处理，失败时会返回默认值
5. **记忆文件**: `user_memory.json` 会自动创建，建议加入 `.gitignore`
6. **缓存策略**: 24小时内的缓存会自动使用，可通过 `enable_memory=False` 禁用

## 技术细节

### JSON 模式处理
DeepSeek 模型使用 `response_format={"type": "json_object"}` 来确保 JSON 输出。代码会自动解析响应中的 JSON，支持以下格式：
- 纯 JSON 对象
- Markdown 代码块中的 JSON（```json ... ```）

### 指代解析
`_resolve_references` 方法会：
1. 从对话历史中提取实体（股票代码、公司名等）
2. 识别查询中的指代词（"它"、"那家公司"等）
3. 用具体实体替换指代词

## 扩展开发

### 添加新的改写策略
1. 在 `IntentEngine` 类中添加新的改写方法
2. 在 `classify_intent` 中添加新的意图类型
3. 在 `process_query` 中添加新的策略分支

### 改进冲突检测
`check_knowledge_collision` 方法目前是基础实现，可以扩展为：
- 数值冲突检测
- 时间线冲突检测
- 观点冲突检测
- 多源验证

## 相关文件

- `rag/intent_engine.py`: IntentEngine 核心实现
- `rag/intent_engine_integration_example.py`: 集成示例代码
- `techniques/query-rewriting/`: 原始查询改写技术示例
