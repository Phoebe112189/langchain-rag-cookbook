---
eid: b59bfef845aaf4627e4a9c1c583214f28539db20
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
Microsoft Build 2025：Azure AI Foundry技术概览


**一、技术架构与原理**

Azure AI Foundry是微软推出的一款企业级综合人工智能平台，旨在支持开发者构建、部署和管理大规模AI代理（Agentic AI）、应用及工作流。其核心定位是“AI时代的完整应用服务器”，通过模块化、可扩展的架构，将AI开发从单一模型调用转变为多模型、多代理的有状态应用开发，强调生产就绪性、开放生态和云边协同。

**1.1****技术原理**

*   **多模型与多代理架构**：支持多模型协同（如响应模型、推理模型、多模态模型），通过统一平台实现代理间的任务协调和复杂工作流编排。有状态设计维护上下文和历史记录，超越传统请求\-响应模式。
*   **生产就绪性**：提供从模型选择、定制、部署到监控的端到端支持，内置生成式AI运营（GenAIOps）流水线，确保高可靠性、低延迟和成本优化。
*   **开放生态与标准化协议**：采用模型上下文协议（Model Context Protocol, MCP）和代理间通信协议（Agent2Agent,      A2A），实现跨平台、跨云的代理互操作，支持与SAP Joule、Google Vertex AI等第三方生态协作。
*   **数据与知识整合**：通过检索增强生成（Retrieval-Augmented Generation, RAG）和多模态数据处理，从企业数据、外部API和非结构化内容（如文本、图像、表格、音频）中提取并整合知识，提升代理输出的准确性和上下文相关性。
*   **跨平台支持**：支持云端（Azure）、混合云、边缘及本地部署（Foundry Local），适配Windows、Mac及多种硬件（CPU、GPU、NPU）。

**1.2****设计目标**

*   **简化开发复杂性**：提供统一SDK、低代码/无代码接口，降低AI应用开发门槛。
*   **支持企业级部署**：依托Azure高性能计算（HPC）、安全性和合规性框架，满足大规模AI部署需求。
*   **开放与灵活性**：支持多种模型、数据源和部署环境，避免供应商锁定。
*   **负责任AI**：内置透明性、公平性和可审计性，确保AI系统可信。

**二、核心组件及其功能**

Azure AI Foundry的核心组件涵盖模型管理、代理开发、数据整合、部署支持及运维监控，各组件紧密协作，形成完整的AI应用开发与生产流水线。

**2.1****模型目录（Model Catalog）**

*   **功能**：提供超过1900个基础模型，包括OpenAI GPT-4、DeepSeek、Phi-3、Mistral、Meta、xAI的Grok 3及Grok      3 mini等微软自研、开源及合作伙伴模型。支持多模态模型（文本、图像、音频）和任务特定模型。
*   **核心工具**：

*   **Model Leaderboard**：根据性能、效率、成本等维度排名模型，辅助选择。
*   **Model Router**：自动选择最优模型，提升质量并降低成本。
*   **统一API与MCP**：通过统一API和MCP服务器访问模型，支持实时切换和性能评估。

*   **特点**：

*   同日接入新模型（如OpenAI最新模型、Sora）。
*   支持多模型端点部署，实时比较和动态路由。
*   提供预留容量（Reserved Capacity），确保高负载下性能稳定。

*   **应用场景**：开发者根据任务需求（如推理、生成、响应）选择或组合模型，优化性能与成本。

**2.2****代理工厂（Agent Factory）**

*   **功能**：支持构建、部署和编排多代理系统，代理可自主推理、规划任务并调用工具。Azure AI Foundry Agent Service（现已全面可用）提供托管基础设施和编排能力。
*   **核心技术**：

*   **Semantic Kernel****与AutoGen**：统一API支持单代理和多代理工作流，结合模块化架构和动态编排。
*   **多代理编排**：

*   **连接代理（Connected Agents）**：点对点任务委托，代理间调用处理特定任务（如文档解析、验证）。
*   **多代理工作流**：状态化编排，管理上下文、错误恢复和长期流程，适用于客户入职、财务审批、供应链管理等场景。

*   **工具与连接器**：提供1400+企业数据源连接器（如SharePoint、Microsoft Fabric、第三方系统），支持Azure AI       Search、Bing、Logic Apps、Azure Functions等工具。
*   **开放协议**：A2A和MCP支持跨云（Azure、AWS、Google Cloud）、跨平台代理协作。

*   **特点**：

*   声明式代理开发，少量代码即可定义行为。
*   提供事件驱动、有状态代理，维护长期上下文。
*   内置模板和动作，加速上下文感知代理开发。

*   **应用场景**：代码现代化、客户支持自动化、决策支持、复杂业务流程自动化。

**2.3****数据与知识整合**

*   **功能**：通过知识连接器和多模态处理，从企业数据、外部API及非结构化内容（文本、图像、表格、音频）提取并映射信息。
*   **核心技术**：

