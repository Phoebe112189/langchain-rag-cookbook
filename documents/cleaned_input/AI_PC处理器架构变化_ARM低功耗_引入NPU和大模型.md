---
eid: 7a5cedbbb1ded0afb6abcc129097f2db70befd1f
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
AI PC处理器架构变化：ARM低功耗、引入NPU和大模型


本文来自“**AI终端行业精华报告：AI进化加速端侧落地，新一轮浪潮蓄势待发（2024）**”。ARM（Advanced RISC Machine）架构和x86架构是两种主要的处理器架构，它们在设计理念、应用场景和性能特点等方面有显著的差异。

从设计理念来看，ARM架构追求指令集的简化，每条指令执行速度快，能够在较低功耗下高效工作。ARM架构强调节能和高效，适用于电池供电设备。x86架构包含复杂的指令集，能够在一条指令中执行更多的操作。x86架构强调性能和灵活性，适用于需要高计算能力的设备。

从应用场景来看，ARM架构以其高能效和低功耗特性在移动和嵌入式市场占据重要地位，而x86架构以其高性能和丰富的软件生态系统在桌面和服务器市场保持主导地位。

1、ARM架构因其低功耗的特点份额有望逐步提升

ARM架构的低功耗特性是多种设计因素共同作用的结果，包括简洁的指令集、简化的硬件实现、优化的流水线设计、低功耗模式、较少的晶体管数量、专用处理单元的使用以及针对嵌入式系统和移动设备的优化。这些设计特点使得ARM处理器在需要低功耗的应用场景中表现尤为出色。

在AIPC场景下，ARM架构具有更高的能效比，在AIPC中能够提供高效的计算能力，同时保持较低的能耗。ARM架构允许高度定制化，芯片设计者可以根据具体的AI计算需求优化硬件架构。这种灵活性使得ARM架构能够在不同的AI应用场景中提供优化的解决方案。


苹果由x86架构转向ARM架构收获成功，是其市场份额上升的关键因素之一

2020年苹果由x86架构的CPU转向ARM架构CPU，推出M系列芯片。苹果在2020年11月10日正式推出了其首款自研芯片M1，它搭载于MacBook Air (2020 年末)、Mac Mini(2020 年末)、MacBook Pro（13 英寸，2020 年）、iMac、iPad Pro及iPad Air (第五代)上，标志着苹果从使用英特尔处理器转向使用自主研发的芯片，这是一个重要的里程碑。

苹果宣称该芯片在所有低功耗中央处理器产品中性能最佳，同时具有最佳的性能功耗比。

苹果MacOS市场份额提升，有部分原因可能是M系列芯片高能低耗对于其mac产品销量的拉动。根据statcounter数据，2018年MacOS在PC操作系统的占比仅为12.84%，2023年提升至18.71%，而windows操作系统市场份额则从2018年的80.36%下降至2023年的68.28%，根据苹果公司公告数据，2020年四季度推出ARM架构的M芯片后，其mac产品线销售收入在1Q21环比上涨5%，同比上涨70%，增速显著高于全球PC销量的增速。

Rosetta 2确保苹果从x86架构转向ARM架构的过渡期平稳度过

苹果由intel芯片转而使用ARM自研芯片，主要原因是苹果希望根据自己的硬件想法来规划芯片的性能分配，达到高性能低功耗的效果。

苹果在从x86架构向ARM架构转换过程中面临的最大挑战是确保应用程序的兼容性和性能，同时需要平衡硬件设计、操作系统优化、用户体验、生态系统整合和市场竞争等多方面的因素。

Rosetta 2使得macx86架构转向ARM架构平稳过渡。由于当时大量现有的Mac应用程序是为x86架构编写的，为了确保现有的x86应用能够在ARM架构的Mac上运行，苹果推出了Rosetta 2翻译层。Rosetta 2在运行时将x86指令翻译为ARM指令。这种翻译是动态进行的，意味着应用程序在启动和运行时，Rosetta 2会实时进行指令翻译，从而确保兼容性，对于用户而言，Rosetta 2的运行是透明的。用户不需要进行任何额外的操作即可运行他们现有的x86应用程序，只需像往常一样打开应用程序即可。使用Rosetta 2翻译的应用程序与原生运行在x86设备上的体验几乎没有区别。这种无缝体验是苹果致力于确保过渡期间用户不会感受到明显差异的重要组成部分。

ARM架构契合苹果生态系统的一致性和连贯性。苹果的产品生态系统需要保持一致性和连贯性，新的ARM架构设备能够无缝地与现有的iPhone、iPad和其他Mac设备进行协同工作。此外开发者能够轻松地在iOS和macOS平台之间移植应用程序，使整个苹果生态系统更加紧密地集成和协同。


