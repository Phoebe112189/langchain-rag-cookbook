# Project Snapshot: 美股投研 Agentic RAG 系统

本文件记录了项目的当前开发状态、技术架构及环境配置，旨在帮助开发者快速理解系统并进行后续维护或迁移。

---

## 1. 开发进度与功能快照 (Progress Snapshot)

### 核心工作流
系统已实现从原始数据到增强检索的闭环链路：
1. **数据处理**：原始 PDF ➔ 使用 MinerU 转换为 Markdown。
2. **元数据提取**：基于 Gemini/DeepSeek 手动或自动标注关键实体与逻辑关系。
3. **闭环同步 (v4.0)**：`scripts/sync_manual_metadata.py` 监控根目录，执行“识别 ➔ 模糊匹配 ➔ 增量同步 ➔ MD5 哈希去重 ➔ 原子化归档”流程。
4. **增强检索 (RAG)**：`rag/agentic_rag_us_stock.py` 实现知识感知检索，输出带有“基于结构化元数据”标识的投研回答。

### 已实现特性
*   **关系感知检索 (Relation-Aware)**：自动识别 Query 实体，对包含 `Financial_Forecast` 等关键关系的切片执行多路召回及重排加权（1.5x - 2.0x）。
*   **知识感知 Prompt**：生成逻辑优先引用 `cmetadata` 中的结构化事实，确保财务数字的精准度。
*   **防退化回归测试**：`scripts/run_regression_test.py` 通过关键词命中、内部日志捕获和强制标签断言，确保系统升级不产生退化。
*   **智能文件监控**：`scripts/smart_file_generator.py` 支持 macOS 闲置模式检测，自动为新研报生成占位 JSON。

---

## 2. 架构与环境配置 (Architecture & Setup)

### 代码组织
*   `rag/`：存储核心 Agent 逻辑、LangGraph 流程图定义及工具函数。
*   `scripts/`：包含所有自动化工具（同步、测试、监控、爬虫）。
*   `documents/`：数据存储层，包含 Markdown 原文、待处理 JSON 及已归档元数据 (`processed_metadata/`)。
*   `config/`：存储 `master_entities.json` 等静态配置。

### 依赖项清单 (requirements.txt 内容预设)
```text
langchain
langgraph
langchain-openai
langchain-nvidia-ai-endpoints
langchain-postgres
psycopg2-binary
python-dotenv
rich
watchdog
pyobjc-framework-Quartz  # 仅限 macOS
difflib
```

### 环境变量 (.env)
| 变量名 | 说明 | 获取方式 |
| :--- | :--- | :--- |
| `DATABASE_URL` | PostgreSQL 连接字符串 | Supabase 或本地 Postgres 实例 |
| `DEEPSEEK_API_KEY` | 主要 LLM 密钥 | DeepSeek 开放平台 |
| `NVIDIA_API_KEY` | Embedding 向量模型密钥 | NVIDIA AI Enterprise / NGC |
| `DATABASE_PATH` | (可选) 本地向量库路径 | - |

---

## 3. 数据库与数据层 (Data & Database)

### Supabase / PGVector 配置
系统使用 `PGVector` 存储文档切片及元数据。主要字段如下：
*   **表名**：`langchain_pg_embedding`
*   **cmetadata (JSONB)**：
    *   `entities`：包含 `[{"name": "NVIDIA", "type": "Company"}]` 等。
    *   `relations`：核心逻辑链，如 `[{"source": "NVIDIA", "type": "Financial_Forecast", "properties": {"value": "$212,782M"}}]`。
    *   `source`：原始文档路径（用于同步匹配）。

### 数据资产管理
*   **processed_metadata/**：该目录存放所有已通过 `sync_manual_metadata.py` 同步到数据库的 JSON 事实。
*   **逻辑召回**：通过 SQL 的 `jsonb_array_elements` 实现对特定实体和关系的精准检索。

---

## 4. Windows 迁移注意事项 (Windows Migration Guide)

### 活跃检测差异
*   `scripts/smart_file_generator.py` 使用了 macOS 特有的 `Quartz` 库。
*   **迁移建议**：在 Windows 上需使用 `win32gui` 获取闲置时间，或者简单修改脚本，将 `get_idle_time()` 返回值设为 `None`，触发脚本自动切换到“轮询模式”。

### 路径处理
*   **斜杠兼容**：脚本已部分使用 `os.path.join` 和 `Pathlib`。在 Windows 运行前，请确保 `DOCUMENTS_ROOT` 等常量采用 `Path(__file__)` 动态构建。

### 数据库连接
*   **SSL 证书**：在 Windows 连接 Supabase 时，如果遇到权限错误，可能需要在 `DATABASE_URL` 后面添加 `?sslmode=verify-full&sslrootcert=...` 参数。
*   **依赖安装**：Windows 用户应安装 `pip install psycopg2` (可能需要 VC++ 编译环境) 或 `psycopg2-binary`。

---
*Snapshot Date: 2026-01-12*
*System Version: v3.9 (RAG) | v4.0 (Sync)*
