---
eid: 1431fc0779f5
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:CUDA
- core:H100
- storage:HBM
- asic:TPU
- M7:微软
- M7:NVIDIA
- M7:英伟达
priority: 8
research_type: T3
source_account: 算泥
strategic_alert: false
triage_date: '2026-02-01 19:48:04'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoy8pg6G4X8ibJCpbNp6yX0GPBpLR0RgmRW5e2T7Fjl683sJ3yd1B0vKM8dmNHFhdNWDcyKJj8yhmWg/0?wx_fmt=jpeg)

英伟达史上最大收购！200亿美元收购Groq解读
========================

原创 suani suani [算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

算泥社区是集 “AI 大模型开发服务 + 算法 + 算力” 于一体的开源生态社区，欢迎关注！

  

科技界被一则“英伟达以200亿美元并购AI芯片初创公司Groq”的新闻所震动。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoy8pg6G4X8ibJCpbNp6yX0GPogVO0WicolhqWgodLX6vmKJZb9juaeSYMRTOTFSv3w6XzOZYVIRkicOQ/640?wx_fmt=png&from=appmsg)

官方表述并非并购，而是非独家技术授权协议（Non-Exclusive Licensing Agreement），并伴随对Groq核心高管和技术团队的吸纳（Acqui-hire）。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoy8pg6G4X8ibJCpbNp6yX0GPz0tB1xYNlU9lObOmmMKW5WXUuYxiaiagAeLespBPDPxASwy9bZ9eAtaA/640?wx_fmt=png&from=appmsg)

200亿美元估值，远超Groq此前69亿美元的估值，深刻揭示了英伟达在AI算力市场，尤其是在AI推理（Inference）领域，所面临的战略压力与巩固霸主地位的决心。

本次交易的核心在于Groq的语言处理单元（LPU）及其创始人Jonathan Ross——这位曾主导谷歌张量处理单元（TPU）设计的关键人物。

### 200亿美元的战略溢价

英伟达和Groq的官方声明，共同确认了交易的三个核心要素：技术授权、核心人才吸纳和Groq独立运营。

意味着英伟达获取了Groq最宝贵的资产：LPU技术知识产权和顶尖的芯片设计人才。

这种Acqui-hire（吸纳式收购）模式，在科技行业中并不少见，但其规模和战略意义在AI芯片领域尚属首次。

与传统的股权收购相比，吸纳式收购具有显著的法律和战略优势。

在法律层面，它避免了对Groq全部资产和负债的尽职调查，简化了交易流程，最重要的是，它成功规避了各国反垄断机构对市场支配地位的审查。

英伟达此前收购Arm的尝试因全球监管阻力而失败，耗费了大量时间和资源。

此次Groq交易，正是英伟达吸取教训后，采取的监管套利的典范操作。它以最快的速度、最低的监管风险，实现了对核心竞争要素的控制。

尽管英伟达和Groq均未公开交易的具体财务条款，但多家权威媒体，包括CNBC，均援引消息人士的报道，将交易金额指向200亿美元。

这一数字构成了对AI芯片市场的一次强烈冲击波，因为它远超Groq在2025年9月Series D-3融资后获得的69亿美元估值。

最初报道200亿美元交易金额的消息源，被追溯到Groq的投资方之一Disruptive的CEO Alex Davis。

如果200亿美元的数字属实，它所代表的并非Groq作为一家公司的整体市场价值，而是英伟达为消除潜在威胁、获取关键技术和锁定顶尖人才所支付的战略溢价。

这种溢价的本质，是对未来市场份额和技术垄断地位的定价：

推理技术壁垒的价值： Groq的LPU在LLM推理延迟和吞吐量上的表现，对英伟达的GPU构成了实质性挑战。200亿美元是对这种技术壁垒的定价，旨在将竞争对手的创新转化为自身的优势。

TPU创始人的价值： Jonathan Ross不仅是Groq的创始人，更是谷歌TPU的缔造者。他的加入，意味着英伟达成功招募了其最主要竞争对手的核心设计思想家。这笔资金是对Ross及其团队未来创新能力的提前锁定。

规避监管的价值： 200亿美元以技术授权和人才吸纳的形式支付，成功规避了传统大型并购案（如英伟达收购Arm的失败案例）所面临的冗长且不确定的反垄断审查。这种监管套利的价值，使得英伟达能够迅速完成交易，避免市场不确定性。

