---
eid: ab40d3d4ecd7adfdb632ed8bc42a898618953986
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
NVIDIA GTC 2025主题演讲-总结


黄仁勋金句

*   AI的计算革命：AI从检索式计算转向生成式计算，从预存数据到生成答案，彻底改变了计算的每一层。

*   AI工厂的诞生：未来的数据中心将成为AI工厂，唯一任务是生成令牌，这些令牌将重构为音乐、文字、视频和研究成果。

*   推理需求的爆炸式增长：代理AI和推理所需的计算量比去年预计高出100倍，推理将成为未来十年的核心工作负载。

*   规模定律的突破：AI的扩展不再是单一问题，而是数据、训练和算法三重挑战的结合。

*   物理AI的未来：理解物理世界的AI将开启机器人时代，这是下一波技术浪潮。

*   加速计算的生态：CUDA和其庞大的安装基础让加速库无处不在，GTC是这一生态的见证。

*   行业全覆盖：AI将从云端走向边缘、企业和机器人，赋能每一行业。

*   技术的节奏：我们以年度节奏推进AI基础设施建设，确保规划的可预测性。

*   能效决定一切：未来的AI工厂受限于能源，性能提升必须以能效为前提。

*   开源的力量：Dynamo和GROOT-N1的开源将加速行业协作，构建更智能的AI生态。


产品发布

1. 芯片类（GPU/CPU）

产品名称

类型

关键特性

发布时间/计划

应用领域

GeForce 5090

GPU（消费级）

体积较GeForce 490缩小30%，散热效率提升30%，性能大幅提高，集成AI路径追踪技术（100% path-traced）。

已发布并售罄

游戏、图形渲染

Blackwell

GPU（数据中心级）

已量产，单芯片双GPU die，570TB/s内存带宽，MVLink 72连接72个GPU，1 exaflops算力。

全面量产

AI推理、数据中心

Blackwell Ultra

GPU（数据中心级）

算力提升1.5倍，新增注意力指令，内存增至288GB，网络带宽增至2倍，基于Blackwell架构优化。

2025下半年

高性能AI训练与推理

Vera Rubin

GPU+CPU（超级芯片）

新一代架构，含CX9 GPU、Vera   CPU、HBM4内存，MVLink 144连接144个GPU，性能大幅提升。

2026下半年

数据中心、AI基础设施

Rubin Ultra

GPU（数据中心级）

15 exaflops算力，4.6PB/s带宽，MVLink 576，单机架600千瓦，2500万组件。

2027下半年

超大规模AI计算

2. 服务器/工作站类

产品名称

类型

关键特性

发布时间/计划

应用领域

DGX Spark

个人超级计算机

20核CPU（与MediaTek合作），128GB GPU内存，1 petaflops算力，基于Blackwell Ultra平台。

已接受预订

AI开发、数据科学

DGX Station

工作站

液冷设计，20 petaflops算力，72核CPU，含HBM内存和PCIe插槽，支持Blackwell架构。

已接受预订

AI研究、工程设计

3. 网络硬件类

产品名称

类型

关键特性

发布时间/计划

应用领域

Spectrum-X光子系统

网络交换系统

1.6Tb/s硅光子技术，基于微环谐振器调制器（MRM），节省数十兆瓦功耗，512端口支持大规模扩展。

2025下半年投产

数据中心网络、AI集群

4. 软件类

产品名称

类型

关键特性

发布时间/计划

应用领域

Dynamo

AI操作系统

开源，支持张量并行、流水线并行、专家并行，优化预填充与解码分离，提升AI工厂效率。

已发布

AI推理、数据中心管理

Omniverse

数字孪生平台

新增Cosmos模块，生成无限物理环境数据，用于AI工厂设计和机器人训练，支持实时模拟优化。

已更新

数据中心设计、机器人开发

Newton

物理引擎

与DeepMind、Disney Research合作，GPU加速，优化细粒度刚体/软体模拟，支持机器人触觉反馈训练。

已发布（部分开源2025年）

机器人仿真、物理AI

CUDA-X库更新

加速库套件

包括CuNumeric（NumPy加速）、CuLitho（光刻）、Aerial（5G）、CuOpt（优化，已开源）、Warp（物理仿真）、QDSS（CAE求解）。

