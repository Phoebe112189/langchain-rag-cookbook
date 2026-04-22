
Dell Technologies World 2025产品与技术概览（第一天和第二天）
============================================


**1\. Dell AI Factory**

**概述**：端到端AI解决方案，整合计算、存储、网络、软件和服务，加速企业AI部署，采用模块化、开放架构，适用边缘、数据中心及大型AI集群。

**关键特性**：

*   服务超3000家企业，**本次新增200+功能**（增强）。
*   相比公有云，TCO降低60%。
*   75% AI项目达标或超预期，生产率提升20%-40%。
*   集成NVIDIA、AMD、Intel、Meta、Hugging Face、Mistral、Google、Cohere、Red      Hat等生态。
*   **Dell Managed Services for Dell AI      Factory with NVIDIA**（新发布）：

*   24/7监控、报告、版本升级、补丁管理。
*   简化AI平台、基础设施及NVIDIA AI Enterprise软件运营。

*   **支持NVIDIA AI      Enterprise软件平台**（新发布），含NIM、NeMo微服务、Blueprints、NeMo Retriever（RAG）、Llama Nemotron推理模型。

**上市时间**：

*   管理服务现已可获取。
*   NVIDIA AI Enterprise软件平台：2025年5月起。

**2\. Dell AI****数据平台**

**概述**：为AI工作负载（数据准备、训练、推理）设计的高性能存储和数据管理解决方案，支持大规模扩展。


2.1 PowerScale

**描述**：横向扩展文件和对象存储，优化AI数据准备、训练、推理。
**特性**：

*   **新型号**（新发布）：F710（1.2PB）、F910（3PB），容量翻倍。
*   **RAG Connector**（增强）：自动化RAG管道数据摄取。
*   **Metadata IQ**（增强）：集成Elasticsearch，加速数据发现和搜索。
*   **PowerScale****网络安全套件**（新发布）：

*   实时勒索病毒检测与缓解，含审计跟踪。
*   Airgap vault提供不可变备份。
*   灾难恢复软件支持无缝故障转移与恢复。

*   **S3 Object Lock WORM****、存储桶日志、协议访问日志**（增强）。
*   **文件到对象SmartSync**（增强）：自动复制至AWS、Wasabi或ObjectScale，降低备份成本。
*   支持Amazon EC2云爆发。

**上市时间**：

*   网络安全与灾难恢复：2025年Q3。
*   文件到对象云移动：现已可获取；其他增强：2025年Q3。

**2.2 ObjectScale**

**描述**：企业级对象存储，支持S3 API，专为AI工作负载设计。
**特性**：

*   吞吐量384GB/s，支持EB级扩展。
*   **高密度版本**（新发布）：基于PowerEdge R7725xd（2x AMD EPYC Gen 5 CPU），2025年6月推出。
*   **集成NVIDIA BlueField-3 DPU和Spectrum-4交换机**（增强），最高800Gbps。
*   **S3 over RDMA**（新发布，2025年H2）：

*   吞吐量提升230%。
*   延迟降低80%。
*   CPU负载降低98%（vs.传统S3）。

*   AES-256加密，符合SEC AF-14认证。
*   支持元数据搜索、对象锁定、版本控制、S3扩展、通知。
*   **即将推出**（2025年H2）：S3 RDMA、S3 Tables、查询卸载、优化Spark引擎。
*   多租户隔离，5个9可用性，11个9耐久性。

**上市时间**：

*   BlueField-3 DPU和Spectrum-4：2025年H2。
*   S3 over RDMA：2025年H2。

**2.3 Project Lightning**


**描述**：全球最快并行文件系统，支持数十万GPU的AI部署。
**特性**：

*   **吞吐量2x竞品**（新发布，Dell内部测试）。
*   每节点随机读吞吐量97Gbps，数据访问效率提升67%。
*   支持RDMA网络和GPU Direct Storage，带宽效率97%。
*   **集成NVIDIA NIXL库和KV缓存**（增强），优化分布式推理。
*   支持数据和元数据独立扩展，适于检查点、键值缓存、元数据分析。

