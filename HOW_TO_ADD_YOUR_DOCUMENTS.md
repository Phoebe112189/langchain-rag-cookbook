# 📚 如何添加自己的文档到 RAG 系统

## 🎯 概述

默认的 `ingestion.py` 从 Vercel AI SDK 网站抓取文档。如果你想使用自己的文档，有以下几种方法：

## 📁 方法1：使用文件夹（推荐 - 最简单）

### 步骤

**1. 创建文档文件夹**

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
mkdir documents
```

**2. 把你的 Markdown 文件放进去**

```bash
documents/
├── document1.md
├── document2.md
└── subfolder/
    └── document3.md
```

**3. 运行自定义摄取脚本**

```bash
python3 rag/ingestion_custom.py
```

---

## 📄 方法2：单个文件

如果只有一个文件，修改 `rag/ingestion_custom.py`：

```python
# 找到这一行（大约第 18 行）
loader = DirectoryLoader(...)

# 替换为：
from langchain_community.document_loaders import UnstructuredMarkdownLoader
loader = UnstructuredMarkdownLoader("path/to/your/document.md")
```

---

## 🔧 方法3：修改现有的 ingestion.py

如果想完全替换，创建新的 `rag/ingestion_my_docs.py`：

```python
import os
from pathlib import Path

from langchain.indexes import SQLRecordManager, index
from langchain_community.document_loaders import DirectoryLoader
from langchain_community.vectorstores import PGVector
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings
from rich import print

# === 1. 配置文档路径 ===
DOCUMENTS_PATH = "documents"  # 你的文档文件夹

# === 2. 加载文档 ===
from langchain_community.document_loaders import (
    UnstructuredMarkdownLoader,
    TextLoader,
)

# 支持多种文件类型
loader = DirectoryLoader(
    DOCUMENTS_PATH,
    glob="**/*.md",  # 或 "**/*.txt", "**/*.pdf"
    loader_cls=UnstructuredMarkdownLoader,
    show_progress=True,
    use_multithreading=True
)

docs = loader.load()
print(f"✅ 加载了 {len(docs)} 个文档")

# === 3. 配置嵌入模型（与检索必须一致！）===
embeddings = NVIDIAEmbeddings(
    model="nvidia/nv-embedqa-e5-v5",
    api_key=os.getenv("NVIDIA_API_KEY"),
    truncate="END"
)

# === 4. 文档分块 ===
# 选项A：固定大小分块（更快）
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    add_start_index=True,
)

# 选项B：语义分块（更智能，但更慢）
# from langchain_experimental.text_splitter import SemanticChunker
# text_splitter = SemanticChunker(
#     embeddings=embeddings,
#     breakpoint_threshold_type="gradient",
# )

chunks = text_splitter.split_documents(docs)
print(f"✅ 分割成 {len(chunks)} 个块")

# === 5. 配置数据库 ===
COLLECTION_NAME = "my-custom-docs"  # 自定义集合名称
DATABASE_URL = os.getenv("DATABASE_URL")

vector_store = PGVector.from_documents(
    documents=[],
    embedding=embeddings,
    connection_string=DATABASE_URL,
    collection_name=COLLECTION_NAME,
    create_extension=True,
    use_jsonb=True,
)

# === 6. 建立索引 ===
namespace = f"pgvector/{COLLECTION_NAME}"
record_manager = SQLRecordManager(namespace=namespace, db_url=DATABASE_URL)
record_manager.create_schema()

result = index(
    docs_source=chunks,
    record_manager=record_manager,
    vector_store=vector_store,
    cleanup="incremental",
    source_id_key="source",
    key_encoder="sha512",
)

print(f"\n🎉 完成！")
print(f"新增: {result['num_added']}, 更新: {result['num_updated']}")
```

---

## 📋 支持的文件格式

### Markdown (.md)

```python
from langchain_community.document_loaders import UnstructuredMarkdownLoader
loader = UnstructuredMarkdownLoader("document.md")
```

### PDF (.pdf)

```python
from langchain_community.document_loaders import PyPDFLoader
loader = PyPDFLoader("document.pdf")
```

### Word (.docx)

```python
from langchain_community.document_loaders import Docx2txtLoader
loader = Docx2txtLoader("document.docx")
```

### 文本文件 (.txt)

```python
from langchain_community.document_loaders import TextLoader
loader = TextLoader("document.txt")
```

### CSV

```python
from langchain_community.document_loaders import CSVLoader
loader = CSVLoader("data.csv")
```

### 多种格式混合

```python
from langchain_community.document_loaders import DirectoryLoader

# Markdown
md_loader = DirectoryLoader("docs/", glob="**/*.md", 
                           loader_cls=UnstructuredMarkdownLoader)

# PDF
pdf_loader = DirectoryLoader("docs/", glob="**/*.pdf", 
                            loader_cls=PyPDFLoader)