已发布/部分开源

多领域科学计算、产业应用

5. 模型类

产品名称

类型

关键特性

发布时间/计划

应用领域

Isaac GROOT-N1

机器人基础模型

开源，支持快慢思维架构（感知推理+精准控制），适用于人形机器人多任务、多环境训练。

已发布并开源

人形机器人、物理AI

Llama Nemotron

推理模型

开源，集成于NIMs（NVIDIA推理微服务），支持企业级推理，运行于DGX Spark/Station及云端。

已发布并开源

企业AI、智能代理


一、开场与GTC概述

NVIDIA首席执行官黄仁勋（Jensen Huang）在GTC 2025主题演讲中热情开场，欢迎观众通过人工智能技术“虚拟”访问NVIDIA总部。他强调本次演讲无脚本、无提词器，展现了对内容的自信。他特别感谢了赞助商，指出GTC覆盖医疗、交通、零售及计算等多个行业，凸显其跨领域影响力。

GTC的起源与发展：GTC起源于GeForce显卡系列。本次展示的GeForce 5090是25年技术积累的成果。与上一代GeForce 490相比，其体积缩小30%，散热效率提升30%，性能显著提高，这得益于人工智能技术的深度融合。

AI与图形技术的协同创新：GeForce引入的CUDA编程模型奠定了AI发展的基础，而AI反过来推动了计算机图形学的革命。当前实时图形渲染实现100%路径追踪（path tracing），每渲染一个像素，AI可推断另外15个像素。这种方法不仅提升效率，还确保了时间稳定性（temporal stability），展现了AI在图形计算中的突破性应用。

二、人工智能的演进与AI工厂概念

黄仁勋回顾了AI发展的三个阶段，并将其视为推动行业革新的浪潮，同时提出了“AI工厂”的概念。


1\. 感知AI阶段（Perception AI）：

*   时间：约十年前起步。

*   应用：计算机视觉、语音识别。

*   意义：标志着AI从学术研究走向公众视野。


2\. 生成AI阶段（Generative AI）：

*   时间：近五年快速发展。

*   应用：跨模态生成，如文本转图像、图像转文本、文本转视频、氨基酸序列生成蛋白质结构等。

*   变革：计算模式从传统的检索式计算（retrieval computing）转向生成式计算（generative computing）。以往计算依赖预存内容检索，而现在AI能够理解上下文并动态生成答案，重塑了整个计算体系。


3\. 代理AI与物理AI阶段（Agentic AI & Physical AI）：

代理AI：

*   定义：具备自主能力的AI，能感知环境、理解上下文、进行推理、规划并执行任务。

*   技术特点：支持多模态信息处理（如解析网页、视频内容并从中学习），核心在于推理能力（reasoning）。

*   意义：近两三年的重大突破，开启AI自主化新阶段。


物理AI：

*   定义：理解物理世界的AI，掌握摩擦、惯性、因果关系及物体恒存性（object permanence）等概念。

*   应用：赋能机器人技术。

*   前景：将推动机器人产业成为下一波技术浪潮。


AI工厂的兴起：

*   AI最初依托云端基础设施发展，因其需要强大的计算资源支持。如今，AI工厂的概念应运而生，专注于生成“令牌”（tokens），这些令牌可转化为文本、图像、视频、化学结构等多样化输出。数据中心正从传统架构转型为AI工厂，全球计算产业迎来从检索式到生成式的平台级变革。


三、AI规模定律：从单一到三重（From One to Three Scaling Laws）

黄仁勋深入剖析了AI发展的三大核心挑战，并指出计算需求的超预期增长。


1\. 数据生成问题：

*   本质：AI是数据驱动的科学，需要海量数字经验来训练模型。

*   挑战：如何高效获取足够的数据？


2\. 训练效率问题：

*   目标：实现超人类速率的训练，避免人工干预的瓶颈（human-in-the-loop）。

*   挑战：如何让AI以超实时（super real-time）速度学习？


3\. 规模定律（Scaling Laws）：

*   目标：设计算法，使更多数据或计算资源投入能显著提升AI性能。

*   发现：过去一年，业界普遍低估了计算需求。由于代理AI和推理能力的引入，所需计算量较去年预计高出100倍。


推理需求激增的原因：

