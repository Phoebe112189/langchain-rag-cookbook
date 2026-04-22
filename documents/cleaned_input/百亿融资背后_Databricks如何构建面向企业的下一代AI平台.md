---
eid: fc0965d8e203810ed73f28ba631adf28bf654df1
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["us_macro", "ai_supplychain"]
---
百亿融资背后：Databricks如何构建面向企业的下一代AI平台


超大规模云服务商、云基础设施构建者以及高性能计算中心（HPC）主导着AI基础设施的设计与构建。凭借雄厚的资金实力，他们能够完全根据需求定制理想的系统。然而，对于其他企业，特别是那些无法从零开始构建AI基础设施，并希望在云服务和自有基础设施之间灵活切换以降低风险和成本的大型企业而言，他们迫切需要一个高效的AI平台。

更确切地说，这些企业需要的是一个具备商业支持的一体化平台，该平台应集成数据湖仓（Data Lakehouse）、数据分析、传统AI以及生成式AI（Generative AI）功能，并且能够同时部署在Amazon Web Services、Microsoft Azure和Google Cloud等多个云平台上。

对于许多企业而言，这意味着他们需要类似Databricks这样的平台。Databricks基于开源的Apache Spark内存数据库构建，并在此基础上扩展了丰富的数据分析和机器学习功能。

简而言之，这正是Databricks能够吸引私募股权投资者连续参与十轮融资，且融资金额屡创新高的原因所在。最新一轮融资刚刚宣布，金额高达100亿美元，刷新了记录，也使公司自2013年成立以来累计融资额接近140亿美元。


Apache Spark的起源与技术优势

早在2014年，Apache Spark内存数据库旨在运行于大规模的X86服务器集群之上，特别是为了替代Google开发的批处理、笨重且缓慢的MapReduce方法。MapReduce虽被Yahoo克隆并商业化为Hadoop，但尽管当时Hadoop备受瞩目，最终却仅被用作廉价且高容量的存储系统，其SQL接口的速度却极为缓慢。相比之下，Spark凭借其高效的平台特性脱颖而出，尽管处理的数据集规模相对较小，但能支持实时应用，因此在实用性上更具优势。

早在2009年，当Hadoop风靡一时之际，Spark还只是Matei Zaharia在加州大学伯克利分校AMPLab进行的一项研究项目。那时，Hadoop已问世三年，是首个由超大规模云服务商构思并被克隆或直接开源的大规模分析平台。（Google并未开源其Google File System代码或MapReduce方法，但Yahoo的Doug Cutting和Mike Cafarella根据著名的Google MapReduce论文重建了该方法。）几乎立刻，业界便开始寻求更快、更智能的解决方案。MapReduce的核心在于分布式存储及与之关联的计算（即Map部分），随后通过筛选大量非结构化数据来寻找特定信息（即Reduce部分），最终在集群中整合结果。

与之相对，Spark通过在容错数据存储中实现分布式共享内存（称为Resilient Distributed Dataset, RDD），支持快速执行包括标准统计算法和机器学习算法在内的各种算法，实现从数据中提取、分析、操作或学习。最初的Spark由Scala编写，并于2010年以BSD许可证的形式开源。Databricks的联合创始人希望将Spark商业化，于是于2013年创立了公司。考虑到初创公司的运营难度以及避免过度扩张，他们决定仅提供基于云运行的Spark服务，并将其命名为Databricks。若企业希望在自己的数据中心运行Spark，可自行部署，甚至通过Hadoop或Linux分销商获得一定的技术支持。

至2015年，尽管Hadoop仍占据重要地位，但Spark凭借在HDFS上运行SQL查询的高效性而迅速崛起。Databricks透露，当时已有超过500家公司在生产环境中运行Spark，而全球约有2000个Hadoop部署。用户可以直接在Spark的内存数据库上运行，也可以使用Hadoop YARN、Kubernetes、Mesos或其他调度程序来管理Spark运行的集群。

Spark的使用量持续翻倍增长。如今，已有超过10000家公司在生产环境中使用Databricks实现的Spark，但关于使用开源Apache Spark内存数据库的企业具体数量，目前尚无确切统计。这个数字可能是Databricks用户数量的两倍，也可能是十倍，甚至更多。

Databricks的崛起与生成式AI的推动

虽然围绕Spark内存数据库进行的数据分析和传统机器学习的业务表现尚佳，但生成式AI的兴起却使Databricks的收入和融资能力迅速提升，其估值也在预期的IPO之前大幅增长。

值得一提的是，截至2025财年1月结束的这一季度，Databricks将首次实现正的现金流。


推动这一飞跃的关键事件无疑是2023年6月以13亿美元收购MosaicML。MosaicML专注于机器学习模型的开发，以及这些模型的定制和应用工具。该公司由Naveen Rao和Hanlin Tang于2021年初创立。Naveen Rao是AI芯片初创公司Nervana Systems的联合创始人，而Hanlin Tang曾是Nervana的算法工程师。Nervana于2016年被Intel以3.5亿美元的价格收购，旨在向Google销售加速器，后者当时正在推出首代TPU加速器。随后，Intel又在2019年以20亿美元的价格收购了竞争对手AI芯片制造商Habana Labs。

