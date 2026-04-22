# 📁 方案2：本地文档（通用）- 文件位置指南

## 🎯 文档存放位置

### 主文件夹：`documents/`

**完整路径：**
```
/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/
```

**在项目中的相对路径：**
```
langchain-rag-cookbook/
├── documents/          ← 把你的 Markdown 文件放这里
│   ├── document1.md
│   ├── document2.md
│   └── subfolder/
│       └── document3.md
├── rag/
│   ├── ingestion_custom.py
│   └── agentic_rag_multi_collection.py
└── ...
```

---

## 📂 创建文件夹结构

### 方法1：在 Cursor 中创建

1. **左侧文件浏览器** → 找到 `langchain-rag-cookbook` 文件夹
2. **右键** → **New Folder**
3. **输入名称**：`documents`
4. **回车确认**

### 方法2：使用终端创建

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
mkdir -p documents
```

---

## 📄 支持的文件夹结构

### 结构1：扁平结构（最简单）

```
documents/
├── readme.md
├── guide.md
├── notes.md
└── tutorial.md
```

✅ **所有文件直接放在 `documents/` 根目录**

---

### 结构2：子文件夹（推荐）

```
documents/
├── tech/
│   ├── python-guide.md
│   ├── javascript-tips.md
│   └── database-design.md
├── notes/
│   ├── meeting-2024-01.md
│   └── ideas.md
└── docs/
    └── api-reference.md
```

✅ **脚本会自动递归查找所有子文件夹中的 `.md` 文件**

---

### 结构3：多层嵌套

```
documents/
├── 2024/
│   ├── Q1/
│   │   ├── january.md
│   │   └── february.md
│   └── Q2/
│       └── april.md
└── archive/
    └── 2023/
        └── old-docs.md
```

✅ **支持任意深度的文件夹嵌套**

---

## 🔧 配置说明

### 当前配置（`ingestion_custom.py`）

```python
# 第 16 行
DOCUMENTS_FOLDER = "documents"  # 默认路径

# 第 23 行
glob="**/*.md"  # 递归查找所有 .md 文件
```

### 如何修改路径？

如果你想用其他文件夹名称，修改 `rag/ingestion_custom.py` 第 16 行：

```python
# 选项1：使用绝对路径
DOCUMENTS_FOLDER = "/Users/phoebewong/Documents/my-docs"

# 选项2：使用相对路径（相对于项目根目录）
DOCUMENTS_FOLDER = "my-documents"

# 选项3：使用多个文件夹（需要修改代码）
DOCUMENTS_FOLDERS = ["documents", "notes", "archive"]
```

---

## 📋 文件命名要求

### ✅ 支持的文件格式

- **Markdown**: `.md`, `.markdown`
- **文本**: `.txt`（需要修改 loader）
- **PDF**: `.pdf`（需要修改 loader）
- **Word**: `.docx`（需要修改 loader）

### 📝 文件命名建议

```
✅ 推荐命名：
- my-document.md
- 2024-01-05-notes.md
- python-guide.md
- README.md

⚠️ 避免：
- 文件名包含特殊字符（除了 - 和 _）
- 中文文件名（可能编码问题）
- 过长的文件名
```

---

## 🚀 快速开始

### 第1步：创建文件夹

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
mkdir -p documents
```

### 第2步：放入你的 Markdown 文件

```bash
# 示例：创建测试文件
echo "# 测试文档

这是方案2的测试文档。

## 内容

- 项目介绍
- 使用方法
" > documents/test.md
```

### 第3步：运行摄取脚本

```bash
python3 rag/ingestion_custom.py
```

**预期输出：**
```
📂 从文件夹加载文档: documents
✅ 加载了 1 个文档
🔪 正在分割文档...
✅ 分割成 X 个块
📊 正在建立索引...
🎉 数据摄取完成！
```

---

## 📊 方案2 vs 方案3 的路径对比

| 方案 | 文档路径 | 集合名称 | 特点 |
|------|---------|---------|------|
| **方案2** | `documents/` | `my-documents` | 简单通用，无元数据 |
| **方案3** | `documents/public/`<br>`documents/research/` | `financial-kb` | 金融场景，有元数据 |

---

## 🎯 完整示例

### 创建示例文档结构

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook

# 创建文件夹
mkdir -p documents/tech
mkdir -p documents/notes

# 创建示例文档
cat > documents/tech/python-guide.md << 'EOF'
# Python 编程指南

## 基础语法

Python 是一种高级编程语言...

## 常用库

- NumPy: 数值计算
- Pandas: 数据分析
EOF

cat > documents/notes/meeting-2024-01.md << 'EOF'
# 2024年1月会议记录

## 议题

1. 项目进度
2. 技术选型
EOF
```

### 运行摄取

```bash
python3 rag/ingestion_custom.py
```

### 验证

```bash
# 检查文档是否被加载
python3 -c "
from pathlib import Path
docs = list(Path('documents').rglob('*.md'))
print(f'找到 {len(docs)} 个 Markdown 文件:')
for doc in docs:
    print(f'  - {doc}')
"
```

---

## ⚠️ 常见问题

### Q1: 找不到文档？

**检查：**
```bash
# 1. 确认文件夹存在
ls -la documents/

# 2. 确认有 .md 文件
find documents -name "*.md"

# 3. 检查路径是否正确
pwd  # 应该在 langchain-rag-cookbook 目录
```

### Q2: 想用其他文件夹？

**修改 `rag/ingestion_custom.py` 第 16 行：**
```python
DOCUMENTS_FOLDER = "your-folder-name"
```

### Q3: 想加载其他格式文件？

**修改 `rag/ingestion_custom.py` 第 23 行：**
```python
# PDF
from langchain_community.document_loaders import PyPDFLoader
loader = DirectoryLoader(
    DOCUMENTS_FOLDER,
    glob="**/*.pdf",
    loader_cls=PyPDFLoader
)

# Word
from langchain_community.document_loaders import Docx2txtLoader
loader = DirectoryLoader(
    DOCUMENTS_FOLDER,
    glob="**/*.docx",
    loader_cls=Docx2txtLoader
)
```

---

## 📝 总结

### 方案2的文件位置：

```
✅ 主文件夹：documents/
✅ 完整路径：/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/
✅ 支持子文件夹：可以任意嵌套
✅ 文件格式：.md（默认）
✅ 自动递归：会查找所有子文件夹中的文件
```

### 快速检查清单：

- [ ] `documents/` 文件夹已创建
- [ ] 至少有一个 `.md` 文件在里面
- [ ] 文件路径正确（相对于项目根目录）
- [ ] 运行 `python3 rag/ingestion_custom.py` 测试

现在就可以开始把你的 Markdown 文件放到 `documents/` 文件夹中了！🚀

