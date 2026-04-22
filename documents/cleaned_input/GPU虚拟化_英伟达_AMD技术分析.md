---
eid: a58893dc69066f3fa11ba3586e5d9aa8b99db821
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
GPU虚拟化：英伟达&AMD技术分析
==================


GPU虚拟化就是将一个物理GPU切分为多个虚拟CPU以供不同虚拟机使用（GPU切分）。


**下载链接：**

*   **全店铺技术资料打包(全)**

*   ****架构师技术全店资料打包汇总(全)****

*   **服务器基础知识全解(终极版)**

*   **存储系统基础知识全解**


**NVIDIA vGPU方案（软切分）**

1.  方案组成


*   硬件：显卡需要支持GPU虚拟化

*   软件：虚拟化层和VM中分别有两类不同的驱动来实现

*   授权：通过授权来限制或者部分限制vGPU卡的使用


2.  性能指标


*   GPU架构，架构越新代表制程更先进和更大的晶体管规模

*   CUDA核心：越大越好

*   显存：显存是虚拟机独占的


3.  英伟达本身硬件是不做切分做工，通过虚拟化层和虚机中的驱动来完成切分


---

**vGPU资源调度机制**
--------------

1.  GPU的主要资源：


1.  CUDA核心，

2.  显存，

3.  BAR（Base Address Register 是一种寄存器，用于指示设备（如显卡）在物理内存中的基地址，BAR通常用来配置设备的I/O端口或内存映射，并告诉系统在哪里可以找到设备的寄存器、缓冲区或其他资源。），

4.  channel（内存通道，通信通道等）


3.  虚拟机的独占资源：显存，虚拟BAR，channel

4.  虚拟机共享资源：计算核心，所有虚拟机分时共享（自己时间片内享受到所有的计算资源）

5.  三种调度策略


1.  Best effort (抢占)，任务量大的分的资源多

2.  Equal share：无论有没有任务，只要开机就能拿到相应的计算资源

3.  Fixed Share：无论有没有任务，有没有开机，都预留给VM


---

**vGPU资源切分说明**
--------------

1.  一般一个GPU只能跑一种profile，包括显存容量和授权模式（可能是因为硬件设计或者稳定性，兼容性的考虑）


1.  比如8核，只能切成2222或者44，不能224

2.  虚机漂移，只能在相同GPU型号之间实现，也不是所有虚拟机都支持


2.  部分显卡支持GPU直通，允许虚拟机直接访问物理GPU，而不是通过虚拟层介入。这种直通模式也被称为GPU Passthrough。


在传统的虚拟化环境中，虚拟机通常使用虚拟的图形适配器，而不是直接访问物理GPU。这样的虚拟适配器通过宿主操作系统的图形驱动程序提供图形输出。然而，对于某些工作负载，特别是需要高性能图形加速的应用程序（如游戏、计算机辅助设计等），虚拟适配器的性能可能不足以满足要求。


GPU直通模式通过将整个物理GPU分配给虚拟机，使得虚拟机能够直接控制GPU，获得接近原生性能的图形加速。这样，虚拟机中的应用程序就能够利用GPU进行计算和图形处理，而不受虚拟适配器的性能限制。


3.  单张GPU可分配的vGPU是32个，（分片，如果太多可能轮询时间就太长，延迟就明显）


---

**授权检测**
--------

1.  多种授权类型

2.  需要独立的授权服务器，开机占用授权，关机释放授权

3.


===

**AMD MxGPU（硬切分）**
==================

它允许将物理GPU资源划分为多个逻辑部分，每个部分可以分配给一个独立的虚拟机。这样，每个虚拟机就能够独享一定比例的GPU性能，而不会受到其他虚拟机的影响。


以下是AMD MxGPU的一些切分方案和特点：


1.  **硬件资源切分：** MxGPU通过硬件支持，将物理GPU切分为多个虚拟GPU。每个虚拟GPU拥有自己的显存、计算单元等硬件资源。这种硬件级的切分有助于提供较好的性能隔离，确保一个虚拟机的工作不会影响其他虚拟机。

2.  **vGPU Profiles：** MxGPU引入了不同的vGPU profiles，每个profile对应不同的GPU性能级别和硬件资源。这允许管理员根据实际需求为虚拟机选择适当的性能水平，以满足不同用户或工作负载的需求。

3.  **动态分配：** AMD MxGPU支持动态分配GPU资源。这意味着管理员可以在运行时动态调整每个虚拟机的GPU性能水平，以适应不同的工作负载和用户需求。

4.  **GPU共享：** AMD MxGPU还支持GPU共享，允许多个虚拟机在需要时动态共享未使用的GPU资源。这种灵活性有助于提高整个系统的资源利用率。


