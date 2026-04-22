---
eid: 68b6b4a6b4372c390cc797e6dc6323ed6eaea800
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
NVIDIA GTC 2024 存储相关信息摘要
========================


NVIDIA推出了面向企业级的生成式AI微服务，企业可以利用这些微服务在自有平台上轻松创建和部署定制应用程序。这一云原生微服务目录基于NVIDIA CUDA软件构建，其中包含了用于优化众多NVIDIA及其合作伙伴生态系统中流行AI模型推理的NIM微服务。

NIM微服务提供由NVIDIA推理软件驱动的预构建容器，包括Triton推理服务器和TensorRT-LLM，旨在帮助开发人员大幅缩短部署时间。它们为语言、语音和药物发现等领域提供了行业标准的API，使开发人员能够利用托管在自有基础架构中的专有数据构建AI应用程序。客户将能够从Amazon SageMaker、Google Kubernetes Engine和Microsoft Azure AI等平台上轻松访问NIM微服务，并与Deepset、LangChain和LlamaIndex等热门AI框架实现集成。

目前，Box、Cloudera、Cohesity、Datastax、Dropbox、NetApp和Snowflake正与NVIDIA微服务展开合作，旨在帮助客户优化RAG管道，并将他们的专有数据整合到生成式AI应用程序中。

此外，NVIDIA的加速软件开发工具包、库和工具现已作为CUDA-X微服务提供，用于检索增强生成（RAG）、防护栏、数据处理、HPC等功能。同时，NVIDIA还宣布了众多医疗保健相关的NIM和CUDA-X微服务。

\------

NVIDIA已推出OVX计算系统的存储合作伙伴验证计划。这些OVX服务器装备了L40S GPU，并集成了带有Quantum-2 InfiniBand或Spectrum-X以太网网络的AI Enterprise软件，同时配备了BlueField-3 DPUs。它们针对生成式AI工作负载进行了优化，包括培训小型LLM（如Llama 2 7B或70B）、微调现有模型以及进行高吞吐量和低延迟的推理。

目前，经过认证的NVIDIA OVX服务器已面向客户开放，GIGABYTE、HPE和联想均提供购买服务。

该验证计划为合作伙伴提供了一个标准化的流程，用于验证其存储设备。合作伙伴可以使用相同的框架和测试来验证DGX BasePOD参考架构所需的存储验证框架和测试。每次测试都会多次运行以确保结果的准确性并收集所需数据，随后由NVIDIA工程团队进行审计，以判断存储系统是否通过验证。首批经过验证的OVX存储合作伙伴包括DDN、Dell （PowerScale）、NetApp、Pure Storage和WEKA。

**Cohesity**

Cohesity宣布与NVIDIA合作，将其Gaia生成式AI软件集成到NVIDIA的NIM微服务中。同时，Gaia将与NVIDIA的AI Enterprise软件集成。此外，NVIDIA还对Cohesity进行了投资。

此次合作将为Gaia的用户带来以下价值：

*   基于客户数据的特定领域和高性能的生成式AI模型，使用NVIDIA NIM进行管理。客户可以使用其数据微调大型语言模型，使其适应其自身需求。

*   提供了一种工具，允许用户通过生成式AI助手查询数据，从而轻松获取关于数据的深刻洞见，包括部署、配置信息以及安全等方面的内容。

*   Cohesity的辅助数据将助力用户构建基于自身数据的生成式AI应用程序，进一步提供基于用户数据的个性化洞见。

*   将NVIDIA NIM用于数据备份和存档，应用生成式AI智能。


**Hyve**

TD SYNNEX的Hyve硬件建设业务部门在NVIDIA GTC大会上宣布了一系列专为AI生命周期打造的定制产品。

具体包括：

*   NVIDIA MGX / OCP DC-MHS 2U 针对边缘优化的计算、存储与耐用系列产品

*   OAM-UBB 4U可扩展的HPC-AI参考平台

*   下一代针对AI优化型ORv3液冷机箱

*   多款1U液冷推理平台


**Kinetica**

实时流分析数据仓库厂商Kinetica已将ChatGPT集成到其产品中，并正在添加实时RAG能力，该功能基于NVIDIA的NeMo Retriever微服务以及使用NVIDIA RAPIDS RAFT技术的低延迟向量搜索。Kinetica还构建了本地数据库对象，使用户能够为企业数据定义语义上下文。这些对象使得LLM能够以上下文感知的方式理解与数据库交互所需的参考上下文。Kinetica提供的所有生成式AI功能都已通过关系SQL API和LangChain插件向开发人员公开。

Kinetica宣称，其实时生成式AI产品在向量可供查询之前消除了重新索引的要求。此外，据称它可以根据VectorDBBench基准测试比之前未具名的市场领导者更快地摄取向量嵌入，速度提高了5倍。

**联想**

联想与NVIDIA携手合作，推出了混合AI系统，并已优化该系统以运行NVIDIA AI Enterprise软件，用于生产AI。目前，联想将向开发人员提供访问最新发布的NVIDIA微服务，包括NIM和NeMo Retriever。此外，联想还扩展了ThinkSystem AI系列，推出了两款专为提供大规模计算能力而设计的新款8路NVIDIA GPU系统。

