---
eid: af2c51a5e41d93662c686651a62c2b9038118cd7
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
从存储到AI操作系统：VAST Data的战略转型与市场定位


核心观点

**现状：**

1\. AI技术日益成熟，但数据管理复杂性仍是主要挑战。

2\. 企业面临如何从AI推理中获取实际业务价值的问题。

**问题和挑战：**

1\. 数据分散在边缘设备、本地数据中心和云端，形式多样且难以统一管理。

2\. 企业难以从海量数据中轻松提取价值。

3\. 实时数据更新对于依赖AI智能体的业务至关重要，但实现困难。

4\. AI人才稀缺且成本高昂，许多IT组织面临技能差距。

**解决方案：**

1\. VAST Data Platform统一存储、计算和数据，简化数据管理。

2\. InsightEngine与Nvidia NIM合作，实现实时检索增强生成(RAG)。

3\. 采用DASE架构，消除数据分层，提高数据处理效率。

4\. Cosmos社区平台连接AI从业者与专家，帮助解决技能差距问题。

**未来趋势：**

1\. AI关注的重点从前沿模型转向企业级推理。

2\. 多个AI智能体相互交互的"智能体模型"将成为现实。

3\. VAST定位为AI操作系统领域的领导者，覆盖从训练到推理的全AI生命周期。

4\. 数据管理解决方案将更深度集成到企业IT架构中，但也带来潜在的迁移挑战。

\----------

约一年前，VAST Data推出了Data Platform数据平台，旨在统一存储、计算和数据。该公司的宏观愿景是简化企业将所有数据连接到应用程序和工具的过程，从而将数据转化为智能。

近期，VAST Data与Nvidia携手，推出了InsightEngine，目标是实现实时检索增强生成（Real-Time Retrieval-Augmented Generation，RAG）。

人工智能的复杂性与数据挑战

重新审视VAST Data试图解决的核心问题至关重要。"人工智能很复杂"这一说法并不新颖，也无可争议。人工智能的复杂性源于多方面因素，包括技术、运营和组织层面的挑战。其中，数据管理是人工智能领域最棘手的问题之一。数据分散在各处，从边缘计算设备到本地数据中心，再到云端。此外，数据还存在于支撑业务运营的应用程序中，如企业资源规划（ERP）、客户关系管理（CRM）和人力资源管理（HRM）系统等。数据形式也多种多样，包括结构化数据（如数据库表格）和非结构化数据（如文档、图像等）。


长期以来，企业面临的挑战是：如何轻松地从海量数据中提取价值？以往，这个问题往往难以解决。VAST Data通过其Data Platform及其多个组件来应对这一挑战：

*   **DataStore：**一个可扩展的解决方案，用于存储非结构化数据，不使用数据分层技术——意味着所有数据都是"热数据"，具有关键价值。

*   **DataBase：**一个可扩展的事务型和分析型数据库，整合了传统数据库、数据仓库和数据湖的功能。

*   **DataEngine：**负责快速处理数据，通过触发器和函数（triggers and functions）将其转化为人工智能可用的形式。

*   **DataSpace：**一个全局命名空间，使企业能够轻松访问分布在边缘、托管数据中心、云端或企业数据中心的数据。


总体而言，VAST Data Platform的推出直接针对IT组织如何更轻松地收集、准备和训练大量数据的难题，为大语言模型（Large Language Models，LLM）提供支持，用于人工智能应用。

然而，随着人工智能的发展，这一挑战也在不断演变。随着人工智能技术日益成熟，我们看到讨论焦点从前沿模型（Frontier Models）转向了企业级推理（Enterprise Inference）。新的挑战在于如何让这些经过训练的数据在企业环境中产生实际业务价值，超越简单的聊天机器人等应用。推理（Inference）如何推动业务成果？检索增强生成（RAG）是否是解决方案？对此，VAST Data的回答是：就目前形式而言，RAG并非完整的答案。

InsightEngine通过Nvidia NIM实现实时RAG

