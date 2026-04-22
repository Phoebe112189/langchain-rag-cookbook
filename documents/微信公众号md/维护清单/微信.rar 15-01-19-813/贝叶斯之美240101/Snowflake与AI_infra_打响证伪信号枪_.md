
Snowflake与AI infra 打响证伪信号枪？
===========================


过去一年，硬件在舞台中央——算力、带宽、功耗、堆料。资本在“能看见的确定性”上狂热定价。但产业最终要回到**应用兑现**：认知→数据→**动作**的AI业务闭环里。

英伟达发布了新季度的财报总体来讲中规中矩，beat了市场的一致预期，但都miss了买方的一致预期，二季度买方预期为475亿，三季度买方的预期展望为545亿都高于英伟达自己公布的，顶部的二阶导放缓信号在显现。

资本市场没有新鲜事，人性总是如山岳般古老，帆动还是心动，其实都是周期而动，市场都在将短期逻辑演绎到极致，美股一方面对于硬件的确定性交易到了极致，但对于软件的一点瑕疵都能放大到公司要被AI吞噬的恐慌处处可见，包括在业绩前，市场对于MongoDB，snowflake都非常担心，核心在于担忧公司做的事情被AI原生的公司抢了市场份额，或者被巨头打包。

当硬件火热的当下，从产业发展的角度，AI应用的底层铲子股也在用业绩证明自己。

最新一季的 Snowflake 业绩与其产品路线，把“AI 数据平台的应用回归”放大到了台前；而 MongoDB 代表的**运营数据层（OLTP）**，则是代理落地最稳固的“着陆带”。两者共同勾勒出 AI infra 的下一幕。

AI数据湖仓龙头snowflake发布新季度业绩，大幅度超预期，但几乎在我们的一致预期之中，对于snowflake也分析的比较多了，具体参见：

