---
eid: d22fffc0717b
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:CUDA
- core:H100
- core:H200
- core:B200
- core:GB200
- core:HGX
- core:NVLink
- storage:HBM
- M7:NVIDIA
- M7:英伟达
- M7:META
priority: 4
research_type: T3
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:09'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM978ZJFFXJ9g1DqtOZpRGNY9Vx5CHcNnYfNtwwfSyDBFicBIEzMMAP3AQ/0?wx_fmt=jpeg)

AMD vs NVIDIA 推理基准测试：谁胜出？
=========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

性能与每百万代币成本 MI300X、MI325X、H100、H200、B200、MI355X、VLLM、SGLang、TRT-LLM、ROCm CI 覆盖范围不足，AMD 租赁价格虚高

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9a19OmJXCzoUTTBZjNsW9d0kAlaicYoicJs5ul38rv1pGIrROQVaJPYhw/640?wx_fmt=png&from=appmsg)

长期以来，人们一直声称 AMD 的 AI 服务器能够实现比 Nvidia 更高的单位总拥有成本 (TCO) 推理性能。过去六个月，我们通过对 Nvidia 和 AMD 提供的推理解决方案进行全面分析和基准测试，调查并验证了这一说法。我们原本以为会得到一个简单的答案，但结果却出乎意料地微妙。在聊天应用程序、文档处理/检索和推理等不同任务中，性能表现各不相同。

对于直接拥有并运营 GPU 的超大规模企业和企业，我们发现，在某些工作负载下，Nvidia 的性价比更高，而在其他工作负载下，AMD 的性价比更高。对于使用 Neoclouds 短期至中期租赁（6 个月以下）的客户，Nvidia 始终在性价比上胜出。这是由于 AMD Neoclouds 的缺乏导致 MI300X、Mi325X 的市场租赁价格上涨。相比之下，就 Nvidia GPU 而言，有数百家 Neoclouds 提供 H100、H200 等显卡，使得市场租赁价格更具竞争力。

就上下文而言，AMD MI355X 被认为是 B200 的竞争对手，而 MI325X 则被视为 H200 的竞争对手。然而，正如我们将要提到的，MI325X 的发货延迟，这意味着当它上市时，大多数客户决定放弃它而选择 B200。

在 2024 年 12 月发表关于 AMD 训练的文章之前，我们自 2024 年第三季度以来一直与 AMD 保持密切合作。AMD 已采取行动，提升其推理解决方案的开发者体验和质量，并增加了一些持续集成 (CI) 自动化测试。近 6 个月后，我们认为有必要重新评估。从我们的测试来看，尽管 AMD 迄今为止做出了重大改变，但我们仍然认为仍有很大的改进空间。我们将在本文后面讨论我们遇到的问题以及 CI 覆盖范围的不足。

我们的最终目标是创建一个统一的仪表板，该仪表板公开可用，每天使用最新软件更新，展示跨多种硬件的推理性能，并在多个关键场景（例如长上下文文档任务、聊天机器人任务、推理任务和代理工作流）中展示多个领先模型。该仪表板将涵盖多个主要的推理堆栈，包括 VLLM、SGLang TensorRT LLM 以及未来的 Dynamo 集成。

SemiAnalysis 正在招聘更多技术人员，以帮助我们进一步推进开源基准测试和系统建模工作。这项工作影响深远，并由最佳硬件提供支持，对生态系统也产生了深远的影响。如需申请，请将您的简历和 5 项能够证明您工程卓越能力的要点发送至此处。我们还在韩国和新加坡招聘研究分析师。

我们非常感谢 AMD 和 Nvidia 对我们独立分析的支持。他们在整个过程中提供的技术支持非常宝贵。我们要特别感谢 Anush Elangovan（AMD AI 沙皇）和他的团队，他们对我们的各种错误报告进行了分类和修复，并仔细检查了我们的结果，以确保我们启用了正确的标记（AMD 有很多标记）。在 Nvidia 方面，我们感谢 Ian Buck 的支持，以及 Kedar Pandurang Potdar 和 Sridhar Ramaswamy 对我们的错误报告进行分类和修复，并给予了大力支持。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9uLWnxPeOqsSW9e4juHdLlks7pdCiaMJsuNpgAFy74SoIp7SYHX7wKNQ/640?wx_fmt=png&from=appmsg)

感谢 TensorWave、Nebius、Crusoe、DataCrunch 和 CoreWeave 的计算以及对实现独立基准测试和分析的开放生态系统的支持。资料来源：SemiAnalysis

H100、MI300X、H200、MI325X、B200、MI355X

推理的解码阶段往往受内存带宽限制。因此，两个重要的系统规格是 HBM 容量和 HBM 带宽。我们发现，单个 MI300 节点（1,536GB HBM 容量）比 H100 节点（640GB HBM 容量）具有明显优势，因为 H100 甚至无法在单个节点内安装 DeepSeek V3 FP8。NVIDIA 在 2024 年第三季度解决了容量不足的问题，开始量产 H200。H200 拥有 141GB 内存，而 H100 的 HBM 容量仅为 80GB，并且在我们的测试中性能优于 MI300。AMD 针对 H200 的回应是 MI325X，但遗憾的是它上市太晚，客户选择购买 B200。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9yibH3F0m0vic6gPFtXciaAnicmOUCibyAVbxmOzU0Od3Y01UaSIBBZc7uHA/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

MI325X 原定于 2024 年第三季度发货，与 H200 开始发货的同一季度，但由于延迟，它改为在 2025 年第二季度开始批量发货。这使得它与 HGX x86 B200 SXM 直接竞争，后者于 2025 年第一季度开始向客户推出。大多数客户决定购买 B200 而不是 MI325X，这就是为什么 MI325X 在 Meta 之外没有看到大量超大规模产量的原因。

需要明确的是，生产延迟不仅仅是 AMD 的问题，在 Nvidia 方面，GB200 NVL72 也面临着巨大的延迟，因为集成 NVLink 背板面临挑战，并且缺乏可供集群操作员使用的背板调试工具。