AMD MxGPU的切分方案为虚拟化环境提供了一种有效管理和分配GPU资源的方法，尤其适用于需要在虚拟化环境中运行图形密集型工作负载的场景。


---

**方案组成**
--------

1.  硬件：搭载的显卡支持GPU虚拟化

2.  软件：非常小，不通过驱动进行切分

3.  无需授权：基于硬件实现，不需要软件授权


4.  SR-IOV（Single Root I/O Virtualization）是一种用于虚拟化的技术，旨在提高网络和存储设备在虚拟化环境中的性能。该技术允许物理设备在多个虚拟机之间进行硬件级别的切分，而不会牺牲性能。(PF -> VF -> IOMMU直通)


---

**资源调度原理**
----------

1.  PF拓展出的每个VF就是一个实例，相当于一个独立的PCIE设备，对主板而言，有多少VF就有多少个物理卡。


2.  独享资源：显存独占，有独立的PCI配置

3.  共享资源：流处理（存疑），也查到用户在所有时间占用部分计算资源


不像英伟达，需要经过很多层，通过IOMMU（i/o memory unit）可以将物理设备地址对应到不同的虚机中。也就是说物理设备在划分为相应的VF之后，每个VF只能寻址虚机0所涉及的地址范围，无法访问其他虚机地址（安全），同时不需要经过中间那么多层的翻译和信息传递，CPU消耗也较小。


**硬件虚拟化的价值**
------------

1.  虚拟化对硬件损耗小，不需要VMM（虚拟化层）翻译，节省CPU资源

2.  每个虚拟机获得的性能更平均，更稳定

3.  安全性更好（IOMMU）


---

**限制说明**
--------

1.  单块GPU切分的桌面数必须是偶数（一张卡有两个GPU，但是只能有一个配置文件）

2.  整个服务器无论有几张卡，都只能有一个配置


硬件切分 vs 软件切分
============


**硬件虚拟化 vs 软件虚拟化**


硬件虚拟化

软件虚拟化

优点

价格低资源消耗小性能更稳定更好的安全性

上市后依然可以通过软件升级进行迭代可满足的场景多CUDA生态更好

缺点

上市后无法继续迭代切分限制更多不支持VM漂移

价格高稳定性低虚拟化导致的性格损耗多

作者：脑容量不足

链接：

https://juejin.cn/post/7321410893680787493


**GPU技术篇**

