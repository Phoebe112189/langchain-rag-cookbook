---
eid: b329635a365911253806ae0f472ac94c1335a006
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
NVIDIA CEO Jensen Huang COMPUTEX 2025演讲要点


1\. AI基础设施重塑全球产业：NVIDIA定位为AI基础设施引领者，AI工厂（区别于传统数据中心）将成为全球各行业、地区和企业的核心，堪比电力与互联网，预计市场规模达数万亿美元。


2\. 新产品赋能AI与机器人创新：

*   GeForce RTX 5060：利用AI驱动的DLSS神经渲染技术，实现高效实时光线追踪，革新计算机图形性能。


*   Grace Blackwell GB300：全新AI计算系统，推理性能提升1.5倍，配备更高带宽HBM内存和网络，助力思考型AI大规模应用。


*   DGX Spark与DGX Station：面向AI开发者的个人AI超级计算机，提供1 petaflops性能，支持万亿参数模型运行。


*   RTX Pro企业服务器：兼容x86架构，适配企业级AI代理（如数字营销、客户服务），兼具高吞吐量与低延迟。


3\. NVLink Fusion开放生态战略：推出NVLink Fusion，助力客户整合定制ASIC、CPU与NVIDIA GPU，构建半定制AI基础设施，与联发科、富士通、Cadence等合作，扩展AI超级计算机生态。


4\. AI技术突破与跨行业应用：

*   Agentic AI与物理AI：AI进化至具备推理、工具使用及协作能力的Agentic AI，以及理解物理世界（如惯性、因果）的物理AI，驱动机器人和自动驾驶创新。


*   GR00T-Dreams与Cosmos：通过AI生成大规模合成数据，解决机器人训练数据短缺，显著降低人类演示成本。


    NVIDIA IQ与AI数据平台：针对企业非结构化数据的语义查询平台，与VAST Data、Dell、IBM等合作，提升15倍检索速度和50%查询质量。


5\. 企业IT重塑与AI运营：重构企业IT的计算、存储和网络，推出AI Ops软件层，助力AI代理的模型微调、评估与安全管理，与Crowdstrike、Elastic等合作，应对2030年全球3000万至5000万劳动力短缺。


6\. 机器人与数字孪生引领工业革命：

*   Isaac GR00T与Jetson Thor：开源机器人操作系统与专用处理器，赋能自主系统及人形机器人研发。


*   Omniverse数字孪生：与台积电、富士康、纬创等合作，构建工厂、设备及城市数字孪生，优化机器人训练与智能制造，助力未来三年全球5万亿美元新工厂投资。


7\. 台湾AI超级计算机计划：携手富士康、中国台湾、台积电，在中国台湾建设首个AI超级计算机，强化本地AI与机器人生态。


8\. NVIDIA新总部落地：宣布在台北北投士林建设“NVIDIA Constellation”新总部，扩大在台研发与运营规模。


比较：NVIDIA CEO Jensen Huang 2025年COMPUTEX与GTC Keynote

1\. 概述

GTC 2025技术主题：GTC keynote聚焦AI基础设施的全面演进，阐述AI发展阶段：感知AI、生成式AI、代理式AI（Agentic AI，指具备自主感知、推理和行动能力的AI）、物理AI（Physical AI，理解物理世界规律的AI）。硬件方面，GTC确认Blackwell架构全面量产，公布Vera Rubin和Rubin Ultra未来路线图，推出DGX Spark和DGX Station企业计算平台。软件方面，发布Dynamo（AI工厂操作系统）、Llama Nemotron推理模型，并开源加速计算库（如cuDSS、cuOpt）。GTC还展示了Omniverse和Cosmos在合成数据生成中的作用，以及Newton物理引擎的开发。

COMPUTEX 2025技术主题：COMPUTEX延续GTC的AI工厂（AI Factory）与机器人主题，聚焦AI能力向企业IT、电信和区域生态的扩展。新增重点包括：NVLink Fusion开放生态支持半定制AI基础设施、NVIDIA IQ数据平台革新企业语义查询、AI Ops（AI运营）软件层赋能企业AI管理、Isaac GR00T N1.5开源加速人形机器人开发。COMPUTEX宣布与Foxconn、中国台湾、TSMC合作在台湾建设首个AI超算中心，并设立NVIDIA Constellation园区，强化亚太AI生态布局。

COMPUTEX新增技术重点：COMPUTEX推出RTX Pro企业服务器，扩展DGX系列生态，深化Aerial支持的AI-RAN（AI驱动无线接入网）应用，引入NVLink Fusion、NVIDIA IQ、AI Ops等技术，填补企业IT和电信市场空白。台湾AI超算中心和NVIDIA Constellation园区凸显区域战略，预计推动全球AI基础设施投资向亚太倾斜。

2\. 产品更新

1\. RTX Pro企业服务器与Omniverse服务器