**上市时间**：

*   私有预览现已开放。
*   高性能解决方案（结合PowerScale、PowerEdge XE）：2025年H2。

**2.4 Dell Data Lakehouse**

**描述**：结合数据湖扩展性和数据仓库可靠性，支持AI-ready数据管理。
**特性**：

*   **原生向量搜索**（新发布，Starburst驱动）：SQL融入语义理解。
*   **混合搜索**（新发布）：单一SQL查询结合语义相似性和关键字匹配。
*   **内置LLM功能**（新发布）：支持文本摘要、情感分析。
*   **自动化Iceberg表管理**（新发布）：自动压缩、快照过期，降低成本。
*   联邦查询引擎支持实时数据发现、分析。
*   支持Agentic AI自主代理查询和推理。

**上市时间**：

*   2025年7月起。

**2.5** **缓存解决方案**

**描述**：集成NVIDIA NeMo库的超高性能缓存。
**特性**：

*   **Token****生成速度提升100x**（新发布）。
*   **推理和Agentic工作负载延迟降低80%**（新发布）。

**上市时间**：

*   2025年H2。

**特性对比表**：

**组件**

**主要功能**

**性能指标**

**上市时间**

PowerScale

文件/对象存储，网络安全套件

F710:1.2PB,F910:3PB

2025年Q3（部分现已可获取）

ObjectScale

S3对象存储，RDMA支持

384GB/s，230%吞吐量提升

2025年H2

Project Lightning

并行文件系统，GPU优化

2x竞品吞吐量，97Gbps/节点

私有预览，2025年H2

Data Lakehouse

向量/混合搜索，LLM功能，Iceberg管理

实时查询，自动化维护

2025年7月

缓存解决方案

NeMo集成，超低延迟

100x Token速度，80%延迟降低

2025年H2

**3\. PowerEdge****服务器**

**概述**：高性能计算平台，支持AI、企业、边缘工作负载，优化GPU部署和能效。

**型号与特性**：

*   **PowerEdge XE9680**：

*   用于大规模AI部署（如Northwestern Medicine多模态LLM训练）。
*   支持高密度GPU，适于训练和推理。

*   **PowerEdge XE9780/XE9785****（风冷）**（新发布）：

*   最高192个NVIDIA Blackwell Ultra GPU。
*   8路NVIDIA HGX B300，LLM训练速度提升4x，推理性能提升11x。
*   **上市时间**：2025年H2。

*   **PowerEdge XE9780L/XE9785L****（液冷）**（新发布）：

*   每Dell IR7000机架256个NVIDIA Blackwell Ultra GPU。
*   芯片直连液冷，适于机架级部署。
*   **上市时间**：2025年H2。

*   **PowerEdge XE9712**（新发布）：

*   搭载NVIDIA GB300 NVL72，优化机架级效率。
*   AI推理输出提升50x，吞吐量提升5x。
*   PowerCool液冷，冷却能耗降低60%。
*   **上市时间**：2025年H2。

*   **PowerEdge XE7740/XE7745**（新发布）：

*   4U机箱支持8个NVIDIA RTX Pro 6000 Blackwell Server       Edition GPU。
*   适于物理和Agentic AI（机器人、数字孪生、多模态AI）。
*   符合NVIDIA Enterprise       AI Factory验证设计。
*   **上市时间**：2025年7月。

*   **支持NVIDIA Vera CPU和Vera Rubin平台**（新发布）：

*   支持NVIDIA Vera CPU，优化速度和能效。
*   新款PowerEdge XE服务器，适配Dell集成机架可扩展系统。
*   **上市时间**：未说明。

**通用特性**：

*   第17代PowerEdge，替换比7:1。
*   OpenManage自动化管理，提升效率。
*   支持x86、Grace CPU、VMware、Red Hat、Kubernetes。

