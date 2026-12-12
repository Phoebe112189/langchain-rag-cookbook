---
eid: 69355e2b74c9d3c2306f0598581161298bc0115b
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
Google展示其推理规模与实力
================


超大规模云服务商（Hyperscalers）的核心优势在于驱动规模化扩张并实现成本效益，从而使创新IT技术具备广泛部署的经济可行性。

Hyperscalers催生了诸多新技术，这些技术已成为商业互连网第二波和第三波浪潮的标志，其中许多创新源于Google。究其原因，Google是最早实现超大规模运营的公司，作为先行者，它最早遭遇并解决了相应的技术挑战。

Google的基础技术奠基

Google发明了“BackRub”这一基于反向链接的搜索引擎模型，它彻底改变了互连网格局，并成为二十多年来的事实标准。随后，公司于2003年推出Google File System (GFS)，并在2004年提出了MapReduce方法，用于对大数据进行分布式存储和并行处理。（MapReduce的理念被业界效仿，并以Hadoop的形式实现商业化推广。）

同时，Google创建、使用并演进了Borg和Omega集群资源管理与容器编排系统，这些系统于2014年被Google部分开源为Kubernetes。在大规模数据管理与处理方面，Google相继在2006年创建了Bigtable NoSQL数据库；2010年创建了Dremel和BigQuery关系型数据库，以及全球规模的Colossus（GFS的继任者）；并于2012年构建了在其上运行的Spanner分布式关系数据库层。2014年，Google推出了Dataflow，作为MapReduce的补充（侧重流式计算而非批处理）。

至关重要的是，该公司还自研了张量处理单元(TPU)，专门用于AI模型的训练和推理，并发明和改进了Transformer大型语言模型，使其成为生成式AI(GenAI)革命的核心驱动力。


模型推理吞吐量的指数级增长

在万物皆可AI、AI无处不在的时代，Google已将BigQuery确立为数据平台的核心枢纽，为Gemini和Gemma Transformer模型提供数据供给。这些模型不仅供内部应用使用，也通过API接口服务于Google Cloud客户。模型的训练和推理都依赖于Google规模极为可观的TPU集群。


可以明显看出，Google所有产品提供的模型推理吞吐量呈现出指数级增长的态势。我们已将Google的推理速率数据放置于对应的月份标签上方；原始图表将其向左偏移，虽然有利于图表格式，但可能牺牲了数据的精确对齐。同时，我们用红色斜体标注了推理速率发生显著变化的数据点。

推理token速率在2024年8月出现拐点向上，当时估算达到每月25万亿token，随后在2024年12月再次斜率增大，达到每月160万亿token。到2025年2月，Google应用中的token速率开始飙升，维持在每月160万亿token，随后在2025年4月变得更陡峭，超过每秒480万亿token。从2024年4月的9.7万亿token速率，到2025年4月增长了49.5倍。如此迅猛的增长速度，无疑将对任何业务模型及其IT基础设施集群构成巨大的性能和成本压力。我们推测，考虑到其加速趋势，Google应用的内部推理速率在8月份可能更接近每月1460万亿token。

要估算支撑如此高吞吐量所需的TPU数量难度较大，因为我们缺乏关于文本、视频或图像数据的上下文生成以及所用模型架构的详细信息。在MLPerf推理测试中，一个“Trillium”TPU v6e在Llama 2 70B模型上约能生成800 token/秒。这大致相当于每个Trillium TPU每月约2.07亿token。假设Llama 2 70B是唯一模型且MLPerf数据中心推理是唯一工作负载，那么8月份的推理需求将相当于704090个Trillium等效单元。Google的集群中仍包含TPU v5和TPU v5e设备，同时也在持续部署其新型“Ironwood”TPU v7p机器。


Ironwood系统与OCS互连技术

Google AI和计算基础设施总经理Mark Lohmeyer并未透露太多关于Ironwood系统的最新信息，但确实分享了一些引人深思的观点。首先，除了对JAX AI框架的既有支持外，TPU现已支持原生PyTorch。Google AI研究人员似乎倾向于使用JAX而非TensorFlow（据我们了解，TensorFlow目前仍支撑着Google绝大多数生产级工作负载）。JAX是一个基于Python的AI框架，由Google、Nvidia等公司共同开发。

