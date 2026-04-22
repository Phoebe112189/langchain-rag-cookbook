---
eid: 325c84bbf7386309d8920bdff1bc21999a6396fa
research_type: T2
priority: 5
is_stale: true
strategic_alert: false
topic_tags: ["us_macro", "strategy", "ai_supplychain"]
---
Snowflake重大蝶变：从数仓到一站式数据-AI-应用平台？


### Snowflake 在 2025 年的 AI 攻势进入“快节奏迭代 + 生态扩张”双轮驱动阶段，核心目标是把 **AI Data Cloud** 做成“一站式数据-AI-应用平台”。在新任 CEO Sridhar Ramaswamy 的推动下，年初以来公司股价已累计上涨接近50%，市场也持续将持续推出的 AI 功能视为主要催化剂。

### 去年公司底部的时候，我也写过一篇文章，具体参见[Snowflake归来](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484699&idx=1&sn=369ed8b3dcd18e5c50f04f041e80bdba&scene=21#wechat_redirect)。

* * *

snowflake 六月的Summit 2025 又有了一系列围绕AI应用的重磅产品发布：
---------------------------------------------


_Snowflake 正在把 “管理 AI 像管理数据一样简单” 作为明确北极星，把 Agentic 工作流当作杀手级场景来做深耕。_

* * *

### 1️⃣Agentic AI：让 AI 从回答问题跳到直接帮你“干活”


*   **Stateful**：每个 Agent 维护对话状态 + Memory Table；

*   **可扩展**：通过 Snowpark Container 可挂载 Python/Rust runtime 执行自定义工具；

*   **治理统一**：Agent、SQL、LLM 调用都接受相同 RBAC/监控。


过去我们用 LLM 大多是问答，如今 **Snowflake Intelligence**（很快开放公测）、**Data Science Agent**（内测中）、**Cortex AISQL**（已公测）再加上即将 GA 的 **AI Observability**，把**模型 → 数据管线 → 触发执行**串成闭环。

过去我们用 LLM 大多是问答，如今 Snowflake Intelligence（很快开放公测）、Data Science Agent（内测中）、Cortex AISQL（已公测）再加上即将 GA 的 AI Observability，把模型 → 数据管线 → 触发执行串成闭环。

*   你写一条 SQL，就能调多模态大模型，输出决策并自动写回表。

*   百万仓库开发者不必学新 DSL，照写 SQL 就行——从“问”升级到“决策‑执行”一体。


### 2️⃣ 数据工程：搬数据、治数据，一次到位

*   **Openflow** 已在 AWS 全量 GA；

*   **dbt Projects on Snowflake** 进入公测；

*   Iceberg 侧把 **Linked DB / Dynamic Table / MOR** 一并补齐。
    原来团队要 NiFi、Kafka、Glue、dbt、各种格式治理工具一大堆；现在 **NiFi 生态 + 数百连接器** 都接进来，“一站式 ETL”。Iceberg 也从建表到版本管理到删改查都打通，兼容各种引擎，互操作不再是痛点。


* * *

###

### 3️⃣ 分析 & 迁移：BI 语义统一，旧仓库迁起来

*   **Semantic Views**（公测）帮你把指标定义下沉到仓里，度量层不再只挂在 BI 工具头上；

*   **Std Warehouse Gen2** GA 后算力‑成本比提升到 2.1×；

*   **SnowConvert AI** 免费开放，自动把旧脚本转换、校验。
    效果是：LLM、BI、Metric Store 全部看同一套“语义真理表”，结果对齐；搬老 Teradata/Oracle 到 Snowflake 时，风险和人力都大降。


* * *

###

### 4️⃣ 生态协作：外部知识、Agent、模型随插随用

*   **Cortex Knowledge Extensions** 已 GA，可一键把新闻、代码、专利等外部内容挂进来；

*   **Semantic Model Sharing**（私测）让度量模型也能分享复用；

*   **Agentic Native Apps** 上到 Marketplace，ISV 打包自己的 Agent 就能直接卖。
    简言之，拉外部数据、卖能力，都像装插件一样自然。


* * *

###

### 5️⃣ 平台底座：算力弹性、治理可视、安全拉满

*   **Adaptive Compute / Adaptive Warehouse**（私测）会根据负载自动扩缩、智能路由，让底层基础设施“隐形”；

