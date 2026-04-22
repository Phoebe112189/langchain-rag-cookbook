---
eid: 2c0ea9c960db612f7b48e1fec4d0c0db256a52be
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
加速GPU环境下的存储IO（57页PPT）


存储IO正逐渐成为瓶颈，特别是对于由GPU加速的新一代基于人工智能的工作负载。

本文概述了关键趋势，提供了有效的解决方案，并展示了应用性能的显著提升。此外，介绍具有创新性和挑战性的应用，与具有表征能力的存储供应商合作，以及在GPU加速的存储和更高安全性方面提供新解决方案的专业人士。

加速器需要处理大量数据，但性能常常受到IO存储瓶颈的限制，其中也涉及到与CPU的协同工作。存储IO的创新不仅突破了传统的CPU数据路径，还引入了GPU启动的IO技术。如今，GPU已被广泛用于处理敏感的多租户环境和个性化数据。一系列全新的解决方案正不断涌现，旨在解决数据中心面临的最大安全隐患：不安全的存储问题。

**目录**

*   **GPUDirect Storage (GDS)**


*   GDS背景

*   合作伙伴生态系统

*   样例应用和加速效果


*   IBM/Oracle - 基于OCI

*   MONAI

*   Parabricks

*   基准测试

*   Legate/HDF5


*   **安全性**


*   问题

*   Virtiofs

*   内存密钥服务

*   合作伙伴移植到Grace、BlueField-3 DPU


*   DDN

*   IBM

*   VAST Data

*   WEKA


*   **可扩展的加速数据访问（SCADA）**


*   动机

*   技术

*   利用Micron的大型加速器内存（BaM）


**介绍**


**关注的问题**

*   存储IO性能的关键性

*   直接到GPU与通过回弹缓冲区（bounce buffer）

*   安全性

*   启动与触发


**存储IO性能的关键性**

*   加速存储IO只有在性能成为关键因素时才会发挥其作用


*   GPUDirect Storage（GDS）实现了在存储和GPU之间的直接传输，无需CPU回弹缓冲区


*   视频 > 图像 > 文本

*   人工智能示例


*   COSMOFLOW训练 - 浅层模型 - 在带有GDS的DGX A100上提高了1.2倍

*   DeepCAM训练 - 深度模型没有GDS加速

*   DeepCAM推理 - 在DGX A100上提高了1.3倍

*   LLM基础训练 - 计算是N随问题规模增大 -> 不是存储IO受限


**直接到GPU与通过回弹缓冲区**

*   在PCIe开关缓解带宽瓶颈时，GDS改善最为显著；还降低了CPU使用率和延迟


**安全性**

*   由可信基础设施启用的控制路径；不受限制的数据路径（RDMA）


**触发与启动**

*   渐进自治以避免协调瓶颈

*   GPUDirect 异步内核启动存储提供最低开销、最高并行度


**GPUDirect Storage**


**问题**

*   虚拟文件系统处理超出本地CPU空间的地址

*   当今的Linux虚拟文件系统（VFS）依赖于具有引用物理分配的CPU内存的struct page

*   没有这个，系统将会发生内核崩溃


**临时解决方案**

*   利用地址替代和影子缓冲区（shadow buffer）的方式实现的GPUDirect Storage

*   Upstream标准Linux（GPL）解决方案，没有针对NV的特定补丁，正在积极开发中


**当前支持GDS的存储合作伙伴**

*   文件系统合作伙伴生态系统正在根据客户需求进行扩大


**cuFile API的好处**

*   cuFile API的好处在于完整的Linux OS支持下不会消失

*   平台不可知性，例如拓扑结构、亲和性、各种内存分配器

*   最大程度地利用CUDA功能，例如内存分配器、流等

*   异步性：在CUDA流与线程中，未来：CUDA图

*   批处理：减少开销，透明地利用更多线程，混合读和写

*   安全性

*   更多特性即将推出


**GPUDirect Storage加速**

*   通过逐步实现自主性以避免协调瓶颈


**DeepCam 推理基准测试**

*   OCI中的IBM存储规模配置，BM.GPU4.8：3个节点，每个节点有8个A100 40GB GPU，16x100 Gbps RoCE，4个NVMes。

*   峰值吞吐量：读70GB/s，写30GB/s，共3个节点


