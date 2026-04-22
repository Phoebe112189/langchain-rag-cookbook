---
eid: f6a93a977545
is_stale: false
matched_chains:
- core:CUDA
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:09'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLfPSbFZRtR6ce0RlTKicgoMzkyEAcROXmaKQ50b7PNYR19BzgxzEThv0zibLTLiaxaiaib1Okzt1ibRP3Q/0?wx_fmt=jpeg)

推理请求的生命周期（vLLM V1）：如何高效地大规模提供 LLM
=================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

_vLLM是一个开源推理引擎，服务于大型语言模型。我们跨 GPU 部署多个_vLLM  
实例，并将 Llama 4 等开放权重模型加载到其中。然后，我们在 vLLM 实例之间进行流量负载均衡、运行健康检查并进行升级。我们的客户通过向我们的 API 端点发送指令来使用我们的托管服务。此端点还确定了为其指令提供服务的 vLLM 实例。vLLM 处于人工智能和系统编程的交叉点，因此我们认为深入研究其细节可能会引起一些读者的兴趣。在这篇博文中，我们描述了推理请求如何通过 vLLM 与 OpenAI 兼容的 API 服务器和核心引擎进行传输。我们还提供了关键代码指针。 我们假设读者已经熟悉Transformer 架构和大型语言模型。如果您不熟悉，我们强烈推荐OpenAI 联合创始人 Andrej Karpathy 的这段视频。我们将重点介绍 vLLM 的全新 V1 架构及其如何实现卓越的文本生成性能。如果您需要 V0 行为或多模态推理，请参阅其他 vLLM 文档。  

### 术语

我们在本博客中使用以下术语。这些术语也与 vLLM 的代码库和文档中使用的术语一致：

*   请求：来自客户端的传入聊天完成消息，采用OpenAI 兼容格式。
*   序列：与请求关联的提示令牌和响应令牌的组合流。除特殊情况外，单个请求通常对应一个序列。在代码库和本博文中，“序列”有时与“请求”互换使用。
*   批处理：将多个请求分组到模型的单个前向传递中，以最大限度地利用 GPU 的过程。
*   预填充：模型处理新请求的提示标记的阶段。它计算 Transformer 注意力机制，并将每个标记和每个层的注意力机制的键 (K) 值 (V) 张量存储到 KV 缓存块中。
*   解码：在此阶段，模型会针对正在进行的请求重复生成下一个输出标记或中间层的输出张量。它会重用所有先前标记的存储的键值缓存，并根据最新的标记计算查询 (Q) 张量。
*   KV 缓存：用于存储请求中每个 token 的 Transformer Attention 键和值的 GPU 内存区域。它在 vLLM 中的所有请求和设备上进行全局管理。
*   键值块：键值缓存中固定大小的内存单元，用于保存固定数量令牌的键和值。键值缓存被分割成多个块，以最大限度地减少内存读写操作。

### 高级架构

在深入了解请求流之前，让我们先来看看 vLLM V1 服务架构的主要组件：

![空燃比计算](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLfPSbFZRtR6ce0RlTKicgoMcYhZOHA2zqkmvoYiaiaWfiaZyzYibcP3iaMANIC5UI4b3bkrq7ibBs93IlhA/640?wx_fmt=jpeg&from=appmsg)

*   AsyncLLM：核心引擎的异步包装器。兼容 OpenAI 的服务器使用 AsyncLLM 异步向 EngineCore 提交请求并从其获取输出。它通过AsyncMPClient使用异步进程间通信 (IPC) 与 EngineCore 通信。它还处理标记化和去标记化。
*   EngineCore：执行推理的核心引擎。它负责调度，即对请求进行批处理和分配令牌。它还执行模型，处理提示令牌或生成新的令牌。它是 vLLM 的核心，大多数逻辑都驻留在此。核心中有一个繁忙循环，它从内部输入队列中提取数据并运行引擎步骤。引擎步骤包括模型一次前向传递的调度和执行。结果首先被推送到内部输出队列，然后被推送回 AsyncLLM 和 API 服务器。另外两个后台线程通过 IPC 管理两个内部输入/输出队列和 AsyncLLM 之间的异步数据传输。
*   调度程序：引擎内负责处理多个请求批处理的组件。调度程序维护请求队列，并在每个步骤中决定每个请求需要处理多少个令牌。
*   ModelExecutor：一个组件，用于协调跨一个或多个 GPU 工作进程的模型加载和执行。在内部，它使用射线分布式计算库，并为每个 GPU 设备启动一个工作进程。
*   ModelRunner：每个 GPU 工作器都有一个 ModelRunner，用于加载模型并执行前向传递。ModelRunner 从调度器批量接收请求。它同时在所有 CUDA 核心上通过模型处理这些请求。它负责组装输入张量，并可以使用 CUDA 图形捕获等优化功能进行重复执行。
*   KVCacheManager：vLLM 的 GPU 内存管理模块，负责管理所有请求的 GPU 上 Transformer KV 张量的空间。它将 GPU 内存视为一个分页系统。KV 缓存存储在固定大小的块或页面中。这允许高效的动态分配，并避免需要大量连续的内存预留。调度程序使用 KVCacheManager分配这些块，并将块 ID 附加到每个请求。然后，ModelRunner在准备执行上下文时使用这些 ID。