AMD 与 Nvidia 数据中心 AI GPU 的市场份额

自 2023 年第一季度以来，AMD 在数据中心 AI GPU 领域的市场份额一直在稳步增长。然而，在 2025 年第一季度，英伟达的 Blackwell 芯片开始大规模量产，而 AMD 的对应产品要到 2025 年第三季度才会上市，导致 AMD 的市场份额在 2025 年第一季度出现下滑。我们预计 AMD 的市场份额将在 2025 年第二季度下降。不过，随着 AMD MI355X 芯片将于今年晚些时候上市，以及 AMD 软件改进的快速步伐，我们认为 AMD 有可能在今年年底或明年年初重新夺回部分市场份额。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM93t8micKu1EDqDGv8GMhziazddroSRj4QHUeaJox5RYbOm7rw4hiaBOn0Q/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis 加速器模型、AMD 收益、Nvidia 收益

推理基准测试方法 – 在线吞吐量与延迟

为了使我们的基准测试尽可能接近真实的推理工作负载，我们的推理基准测试方法侧重于分析给定配置下每位用户的在线吞吐量与端到端延迟之间的关系，而非基于传统的离线基准测试。与离线基准测试不同，离线基准测试是在理想条件下测量吞吐量，不考虑实际延迟的影响，而我们的方法则明确地捕捉了系统并发处理的用户数量与每个用户所经历的延迟之间的权衡。通过逐步增加并发用户数量，我们可以测量延迟的增长情况，从而得出一个能够直接反映运营条件和用户体验的实际吞吐量指标。

我们将首先解释要理解的关键指标及其定义。

吞吐量衡量的是给定时间段内完成的工作量，例如，每个 GPU 每秒可以处理多少个令牌。更高的吞吐量意味着系统可以同时处理更多请求，从而提高整体容量、效率和收益。

延迟是指完成单个请求所需的时间——从发出请求到最终响应交付。更低的延迟意味着更快的响应和更好的用户体验。在我们的框架中，我们关注端到端 (E2E) 延迟，其定义如下。

在推理基准测试中，这两个指标是相互关联的。通过增加并发请求来提高吞吐量通常会增加单个用户所经历的延迟。这是因为，当系统处理大量并发用户时，资源会变得更加紧张，导致单个请求等待更长时间。相反，为了保持快速响应，同时处理的请求数量会减少，因此优化低延迟通常会限制整体吞吐量。

了解吞吐量和延迟之间的平衡对于选择正确的配置至关重要——交互式应用程序优先考虑低延迟以获得响应的用户体验，而批处理任务优先考虑更高的吞吐量，即使每个请求的延迟增加。

第一个令牌时间 (TTFT)表示用户从发送请求到接收第一个生成的令牌所经历的初始延迟，反映了预填充整个输入提示令牌的时间。

输出令牌之间的时间 (TBOT)量化了初始令牌生成后连续令牌之间的延迟，从而捕捉稳态推理性能。

端到端 (E2E) 延迟的计算公式为：E2E 延迟 = TTFT + (输出序列长度 \* TBOT)。这是我们分析用户体验的首选指标，因为它涵盖了处理请求时所有导致延迟的因素。这与一些仅比较单 GPU 吞吐量与 TBOT 的分析形成了对比。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9EicxibyEU11evNAG0B9jTIStia1BXMYZiclX6fGt7Ge8fzye7YUvqrWt7g/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

传统的离线基准测试忽略了这些延迟交互和并发效应，无法模拟真实的用户条件，因此产生的吞吐量数值过于乐观，与实际操作环境脱节。当离线基准测试分析吞吐量与批次大小的关系时，结果并不准确，因为即使每个 GPU 的吞吐量在给定的批次大小下相同，不同的 AI 芯片也可能具有截然不同的延迟。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9DOU1J0mWP6JEs7fhibNzRyjWnBYylhicWiaOeic5f1OmCCbbQzpRK4p2aA/640?wx_fmt=png&from=appmsg)

离线吞吐量基准，来源：Signal65

推理基准方法——模型选择

现实世界生产工作负载的模型主要有两类：密集架构和稀疏混合专家 (MoE) 架构。

对于密集模型，我们测试了 FP16 精度的 Llama3 70B 作为中等规模 FP16 部署的代表，并测试了 FP8 精度的 Llama3 405B 作为大规模密集场景的代表。

为了对稀疏 MoE 模型进行基准测试，我们选择了 FP8 精度的 DeepSeekV3 670B。在算术强度、近似活动、总参数数量和内存访问模式方面，DeepSeekV3 的模型架构与前沿封闭模型（例如 OpenAI 的 4o/4.1/o1/o3/o4 模型架构）非常接近。因此，DeepSeek 是用于对 OpenAI 内部模型架构进行基准测试的最佳代理模型。

推理基准方法——输入/输出令牌长度

我们对输入和输出标记长度的三种不同组合进行基准测试，以反映现实的推理场景和性能特征。

第一个场景使用4K 输入和 1K 输出token 的场景。这代表了摘要任务的特点，其特点是需要进行大量的预填充通用矩阵乘法 (GEMM) 运算。该场景严重依赖计算，因此像 NVIDIA GPU 这样在计算密集型预填充方面始终表现优异的架构尤为适合。

第二种场景以1k 输入和 1k 输出标记为特色，与翻译或对话工作负载紧密结合，平衡预填充和解码性能需求。

最后，我们测试了1k 输入和 4k 输出token 的场景。这代表了推理密集型任务，这些任务会输出大量的推理 token，这意味着性能通常受内存带宽而非计算能力的限制。评估这三种输入/输出长度场景，可以全面了解模型和硬件在不同推理工作负载下的性能。

随着工作量的增长和我们收集到更多的数据，我们将在未来更新这些比率。

推理基准方法——推理引擎

