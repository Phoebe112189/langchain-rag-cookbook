---
eid: d1abb0cc54ed32fd11eafa47d91aab95ae980651
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
CXL在AI时代扮演什么角色？取决于你问谁


在Nvidia举办的GTC 2024大会上，GPU与AI成为了讨论的焦点。然而，一项被部分人视为解决GPU瓶颈的潜在技术——CXL，却未能在大会上亮相。多年来，CXL被视为增加数据中心设备内存的一种方式，特别适用于加速器的GPU。但从今年的GTC大会来看，CXL在AI时代似乎并未受到足够的重视。

然而，在幕后，关于CXL在AI领域作用的讨论却更为复杂。一些人认为，鉴于Nvidia对此技术的支持力度不足，CXL在业界的讨论中地位有限。不过，也有其它公司，如内存软件供应商MemVerge、内存供应商Micron以及硬件供应商Supermicro等，坚信CXL能够发挥重要作用。

在GTC大会上，MemVerge、Micron和Supermicro展示了CXL如何帮助提升大型语言模型GPU的利用率，而无需增加额外的处理单元。CXL通过扩展GPU内存池，提高了高带宽内存的使用率，相较于增加更多GPU或HBM来扩展基础架构，成本更为低廉。然而，这种方案需要在性能上做出一定的权衡。

Nvidia则选择了不同的技术路径。这家GPU制造商采用了NVLink技术，这是一种专为GPU之间实现高带宽连接而设计的互连技术。尽管CXL提供了扩展处理器内存占用和内存池的通用能力，但在一些热门GPU中却未能得到应用。

在AI时代，CXL已“死”了吗？

CXL自2019年首次亮相以来，就被视为克服内存孤立和CPU内存限制的一种潜在方法。随着时间的推移，CXL的应用场景逐渐增多，这种互连技术现在能够在多个主机之间实现内存共享，并提供扩展带宽和设备功能的能力。

在最近举办的Memory Fabric Forum 2024会议上，MemVerge将CXL作为潜在的AI互连技术进行了重点展示，该技术能够连接计算、网络和存储。作为CXL联盟的成员之一，MemVerge在开发CXL应用场景方面发挥了关键作用，构建了相关的软件。

MemVerge的首席执行官范承工（Charles Fan）表示，传统数据中心布局或x86时代通常是通过以太网网络将x86 CPU服务器互连到存储。然而，在AI时代，我们可能会看到基于GPU的服务器通过HBM连接到存储，并可能使用NVLink或Ultra Ethernet作为GPU和内存池之间的互连技术。

“CXL同样可以成为AI互连技术的一部分，”范强调说。

不过，分析师Dylan Patel和Jeremie Eliahou Ontiveros认为，CXL不太可能跨界应用到AI领域。他们在一篇新文章中指出，尽管CXL对服务器整体而言具有潜在好处，但这些好处无法转化为Nvidia GPU的实际优势。原因在于Nvidia GPU的边缘区域（即用于连接的空间）有限，且Nvidia更倾向于使用自己的NVLink技术。

Patel和Ontiveros解释称，芯片的I/O位于芯片的边缘。根据他们的观察，Nvidia GPU的四个边缘中有两个专门用于HBM连接。这意味着只剩下两个边缘可供其它连接使用，因此Nvidia更可能选择自己的NVLink和NVLink-C2C（用于Grace CPU的互连技术），而非CXL。这两种协议均为Nvidia专有，相较于开放标准的CXL，它们提供了更高的带宽。

范表示，这种观点仅仅聚焦于AI工作负载中的GPU到GPU连接，但实际上CXL的功能更为广泛。

“GPU到GPU通信并非CXL标准的初衷或应用场景，”范说。相反，CXL主要用于解决带宽和容量的扩展问题。

Nvidia支持使用NVLink连接其它Nvidia GPU，以及使用PCIe连接其它设备，但PCIe协议同样适用于CXL，范指出。实际上，竞争对手GPU供应商AMD制造的芯片几乎完全依赖于PCIe。范预见，未来这两种互连技术可能会并存。

不止一种应用场景

Dragon Slayer Consulting总裁Marc Staimer也认同这一观点，他认为将焦点仅仅放在对生成式AI至关重要的GPU到GPU通信上，这样的范围过于狭窄，并不符合CXL技术的预期目标。

“CXL的目标远不止解决GPU问题，”他说。

