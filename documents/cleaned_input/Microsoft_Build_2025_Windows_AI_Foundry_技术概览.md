---
eid: e6c0c5e0ec1ee07837cb817bf92b42b95c3ddd49
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
Microsoft Build 2025：Windows AI Foundry 技术概览


**一、技术架构与原理**

Windows AI Foundry是Windows Copilot Runtime的演进版本，定位为Windows 11上的统一AI开发与推理平台，旨在支持开发者构建、部署和运行高性能、本地化的AI应用。WAF是一个生产级平台，支持从模型选择到应用部署的完整开发生命周期，覆盖CPU、GPU、NPU及云端，目标是民主化AI开发能力，使开发者能够为超过十亿Windows用户打造突破性AI体验。

**1.1** **核心架构特点**

*   **统一AI运行时**：WAF基于Windows ML（Windows Machine Learning）构建，整合DirectML、ONNX Runtime、PyTorch和WebNN，提供跨硬件的高性能推理能力，支持AMD、Intel、NVIDIA和Qualcomm芯片。
*   **硬件自适应优化**：自动检测设备硬件配置（CPU/GPU/NPU），动态匹配和优化模型，确保最佳性能和能效，开发者无需手动调优。
*   **本地化推理**：支持在设备端运行、微调和测试AI模型，满足低延迟、隐私保护和离线场景的需求。
*   **模块化与开放性**：支持开源和专有模型，提供标准化的API和工具链，与Microsoft生态及其他平台互操作。

**1.2** **技术原理**

WAF通过统一的运行时和工具链，将AI模型的推理、微调和部署整合到一个平台：

*   **模型加载与优化**：利用预优化的模型目录和硬件感知调度，降低推理延迟和资源占用。WAF自动更新依赖项，适配新硬件，保持模型精度和兼容性。
*   **语义索引与RAG**：支持基于向量存储的语义搜索和检索增强生成（Retrieval-Augmented Generation, RAG），实现本地化数据的高效利用。
*   **开放协议支持**：集成Model      Context Protocol（MCP，模型上下文协议），实现代理式（Agentic）应用的跨系统通信和协作。
*   **隐私与安全**：本地推理受Windows安全边界保护，利用设备级隔离和合规功能，确保数据隐私和安全性。

**二、核心组件及其功能**

WAF的核心组件涵盖运行时、API、模型管理工具和开发工具链，各组件协同支持从模型选择到应用部署的完整生命周期。


**2.1 Windows ML****运行时**

*   **功能**：作为WAF的基础运行时，Windows ML支持跨硬件的AI推理，兼容DirectML、ONNX Runtime、PyTorch和WebNN。
*   **特性**：

*   **跨芯片支持**：无缝运行于AMD、Intel、NVIDIA、Qualcomm的CPU、GPU和NPU，无需针对目标硬件手动调优。
*   **高性能推理**：通过硬件加速和模型优化，实现低延迟推理，适合实时应用。
*   **安全性**：利用Windows安全边界，提供隔离和数据保护，确保合规性。
*   **演进**：Windows       ML由DirectML演进而来，整合多种框架，提供统一的本地推理能力。

**2.2 Foundry Local**

*   **功能**：提供本地化的模型管理和推理环境，支持开发者在设备端运行、微调和测试AI模型。
*   **特性**：

*   **硬件感知模型匹配**：自动检测设备硬件，推荐适配的模型，优化性能。
*   **命令行接口（CLI）与SDK**：通过winget install       Microsoft.FoundryLocal安装，支持模型的安装、测试和集成。
*   **离线支持**：无需云端依赖，适合隐私敏感或断网场景。
*   **预览状态**：目前为预览版，开发者可通过WinGet和Foundry Local CLI/SDK访问。

**2.3** **模型目录**

*   **功能**：提供预优化模型的统一访问入口，支持开源和专有模型。
*   **特性**：

*   **内置模型**：包括Microsoft、NVIDIA NIM、Ollama等提供的预训练模型，针对CPU、GPU、NPU优化，即装即用。
*   **自定义模型支持**：开发者可导入自有模型，通过Windows ML运行时进行本地推理。
*   **互操作性**：模型目录与Azure AI Foundry、Ollama等生态兼容，支持跨平台模型共享。
*   **模型管理**：支持浏览、测试、交互和部署模型，提供模型转换、量化和优化工具。

**2.4 AI APIs**

*   **功能**：通过Windows App SDK（v1.7.2+）提供开箱即用的语言和视觉AI能力，支持本地运行。
*   **主要API**：

*   **语言能力**：文本摘要、重写、文本识别（OCR）。
*   **视觉能力**：图像描述、对象擦除、超分辨率、图像分割。
*   **LoRA****微调**：支持对Phi Silica小型语言模型（SLM）进行低秩适配（LoRA），适配企业或自定义数据，已在Snapdragon X       Copilot+ PC上公测，即将扩展至AMD和Intel平台。
*   **语义搜索与RAG**：提供本地化向量存储和检索API，支持基于自定义数据的语义搜索和RAG应用（Copilot+ PC上私测），在所有设备类型上运行，提供无缝性能和隐私保护，Copilot+ PC上启用高级语义功能。

*   **特性**：

*   **本地运行**：API在设备端运行，无需额外成本，确保隐私和合规性。
*   **NPU****优化**：在Copilot+ PC上针对NPU优化，提升性能。
*   **稳定版本**：语言和视觉API已在Windows App SDK 1.7.2+中稳定可用。

**2.5** **开发工具链**