在 Llama3 70B 和 405B 上进行推理基准测试时，我们选择 vLLM 作为主要推理引擎。虽然许多用户现在因为性能提升而转向 QWEN，但 Llama3 仍然是最常用的模型。vLLM 是这些模型中应用最广泛的推理框架。由于其优化的性能、易用性和稳健性，它得到了 NVIDIA 和 AMD 的认可和积极推荐。对于 H200 GPU 平台，我们还评估了 TensorRT-LLM (TRT-LLM) 与 vLLM 的协同作用。由于 TensorRT-LLM 最初基于 C++ 实现，用户体验一度不佳，但 NVIDIA 于 12 月推出了基于 Python 的版本，其功能和使用方式与 vLLM 和 SGLang 相似。然而，根据我们最新的测试，这款基于 Python 的 TensorRT-LLM 实现的整体用户体验和成熟度仍然落后于 vLLM，尽管持续的改进正在缩小这一差距。我们对这两种实现都进行了基准测试，以确保其完整性。

TRT-LLM 凭借其全新的 Python Pytorch 后端、用于启动推理实例的简单单行命令行界面以及与 OpenAI 兼容的 HTTP 服务器，变得更加易于使用。然而，它仍然存在诸多问题，例如，DeepSeek 在 TRT-LLM 上运行不佳，而且 Nvidia 尚未发布 Python TRT-LLM-serve docker 镜像，导致用户浪费大量时间从源代码进行安装。我们建议 TRT-LLM 团队修复 DeepSeek V3 实现并发布 TRT-LLM-serve docker 镜像。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9jd590l7icsSE1sChicSwUwesUDrXqVeY2Q3bcDbMW5icAEeOlMMN33onw/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

相比之下，对于规模大得多的 DeepSeek 670B 模型，我们选择了 SGLang 作为推理引擎。SGLang 是 DeepSeek 670B 部署中最常推荐和采用的推理框架，并且由于其能够高效处理更大的模型规模以及 DeepSeek 规模推理工作负载固有的复杂性，获得了 Nvidia 和 AMD 的大力支持。

推理基准测试方法——并行策略

在我们的基准测试方法中，我们系统地评估了每个 GPU 架构和测试场景允许的所有实际张量并行 (TP) 配置。例如，在对 405B 模型进行基准测试时，AMD 的 MI300X 支持 TP=4 和 TP=8 两种配置，而 NVIDIA 的 H100 由于内存和性能限制通常仅支持 TP=8。对于每种并行配置，我们测量吞吐量和延迟以构建性能屋顶线，从而确定在给定延迟要求下提供最大吞吐量的最佳张量并行策略。这种全面的方法确保我们能够准确地确定针对每个 GPU 平台和模型场景定制的最高效、性能最高的并行设置。

请注意，我们仅测试单节点场景——随着分解解码和分解预填充技术的发明（该技术已被所有主流人工智能实验室应用于生产环境），多节点推理已成为事实上的前沿标准。遗憾的是，分解解码/预填充技术目前在 AMD 的开放软件栈上不可用，仅在 Nvidia 的系统上可用。

推理基准方法——如何解读数据

我们的推理基准测试数据应该从性价比和各 GPU 类型之间的相对性能角度来看待。有一些方法可以通过对每种 GPU 类型的每个特定数据点进行微优化（例如，对 FP16 模型使用 FP8 键值缓存，或对最大批量标记进行微优化）来继续提升绝对性能，但这只会优化该特定数据点，而不是整条曲线。因此，我们建议读者关注各 GPU 类型之间的相对性能，而不是实际实现的绝对性能。

另外，请注意，在将 H200 与其他 GPU 类型进行比较时，我们提供了使用 TRT-LLM 推理框架以及使用 vLLM 时 H200 的结果。TRT-LLM 的性能更强大，但其开发者体验不如 vLLM。我们建议同时查看 vLLM H200 和 TRT-LLM H200 的数据点，而不是仅仅查看 TRT-LLM H200 的性能曲线。

我们的基准测试在Docker hub上提供，其中包含我们尝试过的精确 vLLM 和 SGLang 版本，以实现可重复性。

Llama3 70B FP16 吞吐量与延迟结果

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9v35LLiaNujBN1kMNljPiaAn1BDq6aMmKYYpmoTp4MictjtWJgWFM8LxVg/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

上图显示了 LLaMA 3 70B 在 1k 输出/1k 输入场景下的表现，该场景适用于翻译和聊天应用程序。我们发现，在低延迟场景下，搭载 vLLM 的 H100 和 H200 的性能优于两款 AMD GPU，但 MI325X 的表现略有领先，并在更高的批次大小/更高的并发性下超越了 Nvidia 的配置。

关于张量并行 (TP) 大小，我们发现 TP=8 在低延迟场景中占主导地位，而 TP=2 或 TP=4 在更大的批量大小/高并发性下可提供最高吞吐量。对于 AMD GPU，TP=1 永远不会提供最佳性能，只有 MI325X 在高并发性下例外。我们认为这是因为在高并发性下，通信量足够大，以至于我们看到从 HBM 加载数据和通过 NVLink 传输数据之间的性能差异。MI325X 的 TP=1 数据点显示了高 HBM 带宽的优势。

总体而言，搭载 TRT-LLM 的 H200（简称 H200-TRT）在基准测试中占据主导地位。我们认为这得益于 NVIDIA 对其硬件的深入了解，以及在性能调校方面投入的巨大努力。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM95icoKZNox8gq0uvz7fZCbBuUCanmAmA7kLdArFTFVhNLmF138Lo0jGA/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

对于 LLaMA 3 70B 上的推理类工作负载（1k 输入，4k 输出），H100 的性能严重落后于所有其他 GPU，其性能很快稳定在每 GPU 每秒约 900 个令牌的水平。另一方面，MI325X 的稳定时间比所有其他 GPU 都晚，这意味着它在 450 秒左右的延迟下拥有最高的吞吐量。这也解释了为什么搭载 vLLM 的 H200 在高并发性下超越了 MI325X，即使在低延迟区域表现优于 MI325X。在低于 300 秒的延迟场景下，我们看到性能排名（从最好到最差）清晰地如下：搭载 TensorRT-LLM 的 H200、H200、MI325X、MI300X 和 H100。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9wdU6uvxxwIb8RscyGM6krBSlztenV7FoWcrcsZ5MztXsNVzykRZl8Q/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

