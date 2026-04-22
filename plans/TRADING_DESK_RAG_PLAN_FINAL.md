# 交易台 RAG 最终方案 — Codex + Claude 合并版

> **版本**: v3-final (Codex 提出 → Claude 评估 → Codex 反馈 → 合并共识)
> **日期**: 2026-03-30
> **Session Ref**: UCB `019d39f1-06e8-7b92-9ef9-73b3d6d9e29e`

---

## 0. 自我反思：Claude 初版方案的 3 个错误

在 Codex 的二次反馈后，我承认初版方案有以下问题：

| # | Claude 初版的错误 | Codex 纠正 | 修正 |
|---|-------------------|-----------|------|
| 1 | **query_type 用了错误分类** — 我写了 `factual/analytical/comparison/temporal`，但仓库实际是 `macro/single_stock/event/compare/vague/compound/doc_parse` (query_router.py:46-53) | Codex 指出需要映射层 | 最终方案直接使用仓库既有的 7 种 `semantic_intent`，不引入新分类 |
| 2 | **"4 张新表=过度工程" 结论太绝对** | Codex 正确指出：第一阶段不该上，但如果交易台事件查询成为高频路径，结构化表有合理性 | 最终方案：阶段 A 用 cmetadata JSONB 快速验证；阶段 B 视查询模式再决定是否建专用表 |
| 3 | **quality_score 已存在但我提议重新创建** — `extract_report_metadata.py:3407` 已计算 `quality_score` 和 `quality_action`(pass/block/trash)，但未接入检索端 (`hybrid_retriever_v3.py` 零引用) | Codex 指出应"接入"而非"重建" | 最终方案：把已有 quality_score 从 cmetadata 接入 retriever 降权逻辑 |

### 双方共识

| 共识点 | 来源 |
|--------|------|
| answer_relevancy 是最高优先级瓶颈 | Claude 诊断，Codex 二次确认 |
| 生成端 prompt 过于硬模板 | 双方一致 (agentic_rag_us_stock.py:1333) |
| multi-entity 文档不能强制 single primary_ticker | Codex 原始诊断，Claude 认同 |
| 文档分型 + scope-safe chunking 方向正确 | Codex 原始方案，Claude 保留 |
| 应先用 cmetadata JSONB 快速验证，不急建新表 | Codex 二次修正 + Claude 初版建议 |
| 质量分已有，需接入检索而非重建 | Codex 二次纠正 |

---

## 1. 核心指标与瓶颈

**最新 eval (20260323_203142)**:

| 指标 | 值 | 瓶颈等级 | 对应改进阶段 |
|------|-----|---------|-------------|
| answer_relevancy | **0.372** | P0 - 最弱 | 阶段 A-1 |
| context_precision | **0.606** | P1 - 40% 噪音 | 阶段 A-2, A-3 |
| faithfulness | 0.815 | OK | 维持 |
| context_recall | 0.930 | OK | 维持 |

---

## 2. 两阶段策略

### 阶段 A：快赢（Quick Wins）— 预计 7-10 天

目标：不改 ingestion pipeline，只改生成端 + 检索端 + 接入已有元数据。

---

#### A-1. 生成模板自适应（最高 ROI，2-3 天）

**问题代码**: `rag/agentic_rag_us_stock.py:1333-1351`

当前 prompt 对所有 query 强制 6 段硬格式（证据摘要 → 结论 → 不确定性 → 时间语义 → 格式保留 → 结构化事实），简单问题也被拉长，RAGAS answer_relevancy 严重惩罚。

**方案**: 根据 state 中已有的 `semantic_intent`（来自 query_router.py probe），分派不同 prompt 模板：

