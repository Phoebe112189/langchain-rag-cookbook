---
eid: e45bd39b6fc400fd9d1b8427efcb2ee48ea67ff9
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
InfiniBand与RoCE对比分析：AI数据中心网络选择指南


本文来自“[**InfiniBand与RoCE对比分析：AI数据中心网络选择指南**](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247517803&idx=1&sn=0cc2da78dec2f560254b17d9594a50b7&scene=21#wechat_redirect)”。在当前人工智能技术飞速发展的背景下，其在包括自然语言处理、计算机视觉、自动驾驶系统、虚拟助手服务、推荐算法以及医疗诊断在内的众多前沿应用中发挥着至关重要的作用。随着AI应用的不断深化与升级，数据中心基础设施必须应对日益严苛的要求，特别是对于低延迟、高吞吐量网络的需求愈发迫切，以确保能够高效处理复杂且数据密集型的工作负载。

**相关阅读：**

[InfiniBand，撼动不了以太网？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515681&idx=1&sn=48589a00763aa234e22f07424b513ff8&chksm=faa2462bcdd5cf3dbe7a117c2a5d73c5c3cec9d3e0f801c51d32ee28078edde141ff7ac8624a&scene=21#wechat_redirect)

[英伟达Quantum-2 Infiniband平台技术A&Q](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510133&idx=1&sn=6fc630ae5c11d680f3c224a5db7d0571&chksm=faa2507fcdd5d969ca578b27a414a93da4ddde464efb7741514d109c655bb6ad9e4a6336899e&scene=21#wechat_redirect)

[一颗Jericho3-AI芯片，用来替代InfiniBand？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508114&idx=1&sn=0119183534ceb14642a309a3bb854816&chksm=faa25898cdd5d18ed9bf725bc86bec470f94bf8cbd3f1c53eaa0e298d7bf883e1c799fe43ffc&scene=21#wechat_redirect)

[RoCE技术在HPC中的应用分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247502818&idx=1&sn=098ea9fb709d23160862866739101a5a&chksm=faa233e8cdd5bafe29f8657943d4cb0ef2d1a58ed5096bae8a5d65f7c4dd4ee0f690b4f5f277&scene=21#wechat_redirect)

[GPU集群：NVLink、InfiniBand、ROCE、DDC技术分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746941&idx=1&sn=f155bcaae02c4c9c0c97d1ab58598a60&chksm=83e8f65cb49f7f4ac27bea816c8344120a267a8cce49e166cd74b64da42982eb2645be38f99c&scene=21#wechat_redirect)

[InfiniBand高性能网络设计概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746639&idx=1&sn=d12e2887add2d520f89bbc44221fe231&chksm=83e8e96eb49f60784eaa307da8d45c3a71940d9051ab152ba165beffcb5004080d5610dcde79&scene=21#wechat_redirect)

[一文了解InfiniBand和RoCE网络技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746445&idx=1&sn=f323ccd4c68aef2243f930207ad87411&chksm=83e8e82cb49f613a7bcd235ac3f155d6d40853fe0df8a2e1fe37f014cc4a95fb755679557cb1&scene=21#wechat_redirect)

[关于InfiniBand和RDMA网络配置实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736160&idx=1&sn=855d05ac0d0040534284052cf2de9bcc&chksm=83e8c041b49f49577a00ebea361c03560a169a7d88c9586f2dcc0c597a165f0287ba23d3291a&scene=21#wechat_redirect)

InfiniBand网络简介
--------------

在AI数据中心中，InfiniBand网络凭借其卓越的性能和可靠性备受瞩目。该网络通过专门设计的InfiniBand适配器或交换机实现高效的数据传输，并由多个核心组件构成：子网管理器（SM）、InfiniBand网卡、InfiniBand交换设备以及专用的InfiniBand线缆与光模块。

全球知名芯片制造商NVIDIA，在推动高性能计算和AI领域发展的同时，也成为了提供一系列InfiniBand网卡解决方案的主要力量。其中包括正在快速演进的200Gbps HDR技术及已大规模商业部署的400Gbps NDR网卡产品。此处展示的图表即为目前广泛应用的InfiniBand网络接口卡类型。.


值得一提的是，InfiniBand交换机不运行传统路由协议，而是采用集中式管理机制，由子网管理器负责整个网络转发表的计算与分发工作，同时承担着配置InfiniBand子网内部特性的重要任务，例如分区策略和服务质量（QoS）。构建InfiniBand网络时，必须使用专为InfiniBand设计的电缆和光模块来确保交换机之间以及交换机与网卡之间的无缝连接。

InfiniBand网络解决方案特性
------------------

### 本征无损传输机制

InfiniBand网络创新性地采用了基于信用的信号控制策略，从底层设计上有效防止了缓冲区溢出和数据包丢失的问题。在数据发送前，发送端会确保接收端拥有充足的信用额度来处理相应数量的数据包。每条链路在InfiniBand架构中均预设了缓冲区，数据传输量严格受限于接收端当前可用的缓冲区容量。一旦接收端完成转发任务，即释放缓冲区，并实时更新并反馈当前剩余的缓冲区大小。这种链路级别的流量控制技术确保了发送端不会向网络中过度填充数据，从而有效地避免了因缓冲区满载而导致的数据包丢失。


### 网卡扩展及自适应路由能力

InfiniBand网络还采用了先进的自适应路由技术，支持针对每个数据包进行动态路径选择，这使得在网络大规模部署时能充分利用资源，实现最优性能表现。例如，在百度AI云、微软Azure等大型云计算环境中，采用InfiniBand互联的GPU集群得到了广泛应用。

### 市场主要供应商及其产品优势

目前市场上有多家主流供应商提供具备竞争力的InfiniBand网络解决方案及相关硬件设备，其中NVIDIA凭借超过70%的市场份额成为市场领导者。此外，其他重要的行业参与者包括：

*   英特尔公司：其供应一系列专为InfiniBand优化设计的网络产品和全套解决方案。

*   思科系统：作为全球知名的网络设备制造商，思科提供了功能强大的InfiniBand交换机及相关配套产品。

*   惠普企业（HPE）：作为业界权威的IT企业，惠普企业推出了种类丰富的InfiniBand网络解决方案，涵盖了适配器、交换机以及服务器等多种关键组件。


这些顶级供应商的产品与解决方案均根据不同的用户需求进行了精细化定制，并能够满足各种规模和应用场景下对InfiniBand网络的部署要求。

RoCE v2网络技术概述
-------------

不同于依赖于集中式管理架构（如子网管理器SM）的InfiniBand网络，RoCE v2网络采用全分布式架构设计，并由具备RoCEv2功能的NIC（网络接口卡）和交换机共同构建，通常以两层架构部署在数据中心环境中。


多家主流制造商已提供支持RoCE技术的网络适配器产品，其中NVIDIA、Intel和Broadcom是主要供应商。作为数据中心服务器网络适配器的主要形态，PCIe卡广泛应用其中。RDMA卡普遍配置有50Gbps起步的端口PHY速率，目前市面上可购买到的商用单端口网络适配器最高速度已达400Gbps级别。


当前大部分数据中心交换机均已集成RDMA流控技术，在与RoCE网络适配器协同工作时，能够实现从发送端到接收端的高效RDMA通信。全球顶尖的数据中心交换机厂商，如Cisco、Hewlett Packard Enterprise（HPE）以及Arista等，均提供了高性能且稳定的数据中心解决方案，以满足大规模数据中心对带宽和性能的需求。这些公司在网络技术创新、性能优化及扩展性方面积累了深厚的专业经验，并在全球范围内赢得了广泛的市场认可和应用实践。

高性能交换机的核心竞争力在于其采用的转发芯片。在当前市场中，Broadcom公司的Tomahawk系列芯片被广泛应用于商业交换机的转发层面。其中，Tomahawk3系列芯片在现役交换机市场上占据主导地位，而随着技术迭代升级，越来越多的新型交换机开始支持更先进的Tomahawk4系列芯片。

RoCE v2基于以太网协议运行，因此可以充分利用传统的以太网光纤和光模块资源进行部署。


ROCE v2网络技术特性解析
---------------

相比于InfiniBand，RoCE v2网络解决方案在灵活性和成本效益上展现出更多优势。该技术不仅能够构建高性能的RDMA（远程直接内存访问）网络环境，同时还能无缝融入传统以太网架构中。然而，在实际部署过程中，需要对交换机进行诸如Headroom预留、PFC（优先级流量控制）以及ECN（显式拥塞通知）等参数的精细配置，这可能会增加一定的实施复杂度。尤其是在大规模部署场景下，尤其是当涉及大量网络接口卡时，相较于InfiniBand网络，RoCE v2网络的整体吞吐性能可能略逊一筹。

当前市场上，多家主流交换机供应商均支持RoCE协议，并提供了相应的解决方案。其中，NVIDIA推出的ConnectX系列网络适配器在与RoCE v2兼容性方面表现卓越，已在市场占有率上占据了显著地位。这意味着选择RoCE v2方案的企业能够在保持较高性价比的同时，享受到来自全球领先厂商的技术支持和服务保障。

InfiniBand vs. RoCE v2
----------------------

从技术层面剖析，InfiniBand通过整合多种创新技术手段，有效提升了网络数据转发效率、缩短了故障恢复时间、增强了网络扩展性，并简化了运维管理的复杂度。


在实际应用中，RoCE v2作为一项高效解决方案，在满足大多数智能计算场景需求的同时，InfiniBand则凭借其在特定领域的卓越性能表现而备受瞩目。

**业务性能：**InfiniBand因其较低的端到端延迟特性，在应用层面上能提供更优的业务性能体验。尽管如此，RoCE v2同样能够在大部分智能计算场景下达到用户所需的业务处理效能标准。


**业务规模：**InfiniBand具备强大的扩展能力，能够支持数万个GPU卡构建集群，且在大规模部署下仍可保持性能稳定无损，已在业界拥有大量成功商业应用案例。而RoCE v2网络也不甘示弱，它能够支撑数千张卡构成的集群，并且整体网络性能并无显著下滑。

**业务运维：**InfiniBand相较于RoCE v2更加成熟，提供了诸如多租户隔离及运维诊断等高级功能，为数据中心的运维管理带来了更高的便捷性和可控性。

**成本考量：**InfiniBand的成本相对较高，主要原因在于其交换机设备的价格高于以太网交换机。

**关于供应商：**NVIDIA作为InfiniBand的主要供应商，持续为市场提供优质的产品与服务；而在RoCE v2领域，则有多家供应商共同参与并提供支持，为用户提供了更多元化的选择空间。

总结
--

近年来，数据中心网络技术发展的一个重要方向是简化网络架构设计、加快部署进程以及优化运维管理。通过采用如无编号BGP等创新技术方案，能够有效减少对复杂IP地址规划的依赖性，从而避免配置错误的发生，提升整体工作效率。与此同时，诸如WJH这类实时故障检测工具为网络运维带来了深度洞察力，极大地助力于快速定位和解决网络问题。

随着数据中心基础设施向分布式和多数据中心互联模式演进，对于更高速率及更高品质网络连接的需求日益增长。为了满足不断提升的整体服务质量要求，市场呼唤更为高效且可靠的网络解决方案。

文章来源：https://community.fs.com/cn/article/infiniband-vs-roce-how-to-choose-a-network-for-ai-data-center.html

**下载链接：**

*   **[走进芯时代系列](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247516842&idx=1&sn=fd8b4a9dbac2befd875b4218563c7f7b&scene=21#wechat_redirect)**


*   [Arm架构升级，v9与v8版本有何差异？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738550&idx=1&sn=cf73968d18217e41c346a7ece631b3bc&chksm=83e8c917b49f40015f35a2747e62955b436314c17994647a4dc051f0f8153fadb9c1873850e5&scene=21#wechat_redirect)

*   [从X86到ARM，跨越CPU架构鸿沟](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745252&idx=1&sn=7b6bf25a5a5bfe2fc705f89f44060699&chksm=83e8efc5b49f66d3d8e91018d473844378216ce70bfa2b1825d0ace4be904b8245037d040d77&scene=21#wechat_redirect)

*   [ARM vs x86云数据库性能深度测评与对比](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746193&idx=1&sn=984ea1bc0d5fc7f2ac1923a0275e05a5&chksm=83e8eb30b49f62262719ab5d4df7e2704644fa823324ce7193340276bb27f408207dcee5d3f1&scene=21#wechat_redirect)

*   [从Arm v8到v9，服务器发展之路](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745268&idx=1&sn=76c3f16bd65ef7aaddaededee336503b&chksm=83e8efd5b49f66c337c12b8bf0e191e0ed105900cfe56884a59de517f4a90b997673a3aa4e0f&scene=21#wechat_redirect)

*   [ARM与x86：有何区别？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744890&idx=1&sn=16a070431e1b54ea72b58d2e9f99d90e&chksm=83e8ee5bb49f674db5f6a0c1ad2817c0c94ab7b844355a5af2c30f5abd634e14636864df6e56&scene=21#wechat_redirect)

*   [Arm增长突出，中国服务器市场占比达16%](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742882&idx=1&sn=7f6aa73f59dd8a09c8bb775a9f82fcd1&chksm=83e8e603b49f6f15e1026ec2a1ea8a92c56aa83896b5ddb22153a3a777b19616e7391df92466&scene=21#wechat_redirect)

*   [分布式软件：X86/ARM CPU混合部署](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740044&idx=1&sn=12fd329afa89faf3465f1564c53deae2&chksm=83e8d32db49f5a3b683947b22f002f8293a4e6746163b0aa683d74421395ccf8346fa81c34c4&scene=21#wechat_redirect)

*   [Arm竞争加剧，全球众多巨头涌入](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739873&idx=1&sn=3a8245b54e335e36cbe36267e06b8dde&chksm=83e8d2c0b49f5bd615d14488aafb30349bbca0fa19c15ff8caabe5be407856986b3024badd77&scene=21#wechat_redirect)

*   [ARM处理器架构和天梯图解析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739689&idx=2&sn=4193845c0742a3bb4ea9ec9fe209e3cc&chksm=83e8d588b49f5c9e87db5b359d024e0ca1f3277db58a7248eac10cde4188fae782d86c683009&scene=21#wechat_redirect)

*   [信创始于芯：Arm64体系结构编程与实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739584&idx=1&sn=934483d9011f7a43a16a4551076c53a7&chksm=83e8d5e1b49f5cf73a3e5818a63635fdd776c375aad74af7a665ffd1cbb6e1adb3f503e6c337&scene=21#wechat_redirect)

*   [ARM v8处理器概述、架构、及技术介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738653&idx=1&sn=dd7265ce3fe259dd52c715b41cfbe99e&chksm=83e8c9bcb49f40aac470a0b08e029627eac9380be9406aad2cf54bcff013c9651b26c742bd4d&scene=21#wechat_redirect)

*   [飞腾系和鲲鹏系：国产Arm架构CPU服务器正在崛起](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738520&idx=1&sn=ad8788ebcdcda9349a6526273f1cbbb3&chksm=83e8c939b49f402fa431ba2bf9a96272cd8565d81684f230096005f2067e8f552e24de2d5b25&scene=21#wechat_redirect)

*   [Fujitsu A64FX：继承SPARC64架构的Arm超级处理器](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736886&idx=1&sn=b03c2219c0c36f62e2eb1473ab3e857c&chksm=83e8ce97b49f47812898bcc949a182095b983fc0ca8fcb7a0275eb6b25d10f1025c5aab5e2ea&scene=21#wechat_redirect)

*   [收藏：从全球超算战略看ARM指令架构在HPC领域的发展](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736880&idx=1&sn=d504e7c6d365d2ac6e8bee43e942a8da&chksm=83e8ce91b49f47871be00311f65092c0e455fb55087dc8d69b3846a8f496fb5877488959e044&scene=21#wechat_redirect)

*   [众多科技巨头涌入ARM，国内研发进展及玩家详解](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735166&idx=1&sn=3e5e33787ac2a01e8cb6adbaca790397&chksm=83e8c45fb49f4d498f05514d8c1d199303be246ded7e36036025b7707add58c246f52c4d64b5&scene=21#wechat_redirect)

*   [亚马逊最新Arm服务器芯片详解](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650732900&idx=1&sn=4fc485f5c67e03624c546c3e34211697&chksm=83e93f05b49eb6137db05be3485ce7de54c53ec26a6218807f594cd9bc10bb6ab69684c02194&scene=21#wechat_redirect)

*   [计算芯片变革：ARM取代x86成为趋势](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731153&idx=1&sn=14fe9dd5f36753bdecc7ff28193ebe5e&chksm=83e934f0b49ebde6e767277548de1b490731494d864e07f16717192853c0b015a667af32c933&scene=21#wechat_redirect)

*   [国内外AI芯片、算力综合对比](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509458&idx=1&sn=48a7c63eda411253f0f0682a8d6a0b6f&chksm=faa25dd8cdd5d4ceaa1a068e2cc74549f6fbb9c44ab99e40c58d5292ff63545719af497e3914&scene=21#wechat_redirect)

*   [华为算力编年史（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509448&idx=1&sn=fda4e35dea46150f4a8257718e390c1a&chksm=faa25dc2cdd5d4d430a557b5f46fe2b95dd175354ab640998959d8dea37922403f59fdbdf828&scene=21#wechat_redirect)

*   [AI算力研究框架（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509385&idx=1&sn=22ed54b57074757a11538bbe112dc29e&chksm=faa25d83cdd5d495464596116ab37230a5aa1c8d387577037b4254d38e3cce31eb305d2bbc8b&scene=21#wechat_redirect)

*   [大模型训练，英伟达Turing、Ampere和Hopper算力分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508159&idx=1&sn=22d1f54197c3f7239a75a514d5f2d6a7&chksm=faa258b5cdd5d1a342ec69a1f7a651241b7bd0ccd7e177bc2e30ef988ec38d2cdc479edb93be&scene=21#wechat_redirect)

*   [AI大语言模型原理、演进及算力测算](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508158&idx=1&sn=560b50436efd9a197b0ff7ce78c64b8f&chksm=faa258b4cdd5d1a2b48bdd5044446f5b599ad1ac0fed6240d3d213b4ca0555db676210a4515d&scene=21#wechat_redirect)

*   [大算力模型，HBM、Chiplet和CPO等技术打破技术瓶颈](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507557&idx=1&sn=b4b69bea6ab5b1379484e0416b682f21&chksm=faa2266fcdd5af79d60e95fc699ad1728fd975d2c39f1318bc78e6a823e972fc76d9522d8c62&scene=21#wechat_redirect)

*   [走进芯时代：AI算力GPU行业深度报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507158&idx=1&sn=9f4a370567cb973c021ccc56d61e1406&chksm=faa224dccdd5adca29edbe3ee98e3544db7a827685f9ffc0c5000a6e0e4bcc7291a27e547d0e&scene=21#wechat_redirect)


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
