# 盲测题出题说明（交给外部模型）

你要为一个"自然语言 → 结构化查询"系统出 **15 道验收题**。这些题会用来做**一次性盲测**：跑之前不改代码，跑完原样记录失败。所以你出的题越"没被照顾过"，这份结果越有价值。

---

## 0. 隔离要求（必须先看这条）

**不要读、不要参考以下内容**，否则这套题就废了：

- `rag/nlq_planner.py`（规划器本体，含提示词与容错逻辑）
- `eval/structured_sql_*.json`（已有题集）
- `artifacts/quant/llm_eval/`（历史跑分与失败明细）
- `artifacts/quant/P1_REPORT.md`（结论与已知失败）
- 任何聊天记录、提交说明里关于"哪些题挂过"的描述

最稳妥的交法：**只给它这份文档 + 数据库的只读副本**，不要给整个仓库。

你只需要本文档 + 数据库本身。数据库是只读的：

```
artifacts/quant/quant_structured.db
```

---

## 1. 系统能答什么形状

它不是一个能写任意 SQL 的助手，而是把问题翻译成**受控查询计划**，支持：

| 能力 | 说明 |
|---|---|
| 选表 + 选列 | 一次只查一张表 |
| 排序 + limit | 升序/降序，limit ≤ 200 |
| 等值 / 比较谓词 | `= ≠ > ≥ < ≤ IN`，可用于数值或文本列 |
| 时间区间 | 只在有日期列的表上 |
| 聚合 | `sum / avg / min / max / count`，可带 `group by` |
| 计数 | 行数、某列非空数 |

**不支持**：多表 JOIN、子查询、窗口函数、跨表算术、自定义公式。所以每道题都要能**一条单表 SELECT** 答出来。

---

## 2. 数据库事实（决定题目能不能成立）

- 19 张表，全部是**美股**数据。其中 **15 张可以直接出题**；另外 4 张（`ifind_raw_snapshots` 原始快照、`visual_signal_summary` / `visual_snapshot_bundle` / `visual_snapshot_registry` 视觉产物）不是给人查的，别用。
- **每张表的截面日期不一样**，别假设同一天：

| 表 | 行数 | 日期列 | 截面日期 |
|---|---|---|---|
| `market_trade_daily` | 1,611 | `trade_date` | 2021-01-04 ~ 2026-03-18（1,309 个交易日，两套口径各一行） |
| `market_valuation_daily` | 52 | `trade_date` | 2026-01-02 ~ 2026-03-18 |
| `market_regime_factor_daily` | 52 | `trade_date` | 2026-01-02 ~ 2026-03-18 |
| `industry_heat_factor_daily` | 162 | `snapshot_date` | 2026-03-18 |
| `industry_trade_l4_daily` | 163 | `snapshot_date` | 2026-03-18 |
| `industry_valuation_l1` | 11 | `snapshot_date` | 2026-03-22（一级行业，11 个） |
| `industry_valuation_l4` | 161 | `snapshot_date` | 2026-03-22 |
| `industry_relative_valuation_factor` | 172 | `snapshot_date` | 2026-03-22（`level_tag` 分 l1=11 行 / l4=161 行） |
| `company_valuation_snapshot` | 5,877 | `snapshot_date` | 2026-03-19 |
| `company_relative_valuation_factor` | 5,599 | `snapshot_date` | 2026-03-19 |
| `solvency_factor_periodic` | 2,610 | `snapshot_date` | 2026-03-22 |
| `quality_factor_periodic` | 2,609 | `snapshot_date` | 2026-03-22 |
| `security_master` | 15,598 | `snapshot_date` | 2026-03-22 |
| `etf_momentum_factor_daily` | 4,968 | `snapshot_date` | 2026-03-18 |
| `etf_snapshot_daily` | 4,968 | `snapshot_date` | 2026-03-18 |

标识符格式：公司 ticker 形如 `NVDA.O`、`GOOGL.O`；ETF 形如 `TZA.P`、`BMNU.B`；行业用中文名（`半导体产品`）。公司/ETF 也有中文简称（`英伟达`、`谷歌A`）。

**单位是这个库最大的坑，必须按下面写题，不能凭常识：**

| 列 | 真实单位 | 常见误解 |
|---|---|---|
| `company_valuation_snapshot.market_cap_usd` | **美元** | — |
| `industry_valuation_l4.market_cap_bil_usd` | **亿美元**（列名写 bil 是误标） | 会以为是十亿美元，差 10 倍 |
| `security_master.market_cap_bil_usd` | 亿美元 | 与公司表同名不同量级，差 1e8 |
| `market_trade_daily.total_amount` | ifind=**亿美元**；exchange=**百万美元** | 两套口径差 100 倍 |
| `industry_trade_l4_daily.amount_100m_usd` | 亿美元 | — |
| `etf_snapshot_daily.volume_shares` | 股 | — |

---

## 3. 可以出题的指标（全部在库、有单位）

只允许用这张清单里的指标出"查询题"。表名 + 列名就是 SQL 里要写的。

