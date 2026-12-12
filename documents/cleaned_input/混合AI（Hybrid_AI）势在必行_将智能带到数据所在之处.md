---
eid: 126c277dcc905394e57bc3db21657923bfc0e208
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
混合AI（Hybrid AI）势在必行：将智能带到数据所在之处


我们认为，混合AI是企业的基础方案，即数据保留在原处，而将智能迁移至数据所在位置。

目前，大多数备受关注的AI运行在公有云和Neo-clouds（如CoreWeave）上；混合模式能够让推理、微调以及检索增强生成（RAG）/代理式工作流（Agentic workflows）靠近受治理的数据，从而优化延迟、成本与合规性。

Starburst是其中的典型案例：它通过Trino提供受治理的联邦访问（Federated access），在数据原地进行查询，避免大规模ETL和重新平台化。

Dell Lakehouse（由Starburst驱动）与Dell AI Factory（配备NVIDIA）组合，形成经过验证的本地部署模式，并可通过弹性突发通道（Burst lanes）连接云/Neo-cloud以应对训练高峰。

NVIDIA在生态与软件方面处于领先地位；AMD以及未来的Intel则为买方提供可信替代选择，以优化TCO并多元化供应链；Groq、Cerebras等专业厂商则满足特定SLA需求。

这与我们的“Jamie Dimon vs. Sam Altman”论调一致，即专有企业上下文（enterprise context）才是真正的护城河；混合AI正是将这一优势落地运营化的方式。

企业AI的下一阶段

我们认为，企业AI的下一阶段不会在超大规模云区域（hyperscale cloud regions）中决定，而会在受监管的数据资产中落地：银行会率先行动，其后是其他受监管行业，最终扩展至主流企业。在此，智能会向数据迁移，而非反之。

当前，大多数AI热点活动依然发生在公有云及如CoreWeave这样的Neo-clouds（由NVIDIA支持，Dell是主要供应商）。这一格局不会一夜改变，但我们的研究显示，推理、微调、RAG以及代理式工作流将落地在本地部署和混合模式，原因并非意识形态，而是基于治理、延迟及单位经济效益的务实考量。

Starburst的角色

Starburst正精准对接这一趋势。其核心是商业化Trino（前身Presto），并采用Iceberg开放表格式（Open Table Format）在数据原地进行查询，这一架构天然适配混合AI。

Borgman强调，Starburst自创立起便采取混合策略，而许多同行（如Snowflake）选择纯云模式。随着大型企业面对多种数据形态的现实，这一姿态经受住了时间考验。

当前，需求最强劲的领域是金融服务：Starburst称其客户包括全球前十大银行中的8家，并因AI驱动而重燃本地部署热情。

在涉及受监管数据的工作负载场景中，客户要求具备可选性与可控性，有时甚至需要隔离（air-gapped）架构运行本地LLM（如基于Llama，或DeepSeek本地版本）且无任何外部调用。

联邦数据平面与Dell的两大方案

Starburst的规划是构建联邦数据平面（Data Plane），在数据湖、数据仓库及业务系统间提供快速且受治理的访问；开放表格式实现存储可移植性；并配备经过验证的本地AI技术栈，实现安全推理与选择性微调，同时通过弹性突发通道（Burst lanes）接入云/Neo-cloud以应对训练高峰。Starburst负责数据平面，Dell则提供两套互补的本地打包方案：

1\. Dell Lakehouse（由Starburst驱动）

OEM集成版本：Starburst作为底层核心，面向希望在本地数据中心获得开箱即用、开放数据平面的买家。

结合基于Iceberg的表与S3兼容对象存储（如PowerScale、ObjectScale、ECS），目标是为客户提供“云化体验、本地运行”的操作模式。

战略价值不仅在于便捷，还能在不同环境中保持治理一致性，无需为数据迁移付出额外代价。

2\. Dell AI Factory（配备NVIDIA）

提供计算平面，包括PowerEdge系统、NVIDIA加速卡、NVIDIA AI Enterprise（涵盖NeMo及NIMs微服务）、经过验证的网络（Ethernet/ROCE或InfiniBand）以及生命周期工具链。

若与Dell Lakehouse结合，客户可获得类设备化体验：一端是具备策略感知的联邦数据访问，另一端是加速、可支持的AI运行环境。

这正是大型银行在内部实现隔离推理与微调，并在需要时外部突发训练的理想模式。

不过，许多金融机构表示，目前仍处于早期阶段，正通过组件组合最大化基础设施效率。

开放格式与战略焦点转移

开放表格式是核心环节之一。Borgman认为，格式之争已结束：“几乎我们看到的每一个新项目如今都采用Iceberg”。

在存储标准化后，战略问题正转向目录元数据与访问策略应放在哪里，以及如何在这一层保留可选性。

我们同意这一观点。访问控制与目录越来越像数据平台的功能，而不再是永久的独立产品，这也是买方必须权衡整合与解耦以保持灵活性的原因。

代理式AI与系统智能层

代理技术将价值推向栈的更高层。Borgman指出，应用厂商（Salesforce、ServiceNow、SAP）与数据平台（Snowflake、Databricks、Starburst）正在进入重叠领域。

Borgman认为SaaS厂商正进入数据平台的领域，而我们的观点略有不同：运营型应用掌握着真正的核心资产：业务逻辑、相关元数据与流程知识。

这些要素能够帮助组织构建企业的数字化表示（Digital Representation）和数据驱动的数字孪生（Digital Twin）。

要实现这一愿景，必须有人掌握“系统智能层”（System of Intelligence），能够解释指标、理解实体与流程，并为代理提供支持。

