---
eid: f882fccb644eab69c8a954c1614334709c1009f1
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
NVIDIA Dynamo：大规模AI推理的操作系统


1\. 什么是NVIDIA Dynamo？

NVIDIA Dynamo 是一个开源的分布式推理框架，专为优化LLM在多GPU环境中的推理性能而设计。它通过高效利用GPU资源，降低token生成成本并提高吞吐量，是NVIDIA Triton推理服务器的后继者。

2\. NVIDIA Dynamo 解决了哪些核心挑战？

*   大型AI模型分布式部署的复杂性：模型规模过大，跨多GPU或服务器的分割、同步与协调管理复杂。

*   生成式AI推理的性能瓶颈：难以实现高吞吐量和低延迟，GPU利用率和资源分配效率低。

*   KV Cache重计算成本高与内存瓶颈：KV Cache重计算开销大，GPU内存难以支持大上下文窗口。

*   GPU间数据传输效率低与推理阶段协调难度：跨内存层级数据传输效率低，分离式Prefill和Decode阶段难以高效协同。


3\. 谁是NVIDIA Dynamo的目标用户？

Dynamo 主要面向需要大规模部署LLM的企业、AI服务提供商和开发者，特别是涉及RAG、多轮对话或Agentic推理等场景，适合对成本和效率敏感的用户。

核心技术与功能

4\. NVIDIA Dynamo 的主要组成部分是什么？

*   Dynamo Planner：监控GPU容量并根据服务水平目标（SLO）优化资源分配。

*   Smart Router：基于KV Cache命中和负载情况智能路由请求。

*   Distributed KV Cache Manager：管理跨多层存储（HBM、主机内存、硬盘）的KV Cache。

*   NIXL（Inference Transfer Library）：支持高效的GPU内存共享和数据传输。


5\. Dynamo 的核心优化技术有哪些？

*   Disaggregation：将prefill和decode阶段分离到不同GPU，优化调度和硬件配置。

*   KV Cache Management：通过卸载和分层缓存降低内存成本，尤其适合长序列推理。

*   Intelligent Routing：根据KV Cache位置和节点负载智能分配请求，最大化缓存命中率。


6\. Disaggregation 如何工作？它有哪些优势？

Disaggregation 将LLM推理分为prefill（生成KV Cache）和decode（生成新token）两个阶段，分别运行在不同GPU上。

优势：

*   简化调度，提高效率。

*   支持独立优化prefill和decode的硬件配置。

*   动态调整GPU分配以匹配负载。

*   提升吞吐量（例如Llama 70B可提升2倍以上）和优化首次token时间（TTFT）。


7\. KV Cache 是什么？它在LLM推理中的作用是什么？

KV Cache 存储Transformer模型attention机制的Key（K）和Value（V）矩阵，避免重复计算先前token的KV值。它保留序列上下文，确保生成连贯性，同时显著降低计算成本。

8\. Dynamo 如何管理KV Cache 以提升效率？

*   Offloading：将不活跃的KV Cache从GPU HBM卸载到主机内存或硬盘，释放GPU资源。

*   KV Cache感知路由：将请求路由到存储相关KV Cache的节点，减少prefill计算。

*   分层缓存：跨HBM、本地存储和外部存储管理KV Cache，优化长序列推理成本。

*   Radix Tree组织：高效管理分布式KV Cache。


9\. LLM推理优化的关键维度是什么？Dynamo 如何影响这些维度？

*   模型质量：由模型规模和推理能力决定。

*   成本：与GPU资源和token生成量相关。

*   延迟：影响响应速度，关键于交互式应用。


Dynamo 通过解耦、KV Cache管理和智能路由，扩展“帕累托前沿”，在相同延迟下提高吞吐量，或在相同吞吐量下降低延迟，同时降低token成本。

10\. Dynamo 如何实现高性能？

*   解耦服务：独立优化prefill和decode阶段。

*   KV Cache优化：通过路由和卸载减少重复计算。

*   智能路由与负载均衡：最大化缓存命中并避免节点过载。

*   高效数据传输：使用NIXL优化GPU内存共享。


11\. Dynamo 在哪些场景下性能提升最显著？

*   大规模LLM部署，需处理高并发请求。

*   长序列推理（如数十万token），受益于KV Cache卸载。

*   多轮对话或重复上下文场景，利用缓存命中率。

*   示例：Llama 70B可提升2倍吞吐量，DeepSeek R1在低延迟下可提升30倍性能。


NVIDIA Dynamo

——大规模AI推理的操作系统


1\. 引言：AI推理的规模化挑战

