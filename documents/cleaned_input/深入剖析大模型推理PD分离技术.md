---
eid: 83b0136d54f707874597a361cfa2cecddc882eb4
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
深入剖析大模型推理PD分离技术
===============


提醒：更新下载，已领请忽略！

《服务器基础知识全解终极版（第二版)》、SSD闪存技术基础知识全解（含PPT和PDF）近期完成更新，请购买过“[服务器基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650754944&idx=1&sn=43255a8f03334140df2c2c5f1d819fb8&scene=21#wechat_redirect)”和“架构师技术全店资料打包汇总(全)（46份）”的读者，请在微店留言获免费取更新。由于打包资料持续增加，考虑已买读者权益价格也**即将**会随之上涨，**因此，买的早就是优势。**

本次主要更新内容：

*   1、CPU更新（Intel/AMD架构演进，国产CPU架构）

*   2、GPU更新（英伟达GPU架构，从Fermi到Hopper，Rubin Ultra）

*   3、内存技术、操作系统、存储技术等更新

*   4、已知问题修正

*   5、更新内容40+页PPT


一、背景

随着大型语言模型（LLM）在搜索、内容生成、AI助手等领域的广泛应用 ，对模型推理服务的并发能力、响应延迟和资源利用效率提出了前所未有的高要求。与模型训练相比，推理是一个持续进行、资源消耗巨大的任务。尤其在实际业务中，推理服务需要同时支持大量用户请求，保证实时性和稳定性。在传统架构中，LLM的输入处理（Prefill）和输出生成（Decode）阶段往往混合部署在同一批GPU上。这种“统一架构”虽然实现简单，但很快暴露出严重的性能瓶颈和资源调度困境。

Prefill阶段负责并行处理输入提示中的所有词元，生成第一个输出词元，并计算初始的键值缓存（Key-Value Cache, KV Cache）。其主要特征是计算密集型，通常受限于计算资源，尤其是在处理较长提示时。在此阶段，模型对输入序列中的每个词元进行并行计算，通常涉及大规模的矩阵 - 矩阵运算，能够充分利用GPU的并行计算能力，甚至使其达到饱和状态。

Decode阶段以自回归的方式逐个生成后续的输出词元。在Decode的每一步中，模型仅处理最新生成的那个词元，并结合先前存储在KV Cache中的上下文信息来预测下一个词元。与Prefill阶段不同，Decode阶段每个词元的计算量相对较小，但其主要瓶颈在于内存带宽。这是因为每个解码步骤都需要频繁访问和读取不断增长的KV Cache，涉及的操作主要是矩阵 - 向量运算。尽管只处理一个新词元，但其对模型权重和KV Cache的I/O需求与Prefill阶段相似。自回归生成的顺序性决定了Decode难以高并发，访问KV Cache的效率成为系统瓶颈。

Prefill阶段计算密集、耗时长，容易阻塞Decode阶段对低延迟的需求，导致整体吞吐和响应速度下降；而Decode阶段则受制于KV Cache带宽和访问延迟，难以并发扩展 ，并且Prefill（计算密集）和Decode（内存密集）两个阶段的资源需求和计算特性差异大，在同一组GPU上运行时容易相互干扰，导致GPU资源利用率不均衡。因此，为了提升推理服务的性能和资源利用率，大模型推理PD分离技术应运而生。


二、什么是PD分离

PD分离（Prefill-Decode Separation），即预填充-解码分离，是一种针对大语言模型推理过程的架构优化技术，其核心思想在于深刻理解并严格区分Prefill与Decode阶段的本质差异，并在资源分配、任务调度及优化算法上实施明确的、差异化的策略。简单来说，就是将大模型推理中的Prefill阶段和Decode阶段分开，部署在不同的计算资源上，各自独立进行处理。

在传统的推理架构中，这两个阶段在同一组GPU上混合执行，而PD分离打破了这种模式。在PD分离的架构下，当用户请求到达时，首先进入Prefill工作节点，在这个节点上完成Prefill阶段，即并行处理所有输入token，填充KV缓存，并生成第一个输出token。完成Prefill阶段后，系统将其中间状态（主要是KV缓存）迁移到Decode工作节点，然后在Decode工作节点进行多个解码步骤，通过自回归方式生成后续token，直到完成整个输出序列。

三、为什么要做PD分离

（一）解决阶段间干扰问题

Prefill阶段是计算密集型，即使是一个小批量的预填充，或者仅仅是一个足够长的预填充，也会迅速饱和GPU计算资源；而Decode阶段需要更大的批量来达到计算瓶颈，且更容易受到GPU内存带宽限制的影响。当这两个阶段在同一GPU上运行时，会相互干扰，导致性能下降。例如，Prefill阶段的长时间计算会阻塞Decode阶段对低延迟的需求，使得Decode阶段的响应时间变长；而Decode阶段对KV Cache的频繁访问又会影响Prefill阶段的计算效率。PD分离将两个阶段分开，避免了这种干扰，使得两个阶段都可以更快完成，并更容易满足各自的服务级别目标（SLO）。

（二）优化资源分配和并行策略

由于Prefill和Decode阶段的计算模式和延迟目标不同，它们的最优并行策略也不一样。比如，当首次token延迟（TTFT）要求严格时，Prefill阶段适合用张量并行（TP）来满足紧凑的延迟目标，而Decode阶段则更倾向于数据并行或流水线并行来提升吞吐量。在传统的混合部署中，资源分配和并行策略是耦合的，难以针对两个阶段分别进行优化。而PD分离使得资源分配和并行策略解耦，开发者可以为Prefill和Decode分别定制最适合的优化方案，从而提高整体的性能和资源利用率。

（三）提升系统整体性能指标

1\. 降低响应时间：通过为Prefill和Decode两个阶段量身定制优化策略，PD分离直接降低了用户感知的首次响应时间（TTFT）和后续生成时间（TPOT），使得交互体验更快、更流畅。在聊天机器人场景中，快速的首次响应时间可以让用户感受到更及时的交互，而较低的后续生成时间可以保证对话的连贯性。


2\. 提高吞吐量：得益于更高的资源利用率和更优化的调度，系统的整体吞吐量也得到大幅提升，能够高效处理更多的并发请求。对于搜索引擎中的大模型推理服务，更高的吞吐量意味着可以同时处理更多用户的搜索请求，提高服务的可用性和效率。


3\. 改善成本效益：统一处理常导致资源浪费（例如Decode阶段计算单元空闲），而PD分离的差异化管理则能确保昂贵的GPU等硬件资源在Prefill和Decode这两个特性迥异的阶段都得到更充分、更有效的利用。这样不仅减少了硬件闲置，也提升了整体的计算效率与成本效益。在大规模的推理服务部署中，成本的降低对于企业来说具有重要意义。

四、PD分离关键技术

（一）高效的KV缓存迁移技术

在PD分离中，完成Prefill阶段后需要将KV缓存从Prefill工作节点迁移到Decode工作节点，如何高效地进行KV缓存迁移是关键技术之一。这涉及到如何优化数据传输的带宽利用，减少传输时间。可以采用一些先进的网络技术，如NVLink和PCI - e 5.0等高速接口来加速数据传输。同时，需要设计合理的缓存迁移算法，例如根据KV缓存的访问频率和重要性进行优先级排序，优先迁移重要且常用的缓存数据，以减少Decode阶段因等待缓存数据而造成的延迟。

（二）负载均衡与任务调度算法

1\. 负载均衡：在PD分离架构中，存在多个Prefill工作节点和Decode工作节点，需要实现负载均衡，确保每个节点的负载相对均匀，避免出现某些节点负载过高而某些节点空闲的情况。可以采用基于流量监测和预测的负载均衡算法，实时监测各个节点的负载情况，根据预测的请求流量动态地分配任务。如果预测到某个时间段内某个区域的请求量会增加，可以提前将任务分配到负载较低的节点上。


2\. 任务调度：任务调度算法需要根据Prefill和Decode阶段的特点，合理地安排任务的执行顺序和资源分配。对于Prefill阶段，可以采用优先调度长请求的策略，因为长请求的计算量更大，先处理长请求可以充分利用GPU的计算资源；对于Decode阶段，可以根据请求的优先级和生成token的紧迫性进行调度，优先处理高优先级和需要快速生成token的请求。还可以结合连续批量处理等技术，将多个请求组合成批次进行处理，提高处理效率。

（三）针对性的优化技术应用

1\. Prefill阶段优化：由于Prefill阶段是计算密集型，可以应用一些针对计算优化的技术，如特定的矩阵运算优化算法，利用GPU的并行计算能力，提高计算效率。还可以采用模型量化技术，在不损失过多精度的前提下，减少模型参数的存储和计算量，进一步加速Prefill阶段的处理。


2\. Decode阶段优化：针对Decode阶段内存带宽受限的问题，可以采用内存管理优化方案，如优化KV缓存的存储结构，减少内存访问冲突，提高内存访问效率。也可以探索一些新的注意力机制变体，降低Decode阶段对内存带宽的需求，提升解码速度。

五、PD分离实践

（一）学术研究中的实践验证

UCSD的华人团队搭建了系统原型DistServe来验证PD分离的效果。在实验中，他们在单个A100 - 80GB GPU上运行一个13B的LLM，使用一个输入长度为512、输出长度为64的合成工作负载，并假设请求按泊松分布到达。通过逐渐增加请求速率，测量P90 TTFT和P90 TPOT的变化。实验结果表明，在相同的资源配置下，采用PD分离的DistServe系统相比现有共同处理系统，在满足SLO的情况下，有效吞吐量提升显著。在为预填充分配2个GPU、为解码分配1个GPU（2P1D）时，有效吞吐量达到了原来的2倍（3.3rps VS 1.6rps） 。这一实践验证了PD分离在提升大模型推理性能方面的有效性，为后续的研究和应用提供了有力的支持。

（二）工业界的应用案例

1\. Mooncake公司：Mooncake公司采用PD分离技术来优化大模型的推理服务。在实际应用中，他们发现通过将Prefill和Decode阶段分离到不同的GPU集群上，系统的响应速度和吞吐量都得到了大幅提升。在处理大量用户的聊天请求时，采用PD分离后的系统能够更快地响应用户的首次请求，并且在生成后续对话内容时也更加流畅，用户体验得到了极大的改善。同时，由于资源利用率的提高，公司的硬件成本也得到了有效的控制。


2\. 华为云：华为云在其AI开发平台MODELARTS中应用了PD分离技术。大模型推理的Prefill阶段（全量推理）和Decode阶段（增量推理）分别实例化部署在不同的推理卡资源上同时进行推理。通过调节PD节点数量配比，充分发挥了NPU卡的算力，提升了集群整体吞吐。在Decode平均低时延约束场景下，PD分离相比PD混合部署，更加能够发挥性能优势。这使得华为云在为用户提供大模型推理服务时，能够满足不同用户对于性能和延迟的要求，提高了服务的竞争力。


**相关阅读：**

*   **[海思昇腾920芯片解析：达芬奇架构进化与AI算力跃迁](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759181&idx=1&sn=4c1cd87ea5b8f4f10d48e4c3b0943c0b&scene=21#wechat_redirect)**

*   **[申威芯片技术分析报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759826&idx=1&sn=fe149a64b6f14ab75d8f7e00adf2ade1&scene=21#wechat_redirect)**

*   **[昇腾910 AI芯片技术全面概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759702&idx=1&sn=4ded4f8a07a617d39eb1415cb52d553b&scene=21#wechat_redirect)**

*   **[干货收藏：GPU参数详解与主流产品对比分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759698&idx=1&sn=8c01e5608d264052ef3681421da6cd1f&scene=21#wechat_redirect)**

*   **[寒武纪AI芯片分析报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759463&idx=1&sn=eb025882141b9d6f1b5620708e091d9d&scene=21#wechat_redirect)**

*   **[智算中心网络常见组网拓扑分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759387&idx=1&sn=3c263ac1069c3c127f1a1842b21d26d6&scene=21#wechat_redirect)**

*   **[中国智算中心：布局、分布与发展态势](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759382&idx=1&sn=322d921893e8625cdf7df51240c9e0ef&scene=21#wechat_redirect)**

*   **[SSD闪存技术基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759368&idx=1&sn=01879a89201aa80cf64c3abe61163448&scene=21#wechat_redirect)**

*   **[昇腾310芯片参数及技术概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759193&idx=1&sn=23f1a0368043d338a1209a49109ff1ea&scene=21#wechat_redirect)**

*   **[InfiniBand，撼动不了以太网？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515681&idx=1&sn=48589a00763aa234e22f07424b513ff8&chksm=faa2462bcdd5cf3dbe7a117c2a5d73c5c3cec9d3e0f801c51d32ee28078edde141ff7ac8624a&scene=21#wechat_redirect)**

*   [英伟达Quantum-2 Infiniband平台技术A&Q](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510133&idx=1&sn=6fc630ae5c11d680f3c224a5db7d0571&chksm=faa2507fcdd5d969ca578b27a414a93da4ddde464efb7741514d109c655bb6ad9e4a6336899e&scene=21#wechat_redirect)

*   [一颗Jericho3-AI芯片，用来替代InfiniBand？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508114&idx=1&sn=0119183534ceb14642a309a3bb854816&chksm=faa25898cdd5d18ed9bf725bc86bec470f94bf8cbd3f1c53eaa0e298d7bf883e1c799fe43ffc&scene=21#wechat_redirect)

*   [RoCE技术在HPC中的应用分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247502818&idx=1&sn=098ea9fb709d23160862866739101a5a&chksm=faa233e8cdd5bafe29f8657943d4cb0ef2d1a58ed5096bae8a5d65f7c4dd4ee0f690b4f5f277&scene=21#wechat_redirect)

*   [GPU集群：NVLink、InfiniBand、ROCE、DDC技术分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746941&idx=1&sn=f155bcaae02c4c9c0c97d1ab58598a60&chksm=83e8f65cb49f7f4ac27bea816c8344120a267a8cce49e166cd74b64da42982eb2645be38f99c&scene=21#wechat_redirect)

*   [InfiniBand高性能网络设计概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746639&idx=1&sn=d12e2887add2d520f89bbc44221fe231&chksm=83e8e96eb49f60784eaa307da8d45c3a71940d9051ab152ba165beffcb5004080d5610dcde79&scene=21#wechat_redirect)

*   [一文了解InfiniBand和RoCE网络技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746445&idx=1&sn=f323ccd4c68aef2243f930207ad87411&chksm=83e8e82cb49f613a7bcd235ac3f155d6d40853fe0df8a2e1fe37f014cc4a95fb755679557cb1&scene=21#wechat_redirect)

*   [关于InfiniBand和RDMA网络配置实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736160&idx=1&sn=855d05ac0d0040534284052cf2de9bcc&chksm=83e8c041b49f49577a00ebea361c03560a169a7d88c9586f2dcc0c597a165f0287ba23d3291a&scene=21#wechat_redirect)

*   [工业交换机研究框架（2024）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746932&idx=1&sn=829784d2851997f0e2415c24655a7701&chksm=83e8f655b49f7f434d84a7c97c4362debe1fc3d69e113c5ae3e6957d0665232fae6ad441c8d9&scene=21#wechat_redirect)

*   [中国交换机行业短报告（行业概况、分类、架构、市场规模、竞争格局 、产业链等）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745882&idx=1&sn=56b06fc4ec1f8ebe5c9d496a4b3623ac&chksm=83e8ea7bb49f636dceabc3d070b0df3821ed1750431ae395bf10fa78bfabe0ffdf1462a4504c&scene=21#wechat_redirect)

*   [聊聊AI需要什么样的交换机？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745256&idx=1&sn=c9f4806e48bf2ad80846d7b47de02af2&chksm=83e8efc9b49f66dfe801be2e75bec13c3298e5c2590a0138669b437fc6530a3c95ade35ea92c&scene=21#wechat_redirect)

*   [2023年以太网交换芯片行业报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745243&idx=1&sn=75c3034d8d525420d9ebc06e603e72ac&chksm=83e8effab49f66ec3399e884b20b5c5bff8e493ad2759e2251710736f345124faff29891f05e&scene=21#wechat_redirect)

*   [交换机行业分析（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744465&idx=1&sn=94a51ca7693309f6d315d3588b44585d&chksm=83e8e0f0b49f69e6c3063164632419d2c73d0b519cbe1a44112a28e36de3316183e624aa9de8&scene=21#wechat_redirect)

*   [干货：聊聊交换机和AI有什么关系？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741408&idx=1&sn=aebec1e2d114bef363a60e8e65a542ce&chksm=83e8dcc1b49f55d7bb5f281e41cf4833ae989fb0a3906eb2dc9136f5ddbd9aaeba734de75845&scene=21#wechat_redirect)

*   [交换机产业及厂商分析（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741331&idx=1&sn=bf97fbb59b78d0c7678d95478ebe8d23&chksm=83e8dc32b49f5524f966794ffe2a119cd2b8582409f7d67448d37030ca917e207b228d2d4f32&scene=21#wechat_redirect)

*   [核心交换机链路聚合、冗余、堆叠、热备份](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736866&idx=1&sn=cb63505f20e59ec815cce82624a816ea&chksm=83e8ce83b49f479556309d6d858fbd02861d9066b3335c0101c0bffa17edf71226ad94d854e6&scene=21#wechat_redirect)

*   [InfiniBand高性能网络设计概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746639&idx=1&sn=d12e2887add2d520f89bbc44221fe231&chksm=83e8e96eb49f60784eaa307da8d45c3a71940d9051ab152ba165beffcb5004080d5610dcde79&scene=21#wechat_redirect)

*   [面向E级计算的4款高性能处理器概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740548&idx=1&sn=6cfcceeff52b167cebd66fa52e8bbe66&chksm=83e8d125b49f5833adc3309c0002a0293f31256045e289203020a78aaa389042333b79c3e039&scene=21#wechat_redirect)

*   [基于鲲鹏处理器的高性能计算实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739375&idx=1&sn=afccb02deaeb007623e5a5ead7cf4b7f&chksm=83e8d4ceb49f5dd88d512c53aa0a487a039613c8f6e2525bab87423ec64b4456e9ec95ec593e&scene=21#wechat_redirect)

*   [高性能计算关键组件核心知识](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739369&idx=1&sn=a3f83234fc0fcd4e09d711a22c5c67b6&chksm=83e8d4c8b49f5dde138fe7608a95f4c8d10bc0d72534a6bc99d3c83f60561c0bd46d9a3d7a39&scene=21#wechat_redirect)

*   [一文全解高性能制造仿真技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738975&idx=1&sn=ab3fe53331bbd94cbd6c1fb78ef759be&chksm=83e8d77eb49f5e68618ec0145735877fe9e9a9f29932cd080c2b97f7a0c0ac3af10c29c58475&scene=21#wechat_redirect)

*   [高性能计算：RoCE技术分析及应用](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736522&idx=1&sn=27986044f31655a68b05d390fc74b720&chksm=83e8c1ebb49f48fd4e550e3f86b8e497d33964edc830ba47d05e3b6262a97bbb2170edbfdec8&scene=21#wechat_redirect)

*   [高性能计算：谈谈被忽视的国之重器](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735930&idx=1&sn=22157992ad27ee0d3065f318e5623f95&chksm=83e8c35bb49f4a4d16dc3ad99a3b92e8ddeb5437c9e2c43d1cd2717b9f3839b7c4229d5c52b1&scene=21#wechat_redirect)

*   [高性能计算：RoCE v2 vs. InfiniBand网络该怎么选？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735777&idx=1&sn=8e9b3cc436b2a684fdeb3bfde72aed37&chksm=83e8c2c0b49f4bd65e00543b10c0481b4b7aca432c25609c90ab470d6713800dc625c427ed36&scene=21#wechat_redirect)

*   [高性能网络全面向RDMA进军](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650734046&idx=1&sn=0d247e5b0d01b4ba72d5c76ad7eca354&chksm=83e93bbfb49eb2a95f869dd5c2414095cce0e530a851610ea014ce983c45a8157577cad6fb76&scene=21#wechat_redirect)


请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前46本资料**）。


**免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