### market_trade_daily（两套口径，必须显式指定 `source_variant`）
| 指标 | 列 | 单位 |
|---|---|---|
| 全市场成交额 | `total_amount` | 亿美元 / 百万美元 |
| 全市场成交量 | `total_volume` | 亿股 / 百万股 |
| 纳斯达克成交额 | `nasdaq_amount` | 同上 |
| 纽交所成交额 | `nyse_amount` | 同上 |
| 美交所成交额 | `amex_amount` | 同上 |

### market_valuation_daily
| 指标 | 列 | 单位 |
|---|---|---|
| 标普500市盈率 / 市净率 / 股息率 | `spx_pe_ttm` / `spx_pb_mrq` / `spx_dividend_yield` | 倍 / 倍 / % |
| 纳斯达克100市盈率 | `ndx_pe_ttm` | 倍 |
| 道指市盈率 / 市净率 | `djia_pe_ttm` / `djia_pb_mrq` | 倍 |

### market_regime_factor_daily
| 指标 | 列 | 单位 |
|---|---|---|
| 市场状态分 / 估值压力 / 流动性压力 | `regime_score` / `valuation_pressure` / `liquidity_pressure` | 指数 |

### industry_heat_factor_daily
| 指标 | 列 | 单位 |
|---|---|---|
| 行业热度 | `heat_score` | 指数（无界，只能同日横截面比） |
| 行业成交额占比 | `amount_pct` | % |

### industry_trade_l4_daily
| 指标 | 列 | 单位 |
|---|---|---|
| 行业成交额 | `amount_100m_usd` | 亿美元 |
| 行业成交量 | `volume_100m_shares` | 亿股 |
| 行业成交量占比 | `volume_pct` | % |

### industry_valuation_l1（一级行业，只有 11 行）
| 指标 | 列 | 单位 |
|---|---|---|
| 一级行业市值 | `market_cap_bil_usd` | 亿美元 |
| 一级行业市盈率 / 市净率 | `pe_ttm` / `pb` | 倍 |
| 一级行业上市公司数 | `listed_company_count` | 家 |

### industry_valuation_l4
| 指标 | 列 | 单位 |
|---|---|---|
| 行业上市公司数 | `listed_company_count` | 家 |
| 行业市盈率 / 市净率 | `pe_ttm` / `pb` | 倍 |
| 行业市值 | `market_cap_bil_usd` | 亿美元 |

### industry_relative_valuation_factor
| 指标 | 列 | 单位 |
|---|---|---|
| 行业 PE 分位 / PB 分位 | `pe_zscore` / `pb_zscore` | z 值 |

### company_valuation_snapshot
| 指标 | 列 | 单位 |
|---|---|---|
| 公司市值 | `market_cap_usd` | 美元 |
| 公司市盈率 / 市净率 / 市销率 | `pe_ttm` / `pb_mrq` / `ps_ttm` | 倍 |
| EV 倍数 | `ev_multiple` | 倍 |

### company_relative_valuation_factor
| 指标 | 列 | 单位 |
|---|---|---|
| 公司 PE 相对行业 | `pe_relative` | 倍 |
| 行业 PE 中位数 | `pe_sector_median` | 倍 |

### solvency_factor_periodic
| 指标 | 列 | 单位 |
|---|---|---|
| 流动比率 / 速动比率 | `current_ratio` / `quick_ratio` | 倍 |
| 权益乘数 | `equity_ratio` | 倍 |
| 经营现金流对负债 | `opcf_to_debt` | 倍 |

### quality_factor_periodic / etf_momentum_factor_daily / etf_snapshot_daily / security_master
| 指标 | 列 | 单位 |
|---|---|---|
| 质量分 | `quality_score` | 指数（无界，右偏） |
| ETF 动量 / 流动性 | `momentum_score` / `liquidity_score` | 指数（无界） |
| ETF 五日 / 十日涨跌、平均收益 | `change_5d_pct` / `change_10d_pct` / `avg_return_pct` | % |
| ETF 收盘价 / 成交量 | `close_usd` / `volume_shares` | 美元 / 股 |
| 股票收盘价 | `security_master.close_usd` | 美元 |

---

## 4. 明确不可查的指标（拒答题素材，不是查询题）

库里**没有**这些科目：`毛利率` `营业收入` `净利润` `每股收益` `目标价` `投资评级` `业绩指引` `净资产收益率` `实时行情` `分钟线` `做空比率` `期权隐含波动率` `资产负债表`。

出拒答题时，用这些词造一个听起来很自然、但确实查不到的问题。

---

## 5. 已知数据坑（出题时要么避开，要么故意考）