**医疗保健：将GDS集成到MONAI中的医疗人工智能中**


**基因组学：在NVIDIA Parabricks加速工具中使用GDS**

*   最流行的基因组工具，fq2bam：处理来自仪器的原始序列文件（FASTQ文件），将读取与参考基因组对齐，进行后处理，并对结果进行排序

*   输出是每次运行在几十GB到几百GB的压缩数据（BAM文件）

*   GDS被集成到最终阶段，用于在GPU上进行数据处理和压缩（使用nvCOMP）后加速写入


**基准测试**

*   衡量存储系统在不同工作负载下的性能

*   核心基准测试 IOR/MDTest MDWorkbench 支持GPUDirect Storage


*   通常，IO是在客户端NIC和（主机）内存之间完成的

*   GPUDirect Storage：IO在客户端NIC和GPU内存之间完成


*   我们可以选择在GPU/CPU上创建/验证数据缓冲区和模式

*   额外标志：allocateBufferOnGPU = MODE

*   启用 GPUDirect Storage：--gpuDirect


*   必须：POSIX O\_Direct


*   GPUDirect Storage 支持不对齐块（有性能惩罚）

*   限制：目前仅支持时间戳模式的验证


**扩展模式**

*   并行分支还包括 mode=extended 选项

*   引入新的操作，如并行：


*   IOR 简单写（20%）

*   RND 1MB 读（40%）

*   MDWorkbench（40%）


*   以及随机 4k/1MiB 写/读


**初步结果**

*   数字表示模式

*   GPUDirect Storage 打开/关闭

*   在 Grete 上由单个节点使用


*   9个进程，3个GPU

*   https://www.top500.org/system/180092/

*   AMD EPYC 7513 32C

*   InfiniBand HDR

*   A100 SXM4 80GB

*   DDN Lustre 130 TiB

*   NVMe


*   数字无关紧要


*   只是想展示它可以工作

*   以及它的外观


**下一步**

*   访问我们：https://io500.org/

*   我们需要您的帮助！


*   请在您的系统上测试这些功能

*   如果有任何问题 --> 打开一个


*   准备工作：


*   git clone https://github.com/IO500/io500

*   git checkout phase concurrent

*   在 prepare.sh 中设置 IOR\_HASH=db3c6fb

*   确保您还可以使用 CUDA


**Legate + HDF5：加速 SLAC LCLS NumPy 分析**

*   由 Seshu Yamajala 提出，于2023年在SSRL/LCLS用户大会上展示

*   动机：


*   LCLS 实验结果存储在HDF5文件中，用于离线分析

*   预计大小将超出单节点系统的能力


*   演示应用：


*   透射X 线吸收光谱数据集（272GB 的 HDF5 文件）

*   分析脚本使用NumPy绘制不同探测器的能量和强度

*   脚本经过最小更改移植到cuNumeric，允许我们在多个GPU节点上运行

*   从仅CPU集群迁移到4个Perlmutter节点

*   将计算时间从183秒（运行时间的 44%）减少到8秒（运行时间的 6%）

*   数据加载现在是瓶颈（运行时间的 63%）

*   正在探索与GDS集成以减少分布式I/O时间

*   https://nv legate.github.io/legate.core/README.html


**Legate、HDF5/KvikIO、GDS**

*   Legate与KvikIO读取Zarr文件正常运行

*   带有GDS的HDF5可用。正在进行将Legate与启用GDS的HDF5连接的工作。


**安全性**


**安全性 - 动机**

*   问题：在某些情况下，数据无法匿名化，例如头部的磁共振图像

*   示例：引入不对称性时，例如去面部化，一些基于机器学习的方法会出现问题

*   解决方案：HPC系统需要额外加固，以支持这种临床应用场景

*   当前做法：在Göttingen，医院患者的头部磁共振图像可以在GWDG的HPC系统上的安全分区上进行处理，其中计算节点高度隔离

*   展望：我们希望保护存储系统，免受安全漏洞甚至根用户的影响


**使用更安全的代理**

*   由可信基础设施启用的控制路径，不受限制的数据路径（RDMA）


**攻击**

*   通过在不受信任的主机和后端filer之间放置代理代理来缓解


**第一个解决方案：virtiofs**

