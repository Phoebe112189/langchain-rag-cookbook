# 结构化数据查询通道 · P1 交接文档

- 交接时间：2026-12-10
- 仓库：`~/Documents/langchainRAG/langchain-rag-cookbook`（macOS，`venv/bin/python` 3.11.9，无 pytest，用 unittest）
- 当前状态：**P1 验收通过**，第三方干净盲测 15/15，95 条测试全绿，源库未动
- 一句话：给"自然语言问结构化行情/财务数据"修了一条只读、可审计、可拒答的通道，并用三套外部题做了盲测

---

## 0. 接手前先看这三条

1. **只读**。`artifacts/quant/quant_structured.db` 的 SHA-256 必须恒为 `93744e6893183ec6cc28280f2da6bc96df84b1203ef176f28058f9097f8689ea`。任何写操作都是错的，执行器本身也只会以只读方式打开。
2. **题集被看过即作废**。已有五套题（主集、留出集、我自出 12、Codex 15、WorkBuddy 15），前四套都因为"看过失败明细后改过代码"降级为回归集；只有第三套外部题（WorkBuddy）是干净数字。再要验收，必须出新题。
3. **验收纪律**：跑前冻结指纹 → 只跑一次 → 跑分期间不改代码 → 失败原样贴。不要"跑挂了顺手修一下再跑"，那样这一轮就不算数。

---

## 1. 项目边界（先别走错目录）

本机有两个容易被混为一谈的"图"项目：

| 路径 | 实际是什么 | 本次是否涉及 |
|---|---|---|
| `~/Documents/langchainRAG/langchain-rag-cookbook` | 真图谱工程：LangChain + LangGraph + Neo4j，三路检索（PGVector 语义 / SQLite FTS5 因果邻近 / Neo4j 1-hop）+ RRF + 时间衰减 + FlashRank 精排 | **是**，本次全部工作在这里 |
| `~/Documents/GraphRAG_Project` | Obsidian 双链，`.data/graph_index.json` 只有 outgoing/incoming/metadata 三张邻接表，无实体消歧、无关系类型 | 否。目录名有误导性 |

本次只做**结构化数据通道**，没有碰 Neo4j、没有重建检索层、没有改 `quant_structured.db`。
仓库根目录的 `AGENTS.md` 是期权/新闻层的规则（ThetaData 禁令等），与本通道无关，但**对那个层仍然有效**，不要因为做结构化就去动期权数据。

---

## 2. 这次做完的事

| 阶段 | 产物 | 路径 |
|---|---|---|
| P0-1 | 冻结基线：19 表 / 75,705 行，含 schema、清单、基线答案 | `artifacts/quant/baseline_20261209/` |
| P0-2 | 语义目录：19 表 / 62 指标（49 mapped / 8 text_only / 5 absent），别名自检 228/228，drift 0 | `config/structured_catalog_v1.yaml`、`rag/structured_catalog.py` |
| P0-3 | 只读执行器：三道 AST 门禁 + 15 条攻击套件 + 审计流水 | `rag/sql_executor.py`、`artifacts/quant/structured_sql_audit.jsonl` |
| P0-4 | QueryPlan 模板化（select / predicates / group_by / order_by / limit），去掉硬编码 SQL | `rag/structured_query.py` |
| P1-1 | NL→QueryPlan 规划器：规则通道 + LLM 通道（OpenAI 兼容）+ 拒答 + 回喂重试 + 评估 CLI | `rag/nlq_planner.py` |
| P1-2 | 实体链接：公司 23,446 别名 / ETF 4,973 / 行业 162 | `rag/entity_linker.py` |
| P1-3 | 题集：主集 20、留出 8、自出盲测 12、Codex 15、WorkBuddy 15 | `eval/structured_sql_*.json`、`artifacts/quant/blind_set_*.json` |
| P1-4 | 外部题评分器：拒答按任一层合法码算过，query 逐列比，invariant 双 SQL 算比值 | `scripts/score_blind_set.py` |
| P1-5 | v1.1 修五处（见第 3 节末尾） | 同上各文件 |
| P1-6 | 报告：结论、口径、盲测全过程、复跑方法 | `artifacts/quant/P1_REPORT.md` |

我读过的材料：仓库结构、`rag/` 下结构化相关全部模块、目录 yaml、库 schema 与抽样数据、五套题集、各轮评估明细，以及 `GraphRAG_Project/.data/graph_index.json`（据此判定它是 Obsidian 双链而非 GraphRAG）。

> **表数口径（别自己数成 20）**：`sqlite_master` 会返回 20 张表、75,707 行，多出来的是 SQLite 内置的 `sqlite_sequence`（2 行，记录自增序列）。剔除后才是本项目的 19 表 / 75,705 行。看到 20 不代表库被改过。

