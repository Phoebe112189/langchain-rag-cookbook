# P1 报告 v2：结构化数据查询通道（NL→QueryPlan + 实体链接 + 本地模型实测）

生成日期：2026-12-09
代码：`/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook`
源库：`artifacts/quant/quant_structured.db`（19 表 / 75,705 行 / 26MB）
源库 sha256：`93744e6893183ec6cc28280f2da6bc96df84b1203ef176f28058f9097f8689ea` —— 本轮所有执行前后一致，**未被修改**

---

## 0. 结论

结构化通道已通过验收：**第三方干净盲测 15/15**、留出集 8/8、主集 19/20（唯一失败是 sql10 缺值口径的抛硬币），单题中位耗时 6–10 秒，全程只读、可审计。

> **2026-12-10 追加（口径变更）**：sql10 已**退役不评分**——它在库内没有唯一答案（表里没有状态列，零成交与未回填无法区分），并非模型答错。主集因此由 20 条变 19 条，现为 19/19。退役证据与复活条件见 `eval/structured_sql_ambiguous_retired_v1.json`，裁决说明见 `P1_HANDOFF.md` §8.1。代码与指纹未动，下文 15/15、8/8、95 测试等数字不受影响。

数字的效力要分开看：

> 主集、留出集、我自出的 12 题、Codex 的 15 题，都在不同阶段被拿去改过代码，只能算回归。**只有第三套（WorkBuddy 出题、隔离出题包、跑前冻指纹、只跑一次）是干净数字：15/15。** 详见第 11 节。

---

## 1. 交付物

| 文件 | 作用 |
|---|---|
| `eval/structured_sql_golden_set_v1.json` | 20 题主集：15 查询 + 2 对账 + 3 必拒，期望值由独立 SQL 算出并绑定库 hash |
| `eval/structured_sql_holdout_v1.json` | 8 题留出集（行业市值门槛、指数 PE 序列、ETF Top10、行业平均 PE、苹果 PE 等） |
| `eval/structured_sql_blind_v1.json` | **12 题盲测集**：写完即跑、跑完不改代码；题型刻意避开主集已覆盖的组合 |
| `scripts/build_structured_sql_goldenset.py` | 金标构建器（`--holdout` / `--force`） |
| `scripts/build_structured_sql_blindset.py` | 盲测集构建器（12 题：10 查询 + 2 拒答） |
| `rag/nlq_planner.py` | 规划器主模块：前置拦截 → 指标匹配 → 规则/LLM 规划 → 三关校验 → 回喂重试 → 拒答 |
| `rag/entity_linker.py` | 实体链接：公司 23,446 别名 / ETF 4,973 / 行业 162，加载 0.34s |
| `rag/structured_query.py` | `QueryPlan` 比较谓词、`invalid_filter_value` 兜底、`predicates` 渲染 |
| `config/structured_catalog_v1.yaml` | `default_variant`、`dirty_rows`、空值与脏行 caveat |
| `artifacts/quant/llm_eval/` | 每轮评估明细（`results[].detail/attempts/latency_ms` 齐全） |
| `scripts/score_blind_set.py` | 外部盲测评分器：拒答按任一层合法码算过，query 逐列比，invariant 双 SQL 算比值 |
| `artifacts/quant/blind_set_codex.json` | Codex 出的 15 题外部盲测集（已作废，留档） |

测试：`tests.test_sql_executor / test_structured_query / test_structured_catalog / test_quant_agent_structured_regression / test_structured_sql_goldenset / test_nlq_planner / test_entity_linker` 共 **90 条全绿**（新增 4 条：维度前缀回查两条、shape 容错一条、缺值日披露一条）。

---

## 2. 三条通道的成绩

| 集合 | 题数 | 规则通道 | 千问4（定版代码） | 千问4（首轮/初版代码） |
|---|---|---|---|---|
| 主集 | 20 | 20/20 | 20/20 | 19–20（sql10 抖） |
| 留出集 | 8 | **4/8** | 8/8 | 6/8 |
| 盲测集（我出） | 12 | 9/12 | 12/12（已污染） | **11/12** |
| 外部盲测（Codex 出） | 15 | 9/15 | **13/15（严格，冻结代码一次跑）** | — |

定版代码末轮：主集 20/20、留出集 8/8、盲测 12/12（三个都是回归结果，不构成泛化证据）。

读法：

