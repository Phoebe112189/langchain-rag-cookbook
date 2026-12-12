---
eid: 55d5a6bc9cf17e01b4d723b6c67fb55b56bf04b3
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy"]
---
snowflake：从“数据云”到“AI 应用运行时”


本篇是snowflake系列第五篇，来聊聊近期snowflake发布的系列产品，本次发布完全围绕AI 运行时来展开，主要是AI agent 数据底层套件。

[Snowflake VS Palantir](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484649&idx=1&sn=dc85a7e0bbcbf6420c6da083801c56e1&scene=21#wechat_redirect)

[Snowflake归来](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484699&idx=1&sn=369ed8b3dcd18e5c50f04f041e80bdba&scene=21#wechat_redirect)

[Snowflake重大蝶变：从数仓到一站式数据-AI-应用平台？](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247486404&idx=1&sn=8dcac0126bddebaa2e8999d8d67e5af6&scene=21#wechat_redirect)

[Snowflake与AI infra 打响证伪信号枪？](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247486687&idx=1&sn=4cef6c9c10d572c43b445f54145c2138&scene=21#wechat_redirect)


### 本周（11-04）snowflake有发布了很多产品线：

**Snowflake Intelligence（GA）**

在 ai.snowflake.com 提供面向业务用户的“对话式/代理式”数据分析与可视化，底座整合 **Cortex AISQL + Cortex Analyst + Cortex Search**。

**Cortex Agents（GA）**

可为企业数据构建可编排的智能体（规划→选用工具→执行→生成答案），已与 Intelligence 打通。

**Cortex AISQL（GA）**

将非结构化/多模态 AI 推理带入 SQL 引擎；同日多项函数升级到 GA（如 **AI\_TRANSCRIBE**）。

**Openflow（数据集成）**

**Snowflake Deployments 形态 GA**；此前 BYOC 已在 AWS 全区 GA，用于统一/可扩展的数据接入与处理。

**Snowflake-managed MCP Server（GA）**

提供基于 Model Context Protocol 的托管接口，便于外部/内部智能体安全访问 Snowflake 数据与工具。

**ML Experiments（Preview）**

在 Snowsight 中集中记录与评估训练实验。

**Interactive Tables / Warehouses（Preview）**

面向交互式/低延迟场景的新形态（AWS 起步）。

**Semantic Views 共享（GA）语义视图能力与共享场景扩展。**

### 前几个月也有很多产品发布，Workspaces（GA），Snowsight 统一开发环境转正；后续逐步替代 Worksheets。FILE 数据类型（GA）与 **Snowpipe Streaming（高性能架构，GA）**：为多模态 AISQL 与低时延摄取铺路。

**AISQL 函数陆续 GA，例如** **AI\_TRANSLATE**（9-25）、**AI\_EXTRACT**（10-16）。Cortex Agents × Microsoft Teams / Copilot（Preview），把 Snowflake 的会话式智能体嵌入 M365 场景。Cortex Analyst 语义模型增强，支持私有度量、派生指标等。

### 生态与合作也在纵深推进，与 Palantir 建立战略合作（10-16），整合 Snowflake AI Data Cloud 与 Foundry/AIP，典型联合客户 **Eaton**。与 SAP Business Data Cloud 互通（11-04），零拷贝共享与统一治理场景落地。Open Semantic Interchange（9-23），联手 Salesforce、dbt Labs 等推进语义标准化，服务跨平台 AI。Snowflake for Startups（9-24），面向创业公司提供技术/生态/资本资源，扶持基于 AI Data Cloud 的应用。

### 这系列发布都围绕AI 运行时展开。

从第一性来看，Snowflake 的方向选择基本上是围绕客户当前的主要需求展开的，通过snowflake可以窥探到行业第一线正在发生的事情。


===

*   **从“数据云”到“AI 应用运行时”**

企业从“问答/报表”转向**Agentic AI**（多步规划、检索+计算+工具调用）。Snowflake 把“问数据”的终端形态做成 **Snowflake Intelligence（GA）**，以对话/代理界面把 AI 能力前置到业务用户，底座连 **Cortex AISQL / Analyst / Search**，形成端到端闭环。

*   **多模态与非结构化成为主战场**

文本、图像、音视频等非结构化素材需要在数据安全边界内被“引用而非拷贝”，推动 **FILE 数据类型（GA）** 与一系列 AISQL 函数 GA（如 AI\_TRANSCRIBE）落地，降低多模态工作流构建成本。

*   **实时摄取与开放湖仓互通**

AI 应用对新鲜度/延迟极敏感，驱动 **Snowpipe Streaming（高性能架构 GA）**；同时行业选择 **Iceberg** 作为表格式标准，Snowflake把 **Polaris→Open Catalog（GA）**，强调“开放目录 + 跨平台治理”。

*   **标准化的智能体互联**

为避免“各家各接”的集成摩擦，Snowflake提供**托管 MCP 服务器**，以 Model Context Protocol 暴露 Analyst/Search 等工具，便于外部代理在**不出数**前提下调用。

产品协同地图来看，核心思路就是从数据→AI→应用

**首先，在数据入口层，Openflow（GA）统一数据集成（BYOC 与 Snowflake 部署两种形态），对接 SaaS/数据库/流式源，并与 Streaming 组合，做“近实时多模态摄取”。**

**其次，存储/互操作层，Open Catalog（GA）打通 Iceberg 生态；****FILE** 让“文件做一等公民”，与向量/结构化并列进入表模型。

**然后，在AI 语义与计算层，Cortex AISQL（GA）把抽取/分类/检索/转写等推理“SQL 化”；****Cortex Analyst**用语义模型把业务度量标准化；**Cortex Search**负责 RAG 索引与检索。

**在Agent 层与终端体验层，Cortex Agents**编排 Analyst+Search+自定义工具；Snowflake Intelligence（GA）面向业务侧直接交付对话式/可视化洞察；还提供 **Teams/Copilot 集成**，把智能体嵌入现有办公流。

**Dev/运维与生态层，Workspaces（GA）统一开发体验，内建 Git；dbt Projects on Snowflake（Preview）把转化工程搬进平台侧；与** **Palantir** 的一体化方案面向大型企业共拓 AI 项目落地。


所以，从核心动机来看，snowflake发布产品的关键驱动，主要有以下几点：

1.  **把“消费型 UoW”做厚**

    通过 Intelligence/Agents+Aisql，把“每一次提问/检索/转写/分析”变成可计量的**单位工作量**，提升平台内**可计费使用**占比与粘性（从“席位”转“用量”）。

2.  **缩短“数→模→用”的 TTV**

    Openflow×Streaming 负责“快进场”，Analyst/语义视图定义“统一口径”，Agents 把多工具编排固化为可复用资产，显著压缩从接入到可用的路径。

3.  **用开放标准对冲锁定叙事**

    Open Catalog（Iceberg）让客户保有跨云/跨引擎可迁移性；Snowflake 不再只强调“封闭园区”，而是以“治理/可靠/易用”的**运行时优势**去对 Databricks/Fabric 竞争。

4.  **把企业 AI 的“安全边界”建在数据侧**

    托管 MCP + RBAC/审计/AI 可观测性，让外部代理/模型通过标准协议“来雪花取数、在雪花执行”，减少数据外流与合规摩擦。

5.  **争夺开发者主场**

    Workspaces/DBT 统一分析工程与应用工程，配合 Analyst 语义模型、Document AI、ML 函数等，把**从原型到生产**尽量留在 Snowflake。


所以，整个B端行业，因为AI agent的兑现偏慢，底层数据平台正在为整个行业AI agent落地提供系列工具服务。

对行业趋势有什么映射？
===========

*   **Agentic AI 工程化正在进行时**

    从“问答演示”走向“具名代理 + 可观测 + 变更审计”的企业级形态，Snowflake 通过 Intelligence/Agents 占据“最后一公里”的使用入口。

*   **开放湖仓与多云治理并行**

    企业不愿被单一堆栈绑死，Open Catalog 的 GA 明确表态“站在 Iceberg 阵营的开放侧”。

*   **大厂协同落地**

    与 Palantir 的联合方案把“Foundry/AIP 的流程编排”与“Snowflake 的数据与治理”拼接，提升超级企业账户的项目胜率与交付速度。


**所以，从商业变现的角度，这一次产品更新与发布的目标链条**：Openflow/Streaming→FILE/Open Catalog→AISQL/Analyst/Search→Agents/Intelligence→（Teams/MCP）→ 用量收入（UoW）

Snowflake 正在把“数据平台”升级为“企业 AI 运行时”：以开放湖仓作地基、以多模态 AISQL 与智能体作界面、以标准化（MCP）与治理作围墙，其核心动机是让应用用量稳定沉淀在 Snowflake 的数据边界之内，并用更短的 TTV 与更强的互操作性去赢得开发者与大型项目。

全文完。