微软逐步完善ARM架构的生态系统

2021年微软推出了ARM64EC，可以将基于X86的应用程序代码转移到基于ARM的代码上，ARM64EC可以看作是连接 x86 和 ARM架构的重要桥梁，它通过提供兼容性和优化性能，促进了两种架构之间的互操作性和协同发展。ARM64EC是一种应用二进制接口（ABI），旨在促进在ARM系统上运行x64应用程序的兼容性。这使得x64应用程序在WOA（Windows on ARM）设备上能够更高效地运行，实现原生执行ARM代码。为了使 ARM 设备能够运行 x86 应用程序，微软引入了 ARM64EC。ARM64EC 允许开发者将现有的x64（即 x86-64）应用程序部分或全部移植到 ARM 平台上，而无需完全重写代码。通过支持 x86 应用程序，ARM64EC 使得 ARM 设备（如基于 ARM 的 Windows 笔记本电脑和平板电脑）能够运行更多的现有软件，从而扩大了这些设备的应用范围和吸引力。

基于ARM架构的一系列软件开始逐步推出。目前Windows on ARM已经有87%的应用是ARM原生应用，仅剩13%需要用到兼容层转译。

2023年，高通骁龙X系列发布后，高通与主要应用开发商密切合作，2024年3月谷歌也发布了 Windows on ARM 原生版完整 Chrome浏览器，可在搭载高通骁龙的 Windows PC 上下载使用。

ARM架构市场份额有望逐年上涨，高通+微软联手发力WOA

根据counterpoint research预测，2027年基于ARM架构的笔记本电脑市场份额有望达到25%。

根据前文分析，当前基于ARM的笔记本电脑基本来自来自苹果，操作系统为MacOS，而微软的windows操作系统仍然是最受欢迎的操作系统。而制约过往ARM市场份额未能明显提升的主要原因是windows操作系统应用程序与ARM架构的兼容性问题，这一问题已经在逐步解决

高通+微软联手发力推动WOA，Copilot+PC的推出可能是WOA的重要转折点。在Build 2024开发者大会前夕，5月20日微软发布了自家最新的“Copilot+PC”， 是专为 AI 设计的新型 Windows PC，有望开启Windows on ARM新时代。其他各大品牌同步推出Copilot+PC。微软不仅自己推出全新的Copilot+ PC，同时与各大 OEM 厂商（宏碁、华硕、戴尔、惠普、联想、三星）合作全新 Copilot+PC，于 6 月 18 日开始上市。


2、异构计算成为AIPC新品主流，引入NPU成为关键

引入NPU对于提升计算效率、降低能耗与成本具有重要意义。

1）计算效率与性能：NPU专门为神经网络计算设计，能够高效处理大量并行计算任务，显著提高AI应用的性能。例如，在图像识别、自然语言处理和自动驾驶等领域，NPU可以加速训练和推理过程。


2）能耗与成本：与通用处理器（如CPU、GPU）相比，NPU在执行特定AI任务时具有更高的能效比。这对于移动设备和嵌入式系统尤为重要，因为这些设备对功耗和电池寿命有严格的要求。

3）灵活性与可扩展性：现代NPU通常采用可重构设计，能够适应不同的AI模型和算法。这种灵活性使得NPU可以在不同应用场景中高效运行，满足多样化的计算需求 。


AIPC处理器异构计算成为共性，增加NPU本质是为了进行低功耗计算

硬件侧，“CPU+GPU+NPU”的异构架构成为英特尔、高通、AMD新一代AIPC处理器的共性。较传统CPU+GPU增加NPU，NPU专门用于处理人工神经网络计算，三种芯片结合，实现更快速、更高效率的边缘AI模型推理。

2023年12月英特尔推出首款面向AI PC的Meteor Lake酷睿Ultra处理器。酷睿Ultra处理器采用分离式模块架构，由四个独立的模块组成，并通过Foveros 3D封装技术连接。其计算模块首次采用Intel 4制程工艺打造，带有基于Redwood Cove架构的P-Core和基于Crestmont架构的E-Core；核显采用了全新的Alchemist Xe-LPG设计；SOC模块里面包含了2个全新的LP E-Core，用于新型低功耗负载，进一步优化节能与性能间的平衡。同时酷睿Ultra处理器还采用了英特尔首个用于客户端的片上AI加速器“神经网络处理单元（NPU）”，将高能效AI加速提升到了新的高度，带来2.5倍于上一代产品的能效表现。根据公司官网信息，intel计划将在 2025 年之前在超过 1 亿台 PC 上实现人工智能 。