200亿美元并购标志着英伟达愿意付出天价，以确保其在AI算力领域的绝对控制权。

### Groq的核心技术

Groq之所以能获得如此高的战略估值，完全归功于其核心产品语言处理单元（LPU）及其底层架构张量流处理器（TSP）。

LPU的设计哲学与传统GPU截然不同，它专注于解决AI时代最紧迫的问题之一：大语言模型的低延迟、高吞吐量推理。

传统的GPU（如英伟达的H100）是为通用并行计算设计的，其架构基于单指令多线程（SIMT）模型，擅长处理大规模、高密度的训练任务。

然而，这种架构在AI推理阶段，尤其是处理LLM的自回归特性时，会遇到瓶颈。LLM推理是一个顺序生成过程，前一个Token的生成是后一个Token的输入，这使得GPU的并行优势难以完全发挥，且容易受到内存墙和动态调度开销的影响，导致延迟和抖动。

TSP采用了张量流处理器（Tensor Streaming Processor）架构，其核心是一个巨大的单核设计，而不是像GPU那样拥有数千个小核心。更关键的是，它采用了静态调度机制。

这意味着所有的计算任务和数据流在编译时就已经被精确规划，处理器无需在运行时进行复杂的动态调度、分支预测或资源竞争。

静态调度消除了传统GPU中常见的不确定性（Non-Determinism），如缓存未命中、线程阻塞、同步开销等。

在Groq的架构中，每个时钟周期发生的事情都是可预测的，这极大地降低了延迟（Latency）和抖动（Jitter）。这种确定性对于需要实时交互和高可靠性的应用至关重要。

TSP的核心是张量流。

数据以可预测的、连续的流形式在芯片内部流动，而不是像GPU那样频繁地在片上内存和外部DRAM之间移动。

这种设计最大化了片上SRAM（Static RAM）的使用，Groq的芯片拥有高达230MB的片上SRAM，其速度远高于外部DRAM或HBM（高带宽内存）。这种设计有效地解决了AI推理中的内存墙问题。

LPU的确定性架构使其在LLM推理任务中展现出对GPU的代际优势。

在处理LLM时，Groq LPU能够实现极低的首次令牌生成延迟（Time-to-First-Token Latency）和极高的持续吞吐量（Sustained Throughput）。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoy8pg6G4X8ibJCpbNp6yX0GP99E9VpC1iaibQgcQwjOc59XV0NHFST5SDibbSSIhTBSJsmECLuGrmxHww/640?wx_fmt=png&from=appmsg)

Groq的性能优势直接瞄准了AI应用落地的最后一公里——实时交互。

无论是聊天机器人、实时翻译还是自动驾驶决策，对延迟的要求都极为苛刻。

Groq LPU证明了在推理领域，GPU并非唯一的、更非最优的解决方案，这正是英伟达必须将其纳入麾下的根本原因。

LPU的低延迟特性使其成为构建与人类对话速度相当的聊天机器人和虚拟助手的理想选择。在需要毫秒级决策的金融领域，LPU的确定性计算和低延迟特性具有不可替代的价值。自动驾驶系统需要实时处理传感器数据并做出决策，LPU的高速推理能力能够确保系统的安全性和响应速度。

Groq的硬件优势并非孤立存在，它依赖于其配套的GroqWare软件栈。

GroqWare的核心是一个高度优化的编译器，它负责将模型图（Model Graph）映射到TSP的静态调度硬件上。

在模型部署前，GroqWare编译器会精确计算出每个操作在芯片上的执行时间、数据流路径和内存分配，生成一个完全确定的执行时间表。

由于所有调度都在编译时完成，运行时几乎没有额外的开销，保证了极低的延迟和高吞吐量。

GroqWare抽象了底层硬件的复杂性，允许开发者使用标准的PyTorch或TensorFlow模型，但享受ASIC级别的性能。

英伟达对Groq技术的授权，必然包括对GroqWare软件栈的深度整合。

这不仅能让英伟达获得LPU的硬件IP，更重要的是获得了实现确定性计算的软件方法论，这对于其未来GPU或专用推理芯片的设计具有不可估量的价值。

### 英伟达的心腹大患：创始人与谷歌TPU