*   从单次预测到逐步推理：早期大语言模型（如ChatGPT）依赖单次预测（one-shot），如今AI通过“思维链”（Chain of Thought）、一致性检查（consistency checking）等逐步推理解决问题。

*   令牌生成量增加：例如，一个婚礼座位优化问题，传统模型生成439个令牌（结果错误），而推理模型生成近9000个令牌（结果正确），令牌量增长数十倍。

*   计算复杂度提升：更多令牌需要更复杂的模型和更快的响应速度，计算需求呈几何级增长（例如，10倍令牌量 × 10倍速度 = 100倍计算量）。


训练技术突破：

*   强化学习（Reinforcement Learning）：利用可验证结果（verifiable results）生成合成数据。例如，通过已知答案的数学问题（如二次方程、毕达哥拉斯定理）训练AI，摆脱人工标注限制。

*   合成数据生成：生成数万亿令牌，解决数据稀缺问题，推动训练规模化。


AI产业拐点：

*   出货量证据：对比Hopper（上一代GPU）与Blackwell（新一代GPU）的出货量，AI基础设施需求显著增长。

*   资本投入预测：至2030年，全球数据中心资本支出预计达1万亿美元，反映从通用计算向加速计算的转型。


四、加速计算库（CUDA-X加速库）

黄仁勋详细介绍了NVIDIA的CUDA-X加速库，强调其在多领域的应用价值。


核心理念：加速计算不仅依赖硬件，还包括编程模型和软件库的完整生态。CUDA的广泛部署（覆盖云端、数据中心和个人设备）为这些库提供了坚实基础。

关键加速库：

*   CuNumeric：针对Python最常用的NumPy库提供零代码修改的加速方案。

*   CuLitho：计算光刻库，与台积电（TSMC）、三星、ASML等合作，优化芯片制造流程。

*   Aerial：将GPU转化为5G无线电基站，支持AI增强无线网络（AI RAN）。

*   CuOpt：优化多约束数学规划问题（如供应链、航班调度），已开源并与IBM CPLEX等集成。

*   Warp：GPU加速的物理仿真Python库，适用于实时模拟。

*   QDSS：加速计算机辅助工程（CAE）稀疏矩阵求解，与Cadence、Synopsys等合作。


行业意义：这些库覆盖物理学、生物学、多物理场、量子计算等领域，推动科学计算和产业应用的加速。CUDA生态的成功依赖于全球开发者的参与，而GTC正是这一生态的集中体现。

五、AI赋能全行业（AI for Every Industry）

黄仁勋强调AI将从云端扩展至各行业，提供定制化解决方案。


云服务提供商（CSPs）：

*   需求：尖端技术、全栈解决方案、丰富的开发者生态。

*   案例：AWS、Azure、GCP、OCI等大规模采用NVIDIA技术构建AI基础设施。


边缘计算：

*   合作：NVIDIA与T-Mobile、Cisco、Cus ODC推出全栈AI无线网络解决方案。

*   意义：每年千亿美元的通信基础设施将融入AI，通过强化学习优化信号处理和流量管理。

*   自动驾驶（Autonomous Vehicles）：

*   发展历程：自AlexNet突破以来，NVIDIA十年深耕自动驾驶技术。

*   新合作：与通用汽车（GM）携手，覆盖制造流程优化、企业管理和车载AI开发。

*   安全系统（Halos）：推出Halos安全框架，700万行代码经第三方评估，确保多样性、透明性和可解释性。

*   技术支持：Omniverse与Cosmos生成合成数据，支持闭环训练和模型提炼，赋能Waymo、Waabi、Tesla等企业。


六、Blackwell架构与数据中心转型

黄仁勋详细介绍了Blackwell架构及其对AI工厂的推动作用。


Blackwell架构设计：

*   现状：已量产，采用液冷设计，单机架包含60万组件，功耗120千瓦，算力达1 exaflops（百亿亿次浮点运算）。

*   技术创新：从Hopper的集成式NVLink升级为Blackwell的解耦式NVLink（MVLink 72），连接72个GPU，内存带宽达570TB/s。

*   结构特点：单芯片集成两个GPU die，实现极致扩展。


推理计算的挑战：

*   需求：推理是AI工厂的核心任务，需生成大量令牌，同时兼顾低延迟和高吞吐量。