*   **Horizon Catalog** 把发现范围扩到外湖，跨库、跨湖都能搜；

*   **Trust Center & Trail** 新增 MFA、密码管控、全栈可观测，安全与合规更透明。
    一句话：用多少、花多少，看得见、控得住，还更放心。


这 5 大块升级一个核心目的：**把“数据 + AI + 执行”织成闭环，并让治理与成本自适应隐藏在背后**。开发者门槛降低，业务团队体验更流畅，安全合规同步加固——才是真正的“Data Cloud 2.0”。通过“收并购 + ISV 合作”双管齐下，Snowflake 试图把自家 Cortex Agent API 变成 SaaS/ISV 的默认嵌入式 AI 层。

* * *

所以，我们可以继续看到snowflake的系列蜕变：
--------------------------

*   **平台层面**：Snowflake 已从“数据仓库”蜕变为“AI Agent 云”，Cortex + AISQL 让 SQL 成为多模态 AI DSL。

*   **生态层面**：通过收购 Crunchy Data + 合作 Acxiom/MindBridge，铺设“Agentic 应用市场”护城河。

*   **指标层面**：迭代节奏快、ARR 加速回升，但必须守住供应链与成本曲线。


**Snowflake 平台迈向 “AI Agent Cloud” 的技术脉络是怎样的？**

**接下来具体参开深度分析。**

* * *

### 何谓 “AI Agent Cloud”？核心：从“把数据拉出仓库→模型推理→再写回”转变为 “模型与 Agent 原生驻留仓库内，一行 SQL 即端到端完成推理 + 写结果”。

* * *


### Cortex：把 LLM 调度、扩缩、费用打包托管

1.  **统一执行层**：查询规划器可在同一 DAG 中混编 SQL 运算符与 LLM 调用；内置 _Adaptive Compute_ 动态切分 GPU/CPU 负载，降低峰值成本。

2.  **安全治理**：调用 LLM 时沿用 Snowflake 已有的 Row Access Policy、Tag-based Masking，全程加密落审计；满足 SOC2/ISO/GDPR。

3.  **可观测性**：新引入 AI Observability（Latency、Cost、Toxicity）视图，便于 SLO 追踪与 Guardrail 策略。


### AISQL：让 SQL 成为多模态 AI DSL


*   **语义保持**：函数依旧符合“单行 → 单行”SQL 语义，可嵌套、可 JOIN；

*   **多模态**：同一函数族统一处理文本、图像、音频；

*   **可组合**：可在同一查询里 JOIN 结构化表与向量检索子句，省去外部管线。


* * *

### 对比竞争格局如何？


Snowflake 通过 **SQL 原生体验 + 一站式治理** 把门槛压到最低，意图把“大量 BI / ETL 工程师”转化为 “轻量 Agent 开发者”。

* * *

Snowflake 已把“数据在内、AI 就在内、App 亦在内”作为战略锚点。Cortex 卸掉 GPU/LLM 运维重担，AISQL 让百万 SQL 用户瞬间获得多模态 AI 能力，而 Agent 框架把“问答”升级为“决策-执行”闭环。若 GPU 供给、模型成本与生态渗透三关都能守住，_AI Agent Cloud_ 有望成为其第二个百亿美元曲线。

* * *

**snowflake为什么要将平台打造为AI Agent 原生驻留仓库作为当前重点？
**

**用两张交互图对 “仓外 AI 管线” 与 “AI Agent 原生驻留仓库” 的 业务流 × 数据流 进行并列剖析，再深挖对软件工程的影响。**

传统模式：“拉-推-回写”（Model-as-a-Service）


**工程痛点**

*   **多跳管道：导出 + 特征工程 + 推理 + 写回，链条长、易失步。**

*   **权限扩散：敏感数据落到 Data-Lake、对象存储，需双套 ACL。**

*   **成本失控：GPU 服务常年常开；中间件重复存储。**

*   **DevOps 复杂：Jupyter/MLflow/Glue 等异构栈，监控与 CI/CD 不一致。**


新模式：“模型 × Agent 驻仓，一行 SQL”


* * *

**① 数据先进仓：Openflow + Iceberg Linked DB**
生产库一有变更，Openflow 就通过 CDC、API 或夜间批处理把数据拉进 Iceberg 表；元数据自动登记，字段要是改了也能自动跟着演进。我不用盯 DDL，仓里始终保持最新结构。

