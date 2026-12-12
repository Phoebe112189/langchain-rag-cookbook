---
eid: 5cdef5a220bd3e2fba8d0374469e134b4f02c31d
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
为什么GPU对AI如此重要？
==============


GPU在人工智能中相当于稀土金属，甚至黄金，它们在当今生成式人工智能时代中的作用不可或缺。那么，为什么GPU在人工智能发展中如此重要呢？

**相关阅读：**

**[初识RDMA网络传输技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740326&idx=1&sn=089910b94e30a4917d98809e22583d4a&chksm=83e8d007b49f5911f64621f4d02bfbafd30d22935e695714cbe0f9653d151d6e7036f5e079e1&token=520391728&lang=zh_CN&scene=21#wechat_redirect)**

[InfiniBand，撼动不了以太网？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515681&idx=1&sn=48589a00763aa234e22f07424b513ff8&chksm=faa2462bcdd5cf3dbe7a117c2a5d73c5c3cec9d3e0f801c51d32ee28078edde141ff7ac8624a&scene=21#wechat_redirect)

[英伟达Quantum-2 Infiniband平台技术A&Q](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510133&idx=1&sn=6fc630ae5c11d680f3c224a5db7d0571&chksm=faa2507fcdd5d969ca578b27a414a93da4ddde464efb7741514d109c655bb6ad9e4a6336899e&scene=21#wechat_redirect)

[一颗Jericho3-AI芯片，用来替代InfiniBand？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508114&idx=1&sn=0119183534ceb14642a309a3bb854816&chksm=faa25898cdd5d18ed9bf725bc86bec470f94bf8cbd3f1c53eaa0e298d7bf883e1c799fe43ffc&scene=21#wechat_redirect)

[RoCE技术在HPC中的应用分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247502818&idx=1&sn=098ea9fb709d23160862866739101a5a&chksm=faa233e8cdd5bafe29f8657943d4cb0ef2d1a58ed5096bae8a5d65f7c4dd4ee0f690b4f5f277&scene=21#wechat_redirect)

[GPU集群：NVLink、InfiniBand、ROCE、DDC技术分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746941&idx=1&sn=f155bcaae02c4c9c0c97d1ab58598a60&chksm=83e8f65cb49f7f4ac27bea816c8344120a267a8cce49e166cd74b64da42982eb2645be38f99c&scene=21#wechat_redirect)

[InfiniBand高性能网络设计概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746639&idx=1&sn=d12e2887add2d520f89bbc44221fe231&chksm=83e8e96eb49f60784eaa307da8d45c3a71940d9051ab152ba165beffcb5004080d5610dcde79&scene=21#wechat_redirect)

[一文了解InfiniBand和RoCE网络技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746445&idx=1&sn=f323ccd4c68aef2243f930207ad87411&chksm=83e8e82cb49f613a7bcd235ac3f155d6d40853fe0df8a2e1fe37f014cc4a95fb755679557cb1&scene=21#wechat_redirect)

[关于InfiniBand和RDMA网络配置实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736160&idx=1&sn=855d05ac0d0040534284052cf2de9bcc&chksm=83e8c041b49f49577a00ebea361c03560a169a7d88c9586f2dcc0c597a165f0287ba23d3291a&scene=21#wechat_redirect)

[**InfiniBand与RoCE对比分析：AI数据中心网络选择指南**](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247517803&idx=1&sn=0cc2da78dec2f560254b17d9594a50b7&scene=21#wechat_redirect)


### **什么是GPU**

图形处理器（GPU）是一种通常用于进行快速数学计算来渲染图形和图像的计算机芯片专业和个人计算。最初，GPU负责渲染2D和3D图像、动画和视频，但现在它们的应用范围更广，尤其在人工智能领域。

### **GPU应用**

具有嵌入式或离散GPU的电子设备能够流畅地渲染3D图形和视频内容，非常适用于人工智能视觉应用。现代可编程GPU也适用于更广泛的场景，一些常见应用包括：加速实时2D和3D图形应用的渲染；视频编辑和视频内容创建，视频游戏图形，加速图像识别、面部检测和识别等机器学习应用，训练深度学习神经网络。

### **GPU如何工作**

GPU通过使用并行处理的方法工作，多个处理器处理单个任务的不同部分。GPU还有单独的内存用于存储正在处理的数据。这种内存专门设计用于容纳大量的信息，以应对高度密集的图形使用情况。

对于图形应用程序，CPU向GPU发送指令以在屏幕上绘制图形内容。GPU以并行和高速的方式执行指令，将内容显示在设备上，这个过程被称为图形或渲染流水线。

**GPU与CPU：哪个更适合人工智能？**
----------------------

GPU包含数百个或数千个核心，其晶体管比CPU还多，可以进行并行计算和快速的图形输出。

由于其更快的时钟速度和较少的核心，CPU更适合处理日常的单线程任务，而不是人工智能工作负载。而GPU则处理更复杂的数学和几何计算。这意味着GPU在人工智能训练和推理方面能够提供更高的性能，同时也可以受益于各种加速计算负载。

**为什么GPU对于当今的人工智能如此重要？**
------------------------

在人工智能领域，GPU发挥着重要作用，为人工智能的训练和推理提供了出色的性能，在需要加速计算的各种应用中也提供了显著的优势。GPU的关键功能有3个：

### **GPU并行处理**

人工智能模型主要由层层叠加的线性代数方程组成。每个方程反映了一组数据与另一组数据之间的关联可能性。GPU包含数千个核心，这些微小的计算器并行工作，分片处理构成人工智能模型的计算，为人工智能工作负载提供高效的计算能力。此外，GPU核心不断升级以满足人工智能模型的不断变化需求。

### **模型复杂性和系统扩展**

人工智能模型的复杂性以每年10倍的速度增长。前沿大型语言模型（LLM）GPT-4包含超过一万亿个参数，其数学密度令人瞩目。GPU系统通过有效的协作巧妙地应对了这一挑战。它们轻松扩展到超级计算级别，利用快速的NVLink互连和强大的Quantum InfiniBand网络。

### **广泛而深入的GPU软件堆栈**

自2007年以来，不断扩大的英伟达（NVIDIA） GPU软件已经涵盖了人工智能的各个方面，从高级功能到高级应用。CUDA编程语言和cuDNN-X深度学习库为开发人员构建软件提供了基础，例如NVIDIA NeMo。它使用户能够创建、配置和推理自己的生成式人工智能模型。其中许多元素都可作为开源软件提供，这对软件开发人员来说是必不可少的。此外，主要云服务提供商也在NVIDIA DGX Cloud上提供API和服务。

**GPU对人工智能发展的贡献**
-----------------

斯坦福大学人工智能小组的报告强调自2003年以来GPU性能的迅速提升，性能提高7000倍，而性价比提高5600倍。GPU已经成为加速机器学习工作负载的主要计算平台，在近年来显著促进了人工智能的进步。值得注意的是，在过去5年中，主要的人工智能模型都是在GPU上进行训练的，例如ChatGPT的成功，它是一个为超过1亿用户提供服务的大型语言模型。


**GPU在人工智能领域的广阔前景**
-------------------

人工智能对全球经济的预期影响巨大，麦肯锡预测生成式人工智能在各个领域每年可能贡献18.7万亿至31.7万亿。在这个变革的背景下，GPU发挥着优化性能和推动创新的关键作用。

计算机处理器是任何计算系统中至关重要的组件。在这个数字时代，了解CPU、GPU、ASIC和FPGA之间的区别对于优化整体性能至关重要。飞速（FS）将深入探讨CPU、GPU、ASIC和FPGA之间的区别，以增强您的技术知识，并决定如何选择合适的处理器。

**CPU， GPU，ASIC，和FPGA对比分析**
---------------------------

CPU、GPU、ASIC和FPGA是四种计算机处理器类型，在任何计算系统中都起着至关重要的作用，并且对整体性能有着显著影响。每种处理器类型（CPU、GPU、ASIC和FPGA）都具有其独特的优势，为提供高效和有效的计算解决方案做出了自己的贡献。

### **CPU（中央处理器）**

CPU是应用于设备（如计算机、手机、电视等）中的主要芯片。其主要功能是在集成到主板中的各个组件之间传播指令。

**技术原理：**通过协调和管理计算机系统中的各个元素，CPU执行指令并处理数据，完成各种复杂的计算和任务管理。

**应用场景：**CPU专为各种电子设备设计，包括计算机和智能手机，作为核心计算单元负责执行各种软件和应用任务。此外，它对外部外设（如键盘和鼠标）与设备的交互具有重要控制作用。

**区别：**CPU是一种通用处理器，能够处理各种任务。然而，这种通用性其性能可能不如其他专用芯片那样专业。

### **GPU（图形处理器）**

GPU，通常被称为显卡，旨在高效处理图形并将其渲染到屏幕上。它是一种高度专业化的工具。随着计算机能力的提升，GPU的应用范围已经从图形扩展到通用计算任务。

**技术原理：**利用其强大的并行处理架构，能够同时执行大量计算，处理大量图像和图形数据，实现快速渲染和处理图形，提供更出色的视觉体验。

**应用场景：**适用于需要图形加速的任务，如游戏、虚拟现实、3D建模等，以提供更流畅和逼真的视觉效果。近年来，GPU在人工智能、计算机视觉和超级计算等领域发挥着重要作用。

**区别：**GPU具有强大的图形处理能力，能够执行大量简单的计算。由于其架构的限制，它无法取代CPU，但可以与CPU共同工作。

### **ASIC（专用集成电路）**

ASIC是一种专为特定逻辑功能而设计的硅芯片，因此在性能和速度上相对于通用处理器具有优势，但不能快速适应执行其他任务。

**技术原理：**通过将特定算法和功能转化为硬件，实现高效、高性能、低功耗的计算加速，需要根据具体应用进行硬件设计和优化。

**应用场景：**适用于对性能和功耗有严格要求的应用，包括数据中心和人工智能推断等领域。

**区别：**ASIC对于特定任务非常高效，但不能像CPU和GPU那样用于通用计算。ASIC的计算能力消耗较少的功耗、体积较小，且易于安装。

### **FPGA（现场可编程门阵列）**

FPGA也是一种基于硅的半导体，但其架构与其他处理器不同，依靠一组可配置的逻辑块（CLB）通过可编程互连，FPGA可以重新编程以执行多个任务，使同一硬件可以在不同的项目中使用。

**技术原理：**FPGA可以通过可编程逻辑单元和互连实现多种逻辑功能和计算加速。它们具有根据特定要求进行配置和编程的能力，能够适应实际需求。

**应用场景：**FPGA适用于需要灵活性和可重配置性的场景，如通信设备和图像处理，可以快速适应不同的算法和任务需求。

**区别：**与ASIC相比，FPGA在灵活性方面具有明显优势。然而，由于其增加的复杂性，FPGA通常需求功耗较高，因此不太适合对能源效率或极端便携性要求严格的项目。

**怎样选择CPU， GPU，ASIC，和FPGA**
---------------------------

在选择满足计算需求的处理器时，有多种选择：

CPU（通常在日常设备中使用的处理器）提供可靠的性能，功耗相对较低。

由于其出色的计算能力，GPU的应用主要集中在大规模扩展计算能力的高性能计算上，未来将深入到人工智能计算（AIGPU）领域。

ASIC表现出色，但专注于单一任务。ASIC在人工智能深度学习领域并没有得到广泛应用。在比特币挖矿领域，它展现了其高计算能力，低功耗，低价格和强大的专用性。谷歌最近发布专门用于人工智能深度学习计算的TPU，实际上也是一种ASIC。

与ASIC相比，FPGA具有更大的灵活性，但需要更高的功耗。GPU专为图形处理而设计，由于其强大的并行处理架构，在通用计算任务中表现出色。

**相关阅读：**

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
