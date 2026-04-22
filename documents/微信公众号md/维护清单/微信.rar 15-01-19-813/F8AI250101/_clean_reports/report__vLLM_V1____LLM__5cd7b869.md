# 删除报告：推理请求的生命周期（vLLM_V1）_如何高效地大规模提供_LLM.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/推理请求的生命周期（vLLM_V1）_如何高效地大规模提供_LLM.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__vLLM_V1____LLM__5cd7b869.md

## 统计
- 原始行数: 87
- 正则后行数: 79
- 最终行数: 79
- 正则删除行数(估算): 17
- LLM二次删除行数: 0
- 最终删除行数(估算): 17
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLfPSbFZRtR6ce0RlTKicgoMzkyEAcROXmaKQ50b7PNYR19BzgxzEThv0zibLTLiaxaiaib1Okzt1ibRP3Q/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- _vLLM是一个开源推理引擎，服务于大型语言模型。我们跨 GPU 部署多个_vLLM  
- 实例，并将 Llama 4 等开放权重模型加载到其中。然后，我们在 vLLM 实例之间进行流量负载均衡、运行健康检查并进行升级。我们的客户通过向我们的 API 端点发送指令来使用我们的托管服务。此端点还确定了为其指令提供服务的 vLLM 实例。vLLM 处于人工智能和系统编程的交叉点，因此我们认为深入研究其细节可能会引起一些读者的兴趣。在这篇博文中，我们描述了推理请求如何通过 vLLM 与 OpenAI 兼容的 API 服务器和核心引擎进行传输。我们还提供了关键代码指针。 我们假设读者已经熟悉Transformer 架构和大型语言模型。如果您不熟悉，我们强烈推荐OpenAI 联合创始人 Andrej Karpathy 的这段视频。我们将重点介绍 vLLM 的全新 V1 架构及其如何实现卓越的文本生成性能。如果您需要 V0 行为或多模态推理，请参阅其他 vLLM 文档。  
- ![空燃比计算](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLfPSbFZRtR6ce0RlTKicgoMcYhZOHA2zqkmvoYiaiaWfiaZyzYibcP3iaMANIC5UI4b3bkrq7ibBs93IlhA/640?wx_fmt=jpeg&from=appmsg)
- 当 HTTP 请求到达 vLLM 服务器时（例如，向 /v1/chat/completions 发送 POST 请求），旅程就开始了。OpenAI兼容的 API 服务器负责处理 HTTP 通信和身份验证（如果已配置，则通过 API 密钥进行）。此服务器通常通过运行vllm/entrypoints/cli/serve.py定义的vllm serve命令来启动。 验证后，服务器将调用 AsyncLLM 引擎来处理请求。在代码中，这是通过调用 AsyncLLM 引擎方法generate()来完成的。该方法将获得提示符和一个新生成的 request\_id 来跟踪此请求。调用 generate() 时，AsyncLLM 将使用模型的标记器（通常来自 Hugging Face）执行标记化，将文本转换为标记 ID。一些多模态输入处理也会在此阶段进行，但为了简单起见，我们将在此重点介绍文本提示符。然后，它使用异步 IPC 调用通过AsyncMPClient将请求发送到 EngineCore 。 然后， EngineCore 的后台循环从 IPC 通道获取请求，并将其放入内部输入队列进行调度。 需要注意的是，AsyncLLM 和 EngineCore 在不同的进程中运行。这绕过了 Python 的全局解释器锁 (GIL)。它允许 CPU 密集型任务（例如标记化和 HTTP 通信）与 GPU 密集型任务（模型执行）同时运行。这最大限度地提高了整体吞吐量。  
- 调度器模块是 vLLM 实现高吞吐量的核心。它跟踪所有请求并协调它们的进度。调度器维护一个等待队列，用于存放已准备好处理的请求（新请求或已恢复的请求），以及一个运行列表，用于存放当前处于活动状态的请求。在引擎的每次迭代（周期）中，它首先检查内部输入队列，并将新请求添加到调度器的等待队列中。然后，它选择一组要推进的请求，首先查看运行列表中的请求，然后再查看等待队列中的请求。vLLM  
- 使用连续批处理算法。这有助于通过将全部工作负载保持在固定的令牌预算（即max\_num\_batched\_tokens ）内来最大化 GPU 利用率。它还确保请求顺序的公平性，并将批处理限制为模型的一次前向传递。  
- ![空燃比计算](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLfPSbFZRtR6ce0RlTKicgoMDpHCzhgt92MtoKuUH7FB4m87TUnmPoSBTufEEJG7Pkia2rJicOccymkQ/640?wx_fmt=png&from=appmsg)
- 假设我们有三个请求，分别有 3、5 和 12 个提示令牌，令牌预算为 10。在传统服务器中，这些请求可能按顺序处理，也可能以固定大小的批次处理。然而，在 vLLM 中，调度程序可以在一次迭代（步骤 0）中决定在一次前向传递中从 R1 提供 3 个提示令牌，从 R2 提供 5 个提示令牌，从 R3 提供 2 个提示令牌。请注意，由于令牌预算为 10，它只从 R3 中选择两个提示令牌。在下一次迭代（步骤 1）中，它可以继续使用来自 R3 的剩余 8 个提示令牌。同时，它将开始为 R1 和 R2 各生成 1 个令牌。他们已经完成填充提示令牌，现在处于解码阶段。  
- 请注意，在预填充阶段，来自请求的所有提示令牌都可以在一个批次中处理。这是可能的，因为根据紧接在它们之前的令牌计算出的查询（Q）张量可用于每个提示令牌位置。然而，在解码阶段，必须迭代解码紧接在前的令牌，因此每个请求一次只能处理一个令牌。调度程序确保所有请求在进入解码阶段之前完成预填充阶段。  
- 一旦调度程序确定了要推进的请求，它就会通过基于射线的ModelExecutor调用ModelRunners 。这将执行模型的前向传递，处理提示标记或生成新标记。 来自选定请求的所有标记被组合成一个大张量（也称为批次），并通过 Transformer 的权重矩阵逐层处理。在每一层，计算每个注意力头的三个注意力张量：键 (K)、值 (V) 和查询 (Q)。然后，根据这些张量计算该层的最终注意力输出张量。K 和 V 张量被存储以备将来使用，输出张量成为下一层的输入。这就是 GPU 发挥作用的地方，因为它们擅长大型矩阵计算。每个张量都包含来自所有批次请求的数据。这使得这些请求的每个矩阵运算都可以在 GPU 上使用 SIMD(T)（单指令、多数据和多线程）在所有 CUDA 核心上并行处理。 对于解码阶段的请求，来自最终 Transformer 层的输出张量生成 logits，它表示下一个 token 的预测概率。然后，vLLM应用采样或解码策略。对于每个序列，它会查看 logits 并选择顶部 token（贪婪或确定性）或根据提供的参数（例如温度）进行采样。此过程为每个批处理请求生成下一个 token。这些 token 被放入内部输出队列中，后台循环在那里拾取它们并通过 IPC 将它们发送回 AsyncLLM 进行输出处理。此时间线图显示了我们所服务的DeepSeek R1 Distilled Qwen 32B 模型 的前向传递的一部分。  
- ![空燃比计算](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLfPSbFZRtR6ce0RlTKicgoM4dcaFUaic708XMalRKib4nKBkYx3pIk7UVWqHnhql25ol7eUoWPN4Kcg/640?wx_fmt=png&from=appmsg)
- AsyncLLM 从 IPC 通道获取新的令牌。然后，它会对这些令牌进行处理，将其解令牌化并放入内部输出队列。原始调用者，即 AsyncLLM 的 generate() 函数，会拾取这些令牌并将其传回API 服务器。  
- 在这篇博文中，我们完整地介绍了 vLLM 推理请求的整个生命周期。整个过程始于 API 服务器将请求传递给 AsyncLLM，后者对请求进行标记化并将其发送到 EngineCore。在 EngineCore，调度器会批量处理请求。执行器与 ModelRunner 协作，在 GPU 上通过注意力层进行前向传递。然后，标记被流式传输回客户端。每个组件在这个生命周期中都扮演着独特的角色，它们共同使 vLLM 实现了最先进的服务性能。  
- *   https://github.com/vllm-project/vllm  

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLfPSbFZRtR6ce0RlTKicgoMzkyEAcROXmaKQ50b7PNYR19BzgxzEThv0zibLTLiaxaiaib1Okzt1ibRP3Q/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- _vLLM是一个开源推理引擎，服务于大型语言模型。我们跨 GPU 部署多个_vLLM  
- 实例，并将 Llama 4 等开放权重模型加载到其中。然后，我们在 vLLM 实例之间进行流量负载均衡、运行健康检查并进行升级。我们的客户通过向我们的 API 端点发送指令来使用我们的托管服务。此端点还确定了为其指令提供服务的 vLLM 实例。vLLM 处于人工智能和系统编程的交叉点，因此我们认为深入研究其细节可能会引起一些读者的兴趣。在这篇博文中，我们描述了推理请求如何通过 vLLM 与 OpenAI 兼容的 API 服务器和核心引擎进行传输。我们还提供了关键代码指针。 我们假设读者已经熟悉Transformer 架构和大型语言模型。如果您不熟悉，我们强烈推荐OpenAI 联合创始人 Andrej Karpathy 的这段视频。我们将重点介绍 vLLM 的全新 V1 架构及其如何实现卓越的文本生成性能。如果您需要 V0 行为或多模态推理，请参阅其他 vLLM 文档。  
- ![空燃比计算](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLfPSbFZRtR6ce0RlTKicgoMcYhZOHA2zqkmvoYiaiaWfiaZyzYibcP3iaMANIC5UI4b3bkrq7ibBs93IlhA/640?wx_fmt=jpeg&from=appmsg)
- 当 HTTP 请求到达 vLLM 服务器时（例如，向 /v1/chat/completions 发送 POST 请求），旅程就开始了。OpenAI兼容的 API 服务器负责处理 HTTP 通信和身份验证（如果已配置，则通过 API 密钥进行）。此服务器通常通过运行vllm/entrypoints/cli/serve.py定义的vllm serve命令来启动。 验证后，服务器将调用 AsyncLLM 引擎来处理请求。在代码中，这是通过调用 AsyncLLM 引擎方法generate()来完成的。该方法将获得提示符和一个新生成的 request\_id 来跟踪此请求。调用 generate() 时，AsyncLLM 将使用模型的标记器（通常来自 Hugging Face）执行标记化，将文本转换为标记 ID。一些多模态输入处理也会在此阶段进行，但为了简单起见，我们将在此重点介绍文本提示符。然后，它使用异步 IPC 调用通过AsyncMPClient将请求发送到 EngineCore 。 然后， EngineCore 的后台循环从 IPC 通道获取请求，并将其放入内部输入队列进行调度。 需要注意的是，AsyncLLM 和 EngineCore 在不同的进程中运行。这绕过了 Python 的全局解释器锁 (GIL)。它允许 CPU 密集型任务（例如标记化和 HTTP 通信）与 GPU 密集型任务（模型执行）同时运行。这最大限度地提高了整体吞吐量。  
- 调度器模块是 vLLM 实现高吞吐量的核心。它跟踪所有请求并协调它们的进度。调度器维护一个等待队列，用于存放已准备好处理的请求（新请求或已恢复的请求），以及一个运行列表，用于存放当前处于活动状态的请求。在引擎的每次迭代（周期）中，它首先检查内部输入队列，并将新请求添加到调度器的等待队列中。然后，它选择一组要推进的请求，首先查看运行列表中的请求，然后再查看等待队列中的请求。vLLM  
- 使用连续批处理算法。这有助于通过将全部工作负载保持在固定的令牌预算（即max\_num\_batched\_tokens ）内来最大化 GPU 利用率。它还确保请求顺序的公平性，并将批处理限制为模型的一次前向传递。  
- ![空燃比计算](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLfPSbFZRtR6ce0RlTKicgoMDpHCzhgt92MtoKuUH7FB4m87TUnmPoSBTufEEJG7Pkia2rJicOccymkQ/640?wx_fmt=png&from=appmsg)
- 假设我们有三个请求，分别有 3、5 和 12 个提示令牌，令牌预算为 10。在传统服务器中，这些请求可能按顺序处理，也可能以固定大小的批次处理。然而，在 vLLM 中，调度程序可以在一次迭代（步骤 0）中决定在一次前向传递中从 R1 提供 3 个提示令牌，从 R2 提供 5 个提示令牌，从 R3 提供 2 个提示令牌。请注意，由于令牌预算为 10，它只从 R3 中选择两个提示令牌。在下一次迭代（步骤 1）中，它可以继续使用来自 R3 的剩余 8 个提示令牌。同时，它将开始为 R1 和 R2 各生成 1 个令牌。他们已经完成填充提示令牌，现在处于解码阶段。  
- 请注意，在预填充阶段，来自请求的所有提示令牌都可以在一个批次中处理。这是可能的，因为根据紧接在它们之前的令牌计算出的查询（Q）张量可用于每个提示令牌位置。然而，在解码阶段，必须迭代解码紧接在前的令牌，因此每个请求一次只能处理一个令牌。调度程序确保所有请求在进入解码阶段之前完成预填充阶段。  
- 一旦调度程序确定了要推进的请求，它就会通过基于射线的ModelExecutor调用ModelRunners 。这将执行模型的前向传递，处理提示标记或生成新标记。 来自选定请求的所有标记被组合成一个大张量（也称为批次），并通过 Transformer 的权重矩阵逐层处理。在每一层，计算每个注意力头的三个注意力张量：键 (K)、值 (V) 和查询 (Q)。然后，根据这些张量计算该层的最终注意力输出张量。K 和 V 张量被存储以备将来使用，输出张量成为下一层的输入。这就是 GPU 发挥作用的地方，因为它们擅长大型矩阵计算。每个张量都包含来自所有批次请求的数据。这使得这些请求的每个矩阵运算都可以在 GPU 上使用 SIMD(T)（单指令、多数据和多线程）在所有 CUDA 核心上并行处理。 对于解码阶段的请求，来自最终 Transformer 层的输出张量生成 logits，它表示下一个 token 的预测概率。然后，vLLM应用采样或解码策略。对于每个序列，它会查看 logits 并选择顶部 token（贪婪或确定性）或根据提供的参数（例如温度）进行采样。此过程为每个批处理请求生成下一个 token。这些 token 被放入内部输出队列中，后台循环在那里拾取它们并通过 IPC 将它们发送回 AsyncLLM 进行输出处理。此时间线图显示了我们所服务的DeepSeek R1 Distilled Qwen 32B 模型 的前向传递的一部分。  
- ![空燃比计算](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLfPSbFZRtR6ce0RlTKicgoM4dcaFUaic708XMalRKib4nKBkYx3pIk7UVWqHnhql25ol7eUoWPN4Kcg/640?wx_fmt=png&from=appmsg)
- AsyncLLM 从 IPC 通道获取新的令牌。然后，它会对这些令牌进行处理，将其解令牌化并放入内部输出队列。原始调用者，即 AsyncLLM 的 generate() 函数，会拾取这些令牌并将其传回API 服务器。  
- 在这篇博文中，我们完整地介绍了 vLLM 推理请求的整个生命周期。整个过程始于 API 服务器将请求传递给 AsyncLLM，后者对请求进行标记化并将其发送到 EngineCore。在 EngineCore，调度器会批量处理请求。执行器与 ModelRunner 协作，在 GPU 上通过注意力层进行前向传递。然后，标记被流式传输回客户端。每个组件在这个生命周期中都扮演着独特的角色，它们共同使 vLLM 实现了最先进的服务性能。  
- *   https://github.com/vllm-project/vllm  