**服务器型号对比表**：

**型号**

**GPU****支持**

**性能提升**

**冷却方式**

**上市时间**

XE9680

高密度GPU

训练/推理优化

未指定

现已可获取

XE9780/XE9785

192个Blackwell Ultra GPU

4x训练，11x推理

风冷

2025年H2

XE9780L/XE9785L

256个Blackwell Ultra GPU/机架

同上

液冷

2025年H2

XE9712

GB300 NVL72

50x推理，5x吞吐量

液冷

2025年H2

XE7740/XE7745

8个RTX Pro 6000 GPU

物理/Agentic   AI优化

未指定

2025年7月

**4\. AI PC****与工作站**

**概述**：边缘AI优化客户端设备，集成NPU和GPU，支持本地推理和开发。

**产品**：

*   **Dell Precision Max GB10**（新发布）：

*   搭载NVIDIA GB300，单机1PFLOPS。
*   适于AI开发和边缘推理，最高20PFLOPS，800GB内存，训练万亿参数模型。

*   **Dell Precision Max****（Qualcomm AI 100 NPU）**（新发布）：

*   业界首款企业级离散NPU移动工作站。
*   支持1090亿参数模型推理，节能移动形态。
*   适于边缘部署（如农村诊所X光分析）。
*   **上市时间**：2025年H2。

*   **Dell Precision AI Studio**（新发布）：

*   软件平台，简化AI模型开发和部署。
*   **特性**：

*   适配最新AI加速技术。
*   支持跨设备安全模型开发和管理。
*   部署时间从6个月缩短至6周（提速75%）。
*   实现AI PC舰队统一模型执行。

**通用AI PC特性**：

*   支持NVIDIA、Intel、AMD、Qualcomm      NPU和GPU。
*   预计2030年达20亿台AI PC，每台支持数百至数千TOPS。
*   NPU卸载提升电池续航和性能（如视频增强、启发式安全分析）。
*   本地推理降低延迟、成本，提升安全性。
*   **ControlVault 3.0**（增强）：隔离凭证存储，获NIST      FIPS 140-3三级认证。
*   统一BIOS，降低IT管理开销。
*   **模块化USB-C端口**（增强）：抗冲击性提升33x，抗扭性提升4x。
*   **800MP****红外摄像头**（增强）：适配高/低光环境。
*   **双OLED显示屏**（增强）：节能25%，延长无插电使用时间。

**5.** **网络解决方案**

**概述**：为AI工作负载提供高吞吐量、低延迟网络连接。

**产品**：

*   **Dell PowerSwitch SN5600/SN2201****以太网**（新发布）：

*   基于NVIDIA Spectrum-X平台。
*   最高800Gbps吞吐量，低延迟。
*   支持Dell ProSupport和部署服务。
*   **上市时间**：2025年H2。

*   **NVIDIA Quantum-X800 InfiniBand****交换机**（新发布）：

*   高密度、低延迟，800Gbps吞吐量。
*   支持Dell ProSupport和部署服务。
*   **上市时间**：2025年H2。

*   **Dell X800****交换机**（新发布）：

*   Dell与NVIDIA合作扩展，优化AI网络。
*   **上市时间**：未说明。

**6.** **存储解决方案（非AI数据平台）**

**概述**：面向传统和现代工作负载的企业存储，注重性能、效率和网络弹性。

**产品**：

*   **PowerStore**：

*   全闪存存储，AI驱动自动化，5:1数据缩减保证。
*   **高级勒索病毒检测**（新发布）：AI分析，2025年H2推出。
*   集成备份解决方案，增强网络弹性。
*   服务17,000客户，连续两季度双位数收入增长。
*   去重和压缩节省超8EB容量。
*   **上市时间**：高级勒索病毒检测：2025年H2。

*   **PowerProtect Data Domain****全闪存**（新发布）：