随着LLM（LLM）规模的指数级增长，其参数量和计算复杂性已达到前所未有的水平。这些模型广泛应用于生成式AI、复杂推理任务和多模型协同工作流程。然而，模型规模的快速扩张带来了显著的部署挑战，尤其是单个GPU的内存容量难以满足需求，必须将模型分布至多个GPU或服务器以支持计算资源需求。

大规模AI推理面临以下核心挑战：

*   多节点协同复杂性：分布式推理需将模型分割并部署至多个节点，高效的跨节点通信和任务编排至关重要。

*   动态负载适应性：推理任务的流量需求波动剧烈，传统静态资源分配难以灵活应对。

*   内存与成本瓶颈：KV Cache（键值缓存，存储Transformer模型上下文信息）数据量激增，超出GPU显存容量，推高推理成本。


传统推理框架在应对这些挑战时存在显著局限性，包括GPU利用率不足、高成本的KV Cache重计算和资源分配效率低下。NVIDIA Dynamo作为一款开源推理框架，被誉为“AI工厂的操作系统”，通过高效的多GPU协调和动态资源调度，为大规模AI推理提供了创新解决方案。

2\. NVIDIA Dynamo概述

2.1 定义与定位

NVIDIA Dynamo是一款专为大规模AI推理设计的开源框架，专注于优化LLM（LLM）在多GPU环境中的高效运行。其设计目标是通过低延迟、高吞吐量和成本效益的分布式推理，应对多节点环境下的生成式AI和复杂推理任务。NVIDIA首席执行官黄仁勋将其比喻为工业革命时期的“发电机”，强调其将原始GPU计算能力转化为高价值AI输出的核心作用。

Dynamo通过平衡个体性能与系统整体吞吐量，支持推理工作负载在数千个GPU上的无缝扩展，为AI工厂提供坚实的技术支持。

2.2 继承与演进

Dynamo定位为NVIDIA Triton Inference Server的继任者，在继承Triton成功经验的基础上进一步创新。Triton自2018年推出以来，已下载超百万次，广泛应用于生产环境，通过整合TensorFlow、PyTorch等框架降低推理成本并加速模型上市时间。

相较于Triton，Dynamo采用全新模块化架构，专为多节点分布式环境中的生成式AI模型优化。由于设计理念差异，从Triton迁移至Dynamo需一定适配工作。NVIDIA将继续支持Triton（未来更名为DynamoTriton），并将Dynamo集成至NVIDIA AI Enterprise平台，作为NVIDIA NIM微服务的一部分，提供生产级支持。

2.3 核心目标

Dynamo致力于通过以下目标实现高效、经济的AI推理：

*   无缝扩展：支持推理工作负载在大型GPU集群中的高效分布，满足高吞吐量与低延迟需求。

*   动态资源调度：根据流量波动动态调整GPU资源，优化系统性能。

*   成本与性能优化：通过高效利用数百甚至数千个GPU，最大化部署性能，同时降低AI工厂运营成本。


3\. 分布式AI推理的核心挑战

3.1 多节点协同的复杂性

在多节点分布式环境中部署大型模型，需要高效的跨节点通信和任务编排。分布式推理涉及将模型分割至多个GPU或服务器，并在推理过程中协调各节点以确保低延迟和高吞吐量。通信延迟、任务同步和负载均衡的复杂性使得多节点协同成为一大挑战。

3.2 动态工作负载的适应性

推理工作负载通常具有高度动态性，例如用户请求量可能在短时间内快速波动。传统推理框架多采用静态GPU分配策略，难以灵活应对此类变化，导致资源浪费或性能瓶颈。

3.3 内存与成本管理

大规模推理需存储大量KV Cache数据，其数据量常迅速超出GPU显存容量。将KV Cache保留于GPU显存以供复用会显著增加成本，尤其在AI需求持续增长的背景下，内存容量瓶颈成为制约推理性能的关键因素。此外，推理任务生成大量token（例如复杂推理场景中每个提示生成数万个token），进一步推高计算成本。

3.4 传统框架的局限性

传统推理框架在分布式环境中面临以下瓶颈：

*   GPU利用率不足：单体式流水线将Prefill（计算密集型，生成提示词嵌入）与Decode（延迟敏感型，生成token）部署于同一GPU，导致负载不均衡，资源利用率低下。

*   高成本的KV Cache重计算：若请求路由不当，KV Cache需重复计算，增加延迟和资源浪费。

*   内存容量瓶颈：大规模推理的KV Cache数据超出GPU显存，限制上下文长度和并发能力。

*   资源分配效率低：静态分配策略难以适应动态负载，导致资源浪费或性能瓶颈。

*   过渡：NVIDIA Dynamo通过创新的架构设计和动态调度机制，系统性地应对这些挑战，为大规模AI推理提供了高效、低成本的解决方案。