2024年6月，Intel正式发布下一代面向AIPC的移动处理器Lunar Lake，综合算力达到120TOPS，NPU算力达到48TOPS，同时能耗大幅降低。Lunar Lake处理器AI总算力达到120TOPS，其中CPU可提供5 TOPS的算力，驱动轻度AI工作；GPU提供67 TOPS算力提供游戏与创作所需的AI性能；NPU提供48 TOPS算力能够提供AI辅助与创作等功能。经过重新设计，为 x86 的能效设定了新的标准，lunar lake再供电和电源管理方面大幅改进，采用更先进的工艺节点，相较上一代meteor lake能耗降低40%。目前Lunar Lake已有来自20家OEM厂商，超过80款设计，预计第三季度开始出货。

硬件性能大幅提升的同时，intel Ultra依托3D高性能混合架构，功耗实现大幅下降

在AI应用方面，英特尔ultra处理器性能显著提升，较上一代性能提升70%，同时也领先AMD上一代产品。根据英特尔公布的对比数据显示，与英特尔Core i7-1370P相比，Core Ultra 7 165H的Generative AI（生成式AI）性能提高了70%；与AMD Ryzen 7 7840U相比，英特尔Core Ultra 7 165H在GIMP Stable Diffusion性能方面提高了5.4倍，在Stable Difference A1111性能方面提高了3.2倍，在Adobe Premier Pro（ColorGrade+场景编辑+导出）方面提高了1.7倍，在Adobe Lightroom Classic（AI照片编辑）方面提高了1.5倍，DaVinci Resolve（渲染+AI遮罩+导出）的性能提高了1.2倍，Wondershare Filmora（A1FX+预览+导出）性能提高了1.1倍。

Ultra系列产品较上一代产品功耗显著降低。除了性能大幅提升，功耗也明显降低，与英特尔Core i7-1370P相比， Core Ultra 7 165H在Zoom视频会议中可降低38%的功耗；相较于AMD Ryzen 7 7840U，在同样的28W超薄设备上，在空闲模式下，英特尔Core Ultra 7165H的功耗要AMD Ryzen 7 7840U低了79%;当功率突破20W后，比苹果M3更快。

Ultra系列功耗的下降核心在于其采用Tile分离模块设计，将中高功耗、低功耗、超低功耗、GPU等负载场景和运算模块分成了不同的Tile。在低功耗场景可以让NPU或者LPE单独承载，CPU和GPU降频或者基本静置，大幅降低功耗。英特尔酷睿Ultra采用全新的3D高性能混合架构，由性能核（P-Core）、能效核（E-Core）和低功耗能效核（LP E-Core）组成。这种设计允许处理器根据不同的应用场景智能地调节核心的活动状态。

AIPC处理器异构计算成为共性，增加NPU本质是为了进行低功耗计算

随着生成式AI用例需求在有着多样化需求和计算需求的垂直领域不断增加，需要专为AI定制设计的全新计算架构。首先需要一个面向生成式AI全新设计的神经网络处理器（NPU），同时要利用异构处理器组合，比如中央处理器（CPU）和图形处理器（GPU）。通过结合NPU使用合适的处理器，异构计算能够实现最佳应用性能、能效和电池续航。

NPU专为实现以低功耗加速AI推理而全新打造，并随着新AI用例、模型和需求的发展不断演进。根据高通《通过NPU和异构计算开启终端侧生成式AI》,在2015年，早期NPU面向音频和语音AI用例而设计，这些用例基于简单卷积神经网络并且主要需要标量和向量数学运算；2016年开始，拍照和视频AI用例大受欢迎，出现了基于transformer、循环神经网络、长短期记忆网络和更高维度的卷积神经网络等更复杂的全新模型，这些工作需要大量张量数学运算，因此NPU增加了张量加速器和卷积加速，大幅提升处理效率；2023年，LLM、LVM赋能的生成式AI使得典型模型的大小超过了一个数量级，因此还需要重点考虑内存和系统设计，通过减少内存数据传输以提高性能和能效。

3、大模型落地端侧提升设备对于内存的需求

大模型的端侧落地，一方面要求算力的提升，另一方面也要求内存空间的提升，由此带来内存需求的提升，单机价值量提升

内存是AI PC的重要组成部分，直接影响整体系统性能和AI任务的实现。随着AI模型变得更大更复杂，AI PC需要更高的内存容量。

在PC市场，微软首批Copilot+PC硬件最低要求是内存16GB DDR5/LPDDR5，以及存储256GB SSD/UFS或更大的存储设备，AI PC有望带动PC平均搭载容量提升，根据集邦咨询预测，DRAM于笔电的单机平均搭载容量年增率约12.4%，后续随着AI PC量产后，2025年成长幅度会更明显。