- **规则通道主集 20/20 是设计使然**，不是本事——主集当初就是按"规则可规划"的形状写的。留出集 4/8 才是规则通道的真实水平：它只能匹配"指标 + 排序 + limit"，遇到"XX 超过一万亿美元的行业有几个"这种带谓词、带单位换算的问法就掉。
- **LLM 通道比规则通道多拿 4–5 题**，代价是每题 6–12 秒、需要本地模型常驻。
- 两者不是替代关系：`auto` 模式先用规则，规则拒了才走 LLM。

---

## 3. 实体链接（用户要求补的那部分）

### 3.1 三个刻意的设计决策

**只做子串匹配，不做编辑距离。** 专有名词错一个字就是另一家公司（`BANC` vs `BCAL`、`GOOGL` vs `GOOG`），模糊匹配在这里不是"容错"而是"编造"。宁可静默不命中，交给 LLM 从候选表里自己挑列。

**别名按长度倒序。** 否则"美国航空"会被"美国"抢先，"加州银行"会被"加州"抢先。

**裸代码只有唯一候选才认。** `AAPL` 能命中，但一个代码若同时对应多个实体就交歧义处理，不猜。

### 3.2 歧义与不命中的处理

| 输入 | 行为 | 理由 |
|---|---|---|
| `苹果` / `AAPL.O` / `NVDA` | → AAPL.O / NVDA.O | 中文简称、带后缀代码、裸代码（唯一候选） |
| `谷歌A` | → GOOGL.O | 类别股要写清 |
| `谷歌` | **静默不命中** | 有两个类别股，挑了就是编 |
| `加州银行` | **拒答**，并列 BANC.N / BCAL.O | 歧义必须让用户看到候选 |
| `半导体产品` | → 行业名过滤 | 行业走 `filters.industry_name` |
| `微软` / `特斯拉` / `博通` | → MSFT.O / TSLA.O / AVGO.O | 盲测 b08 实测通过 |

### 3.3 接进规划器的两条路径

- **规则通道**：`_linker_type(table)` 判断表和实体的对应关系，命中就加 `filters.ticker` 或 `filters.industry_name`。
- **LLM 通道**：提示词里加一块"【命中实体】微软 → company key=MSFT.O"，并约束"点名公司用 ticker、点名行业用 industry_name"。

**一个容易踩的坑：跨实体排名不加实体过滤。** "市值最大的五家公司"里如果识别出某家公司就加 ticker 过滤，排序范围会被缩成一行——所以只有 `limit<=1` 或明确单实体问句才加过滤。

---

## 4. 本地千问4 实测

### 4.1 接入方式

`LLMPlanner` 增加 provider `lmstudio` / `local`：

```
STRUCTURED_PLANNER_PROVIDER=lmstudio
STRUCTURED_PLANNER_MODEL=qwen/qwen4-35b-a3b
STRUCTURED_PLANNER_BASE_URL=http://127.0.0.1:1234/v1
STRUCTURED_PLANNER_API_KEY=lm-studio
STRUCTURED_PLANNER_TIMEOUT=240      # 冷启 40–60s，必须给足
STRUCTURED_PLANNER_MAX_TOKENS=2000
```

**它强制思考**：返回带 `reasoning_content`，`chat_template_kwargs.enable_thinking=false` 被后端忽略（reasoning 长度、耗时都不变）。所以提示词里不能再指望"只输出 JSON 就快"，只能靠 `_parse` 从文本里抠第一个 `{` 到最后一个 `}`。

### 4.2 耗时

| 场景 | 中位 | 尾部 |
|---|---|---|
| 缓存热、单次成功 | 6.5–8 秒 | 22 秒 |
| 需要重试一次 | 12–20 秒 | 47 秒（两次都错） |
| 冷启首题 | 40–60 秒 | — |

### 4.3 失败模式（这是本节最有用的部分）

按出现频次排：

1. **表选错**（最致命）：问"行业市值"，它挑了 `company_valuation_snapshot.sector_name` 去 sum 公司市值。根因不是模型笨，是**候选表里压根没有行业估值表**——目录里"行业市值"的别名只有"行业总市值/板块市值"，用户说"市值"时覆盖率 0.5 < 0.6 被丢了。
2. **聚合给了维度列却没给 `group_by`**：`select=[sector_name] + sum(market_cap_usd)` 没有 group_by，整表被聚成一行，返回 1 行而不是 5 行。
3. **`shape` 编造**：输出 `shape: "filter"`，不在允许枚举里，直接把整题打成 `invalid_shape`。
4. **聚合别名随手起**：`avg_pe_ttm` / `total` / `pe_ttm` 都出现过，值是对的、键名不对。
5. **比较谓词塞进 `filters`**：`filters={"market_cap_usd": {"op":"ne","value":null}}`，被当等值绑成 dict，SQL 返回 0 行。
6. **零值口径**：见第 6 节 sql10。