[Snowflake归来](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484699&idx=1&sn=369ed8b3dcd18e5c50f04f041e80bdba&scene=21#wechat_redirect)

[Snowflake重大蝶变：从数仓到一站式数据-AI-应用平台？](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247486404&idx=1&sn=8dcac0126bddebaa2e8999d8d67e5af6&scene=21#wechat_redirect)

从贝叶斯先验信号的一路跟踪一路更新，snowflake的二次证明之路也终于走上了正轨，公司凭借新任CEO的一路努力，正逐步由数据仓库转型为真正的AI数据平台。


snowflake近两年一直在致力于将自己转型为企业 AI Data Cloud：把**数据接入/工程→存储与表格式→计算/仓库→就地 AI 推理（SQL/Agent）→动作写回（事务）→协作与共享**做成一体化平台。

**公司定位：由“云数仓”升级为“****数据-推理-事务一体**”平台：

*   **就地推理：Cortex AI SQL（AI 原生进 SQL，消除数据搬运）。**

*   **Agent：Snowflake Intelligence（在企业数据上创建智能体并****执行动作**）。

*   **事务落点：Snowflake Postgres（在平台内承载** **OLTP/写回**）。

*   **入口放大：OpenFlow（含** **Oracle CDC**）、Snowpark Connect for Spark（Spark 直跑 SNOW 引擎）。

*   **生态外延：数据共享覆盖** **40% 客户**；**Iceberg** 采用 **\>1,200** 账户。


**关键 KPI（本季核心）**

*   **增长/订单**：产品收入 +32%（加速）、RPO +33%、NRR 125%、$1M+ 客户 654（+50）、净增客户 533（+21% YoY，G2K +15）。

*   **AI 采用**：**~50% 新签受 AI 影响**、**~25% 已部署用例含 AI**、**每周 6,100+ 账户使用 AI**。

*   **效率/盈利**：非 GAAP 产品毛利 **76.4%**、经营利 **11%**；Gen2 性能红利“**2×且不增成本**”。

*   **GTM/生态**：Azure 客户 **+40% YoY**；数据共享 **40% 客户**；Iceberg **\>1,200** 账户。

*   **指引纪律**：Q3 +25–26%；FY +27%；FY FCF 利 **25%**。


---

“三曲线 × 双渗透轴”定位
--------------

**曲线① 规模延伸：****核心 Analytics + 迁移波**（本季主驱）。

**曲线② 结构升级：****就地 AI（Cortex SQL）+ Agent（Intelligence）+ 事务（Postgres）** 正在把“仓库”升级为“数据-推理-事务一体”。

**曲线③ 加速度赛段：AI** **从部门生产化 → 全员/流程化**刚起步（销售助手等），尚未进入全面加速。

**渗透轴 A（云/SaaS）：高（多云承载、消费计费）。**

**渗透轴 B（AI-Native）：中→高（采用指标强，但****商业化仍为消费制**）。

**判断**：Snowflake **主身位在曲线②，曲线①提供底座增量，曲线③处于入场前夜**（部门→全员的过渡带）。


只有当 AI 从“影响用量”升级为“按行动/成果锚定”，渗透 × 弹性 才会跃迁至 16–20 的估值放大区间。
========================================================


===

本季度AI进展如何？
==========

*   **AI 已从试验走向“部门级生产化”，管理层给出三条硬证据——****周活 6,100+ 账户**、**约 25% 已部署用例含 AI**、**约 50% 新签受 AI 影响**；并出现**向全员/流程化推广**的动向（如销售数据助手）。

*   **Snowflake 的 AI 战略可以概括为：****“把 AI 放到数据旁”（governance-first、model-agnostic、SQL/Agent 原生化）**，辅以 **OpenFlow/CDC、Spark Connect、Postgres** 拓展工作负载入口，形成“**迁移→分析→AI→（Agent）动作写回**”的闭环。

*   **公司角度出发看行业所处阶段判断：总体****已越过 POC 密集期，正处于‘部门级生产’向‘推理放量/代理化执行’迈进**的过渡带；管理层亦强调“**years of work ahead**”。


* * *

1) AI 业务栈与公司战略（原文引述）
====================

**平台与能力定位：AI 原地（in-database）化**

*   _“Snowflake Intelligence now in public preview. This platform enables every user to talk to their enterprise data… and it powers the creation of intelligent agents directly on enterprise data.”_

    解析：把**检索/推理/工具调用**搬到**数据与治理同域**，降低数据搬运与集成摩擦，是“**把 AI 放到数据旁**”的核心抓手。

*   _“Alongside Snowflake Intelligence, we introduced Cortex AI SQL, bringing AI natively into SQL… eliminating data movement and unifying analytics and AI in a single step.”_


表明snowflake意在将 LLM 调用下沉为 **SQL 原语**，把 AI 变成“数据库函数”，**极大降低接入与规模化成本**。


**模型与生态：多模型接入 + 可观测**

*   _“We have furthered our AI leadership by integrating the world’s leading model in Cortex, ensuring day 1 availability of … advanced GPT-5 models.”_

*   _“…Cortex Search and LLM observability.”_


从snowflake的角度来看，model-agnostic + 可观测（治理/低幻觉）对企业落地尤为关键，亦是公司强调的差异化。

**连接与迁移：为 AI 铺路的“入口层”**

*   _“OpenFlow… now supports change data capture from Oracle…”_

*   _“Snowpark Connect for Apache Spark… run Spark Data Frame and Spark SQL natively on Snowflake’s high-performance engine.”_


**CDC 与 Spark Connect**降低“把数据/算子带进来”的门槛，释放**AI 就地推理**的潜在消费。

**应用与动作：从“问答”走向“执行”**

*   _“take a whole set of actions using Agentic AI… update a record in Salesforce or… send an e-mail.”_


工作流由**检索→洞察→动作**闭环，**推理调用次数与价值密度**同步提升，是“推理放量”的先决条件。


* * *

2) 采用度与变现（原文数据 + 机制）
====================


===

**采用度三指标（公司披露）**

*   _“influencing nearly **50% of new logos** won in Q2.”_

*   _“powering **25% of all deployed use cases**…”_

*   _“**over 6,100 accounts** using Snowflake’s AI every week.”_

    → 结论：**已过 POC**，正处于**部门级生产**阶段；进入**企业级普及**的早期斜率。


**变现机制**

*   _“beauty of the consumption model… our customers don’t have to make some very large commitment… we make revenue only when our customers recognize value.”_

*   _“broad adoption… without us investing in a massive sales play. Yes, we have a specialist team, but… quite small.”_

    → 结论：AI 计费**仍走平台用量（consumption）**；**产品驱动采用 → 价值验证 → 用量放大**，而非前置大合同/席位制。


**推广路径与放量前兆**

*   _“rolled out very, very broadly to the entirety of a workforce… sales data assistant.”_

    → 结论：**从部门 → 全员/流程化**是推理显著放量的信号；当权限/治理就绪，**调用频次与并发**都会上一个量级。


