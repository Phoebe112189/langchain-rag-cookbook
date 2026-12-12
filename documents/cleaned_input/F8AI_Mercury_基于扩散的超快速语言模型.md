---
eid: 83857d0a62eb
is_stale: false
matched_chains:
- core:NVIDIA
- core:H100
- asic:定制芯片
- breakthrough:architecture:DeepSeek.?V3
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:09'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKEmEEbxxicjOTwzt3iaxicy3eYnEe6p7zAjCFu0LMJeWUujfA6ZibtvAsoaCNMlXU9b6iaOTrcAoVUr2g/0?wx_fmt=jpeg)

Mercury：基于扩散的超快速语言模型
====================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

https://arxiv.org/abs/2506.17298

摘要

我们推出了 Mercury，这是新一代基于扩散的商用级大型语言模型 (LLM)。这些模型通过 Transformer 架构进行参数化，并经过训练可并行预测多个 token。在本报告中，我们详细介绍了 Mercury Coder，这是我们第一套专为编码应用设计的扩散 LLM。目前，Mercury Coder 有两种尺寸：Mini 和 Small。这些模型在速度与质量的前沿领域树立了新的标杆。根据 Artificial Analysis 进行的独立评估，Mercury Coder Mini 和 Mercury Coder Small 在 NVIDIA H100 GPU 上分别实现了 1109 个 token/秒和 737 个 token/秒的卓越吞吐量，并且比速度优化的前沿模型高出多达 10×在保持同等质量的同时，平均而言，我们讨论了涵盖多种语言和用例的各种代码基准测试的更多结果，以及开发者在 Copilot Arena 上进行的实际验证。目前，该模型在质量方面排名第二，并且是整体速度最快的模型。我们还在platform.inceptionlabs.ai发布了公共 API，并在chat.inceptionlabs.ai发布了免费 Playground 。

1 介绍

扩散模型已经成为生成图像的最先进的方法 \[34\]和视频 \[7\]，持续创作高质量、连贯且多样化的内容 \[36，37，19\]。然而，扩散对离散数据（尤其是语言）的应用仍然局限于小规模实验 \[4，18，25，28，35，23\]。相对于经典自回归模型，扩散模型的优势在于其能够进行并行生成，从而大幅提升速度，此外还具备细粒度控制、推理和多模态数据处理能力。将扩散模型扩展至现代大型语言模型 (LLM) 的规模 \[3，38，16\]同时保持高性能仍然是一个开放的挑战。

在本报告中，我们介绍了 Mercury——Inception Labs 推出的首个基于扩散的大规模语言模型系列。与同类自回归 (AR) 模型相比，Mercury 模型实现了最先进的性能和效率。具体来说，我们推出了 Mercury Coder，这是一组针对代码优化的 Mercury 模型。生成式人工智能的一个主要用例是用于编码应用程序。超过 84% 的开发人员拥有使用代码语言学习者 (LLM) 的经验，这凸显了生成式人工智能在简化软件开发方面日益重要的作用 。\[2\]。然而，一些常见用例（例如自动补全、代码编辑和代理工作负载）的单位用户高延迟限制了编码应用程序的广泛应用。因此，我们将第一组 Mercury 模型的重点放在编码上。

Mercury Coder 模型在关键编码基准测试中展现出强劲性能，凸显了其在常用编程语言中提升的准确性、正确性和填充能力。通过以由粗到精的方式并行生成 token，我们的模型能够更好地利用现代 GPU 架构，从而提高生成算法的运算强度，并提升整体计算效率。这显著提升了用户体验，尤其适用于对延迟敏感、解码密集型的应用，例如编码助手、代理工作负载、思路链推理和边缘计算。随着 AI 推理需求的持续增长，扩散模型可以显著降低推理成本，使其成为大规模 AI 部署更可持续的解决方案。