```python
# rag/agentic_rag_us_stock.py — generate_response 节点内
semantic_intent = state.get("semantic_intent", "vague")

INTENT_PROMPT_MAP = {
    "single_stock": (
        "You are a professional equity research analyst.\n"
        "直接回答关于该股票的问题。引用 Context 中的具体数据。\n"
        "保持简洁，只回答问题涉及的内容。\n"
        "数值保持原始格式，引用结构化事实时标注 '(基于结构化元数据)'。\n"
        "若 Context 不足以回答，明确说明。\n"
    ),
    "compare": (
        "You are a professional equity research analyst.\n"
        "对比分析所涉实体。使用表格或并列格式呈现差异。\n"
        "每个对比维度引用 Context 原文。\n"
    ),
    "macro": (
        "You are a professional equity research analyst.\n"
        "围绕宏观主题给出结构化分析。\n"
        "区分共识与分歧，标注数据来源时间。\n"
    ),
    "event": (
        "You are a professional equity research analyst.\n"
        "围绕事件时间线回答。区分'此前/原本'与'最新/当前'。\n"
        "保持时间语义准确，禁止混用。\n"
    ),
    # vague/compound/doc_parse → 使用现有硬模板（保守兼容）
}

base_prompt = INTENT_PROMPT_MAP.get(semantic_intent, CURRENT_HARD_TEMPLATE)
prompt = base_prompt + f"\nContext: {context}\nQuestion: {clean_query}\nAnswer in Chinese."
```

**关键**: `semantic_intent` 已经在 `query_router.py:611` 通过 probe 计算并写入 state，无需新增分类。`vague`/`compound`/`doc_parse` 继续用现有硬模板兜底，保证不回退。

**验证**: 跑 20 题 eval，answer_relevancy 需 > 0.55，其余 3 指标不回退超 5%。

**文件改动**:
- `rag/agentic_rag_us_stock.py` — generate_response 函数内 prompt 构建逻辑

---

#### A-2. Scope-aware 检索加权（2-3 天）

**问题**: context_precision = 0.606。单股票查询混入宏观/flow chunk，降低精度。

**方案**: 在 `hybrid_retriever_v3.py` 的 RRF fusion 后增加 scope alignment 乘数。

**前提**: chunk 的 cmetadata 中需要有 `chunk_scope` 和 `scope_entities` 字段。对于**已入库**的 chunk 暂时无法补字段（除非 re-ingest），所以分两步：

1. **即时可用（无需 re-ingest）**: 利用 cmetadata 中已有的 `tickers` 字段做粗粒度对齐
   ```python
   # hybrid_retriever_v3.py — post-RRF scoring
   if semantic_intent == "single_stock" and target_entities:
       chunk_tickers = set(chunk.metadata.get("tickers", []))
       if chunk_tickers & target_entities:
           score *= 1.25  # 精确匹配 boost
       elif not chunk_tickers:
           score *= 0.7   # 无 ticker 信息的 chunk 降权（可能是宏观）
   ```

2. **Phase B 后生效**: 新 ingest 的 chunk 带 `chunk_scope` 字段后，可做更精确的 scope 过滤

**验证**: 10 条 single_stock query 的 context_precision 提升 > 10%。

**文件改动**:
- `rag/hybrid_retriever_v3.py` — `_fuse_and_rerank` 或等效 post-RRF 函数

---

#### A-3. 接入已有 quality_score 到检索降权（1-2 天）

**现状**: `extract_report_metadata.py:3407` 已计算 `quality_score`(0-1) 和 `quality_action`(pass/block/trash)，写入 cmetadata JSONB。但 `hybrid_retriever_v3.py` 完全没读这个字段。

**方案**: 在 retriever post-RRF 阶段读取 cmetadata.quality_score 做软降权：

```python
# hybrid_retriever_v3.py — post-RRF
quality = chunk.metadata.get("quality_score", 0.8)  # 缺省视为中等
if quality < 0.4:       # trash 级别
    score *= 0.3
elif quality < 0.7:     # block 级别
    score *= 0.6
# quality >= 0.7 → 不调整
```

**验证**: 检查 eval 中是否有因低质量 chunk 导致的 faithfulness 下降案例。

**文件改动**:
- `rag/hybrid_retriever_v3.py` — 同 A-2 的 post-RRF 函数

---

### 阶段 A 小结

| 子任务 | 天数 | 改动文件 | 预期收益 |
|--------|------|---------|---------|
| A-1 生成模板自适应 | 2-3 | agentic_rag_us_stock.py | answer_relevancy 0.37→0.55+ |
| A-2 scope-aware 检索 | 2-3 | hybrid_retriever_v3.py | context_precision 0.60→0.70+ |
| A-3 quality_score 接入 | 1-2 | hybrid_retriever_v3.py | 减少低质量 chunk 噪音 |
| **合计** | **5-8** | **2 个文件** | |