4\. Dynamo的核心特性与架构

4.1 架构概述


NVIDIA Dynamo架构

NVIDIA Dynamo的模块化架构专为大规模分布式推理设计，由以下四大核心组件协同优化LLM性能：

*   分离式服务（Disaggregated Serving）

*   智能路由器（Smart Router）

*   分布式KV Cache管理器（Distributed KV Cache Manager）

*   NVIDIA推理传输库（NIXL，NVIDIA Inference Transfer Library）


每个组件可独立扩展与移植，确保架构的灵活性与高效性。

4.2 分离式服务

原理：Dynamo通过将Prefill阶段（处理输入、生成初始KV Cache）与Decode阶段（生成后续token）分离至不同GPU或节点，优化资源分配。Prefill为计算密集型，Decode对延迟敏感，分离式服务针对两者特性分别优化配置。


分离式服务将预填充（Prefill）与解码（Decode）阶段分离至不同GPU，以优化性能

优势：

*   最大化GPU吞吐量，提升资源利用率。灵活性能权衡，可根据服务水平协议（SLA）优化首token响应时间（TTFT）、token间延迟（ITL）或整体吞吐量。

*   降低推理成本，减少资源浪费。实现：分离式服务的核心在于KV Cache的高效传输。NIXL通过非阻塞传输与RDMA操作，将KV Cache从Prefill引擎直接传输至Decode引擎。全局Prefill队列基于NATS Stream实现，平衡多个Prefill引擎的负载。


4.3 智能路由器

原理：智能路由器通过跟踪分布式环境中KV Cache的位置，将推理请求路由至缓存命中率最高的worker，减少高成本的KV Cache重计算。路由决策基于请求哈希、Radix Tree存储和负载分布。

优势：

*   显著降低TTFT和平均请求延迟。

*   实现负载均衡，优化集群性能。

*   提升用户体验，特别适用于多轮对话和Agentic AI工作流。


实现：路由器通过KVIndexer组件全局跟踪KV Cache事件，结合KvMetricsAggregator聚合性能指标，基于成本函数动态选择最优worker。

4.4 分布式KV Cache管理器

原理：管理器通过多层内存层次结构（GPU显存、CPU内存、SSD、网络对象存储）存储KV Cache，动态将不常访问的数据卸载至低成本存储层，保留高频数据于GPU显存。


NVIDIA Dynamo分布式KV Cache管理器将访问频率较低的KV Cache卸载至更经济的内存层次结构

优势：

*   降低存储成本，支持PB级KV Cache存储。

*   提升系统吞吐量，支持更长上下文长度和更高并发请求。

*   适于复杂推理、代码生成和多轮对话场景。


实现：管理器采用分层缓存策略，通过全局Radix Tree注册表跟踪KV Cache位置，结合智能驱逐策略平衡缓存命中与查找延迟。数据传输由NIXL支持，异步操作确保高效。

4.5 NVIDIA推理传输库（NIXL）

原理：NIXL是一个高性能、低延迟的点对点通信库，抽象异构内存与存储层级，提供统一API，支持NVLink、InfiniBand等传输路径，满足Prefill与Decode间KV Cache快速传输需求。


NVIDIA推理传输库（NIXL）抽象了跨异构内存与存储设备的数据移动复杂性

优势：

*   加速TTFT与整体延迟。

*   支持非阻塞传输，提升吞吐量。

*   适配复杂分布式环境。


实现：NIXL通过GPU内存注册、异步传输通知及RDMA操作，实现高效KV Cache传输，已开源支持社区开发。

4.6 动态GPU调度

原理：Dynamo Planner通过实时监控GPU容量指标与SLA需求，动态调整资源分配，根据工作负载波动决定是否采用分离式服务或调整worker数量。


GPU Planner分析GPU容量指标，优化决策以服务传入请求或分配GPU工作单元

优势：

*   优化资源利用，避免GPU过度或不足配置。

*   灵活应对动态负载，自动扩展Prefill worker。

*   简化管理，提供Kubernetes预构建工具。

*   实现：Planner结合TTFT、ITL等指标，动态决策资源分配，支持零停机调整，确保服务连续性。


5\. 性能优势与经济价值

5.1 性能优化成果

Dynamo通过创新架构显著提升LLM推理性能：

*   分离式服务：在NVIDIA Hopper平台运行Llama 70B模型时，吞吐量提升超2倍；在GB200 NVL72平台运行DeepSeekR1 671B模型时，请求服务量提升高达30倍（注：此为预测值，尚未广泛验证）。

*   KV Cache感知路由：在10万次真实请求测试中，TTFT提升3倍，平均请求延迟降低2倍。

*   KV Cache卸载：在多轮对话场景中，TTFT提升40%，支持更长上下文处理。

