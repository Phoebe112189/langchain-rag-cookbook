---
eid: dd835cf07fc96500e3c8292dbb4338f3de7d273c
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
《AI时代的以太网：应对大规模GPU集群网络挑战》Q&A


**参考阅读**：[AI时代的以太网：应对大规模GPU集群网络挑战](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501405&idx=1&sn=a94e83c024965ff7e78c32ada6101ad3&scene=21#wechat_redirect)

核心观点

*   **核心主题：**针对LLM训练，优化以太网以构建高效的AI/HPC网络基础设施。

*   **主要矛盾：**LLM训练对网络提出超高要求（高带宽、低延迟、抗丢包），传统以太网难以完全满足。

*   **解决方案（UET）：**通过一系列技术创新，改进以太网，使其更好地支持AI/HPC工作负载：


*   **网络拓扑优化：**从传统的CLOS拓扑发展到轨道优化拓扑（包括纯轨道拓扑），减少GPU间通信跳数，降低延迟。强调Scale-out架构中以太网的优势和挑战。

*   **拥塞控制和避免：**改进传统的DCQCN方案，采用数据包喷射、路径实时拥塞状态信息反馈、带内遥测（INT）、HPCC等技术，更有效地管理网络拥塞，提高链路利用率。

*   **快速丢包恢复：**使用选择性确认（SACK）和数据包修剪（Packet Trimming）技术，快速检测和重传丢失的数据包，减少延迟。

*   **回传拥塞缓解：**在交换机上进行网络内集合操作，减轻最后链路的负载。


**AI时代的以太网**

——应对大规模GPU集群网络挑战

Q&A


**问：设计和运营AI Scale-out网络时，最大的挑战是什么？**

答：设计和运营AI Scale-out网络时，最大的挑战是如何在大规模系统中实现低延迟和高带宽。AI工作负载，如训练大型神经网络，要求在成千上万的GPU或加速器之间进行快速、同步的数据传输。这需要专门的互连技术，如RDMA、InfiniBand或NVLink，以及优化的拓扑结构，如Fat-Tree（胖树）或Dragonfly，以减少通信延迟和瓶颈。

在确保可扩展性的同时保持良好的性能至关重要；随着系统的扩展，保持一致的吞吐量并减少拥堵变得越来越复杂。此外，确保容错能力、电力效率，并兼容快速发展的AI工作负载，也增加了运营的难度。

与标准数据中心网络不同，AI网络处理的是高强度的东西向流量模式，需要专门的基础设施。有效的软件集成用于调度和负载均衡同样至关重要。性能、成本和可靠性之间的平衡使得设计和管理AI Scale-out网络成为一个多面且富有挑战性的任务。

**问：关于AI Scale-out网络，最常见的误解是什么？**

答：关于AI Scale-out网络，最常见的误解是认为它们与标准的数据中心网络相同。实际上，AI网络是专为GPU之间高带宽、低延迟的东西向通信而设计的，这是训练和推理等工作负载所必需的。许多人认为仅仅增加带宽就能解决性能问题，但延迟、拥堵控制和拓扑优化等因素同样至关重要。

另一个误区是认为扩展（Scaling out）是简单的——如果不解决通信开销或负载均衡问题，单纯增加GPU往往会导致瓶颈。同样，很多人认为所有的AI工作负载都可以使用同一网络，忽视了训练和推理的需求差异。

AI网络也不是即插即用的；它们需要对硬件和软件进行广泛的调优，以实现最佳性能。

**问：你认为未来几年AI Scale-out网络将如何演进？**

答：未来，AI Scale-out网络将会更多地采用以太网技术。基于以太网的网络，结合像RoCE这样的技术，将继续发展，以提供大规模AI应用所需的低延迟和高带宽，尤其是在LLM训练和推理方面。

像以太网800GbE及更高速率的标准，将提供密集型、GPU密集型工作负载所需的吞吐量。先进的拥堵管理技术，如DCQCN、多路径、数据包修剪（Packet Trimming）等，将通过减少数据包丢失和延迟，提升基于以太网的网络性能。

以太网的成本效益、普及性及与混合环境的兼容性，将使其成为Scale-out网络在云端和本地部署中的关键推动力。

CXL在以太网上的融合，可能最终将实现内存池化和跨组件的共享内存访问，以支持LLM对内存日益增长的需求。

随着对规模扩展系统中以太网需求的增加，基于以太网的解决方案也将越来越重要。

**问：保持与最新趋势和发展的同步的最佳做法是什么？你能推荐一些额外的资源或阅读材料以供进一步学习吗？**

答：互联网上有很多论文和研究文章，其中一些已经列在本次网络研讨会的幻灯片中。关注Ultra Ethernet Consortium（超以太网联盟）和SNIA是了解与网络相关更新的最佳途径。

**问：NVLink是一个标准吗？**

答：NVLink不是一个开放标准。它是由NVIDIA开发的专有互连技术，旨在实现NVIDIA GPU之间，及在某些情况下，NVIDIA系统中GPU与CPU之间的高速、低延迟通信。

**问：集合（collections）和多播（multicast）有什么区别？**

答：很容易将集合和多播混淆，例如像广播（broadcast）这样的集合操作。然而，它们在原理上是不同的，针对不同的需求。集合是面向分布式计算的高层操作，而多播是低层的网络机制，用于高效的数据传输。

**问：启用节点1的GPU1 -> 节点2的GPU2 -> GPU网络 -> 节点2的GPU2的支持库/工具/内核模块是什么？这似乎涉及主机层面的知识，而不是TOR交换机层面的。**

答：是的，GPU消息的拓扑发现和最优路径路由依赖于主机软件，而不是TOR交换机。

GPU应用程序通常使用MPI API来实现集群节点之间的通信。这些MPI API通过GPU厂商提供的扩展库，了解GPU拓扑结构。

例如，NVIDIA的NCCL和AMD的RCCL库提供了通过XML文件（通过NCCL\_TOPO\_FILE或RCCL\_TOPO\_FILE）指定静态GPU拓扑的选项，该文件可以在初始化堆栈时加载。NVIDIA/AMD的MPI GPU感知库扩展将利用这些提供的拓扑信息，将消息发送到适当的GPU。

NCCL拓扑示例如下：\[https://github.com/nebius/nccl-topology/blob/main/nccl-topo-h100-v1.xml\]。

还有一些工具，如nvidia-smi/rocm-smi，用于初步的拓扑发现。MPI的自动拓扑检测和最优路径计算也可以作为GPU厂商CCL库的一部分提供。例如，NCCL通过读取主机的/sys目录，构建GPU/NIC的PCI拓扑来实现这一功能。


\---【本文完】\---

近期受欢迎的文章：

1.  [11位行业领袖展望2025：数据基础设施的关键趋势](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502075&idx=1&sn=687ae5c4707a4335fcf33e88f308b4df&scene=21#wechat_redirect)

2.  [深度洞察：AI时代半导体行业竞争格局、技术演进与市场趋势](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501949&idx=1&sn=b6249deb5ae2e6502dea1b0d1ca655ac&scene=21#wechat_redirect)

3.  [微软CEO纳德拉谈AI：从云计算到AI智能时代](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501769&idx=2&sn=0d83acaa88ca62a2e4022bed2ce22f0c&scene=21#wechat_redirect)

4.  [【Meta】Tectonic文件系统：超大规模下的效率优化（论文）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502103&idx=1&sn=e9aed5f2f0c6550197c9d0485b2bd4b5&scene=21#wechat_redirect)

5.  [简单性之道：Amazon复杂性管理的经验教训【Amazon CTO主题演讲】](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501573&idx=1&sn=38143d31fcfe88deeba667794872ea54&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