Staimer指出，生成式AI包含两个主要方面。首先是训练，这需要高带宽，通常由GPU提供，以确保数据能够以最大速度并行读取。其次是推理，训练过的语言模型可能依赖于检索增强生成（RAG），这是一种AI框架，能够利用附加数据集来提高准确性。

其中一种RAG技术是向量数据库，它可以存储高维数据，如图像和文本，并能根据需要更新查询，无需额外训练。

“数据库在CPU和内存中运行，”他解释说，“内存越多，效果越好。”

范表示，CXL能够扩展内存占用，使整个向量数据库在内存中运行。将数据库置于内存中意味着无需访问存储即可检索数据，从而提高数据库速度。然而，他强调，尽管生成式AI在数据中心支出中只占一小部分，但CXL在扩展数据中心内存、降低成本和提高内存利用率方面有着更广泛的应用。

Patel和Ontiveros也认为，CXL在AI之外的内存扩展和内存池化方面同样具有价值，特别是能大幅提高DRAM利用率。他们写道，这些功能“有望为每个云服务提供商节省数十亿美元”。

不过，范认为，考虑到AI的快速发展和新应用场景的不断涌现，现在就排除CXL在AI工作负载中的可能性还为时过早。其中一个可能的应用场景是扩展GPU上的HBM池，以保持处理器的利用率。

HBM的扩展

HBM，即高带宽内存，是一种堆叠式同步动态随机存取存储器，通常连接到处理器、CPU、特定应用集成电路，或更常见的是连接到GPU，而不是通过旁边的通道。这种堆叠设计提升了带宽，同时降低了功耗。然而，HBM在容量上受限且成本高昂。鉴于AI对带宽的极高要求，以及HBM能提供的最高带宽，HBM逐渐受到更多关注。

但CXL能将GPU容量扩展到超出HBM的限制。在GTC大会上，MemVerge、Micron和Supermicro展示了CXL在克服AI中的内存墙问题上的潜力，即解决特定于GPU内存大小的内存传输容量和带宽限制的问题，范解释说。

“模型大小的增长以及GPU计算能力的提升已经超过了GPU内存的容量，”范指出。

一种解决方案是增加使用的GPU数量，但范指出，这样做既昂贵又依赖于当前需求较大的处理单元。另一种方法是利用CXL卸载或扩展内存，这样成本更低，且无需增加GPU或更密集的HBM。

虽然切换到速度较慢的CXL内存相比HBM会对性能产生一定影响，但范表示，MemVerge、Micron和Supermicro的组合技术显著提高了GPU利用率，从而加快任务完成速度。

值得注意的是，他们配置中的GPU使用的是GDDR6内存，而非HBM。尽管如此，MemVerge表示，内存扩展效果将保持一致。


\--【本文完】\---

近期受欢迎的文章：

1.  [【论文】基于设备端分析的CXL原生内存分级技术](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494786&idx=1&sn=ac82fcd781a9b4baf84e740d4a14291e&chksm=ce883789f9ffbe9fa271d2c2225a99b6b4893283e5e471bd001b0d6cf81626a8cb4501a315d1&scene=21#wechat_redirect)

2.  [在AI时代，CXL已死](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494403&idx=1&sn=04198c57e82164038cc238ef9468a8b3&chksm=ce883008f9ffb91e0cea938ad5433e6ee6f4d141cad5c17f394acf174ecd71d3cd8866cba437&scene=21#wechat_redirect)

3.  [【学术论文】利用CXL技术重构基于RDMA的内存解耦合](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493855&idx=1&sn=d07127c7ac1deaa42cd0b24c64c33e02&chksm=ce8833d4f9ffbac2b5aedfc0b63571ae292e1c7ed94070cfeb25c16fc96838ac9f89728827f1&scene=21#wechat_redirect)

4.  [Optane退出之后：新兴存储技术、CXL、UCIe Chiplet等（PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493007&idx=1&sn=fcf17b158b6f65a3d520374708e096c0&chksm=ce883e84f9ffb79205518664d7c385519cbf17956e2a23ddc1af3c73f7c07e162f303d0a136f&scene=21#wechat_redirect)

5.  [基于CXL的HPC和AI工作负载的内存解耦（PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247492694&idx=1&sn=308ad33fcd373e6f8dd5a5a8d4d1c7dc&chksm=ce883f5df9ffb64b425e39d3606ec4b7222580cadc9e48c4d7880c624b5de3b58e677bb4d9eb&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/关注领域）


[阅读原文](javascript:;)