技术规格：搭载8个Blackwell架构RTX Pro 6000 GPU，集成CX8交换网络芯片（兼具交换和网络功能），实现GPU间（东-西向）800 Gbps高带宽通信。支持x86架构，兼容传统企业IT软件栈（VMware、Red Hat、Kubernetes、Citrix Virtual Desktop），运行Omniverse平台。推理性能显著提升，Llama 70B模型较Hopper H100提升1.7倍，DeepSeek R1模型提升4倍。

应用场景改进：专为企业级代理式AI设计，支持文本、图像、视频等多模态AI代理，适用于数字营销、客户服务、芯片设计、供应链管理等场景。兼容传统IT环境，满足企业无缝集成AI的需求，填补GTC未覆盖的企业IT市场。

对比GTC：GTC未提及RTX Pro企业服务器，DGX Spark和DGX Station定位AI开发者和研究者，而RTX Pro面向企业IT，提供更高兼容性和多模态AI支持。

2\. Grace Blackwell GB300（升级版）

技术规格：相较GTC介绍的Grace Blackwell NVL72，GB300为升级版，芯片推理性能提升1.5倍，HBM3内存增加1.5倍，网络带宽提升2倍。系统保持相同架构和物理/电气接口，40 PFLOPS性能媲美2018年Sierra超算（18000 Volta GPU）。

应用场景改进：优化推理时间扩展（Inference-Time Scaling，指支持思考型AI生成大量推理tokens），适用于AI工厂中的高密度推理工作负载，如大规模语言模型推理和实时AI代理。

对比GTC：GTC首次介绍Grace Blackwell NVL72，COMPUTEX确认GB300升级版，强调推理性能和量产进展（2025年Q3）。

3\. GeForce RTX 5060

技术规格：基于Blackwell架构，支持全像素路径追踪，集成DLSS神经渲染技术（AI预测9/10像素，1/10像素计算），由ASUS、MSI生产。相较GTC的GeForce RTX 5090，GeForce RTX 5060为中端消费级产品。

应用场景改进：面向游戏、创意设计和轻量级AI图形应用，AI驱动的光线追踪提升帧率和图像质量，扩展Blackwell架构在消费市场的覆盖。

对比GTC：GTC聚焦高端GeForce RTX 5090，COMPUTEX新增GeForce RTX 5060，覆盖中端市场，强化GeForce生态。

4\. DGX Spark与DGX Station生态扩展

技术规格：DGX Spark（1 PFLOPS，128 GB HBM内存）和DGX Station（20 PFLOPS，72 CPU核心，HBM内存）在GTC发布，COMPUTEX确认全面量产，新增OEM合作伙伴（Dell、HPE、ASUS、MSI、Gigabyte、Lenovo、Boxx、Lambda）。DGX Station支持1万亿参数模型推理（如Llama 70B的超大规模版本）。

应用场景改进：DGX Spark面向AI原生开发者，适合本地原型开发；DGX Station针对高性能AI研究，支持企业级大模型推理。COMPUTEX扩展市场可得性，覆盖企业IT和个人工作站。

对比GTC：GTC首次发布两款产品，COMPUTEX确认量产时间（数周内）并扩展OEM生态，强化市场推广。

3\. 技术更新

1\. NVLink Fusion开放生态

技术描述：NVLink Fusion支持半定制AI基础设施，通过NVLink芯片let和IP授权，集成客户自定义ASIC、TPU或CPU（如Fujitsu、Qualcomm）与NVIDIA GPU，实现无缝互联。兼容Spectrum-X和InfiniBand网络，合作伙伴包括MediaTek、Astera Labs、Marvell、Cadence、Synopsys。

对比GTC：GTC聚焦NVLink 72的纵向扩展（scale-up），COMPUTEX引入NVLink Fusion，开放生态支持客户定制AI工厂，降低对NVIDIA全栈方案的依赖。

技术意义：芯片let和IP授权打破AI基础设施封闭性，满足超大规模云服务商和行业（如电信、金融）的定制需求，加速AI生态多样化。

2\. NVIDIA IQ AI数据平台

技术描述：NVIDIA IQ（智能查询）为企业存储提供GPU加速的语义查询平台，针对非结构化数据（CRM、知识库等）进行嵌入、索引、搜索和排序。集成开源Llama Nemotron推理模型和Nemo Retriever，查询速度提升15倍，结果准确率提升50%。蓝图开源，与VAST、Dell、Hitachi、IBM、NetApp等合作。

对比GTC：GTC提及存储向语义访问转型，未具体实现。COMPUTEX推出NVIDIA IQ，填补企业非结构化数据处理空白，赋能代理式AI应用。

技术意义：从检索式SQL转向语义驱动，激活企业数据资产，助力构建知识驱动的AI代理（如销售规划、客户支持）。

3\. AI Ops软件层

技术描述：AI Ops（AI运营）为企业IT提供新软件层，负责代理式AI的模型微调、评估、防护和安全管理。集成NVIDIA库和模型，与CrowdStrike、DataRobot、Elastic、Trend Micro（台湾）等合作，类似HR管理人类员工。

对比GTC：GTC介绍Dynamo为AI工厂操作系统，未明确企业IT管理。COMPUTEX提出AI Ops，针对企业提供标准化AI管理框架。

