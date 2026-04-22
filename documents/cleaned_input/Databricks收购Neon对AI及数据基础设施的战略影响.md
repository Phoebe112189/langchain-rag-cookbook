---
eid: 45ba9827100fc50f75475915eca2cab1a376b4d2
research_type: T3
priority: 7
is_stale: true
strategic_alert: false
topic_tags: ["us_macro", "strategy", "ai_supplychain"]
---
Databricks收购Neon对AI及数据基础设施的战略影响


**摘要**

Databricks以约10亿美元收购无服务器PostgreSQL数据库公司Neon，标志着其在应对AI原生、Agent驱动应用新时代的数据库需求方面迈出了重要一步。此次收购强化了Databricks在数据分析和AI领域的领先地位，通过整合Neon专为AI工作负载优化的无服务器PostgreSQL技术，旨在打造支持高并发、瞬时数据访问的统一数据智能平台。

**背景与概况**

Databricks，数据分析平台领域的佼佼者，于2025年5月14日宣布以约10亿美元收购Neon。这是继2023年收购MosaicML（13亿至14亿美元）和2024年收购Tabular（10亿至20亿美元）后的又一笔十亿美元级战略投资，彰显其利用超190亿美元融资额，通过并购加速构建AI与数据全栈平台的决心。收购预计于2025年7月31日完成，需满足监管审批等条件，反映Databricks在AI浪潮中把握市场机遇的战略布局。

**Databricks****收购历史**

Databricks自2013年成立以来，通过高价值收购扩展其数据分析与AI生态系统，涵盖数据可视化、治理、生成式AI、数据管理和云数据库。以下为关键收购案例：

**时间**

**目标公司**

**交易金额**

**公司背景与战略贡献**

2020年6月

Redash

未公开

开源数据可视化平台，支持交互式仪表板开发。增强Databricks数据可视化功能，优化企业BI场景。

2021年10月

8080 Labs

未公开

德国无代码公司，其bamboolib产品支持非程序员数据探索。提升数据科学易用性，吸引非技术用户。

2023年3月

Lilac AI

未公开

非结构化数据集管理工具。优化AI工作流中文本、图像处理，加速大型语言模型开发。

2023年5月

Okera

未公开

数据安全与治理公司。增强数据合规性与隐私保护，服务金融、医疗等高合规行业。

2023年6月

MosaicML

13亿至14亿美元

开源生成式AI公司。引入生成式AI模型训练与部署能力，提升AI市场竞争力。

2023年10月

Arcion

1亿美元

数据复制公司。优化多云与混合云数据同步，确保数据高效流动与一致性。

2023年末

Tabular

10亿至20亿美元

基于Apache Iceberg的数据管理平台。解决DeltaLake与Iceberg兼容性，推开放数据生态。

2025年2月

BladeBridge

未公开

AI驱动数据仓库迁移解决方案。加速从Snowflake、Teradata等向DatabricksSQL迁移。

2025年5月

Neon

约10亿美元

云原生PostgreSQL数据库提供商。增强云数据库与AI Agent基础设施，巩固AI领先地位。

累计交易额超24亿美元，涉及金额公开的案例包括MosaicML、Tabular、Arcion和Neon。这些收购构建了从数据摄取到AI模型部署的端到端平台，服务超10000家企业客户，包括Comcast、Block和Shell，显著提升Databricks在全球数据平台市场的竞争力。

**Neon****公司背景**

Neon成立于2021年，由Nikita Shamgunov（首席执行官）、Heikki Linnakangas和Stas Kelvich创立，三人均在数据库领域拥有深厚经验。Shamgunov曾创立SingleStore（前MemSQL），并在微软和Facebook担任高级工程职务；Linnakangas是PostgreSQL的长期贡献者，以事务日志优化闻名；Kelvich在Postgres Professional和Yandex积累了分布式数据库经验。Neon总部位于旧金山，截至2025年5月拥有超130名员工，服务超18000家客户，包括OpenAI、Adobe、Boston Consulting Group、Replit和Vercel。

Neon致力于打造云原生、最优的PostgreSQL数据库，专注于无服务器架构和AI驱动应用。其核心技术基于存储与计算分离，包含以下组件：

*   Safekeepers：接收PostgreSQL事务日志（WAL），确保近期更新持久性。
*   Pageservers：处理读请求，转换WAL流为可快速访问的页面版本，管理云存储交互。
*   云对象存储：提供99.999999999%耐久性的数据持久化层（如Amazon S3）。


主要功能包括：

*   瞬时分支：类似Git的数据库分支，500毫秒内创建副本，用于测试与开发。