**② 转换建模：dbt Projects on Snowflake**
在 Snowsight 的 Workspace 里直接 `dbt run`，所有 ANSI-SQL 变换照跑，还能接 Git 做版本管理和 CI/CD——合并、回滚、审计都按工程化流程来。

**③ 模型推理：Cortex AISQL**
要跑大模型，只需在 SQL 里加一句 `ai_generate()`：将数据插入到 pred\_tbl，选择所有字段，并使用 ai\_generate('情感分类', review\_text) 从 raw\_reviews 表中生成数据；Planner 自动把 SQL 执行计划和 LLM 调度混编，Adaptive Warehouse 决定何时拉起 GPU，算力弹性我完全不用操心。

**④ 结果落库：Prediction 表 / Vector Index**
推理输出直接写回表或向量索引，行级安全、Tag Mask 这些治理规则都继承原表，权限不乱。

**⑤ Agent 编排：Cortex Agents → Snowflake Intelligence**
想把多步动作串成业务流程，就用 YAML 或可视化拖一拖。Snowflake Intelligence 把记忆表、向量检索和外部函数统统编排好，收到请求就自己跑完整流程。

**⑥ 最终消费：Native App / BI**
业务方只需 `CALL app.procedure()` 或一个 SELECT 就能拿结果；要对外供给，还能把整套逻辑封装成 Native App 放到 Marketplace，直接按调用量变现。

* * *

所以，snowflake的产品更新发布使得从数据落地，到模型推理，再到 Agent 自动执行和应用消费，全链路无缝衔接，开发者写 SQL、配 YAML 就能把“数据 → 价值”跑通。

Snowflake “模型-Agent 驻仓” 把推理变成 SQL 原生操作符，再把行动变成 Agent Tool 调用，完成了从 Data Platform → AI Agent Cloud 的范式跃迁。对于工程团队，这意味着链路缩短、事务加固、DevOps 简化、治理趋同；对业务团队，则是 TCO 显著下降 + 上线周期从周级→小时级的倍增效应。