当使用 LLaMA 3 70B 处理类似汇总的工作负载（4k 输入，1k 输出）时，这类工作负载预填充量大的特性通常对 Nvidia GPU 有利。我们看到，在 30 秒延迟之后，H100 超越了 MI300X，而搭载 vLLM 的 H200 则领先于 MI325X。然而，MI325X 的 TP=1 配置在高并发性下再次表现出色，其性能优于搭载 vLLM 的 H200。搭载 TensorRT LLM 的 H200 仍然无可匹敌，从 20 秒开始的每个时间点都提供了最高的吞吐量。

Llama3 405B FP8 吞吐量与延迟结果资料

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9cY8EfF7jsD5Nv7Wj4OoPyB2LVAic7WbSZbd46VbuibbPo4YF4ia3EHqkw/640?wx_fmt=png&from=appmsg)

来源：SemiAnalysis

对于在 1k 输入和 1k 输出条件下服务 LLaMA 3 405B，我们发现大多数设置很快便会达到稳定状态。在低于 40 秒的延迟下，MI325X 和 MI300X 均优于 H100，甚至令人惊讶地优于搭载 vLLM 的 H200。总体而言，MI325X 的性能始终优于搭载 vLLM 的 H200、MI300X 和 H100。在 150 秒的延迟限制下，H100 的速度几乎无法达到每秒 400 个令牌。这体现了内存带宽在服务大型高密度模型时的重要性。

与此同时，搭载 TensorRT LLM 的 H200 再次碾压竞争对手。它在 150 秒的延迟内，每 GPU 每秒可处理近 1,000 个令牌，并且没有出现更高并发性带来的停滞迹象。我们认为这是因为 TensorRT-LLM 对内存使用具有更好的控制，因此它可以维持更高的内存利用率并提升性能。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9944F1d42zWVkflH8Nx5lL293UouvSYPkMwgDMXOEMicWmEQMoNkHpGg/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

使用 LLaMA 3 405B 进行推理工作负载（1k 输入，4k 输出）时，内存受限的影响显而易见。例如，我们发现 H100 的吞吐量不到同类产品的一半。我们还发现，搭载 vLLM 的 H200 性能不如 MI300X，只有在更高并发性下（执行更多计算）才能再次超越 MI300X。然而，这并不能帮助搭载 vLLM 的 H200 与 MI325X 竞争。MI325 在所有场景下的性能均优于 H100、MI300X 和搭载 vLLM 的 H200。

搭载 TensorRT-LLM 的 H200 再次展现了其技术实力，与 MI325X 相比，在延迟相似的情况下，吞吐量提升高达 1.5 倍。这表明 vLLM 远未达到最佳水平，也解释了为什么 vLLM 将 TensorRT-LLM 视为其主要竞争对手。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9iaicYtyyNoADibmuHTx1Ku9hysiaxPbZ5ElU5VILibbjFrL1c82oNde6nVA/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

根据上图，我们可以得出结论，处理大型高密度模型是 AMD GPU 的强项。具体来说，MI325X 在所有延迟场景下都遥遥领先于竞争对手，MI300X 甚至在 250 秒左右的延迟标记下超越了搭载 vLLM 的 H200。另一方面，H100 的稳定速度约为每秒 350 个令牌，而搭载 vLLM 的 H200 则为每秒 600 个令牌。与其他情况一样，搭载 TensorRT-LLM 的 H200 占据主导地位，在 50 秒延迟标记后显著超越所有其他配置。

尽管工作负载是预填充的，但运行大型密集模型进行类似汇总的工作负载仍然受到内存限制，我们可以从图表中看到效果。

这就是 Meta 选择使用 MI300X 和 MI325X 来为大型模型提供服务的原因。

DeepSeekV3 670B FP8 吞吐量与延迟结果

对于 DeepSeekv3 670B，我们使用 SGLang 推理框架，并测试了 H200、MI300 和 MI325X。我们没有测试 H100，因为它无法将 DeepSeekV3 670B 集成到单个节点中。

对于翻译和聊天应用场景（1k 输入 1k 输出），我们发现 H200 在所有延迟级别上均优于 MI300X。MI325X 仅在 25 到 35 秒的较小延迟范围内与 H200 竞争。在其余延迟范围内，H200 更胜一筹。在低延迟高交互性方面，当每个模型副本同时只有 4-16 个并发用户时，H200 无疑是赢家。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9fr9dLZf4uibMcu181PDYwBnoYkSAHqa64Yq2hBEiaYFUcbvdEZcSibYuQ/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

我们发现，在推理测试场景（1k 输入/4k 输出）中，H200 在所有延迟范围内均优于 MI300。但 MI325X 在 100 秒以上的延迟范围内优于 H200。在 100 秒以下的延迟范围内，H200 明显胜出。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9jMo0x5YOauWxYoeSVabXslogNw7xV0dXJRMtMBMx8UL4c4PqUWa99w/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

当我们考察摘要任务场景（4k 输入，1k 输出）时，H200 和 MI300X 之间的比较也呈现出同样的结果——H200 在所有延迟范围内都完胜 MI300X。对于 MI325X，在延迟 25 秒后，MI325X 开始超越 H200。在更注重在线低延迟的用例中，H200 胜过 MI300X 和 MI325X。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM95O0rZIqNAMo5xjwW98qjwr35FZFkUtaTicfqKzuFkmc8ia5s2beP5Arg/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

在大多数应用程序所需的低延迟和中等延迟下，H200 优于我们的 MI300X 和 MI325X，因此像 OpenAI 这样的实验室选择了它。

每 GPU 每小时 TCO – 自有和运营集群

在考虑总拥有成本 (TCO) 时，在 AMD 和 NVIDIA GPU 之间进行选择需要仔细评估资本支出和持续运营成本。AMD 的 MI300X 和 MI325X GPU 通常比 NVIDIA 的 H100 和 H200 GPU 具有更低的每小时总成本。