![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKEmEEbxxicjOTwzt3iaxicy3edJ9rFxxp4paGLxAJ8WXFkPG82bVcATsz2muVWTT1lCAU5motlLeCZQ/640?wx_fmt=png&from=appmsg)

图 1：Mercury Coder 模型的质量与速度权衡。我们发现，在具有挑战性的代码生成基准测试中，Mercury Coder 模型的吞吐量比其他前沿模型高出 10 倍，同时保持了相当的质量。数据来自 Artificial Analysis 进行的第三方评估。

值得注意的是，Mercury 模型保留了基于 Transformer 的架构 \[40\]，确保与近年来为大型语言模型的可扩展训练和推理而开发的许多建模和系统级优化兼容。当被询问时，答案不是一次一个标记地产生，而是以由粗到细的方式产生。改进措施由一个神经网络提出——在我们的例子中是一个 Transformer 模型——该网络在大量数据上进行训练，通过并行修改多个标记来全局提高答案的质量。通过利用已建立的指令调整和对齐方法，我们的模型可以轻松地适应各种应用，并且可以作为自回归模型的直接替代品，大大提高推理时间效率。

在以下章节中，我们将详细介绍基于扩散的语言模型的架构、性能指标和潜在应用。我们的工作代表着我们朝着更高效、可扩展且可控的人工智能系统迈出了一步，对文本生成和多模态人工智能的未来具有广泛的影响。

1.1 贡献

*    本文介绍了 Mercury 系列扩散大型语言模型 (dLLM)，这是推动快速、高质量文本生成前沿的新一代 LLM。
    
*    Mercury 的速度比 Frontier 速度优化的 LLM 快 10 倍。我们的模型在 NVIDIA H100 上以每秒超过 1000 个 token 的速度运行，这一速度此前只有使用定制芯片才能实现。
    
*    除了超快的速度之外，我们的编码模型在涵盖不同用例、编程语言和硬件后端的编码基准上的质量可与高速商业产品相媲美。
    
      
    

2 Inception Mercury 模型系列

本报告介绍了 Inception Mercury 模型，这是一系列速度优化的 dLLM。我们首先关注的是编码模型。编码是一个对延迟高度敏感的领域，生成快速代码的能力直接影响用户体验、代理工作负载和复杂推理。我们介绍了 Mercury Coder 系列中的两个模型。

1\.  Mercury Coder Mini我们的 Mini 模型拥有极快的速度和极具竞争力的质量。我们首次在 H100 GPU 上实现了延迟优化模式下每秒超过 1100 个令牌的吞吐量，同时保持了与主流速度优化开放权重模型相当的质量。

2\.  Mercury Coder Small我们的 Small 模型实现了与主流速度优化前沿模型相媲美的基准性能，同时在延迟优化模式下吞吐量提高了 3-10 倍。它们在编码工作负载下实现了每秒 700 个令牌以上的速度。

2.1 训练

汞扩散模型由一个生成过程定义，该过程从随机噪声开始，逐步将其转换为数据分布中的样本，并并行迭代细化输出。我们的方法扩展了\[28\]通过精心修改数据和计算来扩展学习规模。整个模型的训练数据量级达到数万亿个 token。训练数据包括网络爬取数据以及精心挑选的来自专有数据源的真实和合成数据集。我们所有的开发工作都在大规模的 NVIDIA H100 集群上进行。

更正式地，我们通过一对正向和反向过程来定义我们的扩散模型。正向或噪声过程 q从干净的数据开始 𝐱∈𝒳（自然语言标记序列，例如单词序列）并定义一组潜在变量 𝐳t∈𝒳随着时间的推移 t=1，…，T通过马尔可夫过程表示为 q(𝐳t|𝐳t−1). 潜伏者 𝐳t代表越来越嘈杂的版本 𝐱，以及最终的 𝐳T被设计为根据已知的先验噪声分布进行分布 p⁢(𝐳T). 逆向或去噪过程 p通过第一次采样生成数据 𝐳T∼p(𝐳T)然后应用模型 p(𝐳t−1|𝐳t)迭代地对数据进行去噪。这个过程定义了一个概率分布 p(𝐱)。

