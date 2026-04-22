# 部署与运维手册 — 美股投研 Agentic RAG 系统

> 版本: v5.0 + Streaming Pipeline V3
> 最后更新: 2026-03-15

---

## 目录

1. [系统架构总览](#1-系统架构总览)
2. [环境准备](#2-环境准备)
3. [数据库配置](#3-数据库配置)
4. [部署步骤](#4-部署步骤)
5. [数据摄取管道](#5-数据摄取管道)
6. [Streaming Pipeline V3 运维](#6-streaming-pipeline-v3-运维)
7. [服务启动与验证](#7-服务启动与验证)
8. [监控与可观测性](#8-监控与可观测性)
9. [常见故障与排查](#9-常见故障与排查)
10. [运维操作手册](#10-运维操作手册)
11. [Feature Flag 管理](#11-feature-flag-管理)
12. [关键文件速查表](#12-关键文件速查表)

---

## 1. 系统架构总览

```
                          ┌─────────────────┐
                          │   Streamlit UI   │  (app.py, port 8501)
                          │  美股投研智能助理  │
                          └────────┬────────┘
                                   │
                          ┌────────▼────────┐
                          │  LangGraph Server │  (langgraph dev, port 2024)
                          │  langgraph.json   │
                          └────────┬────────┘
                                   │
                    ┌──────────────┼──────────────┐
                    │              │              │
             ┌──────▼──────┐ ┌────▼────┐ ┌───────▼───────┐
             │ agentic_rag  │ │naive_rag│ │ Intent Engine │
             │  _us_stock   │ │(baseline)│ │ + Query Router│
             └──────┬──────┘ └─────────┘ └───────┬───────┘
                    │                             │
         ┌──────────┼──────────┐                  │
         │          │          │           ┌──────▼──────┐
    ┌────▼────┐ ┌───▼───┐ ┌───▼───┐      │Answer Graders│
    │GlobalRet│ │Hybrid │ │ Graph │      │(3x parallel) │
    │ riever  │ │Ret V3 │ │Feature│      └──────────────┘
    └────┬────┘ └───┬───┘ │Inject │
         │          │     └───┬───┘
    ┌────▼────┐ ┌───▼───┐ ┌──▼──┐
    │Neo4j    │ │PGVector│ │Neo4j│
    │Clusters │ │+BM25   │ │Graph│
    └─────────┘ │+FTS5   │ └─────┘
                └────────┘

数据摄取管道 (Streaming Pipeline V3):
  FileScanner →Q1→ Metadata →Q2→ Chunking →Q3→ Embedding →Q4→ Store →Q5→ GraphSync
  (有界队列连接, asyncio 编排, 背压+断点续传)
```

### 核心服务依赖

| 服务 | 端口 | 用途 | 必需 |
|------|------|------|------|
| PostgreSQL + pgvector | 5432 | 向量存储 + BM25 | 是 |
| Neo4j | 7687 | 知识图谱 | 推荐 |
| LangGraph Server | 2024 | RAG API 服务 | 是 |
| Streamlit | 8501 | 用户界面 | 可选 |
| DeepSeek API | 远程 | LLM 推理 | 是 |
| NVIDIA API | 远程 | 文本嵌入 | 是 |

---

## 2. 环境准备

### 2.1 Python 环境

```bash
# 要求 Python 3.11+
python3 --version

# 创建虚拟环境
python3 -m venv .venv
source .venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 2.2 环境变量配置

```bash
cp .env.template .env
# 编辑 .env 填入实际值
```

**必须配置的变量:**

```env
# ── API Keys ──
DEEPSEEK_API_KEY=sk-xxx
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
DEEPSEEK_MODEL=deepseek-chat

NVIDIA_API_KEY=nvapi-xxx
NVIDIA_MODEL=nvidia/nv-embedqa-e5-v5

# ── 数据库 ──
DATABASE_URL=postgresql+psycopg://user:password@host:port/dbname

# ── Neo4j (推荐) ──
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=your-password

# ── Provider 开关 ──
EMBEDDING_PROVIDER=nvidia
RERANK_PROVIDER=flashrank
LLM_PROVIDER=deepseek
```


### 2.3 预检脚本

```bash
# 一键环境诊断 (检查两个 venv 的依赖差异)
./scripts/env_doctor.sh

# 逐项验证
python3 test_database.py          # PostgreSQL + pgvector
python3 test_nvidia_embeddings.py # NVIDIA Embedding API
python3 check_env.py              # 环境变量完整性
```

---

## 3. 数据库配置

### 3.1 PostgreSQL + pgvector

**推荐方案:** Supabase (免费 500MB, 自带 pgvector)

```sql
-- 连接后执行 (如果 pgvector 未安装)
CREATE EXTENSION IF NOT EXISTS vector;

-- 验证
SELECT * FROM pg_extension WHERE extname = 'vector';
```

**连接字符串格式:**
```
postgresql+psycopg://用户名:密码@主机:端口/数据库名
```

> 注意: 必须使用 `+psycopg` 驱动, 不要用 `+psycopg2`

**自动创建的表:**

| 表名 | 用途 |
|------|------|
| `langchain_pg_embedding` | 向量嵌入 + JSONB 元数据 |
| `langchain_pg_collection` | 集合管理 |
| `upsertion_record` | SQLRecordManager 去重 |

### 3.2 Neo4j

```bash
# Docker 启动 (推荐)
docker run -d \
  --name neo4j \
  -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/your-password \
  -e NEO4J_PLUGINS='["graph-data-science"]' \
  neo4j:5

# 初始化约束和索引
python3 scripts/init_neo4j.py
```

**核心节点类型:** Entity, TopicCluster, HyperEdge, Evidence
**核心关系:** STOCK_RATING, TARGET_PRICE_FORECAST, DEMAND_DRIVER, SUPPLY_CHAIN, COMPETES_WITH 等 20+ 种

---

## 4. 部署步骤

### 4.1 首次部署

```bash
# 1. 克隆代码 & 安装依赖
git clone <repo-url> && cd langchain-rag-cookbook
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2. 配置环境
cp .env.template .env
# 编辑 .env

# 3. 验证连接
python3 test_database.py
python3 test_nvidia_embeddings.py

# 4. 初始化 Neo4j (可选)
python3 scripts/init_neo4j.py

# 5. 数据摄取 (见第 5 节)
python3 scripts/run_streaming_ingestion.py --source documents/public documents/research

# 6. 启动服务
langgraph dev
```

### 4.2 更新部署

```bash
git pull origin main
pip install -r requirements.txt
# 重启 langgraph dev
```

---

## 5. 数据摄取管道

### 5.1 传统串行管道 (V1/V2)

```bash
# V1: SemanticChunker
python3 -c "import rag.ingestion_financial"

# V2: Header-aware + Parent/Child/Summary
CHUNKING_PIPELINE_V2=true python3 -c "import rag.ingestion_financial"
```

适用于小批量 (<50 文件) 一次性导入。

### 5.2 Streaming Pipeline V3 (推荐)

```bash
# 基本用法
python3 scripts/run_streaming_ingestion.py \
  --source documents/public documents/research

# 仅扫描不处理
python3 scripts/run_streaming_ingestion.py \
  --source documents/public --dry-run

# 无 LLM summary + 无 Neo4j
python3 scripts/run_streaming_ingestion.py \
  --source documents/public --no-summary --no-graph

# 断点续传 (自动, 基于 .pipeline_checkpoint.db)
python3 scripts/run_streaming_ingestion.py \
  --source documents/public --resume

# 调试模式
python3 scripts/run_streaming_ingestion.py \
  --source documents/test --log-level DEBUG
```

**输出示例:**
```
============================================================
  Streaming Ingestion Pipeline V3
============================================================
  Sources:   documents/public, documents/research
  Pattern:   **/*.md
  Summary:   ON
  VectorDB:  ON
  Neo4j:     ON
  Workers:   process=2, thread=4
  LLM sem:   5
  Embed sem: 3
  Max RSS:   4096MB
============================================================

============================================================
  Pipeline Complete!
============================================================
  files_scanned: 120
  files_skipped: 0
  docs_enriched: 120
  chunks_produced: 2400
  chunks_embedded: 2400
  chunks_stored: 2400
  entities_synced: 850
  dead_letters: 0
  elapsed_s: 180.5
============================================================
```

---

## 6. Streaming Pipeline V3 运维

### 6.1 架构原理

```
FileScanner →Q1(50)→ Metadata →Q2(100)→ Chunking →Q3(200)→ Embedding →Q4(100)→ Store →Q5(50)→ GraphSync
     ↑                                                                                          ↕
  backpressure                                                                         CheckpointStore
  (psutil RSS)                                                                         (SQLite WAL)
```

- **有界队列**: 每个 Q 有 maxsize, 满了自动暂停上游 (天然背压)
- **SENTINEL 级联**: 扫描完毕后 SENTINEL 沿管道传播, 各阶段依次优雅退出
- **Dead Letter Queue**: 重试 3 次仍失败的项进入 DLQ, 保存到 `.pipeline_dead_letters.json`

### 6.2 资源治理参数

| 参数 | 默认值 | 环境变量 | 调优建议 |
|------|--------|---------|---------|
| CPU 进程池 | 2 workers | `PIPELINE_PROCESS_WORKERS` | macOS 建议 2, Linux 可增到 4 |
| I/O 线程池 | 4 workers | `PIPELINE_THREAD_WORKERS` | 根据 API 延迟调整 |
| LLM 并发 | 5 | `PIPELINE_LLM_CONCURRENCY` | DeepSeek 限流时降到 3 |
| Embedding 并发 | 3 | `PIPELINE_EMBED_CONCURRENCY` | NVIDIA API 限流时降到 2 |
| RSS 上限 | 4096 MB | `PIPELINE_MAX_RSS_MB` | 8GB 机器设为 3000 |
| 内存检测间隔 | 5s | `PIPELINE_MEMORY_CHECK_INTERVAL` | 默认即可 |
| 批次超时 | 2s | `PIPELINE_BATCH_TIMEOUT` | 网络慢时增到 5 |

### 6.3 队列容量调优

| 队列 | 默认值 | 环境变量 | 说明 |
|------|--------|---------|------|
| Q1 (file→metadata) | 50 | `PIPELINE_Q_FILE_SCAN` | 越大 = 越多文件预加载 |
| Q2 (metadata→chunk) | 100 | `PIPELINE_Q_METADATA` | chunking 最慢, Q2 适当大 |
| Q3 (chunk→embed) | 200 | `PIPELINE_Q_CHUNKING` | 1 doc 产多个 chunk, 需要更大 |
| Q4 (embed→store) | 100 | `PIPELINE_Q_EMBEDDING` | 写库速度一般够快 |
| Q5 (store→graph) | 50 | `PIPELINE_Q_STORE` | graph 可选, 较小即可 |

**实体抽取（用于 Neo4j 同步）**
```env
PIPELINE_ENTITY_EXTRACT=true
PIPELINE_ENTITY_EXTRACT_MAX_CHARS=8000
```
启用后会在 Metadata 阶段对文件路径 + 文本前 N 字符做轻量实体抽取，并写入 `metadata["entities"]`，供图谱同步使用。

### 6.4 断点续传

管道中断后, 重新运行同一命令即可自动续传:

```bash
# 第一次运行 — 处理到第 60 个文件时 Ctrl+C
python3 scripts/run_streaming_ingestion.py --source documents/

# 第二次运行 — 自动跳过已完成的文件, 从中断处继续
python3 scripts/run_streaming_ingestion.py --source documents/
```

**Checkpoint 数据库:** `.pipeline_checkpoint.db` (SQLite, WAL 模式)

```bash
# 查看 checkpoint 状态
sqlite3 .pipeline_checkpoint.db "SELECT stage, status, COUNT(*) FROM checkpoints GROUP BY stage, status;"

# 清除 checkpoint (强制重新处理)
rm .pipeline_checkpoint.db
```

### 6.5 Dead Letter 处理

失败 3 次的文件保存在 `.pipeline_dead_letters.json`:

```bash
# 查看失败项
cat .pipeline_dead_letters.json | python3 -m json.tool

# 常见失败原因:
# - NVIDIA API 超时 → 调低 PIPELINE_EMBED_CONCURRENCY
# - DeepSeek 限流 → 调低 PIPELINE_LLM_CONCURRENCY
# - 文件编码错误 → 检查文件是否为 UTF-8
```

---

## 7. 服务启动与验证

### 7.1 启动 LangGraph Server

```bash
langgraph dev
```

**正常输出:**
```
Starting LangGraph API server...
Ready!
- API: http://127.0.0.1:2024
- Docs: http://127.0.0.1:2024/docs
- LangGraph Studio: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
```

### 7.2 启动 Streamlit UI (可选)

```bash
streamlit run app.py
# 访问 http://localhost:8501
```

### 7.3 验证查询

```bash
# 快速 curl 测试
curl -s http://127.0.0.1:2024/runs/stream \
  -H "Content-Type: application/json" \
  -d '{
    "assistant_id": "agentic_rag_us_stock",
    "input": {"messages": [{"role": "user", "content": "NVDA 2025年Q3收入情况如何?"}]}
  }'

# 或使用测试脚本
python3 scripts/test_high_difficulty_queries.py
```

### 7.4 快速健康检查一条龙

```bash
./scripts/start_langgraph_and_test.sh
```

---

## 8. 监控与可观测性

### 8.1 遥测日志

```
config/rag_telemetry.jsonl
```

每次查询记录一行 JSON:
```json
{
  "timestamp": "2026-03-15T10:30:00Z",
  "query": "NVDA收入预测",
  "route": "local",
  "vector_ms": 120,
  "fts5_ms": 45,
  "graph_hop_ms": 80,
  "rerank_ms": 50,
  "total_retrieval_ms": 295,
  "grader_scores": {"relevance": 0.85, "faithfulness": 0.92, "completeness": 0.78}
}
```

### 8.2 Streaming Pipeline V3 监控

管道运行时日志输出:

```
10:30:01 [file_scan] scanning 2 directories
10:30:01 [ResourceGovernor] started: process_pool=2, thread_pool=4, llm_sem=5, embed_sem=3, max_rss=4096MB
10:30:05 [file_scan] done: scanned=120, skipped=0
10:30:15 [metadata] stage finished
10:31:20 [chunking] stage finished
10:32:45 [embedding] stage finished
10:33:00 [store] stage finished
10:33:05 [graph_sync] stage finished
10:33:05 Pipeline completed: {'files_scanned': 120, 'chunks_produced': 2400, ...}
```

**内存压力告警:**
```
WARNING Memory pressure: 4200MB > 4096MB limit, pausing producers (pause #1)
INFO    Memory recovered: 3800MB < 4096MB limit, resuming
```

### 8.3 定期评估

```bash
# 轻量评估 (无 LLM 调用, 检查路由/图谱/数据质量)
python3 scripts/eval_agent.py --mode lite

# 完整评估 (含 RAGAS 指标)
python3 scripts/eval_agent.py --mode full --graph on
```

---

## 9. 常见故障与排查

### 9.1 数据库相关

| 现象 | 原因 | 解决 |
|------|------|------|
| `connection refused` | PostgreSQL 未启动或 URL 错误 | 检查 `DATABASE_URL`, 确认 `+psycopg` 驱动 |
| `extension "vector" does not exist` | pgvector 未安装 | `CREATE EXTENSION IF NOT EXISTS vector;` |
| `could not translate host name` | DNS 无法解析 | 检查网络, 使用 IP 替代域名 |
| `too many clients` | 连接池耗尽 | 检查是否有僵尸进程, 重启服务 |

### 9.2 API 相关

| 现象 | 原因 | 解决 |
|------|------|------|
| `NVIDIA_API_KEY not set` | 环境变量缺失 | 检查 `.env` 文件 |
| `429 Too Many Requests` | API 限流 | 降低 `PIPELINE_EMBED_CONCURRENCY` / `PIPELINE_LLM_CONCURRENCY` |
| `DeepSeek timeout` | 网络或服务端延迟 | 增加 `EMBEDDING_RETRY_BASE_DELAY`, 检查网络 |
| `FlashRank 'index' field error` | Reranker 版本不兼容 | 确认 `FlashRank==0.2.10` |

### 9.3 Graph 相关

| 现象 | 原因 | 解决 |
|------|------|------|
| `Graph=0 in hybrid retriever` | Neo4j 关系类型不匹配 | 参考 `Metadata_Graph_Handoff_20260308.md` |
| `Neo4j connection refused` | Neo4j 未启动 | `docker start neo4j` |
| `ConstraintValidationFailed` | 重复 Entity 插入 | MERGE 替代 CREATE (已默认) |

### 9.4 Pipeline V3 相关

| 现象 | 原因 | 解决 |
|------|------|------|
| `Memory pressure, pausing` | RSS 超过限制 | 增大 `PIPELINE_MAX_RSS_MB` 或减小队列容量 |
| 大量 dead letters | API 持续超时 | 检查网络, 降低并发度, 查看 `.pipeline_dead_letters.json` |
| 管道卡住不退出 | SENTINEL 未传播 | 检查日志中是否有 stage 异常, 重启管道 |
| `CheckpointStore locked` | 上次异常退出残留锁 | `rm .pipeline_checkpoint.db-wal .pipeline_checkpoint.db-shm` |

---

## 10. 运维操作手册

### 10.1 日常操作

```bash
# 查看服务状态
curl -s http://127.0.0.1:2024/ok

# 查看已注册的 graph
curl -s http://127.0.0.1:2024/assistants | python3 -m json.tool

# 增量导入新文档
python3 scripts/run_streaming_ingestion.py --source documents/new_batch/

# 运行质量检查
python3 scripts/rag_quality_check.py
```

### 10.2 数据库维护

```bash
# 查看 embedding 数量
python3 -c "
from sqlalchemy import create_engine, text
import os
e = create_engine(os.getenv('DATABASE_URL'))
with e.connect() as c:
    n = c.execute(text('SELECT COUNT(*) FROM langchain_pg_embedding')).scalar()
    print(f'Embeddings: {n}')
"

# 查看集合信息
python3 diagnose_database.py
```

### 10.3 Neo4j 维护

```bash
# 查看实体数量
python3 -c "
from neo4j import GraphDatabase
import os
d = GraphDatabase.driver(os.getenv('NEO4J_URI'), auth=(os.getenv('NEO4J_USER'), os.getenv('NEO4J_PASSWORD')))
with d.session() as s:
    n = s.run('MATCH (e:Entity) RETURN count(e) as c').single()['c']
    print(f'Entities: {n}')
d.close()
"

# 重建社区检测
python3 scripts/graph_community_detection.py
```

### 10.4 故障恢复

```bash
# 1. 清除 pipeline checkpoint (强制全量重建)
rm .pipeline_checkpoint.db

# 2. 清除 dead letters
rm .pipeline_dead_letters.json

# 3. 重建向量索引 (慎用, 会删除所有 embedding)
python3 -c "
from sqlalchemy import create_engine, text
import os
e = create_engine(os.getenv('DATABASE_URL'))
with e.connect() as c:
    c.execute(text('DELETE FROM langchain_pg_embedding'))
    c.execute(text('DELETE FROM upsertion_record'))
    c.commit()
print('Cleared. Re-run ingestion.')
"
```

---

## 11. Feature Flag 管理

所有 Feature Flag 在 `.env` 中配置, 修改后需重启服务生效。

| Flag | 默认 | 作用 |
|------|------|------|
| `CHUNKING_PIPELINE_V2` | false | 启用 Header-aware + Parent/Child/Summary 分块 |
| `EMBEDDING_PIPELINE_V2` | false | 启用统一嵌入引擎 (缓存/批处理/MRL) |
| `PARENT_CHILD_RETRIEVAL_V2` | false | 启用 Parent-Child 聚合检索 |
| `ENABLE_MRL_COARSE_FILTER` | false | Matryoshka 两阶段检索 (256D→1024D) |
| `ENABLE_ENSEMBLE_SCORING` | false | Late-fusion 交叉编码器评分 |
| `ENABLE_GRAPH_BOOST` | false | 图结构特征分数乘数 |
| `STREAMING_PIPELINE_V3` | false | 启用流式分批管道 |

**推荐生产配置:**
```env
CHUNKING_PIPELINE_V2=true
EMBEDDING_PIPELINE_V2=true
STREAMING_PIPELINE_V3=true
ENABLE_GRAPH_BOOST=true
```

---

## 12. 关键文件速查表

### 核心逻辑

| 文件 | 用途 |
|------|------|
| `rag/agentic_rag_us_stock.py` | 主 Agent 图 (Phase 4 v5.0) |
| `rag/naive_rag.py` | 基线 RAG |
| `rag/query_router.py` | 路由决策层 |
| `rag/router_probes.py` | 三级级联探针 |
| `rag/intent_engine.py` | 意图识别 + 改写 |
| `rag/hybrid_retriever_v3.py` | 混合检索 (Vector+BM25+FTS5+Graph) |
| `rag/global_retriever.py` | 全局 TopicCluster 检索 |
| `rag/answer_graders.py` | 运行期评分 (3 维度, 支持并行) |

### 摄取管道

| 文件 | 用途 |
|------|------|
| `rag/pipeline/streaming_pipeline.py` | V3 流式管道核心 |
| `rag/pipeline/checkpoint_store.py` | 断点续传 (SQLite) |
| `rag/pipeline/resource_governor.py` | 资源治理 (CPU/内存/并发) |
| `rag/chunking_engine.py` | 分块引擎 (同步+异步) |
| `rag/embedding_engine.py` | 嵌入引擎 (缓存+批处理+异步) |
| `rag/document_loader.py` | 文档加载器 (Generator) |
| `scripts/run_streaming_ingestion.py` | V3 管道 CLI 入口 |

### 配置

| 文件 | 用途 |
|------|------|
| `langgraph.json` | LangGraph 图注册 |
| `.env.template` | 环境变量模板 (完整) |
| `config/master_entities.json` | 500+ 美股实体目录 |
| `config/graph_relation_candidates.json` | 关系类型与权重 |
| `requirements.txt` | Python 依赖 |

### 运维脚本

| 文件 | 用途 |
|------|------|
| `scripts/env_doctor.sh` | 环境诊断 |
| `scripts/start_langgraph_and_test.sh` | 启动+测试 |
| `scripts/eval_agent.py` | 统一评估框架 |
| `scripts/rag_quality_check.py` | 数据质量审计 |
| `scripts/init_neo4j.py` | Neo4j 初始化 |
| `scripts/graph_community_detection.py` | 社区检测 |
| `scripts/unified_data_harvester.py` | 数据收割编排 |