对于每个延迟和模型测试场景，我们计算了以每百万令牌成本为单位的每美元性能，以反映 AMD 和 NVIDIA 在考虑总拥有成本后的性能对比，如下表所示。请注意，下表是根据下表中的 TCO 生成的，代表的是客户购买 GPU 自用的总成本。它并不代表 Neoclouds GPU 租赁用户的成本结构。

在文章的最后，我们将深入探讨如何构建资本支出、运营支出和 TCO 计算背后的详细财务分析和战略考虑。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9IHanlsz5R65OrAI5VwmP8UbMaR77NcWAfU0FibpCyDkePiaZjHISVdkQ/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

Llama3 70B FP16 每百万代币成本

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9RnK79wxKRtwUJ2TqzygaiaVrIc2GKEccicia28TlXWYPxvC0LmfltxlKQ/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

对于超低延迟推理，MI325X 和 MI300X 在 Llama3 70B 聊天和翻译任务（1k 输入/1k 输出）的性价比上超越了所有其他 GPU。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9ribNvfyX4YfsJqodvg0BXjUamxLLiahx24C4nq23hIqn3Gqsteq79l2Q/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

缩小范围并考虑更长的延迟时间，当延迟超过 20 秒时，我们开始看到价格差异。AMD GPU 的性价比低于 H100 和配备 vLLM 的 H200，但随着延迟的增加，MI325X 由于其在高并发性下的出色性能，变得比 H200 更经济。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9frJIIvgEskCwIRru09bRRBRJSVjFzrvHzRakm48y3Rw9aTUo2JIrew/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

转向我们的推理场景（1k 输入，4k 输出），从低延迟应用开始，我们看到 MI325X 和 MI300X 在每 TCO 性能上胜出。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9wV2syUx02osG5AX2pd844Y8ylF4kEDHq0DLZX0eWgCRokO1Liaze0IQ/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

将此分析扩展到更长的延迟期，我们发现在 H100 上运行 LLaMA 3 70B 的成本效益最低，因为其性能较弱。MI300X 和 MI325X 比搭载 vLLM 和 TensorRT LLM 的 H200 更贵，但在更高的延迟下更具竞争力。有趣的是，在 MI300X 上运行的成本几乎与在 MI325X 上运行的成本相同，这表明在这种情况下，MI325X 的性能提升并不能证明价格上涨是合理的。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9TUZLasuJ8Zmnztk100gmIxGibddr7Zy7cmUSLX1hLL9QEbKTNAzdkPQ/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9Z9iaNalWpSPfAnX7S2Ow6yZ6t88J1YL8Yia1NxzOMPtxbd7grphQv4gA/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

我们发现汇总工作负载也呈现出类似的趋势。AMD GPU 在低延迟区域最具成本效益，而 H100 则落后于其他所有配置。虽然搭载 vLLM 和 TensorRT 的 H200 在中等延迟区域最经济，但 MI325X 的每百万令牌成本低于搭载 vLLM 的 H200，并与搭载 TensorRT 的 H200 相当。

Llama3 405B FP8 每百万代币成本

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9FFMicNVLwUPbjDm11bsXMnkqYBevOCscnj32TRuStHAibVmBYAW0gSiaw/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM96akzgIbzSkHHSmzdM58lll80gpB3h9DsvrKWibktb7o3ZU31h41LN7A/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

从聊天和翻译场景开始（1k 输入，1k 输出，AMD GPU 价格更低，并且在服务大型密集模型方面性能更高，这使得成本效率差异更加明显。我们看到 MI325X 的服务成本始终低于带有 vLLM 和 H100 的 H200，并且 MI300X 与使用 vLLM 的 H200 相当。也就是说，带有 TensorRT LLM 的 H200 在 60 秒延迟标记后凭借其卓越的性能再次获胜。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9ickv8OiaMJBCGEqbJBriarNmdQuPBvTicMxGFESZRhcoZticGTC1hbChPNw/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

对于用于推理任务的超低延迟 405B（1k 输入，4k 输出），MI325X 和 MI300X 毫无疑问胜过 H200 vLLM 和 H100 vLLM。它甚至在 TRT-LLM 上也击败了 H200！

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM94bGrkMwH6xXzc4EtL8PLuvHpSlzSLcJovS0ZUa0XibGibn6SVwiaLdEBg/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

考虑到推理任务场景的更长延迟，与所有先前用于服务大型密集模型的配置一样，MI300X 和 MI325X 均比搭载 vLLM 的 H100 和 H200 更具性价比。需要注意的是，搭载 TensorRT LLM 的 H200 仍然是所有配置中性价比最高的，因为它带来的性能提升大于 H200 与 AMD GPU 之间的价格差异。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9Cmeyiau18qRg03sv5BLmPH6aR4VgN3pZozxROmsAk44fW5OJQ8xAoCA/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9KMR9stvaHLmaSW5oyZiaelq8U7wm07NHpx2KxolTO5msVr69icR1Ne1w/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

谈到摘要场景（4k 输入，1k 输出），MI325X 无疑是赢家。在低延迟下，MI325X 的表现优于所有配置，包括搭载 TensorRT LLM 的 H200，即使在高延迟下也保持竞争力。MI300X 在高延迟下的性价比也优于搭载 vLLM 的 H200，在低延迟下则接近搭载 TensorRT LLM 的 H200。令人惊讶的是，这次搭载 TensorRT LLM 的 H200 尽管性能更高，但价格却不合理。

DeepSeekv3 670B FP8 每百万代币成本

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9RibF19ZfFS0S0Jr2RoSLpJ6QjYibF3ytCgWoQbe7ftLIz3icTBUA9FWhg/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

对于聊天和翻译任务（1k 输入，1k 输出），MI300X 的性价比无法与 H200 匹敌，但 MI325X 在 25 到 40 秒的延迟范围内与 H200 相当，但差距不大。单位价格性能的微小提升并不值得为了升级到 ROCm 而付出代价。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9p5Ck0fIkDcnATsKFJ24AAOiasltiaCKtO1TskYcN5ziaL7L4CRdcSrywg/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