*   **特性**：

*   每节点544TB，36PB有效存储。
*   数据恢复速度提升4x，复制速度提升2x。
*   功耗降低80%，机架空间减少40%（vs.HDD）。
*   与PowerMax和PowerStore原生集成。

*   **上市时间**：2025年8月。

*   **PowerFlex 5.0**（新发布）：

*   **特性**：

*   10个9可用性，80%存储效率。
*   高级故障恢复，支持多节点故障无缝数据重建。
*   简化大规模部署和工作负载管理。

*   **上市时间**：未说明。

**7.** **私有云与边缘解决方案**

**概述**：软件驱动解决方案，简化私有云和边缘环境部署与管理。

**产品**：

*   **Dell Private Cloud**（新发布）：

*   开放、灵活的私有云部署和管理软件。
*   **特性**：

*   支持第三方云OS（VMware vSphere、Broadcom、Nutanix、Red Hat）。
*   Dell Automation Platform：安全零接触上线，集中管理。
*   比手动流程减少90%配置步骤，2.5小时完成集群部署。
*   可重复使用基础设施，避免供应商锁定，支持计算/存储独立扩展。
*   验证蓝图支持云OS集成。

*   **上市时间**：

*   VMware vSphere现已可获取；其他生态支持及SaaS部署：2025年H2。

*   **Dell NativeEdge**（增强）：

*   高级边缘解决方案，适于远程和分支机构虚拟化工作负载。
*   **特性**：

*   基于策略的负载均衡、VM快照、备份、迁移。
*   支持非Dell和传统基础设施，统一边缘管理。
*   边缘虚拟化成本效益高。

*   **上市时间**：更新自2025年7月起。

**8.** **显示器与外设**

**概述**：增强AI PC生态系统的客户端解决方案，提升用户体验。

**产品**：

*   **Thunderbolt 4****显示器**（增强）：

*   支持灵活配置（单设备或交易员四屏设置）。
*   支持边缘AI工作负载高性能运行。

*   **UltraSharp 34****英寸显示器**（增强）：

*   集成扬声器和摄像头，无缝会议室体验。
*   与Dell AI PC即插即用。

*   **整体管理解决方案**（新发布）：

*   业界首款显示器和外设统一管理方案。
*   为1000用户环境固件更新节省超2个月IT时间。

**9.** **可持续性与能效**

**概述**：优化AI基础设施功耗和冷却技术。

**产品**：

*   **PowerCool****技术**（新发布）：

*   封闭式后门热交换器，捕获近100%热负荷。
*   温水液冷系统，冷却能耗降低60%。
*   应用于PowerEdge XE9712、XE9780L/XE9785L。

*   **智能电源管理软件**（增强）：

*   遥测跟踪和预测能耗与排放。
*   自动化数据中心电源和热管理。

*   **资产回收计划**（增强）：

*   循环利用旧系统组件，支持AI PC升级。


\---【本文完】\---

近期受欢迎的文章：

1.  [Sequoia AI Ascent 2025：AI的万亿美元机遇（概要）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247504000&idx=1&sn=5a5fd07eb95473baef2515043c139bf4&scene=21#wechat_redirect)

2.  [释放CXL潜力：革新服务器内存与性能（SNIA网络研讨会）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503615&idx=1&sn=ad9ef0707bb9c8ae0b3ffa438a4be887&scene=21#wechat_redirect)

3.  [LLM KV Cache卸载：加速机制与存储优化](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503490&idx=1&sn=195a2ba1f6f8562c86c68041e1d47470&scene=21#wechat_redirect)

4.  [《AI超级计算机发展趋势》报告](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503635&idx=1&sn=8a3637874eb926d5c03d183613af798a&scene=21#wechat_redirect)

5.  [FAST'25 论文集总结（Machine Learning）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503348&idx=1&sn=66498c9e6c4c9283612d4e3132e19582&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）