### 接收请求 – API 服务器和异步 IPC

当 HTTP 请求到达 vLLM 服务器时（例如，向 /v1/chat/completions 发送 POST 请求），旅程就开始了。OpenAI兼容的 API 服务器负责处理 HTTP 通信和身份验证（如果已配置，则通过 API 密钥进行）。此服务器通常通过运行vllm/entrypoints/cli/serve.py定义的vllm serve命令来启动。 验证后，服务器将调用 AsyncLLM 引擎来处理请求。在代码中，这是通过调用 AsyncLLM 引擎方法generate()来完成的。该方法将获得提示符和一个新生成的 request\_id 来跟踪此请求。调用 generate() 时，AsyncLLM 将使用模型的标记器（通常来自 Hugging Face）执行标记化，将文本转换为标记 ID。一些多模态输入处理也会在此阶段进行，但为了简单起见，我们将在此重点介绍文本提示符。然后，它使用异步 IPC 调用通过AsyncMPClient将请求发送到 EngineCore 。 然后， EngineCore 的后台循环从 IPC 通道获取请求，并将其放入内部输入队列进行调度。 需要注意的是，AsyncLLM 和 EngineCore 在不同的进程中运行。这绕过了 Python 的全局解释器锁 (GIL)。它允许 CPU 密集型任务（例如标记化和 HTTP 通信）与 GPU 密集型任务（模型执行）同时运行。这最大限度地提高了整体吞吐量。  

### 调度和连续批处理

调度器模块是 vLLM 实现高吞吐量的核心。它跟踪所有请求并协调它们的进度。调度器维护一个等待队列，用于存放已准备好处理的请求（新请求或已恢复的请求），以及一个运行列表，用于存放当前处于活动状态的请求。在引擎的每次迭代（周期）中，它首先检查内部输入队列，并将新请求添加到调度器的等待队列中。然后，它选择一组要推进的请求，首先查看运行列表中的请求，然后再查看等待队列中的请求。vLLM  
  
使用连续批处理算法。这有助于通过将全部工作负载保持在固定的令牌预算（即max\_num\_batched\_tokens ）内来最大化 GPU 利用率。它还确保请求顺序的公平性，并将批处理限制为模型的一次前向传递。  
  
以下是一个连续批处理示例：

![空燃比计算](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLfPSbFZRtR6ce0RlTKicgoMDpHCzhgt92MtoKuUH7FB4m87TUnmPoSBTufEEJG7Pkia2rJicOccymkQ/640?wx_fmt=png&from=appmsg)

假设我们有三个请求，分别有 3、5 和 12 个提示令牌，令牌预算为 10。在传统服务器中，这些请求可能按顺序处理，也可能以固定大小的批次处理。然而，在 vLLM 中，调度程序可以在一次迭代（步骤 0）中决定在一次前向传递中从 R1 提供 3 个提示令牌，从 R2 提供 5 个提示令牌，从 R3 提供 2 个提示令牌。请注意，由于令牌预算为 10，它只从 R3 中选择两个提示令牌。在下一次迭代（步骤 1）中，它可以继续使用来自 R3 的剩余 8 个提示令牌。同时，它将开始为 R1 和 R2 各生成 1 个令牌。他们已经完成填充提示令牌，现在处于解码阶段。  
  
请注意，在预填充阶段，来自请求的所有提示令牌都可以在一个批次中处理。这是可能的，因为根据紧接在它们之前的令牌计算出的查询（Q）张量可用于每个提示令牌位置。然而，在解码阶段，必须迭代解码紧接在前的令牌，因此每个请求一次只能处理一个令牌。调度程序确保所有请求在进入解码阶段之前完成预填充阶段。  
  