要理解英伟达对Groq的战略渴求，必须回溯到Groq的创始人Jonathan Ross及其在谷歌的经历。

Ross不仅是Groq的缔造者，更是英伟达在ASIC领域最强大竞争对手谷歌TPU的奠基人。

Jonathan Ross在加入Groq之前，是谷歌的一名工程师。

他利用谷歌著名的20%时间项目（允许员工将20%的工作时间用于自己感兴趣的项目），提出了设计一款专用AI加速器的想法，这便是TPU的雏形。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoy8pg6G4X8ibJCpbNp6yX0GPqib1PQJZlpJktLQe2VH4NKWkhPjXX3qj4ewib7qcNvcicXuGr5g9ZF7Aw/640?wx_fmt=png&from=appmsg)

Ross的TPU项目成功地将AI计算从通用GPU中剥离出来，证明了ASIC（专用集成电路）在AI工作负载上的巨大潜力。

在TPU项目启动之初，谷歌内部对于是否应该投入资源开发专用AI芯片存在巨大争议。

当时，英伟达的GPU已经成为AI训练的主流选择。

Ross的成功，不仅在于技术上的突破，更在于他证明了垂直整合（Vertical Integration）在超大规模计算中的必要性。

谷歌TPU的演进路线清晰地展现了其对英伟达GPU的竞争策略：

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoy8pg6G4X8ibJCpbNp6yX0GPlb9Sic51V6QThPr92B5sfp91hz4wsllBAHskydUHohoVxYeoXCibThxg/640?wx_fmt=png&from=appmsg)

TPU的成功使得谷歌能够摆脱对外部硬件供应商的过度依赖，实现对AI基础设施的完全控制，这为后来的亚马逊AWS和微软Azure等自研芯片项目树立了标杆。

TPU的核心设计哲学是围绕矩阵乘法这一AI计算中最频繁的操作进行优化。

它采用了脉动阵列（Systolic Array）架构，这是一个二维的处理器网格，数据流以流水线的方式在网格中流动，极大地提高了计算密度和能效比。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoy8pg6G4X8ibJCpbNp6yX0GPyZVOGgn1ZLmLhMWrrfjd5GPUdDqb7vGW4JMu1o4uL6BU4ml9F6liaLg/640?wx_fmt=png&from=appmsg)

这种专用设计使得TPU在AI工作负载上，尤其是在谷歌内部的特定模型上，能够实现远超通用GPU的性能和成本效益。

TPU的持续迭代，使得英伟达面临来自其最大客户之一的内部竞争。

谷歌通过TPU实现了算力自给自足，并将其作为Google Cloud的核心竞争力对外提供服务。

这使得英伟达失去了谷歌这一超大规模客户的GPU订单，并为其他云服务商（AWS、Azure）提供了去英伟达化的范本。

TPU的未来前景在于其超大规模集群能力和定制化软件栈。英伟达深知，TPU代表的ASIC路线是其最大的长期威胁。

英伟达对Groq的吸纳，正是对TPU挑战的直接回应。

LPU的确定性架构可以作为英伟达GPU生态的补充，专门用于解决LLM推理的延迟问题。

吸收Ross及其团队，可以帮助英伟达更好地理解和应对ASIC竞争对手的设计哲学，甚至可能将其融入未来的GPU或专用加速器设计中。

阻止ASIC领域最顶尖的人才流向其他竞争对手，尤其是那些试图构建自家ASIC的云服务巨头。Jonathan Ross的加入，是英伟达对ASIC阵营进行的一次釜底抽薪式的战略行动。

### 英伟达巩固推理霸权与防御性整合

AI工作负载通常分为两个阶段：训练（Training）和推理（Inference）。

推理市场的规模正在迅速超越训练市场，预计到2030年将占据AI芯片市场的大部分份额。

推理的特点是高频、低延迟，且规模远大于训练。

Groq的LPU，正是瞄准了推理市场对低延迟的极致需求，对英伟达构成了边缘侵蚀的威胁。

虽然英伟达凭借CUDA生态和GPU的通用性，在推理市场仍占据主导地位，但其高昂的成本和相对较高的延迟，催生了所谓的NVIDIA税，促使客户寻求更具成本效益的替代方案。

Groq LPU在成本效益和性能上的突破，是英伟达必须采取行动的直接诱因。