技术意义：提升企业AI的可控性和安全性，推动代理式AI从实验到生产，适应2030年预计3000-5000万劳动力短缺的数字员工需求。

4\. Isaac GR00T N1.5开源与GR00T-Dreams

技术描述：Isaac GR00T N1.5为开源人形机器人基础模型（GTC发布Isaac GR00T N1），集成合成数据生成、模仿学习和强化学习，支持多任务、多环境操作，已下载6000次。GR00T-Dreams基于Cosmos，从2D视频生成3D动作轨迹，降低人类演示成本，加速机器人策略开发。

对比GTC：GTC发布Isaac GR00T N1和Cosmos的自动驾驶应用，COMPUTEX升级至Isaac GR00T N1.5并开源，推出GR00T-Dreams强化机器人训练。

技术意义：开源和3D轨迹生成降低机器人开发门槛，结合Omniverse数字孪生，解决数据瓶颈，推动人形机器人在制造、物流领域的落地。

5\. AI-RAN与电信进展

技术描述：Aerial库优化GPU加速的5G/6G RAN（无线接入网），实现与ASIC同等性能（数据速率/功耗比），支持AI-RAN（AI优化无线网络资源分配）。合作伙伴包括SoftBank、T-Mobile、Vodafone、Nokia、Samsung、Kyocera、Fujitsu、Cisco。

对比GTC：GTC提及Aerial和T-Mobile合作，COMPUTEX扩展合作伙伴范围，强调AI-RAN商业化，突出电信行业转型。

技术意义：AI-RAN提升频谱效率和网络可靠性，为V2X通信和自动驾驶提供低延迟支持，助力电信向软件定义网络演进。

6\. 台北AI超算中心与NVIDIA Constellation

技术描述：COMPUTEX宣布与Foxconn、中国台湾、TSMC合作，在台湾建设首个AI超算中心，基于Blackwell和NVLink架构，为AI研究和机器人开发提供基础设施。NVIDIA Constellation园区（北投士林）作为新台湾总部，增强区域研发能力。

对比GTC：GTC未提及区域项目，COMPUTEX突出台湾在全球AI生态的核心地位，强化亚太布局。

技术意义：超算中心为台湾AI研究提供高性能计算资源，Constellation园区吸引人才和合作，推动区域AI产业升级。

4\. 行业影响

1\. 数据中心：

NVLink Fusion：支持半定制AI基础设施，降低云服务商和行业客户的构建成本，预计推动AI工厂从标准化向定制化演进，适应推理、训练等多样化工作负载。GTC预测2030年数据中心投资达1万亿美元，NVLink Fusion将加速这一进程。

NVIDIA IQ与AI Ops：为企业IT提供语义存储和AI管理框架，激活非结构化数据资产，助力金融（如Capital One的AI框架）、制造（如TSMC的AI研究）等行业构建代理式AI应用（如供应链优化、客户服务）。预计到2030年，企业AI市场因高效数据利用而显著增长。

2\. 自动驾驶：

间接赋能：RTX Pro企业服务器和AI Ops为自动驾驶数据处理和模型管理提供企业级基础设施，结合GTC的Cosmos和Omniverse，车企可高效生成合成训练数据，缩短开发周期。

AI-RAN支持：AI-RAN优化5G/6G网络，提供低延迟、高可靠的V2X通信，预计加速L4/L5级自动驾驶商业化，增强车联网（V2X）应用。

3\. 机器人：

Isaac GR00T N1.5与GR00T-Dreams：开源和3D轨迹生成降低人形机器人开发成本，吸引初创企业和研究机构，预计推动机器人应用于物流、制造、家庭服务。结合Omniverse数字孪生（如Foxconn的异构机器人测试），解决数据稀缺问题，加速工业4.0转型。

AI工厂支持：RTX Pro和DGX系列的高性能推理能力支持多机器人协同操作，预计到2030年，机器人市场因劳动力短缺（3000-5000万）而成为多万亿美元产业。

4\. 电信：

AI-RAN：通过AI优化频谱效率和网络资源分配，提升5G/6G性能，助力电信行业向软件定义网络转型。COMPUTEX的合作伙伴扩展（如SoftBank、T-Mobile）表明AI-RAN已进入商业化阶段，预计推动电信资本投资（年均1000亿美元）向AI驱动网络倾斜。

5\. 区域生态：

台北AI超算中心与NVIDIA Constellation：超算中心为台湾AI研究提供高性能计算资源，Constellation园区吸引人才和合作，预计推动亚太AI产业升级，强化台湾在全球AI供应链中的枢纽地位。

总体影响：COMPUTEX通过NVLink Fusion、NVIDIA IQ、AI Ops等技术，强化NVIDIA在AI生态的开放性和企业级应用能力，巩固其在数据中心和机器人领域的领导地位。台北AI超算中心和NVIDIA Constellation园区将全球AI基础设施投资（1万亿美元）向亚太引导，为电信、制造、企业IT注入新动能。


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

修改于
