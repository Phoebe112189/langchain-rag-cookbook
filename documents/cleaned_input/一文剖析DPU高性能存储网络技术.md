---
eid: 5030b691cae60c6a0b5aaddcedf8f81b21388db8
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
一文剖析DPU高性能存储网络技术
================


本文来自“**2024基于DPU的高性能存储网络技术报告**”，随着网络带宽及存储性能的不断提升，以 CPU 为中心处理这部分网络和存储协议等占用了服务器主机约 30%的资源，引入高昂的数据中心税”。另一方面，随着 CPU 性能提升的放缓，通用 CPU在处理网络和存储等数据中心基础设施服务的能效比降低。

更多DPU技术，参考文章“[DPU硬件标准化思考与探索](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650749086&idx=1&sn=45210c6e19dae3ed31e2534890f99ee4&scene=21#wechat_redirect)”，“[DPU技术的进步与未来创新](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650749080&idx=1&sn=6a0b1f2bbbdbc470b4155abb253f1feb&scene=21#wechat_redirect)”，“[DPU发展至今，落地实战如何？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746845&idx=1&sn=0813ac94a58503d068bc270a9b12d753&scene=21#wechat_redirect)”，“[DPU：存储、网络等可编程关键应用](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742952&idx=1&sn=529d2ab9b61145d80b9d5582f9f58b9f&scene=21#wechat_redirect)”等。

更新下载！《服务器基础知识全解终极版（第二版)》（含PPT和PDF）近日完成更新，请购买过“[服务器基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650754944&idx=1&sn=43255a8f03334140df2c2c5f1d819fb8&scene=21#wechat_redirect)”和“**架构师技术全店资料打包汇总(全)（46份）”的读者，请在微店留言获免费取更新。**

高性能计算(HPC)技术、方案和行业全面解析（第二版）

闪存技术、产品和发展趋势全面解析(第二版)
---------------------

Infiniband架构和技术实战(第二版)

数据备份和数据管理技术全面解析

人工智能芯片技术深度分析

InfiniBand架构和技术实战总结(第二版)

Infiniband技术规范和协议解析

**存储系统基础知识全解（PDF）**

**存储系统基础知识全解（PPT版）**

服务器基础知识全解(PPT版)

服务器基础知识全解(PDF版)

SSD闪存技术基础知识全解（PPT版）

SSD闪存技术基础知识全解（PDF版）

（持续更新中...）

数据中心网络知识全解（PPT）

人工智能基础知识全解（含实践）

CPU基础知识全解（PPT）

GPU基础知识全解（PPT）

......


DPU(Data Processing Unit)是一种以数据为中心构造的专用处理器，采用软件定义技术路线支撑基础设施层资源虚拟化，已经成为数据中心一种重要的基础设施资源，通过卸载网络存储协议解决当前网络存储遇到的性能瓶颈。


基于 DPU 的存算分离数据中心架构如图所示，DPU 将网络存储协议从主机侧 CPU 中分离，降低对主机侧 CPU的占用率，并提高处理效率。其上集成的专用计算加速单元如加解密与压缩解压缩等，能够进一步加快对存储数据的处理。DPU 通过硬件虚拟化方式支持存储虚拟化，在硬件层面上将单个设备虚拟化成多个设备，这样虚拟机可以直接与硬件存储设备交互，减少数据拷贝和搬运次数、降低访问延迟，从而提高虚拟化环境下存储访问的性能。

**DPU 核心技术**

DPU(Data Process Units，数据处理器)是以数据处理为核心的强I/O 处理器，采用软件定义技术路线支撑基础设施层资源虚拟化，存储、安全服务质量管理等基础设施层服务\[5\]。网络是 DPU 最基础的功能之一，通过卸载 TCP/IP 协议栈和虚拟交换机等方式，加速传统网络处理。加速存储也是 DPU 一个重要的功能，通过卸载网络存储协议和执行计算密集型算法，提高存储访问性能。

DPU 是一种把数据中心的计算、存储、网络等基础设施云化并且利用硬件加速的专用处理器。计算器件、存储资源、网络资源一旦接入 DPU， 就云化为虚拟算力，被云平台调度编排，给用户提供高质量弹性云计算算力集群。DPU 的主要组成部分为：

1）IO 硬件设备虚拟化

2）VPC overlay 网络硬件加速

3）EBS 分布式存储接入硬件加速

4）本地存储虚拟化硬件加速

5）弹性 RDMA

6）安全硬件加速

7）弹性裸金属支持

8）池化能力

**DPU实现 NVMeoF虚拟存储卸载**

考虑公有云 OS 生态兼容，I/O 设备模型符合标准。因此实现基于 virtio-blk、NVMe 等业界标准 I/O 设备模型，成为了必须。

NVMe/virtio-blk 设备虚拟化通过调度外部存储资源，基于本地 PCIe总线，提供模拟的本地块存储设备（如 SSD 盘）。Host OS 或 hypervisor仅需要使用标准的存储驱动，通过 DPU 的 NVMe 或 virtio-blk 设备虚拟化功能连接和调度远端存储资源，无需感知与远端存储的通信和部署本地存储资源。任何需要产生 IO 请求或者访问数据的业务逻辑，都会通过 NVMe/virtio-blk 设备虚拟化框架重定向到基于网络的对远端存储。

在 NVMe over RDMA 协议的场景，NVMe/virtio-blk 设备虚拟化卸载有三种实现方式：

Non-offload 模式


所有数据都经过 Embedded CPU 侧处理，数据首先从 Host 内存DMA 到 Embedded CPU 侧内存，然后由 Embedded CPU 侧内存 DMA到 NIC 发送出去。基于 SPDK 框架实现，每个设备对应一个 SPDKbdev，非常灵活，集成标准 iSCSI，NVMe-oF，RBD 协议，支持客户实现自己的存储协议。

Zero-Copy 模式


Zero-copy 模式允许应用直接从主机内存传输数据到远端存储，无需进入 Embedded CPU 缓存。Data Buffer 可以直接从主机内存传输到远端存储，不再需要两次 DMA（Host->Embedded CPU, Embedded CPU->NIC），实现数据面加速。Zero-copy 模式仍是基于 SPDK bdev实现，基于 RDMA QP Host、ECPU 双侧内存管理和 DMA 功能，故远端存储必须支持 RDMA。相比 Non-offload 模式性能有提升，同样支持添加客户存储服务，但是仅支持 RDMA（或者 RoCE）网络传输。

Full-offload 模式


Full-offload 模式进一步降低了对 ECPU 的占用，完全 offload 数据路径到硬件。如果客户需要控制数据平面或者存储后端，则不能使用这个模式。在 full-offload 模式下，控制明面由软件处理，但是数据平面完全交给硬件，软件不能干预。因此，用户无法控制后端设备，后端设备是自动发现的，并且无需命名空间配置管理。

基于 DPU 的高性能存储架构应用场景

在数据中心中，提供网络存储服务的场景主要包括裸金属和虚拟化两种方式：裸金属场景中，服务提供商提供未经虚拟化的物理服务器给用户使用；虚拟化场景中，服务提供商通过虚拟化技术将物理机虚拟化成多个虚拟机，然后将这些虚拟机提供给一到多个用户使用。DPU 卸载的高性能存储网络在裸金属和虚拟化两种应用场景下，具有不同的性能和功能需求。

（一）裸金属场景

裸金属场景中用户可以独占主机资源，在独立使用的物理机硬件上直接运行操作系统和应用程序，直接管理服务器上的全部硬件资源，避免了虚拟化带来的性能损失。裸金属服务可以提供更高的性能、更低的延迟和更好的资源隔离，通常被用于需要较高性能和较低延迟的应用场景，如大型数据库、高性能计算等。


在裸金属场景中，当裸金属服务器需要访问网络存储时，请求首先从用户空间进入内核空间，会经过块存储协议栈(NVMe 驱动)的处理，然后通过网络存储协议栈(NVMe-oF 驱动)的处理到网络协议栈，最终通过网卡驱动将请求发送出去。这种多层协议栈的处理会引起频繁的上下文切换和中断以及数据的反复拷贝，导致网络存储访问性能的下降。

（二）虚拟化场景

虚拟化场景中云服务提供商通过虚拟化技术将物理机变为多个虚拟机，然后将这些虚拟机提供给用户使用。虚拟化可以提高硬件资源利用率，降低数据中心成本，同时也可以提供更高的灵活性、可扩展性和可靠性。通常被用于需要灵活性和弹性的应用场景，如 Web应用程序、大数据分析、软件开发和测试等。

在虚拟化环境中，虚拟机访问网络存储的性能受到多方面因素的影响，主要为内存拷贝、虚拟化软件开销及网络设备性能。虚拟机访问网络存储数据需要通过多层内存拷贝，包括虚拟机内存到虚拟化软件内存，虚拟化软件内存到宿主机内存，宿主机内存到网络设备内存等。这些内存拷贝操作会占用大量 CPU 时间，影响网络访问性能。


远程资源虚拟化是虚拟机场景优化的重点，即利用 DPU 卸载的高性能存储网络，在主机侧模拟远端存储设备成为本地 NVMe 存储设备，并且本地 NVMe 设备支持硬件辅助虚拟化 SR-IOV，相比于图10(a)(b)所示的传统存储访问方式，可以直接将网络存储资源虚拟化，将虚拟存储设备直通入虚拟机。此时，虚拟化网络存储的性能损失接近于零，达到远端存储与本地存储相同的性能。

**相关阅读：**

[GPU分析：全球竞争格局与未来发展](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514143&idx=1&sn=4cebf523260f0a61fd3baf14d8d301b9&chksm=faa24015cdd5c903f5ac2d6297ae77204312775bf317123b2186636e856dbd9b1e9be8bb1c5e&scene=21#wechat_redirect)

[2023年GPU显卡技术词条报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513898&idx=1&sn=2ee545c10f3717c7fb2e529870430e5b&chksm=faa24f20cdd5c6365eceba7db775b9390cb3e98b1696c8938afae0d189f87496c5803c129735&scene=21#wechat_redirect)

[英伟达GPU龙头稳固，国内逐步追赶（详解）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512085&idx=1&sn=6ae114f463ab94cbfc7124f88942d318&chksm=faa2481fcdd5c10902de362a30cd7db7fc1b90921c1c9acd749c234ae2b8027f9568c20b4465&scene=21#wechat_redirect)

[GPU/CPU领域散热工艺的发展与路径演绎](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510156&idx=1&sn=a08984a7196a9c666e56c79cdcd96d8a&chksm=faa25086cdd5d990a0b01a97c5f7af309dab1a69e3c5361369655fc486893e8509c8255a9481&scene=21#wechat_redirect)

[探析ARM第五代GPU架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509654&idx=1&sn=7e4922d34dc9dc59ab1c873ce9b052a5&chksm=faa25e9ccdd5d78a83f710e0452795874b267b37ef16a87bf602854d90190306ca7b8f13e22e&scene=21#wechat_redirect)

[新型GPU云桌面发展白皮书](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509640&idx=1&sn=7d112db9e4ca01957059345e3ef88ec1&chksm=faa25e82cdd5d7942050c59c831e117e79ba457b1e058b44b1e5bf8b7a26ace7822ccfc21f1d&scene=21#wechat_redirect)

[十大国产GPU产品及规格概述](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509584&idx=1&sn=1ba56b863b96478ca91f4e6ae1de5e4b&chksm=faa25e5acdd5d74c4b3646c4f84880f2d0b4ca5eb72dbd8971199b392b2a5813fc09eefcfadf&scene=21#wechat_redirect)

[GPU平台生态：英伟达CUDA和AMD ROCm对比分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508827&idx=1&sn=5befbf93a19518cafadc353bc915e717&chksm=faa25b51cdd5d247b3cd1debc9f6d4bfb265983b41b5cbc45d54b962e4b494a51616872bbb55&scene=21#wechat_redirect)

[GPU竞争壁垒：微架构和平台生态](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508253&idx=1&sn=a1811a1c11ba6e29936bf8440badc426&chksm=faa25917cdd5d001081afcacb44149b8c550eb10ba60c0581745348465827ccfdfc50260fb9e&scene=21#wechat_redirect)

[GPU微架构、性能指标、场景、生态链及竞争格局（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508015&idx=1&sn=ccfceba7f964886bd2f152c8d3495b05&chksm=faa25825cdd5d133d0aa68d3510065bf089ce1035672c130d690afaec1edeabd19c9d7363d32&scene=21#wechat_redirect)

[大模型训练，绕不开GPU和英伟达](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507549&idx=1&sn=732da6c9dee7405da66cd773deeb4b47&chksm=faa22657cdd5af41b089e73250d7404a5b59b72ef5882ad40ef73975e7bd509b0b157bd0e9bf&scene=21#wechat_redirect)

[Nvidia/AMD竞争：GPU架构创新和新兴领域前瞻探索](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247506257&idx=1&sn=02822bc3e60b0e13ca32ccde8b85f772&chksm=faa2215bcdd5a84d61de3c7329a15339c637ba5b9e372e3fca673828310ebf4e66f5778baf5f&scene=21#wechat_redirect)

[走进芯时代：AI算力GPU行业深度报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507158&idx=1&sn=9f4a370567cb973c021ccc56d61e1406&chksm=faa224dccdd5adca29edbe3ee98e3544db7a827685f9ffc0c5000a6e0e4bcc7291a27e547d0e&scene=21#wechat_redirect)

[独立GPU市场，AMD份额大跌？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505915&idx=1&sn=9494422c159a126b013ce8662f7a4633&chksm=faa22ff1cdd5a6e7f9b3f6b301f8d96ade9f7b82d3f214686f4907cb4f1c77af1690eb615da2&scene=21#wechat_redirect)

[CPU渲染和GPU渲染优劣分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505875&idx=1&sn=4df17f8620ab1ecbb3a7e90379a54c99&chksm=faa22fd9cdd5a6cfc92c54e74da2b22b2f36eb4cc6e84909b94f54ddad9d4941306ba4712b7e&scene=21#wechat_redirect)

[NVIDIA Hopper GPU：芯片三围、架构、成本和性能分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505715&idx=2&sn=4f79ac9ace79109fc20c1cc743eece87&chksm=faa22f39cdd5a62fcdaa93bfb161f5b288c53ce146dcb5297c1b1851ba92d4a8a3193fcea575&scene=21#wechat_redirect)

[国内GPU厂商及细分行业前景（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505711&idx=1&sn=fa01a833977f8533e1227c701c357ee6&chksm=faa22f25cdd5a633849175e8055f5dcf912d22e76538d684b16bde925f9bac92a5496c75b19d&scene=21#wechat_redirect)

[ChatGPT对GPU算力的需求测算与分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505639&idx=1&sn=b4c392a2a1476d3ce8d00c8a61856d62&chksm=faa22eedcdd5a7fbf1dbd36cf7d1bfe3e231e01d5560a529603f2c5a4fbe20c78336915dce2f&scene=21#wechat_redirect)

[AMD RDNA2 GPU架构详解](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505675&idx=1&sn=8c10b255e602bd6730df78890aa072c7&chksm=faa22f01cdd5a61710c8793538c24eed56034f285237f2f410e098441806e303d0e10536ab57&scene=21#wechat_redirect)

[GPU研究框架（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505410&idx=1&sn=d83f375bc0e0a5b3fbaa9b9f4c1127de&chksm=faa22e08cdd5a71ec147c6395bb54b9e14ea5f6fcaa0f7c0a19414b14a2495b5bc472ff74990&scene=21#wechat_redirect)


请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前46本资料**）。


**免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