NVIDIA税指的是客户为使用英伟达的GPU和CUDA生态系统所支付的溢价。在训练阶段，由于CUDA的生态壁垒和GPU的通用性，这种溢价是合理的。但在推理阶段，由于LLM的推理需求具有高度的专业性（低延迟、高吞吐量），通用GPU的效率低下导致了高昂的运营成本（OpEx）。

Groq LPU在相同性能下的TCO（总拥有成本）远低于GPU，这使得英伟达面临客户流失的风险。通过吸纳Groq的技术，英伟达的目标是内化这种效率优势，从而继续向客户收取NVIDIA税，但同时提供更具竞争力的性能。

英伟达的GPU在训练领域无可匹敌，但在推理领域，其通用架构的不确定性导致了延迟问题。Groq LPU的确定性架构，恰好能完美填补这一空白。

将Groq的编译器和软件栈与英伟达的CUDA生态系统进行深度整合，使客户能够在同一平台上无缝切换GPU（用于训练）和LPU（用于推理）。

英伟达可以利用Groq的静态调度技术，优化其GPU在推理时的性能，或者开发一款全新的、基于Groq IP的专用推理ASIC。

将TSP架构中的静态调度、张量流等核心设计理念，借鉴到英伟达未来的专用推理芯片或下一代GPU的推理核心中。这有助于英伟达在不放弃通用GPU市场的同时，获得ASIC的效率优势。

英伟达的云服务（如NVIDIA AI Enterprise）可以集成Groq LPU的推理能力，为客户提供超低延迟的LLM服务，从而与谷歌TPU云服务展开正面竞争。

此次交易的本质，是英伟达确保其技术栈能够覆盖AI推理的每一个细分领域，不给竞争对手留下任何生存空间。

英伟达与Groq的交易，将在AI芯片行业引发了连锁反应。

此次交易对英伟达的主要竞争对手，如AMD、Intel以及各大云服务商的自研芯片团队，都构成了新的挑战。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoy8pg6G4X8ibJCpbNp6yX0GPy30PiaoUg52t5z9LibppyhicJ5YJc4Rg3oT6MiaRbqNCibziaHW3qML7Oia7g/640?wx_fmt=png&from=appmsg)

Groq LPU的确定性计算技术被英伟达吸收后，将加速低延迟、高吞吐量推理技术的普及。

极低的推理延迟是实现实时语音对话、即时翻译、复杂多模态交互的基础。英伟达将LPU技术融入其生态后，将大大降低这些应用的部署门槛。

成熟和普及，AI推理的单位成本将持续下降，从而推动LLM在更广泛的行业（如金融、医疗、制造业）中实现大规模商业化。

芯片架构的创新反过来会影响模型的设计。未来，LLM可能会更加注重与确定性计算架构的协同优化，以最大化性能。

英伟达成功地将谷歌TPU的创始人和LPU的颠覆性技术纳入其庞大的生态系统。

通过整合Groq的确定性计算优势，英伟达确保了其产品线能够覆盖从超大规模训练到超低延迟推理的每一个环节，进一步加固了其CUDA生态的护城河。

英伟达的200亿美元，买下的是Groq的技术，更是未来AI算力市场的一张低延迟通行证，以及ASIC阵营对英伟达霸权挑战的休战协议。

参考资料：

https://groq.com/newsroom/groq-and-nvidia-enter-non-exclusive-inference-technology-licensing-agreement-to-accelerate-ai-inference-at-global-scale

https://www.cnbc.com/2025/12/24/nvidia-buying-ai-chip-startup-groq-for-about-20-billion-biggest-deal.html

https://groq.com/newsroom/groq-raises-750-million-as-inference-demand-surges

https://www.thetwentyminutevc.com/jonathan-ross-2

  

END

‍‍

[![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozz7fwicJ1vuRVkBsUqFp9AoxCQzIyECeCK50mcyicW1MY6JONjrSGYQ2P8wTQS9L7OA3U3EhlFNQPA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247487173&idx=1&sn=8860cb7487215f5869c13e134821dc2a&scene=21#wechat_redirect)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4Lct0eC9OInUTV3Zd1Ld4Y7TZ9PpxUkp0ibH7PxHls5xuBEBKwpDZ2cvBw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4LcYy0gSUDfBojibibCKNJ0TyoiccdVs3hFTGGTLpp89vCoRJ3sedDZV6WMg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)