# 删除报告：超越_GPT_架构_谷歌的_Diffusion_方法为何能重塑_LLM_部署.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/超越_GPT_架构_谷歌的_Diffusion_方法为何能重塑_LLM_部署.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__GPT_____Diffusion___LLM__612de840.md

## 统计
- 原始行数: 181
- 正则后行数: 173
- 最终行数: 173
- 正则删除行数(估算): 17
- LLM二次删除行数: 0
- 最终删除行数(估算): 17
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSmhpqkT1I6RhvVXFvibiczNgj8gM8cxNMeic6YJAFI5el7Go08LJ3X58jw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSyRlw0X2aTRJSM1yPOicNJxDIicddlbjY1e0dSe1F17rYLSvExSYe5UVQ/640?wx_fmt=png&from=appmsg)
- 上个月，谷歌 DeepMind推出了全套全新 AI 工具和创新技术，并发布了Gemini Diffusion。该实验性研究模型采用基于扩散的方法来生成文本。传统上，像 GPT 和 Gemini 这样的大型语言模型 (LLM) 依赖于自回归，这是一种循序渐进的方法，每个单词都是基于前一个单词生成的。扩散语言模型 (DLM)，也称为基于扩散的大型语言模型 (dLLM)，采用一种在图像生成中更常见的方法，从随机噪声开始，逐渐将其细化为连贯的输出。这种方法显著提高了生成速度，并可以提高连贯性和一致性。 
- Gemini Diffusion 目前可作为实验演示使用；请在此处注册等候名单 以获取访问权限。 
- 相比之下，扩散模型始于随机噪声，逐渐将其去噪为相干输出。当应用于语言时，该技术具有诸多优势。文本块可以并行处理，从而有可能以更高的速率生成完整的片段或句子。 
- 据报道，Gemini Diffusion 每秒可生成 1,000-2,000 个代币。相比之下，Gemini 2.5 Flash 的平均输出速度为每秒 272.4 个代币。此外，生成过程中的错误可以在精炼过程中得到纠正，从而提高准确性并减少幻觉的数量。在细粒度准确性和代币级控制方面可能会有所取舍；然而，速度的提升将彻底改变众多应用的格局。 
- **前向扩散：**对于训练数据集中的每个样本，噪声会在多个周期（通常为 500 到 1,000 个周期）内逐渐添加，直到与随机噪声无法区分。 
- 该过程使用不同的样本和噪声水平重复数百万次，使模型能够学习可靠的去噪函数。 
- 训练完成后，该模型能够生成全新的句子。DLM 通常需要一个条件或输入，例如提示、类别标签或嵌入，来引导生成过程达到预期结果。该条件会被注入到去噪过程的每个步骤中，从而将初始的噪声块塑造成结构化且连贯的文本。 
- 研究人员使用多个基准测试对这两个模型进行了比较，并根据模型首次尝试得出正确答案的次数进行评分。Gemini Diffusion 在编码和数学测试中表现出色，而 Gemini 2.0 Flash-lite 在推理、科学知识和多语言能力方面则更具优势。 
- 在不到两秒钟的时间内，Gemini Diffusion 创建了一个带有视频预览和音频计的工作界面。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSIHT3zliaJ8dr6hdjoe22JdOFOrwoGX5G1lAX4QRHCoCJOHySLXZRtwg/640?wx_fmt=png&from=appmsg)
- Gemini Diffusion 还具有“即时编辑”功能，该模式允许用户粘贴文本或代码并实时编辑，几乎无需任何提示。即时编辑功能适用于多种文本编辑，包括纠正语法、更新文本以适应不同的读者群体，以及添加 SEO 关键词。此外，它还适用于重构代码、为应用程序添加新功能或将现有代码库转换为其他语言等任务。 
- 可以肯定地说，任何需要快速响应时间的应用程序都将受益于 DLM 技术。这包括实时和低延迟应用程序，例如对话式 AI 和聊天机器人、实时转录和翻译，或 IDE 自动完成和编码助手。O'Donoghue  
- 表示，对于利用“内联编辑（例如，获取一段文本并进行一些更改）”的应用程序，扩散模型的适用性是自回归模型所不具备的。由于“双向注意力机制提供的非因果推理”，DLM 在推理、数学和编码问题方面也具有优势。DLM  

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSmhpqkT1I6RhvVXFvibiczNgj8gM8cxNMeic6YJAFI5el7Go08LJ3X58jw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSyRlw0X2aTRJSM1yPOicNJxDIicddlbjY1e0dSe1F17rYLSvExSYe5UVQ/640?wx_fmt=png&from=appmsg)
- 上个月，谷歌 DeepMind推出了全套全新 AI 工具和创新技术，并发布了Gemini Diffusion。该实验性研究模型采用基于扩散的方法来生成文本。传统上，像 GPT 和 Gemini 这样的大型语言模型 (LLM) 依赖于自回归，这是一种循序渐进的方法，每个单词都是基于前一个单词生成的。扩散语言模型 (DLM)，也称为基于扩散的大型语言模型 (dLLM)，采用一种在图像生成中更常见的方法，从随机噪声开始，逐渐将其细化为连贯的输出。这种方法显著提高了生成速度，并可以提高连贯性和一致性。 
- Gemini Diffusion 目前可作为实验演示使用；请在此处注册等候名单 以获取访问权限。 
- 相比之下，扩散模型始于随机噪声，逐渐将其去噪为相干输出。当应用于语言时，该技术具有诸多优势。文本块可以并行处理，从而有可能以更高的速率生成完整的片段或句子。 
- 据报道，Gemini Diffusion 每秒可生成 1,000-2,000 个代币。相比之下，Gemini 2.5 Flash 的平均输出速度为每秒 272.4 个代币。此外，生成过程中的错误可以在精炼过程中得到纠正，从而提高准确性并减少幻觉的数量。在细粒度准确性和代币级控制方面可能会有所取舍；然而，速度的提升将彻底改变众多应用的格局。 
- **前向扩散：**对于训练数据集中的每个样本，噪声会在多个周期（通常为 500 到 1,000 个周期）内逐渐添加，直到与随机噪声无法区分。 
- 该过程使用不同的样本和噪声水平重复数百万次，使模型能够学习可靠的去噪函数。 
- 训练完成后，该模型能够生成全新的句子。DLM 通常需要一个条件或输入，例如提示、类别标签或嵌入，来引导生成过程达到预期结果。该条件会被注入到去噪过程的每个步骤中，从而将初始的噪声块塑造成结构化且连贯的文本。 
- 研究人员使用多个基准测试对这两个模型进行了比较，并根据模型首次尝试得出正确答案的次数进行评分。Gemini Diffusion 在编码和数学测试中表现出色，而 Gemini 2.0 Flash-lite 在推理、科学知识和多语言能力方面则更具优势。 
- 在不到两秒钟的时间内，Gemini Diffusion 创建了一个带有视频预览和音频计的工作界面。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSIHT3zliaJ8dr6hdjoe22JdOFOrwoGX5G1lAX4QRHCoCJOHySLXZRtwg/640?wx_fmt=png&from=appmsg)
- Gemini Diffusion 还具有“即时编辑”功能，该模式允许用户粘贴文本或代码并实时编辑，几乎无需任何提示。即时编辑功能适用于多种文本编辑，包括纠正语法、更新文本以适应不同的读者群体，以及添加 SEO 关键词。此外，它还适用于重构代码、为应用程序添加新功能或将现有代码库转换为其他语言等任务。 
- 可以肯定地说，任何需要快速响应时间的应用程序都将受益于 DLM 技术。这包括实时和低延迟应用程序，例如对话式 AI 和聊天机器人、实时转录和翻译，或 IDE 自动完成和编码助手。O'Donoghue  
- 表示，对于利用“内联编辑（例如，获取一段文本并进行一些更改）”的应用程序，扩散模型的适用性是自回归模型所不具备的。由于“双向注意力机制提供的非因果推理”，DLM 在推理、数学和编码问题方面也具有优势。DLM  