对于推理任务（1k 输入，4k 输出），我们发现在延迟 100 秒后，MI325X 的性能表现优于 H200，单位成本性能比 H200 高出 20%。但我们发现，在低延迟/中高交互性的情况下（即延迟低于 100 秒），H200 仍然轻松胜出。就单位成本性能而言，MI300X 在推理任务上与 H200 相比并不具有竞争力。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM953tTCSXZDSNbEThwoWttKczbHLsKebp90UJq02E2NmEmKGukCZTrog/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

对于摘要任务（4k 输入，1k 输出），我们发现 H200 在性价比方面以低延迟/高交互性取胜。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9eQ3fLPhdqKt32KeyGnmHiaSAu6UicwEQft8ekb9RYxMicCXmKV5HKEGgw/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

继续进行总结任务，但看看中高延迟，我们发现 MI300X 与 H200 具有竞争力，并且我们发现 MI325X 的每美元性能比 H200 高出 20-30%。

为什么除了 Hyperscaler 之外没人使用 AMD？

上述每 TCO 性能分析侧重于直接购买场景——将 AMD GPU 与购买 NVIDIA GPU 进行比较，在大型超大规模企业或企业直接购买硬件而不是从 Neoclouds 租用 GPU 的情况下。

说到租用 GPU，成本差异很大。与 NVIDIA 相比，AMD 面临着明显的竞争劣势，主要是因为 GPU 的可用性有限，而且市场竞争也较为激烈。

目前，超过 100 家不同的 Neocloud 提供商提供 NVIDIA GPU 的短期（六个月以下）租赁服务，从而形成价格竞争并压低租赁成本。相比之下，只有少数提供商提供类似的短期 AMD GPU 租赁服务。

租赁市场的这种稀缺性导致 AMD GPU 租赁价格人为抬高，削弱了 AMD GPU 的整体成本竞争力。因此，无论延迟要求如何，NVIDIA 在租赁市场的性价比方面始终优于 AMD。这种不平衡解释了为什么 AMD GPU 在大型超大规模计算企业之外的采用率极低，这些企业通常直接长期购买 GPU，并且可以利用 AMD 有利的硬件经济性，而不受 AMD 租赁市场定价限制的影响。

什么样的租赁价格才能使 AMD GPU 在推理计算租赁方面与 Nvidia 具有竞争力？

2025年第二季度，H200目前1个月期合同市场租赁价格约为2.5美元/小时/GPU，价格差异很大，低质量云的价格更低。MI325X的单月租赁合同不存在，而MI300X的单月租赁合同价格超过2.5美元/小时，这使得MI300X缺乏租赁竞争力。下面，我们计算了MI300X和MI325X的单月租赁价格，以便它们能够与NVIDIA H200的租赁价格相媲美。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9V4R2v8s9CUzUxgk5wUb9qZlewUozeZHfYEOTL84kulq9OVWEgQiaGtw/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

对于翻译和聊天工作负载（1k 输入，1k 输出），MI300X 的租赁价格需要达到 1.9 美元/小时才能与 H200 竞争。MI325X 的租赁价格需要低于 2.5 美元/小时（1 个月合约期），才能与 H200 竞争。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9pgB6nkdLMTE5zR5YE0wJAFiajfEd0xiaR6b1MibKd3xZDic7ClZjpGd52w/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

对于推理任务（1k 输入，4k 输出），MI300X 的 1 个月合约价格需要低于 2.1-2.4 美元/小时，才能与 H200 的性价比相媲美。对于 MI325，其价格需要介于 2.75 美元/小时/GPU 到 3 美元/小时/GPU 之间，具体取决于交互性，才能具有竞争力。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM92td2Z8x2M1moboiatI3E7CefomyG9ksauclK1dAv4zR3Y4jmicph3nXw/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

对于汇总任务（4k 输入，1k 输出），MI325X 1 个月合同的价格应为 2.75 至 3 美元/小时，而 MI300X 的价格应为 2.1 至 2.4 美元/小时。

B200 性能预览

由于目前缺乏软件支持，我们没有将 B200 纳入完整的基准测试。在撰写本文时，大多数主流服务框架尚未对 B200 GPU 提供稳定的支持。vLLM 的标准发布镜像尚不支持 B200（参考文献），SGLang 团队也尚未公布 B200 支持的明确时间表。就 AMD 而言，我们没有对 MI355X 进行基准测试，因为尚未量产。虽然工程样品已经存在，但错误尚未完全解决，因此系统尚未准备好进行测试。

虽然 TensorRT-LLM 支持 B200，但它仅针对一小部分模型进行了优化，而这一小部分模型最明显的不足之处就是缺少 DeepSeek V3 FP8。因此，我们利用 TensorRT-LLM 在特定模型和场景下对 B200 进行了基准测试，以预览 B200 的性能。下图展示了 LLaMA 在推理工作负载（1k 输入，4k 输出）下的 70B 和 405B 性能。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9KxKicwBZOY4mwMoGJaTicYBiaDmoE9anN13v7KTYibVSpjyiaPeFqUqR0CQ/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

搭载 TensorRT LLM 的 B200（标记为 B200-TRT）在 LLaMA 70B 基准测试中占据主导地位，全面提供更低的延迟和更高的吞吐量。MI325X 和 MI300X 与 B200 的竞争实力相差甚远。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9YQx8rsicTa58tobWbl9Qw96vvXf0DCWGb2BCY3Hl7RJmUKxapch0z3Q/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

对于 LLaMA 405B，B200 再次在延迟和吞吐量方面击败所有其他设置，甚至在我们测试的最高请求率下也没有达到稳定水平。

B200 在我们迄今为止运行的基准测试中表现出极高的性能。为了全面了解情况，我们将在未来几个月内发布 MI355X 和 B200 的训练和推理性能报告。

AMD 和 NVIDIA 在推理过程中的漏洞

我们在基准测试过程中遇到了多重障碍。