*   将对文件系统堆栈的影响降到最低；拦截与filer的交互


**回弹缓冲区（bounce buffer）问题**

*   在DPU上的回弹缓冲区成为RDMA目标，需要额外的跳转到主机

*   VFS需要本地地址

*   需要在DPU代理中使用回弹缓冲区

*   带宽影响：系统缓存中的争用

*   延迟影响：存储和转发，中断

*   CPU利用率的影响：主机轮询


**零拷贝解决方案**

*   利用现有的GDS shadowing、缓冲区管理，提供rkey

*   扩展以启用从DPU代理请求带有xvgmi密钥的RDMA，管理成为每个缓冲区


**安全性考虑**

*   利用现有的GDS shadowing、缓冲区管理，提供rkey

*   扩展以启用从DPU代理请求带有xvgmi密钥的RDMA，管理成为每个缓冲区

*   中性可信的密钥服务，为存储驱动程序/后端filer提供每个缓冲区的保护

*   为跨CPU或GPU上的特定主机缓冲区跨足交易提供密钥

*   完成在主机和DPU代理上关联启用零拷贝RDMA的mkeys的工作


**三重防线保护**

*   中性、受信任的方，表面积最小

*   中性可信的密钥服务，为存储驱动程序/后端filer提供每个缓冲区的保护

*   为跨CPU或GPU上的特定主机缓冲区跨足交易提供密钥

*   完成在主机和DPU代理上关联启用零拷贝RDMA的mkeys的工作


**迈向这一解决方案的步骤：NVIDIA的基础设施**

*   NVIDIA正在进行积极的研究与开发项目，以实现使用virtiofs将文件系统请求从不受信任的主机传递到DPU


*   调用GDS的cuFile API，而不是直接通过VFS

*   扩展GDS实现以处理主机地址和mkeys

*   提供mkey服务


*   敬请期待更多关于进展和合作伙伴关系的公告！


**迈向这一解决方案的步骤：合作伙伴**

*   做好准备


*   启用GPUDirect Storage

*   移植到Arm架构，例如Ampere Systems Altra；NVIDIA Grace、Grace-Hopper

*   移植到NVIDIA Bluefield DPU-轻量资源

*   让mkey服务在连接创建时提供RDMA信息，例如对于lnet、NFS


**进展**

*   存储合作伙伴正在追求这些步骤，并取得了一些初步进展

*   现在，请听一听一些存储合作伙伴的发言，按字母顺序排列

*   在早期工作中，他们已经开始评估


*   是否可以在Grace和Bluefield 3上运行文件系统客户端

*   是否可以在Grace上运行服务器

*   是否准备好在Grace Hopper上使用GDS


*   需要特殊支持以支持64KB页面内的4KB块


*   一些供应商已经开始添加该支持


*   其它一些根本不支持64KB页面


**IBM Storage Scale基于Arm平台**

*   发布为技术预览

*   IBM Storage Scale 5.1.9（于2023年11月3日发布）


*   支持 aarch64

*   Armv8.2-A（及更高）指令集

*   操作系统：RHEL 9.2

*   当前支持：计算客户端、集群成员

*   在初步实验中，看到了非常有希望的性能

*   有关技术预览的详细信息：https://www.ibm.com/support/pages/node/7066226

*   路线图计划：IO服务器具有出色的内存带宽、效率


*   动机


*   Arm处理器在HPC和AI/ML中越来越受欢迎

*   NVIDIA专注于搭载Grace CPU和DPU的Arm技术

*   Arm平台在欧洲HPC中心（欧洲ExaScale超级计算机）尤为战略


**NVIDIA与IBM合作支持Grace Hopper和DPU**

*   工作正在进行中


*   NVIDIA Grace Hopper


*   扩展性arch64在Grace Hopper上运行

*   操作系统：Ubuntu 22.04.3

*   内核 6.2.01009nvidia64k


*   带有GDS的NVIDIA Grace Hopper


*   即将推出


*   研究中


*   NVIDIA BlueField3


*   扩展性arch64在BlueField3上运行

*   卸载文件系统客户端

*   零信任环境


**WEKA客户端在Bluefield3上的测试**

*   在一个运行多个WEKA容器的服务器上执行测试，模拟多个WEKA服务器

