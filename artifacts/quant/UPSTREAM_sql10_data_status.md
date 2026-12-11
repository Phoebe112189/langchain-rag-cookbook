# 上游需求单：给 `market_trade_daily` 加 `data_status`

- 提出方：结构化查询通道（P1）
- 受理方：数据层 / ThetaData 与 iFinD 导出侧（Claude 工作流）
- 日期：2026-12-10
- 关联：`eval/structured_sql_ambiguous_retired_v1.json`、`artifacts/quant/P1_HANDOFF.md` §8.1

## 1. 一句话

`market_trade_daily` 只有 `total_amount`，没有状态列，导致"零成交"和"未回填缺值"在表里完全同形。查询层无法判断，只能退役相关题。请在数据层补一个状态列，查询层不猜。

## 2. 现象与证据

| 日期 | variant | total_amount | total_volume | 判定 |
|---|---|---|---|---|
| 2026-03-18 | exchange | **0.0** | 1,701.29 | **未回填缺值**（量为前一日 16.8%，钱没了量还在） |
| 2026-03-17 | exchange | 474,664.59 | 10,133.75 | 正常 |
| 2026-03-18 | ifind | 6,296.26 | 149.54 | 正常（同日另一口径完整，反证 exchange 那天没回填） |
| 2021-05-31 | ifind | 0.0 | 0.91 | 休市真零（阵亡将士纪念日，量为常态 0.01%） |
| 2024-03-29 | ifind | 0.0 | 1.48 | 休市真零（耶稣受难日） |

源文件导出日停在 260319，最后一天未回填；同日 ifind 口径完整。

## 3. 要求

### 3.1 必做

在 `market_trade_daily` 增加列 `data_status TEXT NOT NULL`，取值限定：

- `present` — 正常回填
- `verified_zero` — 已核实的真零（休市等）
- `not_backfilled` — 源文件未回填，数值不可用

**不许**用 `total_amount = 0.0` 推断状态，也不许把 `not_backfilled` 写成 0 参与统计。

### 3.2 判定规则（已验证可用）

同 `(trade_date, source_variant)` 下比较 `total_volume` 与前 5 个交易日的中位数：

- `volume < 5% × median` → `verified_zero`（真休市）
- 否则若 `total_amount` 缺失或为 0 → `not_backfilled`
- 其余 → `present`

两个已知真零日与 03-18 在该规则下判定正确，可当回归用例。

### 3.3 禁止

- **不得就地改库值**：`quant_structured.db` 的 SHA-256 是冻结基线、金标题集、审计链共同的锚点。改列属于 schema 变更，必须走重建 + 重冻结流程，不能 `UPDATE`。
- 不得回填 03-18 的成交额（没有源数据就是没有，宁标状态不造数）。
- 不得改动 `quant_structured.db` 以外的任何查询层文件（`rag/` 五个文件已冻结，见 P1 交接文档 §2）。

## 4. 落地后本通道要做的（不是数据层的事）

1. 重建库 → 更新 `artifacts/quant/baseline_20261209/manifest.json` 与题集里的 `db_sha256`（`eval/structured_sql_golden_set_v1.json`、`holdout`、`blind` 三处都有 pin）。
2. 加目录映射：`total_amount` 默认过滤 `data_status != 'not_backfilled'`，命中则必须在答案正文披露该日状态。
3. 按 `eval/structured_sql_ambiguous_retired_v1.json` 的 `replacement_after_fix` 把 sql10 复活成一条唯一金标的题。
4. **重签提醒**：库一变，第三套外部题的 15/15 也失去可比性（虽然该题集不涉及 03-18，但 db_sha256 变了）。若要做对外签字，必须在新库上重新出题、重新冻结、只跑一次。

## 5. 验收

- `SELECT data_status, COUNT(*) FROM market_trade_daily GROUP BY 1` 三种取值分布合理，`present` 占绝大多数。
- 03-18 exchange 必须是 `not_backfilled`，2021-05-31 与 2024-03-29 必须是 `verified_zero`。
- 新库 SHA-256 与旧库不同，且新基线 manifest 记录新值。
