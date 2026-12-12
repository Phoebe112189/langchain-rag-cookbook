# 🚀 使用 NVIDIA NV-Embed-v2 嵌入模型

## ✅ 已完成的修改

所有代码已更新为使用 **NVIDIA NV-Embed-v2** 嵌入模型：

### 修改的文件
- ✅ **rag/ingestion.py** - 数据入库时使用 NV-Embed-v2
- ✅ **rag/agentic_rag.py** - 检索时使用 NV-Embed-v2
- ✅ **rag/naive_rag.py** - 检索时使用 NV-Embed-v2

### 一致性保证
所有文件都使用完全相同的配置：
```python
embeddings = NVIDIAEmbeddings(
    model="nvidia/nv-embedqa-e5-v5",  # NV-Embed-v2
    api_key=os.getenv("NVIDIA_API_KEY"),
    truncate="END"
)
```

## 📦 第1步：安装依赖

在 Cursor 终端运行：

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook

# 激活虚拟环境
source /Users/phoebewong/Documents/langchainRAG/.venv/bin/activate

# 安装 NVIDIA AI Endpoints
pip install langchain-nvidia-ai-endpoints
```

**或者**添加到 requirements.txt：
```bash
echo "langchain-nvidia-ai-endpoints>=0.3.0" >> requirements.txt
pip install -r requirements.txt
```

## 🔑 第2步：获取 NVIDIA API 密钥

1. **访问 NVIDIA Build 平台**：https://build.nvidia.com/explore/discover

2. **找到 NV-Embed-v2 模型**：
   - 搜索 "nv-embedqa-e5-v5" 或 "NV-Embed-v2"
   - 点击模型卡片

3. **生成 API 密钥**：
   - 点击 "Get API Key" 或 "Generate Key"
   - 复制生成的密钥（格式：`nvapi-xxxxx`）

## ⚙️ 第3步：配置环境变量

### 在 Cursor 中创建/编辑 .env 文件

1. **打开或创建 .env 文件**（在项目根目录）

2. **添加以下配置**：

```bash
# ====================================
# DeepSeek + NVIDIA 嵌入配置
# ====================================

# DeepSeek API 密钥（聊天模型）
DEEPSEEK_API_KEY=sk-你的deepseek密钥
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1

# NVIDIA API 密钥（嵌入模型）
NVIDIA_API_KEY=nvapi-你的nvidia密钥

# PostgreSQL 数据库
DATABASE_URL=postgresql+psycopg://localhost:5432/rag_db

# 可选：LangSmith 追踪
# LANGCHAIN_TRACING_V2=true
# LANGCHAIN_API_KEY=your-langsmith-api-key
```

3. **保存文件**：`Cmd + S`

## ✅ 第4步：测试嵌入模型

在终端运行测试脚本：

```bash
python3 test_nvidia_embeddings.py
```

**预期输出：**
```
🔍 检查 NVIDIA API 配置...
✅ NVIDIA_API_KEY: 已配置 (nvapi-xxxx...)

🚀 测试 NVIDIA NV-Embed-v2 嵌入模型...
📤 测试单个文本嵌入...
✅ 嵌入成功！
   - 文本长度: 25 字符
   - 嵌入向量维度: 1024
   - 向量示例（前5维）: [0.123, -0.456, ...]

📤 测试批量文本嵌入...
✅ 批量嵌入成功！
   - 文本数量: 3
   - 每个向量维度: 1024

🔍 测试语义相似度...
   文本 1: 深度学习是人工智能的一个分支... (相似度: 0.8234)
   文本 2: 自然语言处理技术发展迅速... (相似度: 0.7123)
   文本 3: 向量数据库用于存储和检索嵌入向量... (相似度: 0.6891)

🎉 NVIDIA NV-Embed-v2 配置测试通过！
```

## 🗄️ 第5步：准备数据库

### 方案A：本地 PostgreSQL

```bash
# Mac 安装
brew install postgresql@14
brew services start postgresql@14

# 创建数据库
createdb rag_db

# 测试连接
psql rag_db
```

### 方案B：云数据库（推荐）

**Supabase（免费且易用）**：
1. 访问：https://supabase.com
2. 创建新项目
3. 获取连接字符串（Database → Connection string → URI）
4. 格式：`postgresql+psycopg://postgres:[password]@[host]:5432/postgres`

**其他选项**：
- Neon: https://neon.tech
- Railway: https://railway.app

## 📊 第6步：运行数据摄取（入库）

⚠️ **重要**：这一步将使用 **NVIDIA NV-Embed-v2** 将文档嵌入到向量数据库

```bash
# 确保虚拟环境已激活
source /Users/phoebewong/Documents/langchainRAG/.venv/bin/activate

# 运行摄取脚本
python3 rag/ingestion.py
```

**预期输出：**
```
There are XX documents loaded
Indexing documents...
✅ Successfully indexed XX documents
```

**摄取过程说明：**
1. 从 Vercel AI SDK 文档下载内容
2. 使用语义分块器分割文档
3. 使用 **NV-Embed-v2** 为每个块生成嵌入向量
4. 将向量存储到 PostgreSQL (pgvector)

## 🎯 第7步：启动 RAG 服务