*   权衡：高令牌生成量提升AI智能，但需控制响应时间以满足用户体验。

*   性能提升：Blackwell MVLink 72搭配Dynamo软件，推理性能较Hopper提升40倍。


Dynamo操作系统：

*   功能：管理复杂AI工作负载，包括张量并行（tensor parallel）、流水线并行（pipeline parallel）、专家并行（expert parallel），并实现预填充（prefill）与解码（decode）分离。

*   意义：作为AI工厂的操作系统，已开源，推动行业协作。


Omniverse数字孪生：

*   应用：为AI工厂设计数字孪生，优化功耗、冷却和网络拓扑。

*   合作：与Vertiv、Schneider Electric集成，加速数据中心部署。


七、NVIDIA技术路线图


黄仁勋公布了NVIDIA的年度产品规划，体现技术迭代的节奏。

*   Blackwell Ultra（2025下半年）：算力提升1.5倍，新增注意力指令，网络带宽增至2倍。

*   Vera Rubin（2026下半年）：全新CPU/GPU（CX9）、HBM4内存、MVLink 144连接144个GPU。

*   Rubin Ultra（2027下半年）：算力达15 exaflops，带宽4.6PB/s，MVLink 576，单机架功耗600千瓦，组件数2500万。


网络与光子技术：

*   Spectrum-X：将以太网性能提升至Infiniband水平，与Cisco合作普及企业AI网络。

*   硅光子学（Photonics）：推出1.6Tb/s硅光子系统，基于微环谐振器调制器（MRM），节省数十兆瓦功耗，2025下半年投产。


八、企业计算新硬件

黄仁勋推出了面向企业的新硬件系列，满足AI开发需求。

DGX Spark：20核CPU、128GB GPU内存、1 petaflops，面向软件工程师和数据科学家。

DGX Station：液冷设计、20 petaflops、72核CPU，定位AI时代的工作站。


存储创新：从检索式存储转向语义式存储，GPU加速数据嵌入。

合作生态：与Dell、HP、Lenovo等OEM合作，提供企业级AI基础设施。

九、物理AI与机器人产业

黄仁勋预测机器人将成为下一个万亿级产业。


核心挑战：数据生成、模型架构、规模定律。

解决方案：

*   Omniverse与Cosmos：生成无限物理环境数据，解决数据稀缺问题。

*   Isaac GROOT-N1：开源人形机器人基础模型，支持快慢思维架构，已开放给开发者。

*   Newton物理引擎：与DeepMind、Disney Research合作，GPU加速，优化细粒度物理模拟。


产业前景：仓库、工厂、汽车及人形机器人应用广泛，至2030年全球劳动力缺口预计达5000万，机器人将填补需求。

十、总结与未来展望


黄仁勋总结GTC 2025核心内容：

*   1\. Blackwell量产：需求旺盛，标志AI基础设施进入新阶段。

*   2\. 推理性能突破：MVLink 72与Dynamo提升40倍性能，推理成为未来十年关键工作负载。

*   3\. 年度规划：明确的路线图支持AI基础设施长期布局。

*   4\. 多领域布局：云端、企业、机器人三大AI基础设施齐头并进。


他以机器人Blue的互动结束，强调NVIDIA致力于加速科学进步与产业革新。


\---【本文完】\---

近期受欢迎的文章：

1.  [摩根士丹利：ASIC加速发展，NVIDIA主导地位难以撼动](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502594&idx=1&sn=12557fd1fcd5cd1ab424dc9928698c64&scene=21#wechat_redirect)

2.  [突破3200 Gbps：AWS高性能GPU内存传输的优化与实现](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502536&idx=1&sn=5b1fed83015b74ea21c9c7a50db97ac1&scene=21#wechat_redirect)

3.  [Test-Time Scaling简介](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502688&idx=1&sn=7f75815b0033bf188baa5cf7e73f6525&scene=21#wechat_redirect)

4.  [IBM FlashSystem C200：技术解析与评估](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502915&idx=1&sn=535a30aba91bae49d408a61acda1a8d5&scene=21#wechat_redirect)

5.  [深入探讨新型存储器及问答](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502936&idx=1&sn=f5f85e2f66371970f5b2b0b6e3bcea92&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