模型 p由学习参数定义 θ，因此我们将其表示为 pθ. 选择参数是为了最小化适合的损失 p扭转 q在实践中，这可以通过首先学习去噪模型来实现，即通过最小化

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKEmEEbxxicjOTwzt3iaxicy3eXkTOxfgakHwH6AnDdDA139ZoaibLuINVCT3EUqFcSlSaoDWbNFLxV8A/640?wx_fmt=png&from=appmsg)

在其中 γ⁢(t)≥0是一个用户指定的函数，为每个噪声级别分配一个权重，并且 pθ⁢(𝐱|𝐳t)是干净数据的分布 𝐱给定噪声数据 𝐳t。然后可以使用降噪器来生成，例如通过定义 pθ⁢(𝐳t−1|𝐳t)=∑xq⁢(𝐳t−1|𝐳t，𝐱)⁢pθ⁢(𝐱|𝐳t)。

架构

Inception Mercury 模型基于 Transformer 架构 \[40\]。需要注意的是，这种架构选择与 Mercury 模型基于扩散的事实是相互独立的。扩散意味着特定的训练和生成算法，但不会对所训练的神经网络架构施加限制。例如，dLLM 也可以基于循环架构 \[32，17\]。这类似于图像扩散模型的架构选择，其中去噪网络也可以用 U-Net 进行参数化 \[19\]或变压器 \[31\]。依赖 Transformer 架构有很多优势。它使 Mercury 模型能够受益于低级原语的高效实现，并简化了超参数搜索和优化。

微调和校准

Inception Mercury 模型可以通过 RLHF 对下游数据集进行进一步的预训练、微调和对齐 。30\]或 DPO  \[33\]技术来提升下游性能。所有阶段的关键变化是用去噪扩散损失代替自回归损失。

上下文长度

Inception Mercury 模型开箱即用，支持高达 32,768 个 token 的上下文长度，并通过上下文扩展方法支持高达 128k 个 token。该协议遵循用于开发语言模型的标准训练方案 \[16，42，26\]。

2.2 推理

提示

除了从头生成完整序列外，我们的推理方法还支持根据提示或上下文进行灵活的生成。鉴于 Mercury 模型支持条件生成，并且能够在与传统语言模型类似的数据集上进行训练、微调和对齐，Mercury 模型也支持与传统 LLM 类似的提示功能。这包括零样本提示、少样本提示 \[8\]和思路 \[41\]。

服务

虽然先前的扩散模型如\[28\]表明可以减少十亿分之一参数模型的前向传递迭代次数，但它们未能显示出挂钟效率的提高。从系统角度来看，我们算法的速度优势归功于它最大限度地利用了常用硬件加速器（如 NVIDIA GPU）上的计算能力。为了确保最大速度，我们依靠实现高效扩散采样的专有推理引擎。该引擎具有动态批处理采样和分页实现，可以在生产工作负载下自动导航速度/质量权衡。为了进一步提高性能，我们利用一组自定义内核来并行推理工作负载。从用户的角度来看，我们可以向用户公开与 OpenAI 标准兼容的 API。这种与现有 API 的向后兼容性使 Mercury 可以作为自回归模型的直接替代品。

3 功能

本节深入分析了 Mercury 在质量和解码效率方面的能力。我们的模型在 2025 年 2 月托管的 API 端点上进行了测试。

3.1 基线

我们将 Mercury 与四组自回归 LLM 基线进行对比。这些模型组针对不同的用例，并在准确率和速度之间取得了不同的平衡。

开放权重速度优化模型

我们与 Llama 3.1 的模型进行了比较 \[15\]、Qwen2.5  \[20\]，Mistral \[29\]和 DeepSeek V2  \[14\]家族。

开放权重前沿模型

