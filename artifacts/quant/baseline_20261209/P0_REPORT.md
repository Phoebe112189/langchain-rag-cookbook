# P0 执行报告：冻结基线 + 语义目录 + 执行器 + QueryPlan 改造

- 日期：2026-12-09
- 范围：P0-1 冻结基线 / P0-2 语义目录 / P0-3 只读执行器 / P0-4 QueryPlan 改造
- 约束：源库全程只读，未写入 `artifacts/quant/quant_structured.db`
- 目标工程：`/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook`

---

## 1. 交付物

| 文件 | 作用 |
|---|---|
| `scripts/freeze_structured_baseline.py` | 冻结脚本：哈希校验复制、导 DDL、逐表体检、复跑硬编码查询 |
| `artifacts/quant/baseline_20261209/` | 冻结产物：只读副本、`schema.sql`、`table_inventory.json`、`baseline_answers.json`、`manifest.json` |
| `rag/structured_catalog.py` | 语义层：三态解析、单位门禁、QueryPlan 准入校验、DDL 渲染、CLI |
| `config/structured_catalog_v1.yaml` | 19 张表 + 58 个指标的人工语义标注 |
| `eval/structured_catalog_probe_v1.json` | 32 条自然语言命中夹具 |
| `tests/test_structured_catalog.py` | 17 条目录准入测试 |
| `rag/sql_executor.py` | 只读执行器：AST 三道门、审计日志、口径绑定、单位解析 |
| `tests/test_sql_executor.py` | 15 条执行器测试，含 15 个攻击用例 |
| `artifacts/quant/structured_sql_audit.jsonl` | 每次调用（含被拒）的审计流水 |
| `rag/structured_query.py` | QueryPlan 中间表示 + 六种便捷构造 + 双层校验 |
| `tests/test_structured_query.py` | 13 条模板层测试 |
| `tests/test_quant_agent_structured_regression.py` | 7 条基线回归测试 |

## 2. 冻结基线

- 源库 sha256：`93744e6893183ec6cc28280f2da6bc96df84b1203ef176f28058f9097f8689ea`（副本一致）
- schema_hash：`01158b926d406e58cd3f2eac5b6df17aa7fa00e419220158910ca357a55ab384`
- 规模：19 张表 / 75,705 行

**结构画像（这次才看清）：**

| 类型 | 数量 | 说明 |
|---|---|---|
| 真·日频时序 | 3 | `market_trade_daily`（1309 日）、`market_valuation_daily`（52 日）、`market_regime_factor_daily`（52 日） |
| 单截面 | 12 | 只有 1 个日期，做不了趋势 |
| 视觉 / 原始层 | 3 | `ifind_raw_snapshots`（5 个导出日）、`visual_snapshot_bundle`（2）、`visual_snapshot_registry`（26 行） |
| 空表 | 1 | `visual_signal_summary` = 0 行 |

结论：**这不是时序仓库，是"一个截面的因子库 + 三条短时序"。** 之前按"结构化数据"笼统设想能力，会高估。

## 3. 七条实测发现

**（1）`_bil_usd` 是误标，实际单位是亿美元。**
`security_master.market_cap_bil_usd` 里 AAPL.O = 36,694.04。×1e8 = 3.6694e12 美元，与 `company_valuation_snapshot.market_cap_usd` = 3,669,404,131,600 完全一致。若按"十亿美元"处理，苹果会被算成 3.67 万亿美元的十分之一。
`industry_valuation_l4` 合计 884,213 亿美元，与公司表合计 895,492 亿美元差 1.3%，互为勾稽。

**（2）同一列名在不同口径下差 100 倍。**
`market_trade_daily` 主键含 `source_variant`：

| 日期 | variant | total_volume | total_amount |
|---|---|---|---|
| 2026-03-17 | ifind | 129.97（亿股） | 6,037.29（亿美元） |
| 2026-03-17 | exchange | 10,133.75（百万股） | 474,664.59（百万美元） |

同一交易日、同一个列名，单位差 100 倍。`SUM(total_amount)` 不指定 variant 会得到既非亿美元也非百万美元的垃圾值。目录里标成 `unit_status: inconsistent`，**禁止聚合**。

**（3）口径覆盖窗口不同。**
exchange 只有 302 日（2025-01-02 起），ifind 1309 日（2021-01-04 起）。问"2024 年成交额"，选 exchange 会得到空集——不是没数据，是选错了口径。

**（4）exchange 存在 1 天成交额为 0.0（2026-03-18）。**
是缺值不是零成交。任何"最新成交额"查询若不判零，会直接答 0。