*   **RAG****流水线**：利用Azure AI Search或自定义连接器索引数据，代理检索上下文，提升输出准确性。
*   **多模态支持**：处理多种数据类型，支持跨模态复杂查询。
*   **企业知识图谱**：通过图谱技术映射数据关系，支持高级语义搜索和上下文推理。

*   **特点**：

*   实时数据接入，减少幻觉（Hallucination）。
*   支持1400+企业数据源，覆盖SharePoint、Fabric及第三方系统。

*   **应用场景**：企业知识管理、实时数据分析、跨源信息合成。

**2.4****部署与计算支持**

*   **功能**：提供云、混合云、边缘及本地部署，优化性能和成本。
*   **核心技术**：

*   **云端部署**：基于Azure HPC和NVIDIA GPU，支持弹性扩展。
*   **边缘与混合部署**：通过Foundry Local、Azure Container Apps、Azure Kubernetes Service（AKS）及Azure Arc，支持离线和混合场景。
*   **服务器无架构**：集成Dapr实现微服务通信和事件驱动编排，支持消费型计费。
*   **NVIDIA NIM****微服务**：零配置部署，优化推理性能。

*   **特点**：

*   自动负载均衡（PTU Spillover）确保高峰期性能。
*   支持多模型端点，实时监控和动态路由。
*   硬件感知模型匹配，自动适配CPU/GPU/NPU。

*   **应用场景**：低延迟实时应用、离线AI推理、混合云部署。

**2.5****运维与可观测性**

*   **功能**：提供GenAIOps流水线和实时监控，确保性能、成本和安全性。
*   **核心技术**：

*   **GenAIOps**：支持AI模型和代理的持续集成与部署（CI/CD），包括监控、扩展、回滚。
*   **可观测性工具**：实时仪表板提供性能、令牌使用量、成本、安全性等指标，支持追踪和基准测试。
*   **代理评估器（Agent Evaluators）**：自动检查代理行为。
*   **AI****红队代理（AI Red Teaming Agent）**：探测漏洞。
*   **内容过滤**：增强型Prompt Shields（带Spotlighting）检测并缓解恶意提示注入。

*   **特点**：

*   内置负责任AI框架，确保透明性、公平性和可审计性。
*   集成治理工具（如Credo AI、Saidot），支持合规性管理。

*   **应用场景**：企业级AI监控、成本优化、合规性管理。

**三、与Microsoft生态的集成**

Azure AI Foundry深度集成Microsoft生态，覆盖开发工具、数据服务和安全框架，形成统一的AI开发与部署环境。

**3.1****开发工具集成**

*   **Visual Studio Code**：通过AI Toolkit支持模型训练、微调和部署，提供图形化多代理工作流设计和监控。
*   **GitHub Copilot**：利用MCP协议，Copilot作为自主编码代理，与Foundry协作处理代码生成、调试和问题解决。GitHub Copilot      Chat扩展已开源，集成到VS Code核心。
*   **Copilot Studio**：支持将Foundry微调模型导入，构建定制化企业代理，部署到Microsoft      365。Copilot Studio利用Azure      AI Agents Service构建多代理系统。
*   **Azure AI Foundry SDK**：支持Python等语言，覆盖模型管理、代理编排和工作流自动化。

**3.2****数据与分析服务**

*   **Microsoft Fabric**：通过OneLake和Delta Lake格式统一数据存储，Foundry可直接访问Fabric数据进行RAG和AI转换（音频转文本、情感分析、摘要）。
*   **Cosmos DB**：集成到Foundry，存储对话历史和RAG应用数据，支持多模态需求。
*   **Azure AI Search**：为RAG流水线提供高效索引和检索，增强知识检索。
*   **Azure Databricks**：通过原生连接器提供实时、领域感知洞察，统一治理确保数据隐私。
*   **Power BI**：支持自然语言数据查询和可视化，与Foundry集成实现BI洞察。

**3.3****安全与治理**

*   **Microsoft Entra**

    ：


*   为每个代理分配唯一Entra Agent ID，支持身份认证、授权和生命周期管理，代理自动出现在Entra目录。
*   **Microsoft Purview**：提供数据分类、丢失防护和合规性策略，确保数据访问安全，支持230+数据源的治理。
*   **Microsoft Defender**：集成AI安全态势管理和运行时威胁防护，防止恶意提示、凭据盗窃等。
*   **Azure AI Content Safety**：增强内容过滤，保护敏感信息（PII、PHI）。

**3.4Windows AI Foundry****与Foundry Local**

*   **Windows AI Foundry**：Windows 11 Copilot Runtime的升级版，支持本地AI开发、模型选择、优化、微调和部署。集成Windows ML（支持DirectML、ONNX Runtime、PyTorch、WebNN），适配AMD、Intel、NVIDIA、Qualcomm硬件。
*   **Foundry Local**：跨Windows和Mac的本地运行时，支持离线AI应用，保持数据本地化，降低带宽成本。通过Azure Arc集中管理。
*   **特点**：

