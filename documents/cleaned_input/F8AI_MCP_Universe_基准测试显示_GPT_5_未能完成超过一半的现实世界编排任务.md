---
eid: 791d186874e8
is_stale: false
matched_chains:
- alibaba
- breakthrough:architecture:DeepSeek.?V3
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:14'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cbSbLFYOD75sTDjuiah4Ul8R3BBj8zNvGUSzKyfhx9Cy8nUiaj6Kib5m0A/0?wx_fmt=jpeg)

MCP-Universe 基准测试显示，GPT-5 未能完成超过一半的现实世界编排任务
===========================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cg2ELGdJANcq7DvNwGedNwBIeTYrnlT8CuCksibXtY6k2W9ljDZDGib9g/640?wx_fmt=png&from=appmsg)

采用互操作性标准（例如模型上下文协议 (MCP)）可以帮助企业深入了解代理和模型如何在其固有框架之外运行。然而，许多基准测试未能捕捉到与 MCP 的实际交互。 

Salesforce AI Research 开发了一个名为 MCP-Universe 的新开源基准测试，旨在追踪 LLM 在现实世界中与 MCP 服务器的交互情况。该公司认为，这将更好地描绘出模型与企业实际使用的工具在现实生活中的实时交互。在初步测试中，它发现像OpenAI最近发布的 GPT-5这样的模型虽然性能强劲，但在实际场景中的表现仍然不佳。 

Salesforce 在一篇论文（https://arxiv.org/pdf/2508.14704）中表示：  “现有的基准测试主要关注 LLM 性能的孤立方面，例如指令遵循、数学推理或函数调用，而没有提供模型如何在不同场景中与真实 MCP 服务器交互的全面评估。”

MCP-Universe 通过工具使用情况、多轮工具调用、长上下文窗口和大型工具空间来捕获模型性能。它基于现有的 MCP 服务器，可以访问实际数据源和环境。 

Salesforce 人工智能研究总监李俊南告诉 VentureBeat，许多模型“仍然面临限制，阻碍它们完成企业级任务”。

李飞飞表示：“其中最大的两个挑战是：长上下文挑战，模型在处理非常长或复杂的输入时，可能会丢失信息或难以进行一致推理。此外，未知工具挑战，模型通常无法像人类那样无缝地使用不熟悉的工具或系统。正因如此，至关重要的是，我们不应该采用DIY的方式，只用一个模型来驱动智能体，而应该依靠一个结合了数据上下文、增强推理和信任护栏的平台，才能真正满足企业AI的需求。”

MCP-Universe 加入了其他基于 MCP 的拟议基准测试，例如  马萨诸塞大学阿默斯特分校和西安交通大学的MCP-Radar（https://arxiv.org/abs/2505.16700），以及北京邮电大学的MCPWorld （https://arxiv.org/abs/2506.07672）。它还以 Salesforce 于 7 月发布的MCPEvals 为基础，后者主要关注代理。李表示，MCP-Universe 与 MCPEvals 最大的区别在于后者采用合成任务进行评估。 

工作原理
----

  

---

MCP-Universe 评估每个模型执行一系列模拟企业实际执行任务的性能。Salesforce 表示，其设计的 MCP-Universe 涵盖了企业使用的六个核心领域：位置导航、存储库管理、财务分析、3D 设计、浏览器自动化和 Web 搜索。它访问了 11 台 MCP 服务器，总共执行了 231 项任务。 

*   位置导航专注于地理推理和空间任务的执行。研究人员利用谷歌地图MCP服务器进行此过程。 
*   存储库管理域查看代码库操作并连接到 GitHub MCP 以公开版本控制工具，如存储库搜索、问题跟踪和代码编辑。 
*   财务分析连接到雅虎财经MCP服务器，以评估定量推理和金融市场决策。
*   3D 设计通过 Blender MCP 评估计算机辅助设计工具的使用情况。
*   浏览器自动化与 Playwright 的 MCP 相连，测试浏览器交互。
*   网络搜索领域采用 Google Search MCP 服务器和 Fetch MCP 来检查“开放域信息搜索”，并将其构建为一个更加开放的任务。 

Salesforce 表示，他们必须设计能够反映实际用例的全新 MCP 任务。针对每个领域，他们创建了四到五种研究人员认为 LLM 可以轻松完成的任务。例如，研究人员为模型分配了一个目标，包括路线规划、确定最佳站点以及定位目的地。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cj5t8PERTG35u2dDJBYn3rzM4GkqG0mibvEISmmUZQfmKApwdtib0ShrQ/640?wx_fmt=png&from=appmsg)

每个模型的评估都基于其完成任务的方式。李和他的团队选择采用基于执行的评估范式，而不是更常见的“LLM 即评判”系统。研究人员指出，“LLM 即评判”范式“不太适合我们的 MCP-Universe 场景，因为某些任务旨在使用实时数据，而 LLM 评判员的知识是静态的。”

Salesforce 研究人员使用了三种类型的评估器：格式评估器，用于查看代理和模型是否遵循格式要求；静态评估器，用于评估随时间推移的正确性；动态评估器，用于评估机票价格或 GitHub 问题等波动答案。

李教授表示：“MCP-Universe 专注于利用基于执行的评估器创建具有挑战性的现实世界任务，这些评估器可以在复杂场景中对代理进行压力测试。此外，MCP-Universe 还提供了一个可扩展的框架/代码库，用于构建和评估代理。” 

即使是大型模型也遇到了麻烦
-------------

  

---

为了测试 MCP-Universe，Salesforce 评估了几种流行的专有和开源模型。这些模型包括xAI的 Grok-4 、Anthropic的 Claude-4 Sonnet 和 Claude 3.7 Sonnet、OpenAI 的 GPT-5、o4-mini、o3、GPT-4.1、GPT-4o、GPT-oss、谷歌的 Gemini 2.5 Pro 和 Gemini 2.5 Fkash、 Zai的 GLM-4.5、Moonshot的Kimi-K2、Qwen的 Qwen3 Coder 和 Qwen3-235B-A22B-Instruct-2507，以及DeepSeek的 DeepSeek-V3-0304 。每个测试模型至少有 1200 亿个参数。

Salesforce 在测试中发现，GPT-5 的成功率最高，尤其是在财务分析任务方面。Grok-4 紧随其后，击败了所有浏览器自动化模型。Claude-4.0 Sonnet 位列第三，尽管其性能数据并未高于其所遵循的任何一个模型。在开源模型中，GLM-4.5 表现最佳。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cjh3icr92xRbVy4OgHO70w7BVa4ibBibtibuBV8YFQLuQW4Gl1y7skIEPWg/640?wx_fmt=png&from=appmsg)

然而，MCP-Universe 测试表明，这些模型难以处理长上下文，尤其是在位置导航、浏览器自动化和财务分析方面，效率显著下降。当 LLM 遇到未知工具时，其性能也会下降。LLM 表现出难以完成企业通常执行的一半以上任务的困难。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3c7JWeO0WuhCXZiaLEYdlZlJD4OAUUMzPbxib6VQicZicVtfia1QbEExmiatHA/640?wx_fmt=png&from=appmsg)

论文指出：“这些发现凸显了当前前沿的 LLM 在各种现实世界的MCP任务中仍然无法可靠地执行任务。因此，我们的MCP-Universe基准测试为评估现有基准测试服务不足领域的 LLM 性能提供了一个具有挑战性且必要的测试平台。” 

李告诉 VentureBeat，他希望企业能够使用 MCP-Universe 来更深入地了解代理和模型在任务中失败的地方，以便他们可以改进他们的框架或 MCP 工具的实现。 

Emilia David