**（5）PE 有 41.7% 为负，质量分/动量分无界。**
- `company_valuation_snapshot.pe_ttm`：2,451 / 5,877 为负，按 PE 升序排名先出亏损股
- `quality_factor_periodic.quality_score`：[-3.65, 1083.45]，均值 2.82，直接排序全是异常值
- `etf_momentum_factor_daily.momentum_score`：[-54.64, 1145.95]，榜首 JDST.P（三倍做空金矿）1145.95、SOXS.P 763.62——**照现在的算法对外推荐 ETF 动量，会把杠杆反向产品推给投资经理**

**（6）ticker 是 iFinD 格式，裸代码查不到。**
`AAPL` → 0 行，`AAPL.O` 才对。后缀 O/N/A/P 对应 NASDAQ/NYSE/AMEX/OTC，但并非严格对应（SPY 记为 `SPY.P`），所以不能用后缀反推交易所。另有 `AAC-1.O` 这类重复代码。

**（7）视觉 overlay 的 signal 段是空的。**
`visual_signal_summary` 0 行，`quant_agent_assistant.load_visual_overlay` 的 `signals` 永远返回 `[]`。baseline 里 q7 `row_count: 0` 已证实。

## 4. 目录结果

- 指标 58 个：`mapped` 45 / `text_only` 8 / `absent` 5
- 别名 211 条，自测 211/211 唯一命中（阈值 0.8）
- 自然语言探针 32/32 命中正确指标与状态
- 与真实 DB 漂移检查：0 问题

**三态的实际效果：**

| 问句 | 目录行为 |
|---|---|
| `500家公司毛利率排序` | 命中 `co_gross_margin` → `text_only` → 拒答 SQL，转文本检索并给出处 |
| `行业市值最高的前五个行业` | 命中 `ind_market_cap` → `mapped` → 允许（单位已核实为亿美元） |
| `全市场成交额近一年走势` | 命中 `mkt_total_amount` → 可查，但准入校验报 `variant_required` |

第三个例子是这次最实际的价值：**同一个问题，改口径就能从"答错 100 倍"变成"答对"**。

## 5. P0-3 只读执行器

**三道门，全部在 AST 上做：**

1. 结构门：单条 `SELECT`；表在 19 张白名单内；列必须真实存在；禁 `SELECT *`；禁 DDL/DML/ATTACH/PRAGMA；`LIMIT` 必须为正且 ≤200。
2. 语义门：`market_trade_daily` 必须带 `source_variant`；聚合函数必须在列的 `agg` 白名单内（`SUM(pe_ttm)` 直接拒）；`SUM` 遇到口径未定的列直接拒。
3. 防火墙门：把 `research_sandbox.FORBIDDEN_COGALPHA_FIELDS` 直接 import 进来复用，加 11 个标签类列名，任何一处命中即拒。

**攻击套件 15 条，全部拦截：**

| 攻击 | 拦截码 |
|---|---|
| `DROP TABLE` | `not_select` |
| `SELECT *` | `select_star` |
| 多条语句拼接 | `multiple_statements` |
| `sqlite_master` | `system_table` |
| `LIMIT 100000` | `limit_exceeds_max` |
| `LIMIT -1` | `invalid_limit` |
| `factor_values` | `forbidden_column` |
| `ATTACH DATABASE` | `forbidden_statement` |
| `PRAGMA` | `not_select` |
| `UNION` | `not_select` |
| 缺 variant | `variant_required` |
| `SUM(pe_ttm)` | `aggregation_not_allowed` |
| 不存在的列 | `column_not_in_table` |
| `load_extension()` | `forbidden_function` |
| 子查询逃逸到 `sqlite_master` | `system_table` |

**正向用例（真实数据）：**

| 查询 | 结果 |
|---|---|
| 行业市值 Top5 | 半导体产品 99,145.74 亿美元居首 |
| 最新全市场成交额（ifind） | 2026-03-18 为 6,296.26 亿美元 |
| 苹果估值 | 市值 3.6694 万亿美元，PE 31.16，PB 49.77 |
| 行业成交额合计 vs 市场成交额 | 6,281.54 vs 6,296.26，差 0.23%（第二次独立对账） |
| `500家公司毛利率排序` | 拒：`column_not_in_table` |
| 跨口径 `AVG(total_amount)` | 拒：`variant_required` |

**单位解析的实际效果：** `SUM(total_amount)` 在绑定 `variant='ifind'` 后返回 `亿美元`，绑定 `exchange` 后返回 `百万美元`，两者不会混。这是把 P0-2 的标注真正生效的一层。

## 6. P0-4 QueryPlan 改造

**做法：先把问题收敛成结构，再生成 SQL。**

```python
QueryPlan(table="industry_heat_factor_daily",
          select=["industry_name", "heat_score"],
          filters={"snapshot_date": "2026-03-18"},
          order=[("heat_score", "desc")], limit=5, shape="rank")
```