这两款系统专为生成式AI、自然语言处理（NLP）和大型语言模型（LLM）开发而设计，支持HGX AI超级计算平台，其中包括H100和H200 Tensor Core GPU，以及Grace Blackwell GB200超级芯片。同时，还配备Quantum-X800 InfiniBand和Spectrum-X800以太网网络。新的联想ThinkSystem SR780a V3是一款采用联想Neptune液冷技术的5U系统。

联想宣称，它是从工作站到云端支持OVX系统和Omniverse开发平台的领先提供商。目前，联想正与NVIDIA合作，利用MGX模块化参考设计，更快速地构建加速模型。

**Pliops**

SSD控制器阵列初创公司Pliops与可组合性供应商Liqid携手合作，共同推出了一款加速的向量数据库产品，旨在提升性能、扩展容量并优化资源需求。Pliops方面表示，其XDP-AccelKV有效解决了GPU在性能和规模方面的问题，不仅突破了GPU内存壁垒，还消除了CPU作为存储IO协调瓶颈的难题。通过将快速存储扩展至HBM内存，XDP-AccelKV使得在单个GPU上运行TB级别的AI应用程序成为可能。该产品是XDP数据服务平台的重要组成部分，该平台基于Pliops的Extreme Data Processor（XDP）运行。

Pliops与Liqid的合作成果还体现在一款基于戴尔服务器的加速向量数据库产品上，该产品配备了Liqid的LQD450032TB PCIe 4.0 NVMe SSD（被形象地称为“蜜獾”），并由Pliops的XDP进行管理。Liqid的总裁、首席战略官兼联合创始人Sumit Puri对此表示：“我们很高兴与Pliops合作，利用他们的XDP-AccelKV加速解决方案，成功解决了运行RAG应用程序和向量数据库时面临的关键挑战。”

**Snowflake**

Snowflake与NVIDIA共同宣布，双方将扩大合作范围，把NVIDIA的AI产品集成到Snowflake的数据仓库中。NVIDIA的加速计算技术为Snowflake的多款AI产品提供了强大的驱动力，包括：

*   Snowpark容器服务

*   Snowflake Cortex LLM 函数（公开预览）

*   Snowflake Copilot（私有预览）

*   Document AI（私有预览）


**其它信息**

根据GTC的公告，我们已经更新了关于供应商GPUDirect文件访问性能的表格。


新绘制的图表更直观地展现了各供应商之间的相对位置。


在比较中，DDN、华为、IBM、VAST Data和WEKA等供应商表现出色，而Dell（PowerScale）、NetApp和Pure Storage等则稍显逊色，两者之间的性能差异一目了然。为了更清晰地展现这种差异，我们重新绘制了图表，以显示每个机架单元的性能密度。

值得注意的是，目前ESG、Forrester、Futurum、Gartner和IDC等分析或咨询机构尚未发布关于供应商GPUDirect性能的相关研究。这意味着目前尚缺乏权威的外部验证来支持这些结果。

\-----

Source:Chris Mellor; Nvidia GTC storage news roundup; March 19, 2024


\---【本文完】\---

近期受欢迎的文章：

1.  [AMD携手Broadcom，PCIe Gen7交换机与AFL技术，剑指NVIDIA NVLink](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494231&idx=2&sn=b91a3043bc7a754d07f281106fcdae79&chksm=ce88315cf9ffb84a4a00fe591747dd53e5e6cb1b2a7da2b4702f3db2eae3754f34d9acfec1fd&scene=21#wechat_redirect)

2.  [AI浪潮终于开始惠及戴尔和HPE](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494164&idx=1&sn=4209455cb667513f29c4a3644537b5aa&chksm=ce88311ff9ffb8093ef56b7bc63e1c1de40e754046aca6faba50bd999eeb614f24f96aafde49&scene=21#wechat_redirect)

3.  [存储为何对AI至关重要 - Solidigm](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494214&idx=1&sn=8f2411ad6bac0b94f7b5f570043a7fc8&chksm=ce88314df9ffb85bfd45d567b275b67ac44f298b0e5a07d6cc595a1338ee71376b30c11d6fca&scene=21#wechat_redirect)

4.  [AI的未来需要以太网（超级以太网）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493980&idx=1&sn=2b373130f15462e744140f2a514f08d2&chksm=ce883257f9ffbb410f9fc1644e3c971220aa8fa4575bbe8371003bd70a006f0b548152f7c632&scene=21#wechat_redirect)

5.  [【学术论文】利用CXL技术重构基于RDMA的内存解耦合](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493855&idx=1&sn=d07127c7ac1deaa42cd0b24c64c33e02&chksm=ce8833d4f9ffbac2b5aedfc0b63571ae292e1c7ed94070cfeb25c16fc96838ac9f89728827f1&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/关注领域）


[阅读原文](javascript:;)