3) 用例地图（客户/场景/价值链）
==================

**知识助理 / 数据智能体（Search + Text-to-SQL + 360）**

*   _“Thomson Reuters… deploying **AI-powered agents** built on Cortex Search and LLM observability… for finance and HR.”_

*   _“BlackRock… pull together every piece of information they have on a client… and get **instant insight**.”_

    价值机制：将**结构化+非结构化**资产统一检索→**问答/洞察**→**指令化动作**，减少人工汇总与切换成本。


**行业纵深（医疗/保险）**

*   _“Cambia Health… its first intelligence agent… to improve health outcomes for its Medicare members.”_

*   _“Duck Creek… leveraging Snowflake to drive innovation with AI and Agentic workflow… across finance, sales and HR.”_

    价值机制：把**纵向业务数据**（时点+纵向）与**运营流程**结合，形成**可执行建议/动作**。


**迁移与现代化（AI 加速器）**

*   _“SnowConvert AI… speed up large-scale migrations… minimize manual recoding.”_

    价值机制：**更快搬迁**→**更早消费**→**AI 就地推理**铺路。


**开发者与应用后端**

*   _“Snowflake Postgres… enterprise-grade Postgres… to build and run their most critical **AI-powered applications**.”_

    价值机制：**OLTP × AI × 分析同域**，支持**写回/闭环**；为**Agentic 应用**提供后端承载。


===


===

4) 管理层对“战略最重要是什么”的回答（引述 + 研判）
=============================

**数据就绪（AI-ready data）与治理可信**

_“data that is in Snowflake is increasingly **AI ready**… ease of use… governance… making sure that AI is trustworthy.”_

企业级落地的“**第一性原则**”是**数据质量/权限/审计**与**低幻觉**；这亦是公司反复强调的壁垒。


**一体化体验（SQL/Agent 原生 + 不搬数据）**

_“unifying analytics and AI in a single step… eliminating data movement.”_

**就地推理**降低 TCO 与复杂度，让 AI 更像“数据库功能”，便于**规模化复制**。


**模型与生态的“选择权”**

_“integrating the world’s leading model… day 1 availability of… GPT-5…”_

**model-agnostic**避免被单一模型锁定，便于**随时切换/最优组合**。

**代理化（Agentic）与工具使用**

_“every complicated task… is going to have Agentic solutions that are human-assisted… years of work ahead.”_

从**问答**过渡到**动作执行**才是企业效率曲线的“陡坡段”；行业仍**早期**，但方向确定。

> 小结（战略八字）：“数据为本、治理为先；原地推理、代理执行。”


===

5) 行业阶段判断：POC？生产？推理放量？
======================


**整体处于“部门级生产化 → 推理放量早期”****的转换期；当**全员化/流程化**复制铺开，推理调用与并发会**显著抬升。

* * *

6) 与竞品的 AI 取胜之道
===============

对 **Databricks/湖仓**：Snowflake 以**Spark Connect + SQL 原生 AI**降低迁移/运维复杂度；治理与数据共享（40% 客户）是补强。

对 **Microsoft Fabric/超大云**：与微软**多层协同**（基础设施、OneLake、Power BI/Copilot、GTM）；Azure 本季为**增速最快云**。

对 **Palantir（应用层）**：Snowflake 强调**平台化 + 原地推理 + Agent 能力**，与行业解决方案形成**栈位差异**。

从 Snowflake 的披露看，**AI 已经进入“部门级生产化”**，并在**向全员/流程化**推进；**推理放量**的**技术底座（SQL 原生、Agent、CDC/Spark Connect、治理/可观测、model-agnostic）已搭好。最重要的战略不是“模型谁更强”，而是谁能把 AI 以最低摩擦嵌入企业数据与流程**，并以**可信治理**放大网络效应——这正是公司本季所强调并以数据证明的路径。

一、Snowflake：从数仓到“数据-推理-事务”一体的证据链
--------------------------------

**产品与采用**

*   **H1 已 GA ≈250 项能力**；四条主干：


1.  **Cortex AI SQL**：AI **原生进 SQL**，消灭“先搬数据再推理”的摩擦；

2.  **Snowflake Intelligence**：在企业数据上**创建 AI 代理**，且**能执行动作**（更新 CRM、发邮件等）；