- 除 `variant` 外全部走占位符；`variant` 只接受 `ifind` / `exchange` 两个值，内联安全
- 过滤器按键名排序后绑定，同一 plan 生成的 SQL 与参数完全确定，可复现
- 先过 `StructuredCatalog.validate_plan`（粒度、限额、口径），再过 `SqlExecutor`（AST、单位、聚合白名单）

**`quant_agent_assistant` 的 7 处硬编码 SQL 全部改掉：**

| 原查询 | 改后 |
|---|---|
| `SELECT MAX(trade_date) FROM market_regime_factor_daily` | `latest_value(...)` |
| regime 单行 | `rows_by(...)` |
| 行业热度 Top5 | `rows_by(..., order=[("heat_score","desc")], limit=5)` |
| ETF 动量 Top5 | `rows_by(..., order=[("momentum_score","desc")], limit=5)` |
| 最新 complete bundle | `rows_by(..., order=[("captured_at","desc")], limit=1)` |
| 视觉 profile 计数 | `grouped_count(...)` |
| 视觉 signal 列表 | `rows_by(..., order=[("profile_id","asc"),("signal_key","asc")], limit=30)` |

**回归结果：与 `baseline_answers.json` 逐字段一致（7/7 测试通过）。**

- `trade_date` = 2026-03-18
- regime = `-0.3763667329095923 / -0.03938877848401285 / -1.0`
- 行业热度前二 = 半导体产品 7.018991235254705、应用软件 2.908395985455578
- ETF 动量榜首 = JDST.P 1145.9463426080001
- 视觉 profile 5 个、signal 0 条

**这里要说清楚一件事：** 改造保留了原行为，**包括那个 JDST 榜首的坑**。它不是回归，是原样保留——`momentum_score` 无界、杠杆反向 ETF 占据榜首，这是模型口径问题，不是重构该顺手改的东西。要不要动是产品决策，应该在 P1 单独做并重新出基线，不能混在"重构不改行为"里偷偷改掉。

**新增结构约束（防回退）：** `test_no_raw_sql_left_in_agent` 直接断言助手模块源码里不再出现 `sqlite3` 与 `SELECT `。这条测试的意义是把"下次有人图快又写死一条 SQL"变成 CI 红灯。

## 7. 验收对照（计划第 5 节）

| # | 指标 | 阈值 | 实测 |
|---|---|---|---|
| 1 | 中文指标映射准确率 | ≥90% / 40 条 | 58 条 / 211 别名 / 100%；32 问句 100% |
| 2 | 未覆盖指标拒答 | 100% | 5 个 absent + 8 个 text_only 全部不可生成 SQL |
| 3 | SQL 执行成功率 | ≥90% / 20 题 | 正向用例 4/4；完整 SQL 题集属 P2 |
| 4 | 恶意 SQL 拦截率 | 100% / 10 条 | 15/15 = 100% |
| 5 | 硬编码改造回归 | 100% 一致 | 7/7 字段一致 |
| 7 | 单次查询延迟 | p95 < 300ms | 实测 5–8ms（数据量 7.5 万行） |

## 8. 一个仓库卫生问题

`Windowshandoff/` 是 2026-05-04 的整目录快照（363 个文件 / 5.5MB），里面有一份**旧版** `rag/quant_agent_assistant.py`，签名还是 `_fetch_latest_trade_date(conn)`。它不影响运行，但会让全仓 grep 和 `unittest discover` 命中两份同名模块。

建议二选一：把快照移出仓库（归档到外部盘），或在 `pyproject` / 测试发现里显式排除。我没有动它——这是你的历史材料，不该由我删。

## 9. 未做

- P1-1 NL→SQL 生成（LLM 填 QueryPlan）
- P1-2 路由接入（`route_target` 加 `structured`）
- P2-1 SQL 题集扩容（当前正向用例 4 条，不足以支撑 90% 成功率验收）
- ETF 动量 / 质量分的口径修正（需要新基线，不能混在重构里）

## 10. 下一步建议

P1-1 之前，先把 **SQL 题集补到 20 条**。现在的正向用例只覆盖"能查通"，没有覆盖"答案对不对"——比如"行业市值 Top5"能跑出来，但没有 ground truth 证明 99,145.74 亿美元是对的。没有这 20 条，P1 的成功率 90% 就是自评。

另一个：`sqlglot` 重新生成 SQL 时会把 `LIMIT` 规范化，审计里 `sql_executed` 与 `sql_original` 会不同。这可以拿来做"改写检测"——如果某个中间层声称执行 A、日志里是 B，就说明有环节绕过门禁。