在调度阶段，还会确定 KV 缓存块。KV 缓存管理器将令牌分组为固定大小的块，并为每个令牌块分配一个新的 KV 块或检索一个现有的 KV 块。请注意，实际的 GPU 内存分配发生在 vLLM 初始化期间。KV 缓存管理器确定每个请求的 KV 缓存的块 ID，并将这些 ID 附加到请求，以便 ModelRunners 稍后可以在执行模型时使用它们。

### 模型执行——GPU 上的前向传递

一旦调度程序确定了要推进的请求，它就会通过基于射线的ModelExecutor调用ModelRunners 。这将执行模型的前向传递，处理提示标记或生成新标记。 来自选定请求的所有标记被组合成一个大张量（也称为批次），并通过 Transformer 的权重矩阵逐层处理。在每一层，计算每个注意力头的三个注意力张量：键 (K)、值 (V) 和查询 (Q)。然后，根据这些张量计算该层的最终注意力输出张量。K 和 V 张量被存储以备将来使用，输出张量成为下一层的输入。这就是 GPU 发挥作用的地方，因为它们擅长大型矩阵计算。每个张量都包含来自所有批次请求的数据。这使得这些请求的每个矩阵运算都可以在 GPU 上使用 SIMD(T)（单指令、多数据和多线程）在所有 CUDA 核心上并行处理。 对于解码阶段的请求，来自最终 Transformer 层的输出张量生成 logits，它表示下一个 token 的预测概率。然后，vLLM应用采样或解码策略。对于每个序列，它会查看 logits 并选择顶部 token（贪婪或确定性）或根据提供的参数（例如温度）进行采样。此过程为每个批处理请求生成下一个 token。这些 token 被放入内部输出队列中，后台循环在那里拾取它们并通过 IPC 将它们发送回 AsyncLLM 进行输出处理。此时间线图显示了我们所服务的DeepSeek R1 Distilled Qwen 32B 模型 的前向传递的一部分。  

![空燃比计算](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLfPSbFZRtR6ce0RlTKicgoM4dcaFUaic708XMalRKib4nKBkYx3pIk7UVWqHnhql25ol7eUoWPN4Kcg/640?wx_fmt=png&from=appmsg)

在 EngineCore 的繁忙循环中，模型的 forward 方法运行。该方法调用每个 Transformer 层的 forward 方法。然后，每个层的 forward 方法调用 FlashAttention 模块。FlashAttention 是一个高度优化的函数，用于计算 Transformer 注意力机制。它使用FlashAttention-3算法。该模型总共包含64 个 Transformer 层，此时间线图底部显示了其中 3 个。模型运行器在每个引擎步骤中重复对所有 64 个 Transformer 层的前向传递。

### 输出处理——流令牌返回

AsyncLLM 从 IPC 通道获取新的令牌。然后，它会对这些令牌进行处理，将其解令牌化并放入内部输出队列。原始调用者，即 AsyncLLM 的 generate() 函数，会拾取这些令牌并将其传回API 服务器。  
  
在非流式模式下，API 处理程序会在内部累积令牌，直到请求完成，然后返回最终输出。在流式模式下，处理程序会立即将每个部分输出以类似data: {...} 的块形式发送到客户端。

### 结论

在这篇博文中，我们完整地介绍了 vLLM 推理请求的整个生命周期。整个过程始于 API 服务器将请求传递给 AsyncLLM，后者对请求进行标记化并将其发送到 EngineCore。在 EngineCore，调度器会批量处理请求。执行器与 ModelRunner 协作，在 GPU 上通过注意力层进行前向传递。然后，标记被流式传输回客户端。每个组件在这个生命周期中都扮演着独特的角色，它们共同使 vLLM 实现了最先进的服务性能。  
  
对于希望部署 LLM 的 AI 工程师，我们希望了解这个生命周期有助于他们调整和定制 vLLM。对于其他人，我们希望通过这种分解能够深入了解 vLLM 的内部工作原理。通过这样做，我们旨在揭开如何高效、大规模地服务大型语言模型的神秘面纱。

  

ubicloud.com

  

### 参考

*   https://github.com/vllm-project/vllm  
    
*   https://blog.vllm.ai/2025/01/27/v1-alpha-release.html