---

## 3. 一次查询怎么走

```
问题
 ├─ StructuredCatalog.match()      指标/别名匹配 → 候选表 + 候选指标 + caveat
 ├─ EntityLinker.link()            公司/ETF/行业别名 → 证券代码/行业名（含 .O/.N/.P 后缀）
 ├─ Planner（rules | llm）          产出 QueryPlan JSON
 ├─ structured_query.validate()     列存在 / 聚合形状 / 操作符 / limit / 变体
 ├─ SqlExecutor.execute()           只读连接 + AST 门禁 + 审计 + 行数上限
 └─ 答案组装                       行→中文文案；触发缺值告警时写入正文
```

**文件职责与指纹（v1.1，最新）**

| 文件 | 职责 | SHA-256 前 16 位 |
|---|---|---|
| `rag/structured_catalog.py` | 目录加载、别名索引、自检 | — |
| `rag/entity_linker.py` | 实体链接 | `2704a56579a1e62e` |
| `rag/structured_query.py` | QueryPlan 校验（含 `dimension_without_group_by`） | `a1b62fb5023feb2d` |
| `rag/sql_executor.py` | 只读执行器、AST 门禁、审计 | `d44d1619e9367b73` |
| `rag/nlq_planner.py` | 规则/LLM 规划、拒答、重试、评估 CLI | `e1ca35611a5c62b9` |
| `config/structured_catalog_v1.yaml` | 语义目录 | `f2677b59bb991c2d` |
| `artifacts/quant/quant_structured.db` | 结构化库（只读） | `93744e6893183ec6…` |

**v1.1 修的五处**（都是盲测暴露的真问题，不是猜的）：

1. 一级行业表 `industry_valuation_l1` 补 2 列 + 4 条指标（此前目录里一条映射都没有，模型只能拒答）
2. 聚合 + select 维度列 + 无 `group_by` → 判错重试（此前会返回"21 条 + 一个随机行业名"）
3. `coerce_payload` 丢弃与聚合列同名的 select 装饰列
4. 谓词操作符归一化：`>` `>=` `<` `<=` `=` `!=` → `gt/gte/lt/lte/eq/ne`
5. 规则通道「平均/均值」优先于「多少家」；计数文案不再输出 `n计数`

---

## 4. 必须知道的口径（不知道就会答错）

### 4.1 库里有两种 0

- **休市真零**：2021-05-31（阵亡将士纪念日）、2024-03-29（耶稣受难日），成交量只剩零头，是真零。
- **未回填缺值**：2026-03-18 exchange 口径整行半截（`美股总计=1701.29, 成交额=0, NYSE=1701.29, 其余=0`），源文件导出日停在 260319，最后一天没回填；同日 ifind 口径完整（6,296.26 亿美元）。

**决策**：不替用户修补数据。命中 0.0 时追加告警"是缺值不是零成交"；若规划器跳过该日，则明说"已跳过 2026-03-18，返回的是 2026-03-17"。实现见 `nlq_planner._zero_at_latest()`。

### 4.2 单位坑

| 字段 | 单位 | 坑 |
|---|---|---|
| `market_cap_bil_usd` | **亿美元** | 不是美元 |
| `total_amount` | 百万美元（exchange）/ 亿美元（ifind） | 两口径差 100 倍 |
| 公司表与 `security_master` 同名列 | 差 1e8 | 别混用 |

### 4.3 截面日期不同

各表最新截面在 03-18 / 03-19 / 03-22 之间不统一。出题、对账、写"最新"类问题前先确认该表的 max(trade_date)。

### 4.4 能力边界

- 只支持**单表** SELECT + 排序 + 谓词 + 聚合 + 分组；**不支持 JOIN / 子查询 / 窗口函数**。
- 拒答分两层：规划器层（`metric_not_in_structured`、`llm_refused`）先于执行器层（`column_not_in_table`、`bulk_dump_not_allowed`）。评分规则是"任一层合法码即通过"。
- 一级行业只有 11 个，与四级 161 个不可混算；目录里每条 L1 指标都带这条 caveat。

---

## 5. 验收状态（截至 2026-12-10）

| 题集 | 条数 | 结果 | 效力 |
|---|---|---|---|
| 主集 `eval/structured_sql_golden_set_v1.json` | 19 | 19/19 | 回归（sql10 已于 2026-12-10 退役，见 §8.1） |
| 留出集 `eval/structured_sql_holdout_v1.json` | 8 | 8/8 | 回归 |
| 自出盲测 `eval/structured_sql_blind_v1.json` | 12 | 12/12 | 回归（已污染） |
| Codex `artifacts/quant/blind_set_codex.json` | 15 | 首轮 13/15 → 修后 15/15 | 回归（已污染） |
| **WorkBuddy `artifacts/quant/blind_set_third.json`** | **15** | **15/15** | **干净，签字依据** |

