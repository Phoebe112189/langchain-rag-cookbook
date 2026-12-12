# 🏗️ LangChain RAG 项目蓝图 - Windows 复现指南

> **目标**：在 Windows 系统上完整复现并继续开发此 RAG（检索增强生成）项目

---

## 📋 目录

1. [项目概述](#项目概述)
2. [技术栈](#技术栈)
3. [系统架构](#系统架构)
4. [环境要求](#环境要求)
5. [完整安装步骤](#完整安装步骤)
6. [项目结构](#项目结构)
7. [配置说明](#配置说明)
8. [运行指南](#运行指南)
9. [开发指南](#开发指南)
10. [常见问题](#常见问题)
11. [API 密钥获取](#api-密钥获取)

---

## 📖 项目概述

这是一个基于 LangChain 和 LangGraph 的 RAG（检索增强生成）系统，用于构建智能问答系统。项目支持：

- **多种 RAG 模式**：Naive RAG、Agentic RAG、金融领域 RAG、美股 RAG
- **自动化评估**：基于 RAGAS 的评估管道
- **多种数据源**：支持文档、网站、自定义数据
- **向量存储**：PostgreSQL + pgvector
- **多模型支持**：DeepSeek（聊天）、NVIDIA（嵌入）

### 核心功能

1. **文档摄取（Ingestion）**：将文档分块、嵌入并存储到向量数据库
2. **智能检索（Retrieval）**：基于语义相似度的文档检索
3. **生成回答（Generation）**：使用 LLM 基于检索内容生成答案
4. **评估系统（Evaluation）**：自动化评估 RAG 质量

---

## 🛠️ 技术栈

### 核心框架
- **LangChain** (0.3.26+)：RAG 框架
- **LangGraph** (0.5.1+)：图式工作流编排
- **LangGraph CLI**：开发服务器

### AI 模型
- **DeepSeek**：聊天模型（推理、对话）
- **NVIDIA NV-Embed-v2**：嵌入模型（向量化）

### 数据库
- **PostgreSQL** (14+)：关系型数据库
- **pgvector**：向量扩展

### Python 环境
- **Python** 3.9+（推荐 3.10 或 3.11）
- **虚拟环境**：venv 或 conda

### 其他依赖
- **RAGAS**：RAG 评估框架
- **datasets**：数据集处理
- **pandas**：数据处理

---

## 🏛️ 系统架构

```
┌─────────────────────────────────────────────────────────────┐
│                    RAG 系统架构                              │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  用户查询                                                    │
│     ↓                                                       │
│  LangGraph Agent (路由决策)                                │
│     ↓                                                       │
│  DeepSeek Chat (查询理解/重写)                             │
│     ↓                                                       │
│  NVIDIA NV-Embed-v2 (查询向量化)                           │
│     ↓                                                       │
│  PostgreSQL + pgvector (向量检索)                          │
│     ↓                                                       │
│  检索相关文档块                                             │
│     ↓                                                       │
│  DeepSeek Chat (生成答案)                                  │
│     ↓                                                       │
│  返回结果给用户                                             │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### 数据流

1. **摄取流程**：
   ```
   文档 → 语义分块 → NVIDIA 嵌入 → PostgreSQL 存储
   ```

2. **查询流程**：
   ```
   用户问题 → 查询重写 → 向量化 → 检索 → 上下文 → 生成答案
   ```

---

## 💻 环境要求

### Windows 系统要求
- **操作系统**：Windows 10/11（64位）
- **内存**：至少 8GB RAM（推荐 16GB）
- **磁盘空间**：至少 5GB 可用空间
- **网络**：稳定的互联网连接（用于 API 调用）

### 必需软件
1. **Python 3.9+**
   - 下载：https://www.python.org/downloads/
   - 安装时勾选 "Add Python to PATH"

2. **Git**（可选，用于版本控制）
   - 下载：https://git-scm.com/download/win

3. **PostgreSQL**（可选，本地开发）
   - 下载：https://www.postgresql.org/download/windows/
   - 或使用云数据库（推荐）

4. **代码编辑器**
   - VS Code：https://code.visualstudio.com/
   - 或 PyCharm：https://www.jetbrains.com/pycharm/

---

## 🚀 完整安装步骤

### 第1步：安装 Python

1. **下载 Python**
   - 访问：https://www.python.org/downloads/
   - 下载 Python 3.10 或 3.11（64位）

2. **安装 Python**
   - 运行安装程序
   - ✅ **重要**：勾选 "Add Python to PATH"
   - 选择 "Install Now"

3. **验证安装**
   ```powershell
   python --version
   # 应显示：Python 3.10.x 或 3.11.x
   
   pip --version
   # 应显示：pip 版本信息
   ```

### 第2步：克隆/下载项目

#### 方法A：如果项目在 Git 仓库
```powershell
# 打开 PowerShell 或 CMD
cd C:\Users\YourName\Documents
git clone <repository-url> langchainRAG
cd langchainRAG\langchain-rag-cookbook
```

#### 方法B：如果项目是压缩包
1. 解压项目到 `C:\Users\YourName\Documents\langchainRAG`
2. 打开 PowerShell：
   ```powershell
   cd C:\Users\YourName\Documents\langchainRAG\langchain-rag-cookbook
   ```

### 第3步：创建虚拟环境

```powershell
# 在项目根目录创建虚拟环境
python -m venv venv

# 激活虚拟环境
# PowerShell:
.\venv\Scripts\Activate.ps1

# 如果遇到执行策略错误，运行：
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# CMD:
venv\Scripts\activate.bat
```

**验证虚拟环境**：
```powershell
# 应显示 (venv) 前缀
(venv) PS C:\...\langchain-rag-cookbook>
```

### 第4步：安装依赖

```powershell
# 确保虚拟环境已激活
pip install --upgrade pip

# 安装项目依赖
pip install -r requirements.txt

# 如果使用 NVIDIA 嵌入（推荐）
pip install langchain-nvidia-ai-endpoints

# 如果使用 RAGAS 评估
pip install ragas datasets
```

**安装时间**：约 5-10 分钟（取决于网络速度）

### 第5步：配置数据库

#### 方案A：使用云数据库（推荐，最简单）

**Supabase（免费）**：

1. **注册账号**
   - 访问：https://supabase.com
   - 使用 GitHub 或邮箱注册

2. **创建项目**
   - 点击 "New project"
   - 项目名称：`rag-project`
   - 设置数据库密码（记住它！）
   - 选择区域（推荐：Southeast Asia - Singapore）

3. **获取连接字符串**
   - 项目创建后，点击左侧 "Database"
   - 点击 "Connection string"
   - 选择 "URI" 标签
   - 复制连接字符串

4. **修改连接字符串格式**
   - 原始格式：`postgresql://postgres.xxx:password@host:5432/postgres`
   - 修改为：`postgresql+psycopg://postgres.xxx:password@host:5432/postgres`
   - **注意**：添加 `+psycopg`

5. **启用 pgvector 扩展**
   - 在 Supabase 控制台，点击 "SQL Editor"
   - 点击 "New query"
   - 执行：
     ```sql
     CREATE EXTENSION IF NOT EXISTS vector;
     ```
   - 点击 "Run"

**其他云数据库选项**：
- **Neon**：https://neon.tech（免费，自动休眠）
- **Railway**：https://railway.app（$5/月，稳定）

#### 方案B：本地 PostgreSQL（可选）

1. **下载安装 PostgreSQL**
   - 访问：https://www.postgresql.org/download/windows/
   - 下载 PostgreSQL 14 或 16
   - 运行安装程序
   - 记住设置的 postgres 用户密码

2. **创建数据库**
   - 打开 pgAdmin（安装时自动安装）
   - 连接到本地服务器
   - 右键 "Databases" → "Create" → "Database"
   - 名称：`rag_db`

3. **安装 pgvector 扩展**
   - 在 pgAdmin 中，选择 `rag_db` 数据库
   - 点击 "Tools" → "Query Tool"
   - 执行：
     ```sql
     CREATE EXTENSION IF NOT EXISTS vector;
     ```

4. **配置连接字符串**
   ```
   postgresql+psycopg://postgres:你的密码@localhost:5432/rag_db
   ```

### 第6步：配置环境变量

1. **创建 `.env` 文件**
   - 在项目根目录 `langchain-rag-cookbook` 创建 `.env` 文件
   - 使用 VS Code 或记事本创建

2. **添加配置内容**

   ```bash
   # ====================================
   # DeepSeek + NVIDIA 嵌入配置
   # ====================================
   
   # DeepSeek API 密钥（聊天模型）
   # 获取地址：https://platform.deepseek.com/api_keys
   DEEPSEEK_API_KEY=sk-你的deepseek密钥
   DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
   
   # NVIDIA API 密钥（嵌入模型）
   # 获取地址：https://build.nvidia.com/explore/discover
   NVIDIA_API_KEY=nvapi-你的nvidia密钥
   
   # PostgreSQL 数据库连接字符串
   # Supabase 示例：
   DATABASE_URL=postgresql+psycopg://postgres.xxxxx:密码@aws-0-region.pooler.supabase.com:6543/postgres
   
   # 本地数据库示例：
   # DATABASE_URL=postgresql+psycopg://postgres:密码@localhost:5432/rag_db
   
   # 可选：LangSmith 调试追踪
   # LANGCHAIN_TRACING_V2=true
   # LANGCHAIN_API_KEY=your-langsmith-api-key
   # LANGCHAIN_PROJECT=my-rag-project
   ```

3. **替换占位符**
   - 将 `sk-你的deepseek密钥` 替换为真实的 DeepSeek API Key
   - 将 `nvapi-你的nvidia密钥` 替换为真实的 NVIDIA API Key
   - 将数据库连接字符串替换为你的实际连接字符串

4. **保存文件**
   - 确保文件名为 `.env`（不是 `.env.txt`）
   - 在 Windows 中，如果无法创建 `.env`，可以先创建 `.env.txt`，然后重命名为 `.env`

### 第7步：验证配置

```powershell
# 确保虚拟环境已激活
# 测试 DeepSeek API
python test_deepseek.py

# 测试 NVIDIA 嵌入
python test_nvidia_embeddings.py

# 测试数据库连接
python test_database.py
```

**预期输出**：
- ✅ DeepSeek API 连接成功
- ✅ NVIDIA 嵌入模型工作正常
- ✅ 数据库连接成功，pgvector 已安装

---

## 📁 项目结构

```
langchain-rag-cookbook/
│
├── .env                          # 环境变量配置（需自己创建）
├── requirements.txt              # Python 依赖列表
├── langgraph.json               # LangGraph 配置
│
├── rag/                          # RAG 核心代码
│   ├── ingestion.py             # 数据摄取（默认：AI SDK 文档）
│   ├── ingestion_custom.py      # 自定义数据摄取
│   ├── ingestion_financial.py  # 金融数据摄取
│   ├── naive_rag.py             # 简单 RAG 模式
│   ├── agentic_rag.py           # 智能 RAG 模式
│   ├── agentic_rag_deepseek.py  # DeepSeek 版本
│   ├── agentic_rag_financial.py # 金融领域 RAG
│   ├── agentic_rag_us_stock.py  # 美股 RAG
│   └── agentic_rag_multi_collection.py  # 多集合 RAG
│
├── documents/                    # 文档数据目录
│   ├── full.md                  # 示例文档
│   ├── GF-PCB.md                # 示例文档
│   └── ...                      # 其他文档
│
├── scripts/                      # 工具脚本
│   ├── auto_eval_system.py      # 自动化评估系统
│   ├── rag_quality_check.py     # RAG 质量检查
│   └── ...
│
├── techniques/                   # RAG 技术示例
│   ├── chunking/                # 分块技术
│   ├── embedding/               # 嵌入技术
│   ├── indexing/                # 索引技术
│   ├── query-rewriting/         # 查询重写
│   └── retriever/               # 检索器
│
├── evaluation_results/           # 评估结果输出目录
│
├── test_*.py                    # 测试脚本
│   ├── test_deepseek.py         # DeepSeek 测试
│   ├── test_nvidia_embeddings.py # NVIDIA 测试
│   └── test_database.py         # 数据库测试
│
└── *.md                         # 文档文件
    ├── README.md                # 项目说明
    ├── STARTUP_CHECKLIST.md     # 启动清单
    ├── DATABASE_SETUP_GUIDE.md  # 数据库配置指南
    ├── CREATE_ENV_INSTRUCTIONS.md # 环境变量配置
    └── ...
```

### 关键文件说明

| 文件 | 说明 |
|------|------|
| `rag/ingestion.py` | 数据摄取入口，将文档嵌入到数据库 |
| `rag/naive_rag.py` | 简单 RAG：检索 + 生成 |
| `rag/agentic_rag.py` | 智能 RAG：文档评分 + 查询重写 |
| `langgraph.json` | LangGraph 配置，定义可用的 RAG 模式 |
| `.env` | 环境变量（API 密钥、数据库连接） |

---

## ⚙️ 配置说明

### 环境变量详解

| 变量名 | 必需 | 说明 | 获取地址 |
|--------|------|------|----------|
| `DEEPSEEK_API_KEY` | ✅ | DeepSeek 聊天模型 API 密钥 | https://platform.deepseek.com/api_keys |
| `DEEPSEEK_BASE_URL` | ✅ | DeepSeek API 基础 URL | 固定：`https://api.deepseek.com/v1` |
| `NVIDIA_API_KEY` | ✅ | NVIDIA 嵌入模型 API 密钥 | https://build.nvidia.com/explore/discover |
| `DATABASE_URL` | ✅ | PostgreSQL 连接字符串 | 数据库提供商提供 |
| `LANGCHAIN_TRACING_V2` | ❌ | 启用 LangSmith 追踪 | 可选 |
| `LANGCHAIN_API_KEY` | ❌ | LangSmith API 密钥 | https://smith.langchain.com |

### LangGraph 配置

`langgraph.json` 定义了可用的 RAG 模式：

```json
{
  "dependencies": ["."],
  "graphs": {
    "naive_rag": "./rag/naive_rag.py:graph",
    "agentic_rag": "./rag/agentic_rag.py:graph",
    "agentic_rag_us_stock": "./rag/agentic_rag_us_stock.py:graph"
  },
  "env": ".env"
}
```

### 数据库配置

**连接字符串格式**：
```
postgresql+psycopg://用户名:密码@主机:端口/数据库名
```

**示例**：
- Supabase：`postgresql+psycopg://postgres.xxx:pass@aws-0-region.pooler.supabase.com:6543/postgres`
- 本地：`postgresql+psycopg://postgres:pass@localhost:5432/rag_db`

---

## 🎯 运行指南

### 第1步：数据摄取（Ingestion）

将文档嵌入到向量数据库：

```powershell
# 确保虚拟环境已激活
python rag/ingestion.py
```

**说明**：
- 默认从 Vercel AI SDK 文档网站下载内容
- 使用语义分块器分割文档
- 使用 NVIDIA NV-Embed-v2 生成嵌入向量
- 存储到 PostgreSQL 数据库

**预期输出**：
```
There are XX documents loaded
Indexing documents...
{'num_added': XX, 'num_updated': 0, 'num_skipped': 0, 'num_deleted': 0}
✅ 数据摄取完成
```

**时间**：首次运行约 5-15 分钟（取决于文档数量）

### 第2步：启动 RAG 服务

```powershell
# 安装 LangGraph CLI（如果未安装）
pip install -U "langgraph-cli[inmem]"

# 启动开发服务器
langgraph dev
```

**预期输出**：
```
Ready!
- API: http://127.0.0.1:2024
- Docs: http://127.0.0.1:2024/docs
- LangGraph Studio: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
```

### 第3步：测试 RAG 系统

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

#### 方法B：使用 PowerShell curl

```powershell
# PowerShell 中使用 Invoke-RestMethod
$body = @{
    assistant_id = "naive_rag"
    input = @{
        messages = @(
            @{
                role = "user"
                content = "What is Vercel AI SDK?"
            }
        )
    }
} | ConvertTo-Json -Depth 10

Invoke-RestMethod -Uri "http://127.0.0.1:2024/runs/stream" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

#### 方法C：使用 Python 测试脚本

创建 `test_rag.py`：

```python
import requests
import json

url = "http://127.0.0.1:2024/runs/stream"
payload = {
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

response = requests.post(url, json=payload)
print(response.json())
```

运行：
```powershell
python test_rag.py
```

### 可用的 RAG 模式

| 模式 | assistant_id | 说明 |
|------|--------------|------|
| 简单 RAG | `naive_rag` | 直接检索 + 生成 |
| 智能 RAG | `agentic_rag` | 文档评分 + 查询重写 |
| 美股 RAG | `agentic_rag_us_stock` | 针对美股查询优化 |

---

## 💻 开发指南

### 添加自定义文档

1. **准备文档**
   - 将文档放入 `documents/` 目录
   - 支持格式：`.md`, `.txt`, `.pdf` 等

2. **修改摄取脚本**
   
   创建 `rag/ingestion_custom.py` 或修改现有脚本：

   ```python
   from langchain_community.document_loaders import DirectoryLoader, TextLoader
   
   # 加载本地文档
   loader = DirectoryLoader(
       "./documents",
       glob="**/*.md",
       loader_cls=TextLoader
   )
   docs = loader.load()
   
   # 后续处理与 ingestion.py 相同
   ```

3. **运行摄取**
   ```powershell
   python rag/ingestion_custom.py
   ```

### 修改 RAG 模式

1. **编辑 RAG 文件**
   - 打开 `rag/naive_rag.py` 或 `rag/agentic_rag.py`
   - 修改检索参数、模型参数等

2. **调整检索数量**
   ```python
   vector_retriever = vector_store.as_retriever(
       search_kwargs={"k": 5}  # 改为 3, 7, 10 等
   )
   ```

3. **切换模型**
   ```python
   llm = ChatOpenAI(
       model="deepseek-chat",      # 标准模型
       # model="deepseek-reasoner", # 推理模型（更强）
       ...
   )
   ```

### 运行评估系统

```powershell
# 运行自动化评估
python scripts/auto_eval_system.py

# 结果保存在 evaluation_results/ 目录
```

### 调试技巧

1. **启用 LangSmith 追踪**
   - 在 `.env` 中添加：
     ```bash
     LANGCHAIN_TRACING_V2=true
     LANGCHAIN_API_KEY=your-key
     ```
   - 访问：https://smith.langchain.com 查看追踪

2. **查看日志**
   - LangGraph 服务器会输出详细日志
   - 检查终端输出中的错误信息

3. **测试单个组件**
   ```powershell
   # 测试 DeepSeek
   python test_deepseek.py
   
   # 测试 NVIDIA
   python test_nvidia_embeddings.py
   
   # 测试数据库
   python test_database.py
   ```

---

## ❓ 常见问题

### Q1: Python 命令找不到

**错误**：`'python' 不是内部或外部命令`

**解决**：
1. 确认 Python 已安装：访问 https://www.python.org/downloads/
2. 安装时勾选 "Add Python to PATH"
3. 重启 PowerShell/CMD
4. 或使用完整路径：`C:\Python310\python.exe`

### Q2: 虚拟环境激活失败

**错误**：`无法加载文件，因为在此系统上禁止运行脚本`

**解决**（PowerShell）：
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

然后重新激活：
```powershell
.\venv\Scripts\Activate.ps1
```

### Q3: pip 安装很慢或失败

**解决**：使用国内镜像源

```powershell
# 临时使用
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 永久配置
pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q4: 数据库连接失败

**错误**：`could not connect to server`

**检查清单**：
- [ ] DATABASE_URL 格式正确（包含 `+psycopg`）
- [ ] 数据库服务正在运行（本地）或网络可访问（云）
- [ ] 用户名和密码正确
- [ ] 防火墙允许连接

**测试连接**：
```powershell
python test_database.py
```

### Q5: API 密钥错误

**错误**：`Invalid API key` 或 `Authentication failed`

**解决**：
1. 检查 `.env` 文件是否存在且格式正确
2. 确认 API 密钥没有多余空格
3. 重新生成 API 密钥
4. 验证环境变量加载：
   ```powershell
   python -c "from dotenv import load_dotenv; import os; load_dotenv(); print(os.getenv('DEEPSEEK_API_KEY'))"
   ```

### Q6: 模块找不到

**错误**：`ModuleNotFoundError: No module named 'xxx'`

**解决**：
```powershell
# 确保虚拟环境已激活
# 重新安装依赖
pip install -r requirements.txt

# 如果缺少特定模块
pip install 模块名
```

### Q7: pgvector 扩展未安装

**错误**：`type "vector" does not exist`

**解决**：
1. 连接数据库（Supabase SQL Editor 或 pgAdmin）
2. 执行：
   ```sql
   CREATE EXTENSION IF NOT EXISTS vector;
   ```

### Q8: ingestion.py 运行很慢

**原因**：
- 首次运行需要下载文档
- 生成嵌入向量需要时间
- 网络速度影响

**建议**：
- 耐心等待（首次约 5-15 分钟）
- 检查网络连接
- 确认 API 配额充足

### Q9: 检索结果不准确

**可能原因**：
1. 入库和检索使用了不同的嵌入模型
2. 文档分块策略不当
3. 检索数量（k 值）设置不当

**解决**：
1. 确认所有文件使用相同的嵌入模型：
   ```powershell
   # 检查嵌入模型配置
   findstr /s /i "NVIDIAEmbeddings" rag\*.py
   ```
2. 调整检索参数
3. 重新运行 ingestion.py

### Q10: Windows 路径问题

**错误**：路径分隔符或编码问题

**解决**：
- 使用正斜杠 `/` 或双反斜杠 `\\`
- 避免路径中包含中文字符
- 使用相对路径而非绝对路径

---

## 🔑 API 密钥获取

### DeepSeek API Key

1. **访问**：https://platform.deepseek.com/api_keys
2. **注册/登录**账号
3. **创建 API Key**
4. **复制密钥**（格式：`sk-xxxxx`）
5. **添加到 `.env`**：
   ```bash
   DEEPSEEK_API_KEY=sk-你的密钥
   ```

### NVIDIA API Key

1. **访问**：https://build.nvidia.com/explore/discover
2. **注册/登录**账号（使用 GitHub 或邮箱）
3. **搜索模型**：`nv-embedqa-e5-v5` 或 `NV-Embed-v2`
4. **点击模型卡片** → "Get API Key"
5. **生成并复制密钥**（格式：`nvapi-xxxxx`）
6. **添加到 `.env`**：
   ```bash
   NVIDIA_API_KEY=nvapi-你的密钥
   ```

### LangSmith API Key（可选）

1. **访问**：https://smith.langchain.com
2. **注册/登录**账号
3. **Settings** → **API Keys**
4. **创建 API Key**
5. **添加到 `.env`**：
   ```bash
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_API_KEY=your-key
   ```

---

## 📚 相关文档

项目包含多个详细文档，建议按顺序阅读：

1. **CREATE_ENV_INSTRUCTIONS.md** - 环境变量配置详解
2. **DATABASE_SETUP_GUIDE.md** - 数据库配置完整指南
3. **STARTUP_CHECKLIST.md** - 启动检查清单
4. **QUICKSTART_DEEPSEEK.md** - DeepSeek 快速开始
5. **NVIDIA_SETUP.md** - NVIDIA 嵌入模型配置
6. **RAG_EVAL_PIPELINE.md** - RAG 评估系统说明
7. **HOW_TO_ADD_YOUR_DOCUMENTS.md** - 添加自定义文档指南

---

## ✅ Windows 复现检查清单

在开始开发前，确认以下项目：

### 环境准备
- [ ] Python 3.9+ 已安装并添加到 PATH
- [ ] 虚拟环境已创建并激活
- [ ] 所有依赖已安装（`pip install -r requirements.txt`）

### API 配置
- [ ] DeepSeek API Key 已获取并配置
- [ ] NVIDIA API Key 已获取并配置
- [ ] `.env` 文件已创建并配置正确

### 数据库配置
- [ ] 数据库已创建（Supabase/Neon/本地）
- [ ] pgvector 扩展已安装
- [ ] DATABASE_URL 已配置
- [ ] 数据库连接测试通过

### 功能测试
- [ ] `test_deepseek.py` 通过
- [ ] `test_nvidia_embeddings.py` 通过
- [ ] `test_database.py` 通过
- [ ] `rag/ingestion.py` 运行成功
- [ ] `langgraph dev` 启动成功
- [ ] RAG API 测试通过

---

## 🎯 快速启动命令总结

```powershell
# 1. 激活虚拟环境
.\venv\Scripts\Activate.ps1

# 2. 测试配置
python test_deepseek.py
python test_nvidia_embeddings.py
python test_database.py

# 3. 数据摄取（首次运行）
python rag/ingestion.py

# 4. 启动 RAG 服务
langgraph dev

# 5. 测试（在浏览器打开）
# http://127.0.0.1:2024/docs
```

---

## 📞 获取帮助

如果遇到问题：

1. **查看相关文档**：项目根目录下的 `.md` 文件
2. **检查日志**：终端输出的错误信息
3. **验证配置**：运行测试脚本确认各组件正常
4. **社区支持**：
   - LangChain 文档：https://python.langchain.com/
   - LangGraph 文档：https://langchain-ai.github.io/langgraph/

---

## 🎉 开始开发

完成以上步骤后，你已经成功在 Windows 上复现了项目！

**下一步**：
- 添加自己的文档数据
- 自定义 RAG 模式
- 优化检索策略
- 运行评估系统

**祝你开发顺利！** 🚀