关键参数显示，Ironwood的峰值浮点运算能力是其最终将取代的Trillium系统的5倍，高带宽内存(HBM)容量达到6倍。更重要的是，一个采用Google独有的光电路交换(Optical Circuit Switch, OCS)互连技术构建的Ironwood集群，可将9216个Ironwood TPU与总计1.77 PB的HBM内存容量整合起来，用于训练和推理工作负载。这使得基于144个“Blackwell”GPU芯片的机架级Nvidia系统（总计20.7 TB的HBM容量）都相形见绌。（相比之下，AMD或Intel仍局限于八路节点架构。）

Lohmeyer解释称，OCS互连具备动态重构能力，并能实现在TPU节点故障时进行故障修复，而无需中断整个训练或推理任务。后一点对于大规模、长时间运行的AI工作负载至关重要。

液冷基础设施与AI超级计算机


液冷技术同样是关键所在，Lohmeyer在主题演讲中对此进行了阐述：“Google自2014年以来便致力于液冷技术的研究，”他解释道。“我们目前已迭代至第五代冷却液分配单元(CDU)，并计划于今年晚些时候将该规范贡献给开放计算项目(OCP)。为了让各位对规模有所感知，截至2024年，我们的总液冷容量已达到约1吉瓦(GW)，这超出了当时任何其他AI集群总容量的70倍。我们最初为TPU设计并部署了这一系统，现在正将它推广至GPU平台。”

Google在其大多数内部工作负载中可能优先使用TPU，但作为云计算服务商，它也必须拥有大规模GPU加速系统集群，特别是业界标准的Nvidia GPU集群。Google将其在Google Cloud上实现的计算、网络和存储混合架构定义为“AI超级计算机”，并指出Google Cloud目前提供基于Blackwell RTX 6000 Pro(G4)的计算实例，以及八路B200节点(A4)和72路B200机架级节点(A4X)。GB300 NVL72是专为降低推理成本而设计的，但目前尚未出现在Google Cloud的实例清单中。Nvidia的Dynamo推理应用已被纳入Google Cloud自定义推理栈的可选组件。

GKE推理栈与优化

我们倾向于认为Google更青睐于使用其自研的推理栈，该推理栈的架构如下所示：


GKE是Google Cloud上的托管式Kubernetes容器服务，类似于其内部使用的Borg和Omega集群控制器。vLLM是该推理栈的核心组件。服务后端引入了一个名为Anywhere Cache的新型闪存缓存服务，它作为统一前端，对接Google的各类存储服务。Anywhere Cache可以将云区域内的读取延迟降低70%，在跨多区域场景下降低96%，并有助于降低网络传输成本。Managed Lustre服务则是一个高性能并行文件系统，用于将数据高效地输入到GPU和TPU集群。

GKE Inference Gateway是一个新组件，它集成了AI驱动的负载均衡和路由机制，用于将推理请求分发到计算资源池。其核心理念是最小化请求排队时间，从而提高资源利用率。该网关将预填充(prefill)上下文处理阶段与解码(decode)查询响应阶段进行解耦，从而可以在针对各自任务优化的计算引擎上执行这些任务。


为了帮助客户精确配置推理硬件和软件栈的各个组件，Google开发了GKE推理快速启动工具(GKE Inference Quickstart)，该工具现已普遍可用。Lohmeyer表示，综合来看，Google Cloud上的客户可以实现推理延迟降低高达96%，吞吐量提高40%，以及单位Token的消耗或输出成本降低高达30%。


Lohmeyer还展示了另一项名为推测解码(speculative decoding)的技术，旨在提升其Gemini模型的性能，并能将能耗降低约33倍。在当前的成本结构下，所有这些百分比都意味着实实在在的经济价值，而这33倍的能效提升潜力是极其巨大的，因为功耗预算与推理服务行业的利润率呈反向关系。


\----------

参考资料：Morgan, T. P. (2025, September 17). Google Shows Off Its Inference Scale And Prowess. The Next Platform. https://www.nextplatform.com/2025/09/17/google-shows-off-its-inference-scale-and-prowess/


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