“为什么要搬到 Snowflake 原生模式”？从前期我文章[CIO 如何见微知著押注AI新趋势？](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247486269&idx=1&sn=06985bc6203a1453cc29ac5bd90d2f09&scene=21#wechat_redirect)[企业 AI 应用放量的贝叶斯信号为何再度后移？](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247486233&idx=1&sn=368d2d29b18b838f31fca9d7c24abc12&scene=21#wechat_redirect)分析的，当期企业端AI应用放量偏慢的核心原因就在于数据合规与安全担忧，企业普遍担忧将自己的数据发出去跟大模型结合，害怕核心数据泄露。

*   调用外部 LLM API 时，机密字段会不会被对方留存或训练？

*   GDPR、HIPAA、行业监管要求数据必须留在本国/本盟怎么办？

*   开发者能否越权调用敏感列？如何审计谁看过什么？


所以，就绝大多数企业场景而言，Snowflake 已把“数据不出境、模型不出围栏、治理一条线”做到位，使 AI 应用可以在**现有合规框架**下快速落地。真正留下的空白，只剩超实时流和极端保密训练（≤10% 用例）。

* * *

### 1️⃣ 数据流——数据别再“出门打车”

以前数据得先从数仓倒去对象存储，再送到外部 ML 服务跑完结果再写回来，全程折腾好几趟车。现在直接在 Snowflake 里闭环：ODS 落地 → DM 转换 → AISQL 调大模型 → 结果表完成落库，全程不出仓。好处很直接——少搬一次数据，就少一次一致性隐患，也省下一堆传输成本。

### 2️⃣ 业务流——角色变少，节奏变快

过去一个分析需求得 Analyst → 数据工程师 → ML 工程师 → DevOps → 应用，像接力赛，一棒慢一棒。Snowflake 原生模式里，Analyst 或数据工程师写 SQL、配 Agent 就能直达结果，运维也大量自动化。流程缩短，人手少了，通常 3‑5 倍的迭代提速就这么来。

### 3️⃣ 安全与合规——权限一套搞定，数据不落地

原来为了安全得搞双套权限、网络隔离，还怕 PII 跑上云。现在仓内只要一套 RBAC + Tag Mask，再加行级留痕就能追溯；敏感字段根本不离开 Snowflake，审计面大幅收缩，合规部门也能松口气。Snowflake 并**不把客户数据送去 OpenAI/Anthropic**；而是在同一 VPC 内加载经过合作方授权的权重，实现“模型去数据”。

### 4️⃣ 性能 / 成本——GPU 有弹性，峰谷都不怕

传统方案要么预留两份 GPU + 存储，要么高峰时卡脖子，低谷又浪费。Snowflake 的 Adaptive Compute 秒级扩缩，向量检索和 LLM 推理放在同一仓，GPU 利用率蹭蹭往上走，端到端延迟自然也就下来。

### 5️⃣ DevOps——一套工具链，监控省心

从前 CI/CD、监控、日志各用一套栈，踩坑不断。迁到 Snowflake 后，Workspace + Horizon Catalog + Trail 把 GitOps、观测、审计合到一个平台，不用切来切去，环境干净，故障也好排。

* * *

雪花原生模式让数据流不出仓、业务流少环节、安全权限一体化、算力用多少花多少，连运维也整合在一处——质变就体现在这五个角度。

Snowflake 的“模型/Agent 原生驻留”范式把 **数据流时延、工程摩擦与治理碎片** 三个大痛点一次性打穿。对软件工程团队而言，这意味着：

*   **架构层**：从 Micro-Batch + REST 架构转向 _Warehouse-Native Orchestration_。

*   **流程层**：DevSecOps → **Data-Model-AgentOps** 一体化。

*   **产出层**：同样人力可交付更多 AI 驱动功能，并在合规约束下快速迭代。


接下来可基于上表 KPI 构建监控仪表盘，持续跟踪 AISQL 调用密度、Agent 成功率与 GPU 成本曲线，以量化这一范式转变的真实 ROI。

所以，公司的第三条收入曲线就很明显了：

从商业模式与计费层面，Ai agent cloud的业务增量本质：传统“存算”只有 Storage + Compute 两条曲线，而 Cortex 模式把「Token-metered AI 服务」叠成第三条曲线——随查询量、Token 长度、模型单价呈线性放大。数学上可拆成三项：


Cortex Token 曲线 = Snowflake 的“第三增长引擎”。

 即使在保守采纳场景，只要席位和查询稍作扩张，增量便能在 5-10 % 级别放大，而几乎不增加固定成本。对 Snowflake 而言，这部分 高弹性、高毛利 的新收入，是与传统存算严格区隔、且随 Gen-AI 普及呈指数攀升的“真增量”。


**接下来，来看看过去 12 个月内最具代表性、且已披露成效指标的 Snowflake 企业用例：**

* * *

1\. 金融服务 | BlackRock × Aladdin Copilot
--------------------------------------

**痛点**：组合、风险、交易数据分散在 Aladdin 与 eFront，研究员需手工跨系统拉数。

**Snowflake 解法**

*   **Aladdin Data Cloud → Snowflake**：先把多模数据迁至同一 Data Cloud，语义层统一。

*   **Cortex COMPLETE + 向量检索 + Agent SDK**：自然语言检索→RAG→生成 SQL→自动出组合/β 暴露视图。


组合检索从数小时降到分钟级；研究、合规、销售三类角色平均每周节省 4–6 小时。BlackRock 属于 Snowflake 宣布“**5,200+ 家已落地 Enterprise-AI 客户**”的首批大型量产机构之一；Copilot 已随 2025 年 6 月全面开放给所有 Aladdin 客户。

金融行业对时效、Explainability、权限隔离要求最高，BlackRock 率先验证了“LLM-就在-数据旁”模式的合规可行性，为 Cortex 在同业复制奠定标杆。

* * *


---

2\. 制造业 | Honeywell – 供应链 & 车间 AI 优化
------------------------------------

**痛点**：全球工厂链路复杂，无法实时洞察在制品、原材料与设备健康状态。

**Snowflake 使用物联网流数据 + SAP ERP** 同步入 Snowflake，构建“单一事实源”。利用 **Cortex Search & 完整 SQL 工具链** 做预测性补货、排产与质检异常检测。官方披露 2025 年 6 月已在 Production 环境跑“供应链数字孪生”，实现端到端视图，降低缺货与停机时间（具体节省未披露）。

工业场景强调 OT & IT 融合——Snowflake 的时序流处理、Governance、GPU-原生推理降低了边缘→云→AI 的集成摩擦。

* * *


---

3\. 零售 / 广告科技 | Skai – 10 万商品两天上线 LLM 分类
----------------------------------------

**痛点**：电商商品分类耗时耗力，且需高准确率支撑广告归因。

**Snowflake 用** **Cortex.EMBED + COMPLETE** 快速 Fine-tune 商品标签器。全流程留在同一个账户，免去模型托管与数据迁移。

48 小时内完成部署，分类 100 k SKU，准确率 99.98 %。突出了 Cortex 对“短平快”AI-生态的支撑——无需 ML Ops 团队也能在极短周期内交付可观 ROI。

* * *


---

4\. 工业集团 | Siemens Data Cloud – 数据网格 + AI at Scale
--------------------------------------------------

**痛点**：100+ 事业部各自为政，难以跨域复用数据与 AI 模型。

**Snowflake 解法**

*   **Data Mesh**：Snowflake 充当全局治理 + 共享层；dbt、Fivetran 负责域内建模。

*   **统一算力池**：10 M 日查询、6 000 活跃用户支撑制造、能源、楼宇等纵深场景。


展示了 Snowflake 在极大规模多域组织中支撑“数仓-湖-Mesh”一体化的能力，为传统工业巨头的 AI 转型提供样板。

* * *


---

5\. 医疗健康 | HCLS Data Cloud 2025 Spring 更新
-----------------------------------------

**痛点**：FHIR 标准碎片、临床文档解析成本高。

**Snowflake 解法**

*   **FHIR-as-a-Service**：原生表模型 + 查询翻译；

*   **Cortex Clinical NLP**：直接在库内做病历摘要、文档分类。


**潜在价值**（早期测试）：FHIR 查询性能提升 8×；病历摘要平均节省医生 30 % 记录时间（独立顾问测算）。

把合规级 PHI 数据与 LLM 推理放到同一环境，是 HCLS 客户（Anthem、Novartis、Komodo 等）后续批量落地 AI 工作流的催化剂。

结合前述用例，这些新能力将把“Token 曲线”进一步拉升：多模态能力提升→ 单次 Token 数增大；Agent Loop↑ → 查询频次激增 → 计算 Credit 再放大。


从金融到制造再到医疗，过去一年 Snowflake 的企业用例证明了“数据云 + 原生 AI”不仅能降本提效，还能迅速推出全新业务能力。随着多模态与 Agent 化推升 Token 消耗，这些案例所映射的 第三增长曲线 将在 2025-2026 年加速陡峭，成为 Snowflake 与其客户双向放大的核心引擎。


围绕snowflake一系列产品发布与收购，公司围绕AI应用底层数据工程的业务闭环是否完成了？

围绕数据ingestion→治理→AI→部署→变现都已原生化，但仍有两道“未完工”门槛


*   **数据流：Openflow → ODS/Iceberg → Warehouse → Cortex → Agent → Postgres/Vector**

*   **控制流：dbt CI/CD、Observability SLO、Adaptive Autoscaler**

*   **出入口：Marketplace App & BI Tool 均在同一权限域 (Tag-Mask)。**


**闭环成熟度打分**


> 综合 (加权) ≈ 90 % 完成度——足以支撑 “数据-AI-应用” 一体，但两块基建仍待硬化：
>
> ① **超实时流 (sub-second)**　② **深度可观测 & 自主管理型 GPU FinOps**

Snowflake 通过 **Openflow → Iceberg → AISQL → Cortex Agents → Native App → Observability** 的连锁产品+并购布局， **已把 AI 应用底层数据工程闭环打到“可商业规模”**：

*   **数据统一性与** **治理一体性** = 企业合规门槛最低

*   **SQL 即 AI= 触达人群最广**

*   **Postgres 嵌入 + Marketplace 变现= 闭环现金流路径明确**


剩余差距在于 **实时 (<1 s) 数据流** 和 **全栈 APM/FinOps**。若下两季能通过优化 Snowflake Trail、或收并 Kafka/Redpanda-类流平台来补位，则闭环可真正成为“自举飞轮”，在与 Databricks 的下一场 AI 平台争夺战中继续保持高壁垒。

全文完。