3.  **Snowflake Postgres**：把**事务能力（OLTP）**引入数据云内部，承载**写回/应用**；

4.  **OpenFlow（含 Oracle CDC）+ Snowpark Connect for Spark**：把**数据与算子引入同域**，降低迁移与回流成本。


**采用强信号**：**~50% 新签受 AI 影响**，**~25% 已部署用例含 AI**，**每周 6,100+ 账户使用 AI**。

**网络效应**：**40% 客户在数据共享**，**\>1,200 账户使用 Iceberg**；峰会 22k 参会、12k+ 合作伙伴。


**本季超预期的核心来自“大客户新工作负载迁移”（随后通常回归稳态），叠加** **Gen2** 性能红利与 **就地 AI** 提用量。

数学传导（用量型近似）：**当季收入环比 ≈ (本季NNA + 上季NNA)/8；因此像本季****超大净新 ARR 柱**，不仅拉动当季环比，更把后续**每季**抬高（若不被流失抵消）——“当季 +1/8，随后 +1/4/季\*的台阶效应。

Snowflake 正在把“仓库”升级为“**数据-推理-事务**一体平台”。**Cortex（算）+ Intelligence（决）+ Postgres（写）**与**CDC/Spark 回流**拼成完整闭环——这等于在平台内搭建了**代理的事务落点**，把 AI 从“洞察”推进到“可计费的动作”。

* * *

MongoDB：AI 代理的数据库（系统记录源）
------------------------

MongoDB 的定位天然贴近**动作**：

**OLTP 系统记录源**（System of Record），**写多、低延迟、灵活 schema**，适合承载**代理产生的状态与业务事件**（订单、票据、工单、用户画像增量）；

**Atlas 生态**（数据库即服务、函数/触发器、全文/向量检索、流式处理等）让“读→写→索引→事件”在一处完成，为**RAG/检索+决策+写回**提供“短链”；

**应用开发速度**与**跨区复制/高可用**是其与“纯分析平台”的差异化护城河。

**在 AI 代理时代的位势**

*   代理真正“产生价值”的瞬间，不在回答一段文本，而在**改一笔额度、创建一张发票、触发一次补货**。这些动作需要**事务一致性、审计、回滚、幂等**与**低延迟 API**——MongoDB 这类 OLTP 数据层，是天然的**落点**。

*   这也是为什么我们此前反复强调“**事务落点是战略制高点**”：没有落点，企业不敢把高价值流程交给代理；拿下落点，厂商就拿到了**权限/审计/回滚的总阀门**与**计费与粘性的锚**。


三、Snowflake × MongoDB：分工、交叉与争夺
------------------------------

**分工（最自然的形态）**

*   **Snowflake**：数据治理与分析、就地推理与计划生成、跨域共享与可观测、成本效率；

*   **MongoDB**：业务线上**高频写入与事务**、低延迟 API、触发器/事件驱动、向量/文本检索贴近应用层。

*   典型链路：**CDC/事件 → Snowflake（聚合/推理/策略）→ 代理决定 → MongoDB 写回（事务）→ 触发业务系统行动 → CDC 回流 Snowflake（闭环评估）**。


**交叉**

*   Snowflake 向“动作落点”上探：**Postgres** 内嵌到平台，尝试把**写回**留在数据云内；

*   MongoDB 向“认知侧”靠拢：**向量检索/全文/流处理/函数**把**检索与推理前置**，缩短“认知→动作”的链条。

*   这意味着：**边界在上移**。长期看，客户会按**延迟/一致性/治理/成本**四维选择落点，形成**混合栈**。


**谁更容易拿到“收费站”？**

*   **短链优势**：谁离“**改动真实世界状态**”更近，谁的链路更短、可计费锚更清晰；这对 MongoDB 有天然加成。

*   **治理与全局可见性**：全局合规、跨域共享与**AI 计划生成**对 Snowflake 加分。

*   **现实答案**：高价值应用往往**两者联动**——**分析/计划在 Snowflake，执行/写回在 MongoDB**。Snowflake 若想吃到更多“动作价值”，**Postgres 的大客上线与事务量**必须跑出来；MongoDB 若要吃到更多“认知价值”，需要把**检索/推理/工作流**做成**可审计/可观测**的一体化产品面。

*


snowflake与MongoDB的业绩某种程度上证伪了前阵子对于软件的极致悲观，AI将会吞噬软件具体参见前文：

