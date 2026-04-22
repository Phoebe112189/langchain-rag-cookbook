# 删除报告：MCP_Universe_基准测试显示_GPT_5_未能完成超过一半的现实世界编排任务.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/MCP_Universe_基准测试显示_GPT_5_未能完成超过一半的现实世界编排任务.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__MCP_Universe___GPT_5__69e80d06.md

## 统计
- 原始行数: 72
- 正则后行数: 62
- 最终行数: 62
- 正则删除行数(估算): 20
- LLM二次删除行数: 0
- 最终删除行数(估算): 20
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cbSbLFYOD75sTDjuiah4Ul8R3BBj8zNvGUSzKyfhx9Cy8nUiaj6Kib5m0A/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cg2ELGdJANcq7DvNwGedNwBIeTYrnlT8CuCksibXtY6k2W9ljDZDGib9g/640?wx_fmt=png&from=appmsg)
- 采用互操作性标准（例如模型上下文协议 (MCP)）可以帮助企业深入了解代理和模型如何在其固有框架之外运行。然而，许多基准测试未能捕捉到与 MCP 的实际交互。 
- Salesforce AI Research 开发了一个名为 MCP-Universe 的新开源基准测试，旨在追踪 LLM 在现实世界中与 MCP 服务器的交互情况。该公司认为，这将更好地描绘出模型与企业实际使用的工具在现实生活中的实时交互。在初步测试中，它发现像OpenAI最近发布的 GPT-5这样的模型虽然性能强劲，但在实际场景中的表现仍然不佳。 
- MCP-Universe 通过工具使用情况、多轮工具调用、长上下文窗口和大型工具空间来捕获模型性能。它基于现有的 MCP 服务器，可以访问实际数据源和环境。 
- MCP-Universe 加入了其他基于 MCP 的拟议基准测试，例如  马萨诸塞大学阿默斯特分校和西安交通大学的MCP-Radar（https://arxiv.org/abs/2505.16700），以及北京邮电大学的MCPWorld （https://arxiv.org/abs/2506.07672）。它还以 Salesforce 于 7 月发布的MCPEvals 为基础，后者主要关注代理。李表示，MCP-Universe 与 MCPEvals 最大的区别在于后者采用合成任务进行评估。 
- MCP-Universe 评估每个模型执行一系列模拟企业实际执行任务的性能。Salesforce 表示，其设计的 MCP-Universe 涵盖了企业使用的六个核心领域：位置导航、存储库管理、财务分析、3D 设计、浏览器自动化和 Web 搜索。它访问了 11 台 MCP 服务器，总共执行了 231 项任务。 
- *   位置导航专注于地理推理和空间任务的执行。研究人员利用谷歌地图MCP服务器进行此过程。 
- *   存储库管理域查看代码库操作并连接到 GitHub MCP 以公开版本控制工具，如存储库搜索、问题跟踪和代码编辑。 
- *   网络搜索领域采用 Google Search MCP 服务器和 Fetch MCP 来检查“开放域信息搜索”，并将其构建为一个更加开放的任务。 
- Salesforce 表示，他们必须设计能够反映实际用例的全新 MCP 任务。针对每个领域，他们创建了四到五种研究人员认为 LLM 可以轻松完成的任务。例如，研究人员为模型分配了一个目标，包括路线规划、确定最佳站点以及定位目的地。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cj5t8PERTG35u2dDJBYn3rzM4GkqG0mibvEISmmUZQfmKApwdtib0ShrQ/640?wx_fmt=png&from=appmsg)
- 李教授表示：“MCP-Universe 专注于利用基于执行的评估器创建具有挑战性的现实世界任务，这些评估器可以在复杂场景中对代理进行压力测试。此外，MCP-Universe 还提供了一个可扩展的框架/代码库，用于构建和评估代理。” 
- Salesforce 在测试中发现，GPT-5 的成功率最高，尤其是在财务分析任务方面。Grok-4 紧随其后，击败了所有浏览器自动化模型。Claude-4.0 Sonnet 位列第三，尽管其性能数据并未高于其所遵循的任何一个模型。在开源模型中，GLM-4.5 表现最佳。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cjh3icr92xRbVy4OgHO70w7BVa4ibBibtibuBV8YFQLuQW4Gl1y7skIEPWg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3c7JWeO0WuhCXZiaLEYdlZlJD4OAUUMzPbxib6VQicZicVtfia1QbEExmiatHA/640?wx_fmt=png&from=appmsg)
- 论文指出：“这些发现凸显了当前前沿的 LLM 在各种现实世界的MCP任务中仍然无法可靠地执行任务。因此，我们的MCP-Universe基准测试为评估现有基准测试服务不足领域的 LLM 性能提供了一个具有挑战性且必要的测试平台。” 
- 李告诉 VentureBeat，他希望企业能够使用 MCP-Universe 来更深入地了解代理和模型在任务中失败的地方，以便他们可以改进他们的框架或 MCP 工具的实现。 

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cbSbLFYOD75sTDjuiah4Ul8R3BBj8zNvGUSzKyfhx9Cy8nUiaj6Kib5m0A/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cg2ELGdJANcq7DvNwGedNwBIeTYrnlT8CuCksibXtY6k2W9ljDZDGib9g/640?wx_fmt=png&from=appmsg)
- 采用互操作性标准（例如模型上下文协议 (MCP)）可以帮助企业深入了解代理和模型如何在其固有框架之外运行。然而，许多基准测试未能捕捉到与 MCP 的实际交互。 
- Salesforce AI Research 开发了一个名为 MCP-Universe 的新开源基准测试，旨在追踪 LLM 在现实世界中与 MCP 服务器的交互情况。该公司认为，这将更好地描绘出模型与企业实际使用的工具在现实生活中的实时交互。在初步测试中，它发现像OpenAI最近发布的 GPT-5这样的模型虽然性能强劲，但在实际场景中的表现仍然不佳。 
- MCP-Universe 通过工具使用情况、多轮工具调用、长上下文窗口和大型工具空间来捕获模型性能。它基于现有的 MCP 服务器，可以访问实际数据源和环境。 
- MCP-Universe 加入了其他基于 MCP 的拟议基准测试，例如  马萨诸塞大学阿默斯特分校和西安交通大学的MCP-Radar（https://arxiv.org/abs/2505.16700），以及北京邮电大学的MCPWorld （https://arxiv.org/abs/2506.07672）。它还以 Salesforce 于 7 月发布的MCPEvals 为基础，后者主要关注代理。李表示，MCP-Universe 与 MCPEvals 最大的区别在于后者采用合成任务进行评估。 
- MCP-Universe 评估每个模型执行一系列模拟企业实际执行任务的性能。Salesforce 表示，其设计的 MCP-Universe 涵盖了企业使用的六个核心领域：位置导航、存储库管理、财务分析、3D 设计、浏览器自动化和 Web 搜索。它访问了 11 台 MCP 服务器，总共执行了 231 项任务。 
- *   位置导航专注于地理推理和空间任务的执行。研究人员利用谷歌地图MCP服务器进行此过程。 
- *   存储库管理域查看代码库操作并连接到 GitHub MCP 以公开版本控制工具，如存储库搜索、问题跟踪和代码编辑。 
- *   网络搜索领域采用 Google Search MCP 服务器和 Fetch MCP 来检查“开放域信息搜索”，并将其构建为一个更加开放的任务。 
- Salesforce 表示，他们必须设计能够反映实际用例的全新 MCP 任务。针对每个领域，他们创建了四到五种研究人员认为 LLM 可以轻松完成的任务。例如，研究人员为模型分配了一个目标，包括路线规划、确定最佳站点以及定位目的地。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cj5t8PERTG35u2dDJBYn3rzM4GkqG0mibvEISmmUZQfmKApwdtib0ShrQ/640?wx_fmt=png&from=appmsg)
- 李教授表示：“MCP-Universe 专注于利用基于执行的评估器创建具有挑战性的现实世界任务，这些评估器可以在复杂场景中对代理进行压力测试。此外，MCP-Universe 还提供了一个可扩展的框架/代码库，用于构建和评估代理。” 
- Salesforce 在测试中发现，GPT-5 的成功率最高，尤其是在财务分析任务方面。Grok-4 紧随其后，击败了所有浏览器自动化模型。Claude-4.0 Sonnet 位列第三，尽管其性能数据并未高于其所遵循的任何一个模型。在开源模型中，GLM-4.5 表现最佳。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cjh3icr92xRbVy4OgHO70w7BVa4ibBibtibuBV8YFQLuQW4Gl1y7skIEPWg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3c7JWeO0WuhCXZiaLEYdlZlJD4OAUUMzPbxib6VQicZicVtfia1QbEExmiatHA/640?wx_fmt=png&from=appmsg)
- 论文指出：“这些发现凸显了当前前沿的 LLM 在各种现实世界的MCP任务中仍然无法可靠地执行任务。因此，我们的MCP-Universe基准测试为评估现有基准测试服务不足领域的 LLM 性能提供了一个具有挑战性且必要的测试平台。” 
- 李告诉 VentureBeat，他希望企业能够使用 MCP-Universe 来更深入地了解代理和模型在任务中失败的地方，以便他们可以改进他们的框架或 MCP 工具的实现。 