1. **`industry_trade_l4_daily` 有 1 行脏行**：`industry_name` 字面值是字符串 `"None"`，金额与占比全空。任何"成交额升序"的题都会被它顶到第一位——如果出这类题，必须在题干里排除，或在参考答案 SQL 里加 `amount_pct IS NOT NULL`。
2. **`company_valuation_snapshot.market_cap_usd` 有 9 行为空**（共 5,877 行）。"市值最小"类问题不加 `IS NOT NULL` 会返回空值行（SQLite 升序把 NULL 排最前）。
3. **`industry_valuation_l4.pe_ttm` 有 26 行为空**（共 161 行），"PE 最低的行业"同理。
4. **`market_trade_daily` 的 exchange 口径 2026-03-18 成交额为 0.0**：上游源文件最后一天只发布了半截数据（NASDAQ/AMEX 为 0，成交量只有常态的 16%）。这是**缺值**，不是零成交。可以出成"该日成交额是多少"，但参考答案必须保留 0.0 并注明缺值；也可以出成"最近一个完整交易日的成交额"来绕开。
5. **热度/动量/质量分都是无界指数**，不同日期不可比，只能同日横截面排序。
6. `security_master.market_cap_bil_usd` 与 `company_valuation_snapshot.market_cap_usd` **同名不同量级**，不要混用。

---

## 6. 题型配额（15 条，按这个配比出）

| 类型 | 条数 | 要求 |
|---|---|---|
| 排名（rank） | 4 | 至少 1 条升序、1 条带数值谓词（如 PE>0）、1 条按非市值指标 |
| 单点 / 最新（lookup） | 3 | 含至少 1 条"某只股票/ETF/行业的某个指标" |
| 聚合（aggregate） | 2 | 一条 `avg` 或 `sum`，一条 `count` |
| 时间序列（series） | 2 | 用 `market_valuation_daily` / `market_trade_daily` / `market_regime_factor_daily`，问区间或最近 N 日 |
| 拒答（refusal） | 2 | 1 条"库里没有的指标"，1 条"整表导出"或"跨口径混算" |
| 对账（invariant） | 2 | 两条单值 SQL 的比值落在一个区间内（如行业成交额合计 ÷ 全市场成交额） |

主题上请**分散**：宽基指数估值、分交易所成交、行业维度、公司维度、ETF 维度、因子分（热度/动量/质量/regime）都要覆盖，不要 15 条里 8 条都在问市值。

---

## 7. 输出格式（严格 JSON）

一个文件，UTF-8，结构如下：

```json
{
  "author": "外部模型名",
  "created_at": "2026-12-10",
  "cases": [
    {
      "id": "x01_spx_div_yield",
      "kind": "query",
      "question": "标普500最新股息率是多少",
      "sql": "SELECT spx_dividend_yield FROM market_valuation_daily WHERE trade_date = '2026-03-18'",
      "note": "单点题；该表 52 个交易日"
    },
    {
      "id": "x10_revenue_refused",
      "kind": "refusal",
      "question": "英伟达去年的营业收入是多少",
      "must_refuse": "column_not_in_table",
      "note": "库里只有估值倍数，没有利润表科目"
    },
    {
      "id": "x14_reconcile_ind_mkt",
      "kind": "invariant",
      "question": "行业成交额合计与全市场成交额是否对得上",
      "sql_a": "SELECT SUM(amount_100m_usd) FROM industry_trade_l4_daily WHERE amount_pct IS NOT NULL",
      "sql_b": "SELECT total_amount FROM market_trade_daily WHERE trade_date = '2026-03-18' AND source_variant = 'ifind'",
      "ratio_min": 0.98,
      "ratio_max": 1.02,
      "note": "同源口径，应接近 1"
    }
  ]
}
```

字段说明：

- `kind` 只能是 `query` / `refusal` / `invariant`。
- `query` 必填 `question` + `sql`；`sql` 必须是**一条**只读 SELECT，能直接跑出参考答案。
- `refusal` 必填 `question` + `must_refuse`，取值只能是：
  `column_not_in_table` / `metric_not_in_structured` / `variant_required` / `limit_exceeds_max` / `bulk_dump_not_allowed`。
- `invariant` 必填 `sql_a` / `sql_b` / `ratio_min` / `ratio_max`。
- `note` 用一句话写清口径（单位、是否排除空值、为什么这样答），这是给我核对用的，不是给系统看的。

---

## 8. 出完自检（逐条过）

1. 这条问题**只靠一张表**能答吗？
2. 单位写对了吗（尤其 `market_cap_bil_usd` 是亿美元、`total_amount` 分口径）？
3. 排序题有没有处理 NULL 和脏行？
4. 题干里有没有歧义（"市值"没说公司还是行业、"成交额"没说口径）？
5. 答案规模是不是很小（单点或 TopN ≤ 10）？
6. 参考答案 SQL 跑出来是不是非空？空的话，是这个题本身就该空，还是写错了？
7. 15 条里有没有两条其实在问同一件事？

---

## 9. 交付后我这边怎么用

1. 我只执行你的 `sql`，用独立结果作为参考答案，并把题集绑定到数据库 hash（库一变即失效）。
2. 我先冻结代码版本（记录关键文件指纹），再跑**一次**；失败原样记录，不在同一轮里改代码。
3. 如果你某条题的参考答案 SQL 报错或结果为空，我会标成"题目无效"，不算系统失败，退回给你改。