*   动态调度：在H100平台，Llama 70B模型在固定延迟下实现2.3倍吞吐量提升；在B200平台提升2.6倍。

*   异步传输：NIXL通过智能批处理降低推理响应时间。


5.2 经济效益

Dynamo通过以下方式降低推理成本：

*   性能翻倍：在相同GPU数量下，Llama模型的服务性能与收益翻倍。

*   降低每token成本：通过减少KV Cache重计算和优化存储，显著降低计算开销。

*   高效调度：动态资源分配减少资源浪费。


5.3 环境与投资回报

*   环境友好：高效资源利用降低每token能耗，减少AI推理的环境影响。

*   最大化收益：通过提升吞吐量与响应能力，Dynamo使AI服务商能够处理更多用户请求，优化投资回报。


6\. 典型应用场景

6.1 服务推理模型（高token生成需求）

推理模型因高token生成量（约为标准LLM的20倍）和计算需求（150倍）而具挑战性。Dynamo通过分布式KV Cache管理和GPU Planner优化资源分配，在DeepSeekR1 671B模型上实现请求量提升30倍，显著降低成本。

6.2 可扩展的AI Agent应用

AI Agent需多模型实时协同，Dynamo通过智能调度和低延迟通信简化部署。例如，Cohere利用Dynamo为其Command系列模型提供Agentic AI能力，优化复杂调度与上下文传输。

6.3 代码生成

代码生成因处理庞大代码库而具有长输入序列特点。Dynamo通过分布式KV Cache管理器存储高频代码片段，结合冷存储支持，降低GPU显存压力，提升经济性。

6.4 多轮对话

多轮对话需持续累积上下文，计算KV Cache成本高昂。Dynamo通过智能路由和上下文保留，显著减少重计算，提升用户体验和系统效率。

6.5 动态与批处理工作负载

Dynamo通过动态调度和资源平衡，适应夜间批量任务与白天聊天机器人流量的差异，支持零停机调整和灵活扩展。

7\. 生态系统与集成

7.1 支持的后端

Dynamo采用推理引擎无关设计，支持以下主流LLM框架：

*   NVIDIA TensorRTLLM：高性能LLM推理引擎。

*   vLLM：高效LLM服务框架。

*   SGLang：快速推理的轻量级框架。

*   PyTorch：广泛应用的机器学习库。

*   多后端兼容性降低开发者迁移成本，加速模型集成。


7.2 NVIDIA生态集成

*   Dynamo是NVIDIA全栈AI平台的关键组成部分：

*   NVIDIA NIM微服务：Dynamo集成至NIM，提供生产就绪的部署路径。

*   NVIDIA AI Enterprise：为企业用户提供全面AI推理解决方案。

*   Triton继任者：Dynamo继承Triton经验，未来Triton将更名为DynamoTriton。


7.3 行业合作伙伴

*   Dynamo获得AWS、Cohere、Perplexity AI等合作伙伴的支持。例如：

*   Cohere：利用Dynamo为其Command模型提供Agentic AI能力，优化多GPU调度。

*   Perplexity AI：通过Dynamo增强分布式服务能力，提升推理效率。

*   Together AI：将Dynamo与其推理引擎集成，优化资源利用率。


\----------

参考资料：Elmeleegy, A., Kim, H., Zier, D., Kranen, K., Shah, N., Olson, R., & Kahalon, O. (2025, March 18). Introducing NVIDIA Dynamo, a low-latency distributed inference framework for scaling reasoning AI models. NVIDIA Developer Blog. https://developer.nvidia.com/blog/introducing-nvidia-dynamo-a-low-latency-distributed-inference-framework-for-scaling-reasoning-ai-models/


\---【本文完】\---

近期受欢迎的文章：

1.  [深度剖析：数据中心与服务器支出趋势及市场洞察](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503502&idx=1&sn=05e447f203e06539a19a0f7fe425d851&scene=21#wechat_redirect)

2.  [UCIe与下一代AI芯片互连技术](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502909&idx=1&sn=efc158429a0eab2881f944ac5409714c&scene=21#wechat_redirect)

3.  [Ayar Labs推出8 Tbps UCIe光互连芯片助力AI Scale-Up架构](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503313&idx=2&sn=02cd30853a2c187556dfe2483c6bc908&scene=21#wechat_redirect)

4.  [OpenAI研究科学家：从Transformer的历史塑造AI的未来（演讲）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503235&idx=1&sn=ee4bf45ffe773dc3ea468cb2ad1d4670&scene=21#wechat_redirect)

5.  [从第一性原理出发理解深度学习（演讲）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503465&idx=1&sn=10a27988b7c8ec1528f3ebaea68870d4&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