*   提供模型目录（Foundry Local、Ollama、NVIDIA NIMs），支持预优化开源和专有模型。
*   支持LoRA微调（如Phi Silica SLM），适配企业需求。
*   集成Windows App SDK，提供语义搜索、RAG等原生API。

*   **应用场景**：隐私敏感场景、低延迟本地推理。

**四、与第三方生态的集成**

*   **数据源连接**：提供1400+企业数据源连接器，覆盖SharePoint、Fabric及第三方系统（如DocuSign、SAP）。
*   **跨平台协作**：通过A2A和MCP协议，与SAP      Joule、Google Vertex AI、IBM等生态的代理互操作，支持多云和本地环境。
*   **NVIDIA**：集成NVIDIA NIM微服务和AgentIQ Toolkit，优化推理性能和资源分配。
*   **OpenAI****与Hugging Face**：支持OpenAI模型（如GPT-4.1）和11,000+ Hugging Face开源模型。
*   **治理工具**：集成Credo      AI、Saidot，确保合规性和负责任AI。

**五、公开应用场景与案例**

Azure AI Foundry已应用于医疗、旅游、体育、金融、制造等多个领域，以下为Build 2025及附件公开的典型案例：

**5.1****医疗**

*   **Stanford Medicine****肿瘤委员会**：

*   **场景**：构建医疗代理编排器，支持癌症治疗决策。
*   **技术**：多代理系统整合患者病史、放射影像、PubMed数据和临床笔记，利用图谱RAG进行上下文推理，部署于Azure，通过Teams交互。
*   **成果**：提高决策效率和准确性，社区医院可复用。

*   **西班牙罕见病诊断**：

*   **场景**：开发者利用Foundry加速罕见病诊断。
*   **技术**：多模态模型处理医疗数据，部署于Azure云端。
*   **成果**：缩短诊断时间，惠及患者。

**5.2****旅游**

*   **Vibe Travel****智能旅行规划**：

*   **场景**：聊天式AI代理协助行程规划。
*   **技术**：集成GPT-4.0、Bing搜索和航班预订API，利用RAG接入TripAdvisor、Fabric数据，部署于Azure。
*   **成果**：动态调整建议，减少幻觉，提升用户体验。

**5.3****体育**

*   **NFL****选秀联合训练营**：

*   **场景**：分析球员数据。
*   **技术**：Azure       AI GPT模型微调，部署于Azure Container Apps，支持实时比较分析。
*   **成果**：数据分析时间从数小时缩短至数秒。

**5.4****社会影响**

*   **日本听觉处理障碍辅助**：

*   **场景**：帮助患者理解听觉内容。
*   **技术**：多模态模型处理音频和文本，部署于Azure。
*   **成果**：改善用户体验，展示公益潜力。

**5.5****金融与制造**

*   **银行与金融科技**：利用Azure OpenAI进行欺诈检测和风险分析。
*   **零售**：部署Azure      AI聊天机器人，实现个性化客户交互。
*   **制造**：利用Azure      Machine Learning进行预测性维护。

**5.6****复杂业务流程**

*   **场景**：自动化企业流程，如财务审批、供应链管理。
*   **技术**：多代理工作流编排，利用RAG和企业数据源。
*   **成果**：提升效率，降低操作复杂性。

**六、定价与可用性**

*   **定价**：探索和使用Azure      AI Foundry免费，部署时按消耗的Azure服务计费（如Azure OpenAI、Container Apps）。支持按需付费和预留实例等灵活计费模式。
*   **可用性**：在Azure      AI服务覆盖的大多数区域可用，完整功能需Azure账户。门户和模型目录无需登录即可探索。
*   **项目类型**：

*   **Foundry****项目**：基于Azure AI Foundry资源，支持代理（全面可用）和Azure       OpenAI模型，推荐用于代理开发。
*   **Hub****项目**：基于Azure AI Foundry Hub，支持代理（预览）和Azure       OpenAI模型（通过连接），用于特定功能需求。

**七、总结**

Azure AI Foundry是微软为AI时代打造的综合性企业级平台，通过多模型支持、多代理编排、数据整合和灵活部署，简化了AI应用的开发与管理。其核心优势包括：

*   **技术先进性**：多模型、多代理架构，结合RAG和开放协议，支持复杂工作流。
*   **生态集成**：与Microsoft      365、Fabric、GitHub、Copilot Studio等无缝协作，增强开发效率。
*   **企业级能力**：提供高性能计算、安全合规性和GenAIOps，确保生产就绪。
*   **开放性**：支持开源模型、第三方生态和多云部署。
*   **本地支持**：通过Foundry      Local和Windows AI Foundry，满足离线和隐私敏感场景。

案例表明，Azure AI Foundry在医疗、旅游、体育、金融、制造及社会公益领域展现出强大潜力。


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
