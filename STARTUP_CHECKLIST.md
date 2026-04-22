# 🚀 RAG 系统启动清单

## ✅ 已完成的配置

- [x] Python 虚拟环境
- [x] 依赖包安装（langchain, langgraph, nvidia-ai-endpoints 等）
- [x] DeepSeek API 配置
- [x] NVIDIA API 配置
- [x] PostgreSQL 数据库连接
- [x] pgvector 扩展安装

## 📋 接下来的步骤

### 第1步：测试所有 API 配置 ✅

确保所有 API 都能正常工作：

```bash
# 测试 DeepSeek（聊天模型）
python3 test_deepseek.py

# 测试 NVIDIA 嵌入（嵌入模型）
python3 test_nvidia_embeddings.py
```

**预期结果：**
- DeepSeek 能够正常回复消息
- NVIDIA 嵌入能够生成 1024 维向量

---

### 第2步：运行数据摄取（Ingestion）⚠️

这一步会：
1. 从 Vercel AI SDK 文档网站下载内容
2. 使用语义分块器分割文档
3. 使用 NVIDIA NV-Embed-v2 生成嵌入向量
4. 将向量存储到 PostgreSQL 数据库

```bash
python3 rag/ingestion.py
```

**预期时间：** 5-15 分钟（取决于网络速度）

**预期输出：**
```
There are XX documents loaded
Indexing documents...
{'num_added': XX, 'num_updated': 0, 'num_skipped': 0, 'num_deleted': 0}
```

**注意事项：**
- 需要稳定的网络连接（下载文档）
- 会消耗 NVIDIA API 配额（嵌入向量）
- 第一次运行时间较长，后续更新较快

---

### 第3步：启动 RAG 服务 🎯

```bash
langgraph dev
```

**预期输出：**
```
Ready!
- API: http://127.0.0.1:2024
- Docs: http://127.0.0.1:2024/docs
- LangGraph Studio: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
```

**可用的 RAG 模式：**
- `naive_rag` - 简单 RAG（检索 + 回答）
- `agentic_rag` - 智能 RAG（文档评分 + 查询重写）

---

### 第4步：测试 RAG 系统 🧪

#### 方法A：使用 Swagger UI（推荐）

1. 打开浏览器：http://127.0.0.1:2024/docs
2. 找到 `/runs/stream` 端点
3. 点击 "Try it out"
4. 输入测试数据：

```json
{
  "assistant_id": "naive_rag",
  "input": {
    "messages": [
      {
        "role": "user",
        "content": "What is Vercel AI SDK?"
      }
    ]
  }
}
```

5. 点击 "Execute"

#### 方法B：使用 curl

```bash
curl -X POST http://127.0.0.1:2024/runs/stream \
  -H "Content-Type: application/json" \
  -d '{
    "assistant_id": "agentic_rag",
    "input": {
      "messages": [
        {
          "role": "user",
          "content": "介绍一下 Vercel AI SDK 的核心功能"
        }
      ]
    }
  }'
```

#### 方法C：使用 LangGraph Studio（可视化）

1. 访问：https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
2. 可视化查看 RAG 流程
3. 实时调试和追踪

---

## 🎯 完整启动脚本

创建一个快速启动脚本：

```bash
#!/bin/bash
# quick_start.sh

cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook

echo "🔍 第1步：测试 API 配置..."
python3 test_deepseek.py
python3 test_nvidia_embeddings.py

echo ""
echo "📊 第2步：测试数据库..."
python3 test_database.py

echo ""
echo "📥 第3步：运行数据摄取..."
echo "⚠️  这一步需要 5-15 分钟，请耐心等待..."
python3 rag/ingestion.py

echo ""
echo "🚀 第4步：启动 RAG 服务..."
echo "访问 http://127.0.0.1:2024/docs 测试系统"
langgraph dev
```

---

## ⚠️ 常见问题

### Q1: ingestion.py 运行很慢？
**A:** 正常现象，第一次需要：
- 下载所有文档
- 为每个文档块生成嵌入向量
- 建议等待完成，中断后需要重新开始

### Q2: 如何更新文档？
**A:** 重新运行 `ingestion.py`，它会智能更新：
- 新增的文档会被添加
- 已有的文档会被跳过
- 删除的文档会被清理

### Q3: 如何切换不同的 RAG 模式？
**A:** 在 API 请求中修改 `assistant_id`：
```json
{
  "assistant_id": "naive_rag",     // 简单模式
  // 或
  "assistant_id": "agentic_rag"    // 智能模式
}
```

### Q4: 如何停止服务？
**A:** 在终端按 `Ctrl + C`

### Q5: 如何查看日志？
**A:** 
- 终端会实时显示请求日志
- LangSmith 可以查看详细追踪（需配置 LANGCHAIN_TRACING_V2）

---

## 📊 系统架构总结

```
┌─────────────────────────────────────────────────────────┐
│                   RAG 系统架构                          │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  用户查询                                               │
│     ↓                                                   │
│  DeepSeek Chat (对话模型)                              │
│     ↓                                                   │
│  生成检索查询                                           │
│     ↓                                                   │
│  NVIDIA NV-Embed-v2 (嵌入模型)                         │
│     ↓                                                   │
│  PostgreSQL + pgvector (向量检索)                      │
│     ↓                                                   │
│  检索相关文档                                           │
│     ↓                                                   │
│  DeepSeek Chat (生成答案)                              │
│     ↓                                                   │
│  返回结果                                               │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## 🎓 进阶配置

### 启用 LangSmith 追踪（可选）

在 `.env` 中添加：

```bash
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your-langsmith-api-key
LANGCHAIN_PROJECT=my-rag-project
```

访问：https://smith.langchain.com 获取 API key

### 调整检索参数

在 `rag/agentic_rag.py` 和 `rag/naive_rag.py` 中：

```python
# 修改检索数量
vector_retriever = vector_store.as_retriever(
    search_kwargs={"k": 5}  # 改为 3, 7, 10 等
)
```

### 切换 DeepSeek 模型

```python
llm = ChatOpenAI(
    model="deepseek-chat",      # 标准模型
    # model="deepseek-reasoner", # 推理模型（更强）
    ...
)
```

---

## 📚 相关文档

- `DATABASE_SETUP_GUIDE.md` - 数据库配置详解
- `NVIDIA_SETUP.md` - NVIDIA 嵌入模型配置
- `QUICKSTART_DEEPSEEK.md` - DeepSeek 快速开始
- `ALTERNATIVE_MODELS.md` - 其他模型选项

---

## ✅ 启动检查清单

在启动前确认：

- [ ] `.env` 文件配置完整
- [ ] `test_deepseek.py` 通过
- [ ] `test_nvidia_embeddings.py` 通过
- [ ] `test_database.py` 通过
- [ ] 网络连接稳定
- [ ] 有足够的 API 配额

全部确认后，开始运行 `ingestion.py`！

