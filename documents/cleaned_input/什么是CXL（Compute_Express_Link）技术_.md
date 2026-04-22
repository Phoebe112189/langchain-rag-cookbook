---
eid: a27069cc49c9ff7d070117239fdb4d2be4956d53
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
什么是CXL（Compute Express Link）技术？


CXL (Compute Express Link) 技术是一种新型的高速互联技术，旨在提供更高的数据吞吐量和更低的延迟，以满足现代计算和存储系统的需求。它最初由英特尔、AMD和其他公司联合推出，并得到了包括谷歌、微软等公司在内的大量支持。


原文：[什么是CXL（Compute Express Link）技术？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743344&idx=1&sn=488e89c1f6a89f65e82903672e78c012&scene=21#wechat_redirect)


一、CXL介绍
-------

CXL的目标：解决CPU和设备、设备和设备之间的内存鸿沟。服务器有巨大的内存池和数量庞大的基于PCIe运算加速器，每个上面都有很大的内存。内存的分割已经造成巨大的浪费、不便和性能下降。CXL就是为解决这个问题而诞生。


CXL技术的背景可以追溯到PCIe (Peripheral Component Interconnect Express) 技术，PCIe是用于连接计算机内部组件的一种标准接口技术。PCIe设备可以发起一个DMA来访问内存，只要知道目标物理地址即可。在CXL之前就有以IBM牵头的OpenCAPI，ARM为代表支持的CCIX，AMD等支持的GenZ和Nvidia自行提出的Nvlink等等多种协议。虽然PCIe已经有了很多改进，但其难以满足现代计算机处理器和加速器之间的高带宽、低延迟通信需求。于是，CXL技术应运而生。


CXL技术的应用场景非常广泛，其中包括数据中心、人工智能和处理器互联等领域。在数据中心领域，CXL技术可以将不同的计算和存储资源进行互联，提高系统性能和效率。在人工智能领域，CXL技术可以使GPU和FPGA等加速器更好地与主处理器进行协作，提高AI模型训练和推理的速度。在处理器互联方面，CXL技术可以实现不同厂商的处理器之间的互联，提高系统的整体性能和灵活性。


二、CXL技术概览
---------

### 2.1、什么是CXL技术？

CXL（Compute Express Link）是一种高速串行协议，它允许在计算机系统内部的不同组件之间进行快速、可靠的数据传输。CXL在2020年推出，由英特尔、戴尔和惠普等公司共同设计。它旨在解决高性能计算中的瓶颈问题，包括内存容量、内存带宽和I/O延迟等问题。CXL还可以实现内存扩展和内存共享，并且可与计算加速器（如GPU、FPGA）等外设通信，提供更快、更灵活的数据交换和处理方式。


CXL技术不仅提供了高速传输，还支持内存共享和虚拟化，使设备之间的协作更加紧密和高效。这种技术有助于满足现代数据中心对大规模处理和分析的需求，同时也能够为AI、机器学习、区块链等新兴应用提供更好的支持。


### 2.2、CXL技术的三种模式：http://CXL.io、CXL.cache和CXL.memory

CXL协议包含三个子协议：

*   http://CXL.io：这种模式可以将内存扩展到外部设备，使得数据的传输速度更快。http://

*   CXL.io通过PCIe总线连接CPU和外部设备，这样CPU就可以与外部设备共享内存，并且可以直接访问外部设备的I/O资源。

*   CXL.cache：这种模式可以通过将内存缓存到外部设备中来提高性能。CXL.cache模式允许CPU在本地缓存中保留最常用的数据，而将不常用的数据保存在外部设备中。这样可以减少内存访问时间，提高整体系统性能。

*   CXL.memory：这种模式可以将外部设备作为主内存使用，从而实现更大的内存容量。CXL.memory模式允许CPU将外部设备看作是扩展内存，从而可以存储更多的数据。这种方式可以提高系统的可靠性，因为即使发生了内存故障，CPU仍然可以通过外部设备继续运行。


http://CXL.io是Compute Express Link（CXL）规范中定义的物理层接口，可以提供比传统PCIe更低的延迟、更高的带宽和更好的可扩展性。


http://CXL.io通过使用SerDes技术（一种将串行数据转换为并行数据以及反向转换的技术），在单个物理通道上同时传输多个不同的数据流。这些数据流可以包括带宽密集型的数据流、低延迟的命令和控制信息以及配置寄存器和状态信息。http://CXL.io还支持热插拔和链路训练等高级特性。


http://CXL.io的物理层规范定义了信号的电气特性、时序要求和连接器接口，以确保高可靠性和高性能。http://CXL.io采用4x25Gbps或3x32Gbps的信号速率，并支持单向或双向通信。连接器方面，http://CXL.io采用40个针脚的SMT连接器，其中27个针脚用于数据传输，其余用于电源、地线和时钟信号。


CXL技术的三种类型：

*   Type 1：通过 PCIe 插槽安装的加速卡或附加卡。这些卡可以与现有系统集成，并通过 CXL 接口与 CPU 直接通信以提供更快的数据传输速度。用于网卡这类高速缓存设备。

*   Type 2：具有所有 Type 1 设备的功能，通常用于具有高密度计算的场景。比如 GPU 加速器。

*   Type 3：一种专用的存储设备，与主机处理器直接通信，并且可以使用 CXL 协议来实现低延迟、高吞吐量的数据传输。用作内存缓冲器，用于扩展内存带宽和内存容量。


三、CXL技术的优势

1.  更快的数据传输速度：CXL技术可以实现高达25GB/s的数据传输速度，比目前常用的PCIe 4.0技术还要快。这意味着在数据中心等高性能应用场景下，可以更快地进行数据处理和传输。

2.  更低的延迟：CXL技术可以将CPU、GPU、FPGA等计算设备与内存直接连接，避免了传统的I/O总线带来的时延，从而实现更低的延迟，提高了计算效率。

3.  更高的能效：CXL技术支持在多台计算设备之间共享内存，降低了内存冗余，提高了能效。此外，CXL技术还支持内存虚拟化，可以根据应用负载动态分配内存资源，进一步提高了系统能效。

4.  更强的可扩展性：CXL技术可以支持内存扩展，允许在不停机的情况下添加更多的内存容量，从而增加系统的可扩展性，为未来的应用需求做好准备。

5.  更广泛的应用场景：CXL技术不仅适用于数据中心等高性能计算领域，还可以应用于人工智能、区块链、物联网等多个领域。


一句话：支持高带宽、低延迟数据传输、具有更好的灵活性和可扩展性、可以实现混合使用不同类型的硬件设备。


四、CXL技术的应用
----------

### 4.1、计算机系统中的应用

CXL可以用于计算机系统中的许多应用：

1.  高性能计算：CXL可以提供低延迟、高带宽的协议，可用于连接CPU、GPU、FPGA等处理器，在高性能计算中提供更快的数据传输。

2.  存储加速：CXL可以用于连接存储设备，如SSD和NVMe驱动器，以提供更快的存储访问速度。此外，CXL还可以与内存控制器集成，为存储加速提供更大的带宽。

3.  人工智能：CXL可用于连接AI芯片，以提供更快的数据传输，从而提高AI工作负载的性能和效率。

4.  网络加速：CXL还可以用于连接网络适配器，以提供更快的网络传输速度，从而提高网络应用程序的性能。


### 4.2、数据中心中的应用

在数据中心中，CXL可以应用于以下方面：

1.  高性能计算：CXL可以提供比传统PCIe更快的数据传输速度和更低的延迟，从而提高高性能计算的效率和吞吐量。

2.  存储加速：CXL可以将存储加速器与主机CPU直接连接，从而实现更快的数据访问和更高的IOPS，提高存储性能。

3.  AI加速：CXL可以将AI加速器与CPU/GPU/FPGA等处理器直接连接，实现更快的模型训练和推理速度，提高人工智能应用的性能。

4.  大规模虚拟化：CXL可以将多个CPU和内存资源组合成一个大规模虚拟化集群，从而提高资源利用率和灵活性，并降低虚拟化管理的复杂性。


### 4.3、人工智能领域中的应用

在人工智能领域中，CXL可以发挥以下作用：

1.  提高数据传输效率：对于深度学习等任务，需要大量的数据传输和计算，在传统的PCIe互连中，由于数据传输速度慢，往返延迟高，会导致计算效率低下。而使用CXL互连，可以实现低延迟、高速的数据传输，提高计算效率。

2.  加速模型训练：随着深度学习模型变得越来越复杂，需要更多的计算资源来进行训练。使用CXL互连，可以将CPU、GPU和其他加速器设备进行紧密协作，提高模型训练的速度和效率。

3.  实现AI与物联网的集成：CXL技术可以使AI应用程序直接连接到物联网设备，实现更快速的数据处理和响应。这对于需要快速响应的实时应用程序非常重要。

4.  降低能源消耗：CXL技术可以减少传输数据所需的功耗，同时还可以减少系统中的数据缓存，从而实现更高效的能源管理。


五、CXL技术与其他技术的对比
---------------

与PCIe、NVMe等技术的对比：

*   带宽：CXL的带宽比PCIe高得多，CXL 2.0标准最高可以达到32 GT/s，而PCIe 5.0的带宽只能达到16 GT/s。相比之下，NVMe是一种协议而非互连技术，其带宽取决于所使用的互连技术。

*   延迟：CXL和PCIe都具有低延迟的特点，但CXL在延迟方面稍微优于PCIe。NVMe协议在延迟方面表现良好。

*   功能：CXL支持内存扩展、缓存一致性和设备直接内存访问等功能，这些功能不是PCIe或NVMe所具备的。

*   应用场景：PCIe主要用于连接外部设备，如GPU、网卡和存储设备。NVMe主要用于连接固态硬盘。而CXL则更加灵活，可用于连接处理器、存储设备、网络适配器和其他外围设备，适用范围更广。

*   兼容性：由于CXL是相对较新的技术，许多旧设备可能无法与其兼容。PCIe则已经成为了一种通用的连接标准，并且得到广泛应用。

*   成本：目前来看，CXL硬件和设备的成本相对较高，而PCIe则更加普及和经济实惠。


CXL和CCIX都是用于连接不同芯片之间的高速互联标准，但它们在一些方面存在差异。以下是CXL与CCIX的主要对比：

1.  性能：CXL标准提供了更高的带宽和更低的延迟，使其在高性能计算、机器学习、人工智能等领域中具有优势。而CCIX标准则专注于低功耗和高可靠性，适用于物联网、移动设备等场景。

2.  兼容性：CXL标准基于PCI Express协议，因此与现有的PCIe接口兼容。而CCIX标准则需要使用新的物理层和控制层，在一定程度上限制了其兼容性。

3.  应用场景：CXL标准适用于需要高性能和更强的内存扩展的场景，例如大型服务器集群和超级计算机。而CCIX标准则适用于需要低功耗和高可靠性的场景，例如数据中心、物联网、移动设备等。

4.  支持的架构：CXL支持x86、Power和ARM等多种处理器架构。而CCIX则专注于ARM和Power架构，对于x86架构的支持有限。


六、实现CXL技术的挑战及解决方案
-----------------

CXL技术的实现面临以下挑战：

1.  复杂性：CXL技术的实现需要高度复杂的系统设计和集成，这意味着需要适应不同的硬件、软件和工具。

2.  安全性：由于CXL技术涉及到底层硬件操作，并且可能涉及多个设备之间的数据共享，因此安全风险是一个重要考虑因素。需要采取适当的措施确保数据安全和隐私。

3.  性能：CXL技术需要提供高速数据传输和低延迟，以满足对计算能力和存储能力的要求。这需要高效的协议和优化的硬件和软件设计。

4.  兼容性：CXL技术需要与现有的接口和协议兼容，以支持旧设备和系统的升级。这需要适当的转换器和中间件。


为了解决这些挑战，可以采取以下方案：

1.  标准化：制定统一的标准和规范，以确保不同厂商的设备和系统之间的兼容性和互操作性。

2.  优化设计：通过优化硬件和软件设计，提高性能和安全性。例如，增加硬件加速、内存缓存和错误纠正功能。

3.  管理数据共享：采取适当的措施来管理设备之间的数据共享，例如访问控制、认证和加密。

4.  提供中间件：提供转换器和中间件，以支持现有系统的升级和兼容性。


七、结论
----

1.  更广泛的应用场景：随着数据中心越来越重要，CXL技术将在更多的应用场景中得到应用，比如超级计算机、AI加速器、网络加速器、NVMe SSD等。

2.  更高的带宽和更低的延迟：CXL技术支持更高的带宽和更低的延迟，这使得它在处理大规模数据时具有优势。

3.  更好的内存扩展性：CXL技术允许多个设备共享同一块内存，这极大地提高了内存扩展性和灵活性，在大型计算集群和超级计算机中应用前景广阔。

4.  更好的兼容性：由于CXL技术基于PCIe协议，因此与现有的PCIe接口兼容。这使得CXL技术具有更好的兼容性和可扩展性。

5.  面向不同处理器架构：CXL技术可以支持x86、ARM和Power等不同的处理器架构，这为不同的系统提供了更多的选择。


**下载链接：**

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


*   [DPU硬件标准化思考与探索（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742841&idx=1&sn=e125e914c7a029b0e15fbaf857ce2aae&chksm=83e8e658b49f6f4e5d4d1722447ae20f16e12065d7afeb0e1897f86cc3a4606e2855c54f7d73&scene=21#wechat_redirect)

*   [DPU：存储、网络等可编程关键应用](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742952&idx=1&sn=529d2ab9b61145d80b9d5582f9f58b9f&chksm=83e8e6c9b49f6fdfb681f957c63fb650c40dd0d2e805e1a478c6c57c809413bb8dbfb00e3a31&scene=21#wechat_redirect)

*   [2023直击DPU：“第三颗”主力芯片](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741382&idx=1&sn=65803ca745ca17f6321af148a2148105&chksm=83e8dce7b49f55f1024f86fcf9f87d71cdb9df151314c960c5c45331614874c66b2ac5c6c7c2&scene=21#wechat_redirect)”

*   [数据中心为什么需要DPU?](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739616&idx=1&sn=3e5cb90a65b0a75f961aba3c0bb6a96a&chksm=83e8d5c1b49f5cd7482f7c4645ed2c14f38fbef0999e0d0ad7c93ff423de483620478bc47584&scene=21#wechat_redirect)

*   [DPU全球混战，国内多家崛起（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739164&idx=1&sn=fa81f4f3641aaad28c92f87239b225de&chksm=83e8d7bdb49f5eabb3db0b77c9f261300a3fce0899ae7aaf814e8c36f70b9fc7342a6df63dde&scene=21#wechat_redirect)

*   [云计算通用可编程DPU发展（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739142&idx=1&sn=669a48b669fc2d6a9cb6dba3bd97effb&chksm=83e8d7a7b49f5eb1bd86dd4c6f7bb7678551f29f577eafc8adbea0754f55b6ee6163df73637f&scene=21#wechat_redirect)

*   [DPU全球格局，国内5家崛起（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738767&idx=1&sn=a5837843f4f03f9528a3f8f5faf6ab11&chksm=83e8d62eb49f5f386508e702a10098cbc03731b79c4bf0e598789301c464eea72eba9f02c786&scene=21#wechat_redirect)

*   [从市场预测，谈DPU产业链发展](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738928&idx=1&sn=81afb03c6bb96a4a5acbeb13a8300753&chksm=83e8d691b49f5f87486d64f5a86556749c9901a77abcc46ce26ad87dd4300ef32f5ead56cf00&scene=21#wechat_redirect)

*   [主流DPU架构实现及技术对比](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735998&idx=1&sn=395763ca1b2cd30f95eef80c4bd9584f&chksm=83e8c31fb49f4a092ad206de3e84a44d4f0e87f08a682793d63af8d0c859443324741e84cd75&scene=21#wechat_redirect)

*   [详解DPU存储、安全卸载及架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504424&idx=1&sn=6a3310ccd3f914c27a8cd17cb1eafe55&chksm=faa22a22cdd5a3345e5e3c42109fae4456060b77c170ad30e43176b220e72e6261def84d15a3&scene=21#wechat_redirect)

*   [详解DPU网络卸载场景及架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504423&idx=1&sn=a48a988befb123bfaa8871cf5588e107&chksm=faa22a2dcdd5a33bfae5434573d205f17c89a4f7dd9988fee26db8b4b7fe61b80bf55c7b9010&scene=21#wechat_redirect)

*   [浅谈DPU产业发展现状](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504375&idx=1&sn=b617bbca5a848d64afbbf12b1952daa9&chksm=faa229fdcdd5a0eb45920d18e6a011e1b9d17b60bdca31ff4c56f3e82f7a97ea19e08221b449&scene=21#wechat_redirect)

*   [DPU性能评测系统框架与测试流程](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247503186&idx=1&sn=23a30e91b14d8765fc747ae2c99d841c&chksm=faa23558cdd5bc4edb3c0a5280dc44a9bc36443b7e396b6becdf89f6b6535860e4acc01f4953&scene=21#wechat_redirect)

*   [DPU编程框架及关键技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247502819&idx=1&sn=595e23e281f3b88eb04dee5300dc75be&chksm=faa233e9cdd5baffa8bc95380e2e409b5677f7dc31bf42f3339cb83cf5b283e0595c279d05db&scene=21#wechat_redirect)

*   [未来网络：SmartNIC/DPU技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247502735&idx=1&sn=a00b361f85b8e8a8e57027ef40e7612b&chksm=faa23385cdd5ba937eee05b46217c7f8c65bf0430bc6560d24c4d30fe41da1f6026ed1e74528&scene=21#wechat_redirect)

*   [收藏：DPU性能基准如何测评？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247501763&idx=1&sn=07c7a128469e20c8f18edf492cb5b5bf&chksm=faa23fc9cdd5b6df6025080bf0741db61b2a447c8f9a99df4a0c2a70c1a5b664f6cd93a333fb&scene=21#wechat_redirect)

*   [2022年中国DPU行业白皮书（最新版）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247501682&idx=1&sn=92ed4d11dbb2add1ba2e49f448594470&chksm=faa23f78cdd5b66eea13ea330524893ae38437edf32c22613d03d91d554bd6923ddf4b1a612f&scene=21#wechat_redirect)

*   [从DPU产业现状，谈英伟达DPU架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247500627&idx=1&sn=1ce6358e18a60a5d13dbf1574b808a41&chksm=faa23b59cdd5b24f18ef86e9018537020c09ff13e0fb3ea2f5ce03d2d0a1509fd606ffd755d3&scene=21#wechat_redirect)

*   [从DPU的崛起谈谈计算体系变革](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247498902&idx=1&sn=af79bbff3b230046d324c17d79aa8a0b&chksm=faa2049ccdd58d8ad6e06e3b0e4079e25e0ac246ed5c0e235c677fb75c490daea992ffbc2827&scene=21#wechat_redirect)

*   [详解：DPU五层架构软件栈模型](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247498381&idx=1&sn=163e6318cbd31f42ea4641411282cc57&chksm=faa20287cdd58b9123609703c2c1c40e2499947a86ad656b76de428b659903f354074f65fcc2&scene=21#wechat_redirect)


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
