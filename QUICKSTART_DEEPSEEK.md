# 🚀 使用 DeepSeek 快速开始

## 📝 已完成的修改

所有代码已配置为使用 DeepSeek：
- ✅ `rag/agentic_rag.py` - 使用 DeepSeek 聊天模型
- ✅ `rag/naive_rag.py` - 使用 DeepSeek 聊天模型  
- ✅ `rag/ingestion.py` - 使用 OpenAI 嵌入模型
- ✅ base_url 正确设置为 `https://api.deepseek.com/v1`

## 🔧 第1步：配置环境变量

### 在 Cursor 中创建 .env 文件

1. **创建文件**：在项目根目录右键 → New File → 输入 `.env`

2. **复制以下内容到 .env 文件**：

```bash
# DeepSeek API 密钥（主要聊天模型）
DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxxxxx
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1

# OpenAI API 密钥（仅用于嵌入模型，成本很低）
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx

# PostgreSQL 数据库（先用这个测试连接即可）
DATABASE_URL=postgresql+psycopg://localhost:5432/rag_db
```

3. **获取 API 密钥**：
   - **DeepSeek**: https://platform.deepseek.com/api_keys
   - **OpenAI**: https://platform.openai.com/api-keys

4. **保存文件**：`Cmd + S` (Mac) 或 `Ctrl + S` (Windows)

## 🗄️ 第2步：设置 PostgreSQL（可选）

### 方案A：跳过数据库（先测试 LLM）

可以先测试 DeepSeek 是否配置正确，稍后再设置数据库：

```python
# 创建测试文件 test_deepseek.py
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="deepseek-chat",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL"),
    temperature=0.7
)

response = llm.invoke("你好，请用中文介绍一下你自己")
print(response.content)
```

运行测试：
```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
/Users/phoebewong/Documents/langchainRAG/.venv/bin/python test_deepseek.py
```

### 方案B：本地安装 PostgreSQL

**Mac:**
```bash
# 安装
brew install postgresql@14

# 启动服务
brew services start postgresql@14

# 创建数据库
createdb rag_db
```

**检查连接：**
```bash
psql rag_db
# 如果能进入 psql，说明数据库配置成功
# 输入 \q 退出
```

### 方案C：使用云数据库（推荐）

**免费选项：**

1. **Supabase** (推荐)
   - 访问：https://supabase.com
   - 创建项目 → 获取连接字符串
   - 格式：`postgresql+psycopg://postgres:[password]@[host]:5432/postgres`

2. **Neon**
   - 访问：https://neon.tech
   - 免费额度充足

3. **Railway**
   - 访问：https://railway.app
   - 提供免费 PostgreSQL

## ✅ 第3步：验证配置

在 Cursor 终端中运行：

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook

# 激活虚拟环境
source /Users/phoebewong/Documents/langchainRAG/.venv/bin/activate

# 检查环境变量
python3 -c "
from dotenv import load_dotenv
import os

load_dotenv()
print('✅ DeepSeek API Key:', 'Configured' if os.getenv('DEEPSEEK_API_KEY') else '❌ Missing')
print('✅ OpenAI API Key:', 'Configured' if os.getenv('OPENAI_API_KEY') else '❌ Missing')
print('✅ Database URL:', 'Configured' if os.getenv('DATABASE_URL') else '❌ Missing')
print('✅ DeepSeek Base URL:', os.getenv('DEEPSEEK_BASE_URL'))
"
```

## 🚀 第4步：运行数据摄取（需要数据库）

**注意**：只有配置好数据库后才运行这一步

```bash
# 运行数据摄取脚本（将 AI SDK 文档嵌入到向量数据库）
python3 rag/ingestion.py
```

预期输出：
```
There are XX documents loaded
✅ 数据摄取完成
```

## 🎯 第5步：启动 RAG Agent

### 使用 LangGraph CLI

```bash
# 启动开发服务器
langgraph dev
```

预期输出：
```
Ready!
- API: http://127.0.0.1:2024
- Docs: http://127.0.0.1:2024/docs
- LangGraph Studio: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
```

### 测试 Agent

在浏览器打开：http://127.0.0.1:2024/docs

或使用 curl 测试：

```bash
curl -X POST http://127.0.0.1:2024/runs/stream \
  -H "Content-Type: application/json" \
  -d '{
    "assistant_id": "naive_rag",
    "input": {"messages": [{"role": "user", "content": "What is Vercel AI SDK?"}]}
  }'
```

## 🐛 常见问题排查

### 1. DeepSeek API 错误

**错误**: `Could not resolve hostname api.deepseek.com`
**解决**: 检查网络连接，确保可以访问 DeepSeek API

**错误**: `Invalid API key`
**解决**: 
```bash
# 检查 API key
python3 -c "import os; from dotenv import load_dotenv; load_dotenv(); print(os.getenv('DEEPSEEK_API_KEY'))"
```

**错误**: `404 Not Found` 或 `The model 'deepseek-chat' does not exist`
**解决**: 确认 base_url 包含 `/v1`：`https://api.deepseek.com/v1`

### 2. 数据库连接错误

**错误**: `could not connect to server: Connection refused`
**解决**:
```bash
# 检查 PostgreSQL 是否运行
brew services list | grep postgresql

# 重启服务
brew services restart postgresql@14
```

**错误**: `database "rag_db" does not exist`
**解决**:
```bash
createdb rag_db
```

### 3. OpenAI 嵌入模型错误

**错误**: `Invalid API key for OpenAI`
**解决**: 嵌入模型仍需要 OpenAI API key，但成本很低（约 $0.0001/1K tokens）

如果想完全避免 OpenAI：
- 可以使用本地嵌入模型（HuggingFace）
- 或使用 Gemini 嵌入（Google AI Studio 有免费额度）

## 📊 成本估算

使用 DeepSeek + OpenAI 嵌入的成本：

- **DeepSeek Chat**: ~$0.14 / 1M tokens（输入）
- **OpenAI Embedding**: ~$0.02 / 1M tokens
- **总成本**: 对话为主要成本，嵌入成本可忽略

对比全 OpenAI：成本降低 **90%+**

## 🎓 下一步

1. **探索不同的 RAG 技术**：
   - 查看 `techniques/` 文件夹中的 Jupyter notebooks
   - 了解不同的分块、检索和查询重写策略

2. **自定义你的数据**：
   - 修改 `rag/ingestion.py` 中的数据源
   - 添加自己的文档进行检索

3. **优化性能**：
   - 调整 temperature 和其他 LLM 参数
   - 实验不同的 chunk 大小和检索策略

## 💡 提示

- DeepSeek 支持中文，可以用中文提问
- 如果需要更强推理能力，可以切换到 `deepseek-reasoner` 模型
- LangSmith 可以帮助调试和追踪 agent 行为（可选配置）