*   WEKA客户端在Bluefield 3 DPU上运行，并挂载WEKA命名空间


*   结果


*   测试表明，WEKA客户端在Bluefield 3 DPU上成功运行，并访问WEKA命名空间

*   将WEKA客户端与计算分离，以便在DPU（非CPU周期）上访问


可扩展的加速数据访问（SCADA）


**新的问题类别**

*   如果不能再使用ld/st，那么新的API是什么？

*   我们如何通过PCIe引脚最有效地传递请求/响应？

*   访问是由GPU启动的


*   GPUDirect异步内核启用存储

*   示例：使用节点数据进行图遍历


*   巨大的数据集，无法通过ld/st达到


*   规模化的错误处理是有问题的


*   大量的访问，每个线程1次以上

*   细粒度


**激发SCADA的新兴应用领域**

*   应用


*   图神经网络（GNN）-特征存储


*   实体和关系的高价值嵌入

*   推荐和恶意行为检测系统的关键部分

*   GNN相对于其它嵌入类型提高了准确性


*   矢量搜索/vectorDB-矢量存储


*   为兆令牌LLM的基础训练做数据去重

*   Nemo数据策划者


*   LLM微调与GNN嵌入的关键值服务获益于庞大的键值服务

*   在cuGraph中提供的图分析：


*   巨大图上的个性化PageRank、社区检测

*   用于GNN模型的分布式采样和分区


*   常见需求：简化大于主机+设备物理内存的数据集的简单管理


*   避免内存溢出错误

*   通常需要在集群中的多个节点之间进行缓存、分区和通信

*   除非有一个共同的解决方案，否则每个应用程序都需要重新创建


**重新思考现代数据中心的接口**

*   独立于规模的内存访问的单一API


*   无需担心管理内存溢出

*   透明地扩展数据集大小和计算集群大小


*   启用“无服务器访问”是现代数据中心的方式


*   将数据存储在何处/如何存储的详细信息交给底层

*   数据平台工具可以管理策划、局部性、分片、分段


*   低级接口使应用层保持不变

*   对于计算复杂性较低的应用，从购买GPU用于其HBM转而使用廉价的NVMe（基本上低TCO）


**应用层分层示例**

*   通过现有堆栈提供新功能

*   cuGraph服务实现更改，应用程序不变

*   现在，训练可以独立于数据大小、训练服务器数量或目标推断系统进行

*   无需管理内存系统、缓存、分区，对于规模化的GNN训练而言，维护性有了很大的提高


**支持GPU的存储架构**

*   从根本上消除CPU作为存储I/O的瓶颈

*   请求、启动、服务和消耗都在GPU上进行

*   GDAKI存储使存储I/O访问由GPU启动和触发

*   是Magnum IO的一个关键支柱：灵活的抽象


**SCADA：一个研究原型**

*   准备试验集成到生产堆栈中

*   是早期OSS学术原型的后续


*   BaM（大规模加速内存）

*   “BaM系统架构中的GPU-启动按需高吞吐量存储访问”，ASPLOS 2023：https://doi.org/10.1145/3575693.3575748


*   目前是一个功能原型


*   集成到cuGraph的Conda软件包管理器中


*   基于mdspan数组样式抽象的模板化C++标头库

*   GPU缓存聚合到更少的IO

*   优化存储队列交互，以支持>10K GPU线程


**性能结果**

*   平衡的端到端系统与最佳吞吐量相匹配

*   数据查找加速通过减少IO瓶颈到（特征）数据


*   透明数据重用的好处：缓存带宽（400-600GB/s）>>PCIe到GPU的带宽（24GB/s）

*   IO处理（48MIOPs）跟上PCIe饱和的NVMe IOPs率（648M IOPs）


*   GPU对延迟容忍-硬件上下文切换覆盖了缺失的延迟


**NVIDIA 大型加速器内存（BaM）**

*   DGX A100 GPU，1 8x Micron 9400 MAX 6.4TB NVMe

*   UIUC-NVIDIA 大型加速器内存替代了NVMe驱动程序，使GPU能够启动与NVMe之间的IO传输


*   ~6 百万操作 / 每秒 25GB（4KB 随机读取）

*   0 CPU 利用率