*   时间点恢复：支持秒级数据回溯，增强开发灵活性。

*   自动伸缩与零缩减：动态调整资源，闲置时缩减至零，降低成本。

*   AI Agent

    优化：2025年数据显示，80%以上数据库由AI Agent自动创建，启动时间低于500毫秒，分支延迟低至300毫秒，查询响应时间比传统数据库快5倍。


Neon累计融资约2.5亿美元，主要轮次包括：

*   2022年7月：5400万美元，领投方Menlo Ventures。
*   2023年8月：4600万美元，投资方包括微软M12、General Catalyst和Khosla Ventures。
*   其他轮次：约1.5亿美元，投资人包括Nat Friedman（前GitHub首席执行官）。


Neon通过与Vercel、Replit、Cloudflare和GitHub的集成提升开发者体验，API优先设计支持CI/CD工作流。截至2024年，平台创建超130000个数据库，同比增长300%，客户增长率达200%，每月活跃数据库连接数超500万。

**战略动因**

Databricks收购Neon的核心战略在于赋能AI Agent发展，满足其对数据库基础设施的全新要求。首席执行官Ali Ghodsi强调，AI原生、Agent驱动应用时代正在重塑数据库功能。Neon平台上80%以上的数据库由AI Agent自动创建，较2024年的30%增长167%，凸显Agent工作负载的爆发式增长。

传统数据库以人类为瓶颈，难以应对AI Agent的瞬时、高并发、计算突发性需求。AI Agent需快速访问数据结构以执行语义搜索、上下文存储和计划生成，要求数据高保真、持久且亚秒级响应。Neon的启动时间低于500毫秒，瞬时分支能力支持AI Agent在无需人类干预下迭代数据结构，如在大型语言模型实验中快速创建测试数据库。

通过整合Neon的无服务器PostgreSQL架构与Databricks数据智能平台，有望为开发者和企业团队高效构建AI Agent系统提供基础。协同效应包括：

*   强化AI基础设施能力：Neon的数据库配置速度比传统PostgreSQL快10倍。

*   拓宽市场覆盖：服务超50万活跃开发者，扩展至应用开发领域。

*   加速AI Agent开发：将开发周期从数周缩短至数天。

*   提升性能与成本效率：支持数千并发Agent，降低30%以上基础设施成本。

*   统一数据生态系统：支持每秒百万级查询，整合分析、机器学习和在线事务处理。


**Databricks****财务运营分析**

Databricks的财务表现反映其在数据和AI市场的强劲增长和运营效率。

**收入与增长**

Databricks收入持续高速增长，2024财年（截至2024年1月31日）收入达24亿美元，同比增长60%，较2023财年的15亿美元显著提升。2025财年上半年（截至2024年7月31日），年化收入（ARR）达24亿美元，预计2025财年第四季度（截至2025年1月31日）突破30亿美元ARR。2024年6月Data+AI Summit投资人简报中，首席财务官Dave Conte表示，2024财年第一季度新增221笔超100万美元的交易，客户总数超10000家，其中500家年化收入超100万美元，同比增长25%。

**盈利能力与运营效率**

Databricks保持高毛利率和客户保留率，显示盈利能力和客户粘性。2023-2024财年，非GAAP订阅毛利率稳定在80%以上，净收入保留率（NRR）超140%，表明现有客户支出持续增长。研发投入占收入的33%，高于同行平均19%，反映对AI和数据平台的持续创新。2024财年实现正向自由现金流，预计2025财年第四季度进一步巩固正现金流地位。2024年第三季度投资人电话会议中，Ali Ghodsi强调，公司通过优化云基础设施成本和提升平台效率，降低30%的客户运营成本。

**融资与估值**

2024年12月，Databricks完成100亿美元J轮融资，估值620亿美元，由Thrive Capital领投，Andreessen Horowitz、DST Global等跟投。资金用于AI产品开发、全球市场扩张和战略收购（如Neon）。累计融资超190亿美元，估值从2019年的27.5亿美元增至2024年的620亿美元，复合年增长率超50%。2023年9月I轮融资（5亿美元，估值430亿美元）支持了MosaicML和Tabular收购。

**财务风险**

Databricks面临宏观经济波动、IPO延迟和竞争压力。2024年6月投资人简报中，Conte承认企业软件市场的不确定性，但强调增长优于同行。IPO因市场波动推迟，可能影响估值预期。Snowflake和云服务商的竞争需持续创新以维持优势。

**指标**

**2023****财年**

**2024****财年**