**阶段 A 门禁**: 跑一次全量 eval，4 指标均不回退，answer_relevancy > 0.55。通过后进入阶段 B。

---

### 阶段 B：稳态建设（Steady State）— 预计 10-15 天

目标：改 ingestion pipeline 的文档分型、scope 标记、chunking 策略，为长期交易台 RAG 打基础。

---

#### B-1. Metadata Agent 扩展 — doc_type + primary_ticker 修复（3-4 天）

**问题**:
- 现有 doc_type 只认 `年报/财报/研报`，不认交易台文档
- multi-entity 文档被强制写单一 `primary_ticker`

**方案**:

文件: `skills/report-metadata-agent/scripts/extract_report_metadata.py`

```python
# 新增交易台 doc_type 识别规则（在现有 doc_type 分类逻辑前插入）
TRADING_DOC_TYPE_RULES = [
    (r"TMTB.*(Morning|EOD|早盘|日终|Wrap)", "tmtb_wrap"),
    (r"(外资)?交易台|Trading\s*Desk", "trading_desk"),
    (r"Flow\s*Show|资金流向", "flow_show"),
    (r"周报|Weekly\s*Report", "weekly"),
]

# 修复 primary_ticker 逻辑
if doc_type in ("tmtb_wrap", "flow_show", "trading_desk"):
    primary_ticker = None  # 禁止在 multi-entity 文档上写死
    # mentioned_tickers 保留完整列表
```

**文件改动**:
- `skills/report-metadata-agent/scripts/extract_report_metadata.py`
- `rag/pipeline/schema.py` — V2 contract 新增 optional `doc_type` 扩展值

---

#### B-2. Chunk Scope 元数据注入（3-4 天）

**方案**: 在 `rag/chunking_engine.py` 的 chunk 生成阶段，为每个 chunk 计算 scope 并写入 cmetadata。

```python
# chunking_engine.py — _classify_chunk_scope()
def _classify_chunk_scope(text: str, doc_type: str) -> tuple[str, list[str]]:
    """确定性规则，不调 LLM。返回 (scope, entities)。"""
    tickers_found = _extract_tickers(text)  # 复用已有 entity regex
    macro_kw = {"GDP", "利率", "通胀", "CPI", "SPX", "衰退", "就业", "赤字"}

    has_macro = bool(macro_kw & set(text.split()))

    if len(tickers_found) == 0:
        return ("macro", []) if has_macro else ("mixed", [])
    elif len(tickers_found) == 1:
        return ("single_ticker", list(tickers_found))
    else:
        return ("multi_ticker", sorted(tickers_found))
```

写入 cmetadata:
```json
{
  "chunk_scope": "single_ticker",
  "scope_entities": ["NVDA"],
  "doc_type": "tmtb_wrap"
}
```

**文件改动**:
- `rag/chunking_engine.py`

---

#### B-3. 文档类型感知 Chunking 策略（3-5 天）

**方案**: 在 chunking_engine.py 新增 strategy registry，按 doc_type 分派：

| doc_type | 策略 | 切分逻辑 |
|----------|------|---------|
| `tmtb_wrap` | **Section-per-ticker** | 按粗体 ticker 标题或 `##` header 切分，每个 section 的 scope_entities 自动从内容推断 |
| `flow_show` | **Section-by-theme** | 按 "Scores on the Doors"、"Zeitgeist"、"The Biggest Picture" 等固定 section 切分 |
| `trading_desk` | **Q&A-pair** | 检测 `Q:` / `问:` / 编号问题模式，每个 Q+A 为一个 chunk |
| `weekly` | 使用现有 header-split | 结构较标准 |
| default | 使用现有 header-split | 向后兼容 |

**关键约束**:
- Table 不跨 chunk 边界（检测 `|---|` 或连续 `|` 行）
- Parent/child/summary 层级保留（策略只改 section 边界识别，不改层级逻辑）

**文件改动**:
- `rag/chunking_engine.py` — 新增 `ChunkingStrategy` protocol + 3 个策略实现

---

#### B-4. 双语 Chunk 标记（1-2 天）

**方案**: 检测 chunk 主语言，写入 `chunk_lang` 字段。

```python
def _detect_lang(text: str) -> str:
    cn_ratio = sum(1 for c in text if '\u4e00' <= c <= '\u9fff') / max(len(text), 1)
    return "zh" if cn_ratio > 0.3 else "en"
```