服务框架中大量的调优标志会导致配置组合数量激增。例如，vLLM 使用 max-num-seq、max-num-batched-tokens、num-scheduler-steps 和 max-model-len；大多数此类配置的文档都不足以说明每个标志单独如何影响性能。这使得基准测试极其耗时，并且无法保证找到合适的组合以实现最佳性能。因此，我们不得不依赖 NVIDIA 和 AMD 工程师提供的最佳配置。我们希望所有服务框架都能改进关于每个标志性能影响的文档，并最好能够自动调优它们。AMD 和 Nvidia 应该致力于让 GPU 致力于实现并公开服务于此。我们很乐意合作。

由于服务框架更新代码的速度太快，我们很难获得最新的性能结果。即使在最佳配置下，一种 GPU 类型的每次基准测试运行也需要 60 到 120 个小时，而服务框架几乎每周更新一次代码。由于 vLLM v0 到 v1 的转换、SGLang CUDA Graph 捕获失败、SGLang AMD 分段错误，我们不得不从头开始基准测试，并且当我们被要求重新配置标志时不得不多次重新启动。更糟糕的是，AMD 多次要求我们启用反馈循环之间新开发的功能，导致多次重新运行和软件版本差异。我们希望通过在未来发布实时基准测试网站来缓解这个问题。

基准测试耗时过长的另一个原因是我们无法跨机器并行进行实验。我们发现云服务提供商的机器之间存在不可忽略的吞吐量和延迟差异，这导致 AMD 和 NVIDIA 要求我们重新进行所有实验。

最后，AMD 维护单独的代码库分支和配置导致了严重的延迟。由于 AMD 维护单独的 vLLM 分支，我们不得不编写单独的基准测试设置。在配置方面，他们添加了与 AITER 相关的环境变量，导致 PYTORCH\_TUNABLE\_OP 闪退。我们已经表达了对使用环境变量启用功能的不满，希望它能像 PYTORCH\_TUNABLE\_OP 一样被移除。

AMD SGLang CI 测试缺乏覆盖率

过去 5 个月，AMD 的整体持续集成 (CI) 取得了显著提升。5 个月前，AMD 的 SGLang 推断 CI 为零，但现在有了一些。遗憾的是，其 CI 测试覆盖率远不及 NVIDIA。

三周前，Anush（AMD AI Czar）指派一名核心工程师加班加点地修复 SGLang CI。AMD 已经取得了一些进展，但遗憾的是仍有数十个单元测试缺失。如果没有适当的测试，AMD 的软件质量将持续下降，错误将不断增多，从而导致开发者体验下降，应用速度也会减慢。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9b4MibLM2YcrPatD7NX7lfYyUKPSNSlj6Rdb6keqe5qQKaSJZBQuMqdA/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis、SGLang、Github

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9XAziapDBNRw4noP6OpISXwHjKJicaJN0KCldSytIBhFYYSK180pYGmJw/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

还缺少许多与 DeepSeekv3 相关的多 GPU 单元测试，例如 DP 注意力、MoE EP 测试等。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9agWynqCSaqYlrXsL0TaZqw8icYTEu6rGjUDq61GTIpIL31fdC0dtFPg/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

使用 ROCm 会使模型比 CUDA 上的模型更“笨”

在夜间准确度方面，AMD 此前从未进行过任何准确度测试，直到三周前 SemiAnalysis 指出了其准确度问题。我们观察到，大多数模型在 AMD 上运行的准确度质量比在 NVIDIA 上运行的更差。25% 的测试模型在 AMD 上运行后未通过准确度测试。

这意味着在 ROCm 上使用相同的模型，您得到的答案会比在 NVIDIA 上得到的答案更愚蠢。

AMD 需要派遣更多 996 工程师立即修复此问题！

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM91e7LuhBDGcw6iaktzdWBIaFs0o28Y6f8hL5jCv0eWFRHOhULgg6SOGg/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis、SGLang、Github

股票回购与内部集群

2025年第一季度，AMD 约花费 7.5 亿美元回购股票，而我们估计其仅花费 1300 万美元租用集群用于内部研发。尽管 ROCm 软件质量已有显著提升，但其软件质量和开发者体验仍远不及 NVIDIA 软件质量和功能完整性。

例如，由于缺乏开发这种优化所需的内部集群级资源，分解预填充推理优化仍未进入 AMD。

我们对 AMD 内部研发预算的估算是基于这样一个事实：AMD 内部拥有约 4,000 台 MI300X，从其超大规模计算中心和 Neoclouds 租用的成本为每小时 1.5 美元。1.5 美元/小时/GPU \* 4,000 块 GPU \* 90 天/季度 \* 24 小时/天 = 每季度 1,300 万美元的研发集群支出。虽然 AMD 的研发支出有所增加，但他们是通过短期 GPU 租赁来增加的，而不是将集群长期分配给团队和项目。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9omTGURoOMkII5l2zpXDkyrxeSJRkDuBlfCcRtZD5uU2TiaOmL4PDmwQ/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

速度就是护城河，AMD 要想有机会，就必须跑得更快，押注更大。更多的内部集群资源将有助于加速内部开发和 CI 支持。

如果 AMD 自己都没测试过，而且 AMD 内部只有 4k GPU，那客户为什么要从 AMD 买大型集群呢？他们有 MI325X 的更大计划，但这些计划不是长期合同，只限短期合同。

AMD 缺乏分解预填充推理优化

尽管 AMD 在单节点推理方面胜出，但 AMD 目前缺乏对许多推理功能的支持，例如分解预填充、智能路由和 NVMe KV 缓存分层。分解服务多年来一直是行业标准，上个月 NVIDIA 开源了分布式推理框架 Dynamo，进一步普及了这项技术。分解服务使用单独的计算实例来处理请求的不同阶段，包括预填充和解码。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9fVU1eZ9F13c4SbAzQIA0A3ba0QXBjBwzYpFsRQJquSjNdZ1hDcoDvw/640?wx_fmt=png&from=appmsg)

来源：北京大学