docs = md_loader.load() + pdf_loader.load()
```

---

## ⚙️ 更新 RAG 配置使用新集合

修改 `rag/agentic_rag.py` 和 `rag/naive_rag.py` 中的集合名称：

```python
# 找到这一行
COLLECTION_NAME = "ai-sdk-docs"

# 改为你的集合名称
COLLECTION_NAME = "my-custom-docs"  # 与 ingestion 中的名称一致！
```

**⚠️ 重要：** 集合名称必须与摄取时使用的名称完全一致！

---

## 🎨 完整示例：加载本地 Markdown 文档

### 1. 准备文档

```bash
# 创建文档文件夹
mkdir -p documents/tech
mkdir -p documents/notes

# 添加你的文档
# documents/
# ├── readme.md
# ├── tech/
# │   ├── python-guide.md
# │   └── javascript-tips.md
# └── notes/
#     └── meeting-notes.md
```

### 2. 创建摄取脚本

创建 `rag/ingest_my_markdown.py`：

```python
import os
from langchain.indexes import SQLRecordManager, index
from langchain_community.document_loaders import DirectoryLoader
from langchain_community.vectorstores import PGVector
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings

# 文档路径
DOCS_PATH = "documents"

# 加载所有 Markdown
from langchain_community.document_loaders import UnstructuredMarkdownLoader
loader = DirectoryLoader(
    DOCS_PATH,
    glob="**/*.md",
    loader_cls=UnstructuredMarkdownLoader,
    show_progress=True
)

docs = loader.load()
print(f"📚 加载了 {len(docs)} 个 Markdown 文档")

# 嵌入模型（必须与检索一致！）
embeddings = NVIDIAEmbeddings(
    model="nvidia/nv-embedqa-e5-v5",
    api_key=os.getenv("NVIDIA_API_KEY"),
    truncate="END"
)

# 分块
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
chunks = splitter.split_documents(docs)
print(f"📄 分割成 {len(chunks)} 个块")

# 向量数据库
COLLECTION = "my-markdown-docs"
vector_store = PGVector.from_documents(
    documents=[],
    embedding=embeddings,
    connection_string=os.getenv("DATABASE_URL"),
    collection_name=COLLECTION,
    use_jsonb=True,
)

# 建立索引
record_manager = SQLRecordManager(
    f"pgvector/{COLLECTION}",
    db_url=os.getenv("DATABASE_URL")
)
record_manager.create_schema()

result = index(
    chunks,
    record_manager,
    vector_store,
    cleanup="incremental"
)

print(f"✅ 完成！新增: {result['num_added']}")
```

### 3. 运行摄取

```bash
python3 rag/ingest_my_markdown.py
```

### 4. 更新 RAG 配置

在 `rag/agentic_rag.py` 和 `rag/naive_rag.py` 中：

```python
COLLECTION_NAME = "my-markdown-docs"  # 改成你的集合名
```

### 5. 启动服务

```bash
langgraph dev
```

---

## 🔄 更新文档

当你修改或添加新文档后：

```bash
# 重新运行摄取
python3 rag/ingest_my_markdown.py
```

索引 API 会智能处理：
- ✅ 新文档会被添加
- 🔄 修改的文档会被更新
- 🗑️ 删除的文档会被清理

---

## 📊 多个文档集合

你可以为不同类型的文档创建不同的集合：

```python
# 技术文档
COLLECTION_NAME = "tech-docs"

# 会议笔记
COLLECTION_NAME = "meeting-notes"

# 客户资料
COLLECTION_NAME = "customer-data"
```

然后在 RAG 查询时选择使用哪个集合。

---

## 💡 最佳实践

### 1. 文档组织

```
documents/
├── product/          # 产品文档
├── support/          # 支持文档
├── internal/         # 内部文档
└── archived/         # 归档文档
```

### 2. 元数据

为文档添加元数据：

```python
for doc in docs:
    doc.metadata["category"] = "product"
    doc.metadata["last_updated"] = "2024-01-05"
```

### 3. 过滤检索

在检索时使用元数据过滤：

```python
retriever = vector_store.as_retriever(
    search_kwargs={
        "k": 5,
        "filter": {"category": "product"}
    }
)
```

---

## 🐛 常见问题

### Q: 找不到文档？
**A:** 确保文档路径正确：
```python
import os
print(os.path.abspath("documents"))  # 查看绝对路径
```

### Q: 加载失败？
**A:** 安装必要的依赖：
```bash
pip install unstructured  # Markdown
pip install pypdf         # PDF
pip install docx2txt      # Word
```

### Q: 中文分词不准确？
**A:** 使用更小的 chunk_size：
```python
chunk_size=500  # 对中文更友好
```

### Q: 如何查看已有的集合？
**A:** 连接数据库查询：
```sql
SELECT * FROM langchain_pg_collection;
```

---

## 📚 相关资源

- LangChain 文档加载器：https://python.langchain.com/docs/modules/data_connection/document_loaders/
- 文本分块策略：https://python.langchain.com/docs/modules/data_connection/document_transformers/
- 向量存储：https://python.langchain.com/docs/modules/data_connection/vectorstores/

