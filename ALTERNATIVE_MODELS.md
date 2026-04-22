# 🔄 使用替代 LLM 模型指南

## 概述

项目中使用了两种 OpenAI 服务：
1. **聊天模型 (ChatOpenAI)** - 用于对话和推理（可以轻松替换）
2. **嵌入模型 (OpenAIEmbeddings)** - 用于文本向量化（替换需谨慎）

## ✅ 方案1：使用 DeepSeek

### 配置 .env 文件

```bash
# DeepSeek API（兼容 OpenAI API 格式）
DEEPSEEK_API_KEY=your-deepseek-api-key
DEEPSEEK_BASE_URL=https://api.deepseek.com

# 嵌入模型仍使用 OpenAI（推荐）
OPENAI_API_KEY=your-openai-api-key

# 数据库
DATABASE_URL=postgresql+psycopg://localhost:5432/rag_db
```

### 修改代码

在 `rag/agentic_rag.py` 和 `rag/naive_rag.py` 中：

```python
import os
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

# 使用 DeepSeek 作为聊天模型
llm = ChatOpenAI(
    model="deepseek-chat",  # 或 "deepseek-reasoner"
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL"),
    temperature=0.7
)

# 嵌入模型仍使用 OpenAI
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=os.getenv("OPENAI_API_KEY")
)
```

## ✅ 方案2：使用 Google Gemini

### 安装依赖

```bash
pip install langchain-google-genai
```

### 配置 .env 文件

```bash
# Google Gemini API
GOOGLE_API_KEY=your-google-api-key

# 嵌入模型仍使用 OpenAI（推荐）
OPENAI_API_KEY=your-openai-api-key

# 数据库
DATABASE_URL=postgresql+psycopg://localhost:5432/rag_db
```

### 修改代码

```python
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import OpenAIEmbeddings

# 使用 Gemini 作为聊天模型
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash-exp",  # 或 "gemini-1.5-pro"
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7
)

# 嵌入模型仍使用 OpenAI
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=os.getenv("OPENAI_API_KEY")
)
```

## ⚠️ 方案3：完全不使用 OpenAI

如果想完全避免使用 OpenAI，可以使用：

### 聊天模型选择
- **DeepSeek**: `deepseek-chat` 或 `deepseek-reasoner`
- **Gemini**: `gemini-2.0-flash-exp`
- **Ollama本地**: `llama3.1`, `qwen2.5` 等

### 嵌入模型选择
- **Gemini Embeddings**: `models/text-embedding-004`
- **本地模型 (HuggingFace)**: `sentence-transformers/all-MiniLM-L6-v2`
- **智谱 AI**: `embedding-2` 或 `embedding-3`

### 示例：Gemini 聊天 + 嵌入

```python
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

# Gemini 聊天模型
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash-exp",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# Gemini 嵌入模型
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/text-embedding-004",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)
```

## 🚨 重要注意事项

### 1. 嵌入模型兼容性
- **如果已有数据**：必须使用相同的嵌入模型，否则检索会失败
- **新项目**：可以自由选择任何嵌入模型
- **切换嵌入模型**：需要重新运行 `ingestion.py` 重建向量库

### 2. 功能兼容性

| 功能 | OpenAI | DeepSeek | Gemini | 本地模型 |
|------|--------|----------|--------|----------|
| 基本对话 | ✅ | ✅ | ✅ | ✅ |
| Function Calling | ✅ | ✅ | ✅ | ⚠️ 部分 |
| Structured Output | ✅ | ⚠️ 有限 | ✅ | ⚠️ 有限 |
| 流式输出 | ✅ | ✅ | ✅ | ✅ |

### 3. 代码修改位置

需要修改以下文件：
- `rag/agentic_rag.py` - 第7、12、58行
- `rag/naive_rag.py` - 第5、10、34行  
- `rag/ingestion.py` - 第7、20行

## 💡 推荐配置

### 性价比方案
- **聊天模型**: DeepSeek (价格便宜，性能好)
- **嵌入模型**: OpenAI `text-embedding-3-small` (质量高，成本低)

### 完全免费方案
- **聊天模型**: Gemini 2.0 Flash (有免费额度)
- **嵌入模型**: Gemini Embeddings (有免费额度)

### 本地部署方案
- **聊天模型**: Ollama + Qwen2.5
- **嵌入模型**: HuggingFace sentence-transformers