此外，NVIDIA 已与 SGLang 合作，为 SGLang 引入了分解式服务，而 AMD 的 SGLang 分解式服务尚不存在。由于 AMD 没有分解式预填充解决方案，因此 NVIDIA 在原始性能和性价比方面均胜出。

AMD 计划为 LMSys 的 SGLang 维护团队提供一个 16 节点的 MI300X 集群，以便他们能够开始寻求合作，并将分解式预填充技术应用于 ROCm。我们相信，一个使用 NVIDIA Dynamo 分支版本的 AMD 分解式预填充原型将于 6 月 12 日在AMD 的 Advancing AI 活动上进行演示。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM98GfsFicKibMFJuWIy63z7FiaZEqdB3oXEicbyPT9L91ur0haibVkXTmUpyw/640?wx_fmt=png&from=appmsg)

来源：LMSys

AMD 和 Nvidia 之间的能力差距还延伸到 Nvidia Dynamo 的其他功能。

Dynamo 智能路由器会智能地将多 GPU 推理部署中的每个令牌路由到两个可用实例。对于预填充阶段，这意味着确保传入的令牌均匀地分配给用于预填充的不同 GPU，以避免预填充阶段任何特定专家出现瓶颈。

同样，在解码阶段，确保序列长度和请求在用于解码的 GPU 之间合理分布和平衡至关重要。一些流量较大的 Expert 也可以通过 Dynamo 提供的 GPU 规划器进行复制，以帮助保持负载平衡。

路由器还在为模型提供服务的每个副本之间进行负载平衡，这是 AMD 的 vLLM 和许多其他推理引擎不支持的。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9rZJZH2XuPbqnWE18Jb2l1yeBRPXiaiaict1enz0x2w8zks6qF7qtCmT9w/640?wx_fmt=png&from=appmsg)

资料来源：Nvidia

Dynamo 的 GPU 规划器是预填充和解码节点的自动缩放器，它会根据一天中自然的需求波动来启动额外的节点。它可以在预填充和解码节点的 MoE 模型中，在众多专家之间实现一定程度的负载平衡。GPU 规划器会启动额外的 GPU，为高负载专家提供额外的计算能力。它还可以根据需要在预填充和解码节点之间动态地重新分配节点，从而进一步最大化资源利用率。

这还支持更改用于解码和预填充的 GPU 的比例 - 这对于深度研究等情况特别有用，因为深度研究需要更多的预填充而不是解码，因为这些应用程序需要查看大量上下文，但只生成相对较少的内容。

不幸的是——这不是 AMD 生态系统目前提供的功能。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9jlvZ1Jj9G4WWibIvQiaDvjCgWOJfxZcp0sR7oo65nPDqJSg2gzoVgM9w/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

NVIDIA Dynamo 的 KVCache 卸载管理器通过将来自之前用户对话的 KVCache 保存在 NVMe 存储中而不是丢弃它，可以更高效地执行预填充。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM97wXPvlsst6NCmFhJTd5ibDw8OuDmWQwd0XdVjKZ011eVx5vRVCxcT3A/640?wx_fmt=png&from=appmsg)

资料来源：Nvidia

当用户与 LLM 进行持续的多响应对话时，LLM 需要考虑对话中先前的问题和响应，并将其作为输入标记。在简单的实现中，推理系统将丢弃最初用于生成这些先前问题和响应的 KV 缓存，这意味着必须重新计算 KV 缓存，重复相同的计算过程。

相反，借助 Dynamo 的 NVMe KVCache 卸载功能，当用户离开时，KVCache 可以卸载到 NVMe 存储系统，直到用户返回对话。当用户在对话中提出后续问题时，可以从 NVMe 存储系统中快速检索 KVCache，无需再次计算 KVCache。

这样可以释放预填充节点的容量来处理更多传入数据，或者可以减少所需的预填充部署规模。由于现在检索键值缓存所需的时间远少于计算键值缓存所需的时间，用户也将获得更佳的体验和更快的首次令牌获取速度。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLX9iahfZe96JfhsTxKAhTM9WpBSLa2yA58EKOICLfrADvKUXKkoj3HF686oQNWmKQMzNtmricbxvRQ/640?wx_fmt=png&from=appmsg)

资料来源：Nvidia

随着 RLVR 和使用工具的多智能体系统变得越来越普遍，KVCache 卸载的这些功能将变得越来越重要，这也是 AMD 需要探索的另一个重要功能。

除了 NVIDIA Dynamo，我们还看到越来越多的分布式服务库。例如，在DeepSeek 推理系统复制尝试中，SGLang 团队使用Mooncake Transfer Engine进行键值缓存传输。Mooncake Transfer Engine 是一个高性能、零拷贝的数据传输库。Mooncake Transfer Engine 最初设计为 Mooncake 服务平台的一部分，现在作为后端插件集成到 NIXL 中。最近，Red Hat AI 宣布推出 llm-d，这是一个 Kubernetes 原生的分布式推理框架，也使用 NIXL 进行键值缓存传输。NIXL 的普及意味着 NVIDIA GPU 将获得一流和最新的支持。如果 AMD 不努力支持开发者，同样的软件碎片化问题将再次发生。 

AMD 工程师将需要更多的计算资源来探索和实施上述所有推理优化。

下一步和未来探索

我们致力于持续改进我们的基准测试方法。为此，我们计划长期建立一个自动化的定期基准测试开源代码库，例如每周使用 GitHub CI 运行一次，以跟上软件更新的步伐。这将允许生成可审计的基准测试日志，供社区验证结果。我们已经获得多家行业合作伙伴的支持。

为了使我们的代理基准测试结果越来越接近实际生产工作负载，我们将进一步探索输入和输出序列长度比，并收集具有多种输入/输出长度分布的推理聊天日志多轮数据集。最后，我们将提供更多指标，包括第一个标记时间 (TTFT)、输出标记间时间 (TBOT) 等。

我们希望本文能够呼吁更好的推理基准，我们也很乐意与行业合作伙伴和服务框架开发人员合作。

semianalysis.com