在被Databricks收购时，MosaicML刚刚推出了MPT-30B模型，其MPT-7B模型的下载量已超过330万次。MosaicML的核心技术在于自动化模型训练优化，这一过程若由专家手动完成将耗费大量时间。鉴于全球AI专家的短缺以及该任务的挑战性，这种自动化是AI广泛部署的关键。今年3月，Databricks和MosaicML团队联合推出了DBRX模型。这是一种混合专家模型，包含1320亿参数，基于12万亿个token进行训练，支持32000个token的上下文窗口。该模型可与OpenAI、Anthropic、Google和Mistral的类似模型相媲美，其训练集群采用了基于Nvidia “Hopper” H100 GPU加速器的硬件，并配备了400 Gb/s的InfiniBand互连端口。

Databricks的控制平面运行在AWS上，但客户可以选择在AWS、Microsoft Azure或Google Cloud的基础设施上部署计算和存储节点。今年10月，Databricks与AWS深化了合作伙伴关系，Databricks今年在各种AWS服务上的支出超过10亿美元，以支持其客户。我们推测，这其中还包括Databricks客户在AWS云上的存储和计算部署，而非Azure或GCP。此外，Apache Spark客户可以在任何地方部署，包括自有硬件。

根据这一合作伙伴关系，Databricks将与Anthropic共同使用由Amazon旗下Annapurna部门设计的Trainium AI加速器来训练模型。两家公司还将携手推动企业向云迁移，并利用生成式AI作为吸引力。

百亿融资与未来战略

在科技行业中，Series J轮融资并不常见，如此大规模的融资轮次也属罕见。数据显示，Databricks今年的收入增长了1.9倍，达到约30亿美元；其融资规模增加了2.5倍，但估值仅增长了1.4倍，达到620亿美元。尽管如此，Databricks在本轮100亿美元融资中选择了不完全募资，为可能的Series K轮或2025年的IPO留出了空间。

本轮融资的领投方是Thrive Capital，Andreessen Horowitz、DST Global、GIC、Insight Partners和WCM Investment Management也参与了投资，新投资者包括ICONIQ Growth、MGX、Sands Capital和Wellington Management。

有趣的是，Databricks计划在IPO前帮助现有和前员工变现其Databricks股份，提供现金用于购买股份并支付期权收益的税款。这一举措虽显得慷慨，但并非前所未有。

在为员工解决流动性和税务问题后，其余资金将用于投资新AI产品、进行收购以及扩大与云服务商和全球系统集成商的市场合作。

或许随着资金充裕，Databricks将整合其软件，推出可支持的完整Databricks平台版本，包括从Scala移植到C++的Spark版本“Photon”。据推测，这一版本相较于开源Apache Spark性能更为强劲。如今，Databricks的规模已足够大，可以在云端和本地同时推出其完整的商业化平台。毕竟，并非所有人都愿意为Amazon、Microsoft和Google的云服务支付高额溢价。

附录：

**Databricks创始团队**

Databricks成立于2013年，由七位来自加利福尼亚大学伯克利分校AMPLab的研究人员创办：

\- Ali Ghodsi：CEO，负责领导Databricks在数据分析和AI领域的增长。

\- Ion Stoica：执行董事长，伯克利大学教授，专注于分布式系统。

\- Matei Zaharia：CTO，Apache Spark的创始人，斯坦福大学助理教授。

\- Patrick Wendell：工程副总裁，专注于Databricks统一分析平台的开发。

\- Reynold Xin：首席架构师，Apache Spark的核心贡献者之一，也是Databricks平台的重要建设者。

\- Andy Konwinski：Apache Spark的早期开发者，目前从事其他创业项目。

\- Arsalan Tavakoli-Shiraji：现场工程高级副总裁，负责客户参与和现场运营。

**Databricks融资历史**

\- A轮（2013年9月）

  - 融资金额：1390万美元

  - 领投方：Andreessen Horowitz

  - 目的：初期资金，用于开发Google MapReduce系统的替代方案。

\- B轮（2014年6月）

  - 融资金额：3300万美元

  - 领投方：New Enterprise Associates (NEA)

  - 目的：扩展业务运营，提升产品能力。

\- C轮（2016年12月）

  - 融资金额：6000万美元

  - 领投方：New Enterprise Associates (NEA)

  - 目的：加速产品开发，扩大市场覆盖。

\- D轮（2017年8月）

  - 融资金额：1.4亿美元

  - 领投方：Andreessen Horowitz

  - 目的：推动大数据处理的扩展和创新。

\- E轮（2019年2月）

  - 融资金额：2.5亿美元

  - 领投方：Andreessen Horowitz

  - 目的：推进AI和机器学习能力的发展。

  - 估值：27.5亿美元