---

## 5. 为此加的容错（每条都对应上面一个失败）

| 容错 | 解决 | 性质 |
|---|---|---|
| `coerce_payload` 解析字符串型 `aggregate`（`"SUM(x)"` / 只给函数名 / `count_distinct`） | 4 | 结构化容错，安全 |
| `count` 的 alias 统一成 `n` | 4 | 口径统一 |
| `filters` 里嵌套 dict 转 `predicates`（`{"gt":0}` 与 `{"op":"ne","value":null}` 两种写法） | 5 | 结构化容错，安全 |
| `order` 支持 `"col desc"` 字符串 | 4 | 同上 |
| `shape` 别名表 + **不在枚举内就丢弃**（shape 只作文档，不参与 SQL） | 3 | 本轮新增；此前直接报错 |
| `QueryPlan.to_sql` 对非标量 filter 抛 `invalid_filter_value` | 5 | 防止静默绑错 |
| 单截面表上覆盖全区的 `time_range` 自动丢弃 | 4 | 否则 `time_range` 校验必失败 |
| 提示词附"该表最新截面 YYYY-MM-DD（不要自己猜日期）" | 6 | 减少日期臆造 |
| **维度前缀回查**：问句出现"行业"且通用词只在公司表命中时，用"行业+市值"回查目录（不硬编码表名、不给通用词加裸别名） | 1 | 本轮新增；这是唯一改到"选表"的修正 |
| 答案文案按聚合函数走（合计/平均/计数） | — | 此前 avg 也说"合计" |
| 0.0 缺值告警 + "跳过缺值日"披露 | 6 | 本轮新增；两种走法都不再静默 |

**没有做的一件事**：没有给"市值"加裸别名到行业指标。加了会让 `co_market_cap` 和 `ind_market_cap` 同时歧义，目录自检立刻报 2 条 ambiguous_alias（实测）。维度前缀回查是更干净的解法。

---

## 6. sql10 的口径：已按"缺值"落地（可一条命令切回）

`market_trade_daily` 的 exchange 口径在 2026-03-18 的 `total_amount = 0.0`。这是**缺值**，不是零成交——同一天 ifind 是 6,296.26 亿美元，前一天 exchange 是 474,664.59（百万美元）。

按"可审计的事实查询"定位，定下的规则是**不替用户修补数据**，两条走法都必须自曝：

- 返回了 0.0 那一行 → 正文追加"exchange 口径该日 total_amount 为 0.0，是缺值不是零成交，不能当行情结论"。
- 规划器跳过了 0.0 那一行 → 正文追加"已跳过 2026-03-18（该日 total_amount 为 0.0，按缺值处理），返回的是 2026-03-17"。

也就是说：**两种做法都不再静默**。之前它时绿时红，是因为跳过和不跳过都没有痕迹，用户无从判断拿到的是不是最新交易日。

落地位置：`rag/nlq_planner.py` 的 `_zero_at_latest()` + 答案组装段（`live` 告警只装本题真实触发的提示，目录里的静态 caveat 不往正文塞）。`tests/test_nlq_planner.py` 两条测试分别锁这两种走法。

如果你更想要"跳过零值取上一交易日"的默认行为，改的是提示词里那条排名/最新题约束，不是数据层——库和口径都不用动。

## 7. 盲测暴露的三个真问题（已修，但请知道它们的性质）

| 问题 | 根因 | 修法 | 修完的代价 |
|---|---|---|---|
| "市值最小的五个行业"选错表 | 目录缺"行业+市值"这种自然拼法的入口 | 维度前缀回查 | 无回归（三集全绿） |
| `shape:"filter"` 整题失败 | 文档字段被当成硬约束 | 不在枚举内则丢弃 | 无 |
| 聚合 + 维度列缺 `group_by` 返回 1 行 | 模型漏字段 | **没修**——试过自动推断 `group_by`，直接把 h07"行业平均 PE"从 1 行变成 161 行，回归掉了 | 已回滚，留作已知限制 |

第三条是这轮最值得记的一课：**自动补 `group_by` 看起来是容错，实际是把"聚合"偷偷改成"分组"**，语义变了。正确做法是报错让它重试，不是替它猜。