- 第三套出题方只有四个文件（出题说明、只读库副本、schema、README），本机不存在 `rag/`、`eval/`、`llm_eval/`、报告，隔离成立。
- 跑前冻结：`artifacts/quant/llm_eval/freeze_third.json`；跑后复核五个 hash 全部一致。
- 明细：`artifacts/quant/llm_eval/blind_third_v11.json`，总耗时 154.9 秒，2 题各一次回喂重试。
- 对账基准：行业成交额合计 ÷ ifind 全市场 = `0.997662`；L1 市值 ÷ L4 市值 = `1.000001`。
- 测试：**95 条全绿**（`tests.test_sql_executor / test_structured_query / test_structured_catalog / test_quant_agent_structured_regression / test_structured_sql_goldenset / test_nlq_planner / test_entity_linker`）。其中 goldenset 那条已随 sql10 退役改为断言 19 条，并额外锁住"退役 id 必须在 `retired_cases` 里、不得回到可评分集合"。主集 19/19 的实跑结果在 `artifacts/quant/llm_eval/main_v11c_no_sql10.json`。

---

## 6. 复跑方法

```bash
cd ~/Documents/langchainRAG/langchain-rag-cookbook

# 规则通道
PYTHONPATH=. venv/bin/python -m rag.nlq_planner --eval eval/structured_sql_blind_v1.json --planner rules

# 本地千问4（LM Studio，模型 qwen/qwen4-35b-a3b，端点 http://127.0.0.1:1234/v1）
STRUCTURED_PLANNER_PROVIDER=lmstudio PYTHONPATH=. venv/bin/python -m rag.nlq_planner \
  --eval eval/structured_sql_blind_v1.json --planner llm --max-retries 2 \
  --out artifacts/quant/llm_eval/blind_again.json

# 外部题评分
STRUCTURED_PLANNER_PROVIDER=lmstudio PYTHONPATH=. venv/bin/python scripts/score_blind_set.py \
  artifacts/quant/blind_set_third.json --planner llm --out artifacts/quant/llm_eval/blind_third_again.json

# 单题
STRUCTURED_PLANNER_PROVIDER=lmstudio PYTHONPATH=. venv/bin/python -m rag.nlq_planner -q "行业平均市净率是多少"

# 目录自检
PYTHONPATH=. venv/bin/python -m rag.structured_catalog --check

# 测试
PYTHONPATH=. venv/bin/python -m unittest tests.test_nlq_planner tests.test_entity_linker tests.test_structured_sql_goldenset -v
```

端点可用环境变量覆盖：`STRUCTURED_PLANNER_BASE_URL`（默认 `http://127.0.0.1:1234/v1`）、`STRUCTURED_PLANNER_PROVIDER`。

---

## 7. 已知死路，别重复

- **云 LLM 通道全不可用**：DeepSeek 402 余额不足、OpenRouter 免费模型 429、`openrouter/free` 返回空、SCNET 连接失败、NVIDIA 模型 410 下线。本地千问4 是当前唯一可用通道。
  > 这五条是**上一轮的实测结论，2026-12-10 本轮未复核**（依赖各自账号余额与上下线状态，随时可能变化）。接手方要重新走云通道，自己先探一次，别把这段当永久事实。
- 千问4 强制思考，`chat_template_kwargs.enable_thinking=false` 被忽略，别试图关。
- 自动推断 `group_by`（把 select 维度列补成分组）会把"行业平均 PE"从 1 行炸成 161 行，已回滚，别再加。
- 给"市值"加裸别名到行业指标会让 `co_market_cap`/`ind_market_cap` 同时歧义（目录自检报 2 条 ambiguous_alias），改用"维度前缀回查"。
- 已否决方向：整套 RAGFlow、报表切块进向量库、问财/AkShare、RAPTOR、重建检索层。研报"报表进向量库"是错的，`config/ifind_registry_v1.json` 里 13 个数据集已标 `storage_target: structured_fact_store`、`vectorization_policy: none|summary_only`。

---

## 8. 遗留事项与下一步