写入 cmetadata，检索端暂不使用（预留），未来可做语言偏好过滤。

**文件改动**:
- `rag/chunking_engine.py`

---

#### B-5. 结构化表评估（决策点，非自动执行）

**条件**: 阶段 B-1~B-4 完成后，如果：
- 交易台事件时间线查询（"NVDA 上周交易台怎么说？"）成为高频 query 类型 (>20%)
- cmetadata JSONB 过滤性能在这类查询上不可接受 (p95 > 500ms)

**则**: 考虑 Codex 原始方案中的 `trading_events` 表（但只建 1 张，不建 4 张）：
```sql
CREATE TABLE trading_events (
    event_id TEXT PRIMARY KEY,
    doc_id TEXT NOT NULL,
    event_date DATE NOT NULL,
    event_type TEXT NOT NULL,  -- earnings_move, flow_shift, desk_call, ...
    scope TEXT NOT NULL,       -- single_ticker, sector, macro
    tickers TEXT[],
    summary TEXT,
    source_doc_type TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
CREATE INDEX idx_te_date_scope ON trading_events(event_date, scope);
CREATE INDEX idx_te_tickers ON trading_events USING GIN(tickers);
```

**否则**: 不建表，cmetadata JSONB + GIN index 已足够。

---

### 阶段 B 小结

| 子任务 | 天数 | 改动文件 | 依赖 |
|--------|------|---------|------|
| B-1 Metadata Agent 扩展 | 3-4 | extract_report_metadata.py, schema.py | 无 |
| B-2 Chunk Scope 注入 | 3-4 | chunking_engine.py | B-1 (需要 doc_type) |
| B-3 文档类型 Chunking | 3-5 | chunking_engine.py | B-1 |
| B-4 双语标记 | 1-2 | chunking_engine.py | 无 |
| B-5 结构化表（条件触发） | 2-3 | 新建 migration SQL | B-1~B-4 完成后评估 |
| **合计** | **10-15** | | |

**阶段 B 门禁**: Re-ingest 交易台文档子集 (50 篇)，跑 eval：
- answer_relevancy > 0.65
- context_precision > 0.75
- context_recall > 0.90
- faithfulness > 0.80

---

## 3. 关键文件改动汇总

| 文件 | 阶段 | 改动内容 |
|------|------|---------|
| `rag/agentic_rag_us_stock.py` | A-1 | 生成 prompt 按 semantic_intent 分派模板 |
| `rag/hybrid_retriever_v3.py` | A-2, A-3 | post-RRF scope alignment + quality_score 降权 |
| `skills/report-metadata-agent/scripts/extract_report_metadata.py` | B-1 | doc_type 规则 + primary_ticker 修复 |
| `rag/chunking_engine.py` | B-2, B-3, B-4 | scope 分类 + 策略 registry + 双语标记 |
| `rag/pipeline/schema.py` | B-1 | metadata contract 扩展 |

---

## 4. 风险与缓解

| 风险 | 概率 | 缓解 |
|------|------|------|
| A-1 prompt 改动导致 faithfulness 回退 | 中 | vague/compound/doc_parse 保留原硬模板兜底；eval 门禁 |
| A-2 scope alignment 过度惩罚导致 recall 下降 | 低 | 乘数范围保守 (0.5-1.3)，不做硬过滤 |
| B-3 新 chunking 策略在未见过的文档格式上失效 | 中 | default 兜底使用现有 header-split；新策略只对显式匹配的 doc_type 生效 |
| B-5 决策延迟导致交易事件查询体验差 | 低 | cmetadata GIN index 对大多数查询够用；真正高频再建表 |

---

## 5. 执行时间线

```
Week 1:  A-1 (prompt) + A-3 (quality_score 接入)
Week 2:  A-2 (scope-aware retrieval) + 阶段 A eval 门禁
Week 3:  B-1 (metadata agent) + B-4 (双语标记)    ← 可并行
Week 4:  B-2 (chunk scope) + B-3 (doc-type chunking)
Week 5:  Re-ingest + 阶段 B eval 门禁 + B-5 决策
```

**总工期**: ~5 周（含 eval 验证），其中阶段 A 在第 2 周末即可看到收益。