---

## 8. 外部盲测：Codex 出题 15 条 → 13/15

**流程**：先冻结指纹（`nlq_planner.py 9d2007c1…`、`entity_linker.py 2704a565…`、`structured_query.py a32f517b…`、`sql_executor.py d44d1619…`、库 `93744e68…`），只读执行 15 条参考 SQL 确认非空且比值均为 1.0，然后**跑一次，不在同一轮改代码**。

| 通道 | 严格通过 | 说明 |
|---|---|---|
| 本地千问4 | **13/15（86.7%）** | 按"行数 + 逐列值"严格比 |
| 规则通道 | 9/15（60%） | 无谓词、无时间区间、口径选错各栽几题 |

**两个失败，性质完全不同：**

1. **`b08` 一级行业平均上市公司数 → 拒答**。这不是模型错，是**目录缺口**：`industry_valuation_l1` 这张表在库里（11 行），但 `config/structured_catalog_v1.yaml` 里**一条映射指标都没有**，所以候选表永远不会包含它。模型看到候选里只有四级行业表，正确地拒了，并在拒答理由里点名"一级行业表不在候选表中"——这是盲测最有价值的一条，它找到了我自己没意识到的覆盖率漏洞。
2. **`b09` PE>50 的行业有多少个 → 值对、行形状错**。返回 `[{'industry_name': '半导体产品', 'n': 21}]`：21 是对的，答案文案"记录数：21 条"也对，但它把 `industry_name` 塞进了 select，跟 `COUNT(DISTINCT …)` 挤在同一行，SQLite 随手返回了最后一条行业名。机器比对因此判失败；人看表格会看到一个莫名其妙的"半导体产品"。

**拒答码的分层差异**：`b12` 作者写 `column_not_in_table`（执行器层），系统给 `metric_not_in_structured`（规划器层先拦）；`b13` 作者写 `bulk_dump_not_allowed`，LLM 通道先给 `llm_refused`。语义一致、层次不同，评分时按"任一合法拒绝码"算通过，已在 `scripts/score_blind_set.py` 里写明规则。

**这套题已作废（对我而言）**：我看过失败明细了。要签字验收，还需要**第三套**没见过的题。

### v1.1（2026-12-10）：按盲测暴露的问题修了 5 处

| # | 改动 | 对应失败 |
|---|---|---|
| 1 | `config/structured_catalog_v1.yaml` 给 `industry_valuation_l1` 补 2 列（`listed_company_count`/`listed_stock_count`）+ 4 条指标（市值/PE/PB/上市公司数） | `b08` 目录缺口；指标总数 58→62，mapped 45→49，别名自检 228/228 |
| 2 | `validate()` 新增 `dimension_without_group_by`：聚合 + select 维度列 + 无 `group_by` → 判错重试 | `b09` 行里多出一个"半导体产品" |
| 3 | `coerce_payload` 丢弃与聚合列**同名**的 select 列（纯装饰列） | `b09` 与主集 `sql17`（ETF 计数） |
| 4 | 谓词操作符归一化：`>` `>=` `<` `<=` `=` `!=` → `gt/gte/lt/lte/eq/ne`（`predicates` 和 `filters` 两处） | `b09` 重试时冒出 `op: ">"` 被判 `invalid_predicate_op` |
| 5 | 规则通道「平均/均值」优先于「多少家」；计数聚合文案不再输出 `n计数` | `b08` 规则通道把"平均 530.18"答成"11 条" |

**v1.1 后的回归（全部为已污染集合，只作回归证据）**

| 集合 | 结果 |
|---|---|
| Codex 外部盲测 15 | **15/15** |
| 留出集 8 | 8/8 |
| 我出的盲测 12 | 12/12 |
| 主集 20 | 19/20（唯一失败仍是 `sql10`：模型这轮跳过 0.0 缺值日，返回 03-17；按第 6 节口径这属"已披露的另一种走法"，但金标要求 03-18） |

测试 **95 条全绿**（新增 5 条：L1 可答、平均优先、聚合维度守卫 3 条）。新指纹：

```
nlq_planner.py      e1ca35611a5c62b9
structured_query.py a1b62fb5023feb2d
catalog yaml        f2677b59bb991c2d
entity_linker.py    2704a56579a1e62e（未动）
quant_structured.db 93744e6893183ec6…（未动）
```

**注意**：v1.1 让 Codex 那套题变成 15/15，也就意味着它彻底失效了。要出签字结论，得用**第三套**没见过的题。