InsightEngine是VAST Data为帮助企业充分发挥AI推理（Inference）价值而推出的解决方案。通过与Nvidia的合作，InsightEngine能为用户或其他应用程序发起的查询提供更精准、更具情境相关性的响应。Nvidia推理微服务（Nvidia Inference Microservices，NIM）是Nvidia开发的框架，旨在让企业更高效、精准地将训练好的数据应用于各种场景。

借助与NIM的集成，InsightEngine能在VAST的DataBase产品中生成向量（vector）和图（graph）嵌入。每当产生新数据时，系统会实时创建向量嵌入以更新数据库。这些向量、图和表格数据随后用于检索增强生成（RAG）。最终，VAST的向量数据库能够在数万亿嵌入的规模下实现高度精确且实时的RAG应用。


实时RAG的价值因推理的具体应用场景而异，对某些组织来说可能并非关键。然而，对于那些依赖AI智能体（AI Agents）执行任务和关键业务应用的场景——尤其是多个AI智能体相互交互时——缺乏实时数据可能会造成严重问题。如果你认为这种"智能体模型"（指AI智能体在企业环境中相互交互的模式）过于超前，其实并非如此。更准确地说，它确实代表着未来趋势，而这种未来正在快速成为现实。

那么，这一切是如何实现的？VAST采用了一种分离式（Disaggregated）、全共享（Share-Everything）架构。这种架构源自传统存储架构的演进，但设计更加宽泛且扁平化。这种设计消除了数据分层的概念，使所有数据都被视为"热数据"。正因如此，InsightEngine能够迅速从企业应用中摄取数据，并在VAST的DataBase中进行向量化处理。无论是对象（Object）、文件（File）、表格（Table）还是图（Graph）等数据，都存储在这个事务型/分析型数据库中以供检索使用。当启用实时RAG时，InsightEngine还能对大语言模型进行微调。

Cosmos：人工智能需要集体智慧

VAST此次公告中最易被忽视但可能对企业IT最具价值的部分是Cosmos。Cosmos是VAST创建的一个社区平台，旨在直接连接AI从业者与AI专家。尽管每个组织都希望能聘请20名博士来设计和部署AI方案，但现实是AI人才稀缺且成本高昂。虽然VAST Data Platform和InsightEngine旨在简化AI的部署和运营，但"简化"是相对的。对许多IT组织而言，这一过程仍然复杂，技能差距依然是个棘手问题。

通过Cosmos，IT专业人士可以加入一个论坛，与同行和专家互动，更好地了解最佳实践，并解决那些看似难以应对的挑战。这不仅仅是将用户连接到VAST的支持团队，更是让他们能与面临相同问题的其他用户以及来自大型咨询公司和硬件/软件供应商的专家进行交流。

当然，这类社区的价值取决于用户的活跃度和管理质量。如果这个社区最终沦为Accenture、德勤（Deloitte）等公司的营销工具，它很快就会失去吸引力。尽管如此，这个平台确实蕴含巨大潜力。

VAST的产品独特性评估

VAST去年推出Data Platform时，成为首家将如此全面的数据管理功能引入存储领域的供应商。InsightEngine的推出进一步强化了VAST的差异化优势。然而，NetApp最近发布的ONTAP平台集成了AI引擎，能够完成大部分人工智能数据管道（AI Data Pipeline）的核心功能，为VAST带来了竞争压力。

在高性能存储领域，VAST的主要竞争对手可能是Weka。Weka同样拥有面向生成式AI的独立数据平台，其云原生（Cloud-Native）架构在某种程度上与VAST的设计理念相近，这是因为Weka从零开始为高性能场景构建其解决方案。

与Nvidia合作推出InsightEngine后，VAST的架构优势更加突出。这不仅扩展了其在AI数据管道上的覆盖范围，还贯穿整个AI生命周期，从训练（Training）到推理（Inference）全面支持客户需求。VAST的客户群包括Zoom、NASA、Pixar和GPU云服务商CoreWeave等对数据处理和性能要求极高的企业和组织。