\- F轮（2019年10月）

  - 融资金额：4亿美元

  - 领投方：Andreessen Horowitz

  - 目的：支持全球扩展。

  - 估值：62亿美元

\- G轮（2021年2月）

  - 融资金额：10亿美元

  - 领投方：Franklin Templeton Investments

  - 目的：强化在数据分析和AI领域的领导地位。

  - 估值：280亿美元

\- H轮（2021年8月）

  - 融资金额：16亿美元

  - 领投方：摩根士丹利

  - 目的：简化组织中的数据和AI应用。

  - 估值：380亿美元

\- I轮（2023年9月）

  - 融资金额：5亿美元

  - 领投方：Capital One Ventures、Nvidia

  - 目的：推动AI创新。

  - 估值：430亿美元

\- J轮（2024年12月）

  - 融资金额：100亿美元

  - 领投方：Thrive Capital、Andreessen Horowitz、DST Global、GIC、Insight Partners、WCM Investment Management

  - 其他参与者：安大略省教师退休金计划、ICONIQ Growth、MGX、Sands Capital、Wellington Management

  - 目的：支持AI人才招聘、并购、国际扩展及员工股票兑现。

  - 估值：620亿美元

**Snowflake创始团队**

Snowflake Inc.成立于2012年7月，总部位于加利福尼亚州圣马特奥市。

\- Benoît Dageville：联合创始人兼产品总裁。Dageville曾在Oracle公司担任数据架构师。

\- Thierry Cruanes：联合创始人。Cruanes同样曾在Oracle公司担任数据架构师。

\- Marcin Żukowski：联合创始人。Żukowski在创办Snowflake之前，曾共同创办了专注于数据库技术的公司Vectorwise。

**Snowflake融资历史**

\- A轮（2012年8月）

  - 融资金额：500万美元

  - 领投方：Sutter Hill Ventures

  - 目的：初期资金，用于开发Google MapReduce系统的替代方案。

\- B轮（2014年10月）

  - 融资金额：2600万美元

  - 领投方：Redpoint Ventures

  - 目的：扩展运营，提升产品能力。

\- C轮（2015年6月）

  - 融资金额：4500万美元

  - 领投方：Altimeter Capital

  - 目的：加速产品开发，扩大市场覆盖。

\- D轮（2017年4月）

  - 融资金额：1亿美元

  - 领投方：ICONIQ Capital

  - 目的：推动大数据处理的扩展和创新。

\- E轮（2018年1月）

  - 融资金额：2.63亿美元

  - 领投方：ICONIQ Capital、Altimeter Capital、Sequoia Capital

  - 估值：15亿美元

  - 目的：推进AI和机器学习能力的发展。

\- F轮（2018年10月）

  - 融资金额：4.5亿美元

  - 领投方：Sequoia Capital

  - 估值：35亿美元

  - 目的：支持全球扩展。

\- G轮（2020年2月）

  - 融资金额：4.79亿美元

  - 领投方：Dragoneer Investment Group、Salesforce Ventures

  - 估值：124亿美元

  - 目的：加强在数据分析和AI领域的领导地位。

\- 首次公开募股（2020年9月）

  - 融资金额：33.6亿美元

  - 估值：332亿美元

  - 目的：简化组织中的数据和AI应用。

\- 可转换票据发行（2024年9月）

  - 融资金额：20亿美元

  - 细节：其中10亿美元为2027年到期的可转换高级票据，另外10亿美元为2029年到期的票据。

  - 目的：资金将用于股票回购（最多5.75亿美元）及潜在的收购或战略投资，尽管目前尚未明确收购计划。

\----------

参考资料：Prickett Morgan, T. (2024, December 18). Databricks is going to be the next platform for many enterprises. The Next Platform. Retrieved from https://www.nextplatform.com/2024/12/18/databricks-is-going-to-be-the-next-platform-for-many-enterprises/


\---【本文完】\---

近期受欢迎的文章：

1.  [突破内存墙：软件定义内存技术详解及其应用（演讲/技术白皮书）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500811&idx=1&sn=40204a9eea7fe2513140c7563c2f18b4&scene=21#wechat_redirect)

2.  [AI基础设施再升级：SC24存储厂商技术发布全景](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501166&idx=1&sn=e6364c1cbca4143720636f54625cfb53&scene=21#wechat_redirect)

3.  [2024年第三季度HDD行业市场概览](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500458&idx=1&sn=0458bfc400410102c14c7b2cd25d3589&scene=21#wechat_redirect)

4.  [高性能数据中心存储：基于DPU的解决方案（演讲）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500558&idx=1&sn=1f176c6076c3acd8553dd3224380732a&scene=21#wechat_redirect)

5.  [CXL技术深度剖析：机遇、挑战与市场展望](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500790&idx=1&sn=0146432e6a01c04f33ef3384557cf35f&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