在这个类别中，我们与 DeepSeek V3 进行了比较 \[13\]相当于Claude 3.5 Sonnet \[1\]和GPT 4o  \[21\]性能出色，同时重量却保持开放。

闭合权重速度优化模型

这些专有模型提供较低的单位令牌成本和快速的推理速度，通常旨在部署在对延迟敏感的环境和较简单的任务中。它们在性能和成本之间取得了平衡，并且在摘要和自动完成等任务上可以匹敌前沿性能。在评估中，我们考虑了 Claude 3.5 中的模型 \[1\]，GPT 4o  \[21\]、Gemini 2.0 Flash  \[12\]、亚马逊 Nova  \[22\]和 Codestral  \[39\]家族。

封闭权重前沿模型

闭权前沿模型代表了语言模型性能的前沿。这些模型通常位于 LLM 基准的顶端；然而，它们通常不公开用于对齐或微调。在我们的比较中，我们纳入了领先的专有模型（GPT 4o  \[21\]，Claude 3.5 Sonnet \[1\]）。但请注意，Mercury 模型属于速度优化类，其目标速度-成本-性能权衡与前沿模型不同；我们仅出于上下文目的包含这些数字。

表 1：不同编码基准上各种模型的性能（pass@1）比较，按模型类别分组。' \* ' 表示由人工分析报告的指标。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKEmEEbxxicjOTwzt3iaxicy3eSAc3OaicCvnr5oUlGqlCGqkZmSquqWYB6KjVjIX7L83gHWjSOiaiae93A/640?wx_fmt=png&from=appmsg)

  

3.2 编码能力

3.2.1 评估基准

我们报告了我们的编码模型在标准基准上的质量。HumanEval  \[10\]和MBPP  \[5\]根据测试通过率评估 Python 代码生成。EvalPlus  \[27\]将评估扩展到更多测试用例。LiveCodeBench  \[24\]专注于更复杂的编码场景。MultiPL-E  \[9\]评估跨 C++、JavaScript、Java、PHP、Bash 和 TypeScript 的多语言代码生成。FIM  \[6\]衡量针对类似自动完成场景的代码填充能力。

速度

我们将 Mercury 与现有自回归模型的速度进行比较。我们评估了每种模型端到端部署的速度（即比较 API）。在 Mercury 模型的背景下，我们评估了在 Nvidia 硬件上我们定制的服务引擎上的部署。

我们报告的结果来自由 Artificial Analysis (AA) 公司1进行的独立第三方对各种 API 的评估。该评估基于一系列以编程为中心的提示，其中包含约 1,000 个输入令牌和 1,000 个输出令牌，这些令牌均为 AA 专有。我们使用吞吐量（以输出令牌/秒为单位）作为主要速度指标。吞吐量的测量方法是：在目标数据集上执行推理，并将从第一个令牌到该输出令牌的处理时间除以数据集中的输出令牌数量。

为了比较 Mercury 与现有模型的端到端速度，我们报告了由 Artificial Analysis 估算的这些模型的商业 API 的速度。这些速度测量值对应于 AA 针对支持该模型的云提供商进行基准测试的吞吐量中值。

3.2.2结果

表 2：不同编程语言的 MultiPL-E 基准测试中各种模型的性能比较（值以 % 为单位）。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKEmEEbxxicjOTwzt3iaxicy3eXq43qpsDnyVzfMLEpMPMCkmqk8D7SpH8woHoemKR1KA1fjSV3mgrsQ/640?wx_fmt=png&from=appmsg)

表 3：按模型类别分组，对各种模型在中间填充 (FIM) 单线和随机跨度光基准上的性能进行比较。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKEmEEbxxicjOTwzt3iaxicy3enYZbruII4ruesibX5By3YZ0hX5KSPbOGLuzd9Ws7thhsSGpoToReTaw/640?wx_fmt=png&from=appmsg)

表 1比较了各种模型在关键代码生成基准上的性能，包括 HumanEval、MBPP、EvalPlus、MultiPL-E、LiveCodeBench 和 BigCodeBench。

