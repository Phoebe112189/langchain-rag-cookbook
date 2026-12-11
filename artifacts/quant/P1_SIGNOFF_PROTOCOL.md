# 对外签字规范（结构化查询通道）

- 版本：v1，2026-12-10
- 适用：任何要把本通道的成绩拿给外部（客户、上级、评审、投资方）看的场合
- 一句话：**只有"没人改过代码之前出、跑前冻指纹、只跑一次"的那套题，才配叫签字依据。**

## 1. 现在可以对外说什么

| 可以声明 | 依据 | 注意 |
|---|---|---|
| 第三方隔离盲测 15/15 | `artifacts/quant/llm_eval/blind_third_v11.json`、`freeze_third.json` | 必须同时说明：出题方只拿到四个文件（出题说明、只读库副本、schema、README），跑前冻结、只跑一次 |
| 留出集 8/8 | `eval/structured_sql_holdout_v1.json` | 回归性质，别单独当验收 |
| 主集 19/19 | `eval/structured_sql_golden_set_v1.json`、`llm_eval/main_v11c_no_sql10.json` | 是 19 不是 20；sql10 已退役，理由见退役记录 |
| 95 条测试全绿 | `tests/` 七个模块 | 代码行为测试，不等于端到端准确率 |
| 对账一致 | t14 = 0.997662、t15 = 1.000001 | 行业成交额 ÷ ifind 全市场、L1 市值 ÷ L4 市值 |
| 只读可审计 | `artifacts/quant/structured_sql_audit.jsonl`、三道 AST 门禁 | 强调"执行器只以只读方式打开库" |

## 2. 不可以对外说什么

- **"主集 20/20"**——sql10 退役后是 19 条，任何 20 开头的说法都是把不唯一的问题洗成通过。
- **"准确率 100%"**——15/15 是 15 题样本，不是总体准确率。要说"15 题隔离盲测全过"。
- **引用已被污染的题集当新结论**：主集、留出集、自出 12、Codex 15，都是在看过失败明细后改过代码的，只能当回归。
- **暗示能力边界之外的支持**：不支持 JOIN / 子查询 / 窗口函数；只支持单表 SELECT + 谓词 + 聚合 + 分组 + 排序。
- **把缺值当零**：03-18 exchange 的 0.0 是缺值，不能作为"零成交"结论外发。

## 3. 一次签字怎么跑

1. **出题隔离**：把 `artifacts/quant/blind_kit/`（四个文件）单独给对方，不给 `rag/`、`eval/`、`llm_eval/`、任何报告。
2. **冻结**：生成 `freeze_<set>.json`，至少覆盖 `artifacts/quant/quant_structured.db`、五个代码文件、目录 yaml、题集、`scripts/score_blind_set.py`。
3. **只跑一次**：`STRUCTURED_PLANNER_PROVIDER=lmstudio ... python scripts/score_blind_set.py <题集> --out <明细>`。
4. **失败原样贴**：跑挂了不许"顺手修一下再跑"，那一轮直接作废。
5. **跑后复核**：重算八个 hash，与 freeze 文件逐条比对，结果写进明细。
6. **归档**：结果 + freeze + 题集一起进 `artifacts/quant/llm_eval/`，并在交接文档登记。

## 4. 什么会让签字失效

任何一条发生，旧签字即作废，要重新出题：

- 改 `rag/nlq_planner.py`、`entity_linker.py`、`structured_query.py`、`sql_executor.py`、`structured_catalog.py`
- 改 `config/structured_catalog_v1.yaml`
- 改 `scripts/score_blind_set.py`（评分口径变了）
- 重建或改动 `quant_structured.db`（**包括上游加 `data_status` 列**）
- 改题集本身

只是改文档、加测试、改报告，不影响签字效力。

## 5. 第四套题的要求（还没出）

- 规模：20 条左右，query / invariant / refusal 三类都要有，refusal 至少 3 条。
- 覆盖：单表聚合、分组、排名、序列、最新截面、跨口径对账、越界拒答、整表 dump 拒答。
- 金标：每题必须附独立 SQL（不复用规划器的 plan），并对 `db_sha256` 打 pin。
- 出题方不得接触本仓库任何代码与历史失败明细。

## 6. 路由层要签字的话（第 3 步的前置）

现在没有路由题集。若要对外说"结构化问题走 SQL、文本问题走向量/图谱"这条分流是准的，需要单独出一套：

- 20–30 条问句，标注期望通道（structured / vector / graph / refuse），跨通道混合问句单列。
- 判对标准：通道选择正确 + 结构化通道的答案通过对应 SQL 金标。
- 与 SQL 题集分开归档，别混在一个 15/15 里。

## 7. 归档约定

签字版本建议打 tag：`signoff/p1-<YYYYMMDD>`，tag 指向冻结时的提交，并在 `P1_HANDOFF.md` §5 登记。没有 tag 的"15/15"只算自测。