*   [GPU分析：全球竞争格局与未来发展](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514143&idx=1&sn=4cebf523260f0a61fd3baf14d8d301b9&chksm=faa24015cdd5c903f5ac2d6297ae77204312775bf317123b2186636e856dbd9b1e9be8bb1c5e&scene=21#wechat_redirect)

*   [2023年GPU显卡技术词条报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513898&idx=1&sn=2ee545c10f3717c7fb2e529870430e5b&chksm=faa24f20cdd5c6365eceba7db775b9390cb3e98b1696c8938afae0d189f87496c5803c129735&scene=21#wechat_redirect)

*   [英伟达GPU龙头稳固，国内逐步追赶（详解）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512085&idx=1&sn=6ae114f463ab94cbfc7124f88942d318&chksm=faa2481fcdd5c10902de362a30cd7db7fc1b90921c1c9acd749c234ae2b8027f9568c20b4465&scene=21#wechat_redirect)

*   [GPU/CPU领域散热工艺的发展与路径演绎](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510156&idx=1&sn=a08984a7196a9c666e56c79cdcd96d8a&chksm=faa25086cdd5d990a0b01a97c5f7af309dab1a69e3c5361369655fc486893e8509c8255a9481&scene=21#wechat_redirect)

*   [探析ARM第五代GPU架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509654&idx=1&sn=7e4922d34dc9dc59ab1c873ce9b052a5&chksm=faa25e9ccdd5d78a83f710e0452795874b267b37ef16a87bf602854d90190306ca7b8f13e22e&scene=21#wechat_redirect)

*   [新型GPU云桌面发展白皮书](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509640&idx=1&sn=7d112db9e4ca01957059345e3ef88ec1&chksm=faa25e82cdd5d7942050c59c831e117e79ba457b1e058b44b1e5bf8b7a26ace7822ccfc21f1d&scene=21#wechat_redirect)

*   [十大国产GPU产品及规格概述](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509584&idx=1&sn=1ba56b863b96478ca91f4e6ae1de5e4b&chksm=faa25e5acdd5d74c4b3646c4f84880f2d0b4ca5eb72dbd8971199b392b2a5813fc09eefcfadf&scene=21#wechat_redirect)

*   [GPU平台生态：英伟达CUDA和AMD ROCm对比分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508827&idx=1&sn=5befbf93a19518cafadc353bc915e717&chksm=faa25b51cdd5d247b3cd1debc9f6d4bfb265983b41b5cbc45d54b962e4b494a51616872bbb55&scene=21#wechat_redirect)

*   [GPU竞争壁垒：微架构和平台生态](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508253&idx=1&sn=a1811a1c11ba6e29936bf8440badc426&chksm=faa25917cdd5d001081afcacb44149b8c550eb10ba60c0581745348465827ccfdfc50260fb9e&scene=21#wechat_redirect)

*   [GPU微架构、性能指标、场景、生态链及竞争格局（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508015&idx=1&sn=ccfceba7f964886bd2f152c8d3495b05&chksm=faa25825cdd5d133d0aa68d3510065bf089ce1035672c130d690afaec1edeabd19c9d7363d32&scene=21#wechat_redirect)

*   [大模型训练，绕不开GPU和英伟达](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507549&idx=1&sn=732da6c9dee7405da66cd773deeb4b47&chksm=faa22657cdd5af41b089e73250d7404a5b59b72ef5882ad40ef73975e7bd509b0b157bd0e9bf&scene=21#wechat_redirect)

*   [Nvidia/AMD竞争：GPU架构创新和新兴领域前瞻探索](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247506257&idx=1&sn=02822bc3e60b0e13ca32ccde8b85f772&chksm=faa2215bcdd5a84d61de3c7329a15339c637ba5b9e372e3fca673828310ebf4e66f5778baf5f&scene=21#wechat_redirect)

*   [走进芯时代：AI算力GPU行业深度报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507158&idx=1&sn=9f4a370567cb973c021ccc56d61e1406&chksm=faa224dccdd5adca29edbe3ee98e3544db7a827685f9ffc0c5000a6e0e4bcc7291a27e547d0e&scene=21#wechat_redirect)

*   [独立GPU市场，AMD份额大跌？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505915&idx=1&sn=9494422c159a126b013ce8662f7a4633&chksm=faa22ff1cdd5a6e7f9b3f6b301f8d96ade9f7b82d3f214686f4907cb4f1c77af1690eb615da2&scene=21#wechat_redirect)

*   [CPU渲染和GPU渲染优劣分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505875&idx=1&sn=4df17f8620ab1ecbb3a7e90379a54c99&chksm=faa22fd9cdd5a6cfc92c54e74da2b22b2f36eb4cc6e84909b94f54ddad9d4941306ba4712b7e&scene=21#wechat_redirect)

*   [NVIDIA Hopper GPU：芯片三围、架构、成本和性能分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505715&idx=2&sn=4f79ac9ace79109fc20c1cc743eece87&chksm=faa22f39cdd5a62fcdaa93bfb161f5b288c53ce146dcb5297c1b1851ba92d4a8a3193fcea575&scene=21#wechat_redirect)

*   [国内GPU厂商及细分行业前景（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505711&idx=1&sn=fa01a833977f8533e1227c701c357ee6&chksm=faa22f25cdd5a633849175e8055f5dcf912d22e76538d684b16bde925f9bac92a5496c75b19d&scene=21#wechat_redirect)

*   [ChatGPT对GPU算力的需求测算与分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505639&idx=1&sn=b4c392a2a1476d3ce8d00c8a61856d62&chksm=faa22eedcdd5a7fbf1dbd36cf7d1bfe3e231e01d5560a529603f2c5a4fbe20c78336915dce2f&scene=21#wechat_redirect)

*   [AMD RDNA2 GPU架构详解](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505675&idx=1&sn=8c10b255e602bd6730df78890aa072c7&chksm=faa22f01cdd5a61710c8793538c24eed56034f285237f2f410e098441806e303d0e10536ab57&scene=21#wechat_redirect)

*   [GPU研究框架（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505410&idx=1&sn=d83f375bc0e0a5b3fbaa9b9f4c1127de&chksm=faa22e08cdd5a71ec147c6395bb54b9e14ea5f6fcaa0f7c0a19414b14a2495b5bc472ff74990&scene=21#wechat_redirect)


**下载链接：**

《2024 云栖大会技术分享合集（4）》

《2024 云栖大会技术分享合集（3）》

《2024 云栖大会技术分享合集（2）》

《2024 云栖大会技术分享合集（1）》

**《2024年中国AI Agent研究合集》**

1、2024年中国AI Agent研究：创新驱动，智能技术革新

2、中国AI Agent行业研究：智能体落地千行百业，引领智能化革命的新引擎

AI Agent在解决大模型应用难题中的关键作用

**AI Agent行业词条报告：驱动智能交互变革，重塑服务生态**

**AI Agent在企业生产中的技术实践**

**《AI Agent技术应用合集》**

1、面向办公自动化领域的 AI Agent 建设思考与分享

2、AI Agent 在企业经营分析场景的落地

3、LLM和Multi-Agent在运维领域的实验探索

**2024年AI Agent行业研究报告**


**免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