整体编码性能

我们的小型型号 Mercury Coder Mini 性能优于所有开放式型号，同时 8×速度更快，达到 1，100每秒处理令牌数。这使得它成为对效率要求极高的实际应用的理想之选。同时，Mercury Coder Small 的性能与 Claude 3.5 Haiku 和 Gemini 2.0 Flash 等前沿速度优化模型相当，而且速度更快。虽然一些速度优化模型速度很快，但在延迟和准确率之间仍然存在权衡——扩散模型显著推动了帕累托前沿。

跨编程语言的性能

我们在 MultiPL-E 基准上评估了多个代码生成模型，评估了它们在六种编程语言（C++、Java、JavaScript、PHP、Bash 和 TypeScript）中的性能。表 2显示了每个模型的准确率，以生成的正确解决方案的百分比来衡量。在开放权重模型中，Mistral Small 3 和 OpenCoder 8B Instruct 实现了最高的平均性能。Frontier 速度优化模型，例如 Gemini 2.0 Flash Lite 和 Codestral 2501，表现出色，在保持效率的同时优于许多开放权重模型。我们的模型 Mercury Coder Mini 和 Mercury Coder Small 优于开放权重模型，并且与成熟的速度优化模型表现出竞争力，尤其是在 Java 和 JavaScript 中。这些结果凸显了扩散在多语言代码生成中的有效性。

填入中间

我们评估模型在填空 (FIM) 任务上的性能，评估它们在单行和随机跨度轻量设置下生成缺失代码的能力。表 3展示了不同模型类别的结果。在开放权重模型中，Qwen 2.5 Coder 7B Instruct 取得了最高的性能。Frontier 速度优化模型表现出更强的效果，其中 Codestral 2501 领先，其次是 GPT-4o Mini 和 Gemini 2.0 Flash Lite，它们在准确率和效率之间保持了平衡。我们的模型 Mercury Coder Mini 和 Mercury Coder Small 在 FIM 任务中取得了最佳性能，超越了包括 Codestral 2501 在内的所有评估模型。这些结果凸显了我们的模型在代码补全场景中的有效性。

Copilot Arena 上的人工评估

表 4：Co-Pilot Arena 模型的延迟、Elo 评分和排名比较。数据通过 Copilot Arena 获取。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKEmEEbxxicjOTwzt3iaxicy3eHqoUQWwkajxwGPZDqNzIaZLIicjXzh0eBBIe0S1QBXyuFmSliaBpwHoA/640?wx_fmt=png&from=appmsg)

我们通过在代码助手的设置中与其他模型进行人工评估来补充基准测试结果。具体来说，我们在 Copilot Arena 上评估了 Mercury Coder Mini  。11\]，一个向用户展示来自不同模型的代码完成并提供他们的偏好的平台。

在 Copilot Arena 上，Mercury Coder Mini 并列第二，其性能超越了 GPT-4o Mini 和 Gemini-1.5-Flash 等速度优化模型，甚至超过了 GPT-4o 等更大的模型。同时，它也是速度最快的模型，平均延迟仅为 25 毫秒，大约是 GPT-4o Mini 的 4 倍。

缩放

现代大型语言模型的性能会随着规模和训练数据的增加而不断提升。虽然大多数研究都集中在自回归模型上，但人们对扩散大型语言模型的扩展特性了解甚少。我们观察到，在所有基准测试中，我们规模更大的小型模型的性能始终优于小型模型。这些结果凸显了进一步扩展 dLLM 的潜力。

  

Inception Labs

Samar Khanna, Siddhant Kharbanda, Shufan Li, Harshit Varma, Eric Wang, Sawyer Birnbaum, Ziyang Luo, Yanis Miraoui, Akash Palrecha, Stefano Ermon, Aditya Grover, Volodymyr Kuleshov

[\[email protected\]](/cdn-cgi/l/email-protection)