1. **sql10 已裁决：退役，不评分**（2026-12-10）。原来这题在"命中 0.0 缺值"和"跳过缺值日"之间抛硬币，两条都自曝、都合法，金标却只认前者。裁决理由不是"模型答不出"，而是**这题在库内没有唯一答案**：`market_trade_daily` 只有 `total_amount`，没有状态列，零成交和未回填在表里长得一模一样。

   - 处置：从主集移除，原件与证据落到 `eval/structured_sql_ambiguous_retired_v1.json`（含退役理由、可复现的数字、以后怎么复活）。主集由 20 条变 19 条，19/19。
   - 没有做的事：没有放宽比较器去接受两种答案（那是把"不唯一"洗成"通过"），也没有改成"命中优先"（那要改已冻结的 `nlq_planner.py`，会把第三套 15/15 一起废掉，得重新出题）。
   - 真正的修法在上游，不在这个通道：给 `market_trade_daily` 加 `data_status`（present / verified_zero / not_backfilled），由数据层写入，查询层不猜。判据已经验证可用——**同日成交量**：03-18 exchange 的 volume 是前一天的 16.8%（钱没了量还在 → 缺值），2021-05-31 与 2024-03-29 是常态的 0.01%（真休市）。加列之后这题可以按 `eval/structured_sql_ambiguous_retired_v1.json` 里的 `replacement_after_fix` 原样复活。
2. **接进 agentic 路由**。四个 LangGraph 里 `agentic_rag_us_stock` 还没有"结构化问题走 SQL、文本问题走向量/图谱"的显式路由，目前结构化通道是独立 CLI。
3. 生产化（审计落盘已有，超时/并发/缓存没有）。
4. RAPTOR 继续暂缓，不在本轮范围。

---

## 9. 交接清单

| 文件 | 说明 |
|---|---|
| `artifacts/quant/P1_REPORT.md` | 主报告（结论/口径/盲测/复跑） |
| `artifacts/quant/P1_HANDOFF.md` | 本文档 |
| `artifacts/quant/baseline_20261209/` | 冻结基线（schema、清单、基线答案） |
| `config/structured_catalog_v1.yaml` | 语义目录（62 指标） |
| `rag/sql_executor.py` `rag/structured_query.py` `rag/nlq_planner.py` `rag/entity_linker.py` `rag/structured_catalog.py` | 通道实现 |
| `eval/structured_sql_golden_set_v1.json` `.holdout_v1.json` `.blind_v1.json` | 主集/留出/自出题集 |
| `artifacts/quant/blind_set_codex.json` `blind_set_third.json` | 两套外部题 |
| `artifacts/quant/blind_set_handoff.md` | 出题规范（再出第三/第四套直接用） |
| `artifacts/quant/blind_kit/` | 隔离出题包（出题说明+只读库+schema+README） |
| `scripts/score_blind_set.py` | 外部题评分器 |
| `scripts/build_structured_sql_goldenset.py` `build_structured_sql_blindset.py` | 题集生成器 |
| `artifacts/quant/llm_eval/` | 各轮评估明细 |

**版本化状态（2026-12-10 更新）**

- **审查分支（已推送）**：`origin/p1/structured-sql-pr`，基于 `origin/feature/structured-rag-upgrade` 的 `8095a97c2`（公开基线）。提交 `a7719bde5`（主体 71 文件）→ `52fa93785`（审计增量 + 19 题复跑）→ `10b19fbbf`（本文档 v1.1）→ `cd969fbb8`（上游需求单 + 签字规范）。PR：`https://github.com/Phoebe112189/langchain-rag-cookbook/pull/new/p1/structured-sql-pr`
- **本地分支**：`p1/structured-sql-channel`，从 freeze 分支 `8b1a9a0ea` 拉出，内容与上面一致，但**多带了 9 个 freeze 分支的老提交**（V0.1/V0.2/V0.3 契约层），所以不要直接用它 merge 到 feature，只用 `p1/structured-sql-pr` 走 PR。
- 本分支新增两份文档：`UPSTREAM_sql10_data_status.md`（上游需求单）、`P1_SIGNOFF_PROTOCOL.md`（对外签字规范）。

**硬警告**：这条分支只装了本通道的东西。主工作树里还有**别人的在途改动**——提交时 `630` 条未跟踪、`35` 个已跟踪文件被修改（`rag/global_retriever.py`、`rag/hybrid_retriever_v3.py`、`rag/graph_feature_injector.py`、`rag/ingestion_financial.py`、`rag/quant_agent_assistant.py`、`tests/test_goldset_row_schema_v0_2.py`，以及 `eval/context_bus_*`、`tests/test_old_rag_*` 等一大批新文件），并且**提交期间还在变**。所以：

- 不要 `git add -A` / `git commit -a`，会把别人的在途工作卷进来；
- 不要 `git reset --hard` 或 `git checkout .`，会抹掉别人未提交的改动；
- 库文件 `quant_structured.db` 被 `.gitignore` 的 `*.db` 挡住，**没有进版本库**（基线与题包里各有一份副本同样被挡）。要复原只读库，靠 §0 的 SHA-256 校验，不靠 git。