*   使用像 FIO 使用 libaio 这样的测试工具，至少需要 16 个 CPU 核心来推送这么多的 IO


*   应用场景:


*   AI 训练：大型语言模型、推荐模型、图神经网络


*   非常小的随机 IO


*   存储考虑/目标:


*   饱和 Gen5/6x4 的 4KB 随机读

*   大量的 IO 队列对

*   SR-IOV：每个虚拟功能8-16个命名空间


*   BaM NVMe 块基准


*   微基准测试以通过BaM子系统推送存储。

*   扩展GPU对4KB存储设备的请求，并测试每秒操作数和总带宽在4KB传输中的表现


**NVIDIA GPU 启动的直接存储（GIDS）数据加载器-图神经网络（GNN）训练**

*   伊利诺伊州图形基准


*   大型 GNN 数据集，用于在现实环境中测试训练


*   使用 IGB-Heterogenous Full 2.28 TB


*   https://github.com/IllinoisGraphBenchmark/IGB 数据集


*   系统测试配置:


*   Supermicro AS 4124GS


*   2xAMD EPYC 7702（64 核）CPU

*   1TB Micron DDR4 3200MHz 内存

*   1x NVIDIA A100 GPU（80GB）

*   4x Micron 9400 MAX 6.4TB NVMe


*   数据加载器:


*   基准 - Deep Graph Library (DGL) 数据加载器


*   使用内存映射访问Micron 9400 MAX上的大型数据集

*   CPU 软件栈效率低下


*   GIDS - GPU 启动的直接存储数据加载器


*   直接 GPU 访问 SSD，绕过 CPU 软件栈，利用BaM

*   饱和 NVIDIA A100 GPU 的 PCIe 带宽

*   使用4个 Micron 9400 比基准版本快75倍的E2E训练时间。

*   使用4个 Micron 9400 比基准版本快132倍的特征聚合。


**倡议行动**

*   存储供应商


*   支持更高IOPs的更细粒度事务


*   文件系统供应商


*   参与实施和展示安全存储


*   用户


*   分享对于计算机内存无法容纳的更多数据容量的需求

*   指定感兴趣的服务类型，例如数组、交换、键值、VectorDB、数据框？

*   为DPU进行移植并进行优化，以确保安全性

*   尝试异步接口，与我们一起使用CUDA图


*   研究人员/基准测试人员


*   使用GPU尝试并扩展IOR、MDTest、MDWorkbench


\---【本文完】\---

近期受欢迎的文章：

1.  [选择适合LLM推理和训练的GPU](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247492213&idx=2&sn=c431216a1f3380af19924cc68b489f10&chksm=ce88397ef9ffb0684750490ef4a980bb5b00684fd0898587f042fb8b4ba4be1f5036333bd2af&scene=21#wechat_redirect)

2.  [超大规模云与企业级IT之间的差距（CXL、GPU和网络技术）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247491019&idx=1&sn=54c98bf9c79fe3949b6105ea4c775562&chksm=ce8bc6c0f9fc4fd6fcca5f2328c07bb8cbff33006799a4e8b69f57b688e6685d29dab2e3346b&scene=21#wechat_redirect)

3.  [各存储厂商支持GPUDirect的情况](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247489697&idx=1&sn=116449988369fdb1f4b4948516c7d24f&chksm=ce8bc3aaf9fc4abcb39fcf4a3cbd02470a30ab156c9787107cdd526afb69746fe52c01e4d73e&scene=21#wechat_redirect)

4.  [关于GPU在生成式AI领域的五大误解](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247490379&idx=1&sn=d79fc44cad69ff9e1815407ebd17c8f3&chksm=ce8bc040f9fc4956bc23d600d504a6f65ac31f4a6a056c7841ddc76b0696ad0be8a96c705dbe&scene=21#wechat_redirect)

5.  [加速GPU与存储或内存之间的数据传输](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247490290&idx=1&sn=c35868ea87cd87972f3570b2aea32f1d&chksm=ce8bc1f9f9fc48efbed8067e05356df34cb7bc66598d0e57cc6fafc0c7e7647fe6892f298280&scene=21#wechat_redirect)


更多交流，欢迎添加我的微信


\---【下面是广告】---

闲着也是闲着，分享一些我觉得不错的东西

[阅读原文](javascript:;)