手机代际AI升级有望推动DRAM需求激增，人工智能（AI）已融入智能手机功能多年，但在高端设备中实施改良的大型语言模型（LLM）可能会导致对 DRAM 的需求上升，并加速最小 NAND 存储容量的淘汰。根据YOLE预计，2023 年，高端智能手机的平均DRAM 容量为 9GB，随着制造商开始整合基于生成式 AI 的功能，预计到 2024 年内容将接近 10GB。

**相关阅读：**

**[**模型即服务：MaaS框架与应用研究报告（2024年）**](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247519391&idx=1&sn=1175453d07ff66c8ef6fec5bdf880228&chksm=faa27495cdd5fd83a9e4af2eb50d1edd7531afcdabd3bb2d3d97c71a96e4d820bc08a701ed83&token=642691505&lang=zh_CN&scene=21#wechat_redirect)**

**[英伟达最新GPU和互联路线图（2024）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247519042&idx=1&sn=a6d8a92b4a3c981b0009231549151faa&chksm=faa27348cdd5fa5ef596524288f594de30adc565d7209696e01c35cc2e0f27eb47d143244012&token=597158320&lang=zh_CN&scene=21#wechat_redirect)**

*   [InfiniBand，撼动不了以太网？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515681&idx=1&sn=48589a00763aa234e22f07424b513ff8&chksm=faa2462bcdd5cf3dbe7a117c2a5d73c5c3cec9d3e0f801c51d32ee28078edde141ff7ac8624a&scene=21#wechat_redirect)

*   [英伟达Quantum-2 Infiniband平台技术A&Q](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510133&idx=1&sn=6fc630ae5c11d680f3c224a5db7d0571&chksm=faa2507fcdd5d969ca578b27a414a93da4ddde464efb7741514d109c655bb6ad9e4a6336899e&scene=21#wechat_redirect)

*   [一颗Jericho3-AI芯片，用来替代InfiniBand？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508114&idx=1&sn=0119183534ceb14642a309a3bb854816&chksm=faa25898cdd5d18ed9bf725bc86bec470f94bf8cbd3f1c53eaa0e298d7bf883e1c799fe43ffc&scene=21#wechat_redirect)

*   [RoCE技术在HPC中的应用分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247502818&idx=1&sn=098ea9fb709d23160862866739101a5a&chksm=faa233e8cdd5bafe29f8657943d4cb0ef2d1a58ed5096bae8a5d65f7c4dd4ee0f690b4f5f277&scene=21#wechat_redirect)

*   [GPU集群：NVLink、InfiniBand、ROCE、DDC技术分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746941&idx=1&sn=f155bcaae02c4c9c0c97d1ab58598a60&chksm=83e8f65cb49f7f4ac27bea816c8344120a267a8cce49e166cd74b64da42982eb2645be38f99c&scene=21#wechat_redirect)

*   [InfiniBand高性能网络设计概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746639&idx=1&sn=d12e2887add2d520f89bbc44221fe231&chksm=83e8e96eb49f60784eaa307da8d45c3a71940d9051ab152ba165beffcb5004080d5610dcde79&scene=21#wechat_redirect)

*   [一文了解InfiniBand和RoCE网络技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746445&idx=1&sn=f323ccd4c68aef2243f930207ad87411&chksm=83e8e82cb49f613a7bcd235ac3f155d6d40853fe0df8a2e1fe37f014cc4a95fb755679557cb1&scene=21#wechat_redirect)

*   [关于InfiniBand和RDMA网络配置实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736160&idx=1&sn=855d05ac0d0040534284052cf2de9bcc&chksm=83e8c041b49f49577a00ebea361c03560a169a7d88c9586f2dcc0c597a165f0287ba23d3291a&scene=21#wechat_redirect)

*   [工业交换机研究框架（2024）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746932&idx=1&sn=829784d2851997f0e2415c24655a7701&chksm=83e8f655b49f7f434d84a7c97c4362debe1fc3d69e113c5ae3e6957d0665232fae6ad441c8d9&scene=21#wechat_redirect)

*   [中国交换机行业短报告（行业概况、分类、架构、市场规模、竞争格局 、产业链等）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745882&idx=1&sn=56b06fc4ec1f8ebe5c9d496a4b3623ac&chksm=83e8ea7bb49f636dceabc3d070b0df3821ed1750431ae395bf10fa78bfabe0ffdf1462a4504c&scene=21#wechat_redirect)

*   [聊聊AI需要什么样的交换机？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745256&idx=1&sn=c9f4806e48bf2ad80846d7b47de02af2&chksm=83e8efc9b49f66dfe801be2e75bec13c3298e5c2590a0138669b437fc6530a3c95ade35ea92c&scene=21#wechat_redirect)

*   [2023年以太网交换芯片行业报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745243&idx=1&sn=75c3034d8d525420d9ebc06e603e72ac&chksm=83e8effab49f66ec3399e884b20b5c5bff8e493ad2759e2251710736f345124faff29891f05e&scene=21#wechat_redirect)

*   [交换机行业分析（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744465&idx=1&sn=94a51ca7693309f6d315d3588b44585d&chksm=83e8e0f0b49f69e6c3063164632419d2c73d0b519cbe1a44112a28e36de3316183e624aa9de8&scene=21#wechat_redirect)

*   [干货：聊聊交换机和AI有什么关系？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741408&idx=1&sn=aebec1e2d114bef363a60e8e65a542ce&chksm=83e8dcc1b49f55d7bb5f281e41cf4833ae989fb0a3906eb2dc9136f5ddbd9aaeba734de75845&scene=21#wechat_redirect)

*   [交换机产业及厂商分析（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741331&idx=1&sn=bf97fbb59b78d0c7678d95478ebe8d23&chksm=83e8dc32b49f5524f966794ffe2a119cd2b8582409f7d67448d37030ca917e207b228d2d4f32&scene=21#wechat_redirect)

*   [核心交换机链路聚合、冗余、堆叠、热备份](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736866&idx=1&sn=cb63505f20e59ec815cce82624a816ea&chksm=83e8ce83b49f479556309d6d858fbd02861d9066b3335c0101c0bffa17edf71226ad94d854e6&scene=21#wechat_redirect)

*   [InfiniBand高性能网络设计概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746639&idx=1&sn=d12e2887add2d520f89bbc44221fe231&chksm=83e8e96eb49f60784eaa307da8d45c3a71940d9051ab152ba165beffcb5004080d5610dcde79&scene=21#wechat_redirect)

*   [面向E级计算的4款高性能处理器概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740548&idx=1&sn=6cfcceeff52b167cebd66fa52e8bbe66&chksm=83e8d125b49f5833adc3309c0002a0293f31256045e289203020a78aaa389042333b79c3e039&scene=21#wechat_redirect)

*   [基于鲲鹏处理器的高性能计算实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739375&idx=1&sn=afccb02deaeb007623e5a5ead7cf4b7f&chksm=83e8d4ceb49f5dd88d512c53aa0a487a039613c8f6e2525bab87423ec64b4456e9ec95ec593e&scene=21#wechat_redirect)

*   [高性能计算关键组件核心知识](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739369&idx=1&sn=a3f83234fc0fcd4e09d711a22c5c67b6&chksm=83e8d4c8b49f5dde138fe7608a95f4c8d10bc0d72534a6bc99d3c83f60561c0bd46d9a3d7a39&scene=21#wechat_redirect)

*   [一文全解高性能制造仿真技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738975&idx=1&sn=ab3fe53331bbd94cbd6c1fb78ef759be&chksm=83e8d77eb49f5e68618ec0145735877fe9e9a9f29932cd080c2b97f7a0c0ac3af10c29c58475&scene=21#wechat_redirect)

*   [高性能计算：RoCE技术分析及应用](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736522&idx=1&sn=27986044f31655a68b05d390fc74b720&chksm=83e8c1ebb49f48fd4e550e3f86b8e497d33964edc830ba47d05e3b6262a97bbb2170edbfdec8&scene=21#wechat_redirect)

*   [高性能计算：谈谈被忽视的国之重器](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735930&idx=1&sn=22157992ad27ee0d3065f318e5623f95&chksm=83e8c35bb49f4a4d16dc3ad99a3b92e8ddeb5437c9e2c43d1cd2717b9f3839b7c4229d5c52b1&scene=21#wechat_redirect)

*   [高性能计算：RoCE v2 vs. InfiniBand网络该怎么选？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735777&idx=1&sn=8e9b3cc436b2a684fdeb3bfde72aed37&chksm=83e8c2c0b49f4bd65e00543b10c0481b4b7aca432c25609c90ab470d6713800dc625c427ed36&scene=21#wechat_redirect)

*   [高性能网络全面向RDMA进军](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650734046&idx=1&sn=0d247e5b0d01b4ba72d5c76ad7eca354&chksm=83e93bbfb49eb2a95f869dd5c2414095cce0e530a851610ea014ce983c45a8157577cad6fb76&scene=21#wechat_redirect)


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