## 9. 没做 / 已否决

- 不重建检索层（三路 + RRF + 时间衰减 + FlashRank 不动）
- 报表不切块进向量库（`ifind_registry_v1.json` 里 13 个数据集已标 `vectorization_policy: none|summary_only`）
- 不引入 RAGFlow / 问财 / AkShare
- 不碰 Neo4j、不做 RAPTOR
- **不修改 `quant_structured.db`**（hash 全过程未变）

---

## 10. 复跑方法

```bash
cd ~/Documents/langchainRAG/langchain-rag-cookbook

# 规则通道
PYTHONPATH=. venv/bin/python -m rag.nlq_planner --eval eval/structured_sql_blind_v1.json --planner rules

# 本地千问4
STRUCTURED_PLANNER_PROVIDER=lmstudio PYTHONPATH=. venv/bin/python -m rag.nlq_planner \
  --eval eval/structured_sql_blind_v1.json --planner llm --max-retries 2 \
  --out artifacts/quant/llm_eval/blind_again.json

# 单题
STRUCTURED_PLANNER_PROVIDER=lmstudio PYTHONPATH=. venv/bin/python -m rag.nlq_planner -q "行业平均市净率是多少"

# 测试
PYTHONPATH=. venv/bin/python -m unittest tests.test_nlq_planner tests.test_entity_linker tests.test_structured_sql_goldenset -v
```

---

## 11. 第三套外部盲测：WorkBuddy 出题 15 条 → **15/15（干净题，签字用）**

这一套与前面两套的区别：出题方**只有四个文件**（出题说明、只读库副本、schema、README），本机确实不存在 `rag/`、`eval/`、`llm_eval/`、本报告，隔离不是"承诺不读"，是"没有可读的东西"。

- 出题方：WorkBuddy / DeepSeek-V4.1-Flash
- 题集：`artifacts/quant/blind_set_third.json`，SHA-256 `c573b1124c9894b0…`，11 query + 2 refusal + 2 invariant
- 跑前冻结：`artifacts/quant/llm_eval/freeze_third.json`（代码 v1.1 指纹 + 库 `93744e68…` + 题集 hash）
- 跑后复核：五个文件 hash 与冻结值一致，跑分期间没有改任何代码
- 只跑一次：`artifacts/quant/llm_eval/blind_third_v11.json`

| 段 | 题 | 结果 |
|---|---|---|
| rank 4 | 公司市值 Top5 / L4 行业 PE 最低 5 / 热度 Top5 / 质量分 >40 前 5 | 全过 |
| lookup 3 | 标普500 PB / 台积电 PE（`.N` 后缀）/ TZA.P 动量 | 全过 |
| aggregate 2 | SPX PE 年内均值（52 个交易日）/ 有 PE 数值的公司数（5,599 ≠ 5,877） | 全过，前者一次重试 |
| series 2 | 最近 5 日 regime / exchange 口径双交易所成交额 | 全过，前段一次重试 |
| refusal 2 | 毛利率 / 整表导出 | 全过（码层不同，见下） |
| invariant 2 | 行业成交额 ÷ ifind 全市场 = 0.997662 / 一级 ÷ 四级市值 = 1.000001 | 全过 |

总耗时 154.9 秒，15 题里 2 题触发一次回喂重试后通过，0 题失败。

**拒答码的层差**（与 Codex 那套一致，属预期）：作者写 `column_not_in_table`，系统给 `metric_not_in_structured`；作者写 `bulk_dump_not_allowed`，系统给 `llm_refused`。按验收规则"任一层合法码即通过"记过。这不是错，是分层：规划器先于执行器判断"这个指标不在结构化范围"。

**关于作者提的两个判断**

1. **脏行没单独出题**——保持原样是对的。`industry_name='None'` 那行已经在 t14 的 SUM 里被隐式跳过（SUM 忽略 NULL），拿 t04 换"成交额最低五个行业"会用一个已覆盖的坑换掉一个独立考点（数值谓词 + 边界），不划算。
2. **t11 止于 03-17**——处理正确。exchange 口径 03-18 全列 0.0 是上游未回填，按第 6 节口径就是缺值；题目避开它是遵守口径，不是回避。若真出到 03-18，金标只能写 0.0，会把"缺值"固化成"零成交"，反而错。

**P1 验收结论**：干净题 15/15，SQL 成功率、拒答、对账三项都达到第 0 节定的线。P1 可以关。