VAST的市场策略影响

VAST本质上是一家数据管理公司。尽管其早期聚焦于高性能存储设计，但这显然是为其数据管理战略奠定基础。公司成功构建了存储和数据管理平台，这从其超过90亿美元的市场估值可见一斑。

有两个关键点值得关注。首先，VAST主要面向在数据管理方面面临重大挑战的公司，可以说是瞄准了行业顶级客户群。VAST无疑将在这一市场继续取得成功，但问题在于其技术能否有效向下延伸，覆盖更广泛的目标市场。更进一步，VAST是否有意愿进军更大规模的市场？

其次，作为VAST的潜在客户，需要考虑其产品部署的深度。一旦部署了VAST Data Platform，迁移出该生态系统并非易事。这并非缺点，但对于任何考虑支持其AI战略的企业IT组织而言，这都是一个需要审慎评估的因素。

InsightEngine与VAST的长期发展战略

VAST的发展轨迹一直令人瞩目。从一家颠覆高性能计算（HPC）市场的存储公司，到如今宣称自己是AI操作系统（AI OS）领域的领导者，VAST始终保持着"先行者"的姿态。

去年推出Data Platform时，业界对其理念理解不足。部分原因在于，VAST走在了市场前沿，探讨AI数据管道、全局命名空间（Global Namespace）、分离式全共享架构（Disaggregated and Shared-Everything，DASE）和DataEngine等概念，而当时大多数公司还在围绕大语言模型（LLM）和ChatGPT展开讨论。InsightEngine的推出使VAST Data Platform的定位更加清晰，展示了该公司如何成为整个AI生命周期中不可或缺的一部分——从数据发现和准备到训练与推理的全程覆盖。

我的唯一建议是：AI仍然极其复杂。尽管VAST已大大简化了这一过程，但迄今为止，AI市场的失败案例仍远多于成功案例。因此，建议充分利用Cosmos和其他社区资源，与专家交流，确保在初期奠定坚实基础。

\----------

参考资料：Kimball, Matt, and Moorhead, Patrick. "VAST Data Deepens Its AI Enablement With InsightEngine." Forbes, October 7, 2024. https://www.forbes.com/sites/moorinsights/2024/10/07/vast-data-deepens-its-ai-enablement-with-insightengine/


\---【本文完】\---

近期受欢迎的文章：

1.  [数据平台的崛起与彻底重塑](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494697&idx=1&sn=41a30291be482a10fcc422860aeda7b0&chksm=ce883722f9ffbe346b33ec22421137abcf739342dacdbe0383817444f9db2632008b5c908c57&scene=21#wechat_redirect)

2.  [Snowflake与Databricks：数据平台的竞争与演进](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247497528&idx=1&sn=b1bbcee5a4b9a2b63806a76c18fbab62&chksm=ce882c33f9ffa52509fa54bdf9138ddf4d6a7fae98f7440b8f4ba2d532fef9c12533ba4f71e4&scene=21#wechat_redirect)

3.  [Pure Storage：我们致力于成为领先的AI数据平台](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495256&idx=1&sn=fc3eeb022de2b8800ff1454bcb206ed8&chksm=ce883553f9ffbc450c8e6d860cb9d3424451553da15e4a187e346dbac74c4cec1429edd8058b&scene=21#wechat_redirect)

4.  [数据平台的崛起：AI全面重构企业数据框架](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247492360&idx=1&sn=06f1cea548e0fb8e13d185870d5ea1b5&chksm=ce883803f9ffb1158d093fa040347c26ed2a5c08695d2b61d0f893de107f1e64fe6e954a7d85&scene=21#wechat_redirect)

5.  [Meta：AI基础设施的未来（演讲/PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247498808&idx=1&sn=0a5e9311ee9e534711f32f181c6c2ca9&chksm=ce882733f9ffae253ea4b7a5e8b063d7f2cd8418375f42c1be58e79519af9fee367b747bb941&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