[软件吞噬世界，AI吞噬软件（团灭）？](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247486610&idx=1&sn=b52c09046d0457f7bb220478f1c68243&scene=21#wechat_redirect)

[全球蔓延，AI吞噬软件的恐慌潮如何形成？](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247486622&idx=1&sn=c997321abfe0727d6eaf19943c1a2871&scene=21#wechat_redirect)

过去 12 个月，市场的“悲观版”其实是两层含义叠在一起：

*   A 面：**模型/云厂商会吞噬独立软件**（App/中间层被同质化、被平台打包）。

*   B 面：**硬件会吞噬软件的利润池**（预算被 GPU/网络电费挤占，软件只能当配角）。


这一套叙事被 Snowflake 与 MongoDB 的经营数据和产品路线**部分证伪**：软件不是“吞噬一切”，而是**谁能把“洞察→动作”短链闭环、谁就吞噬预算**。

* * *

悲观叙事为何“看上去正确”？
--------------

*   **同质化焦虑**：通用大模型让“问答/摘要/检索/报表”看起来容易复制。

*   **平台化挤压**：公有云巨头与湖仓一体化（Fabric/云原生打包），让独立软件面临“被打包”威胁。

*   **预算错配**：CapEx 向算力倾斜（GPU、电力、带宽），短期内软件 Opex 被压缩。

*   **消费型波动**：FinOps 优化、季节性、迁移后归一，使收入线条不够线性。
    这些因素一度“讲得通”，直到数据与产品供给端**同步变了**。


* * *

**自建AI的难点在“全链条工程化”而非“模型本身”：高质量检索（混合检索/向量索引）、****嵌入质量与漂移管理**、**数据一致性与回写事务**、**记忆/编排/治理**、**可回滚与可审计**——这些与**数据库/数据平台**强相关。

Snowflake 以 **Cortex→Intelligence→Postgres** 把“**洞察→动作**”关在同一治理域内，**争夺“行动落点”**。**高价值 AI 应用不会停在回答问题，它们要改动现实世界的状态**；谁握着“改动的总阀门”，谁就具备**定价锚**与**长期粘性**。

MongoDB的管理层的核心立场是：AI不是对MongoDB的替代，而是放大器。在企业级AI走向生产化的过程中，OLTP（在线事务数据面）是战略制高点，原生 JSON + Search + Vector + Embeddings + 流处理的一体化“单库即平台”将减少拼装，把更多工作负载留在Atlas消费里。

若AI从“demo/原型”走向“生产/代理（agent）”，就必须把**推理动作落到真实业务状态**（订单、计费、额度、派工等）——这需要**强一致、可扩展的事务系统（OLTP）**。MongoDB把**事务+检索+向量+嵌入+流**做原生整合，**降低系统熵**与TCO，**不是被AI替代，而是成为AI的着陆层**。

**平台内吸收中间层：应用内搜索/语义检索（RAG）****由数据库原生能力承接**，减少“数据库 + 向量库 + 搜索引擎 + 嵌入服务”的拼装与搬数，**更多消费留在Atlas**。AI替代风险在本季被管理层“技术栈位势”论证为低；真正的风险更可能来自企业AI商用节奏而非“被AI取代”。

* * *

 新范式：从“软件吞噬世界”到“action agent **吞噬软件**”
--------------------------------------

把软件按**价值链位置与可计费锚**分三层：

1.  **认知层**（LLM/RAG/问答）：最易同质化，**价值不稳定**；

2.  **编排与守护层**（治理、观测、权限、风控）：**必要不充分**；

3.  **动作与记录层**（事务落点/系统记录源）：**最短链、可审计、可回滚**，**预算优先流入**。


Snowflake 的路线是把 1)+2) 与 3) **尽可能收敛**（引入 Postgres/写回）；MongoDB 天然占据 3)，并在 2) 边上做厚（触发器/函数/事件/向量）。**二者的组合**，恰是“市场对软件重估”的根因。

“软件吞噬一切”的**悲观翻版**（软件要么被平台吞、要么被硬件抢预算）正在经历数据的证伪；新的胜负手是——

**谁把“洞察→动作”的链条做到最短，并把“动作”合法记账，谁就吞噬预算。**
Snowflake 用“**数据-推理-事务**”的一体化与经营数据完成**二次证明**；MongoDB 以“**代理写回的地面**”把价值钉在**现金流**上。

全文完。