我们与Borgman的共识是，许多应用厂商正在与数据平台深度合作以避免正面冲突，同时数据平台也在向上延伸。

Starburst采取务实路线，提供自然语言到SQL的会话代理，并由精选数据产品支持，以减少幻觉（hallucination），更重要的是，帮助客户构建自己的任务型代理，从跨孤岛的受治理上下文中获取信息。

这与我们的“Jamie Dimon vs. Sam Altman”框架契合：专有企业上下文（enterprise context），经过组织、治理并可即时检索，正是护城河所在，而混合AI让这一护城河可运营化。

经济驱动与部署决策

经济趋势也在推动相同方向。Borgman指出，十年前，云几乎是默认答案，尤其是在Hadoop浪潮见顶、云弹性碾压脆弱且昂贵的本地部署基础设施时。

如今差距已缩小。工作负载特性是决定因素：

*   试验性高峰与大规模训练更适合云/Neo-cloud；

*   稳态、低延迟推理与选择性微调则越来越倾向本地部署，在这里资本性支出（CapEx）可摊销且无需数据外传。


银行是最先“跳水”的企鹅：模式验证后，其他行业将陆续跟进。

“运行位置”建议矩阵

**阶段**

**最优运行位置**

**核心原因**

基础模型训练

公有/Neo-cloud（超大规模云、CoreWeave）

弹性GPU与快速扩容优势

企业微调（敏感数据）

混合/本地部署

治理、可审计性、成本可预测

RAG与代理推理（生产）

本地部署/混合

低延迟、数据访问控制、可靠性

芯片与生态格局

NVIDIA在该架构中的地位依然核心，因其软件完整性与生态广度。CUDA、Triton、TensorRT、NeMo与NIMs为受监管买家降低了集成风险。

但我们认为，随着技术栈趋于标准化且买方多元化供应来源，芯片市场将更包容：

*   AMD：MI300级别产品在性能/成本及供应方面优势日增，ROCm持续成熟；

*   Intel Gaudi：仍处于追赶阶段，但以以太网优先的横向扩展和TCO敏感部署为特点，随着供应爬坡，尤其在市场紧张时有吸引力；

*   专业厂商：Groq专注超低延迟文本推理；Cerebras适合超大模型及特定细分场景。


值得关注的关键点

若企业希望构建可信的代理系统，必须搭建以受治理数据产品为基础、可持续更新的企业数字化表示（涵盖人、地点、事物与流程）。

这一表示不能只存在于单一厂商的专有云或孤立应用中，必须具备可访问性，并在查询时实施细粒度访问控制，同时将模型访问管理纳入范围，以防敏感字段泄漏至Prompt或Embedding中。

Starburst提出的“灵活、受治理的访问”理念正是契合这一需求：无需重新平台化，而是将现有数据进行联邦化接入，并输送至经过验证的AI运行模式中。

近期执行计划

1.  部署Starburst作为联邦数据平面；统一采用Iceberg与S3兼容对象存储；整合理目录与访问策略。

2.  部署小规模AI Factory（Dell+NVIDIA），用于安全推理、低延迟SLO监控结果。

3.  启动一个受监管的RAG用例（如KYC调查），使用受治理查询刷新本地向量Embedding。

4.  在业务需求合理时增加领域适配器；实施模型访问管理并设立明确里程碑。

5.  建立至Neo-cloud（如CoreWeave）的弹性突发通道（Burst lanes），用于周期性训练，并使用可移植制品（容器、开放运行时）。


关键趋势监测

*   各厂商在NIM类微服务上的趋同，以及推理运行时的标准化；

*   InfiniBand与Ethernet/ROCE的选择权衡，结合成本与运维成熟度优化；

*   监管机构对代理式系统的模型风险管理与审计要求明确化；

*   数据平台厂商在技术栈上移竞争；

*   各竞争者在系统智能层（System of Intelligence）的布局。


结论

我们认为，混合AI是企业的终局状态：敏感、高价值数据应留在原处，将智能迁移至数据所在位置。

Starburst+Dell是一条切实可行的路径：开放、联邦化的数据平面（如基于Starburst的Dell Lakehouse）+基于NVIDIA的本地AI Factory运行时架构，同时保留云/Neo-cloud在弹性与速度上的关键作用。

目前NVIDIA领先，但AMD、Intel及专业厂商的角色正在扩大，帮助买方优化风险、成本与供应链。金融科技公司正在引领，其他市场将随之跟进。

附录：厂商匹配图

层级

**主选方案**

**替代/****适用场景**

联邦访问

Starburst（Trino）

Dremio；Databricks SQL；Presto变种

表格式

Iceberg

Delta（若已投入）；Hudi（小众）

存储

对象/文件

Dell、MinIO；NetApp；Pure、VAST等

推理运行时

NVIDIA AI Enterprise / Triton /   NIMs

vLLM；ONNX Runtime；开源栈

加速器

NVIDIA

AMD（性能/成本优）；Intel Gaudi（以太网扩展）；Groq/Cerebras（细分场景）

网络

NVLink、InfiniBand、Spectrum-X

Ethernet/ROCE（精调）

代理层

Starburst代理+客户自建代理

应用套件代理（Salesforce、ServiceNow、Palantir）并具备回到数据的受治理访问

\----------

参考资料：Vellante, D. (2025, August 13). Hybrid AI is inevitable: Bringing intelligence to the data. The Cube Research. https://thecuberesearch.com/hybrid-ai-is-inevitable-bringing-intelligence-to-the-data/


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