*   **AI Toolkit for VS Code**：支持模型训练、微调和部署，提供图形化界面、交互式控制台和可视化工具，简化模型管理。
*   **Windows App SDK****集成**：将WAF的API和模型管理功能嵌入Windows 11开发框架，简化应用开发。
*   **MCP****支持**：WAF原生支持MCP协议，提供内置MCP服务器（如文件系统、设置、应用动作），并通过MCP注册中心实现安全的服务器发现和通信。
*   **CLI****与SDK**：Foundry Local CLI和SDK支持模型测试和应用集成，开发者可通过命令行快速部署模型。

**三、与Microsoft生态的集成**

WAF深度集成Microsoft的AI和开发生态，增强其在Windows平台上的开发效率和部署灵活性。

**3.1** **与Azure AI Foundry的协同**

*   **模型共享**：WAF可直接访问Azure AI Foundry的模型目录，支持云端训练的模型在本地部署。
*   **微调与部署**：开发者可在Azure      AI Foundry上微调模型，通过WAF的Foundry      Local部署到Windows设备。
*   **一致的工具链**：WAF和Azure AI Foundry共享相似的SDK和开发流程，支持从云到端

*   的无缝开发。


**3.2** **与Copilot Studio的集成**

*   **本地化代理**：WAF支持运行Copilot Studio构建的代理式应用，利用本地推理能力增强隐私和性能。
*   **跨平台协作**：通过MCP，WAF上的本地代理可与云端Copilot代理协同，构建混合AI工作流。

**3.3** **与Visual Studio Code的集成**

*   **AI Toolkit**：WAF的AI Toolkit嵌入VS Code，支持模型管理、本地测试和交互式开发。
*   **GitHub Copilot****增强**：通过MCP，WAF支持GitHub      Copilot的代理模式，允许开发者在本地环境中利用Copilot完成代码生成和调试。

**3.4** **与Windows 11的原生支持**

*   **MCP****集成**：Windows 11原生支持MCP，提供文件系统、设置、应用动作等内置MCP服务器，WAF应用可通过MCP注册中心安全访问。
*   **安全边界**：WAF利用Windows 11的设备级隔离和权限管理，确保模型和数据的安全性。
*   **硬件优化**：WAF自动适配Windows 11设备的硬件配置，最大化推理性能。
*   **未来计划**：Microsoft计划在未来数月内将WAF能力直接集成到Windows 11和Windows App SDK中，进一步简化开发流程。

**四、公开应用场景**

Microsoft Build 2025展示了WAF在多个场景中的应用，突出其在本地化AI开发中的潜力。

**4.1** **本地化AI应用开发**

*   **案例**：开发者利用WAF在Copilot+ PC上构建隐私保护的本地AI应用，如文档摘要工具，运行于Phi Silica模型，通过LoRA微调适配企业数据。
*   **技术亮点**：利用WAF的本地推理和语义搜索API，应用无需云端连接，满足高隐私需求的场景。
*   **采用者**：Adobe、Bufferzone、McAfee、Reincubate、Topaz Labs等开发者已利用WAF的Windows ML和AI      API构建应用。

**4.2** **混合RAG应用**

*   **案例**：WAF支持构建混合RAG应用，结合本地向量存储和云端数据，实现语境相关的文档检索和生成。
*   **技术亮点**：通过WAF的语义搜索API和MCP协议，应用可安全访问本地和远程数据源，支持自然语言搜索和RAG场景。

**4.3** **跨硬件AI体验**

*   **案例**：Adobe和Zoom等开发者利用WAF的跨硬件支持，在Windows设备上部署图像处理和视频分析应用。其他采用者包括Powder、Wondershare、Dot Vista等，涵盖视频编辑、隐私保护和开发工具等领域。
*   **技术亮点**：WAF自动优化模型以适配不同硬件（CPU/GPU/NPU），确保一致的性能和用户体验。

**4.4** **内部应用**

*   **案例**：Microsoft内部使用WAF开发Copilot+ PC的功能，如Recall和Click-to-Do，展示了WAF在构建复杂AI体验中的能力。
*   **技术亮点**：WAF支持跨硅部署和本地推理，确保高性能和隐私保护。

**五、开发者收益**

*   **简化部署**：无需打包ML运行时、硬件执行提供程序或驱动程序，开发者可直接发布生产级应用。
*   **适配未来硬件**：自动适配新一代AI硬件，保持依赖项更新，确保长期兼容性。
*   **性能工具**：提供模型转换、量化和优化工具，支持高效模型准备和发布。
*   **隐私与离线能力**：本地运行模型，支持低延迟、隐私保护和离线场景。
*   **广泛覆盖**：赋能开发者为超过十亿Windows用户构建AI体验。
*   **安全开发**：提供工具和功能，简化安全解决方案的开发，确保合规性和数据保护。

**六、可用性与访问**

*   **Foundry Local**：预览版可用，通过winget install Microsoft.FoundryLocal安装，支持CLI和SDK访问。
*   **AI APIs**：语言和视觉API在Windows App SDK 1.7.2+中稳定可用；LoRA微调为公测（Snapdragon X，扩展至AMD/Intel）；语义搜索/RAG为私测（Copilot+ PC）。
*   **未来计划**：Microsoft计划将WAF能力直接集成到Windows 11和Windows App SDK，预计数月内实现。

**七、总结**

Windows AI Foundry是Microsoft为Windows 11打造的下一代AI开发平台，通过统一的Windows ML运行时、硬件自适应优化和开放的模型目录，赋能开发者构建高性能、本地化的AI应用。其核心组件（Windows ML、Foundry Local、AI APIs、开发工具链）提供从模型管理到推理的完整支持，与Azure AI Foundry、Copilot Studio、VS Code等生态深度集成。案例表明，WAF在隐私保护、混合RAG和跨硬件应用场景中具有显著优势，已被Adobe、McAfee等广泛采用，为开发者提供了强大的本地AI开发能力。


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
