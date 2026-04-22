---
eid: 095538f320b9e9a787920856d8415aa6260c2838
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["us_macro", "strategy", "ai_supplychain"]
---
通过实际CXL平台驱动AI加速
===============


参考阅读：[释放CXL潜力：革新服务器内存与性能（SNIA网络研讨会）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503615&idx=1&sn=ad9ef0707bb9c8ae0b3ffa438a4be887&scene=21#wechat_redirect)

主要内容

AI工作负载的内存挑战

大规模部署AI和LLM时，主要瓶颈在于内存容量而非算力。

KV-Cache挑战：LLM推理的核心是KV-C:ache，它存储历史Token以避免重复计算，支持更长的上下文窗口（例如百万级Token）。然而，KV-Cache占用大量c成本高且稀缺的HBM，限制了单个GPU支持的用户数量（批处理大小），导致吞吐量瓶颈。

内存需求示例：一个7B参数的LLM模型仅初始化就需要约21GB GPU内存。KV-Cache占据了主导地位：一块80GB HBM的NVIDIA H100 GPU仅能支持约16个用户；服务100个用户则需要6到7块NVIDIA H100 GPU。

当前解决方案的局限性

*   采购更多GPU：增加HBM容量，但成本高昂，且GPU Tensor计算资源通常利用率不足。

*   模型量化：减少模型参数的内存需求，但通常会牺牲模型精度。

*   运行多个实例并分发用户会话：一种横向扩展方案，但需要更多服务器/实例，增加功耗和散热负担。用户切换服务器时会话上下文会丢失，需要重新计算。

*   卸载KV-Cache（内存分层）：利用DRAM和CXL提供大容量和高带宽。缺点是对“温”内存访问而言，延迟相对HBM较高。


CXL的优势与实际应用

CXL通过高性能、大容量的内存扩展，有效缓解AI扩展中的内存瓶颈，并降低功耗和散热负担。

1\. CXL内存扩展与分层

大规模增加批处理大小：释放GPU HBM，支持显著更多并发用户。

降低TCO：更高效利用GPU，减少所需GPU和服务器数量，节省数据中心空间、电力和散热开销。

支持未来模型：为处理更大上下文窗口和更复杂任务的未来AI模型提供扩展路径。

容量扩展示例：无CXL的典型AMD服务器最多可扩展至6TB，Intel系统最多8TB。通过CXL插件卡，例如Penguin的一款服务器可插入8张SMART Modular的CXL插件卡，每卡支持8条64GB CXL RDIMM，共增加4TB容量。结合现有系统内存，总内存可达22-24TB。这种方案远比四路服务器或将数据溢出到SSD更高效。

软件辅助带宽加权内存交错：操作系统、Hypervisor或应用负责分层和交错。系统作为两级内存启动（近端和远端），软件在本地DRAM和CXL内存之间进行页面“条带化”，利用页表条目将物理地址分配给虚拟地址页面。此功能已集成到Linux Kernel v6.9及更高版本。

2\. CXL内存池化

共享HBM类内存：CXL内存池化设备支持在多个服务器和AI加速器之间共享HBM类内存，显著减少数据移动和功耗。通过管理软件，内存可根据作业需求静态或动态分配给XPU（AI加速器）和/或CPU。

产品细分：包括Ultra Fabric Memory (UFM)、CXL Fabric Memory (CFM)和Ethernet Fabric Memory (EFM)。

第一代CXL Fabric Pooling特性：内存池化设备支持在一个单元中容纳多达10个CXL AIC，支持多达80个DDR5 RDIMM（或120个DDR4 RDIMM）。它还可以与多达5台服务器共享内存池。

3\. CXL在分布式LLM推理中的作用

优化推理性能：大规模生成式AI推理面临性能、正确性和效率挑战。CXL互连可促进推理实例之间的高吞吐量、低延迟和高效数据传输与互连，从而提高每秒Token的优化和吞吐量。

支持解耦架构：NVIDIA Dynamo、LLM-D、vLLM和Mooncake等领先的服务平台基于解耦原则构建，并通过CXL扩展和共享来优化内存管理。

CXL产品形态与生态系统

目前CXL技术正在从概念验证向实际部署过渡。

产品形态：市场上的CXL产品形态包括支持GPU级别服务器的PCIe x16插槽CXL插件卡。

OEM支持：Dell等原始OEM已开始提供支持CXL的服务器，例如PowerEdge R7725 (AMD EPYC)和PowerEdge R770 (Intel Xeon)。

处理器兼容性：Intel的Xeon处理器路线图与CXL路线图完全一致，支持CXLv1.1、CXLv2.0，并计划在未来支持CXLv3.x。

未来展望

硅光子(Silicon Photonics)技术有望解决HBM数据信号日益增长的“硅片占用”问题，支持HBM内存脱离芯片放置，并为GPU-CPU共享架构开辟道路，实现更高的带宽和更低的延迟。光纤线缆和开关将被用于提供Ultra Fabric Memory (UFM)，可支持800GB/s-1.6TB/s每端口的带宽，并提供未来的UALink/其他Fabric标准路径。


AI中的CXL软件视角

Steve Scargall（MemVerge）

我将介绍AI软件如何利用CXL缓解AI与LLM大规模场景下的内存瓶颈与容量挑战。


AI工作负载对内存容量和带宽的需求极大，而CXL正是应对这些挑战的关键技术。在MemVerge，我们聚焦几个关键领域。当前处于“上下文工程”（context engineering）时代，我们不再仅关注系统提示和RAG（Retrieval-Augmented Generation），而是综合考虑用户提问内容、模型训练语料（通用知识）、系统提示和指令，这些共同定义模型的行为与输出。上下文包括用户过去的交互历史，无论是来自当前会话，还是几周甚至几个月前的。


短期知识，即键值缓存（KV-cache），主要存储在GPU上，但由于高带宽内存（HBM）容量受限，存在挑战。我们通过系统主内存和CXL来缓解这一问题。长期记忆则依赖于RAG，也就是企业知识语料，涵盖情景、操作和语义记忆，为LLM提供提示基础。当前处于代理式AI（Agentic AI）时代，以A2A和MCP为代表的架构主导LLM设计。像GPT、Anthropic或Gemini这样的模型，会根据用户的历史交互个性化地调整响应。例如，作为产品经理，我会问关于Jira和Epic的问题，模型会学习并优化回应策略。实现这种个性化需要极高的数据可用性，要求高速度、高带宽和低延迟。


重点讲一下KV-cache，这是推理的核心。LLM会缓存前序Token以避免在长对话中重复生成，从而支持百万级Token的上下文窗口。这个滑动窗口保留了之前的交互数据，用于后续响应，但也会大幅占用GPU HBM。例如，一个7B参数、float16精度、8000-token上下文窗口、32层、4000隐藏维度的模型，仅初始化就需约21 GB的GPU内存。一张图表显示，KV-cache（紫色部分）在内存占用中占据主导地位，而模型权重、激活值和其他开销相对较少（绿色线）。一块配备80 GB HBM的H100 GPU仅支持约16个用户。若要服务100个用户，需要6到7个GPU，可见KV-cache在内存使用中的主导地位。


应对方式有四种：

1.  采购更多GPU以获取更多HBM，但这种方式成本高昂，且GPU计算资源通常利用率只有20–30%。

2.  量化模型参数，缩小模型规模，以牺牲精度换取更少的内存占用。

3.  通过服务器和GPU横向扩展，借助路由器分发用户会话，尽量减少KV-cache的重复计算。但如果用户切换服务器，会话上下文会丢失，需重新计算。

4.  将KV-cache卸载到CXL和DRAM中，类似于Linux的内存分层。


传统系统只能通过预留或锁定DRAM容量支持GPU的DMA操作，灵活性差。而CXL则可将KV-cache托管在专用设备上，释放DRAM用于其他应用，或降低系统BOM成本。CXL可整合DRAM与自身带宽，在GPU与主机之间传输数据时保持性能。这种方式可降低总拥有成本（TCO），减少服务器和GPU数量，节省数据中心空间、电力与散热开销，尤其在模型与上下文窗口不断增长、代理数量激增的情况下尤为关键。


当服务成百上千用户时，仅为HBM而采购GPU的成本极高，而用户调度效率低下又导致KV-cache重复计算，占用大量计算资源。GPU带宽很快就会饱和。当前平台如NVIDIA Dynamo、vLLM、Mooncake和LLaMA已将LLM推理与基础设施解耦，借助GPU、主内存、本地NVMe或共享/对象存储构建内存-存储分层体系。CXL互连增强了节点间通信，实现高吞吐、低延迟，优化Token处理速度。


以NVIDIA Dynamo为例，其采用Nixel推理引擎。我们正为Nixel开发CXL插件，可利用本地CXL与CXL Fabric实现主机间共享内存。Mooncake由Nixel和Dynamo支持，未来可用CXL替代RDMA实现共享。LLaMA也使用Nixel，vLLM具备可插拔KV-cache存储机制，均可通过CXL Fabric获得性能提升。


总结来看，“上下文工程”将我们的焦点拓展到超越提示工程与RAG的层面。KV-cache在GPU内存中占据主导地位，必须通过CXL卸载以释放HBM用于计算任务。将Dynamo、Mooncake、LLaMA和vLLM等框架与CXL扩展集成，预示着CXL在AI领域将拥有广阔前景。


面向AI工作负载的CXL内存

Anil Godbole（Intel）

Steve详细阐述了AI基础设施的需求以及CXL内存与互连如何提供助力。我将补充介绍另一个适合采用CXL内存的AI工作负载场景。


现代数据中心的AI/ML工作负载具有极高的内存占用，需配备强大的计算能力。虽然CPU厂商推出了高核心数的处理器，但多个核心并行处理任务时，后续Token生成等操作会对内存容量和带宽提出更高要求，特别是在生成式AI的场景中。


CXL内存的价值主张包括：

*   提升系统整体内存容量，从而减少因DRAM未命中而访问SSD的次数；

*   改善每指令周期数（CPI），加速工作负载处理；

*   提升系统总内存带宽；

*   降低内存TCO。


我今天的重点是通过地址交错（address interleaving）实现带宽扩展。


CXL有助于降低TCO，避免使用高价的高容量DIMM。例如，相较于使用128 GB或256 GB DIMM堆叠出1 TB或2 TB系统内存，通过CXL增加内存通道，可以使用更具性价比的64 GB DIMM实现相同容量。如果CXL模块支持DDR4，还可以复用现有DDR4 DIMM，这在DDR5过渡阶段尤为有利，因为DDR4成本远低于DDR5。此外，更多的内存通道还能显著提升总带宽。


地址交错技术将数据分布在所有内存通道中，类似于RAID在存储中的作用，使系统可以并发访问多个内存模块。在Intel的Xeon 6900系列（前称Granite Rapids）中，配备了12个DRAM通道和8条CXL链路，最高可实现20倍的带宽加速。操作系统通过将虚拟页分布映射至物理地址的方式支持多个NUMA节点。Linux内核6.9版本，整合了来自Micron和SK Hynix的贡献，已实现该功能。主内存（M）与CXL内存（N）的分配比例（M:N）可以根据带宽比例和具体工作负载进行调优。对于读取密集型的AI推理任务，更高的DRAM占比（M值）通常更优；但对于读写混合型任务，CXL具备的双向通道优势则更加明显。


将CXL与更快的DDR5进行交错，还能有效降低整体内存访问延迟。在仅使用DRAM的情况下，多个CPU核心同时访问内存会造成内存控制器拥塞，增加排队延迟。而CXL提供更多通道，将访问请求分散到多个控制器，能够有效压平延迟曲线，提供高达250 GB/s的额外带宽，且不会显著增加延迟。我们与Micron联合撰写的研究论文展示了这一机制在高带宽需求的HPC与AI工作负载中的优势，包括在无GPU条件下在CPU上运行小型LLM。


对于基于RAG的AI工作负载，CXL内存交错也显著提升了性能。RAG允许公有LLM分析企业私有数据，这些数据以适合语义解析的向量化形式存储，而非传统文档结构。这些向量数据库常常达数TB，若仅依赖主内存，无法完全载入，必须访问更慢的SSD。而将DRAM与CXL交错使用，可为这类向量数据库提供更高的带宽支持。在CPU端完成查询查找后，相关上下文再传递给GPU中的LLM进行响应生成。


在基于Intel Xeon CPU和CXL生态设备（如Micron CZ122、Astera Leo D5、Samsung CMM-D）的测试中，FAISS性能提升23%、Redis提升27%、Milvus提升17%，相较于仅使用DRAM的系统。


Intel持续推进CXL技术发展，所有Xeon 6700和6900系列处理器均支持CXL协议。Intel的增强功能“Flat Memory Mode”也为文档数据库带来显著优势，SAP对此表示支持。CXL Consortium互操作认证清单中已列出超过60款设备，表明AI工作负载相关的CXL生态系统正在走向成熟。

CXL的硬件视角

Andy Mills（SMART Modular Technologies）

Anil和Steve从系统层面深入介绍了软件、硬件与架构的结合。接下来我来讲讲CXL硬件的现状。2025年将是CXL从概念验证向落地部署过渡的关键一年。


AI扩展面临的主要瓶颈是内存容量。CPU受限于RDIMM插槽数，GPU受限于HBM容量。如果简单地扩展GPU或CPU，不仅增加网络负载，还大幅提升能耗。许多数据中心现在已经在规划以“吉瓦（GW）”级别为单位的部署。CXL可满足高性能、高容量的内存需求，同时降低功耗与散热负担。


在没有CXL的情况下，内存扩展受到RDIMM上限的限制。例如，一台典型的AMD服务器在每通道一条DIMM（1DPC）配置下，12通道使用256 GB RDIMM时，最大只能扩展至6 TB；而Intel SPR系统最多为8 TB。使用大容量DIMM的成本是非线性的，例如使用3D堆叠TSV技术的256 GB模块，其成本远高于64 GB或128 GB的单芯片DRAM。可选方案包括使用4路服务器实现NUMA架构，但这种方式价格昂贵；或者将数据溢出到SSD，这种方式会显著降低性能，无法满足实时AI的需求。


目前CXL的产品形态包括：

支持GPU级别服务器，配备PCIe x16插槽，插入CXL插件卡。例如，Penguin的一款服务器配置8个PCIe x16插槽，可插入8张SMART Modular的CXL插件卡，每卡支持8条64 GB CXL RDIMM，共可增加4 TB容量。结合AMD系统原有6 TB或Intel系统的8 TB，可实现总计22–24TB内存。此方案的权衡在于GPU与CXL插槽之间的配比。

新兴的E3.S服务器也值得关注，提供4~~8个CXL插槽，最高可增加8~~10 TB内存，适用于不需要GPU底座的小型部署。


主流OEM厂商如Dell也开始推出CXL预验证解决方案。例如，Dell的PowerEdge R770配合SMART Modular的CXL插件卡，可在2U服务器中提供1–2TB额外内存。

对于内存池化，CXL支持“直接连接”（本地）和“解耦部署”两种模式。

本地CXL配置更简单，使用插件卡即可实现；

解耦部署通过CXL PCIe线缆连接内存池化机箱，如Liquid的方案支持通过CXL 2.0交换机将10 TB内存共享给5台服务器。


未来还将推出基于硅光技术的HBM级别解耦内存，利用光纤代替数千根HBM信号线，实现高带宽、低功耗的数据访问。相关演示计划于2026年进行。

展望未来，CPU与GPU将共享内存，带宽达到HBM等级。基于硅光的解耦式架构可提供32 TB DDR5或HBM共享内存，CPU通过CXL协议访问，GPU通过原生HBM或UA-Link协议访问。这将极大降低数据移动开销，提升GPU在AI数据处理中的利用率。

Q&A

问题1：CXL交错内存与传统DRAM在功耗方面的对比？

Andy Mills：目前还没有具体的测试数据，但通过内存解耦可以减少系统中内存的过度配置，从而整体降低功耗。我们正进入评估这一节能效果的阶段，相关数据将会公布。

Anil Godbole：我们在测试中假设每个CXL模块功耗为25瓦，整体仍保持在CPU的TDP预算范围内，不需要降低频率。

问题2：GPU内存是否也可以分层，比如HBM、本地CXL、本地NVMe或网络NVMe？

Steve Scargall：可以。目前已有框架支持这种内存分层。例如，Nixel的KV-cache管理器已支持内存分层，我们正在将CXL集成为新的内存层级。在Linux 6.9中也实现了带权交错，将DRAM和CXL带宽整合，为LLM推理系统服务。敬请关注后续更新。


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