**2025****财年（预计）**

年收入（亿美元）

15

24

30（ARR）

收入增长率（年同比）

50%

60%

60%

非GAAP订阅毛利率

80%

81%

80%以上

净收入保留率（NRR）

140%

142%

140%以上

客户总数

9000

10000

11000+

年化收入超100万客户数

400

500

600+

自由现金流

负值

正值

正值（Q4）

**竞争格局与市场影响**

Databricks收购Neon显著影响大数据和AI基础设施竞争格局。整合Neon后，Databricks市场份额有望从2024年的15%增至2026年的20%，挑战Snowflake的20%领先地位。Neon技术赋能客户快速连接数据，构建AI Bots和Agent，平均部署时间缩短50%。

**Snowflake****竞争对比**

Snowflake通过收购Neeva（2023年，1.5亿美元）、Streamlit（2024年，8亿美元）、推出Snowpark Container Services（2024年）及深化NVIDIA合作（2025年），巩固分析型数据云地位。其策略聚焦高性能计算和封闭生态，收购规模低于Databricks的十亿美元级投资，扩张较为保守。Snowflake的数据库主攻分析型工作负载，缺乏Neon的操作型数据库能力，如瞬时分支和AI Agent优化。Databricks通过Neon填补关系型数据库空白，支持实时交易处理和AI Agent开发，其开源PostgreSQL生态吸引超50万开发者，优于Snowflake的封闭生态。

**时间**

**Snowflake****动作**

**细节与目的**

**与Databricks****的对比**

2023年6月

收购Neeva

AI驱动搜索初创公司，1.5亿美元。增强数据云搜索能力，支持AI驱动分析查询。

MosaicML收购（13亿美元）专注生成式AI，覆盖更广AI场景，优于搜索优化。

2024年3月

推出Snowpark   Container Services

支持容器化AI工作负载，降低开发复杂性，吸引AI开发者。

Neon收购引入关系型数据库，AI Agent配置速度快5倍。

2024年10月

收购Streamlit

开源数据应用框架，8亿美元。构建交互式AI仪表板，简化可视化。

Redash收购（2020年）已覆盖可视化，Neon强化数据库AI优化。

2025年2月

深化NVIDIA合作

集成NVIDIA AI Enterprise，支持GPU加速AI模型训练，目标金融、零售行业。

Neon的开源生态吸引更广开发者，优于Snowflake封闭生态。

Databricks挑战估值超1000亿美元的传统数据库市场，但其依赖AWS、Azure和Google Cloud（提供Aurora、AlloyDB等PostgreSQL服务），未来竞合关系需关注。Databricks通过无服务器计算和多云灵活性，定位为厂商中立、AI原生、覆盖90%以上企业云场景的提供商，增强了端到端数据分析解决方案的吸引力。

**业界反馈**

业界对收购反应两极分化。开发者称赞Neon的瞬时写时复制分支功能，称其“重新定义了数据库开发体验”。然而，Hacker News上超30%的评论担忧价格上涨和开发者专注度下降，此前Databricks收购bit.io后30天关闭数据库服务的案例加剧疑虑。社区关注文化整合，担心销售驱动模式削弱Neon创新。Neon承诺服务不变，免费计划保留，90%核心代码保持开源，但超20%客户表示将观望6个月，部分开发者转向Supabase和Xata。

Databricks与Neon计划在2025年6月Data+AI Summit公布整合细节。企业用户需关注AI时代数据库的灵活性和可伸缩性，Databricks的整合为构建下一代AI应用提供了全面平台。Morgan Stanley将持续关注其对AI及基础设施市场的长期影响。


\---【本文完】\---

近期受欢迎的文章：

1.  [《AI超级计算机发展趋势》报告](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503635&idx=1&sn=8a3637874eb926d5c03d183613af798a&scene=21#wechat_redirect)

2.  [Meta力推QLC SSD：数据中心存储新范式？](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503257&idx=1&sn=8213eaa1f0b825becef7c6da98463d6e&scene=21#wechat_redirect)

3.  [数据中心AI芯片路线图分析（2025–2028）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503655&idx=1&sn=863ded7e464d8d78540d7f5837057cff&scene=21#wechat_redirect)

4.  [深度剖析：数据中心与服务器支出趋势及市场洞察](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503502&idx=1&sn=05e447f203e06539a19a0f7fe425d851&scene=21#wechat_redirect)

5.  [UALink 1.0发布：AI与HPC互连技术的开放革命](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503374&idx=2&sn=2c0a92ae15f4266bbe2f95fafc7c6fd8&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