```bash
# 启动 LangGraph 开发服务器
langgraph dev
```

**预期输出：**
```
Ready!
- API: http://127.0.0.1:2024
- Docs: http://127.0.0.1:2024/docs
- LangGraph Studio: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
```

## 🧪 第8步：测试 RAG 系统

### 使用 Swagger UI

1. 打开浏览器：http://127.0.0.1:2024/docs
2. 找到 `/runs/stream` 端点
3. 测试请求：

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

### 使用 curl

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

## 🔍 验证嵌入模型一致性

运行以下命令确认所有文件使用相同的嵌入模型：

```bash
# 检查所有 Python 文件中的嵌入模型配置
grep -n "NVIDIAEmbeddings" rag/*.py
```

**应该看到：**
```
rag/ingestion.py:7:from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings
rag/ingestion.py:22:embeddings = NVIDIAEmbeddings(
rag/agentic_rag.py:7:from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings
rag/agentic_rag.py:13:embeddings = NVIDIAEmbeddings(
rag/naive_rag.py:5:from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings
rag/naive_rag.py:11:embeddings = NVIDIAEmbeddings(
```

## ⚠️ 重要注意事项

### 1. 嵌入模型一致性（关键！）

**必须保证**：
- ✅ ingestion.py（入库）使用 `nvidia/nv-embedqa-e5-v5`
- ✅ agentic_rag.py（检索）使用 `nvidia/nv-embedqa-e5-v5`
- ✅ naive_rag.py（检索）使用 `nvidia/nv-embedqa-e5-v5`

**如果不一致会导致**：
- ❌ 检索结果不准确
- ❌ 语义相似度计算错误
- ❌ RAG 系统无法正常工作

### 2. 切换嵌入模型

如果需要切换到其他嵌入模型：

```bash
# 1. 修改所有文件中的嵌入模型配置
# 2. 清空数据库（或创建新的 collection）
# 3. 重新运行 ingestion.py

# 清空现有数据（可选）
psql rag_db -c "DROP TABLE IF EXISTS langchain_pg_embedding;"
psql rag_db -c "DROP TABLE IF EXISTS langchain_pg_collection;"

# 重新入库
python3 rag/ingestion.py
```

### 3. NVIDIA API 配额

- 免费层有 API 调用限制
- NV-Embed-v2 每次调用消耗一定配额
- 大量文档入库时注意配额限制

### 4. 向量维度

NV-Embed-v2 输出：
- **维度**：1024
- **模型**：基于 E5-large 架构
- **性能**：MTEB 排行榜顶级性能

## 💡 性能优势

### NV-Embed-v2 vs OpenAI text-embedding-3-small

| 指标 | NV-Embed-v2 | OpenAI small |
|------|-------------|--------------|
| 向量维度 | 1024 | 1536 |
| MTEB 得分 | ~70 | ~62 |
| 多语言支持 | ✅ 优秀 | ✅ 良好 |
| API 成本 | 免费层充足 | $0.02/1M tokens |
| 响应速度 | 快 | 很快 |

## 🐛 常见问题

### 1. 导入错误

**错误**: `ModuleNotFoundError: No module named 'langchain_nvidia_ai_endpoints'`

**解决**:
```bash
pip install langchain-nvidia-ai-endpoints
```

### 2. API 认证失败

**错误**: `Authentication failed` 或 `Invalid API key`

**解决**:
```bash
# 检查 API key
python3 -c "import os; from dotenv import load_dotenv; load_dotenv(); print(os.getenv('NVIDIA_API_KEY'))"

# 重新生成 API key：https://build.nvidia.com
```

### 3. 模型不可用

**错误**: `Model nvidia/nv-embedqa-e5-v5 not found`

**解决**:
- 检查是否使用了正确的模型名称
- 确认 NVIDIA Build 平台上该模型可用
- 备用模型名：`nvidia/embed-qa-4` 或 `nvidia/nv-embed-v1`

### 4. 检索结果不准确

**原因**: 入库和检索使用了不同的嵌入模型

**解决**:
```bash
# 确认所有文件使用相同模型
grep "model=" rag/*.py

# 如果不一致，重新入库
python3 rag/ingestion.py
```

## 📈 下一步

1. **优化检索**：
   - 调整 `search_kwargs={"k": 5}` 中的 k 值
   - 实验不同的分块策略

2. **监控性能**：
   - 使用 LangSmith 追踪检索质量
   - 分析嵌入向量的语义相似度

3. **扩展数据源**：
   - 修改 `ingestion.py` 添加自己的文档
   - 支持 PDF、Word 等多种格式

## 🎯 配置总结

```bash
# 最终配置清单
✅ DEEPSEEK_API_KEY - 聊天模型
✅ NVIDIA_API_KEY - 嵌入模型（NV-Embed-v2）
✅ DATABASE_URL - PostgreSQL 数据库
✅ 所有文件使用相同的嵌入模型
✅ 已安装 langchain-nvidia-ai-endpoints
```

完成这些步骤后，你的 RAG 系统将使用：
- **DeepSeek** 处理对话和推理（低成本高性能）
- **NVIDIA NV-Embed-v2** 处理文档嵌入和检索（顶级质量）

