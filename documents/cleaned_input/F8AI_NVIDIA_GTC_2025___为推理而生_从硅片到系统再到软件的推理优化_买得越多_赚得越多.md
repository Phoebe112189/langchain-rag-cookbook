---
eid: 66957045a9f7
is_stale: false
matched_chains:
- core:NVIDIA
- core:CUDA
- core:H100
- core:H200
- core:B200
- core:GB200
- core:HGX
- core:NVLink
- core:NVSwitch
- storage:HBM
- storage:HBM3
- storage:HBM3E
- packaging:台积电
- packaging:CoWoS
- packaging:CoWoS-S
- packaging:CoWoS-L
- packaging:小芯片
- optical:800G
- optical:CPO
- optical:共封装光学
- optical:LPO
- pcb:CCL
- asic:TPU
- M7:NVIDIA
- M7:GOOGL
- M7:Google
priority: 8
research_type: T3
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58SbmjWiaqdYyAzURI4CBQeXa6ibuYkHj50IfJIgxiby915qaYCTETnOSRQ/0?wx_fmt=jpeg)

NVIDIA GTC 2025 – 为推理而生，从硅片到系统再到软件的推理优化，买得越多，赚得越多
=================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

**推理代币爆炸式增长** 
--------------

  

AI 模型的进展速度大大加快，在过去六个月中，模型的改进速度比前六个月更快。这一趋势将持续下去，因为三个扩展定律叠加在一起并协同工作：训练前扩展、训练后扩展和推理时间扩展。

  

今年的 GTC 致力于解决新的扩展范式。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58pUDfmJOX4dOmvKJwXjWOEu44aC6PbCqibFfAbZibKHd18ia0kTM9jnrRA/640?wx_fmt=png&from=appmsg)

来源：Nvidia

Claude 3.7 展示了软件工程的惊人性能。Deepseek v3 表明上一代模型功能的成本正在大幅下降，从而推动了进一步的采用。OpenAI 的 o1 和 o3 模型表明，更长的推理时间和搜索意味着更好的答案。就像训练前定律的早期一样，在训练后添加更多计算以进行这些模型的计算是没有限制的。今年的 GTC 专注于实现智能和代币的爆炸式增长。Nvidia 专注于将推理成本提高 35 倍，以实现模型的训练和部署。

  

去年的口号是“买得越多，省得越多”，但今年的口号是**“省得越多，买得越多”。Nvidia**在硬件和软件方面的路线图中提供的推理效率解锁了推理和代理，以经济高效的方式部署模型和其他转型企业应用程序，从而实现广泛的扩散和部署——这是杰文斯悖论的经典例子。或者用 Jensen 的话来说：**“买得越多，赚得越多”。** 

  

市场对此感到担忧。人们担心的是，DeepSeek 式的软件优化和 Nvidia 驱动的硬件改进不断增加，导致_成本过高_，这意味着对 AI 硬件的需求会下降，市场将出现象征性供过于求的情况。价格确实会影响需求，随着智能价格的下降，智能能力的前沿不断推进，然后需求就会增加。由于推理成本，当今的能力在成本上受到限制。AI 对我们生活的实际影响仍处于起步阶段。随着成本下降，净消费反而会增加。 

  

对代币通缩的担忧类似于讨论光纤泡沫导致的每包互联网连接成本下降，而忽略了网站和互联网驱动的应用程序对我们的生活、社会和经济的最终影响。关键区别在于带宽需求受到限制，而随着能力的大幅提升和成本的下降，对智能的需求将无限增长。

  

Nvidia 提供了支持杰文斯悖论案例的数字。模型现在需要超过 100T 令牌，而推理模型需要 20 倍以上的令牌和 150 倍以上的计算。  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58p6vxBQpWnFacPo5hM2M1A7r5wTCzn6tdxNTjtvXzPCGDibB3UsuEDPw/640?wx_fmt=png&from=appmsg)

来源：Nvidia

测试时计算需要数十万个 token/查询，每月有数亿个查询。训练后扩展，即模型的学习阶段，每个模型需要数万亿个 token，训练后的模型有数十万个。此外，代理 AI 意味着多个模型将共同努力解决越来越难的问题。  

  

**Jensen Math 每年都会发生变化**  
--------------------------

  

---

每年，詹森都会为行业制定新的数学规则。詹森数学以令人困惑而闻名，而今年，我们又发现了第三条新的詹森数学规则，这让情况更加混乱。 

第一条 Jensen 数学规则是，Nvidia 的总体 FLOP 以 2:4 稀疏度（_无人使用_）与密集 FLOP 来表示，这是真实世界的性能指标 - 这意味着 H100 的 FP16 的 989.4 TFLOP 被引用为 1979.8 1 TFLOP。

Jensen 的第二条数学规则是，带宽应以双向方式引用。NVLink5 被引用为 1.8TB/s，因为它的传输速度为 900GB/s，接收速度为 900GB/s。这些是为规格表加在一起的，但在网络世界中，标准是引用单向带宽。 

  

现在，出现了第三条 Jensen 数学规则。GPU 数量是根据封装中的 GPU 芯片数量而不是封装数量来计算的。从 Rubin 开始将采用此命名法。第一代 Vera Rubin 机架将被称为 NVL144，即使系统架构与 GB200 NVL72 相似，具有相同的 Oberon 机架和 72 个 GPU 封装。第一代 Vera Rubin 机架将被称为 NVL144，即使系统架构与 GB200 NVL72 相似，具有相同的 Oberon 机架和 72 个 GPU 封装。这对于每个人来说都会很烦人，并且是一个需要不断澄清的问题，但遗憾的是，我们都生活在 Jensen 的世界里。

  

现在，让我们回顾一下路线图。 

  

---

GPU 和系统路线图
----------

  

---

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58zBn80VXSzrTxC2ibaxmsD7JdH2WJq3d0Ue3VKoXYhaR5olNicz0tiab6A/640?wx_fmt=png&from=appmsg)

来源：Nvidia

  

---

布莱克韦尔 Ultra B300
----------------

  

---

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58icvdv9KufTqvg5m4zphP10u6OzxjiavnXibGYrp05bD150CeFiaVWAp9sg/640?wx_fmt=png&from=appmsg)

来源：Nvidia

  

Blackwell Ultra 300 已经进行了预览，与我们去年圣诞节分享的细节相比没有任何变化。重新讨论主要规格：GB300 不会作为主板出售，而是作为 B300 GPU 出售，该 GPU 位于可装入口袋的 SXM 模块上，带有 Grace CPU 以及可装入口袋的 BGA。性能方面，与 B200 相比，B300 的 FP4 FLOP 密度高出 50% 以上。内存容量升级到每包 288GB（8 堆 12-Hi HBM3E），但带宽仍为 8 TB/s。

  

这是通过减少许多（但不是全部）FP64 ALU 并用 FP4 和 FP6 ALU 替换它们来实现的。双精度工作负载主要用于 HPC 和超级计算工作负载，而不是 AI 工作负载。虽然这让 HPC 社区感到失望，但 Nvidia 正在商业化并强调 AI，这是更重要的市场。  

  

B300 HGX 版本现在称为 B300 NVL16。它将使用以前称为“B300A”的 Blackwell 单 GPU 变体，现在更名为“B300”。这是双芯片 B300 的一半，并且可能会有更多的通信开销，因为常规 B300 没有高速 D2D 接口来连接单个封装中的 2 个 GPU 芯片。 

  

B300 NVL16 将取代 B200 HGX 外形尺寸，采用 16 个封装和基板上的 GPU 芯片。为了实现这一点，2 个单芯片封装被放置在单个 SXM 模块上（其中有 8 个）。目前尚不清楚 Nvidia 为什么选择这条路线，而不是坚持使用 8 x 双芯片 B300；我们怀疑，更小的 CoWoS 模块和封装基板带来的产量提高是一个关键的动机。请注意，封装技术将采用 CoWoS-L，而不是 CoWoS-S。这是一个重要的决定。CoWoS-S 的成熟度和产能是单芯片 B300A 的原因。这种转变表明 CoWoS-L 已经迅速成熟，与 CoWoS-L 不稳定的开局相比，产量已经稳定下来。  

  

这 16 个 GPU 将通过 NVLink 协议进行通信，并且与 B200 HGX 一样，两个 NVSwitch 5.0 ASIC 将位于两组 SXM 模块之间。 

  

最后，一个新的细节是，与前几代 HGX 不同，B300 NVL16 将不具备 Astera Labs 的重定时器。然而，一些超大规模计算厂商将选择采用 PCIe 交换机。这是我们今年 早些时候向 Core Research 订阅者透露的消息。

  

B300 的另一个重要细节是它将引入 CX-8 NIC，该 NIC 提供 4 个 200G 通道，以实现 InfiniBand 800G 的总吞吐量，与当前的 Blackwell CX-7 NIC 相比，网络速度提高了一倍。 

  

Rubin 规格
--------

  

---

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk585k4goXkleKxqv4Korxl0KJnNwliacKdBQnyicqqJ3ycW4KaSIic2ybYtg/640?wx_fmt=png&from=appmsg)

来源：Nvidia

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58TicaeqrdQlkMtg1YUB6z5ERbOMZK2gk3fq9nJtYOtJH8ZSVgw8q5j7g/640?wx_fmt=png&from=appmsg)

来源：SemiAnalysis

Rubin 将在台积电 3nm 上配备两个光罩大小的计算芯片。这些计算芯片两侧将有两个 I/O 模块，其中包含用于 NVLink、PCIe 和 NVLink C2C IP 的所有 SerDes，从而释放主芯片上的空间以进行更多计算。 

  

Rubin 将提供令人难以置信的 50 PFLOP 密集 FP4 计算能力，比 B300 一代提升了三倍多。Rubin 如何实现这一目标？Nvidia 扩展了几个重要方面：  

1.  如上所述，I/O 芯片释放了空间，可能有 20-30% 的空间可用于更多的流式多处理器和张量核心。 
2.  Rubin 将采用 3nm 工艺、定制的 Nvidia 3NP 或标准 N3P 制造。从 Blackwell 一代的 3NP 到 4NP 使逻辑密度有了很大的提高，但 SRAM 几乎没有缩小。 
3.  此外，Rubin 将具有更高的 TDP（我们估计为 1800W），这甚至可以实现更高的时钟速度。 
4.  接下来是架构扩展。Nvidia 在每一代中都使用越来越大的脉动阵列作为张量核心。我们认为脉动阵列从 Hopper 的 32×32 变为 Blackwell 的 64×64。Rubin 可能会增大到 128×128。更大的脉动阵列提供更好的数据重用和更低的控制复杂性。它们通常更节省面积和功耗。对它们进行编程更具挑战性，因此 Nvidia 不会像 Google 那样将 TPU 的尺寸做到 256×256。这也不利于制造良率。Nvidia 的标线大小单片芯片具有非常高的参数良率，因为其架构具有内置冗余和可修复性，具有许多较小的计算单元。有缺陷的计算单元被禁用，以便实现良率收集。这与 TPU 不同，TPU 具有更少但非常大的张量核心，它们不具备修复有缺陷的逻辑单元的能力。  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58JDEntbRm4WD0ASPRJgzFIibwRicMROZTxibH02ACfou0Kwia2uEic4LoUXg/640?wx_fmt=png&from=appmsg)

来源：SemiAnalysis

Rubin 将再次使用 Oberon 机架架构，就像 GB200/300 NVL72 一样。它将与 Vera CPU（Grace 的 3nm 继任者）配对。请注意，Vera 将拥有由 Nvidia 设计的完全定制核心。Grace 严重依赖 Arm 的 Neoverse CSS 核心。Nvidia 还拥有一个自定义结构，可让单个 CPU 核心在需要时访问更高的内存带宽，而 AMD 和英特尔 CPU 在这方面面临着重大挑战。 

这就是新命名法的用武之地。尽管新机架有 72 个 GPU 封装，但其仍将被命名为**VR200 NVL144**，其中包含 144 个计算芯片（72 个封装 x 每个封装 2 个计算芯片）。Nvidia 是一家革命性的公司，他们甚至改变了我们计算 GPU 的方式！ 

  

_AMD 营销团队应该注意。AMD 没有声称 MI300X 系列可以扩展到 64 个 GPU 世界规模（每个系统 8 个封装 x 每个封装 8 个 XCD 芯片），因此性能被搁置一边，这是一个关键的错失机会。_ 

_/讽刺…丽莎，请不要_  

  

Nvidia 的 HBM 容量将保持一代不变，为 288GB，但升级到 HBM4：8 个 12-Hi 堆栈，层密度相同，为 24 GB。升级到 HBM4 可提高带宽，总带宽为 13TB/s，主要是因为总线宽度加倍至 2048 位宽，引脚速度为 6.5Gbps，这是 JEDEC 标准的当前上限。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58JDEntbRm4WD0ASPRJgzFIibwRicMROZTxibH02ACfou0Kwia2uEic4LoUXg/640?wx_fmt=png&from=appmsg)

来源：SemiAnalysis

它将采用第6代 NVLink，速度翻倍至 3.6TB/s（双向）。这将通过增加通道数来实现，而 Nvidia 仍将坚持使用 224G SerDes。  

  

回到 Oberon，背板将是相同的铜背板，但我们相信这是随着每个 GPU 的通道数增加一倍而电缆数量也增加一倍。 

  

在 NVSwitch 方面，NVSwitch ASIC 也将通过加倍通道使聚合带宽翻倍。  

  

Rubin Ultra规格：
--------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58yYu7N28mc8SHxC1qVQRZVwvdPwgqibpk2ibW4ZDg7k6febHgRWkJ9F2g/640?wx_fmt=png&from=appmsg)

来源：Nvidia

Rubin Ultra 是性能真正提升的地方。Nvidia 将从 8 个 HBM 堆栈直接跃升至 16 个。将有一排 4 个标线大小的 GPU，两侧是 2 个 I/O 小芯片。计算面积增加一倍，计算能力增加一倍，达到 100 PFLOP 密集 FP4。HBM 容量将达到 1024GB，是**普通 Rubin 容量的 3.5 倍以上**。有双堆栈，但密度和层数也会增加。为了在一个封装中获得 1TB 的内存，将有 16 个 HBM4E 堆栈和 16 层 32Gb DRAM 核心芯片。 

  

我们认为该封装将通过基板上的两个中介层进行拆分，以避免使用单个非常大的中介层（几乎 8 倍光罩）。两个中间 GPU 芯片将通过具有 D2D 接口的薄 I/O 芯片相互通信，并且通信将通过基板进行。这将需要一个非常大的 ABF 基板，超出当前 JEDEC 封装尺寸限制（宽度和高度均为 120 毫米）。 

  

该系统总共拥有 365 TB 的快速内存/第二层 LPDDR。每个 Vera CPU 都有 1.2 TB 的 LPDDR，总共 86 TB（72 个 CPU），剩下的 2 TB LPDDR 则由每个 GPU 封装组成。这是自定义 HBM 基片功能的实现。LPDDR 内存控制器被放置在基片上以添加这个额外的第二层内存，它位于 LPCAMM 模块板上封装的旁边。这是 Vera CPU 带来的第二层内存的补充。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk584Mx4Z9VwZmVVONconoClHoUiaibNhr1flHicp94xNyfiaZ7icFD3MXtenPw/640?wx_fmt=png&from=appmsg)

来源：SemiAnalysis

这也是我们将看到 Kyber 机架架构引入的时候。  

  

Kyber Rack 架构
-------------

  

---

其中一个关键新功能是 Kyber Rack 架构。Nvidia 通过将机架旋转 90 度来增加密度。鉴于 NVL576（144 个 GPU 包）配置，这是更大规模世界规模的又一次令人难以置信的密度提升。  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58yYu7N28mc8SHxC1qVQRZVwvdPwgqibpk2ibW4ZDg7k6febHgRWkJ9F2g/640?wx_fmt=png&from=appmsg)

来源：Nvidia

让我们看看 Oberon 机架架构和 Kyber 机架架构之间的主要区别： 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58dYCqylvg81P2udBjxCfj41NMwKT7viaFZO3H2pzbcUy2s1hcdltx1icA/640?wx_fmt=png&from=appmsg)

来源：SemiAnalysis

*   计算托盘旋转 90 度，形成墨盒外形尺寸，以实现更高的机架密度。 
*   每个机架包含 4 个罐，每个罐包括两层，每层 18 个计算盒。 

*   对于 NVL576，每个计算盒中有一个 R300 GPU 和一个 Vera CPU 
*   每个容器总共有 36 个 R300 GPU 和 36 个 Vera CPU 
*   这使得 NVLink 世界总规模达到 144 个 GPU（576 个芯片）

*   PCB板背板取代铜缆背板作为机架内GPU和NVSwitches之间的扩展链路。 

*   这种转变主要是由于在较小的空间内安装电缆的难度增加。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58oTFUa4PpUHf6tXJiaEHYbY8STr96RXGtRdZYydQeVQsoeY990zCwDSQ/640?wx_fmt=png&from=appmsg)

来源：Nvidia

有趣的是，有迹象表明供应链中存在 VR300 NVL1,152（288 个 GPU 封装）Kyber 机架变体（如果算上上面介绍的 GTC 主题演讲中的晶圆，您将计算出 288 个以红色突出显示的 GPU 封装）。我们认为这可能是正在开发的潜在 SKU，它将使机架密度和 NVLink 世界规模从 GTC 2025 上展示的 NVL576（144 个 GPU 封装）翻倍到未来的 NVL1,152（288 个封装）。  

  

值得一提的是，还将推出一款新的第7代 NVSwitch。这是新 NVSwitch 首次出现在中端平台上。这允许更大的交换机聚合带宽和基数，以在单个域中扩展到 576 个 GPU 芯片（144 个封装），尽管拓扑可能不再是全对全无阻塞轨道优化的 1 层多平面拓扑。相反，它可能是一个具有超额订阅或甚至非封闭拓扑的多平面轨道优化的两层网络拓扑。

**Blackwell Ultra 的改进型指数硬件单元**  
--------------------------------

  

所有类型的注意力机制，例如 flash-attention、MLA、MQA 和 GQA，都需要**矩阵乘法**(matmuls) 和**softmax 函数**（逐行缩减和逐元素指数函数）。Matmuls 被称为 GEMM，即通用矩阵乘法，仅适用于神经网络计算的矩阵乘法方面。   

  

在 GPU 中，GEMM 在张量核心上执行。张量核心每一代都在变得更快，但专注于元素级指数计算（softmax）的多功能单元（MUFU）的性能每一代都没有提高那么多。 

  

在 bf16 (bfloat16) Hopper 上，计算注意层中的 softmax 需要占用 GEMM 周期的 50%。这需要内核工程师进行重叠以“隐藏”softmax 的延迟，这使得编写内核变得具有挑战性。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58KfYHURscCoQ49sOEIaf1I34ItA9P9Qky0DO2NOnmlBoSXOliak9KNSQ/640?wx_fmt=png&from=appmsg)

资料来源：Tri Dao @ CUDA Mode Hackathon 2024 

在 FP8（浮点）Hopper 上，计算注意层中的 softmax 所消耗的周期数与 GEMM 完全相同。这意味着，如果您根本不进行任何重叠，则注意层将花费**两倍的时间**。这大约需要 1536 个周期来计算 matmul，然后需要 1536 个周期来计算 softmax。这就是重叠可以提高吞吐量的地方。由于 softmax 和 GEMM 占用的周期数相同，因此内核工程师需要优化一个完美的重叠内核。现实情况是，不可能实现完美的重叠，并且由于阿姆达尔定律，硬件会损失性能。  

  

我们迄今为止描述的挑战已在 GPU 的 Hopper 世界中描述过。这个问题也出现在 Blackwell 的第一轮中。Nvidia 使用 Blackwell Ultra 解决了这个问题，他们重新设计了 SM 并添加了指令来改进这个问题。 

  

在 Blackwell Ultra 上，用于计算注意力机制的 softmax 部分的 MUFU 单元与标准 Blackwell 相比提高了 2.5 倍。这将减轻对完美重叠的要求，以隐藏使用 GEMM 计算的 softmax 计算。借助 MUFU 中的 2.5 倍加速，CUDA 开发人员对重叠具有更高的容忍度，而不会损失注意力内核的性能。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58ricXalpUV5Mh1SCvtRaLE2FOl8BtjWkq5RxufZoRn0WC6MjuaFZOeWg/640?wx_fmt=png&from=appmsg)

资料来源：Tri Dao @ CUDA Mode Hackathon 2024 

这时 Nvidia 的新推理堆栈和 Dynamo 就可以发挥作用了。  

  

---

推理堆栈和 Dynamo
------------

  

---

在去年的 GTC 上，Nvidia 讨论了 GB200 NVL72 的更大的 72-GPU 扩展世界规模如何使其在 FP8 时比 H200 的推理吞吐量提高 15 倍。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58Q1roLZOQGG6TRgIOn9brCKWx4aRsibbKUQiaG3SWib4OOL0Ficeic0KcswA/640?wx_fmt=png&from=appmsg)

来源：Nvidia

Nvidia 并未放慢步伐。它正在加速推理吞吐量的提升——这一次是在多个方面——在硬件和软件领域都发布了新消息。 

  

Blackwell Ultra GB300 NVL72 的 FP4 密集 PFLOP 比 GB200 NVL72 高出 50%，HBM 容量也提高了 50%，这两项功能都将提高推理吞吐量。路线图包括 Rubin 一代网络速度的多项升级，这也将显著提高推理吞吐量。  

  

硬件推理吞吐量的下一次飞跃将伴随着网络规模的扩大，Rubin Ultra 中的 GPU 芯片将从 Rubin 中的 144 个增加到 576 个。而这还只是硬件方面的改进。  

  

在软件领域，Nvidia 宣布推出 Nvidia Dynamo，这是一种开放式 AI 引擎堆栈，专注于简化部署和扩展推理。它有可能颠覆 VLLM 和 SGLang，提供 VLLM 所不具备的多种功能，且性能更高。结合硬件级创新，Dynamo 将再次向右转变吞吐量与交互性曲线，尤其是提高更高交互性用例的吞吐量。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58057bynVVib3pImYOZ8rzuyzhQ73YWax1E6Y8oLLvfTok5yUiaoBVEGzA/640?wx_fmt=png&from=appmsg)

来源：Nvidia

Dynamo 为当前推理堆栈带来了几个新的关键功能：  

*   **智能路由器**
    
*   **GPU 规划器**
    
*   **改进的 NCCL Collective 推理**
    
*   **NIXL – NVIDIA 推理传输引擎**
    
*   **NVMe KV-Cache 卸载管理器**

  

---

智能路由器
-----

  

智能路由器 会智能地将多 GPU 推理部署中的每个令牌路由到预填充和解码 GPU。对于预填充，这意味着确保传入的令牌均匀地分配给提供预填充的不同 GPU，以避免在预填充阶段对任何给定专家造成瓶颈。 

  

同样，在解码阶段，确保序列长度和请求在提供解码服务的 GPU 之间分布良好且平衡也很重要。一些流量较大的专家也可以由 GPU 规划器复制，以帮助保持负载平衡。  

  

路由器还在为模型提供服务的每个副本之间进行负载平衡，这是 vLLM 和许多其他推理引擎不支持的。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58lXQ987kwsLqr01JVzTcYW97uWPQyvXVBQaXehDDkMPTg17AAbvaByQ/640?wx_fmt=png&from=appmsg)

来源：Nvidia

  

---

GPU 规划器
-------

  

---

GPU 规划器 是预填充和解码节点的自动扩展器，可根据一天中自然的需求波动来启动更多节点。它可以在预填充和解码节点的 MoE 模型中实现多位专家之间的一定程度的负载平衡。GPU 规划器启动更多 GPU，为高负载专家提供更多计算。它还可以根据需要在预填充和解码节点之间动态重新分配节点，从而进一步最大限度地提高资源利用率。  

  

这还支持改变用于解码和预填充的 GPU 的比例——这对于深度研究这样的情况特别有用，因为深度研究需要更多的预填充而不是解码，因为这些应用程序需要查看大量的上下文，但只生成相对较少的上下文。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58dv8DKag2FrLwIuIPKP1sBAXqGVA5dMgNwfFYFwglia6ebs4OmalliaaQ/640?wx_fmt=png&from=appmsg)

来源：Nvidia

**改进的 NCCL Collective 推理** 
---------------------------

  

低延迟通信库是 Nvidia 集体通信库 (NCCL) 中的一组新算法，可以为较小的消息大小提供 4 倍的更低延迟，从而显著提高整体推理吞吐量。 

  

Sylvain 在今年 GTC 上的演讲详细阐述了这些新增功能，概述了允许实现这种改进的一次性和两次全归约算法。  

  

由于 AMD 的 RCCL 库是 NVIDIA NCCL 的复制版，Sylvain 的 NCCL 重构将继续扩大 CUDA 护城河，并导致 AMD 的 RCCL 损失数千个工程小时来将 Nvidia 的主要重构同步到 RCCL。虽然 AMD 花费了数千个工程小时来同步 Nvidia 的更改，但 Nvidia 将利用这些时间继续推进集体通信软件堆栈和算法的前沿。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58CxAep4UcHs8jcJdZO9LgZDP85q5whEibrgPayRW2csiaFofd4JEC4Apg/640?wx_fmt=png&from=appmsg)

来源：Nvidia

  

---

NIXL – NVIDIA 推理传输引擎
--------------------

  

---

要从预填充节点传输到解码节点，需要低延迟高带宽通信传输库。NIXL 将使用 InfiniBand GPU-Async Initialized (IBGDA)。目前在 NCCL 中，控制流经过 CPU 代理线程，而数据流直接进入 NIC，而无需经过 CPU 缓冲。但使用 IBGDA，控制流和数据流都不需要经过 CPU，而是直接从 GPU 进入 NIC。 

  

NIXL 还将抽象出 CXL、本地 NVMe、远程 NVMe、CPU 内存、远程 GPU 内存和 GPU 之间发送和接收数据移动的复杂性。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58Tm3dkT8eiaA2gAgvwBoyG4gAOTU4ViamzRJLmHJhg4YvqjRRnFHN83hQ/640?wx_fmt=png&from=appmsg)

来源：Nvidia

**NVMe KVCache 卸载管理器** 
-----------------------

  

---

KV-Cache 卸载管理器通过将之前用户对话中的 KVCache 保存在 NVMe 存储中而不是丢弃它，可以更高效地执行预填充的整体操作。  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58iceYjQ1VyItMQubUrGrkXTZJgadV9LJibggicr1c6ZkLztduoqFb4CagQ/640?wx_fmt=png&from=appmsg)

来源：Nvidia

当用户与 LLM 进行持续的多响应对话时，LLM 需要考虑对话中先前的问题和响应，并将它们也作为输入标记。在简单的实现中，推理系统将丢弃最初用于生成这些先前问题和响应的 KV 缓存，这意味着必须再次计算 KV 缓存，重复同一组计算。

  

相反，使用 NVMe KVCache 卸载，当用户离开时，KVCache 可以卸载到 NVMe 存储系统，直到用户返回对话。当用户在对话中提出后续问题时，可以从 NVMe 存储系统中快速检索 KVCache，无需再次计算 KVCache。 

  

这样可以释放预填充节点的容量来处理更多传入数据量，或者可以减少所需的预填充部署规模。用户还将获得更好的体验，并缩短首次令牌获取时间，因为现在检索 KV 缓存所需的时间比计算时间要少得多。  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58GTgrBPX44HMEOWIYxeOrdyVmxuKRP6almvK25lqmVicsWjGT0232smQ/640?wx_fmt=png&from=appmsg)

来源：Nvidia

在DeepSeek 的第 6 天 GitHub 说明中，研究人员披露了磁盘上 KV 缓存的 KV 缓存命中率为 56.3%，这意味着他们的预填充部署可显著提高效率。我们了解到，当用户进行多轮对话时，此类部署的典型 KV 缓存命中率可能在 50-60% 之间。部署此 NVMe 存储解决方案是有成本的，因为存在一个交叉点，当对话足够短时，重新计算比重新加载更容易、更便宜，但除此之外，节省的成本是巨大的。

  

任何关注DeepSeek 开源周的人都会非常熟悉上述所有技术。上面的内容可以说是快速了解这些技术的最佳场所，而 Nvidia 正在为 Dynamo 提供更多文档。

  

所有这些功能的结果是，推理速度全面提升，令人印象深刻。Nvidia 甚至讨论了在现有 H100 节点上部署 Dynamo 时的改进。从本质上讲，Dynamo 使 DeepSeek 创新民主化，并允许社区中的每个人都能获得开源模型技术所能提供的最佳成果。这使得每个人（而不仅仅是拥有深度推理部署工程台的顶级 AI 实验室）都能部署高效的推理系统。 

  

最后，由于 Dynamo 广泛处理分解推理和专家并行性，它特别有助于个人复制和更高交互性的部署。当然，拥有许多节点是 Dynamo 充分利用其功能并实现有意义的改进的先决条件。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58uWMLbGTTc9mUfVjic6S7pQCDueibok5Y2sDVib2hHbSlPKibGD6Zyld4og/640?wx_fmt=png&from=appmsg)

来源：Nvidia

**AI 总拥有成本 – 成本**下降
-------------------

  

---

在结束对 Blackwell 的讨论后不久，Jensen 强调了这一点，他讨论了这些创新如何使他成为“首席收入破坏者”。他进一步强调，Blackwell 的性能比 Hopper 高出 68 倍，成本降低了 87%。Rubin 预计将带来更多的性能提升——是 Hopper 的 900 倍，成本降低了 99.97%。  

  

显然，Nvidia 正在不懈地追求进步——正如 Jensen 所说：“当 Blackwell 开始批量出货时，你甚至无法免费提供 Hoppers” 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58LHBrqz5oI9iccGTPVHib6Wrz3Vrtwv81JQEOOxGsE8ia2KH9SQSt6iaGsQ/640?wx_fmt=png&from=appmsg)

来源：Nvidia

一段时间以来，我们一直在宣扬类似的信息——强调在产品周期早期而不是后期部署计算的重要性。在去年 10 月发布的AI Neocloud Playbook中，我们解释了这一动态如何加速 H100 租赁价格的下降，这种下降趋势从 2024 年中期开始加速。很长一段时间以来，我们一直在敦促生态系统优先部署 B200 和 GB200 NVL72 等下一代系统，而不是购买 H100 或 H200。  

  

订阅了我们的AI Cloud 总拥有成本 (TCO) 模型的客户已经熟悉了我们期望的代代相传的生产力飞跃，以及这将如何推动这些芯片的 AI Neocloud 租赁定价，以及最终芯片所有者可以获得的净现值。  

  

事实上，我们的 H100 租赁价格预测框架正是 Jensen 所阐述的观点。我们结合对未来安装基数、集群总拥有成本以及未来芯片能力的估计，构建了一条预测价格曲线。到目前为止，该框架具有指导意义。我们于 2024 年 4 月首次向客户发布了我们的 H100 租赁价格预测模型——该模型预测了从 2024 年初到今天的 H100 租赁价格，准确率高达 98%。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58eIOTpF1zTCXO06FKysj8YNuqicotCrFiaCqYEnke3BWPJnA8vJlldCpQ/640?wx_fmt=png&from=appmsg)

来源：AI TCO 模型

**CPO 插入** 
-----------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58Zd1oy8jqph32BicturN2lPoRnUshMKQDibKBictfPR7QYAPC5chAbnBqA/640?wx_fmt=png&from=appmsg)

来源：Nvidia

在主题演讲中，Nvidia 宣布了其首款共封装光学 (CPO) 解决方案，该解决方案将部署在其横向扩展交换机中。借助 CPO，收发器现在被外部激光源 (ELS) 取代，这些激光源与直接放置在芯片硅片旁边的光学引擎 (OE) 一起促进数据通信。光纤电缆现在不再插入收发器端口，而是插入交换机上的端口，将信号直接路由到光学引擎。  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58poOWpOibmsIVRm4clWLAmPiccff3cK7QicicgsowsdtZ16djF38lGCAicQg/640?wx_fmt=png&from=appmsg)

来源：Nvidia

CPO 的主要优势是显著降低功耗，原因如下。就交换机本身而言，由于不再需要数字信号处理器 (DSP)，而且可以使用功率较低的激光光源，因此可以实现显著的节省。使用线性可插拔光纤 (LPO) 收发器也可以实现这种节省，但 CPO 还允许更大的交换机基数，从而使网络扁平化一层 - 允许集群通过使用 CPO 拥有两层网络，而不是通过使用 DSP 收发器拥有三层网络。这意味着可以消除整个层和交换机组，并享受相关成本和功耗节省的好处 - 事实证明，这几乎与收发器在功耗方面的节省一样重要。 

  

我们的分析表明，对于 400k\* GB200 NVL72 部署，从基于 DSP 收发器的三层网络转移到基于 CPO 的两层网络可节省高达 12% 的总集群功耗 – 将收发器功耗从计算资源的 10% 降低到仅占计算资源的 1%。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58RPHQeuo1GGyh1zStAMcPB2vkdyKrsiaM2znr1Ofq8wVb8aicgZobX24w/640?wx_fmt=png&from=appmsg)

来源：SemiAnalysis

  

Nvidia 今天推出了多款基于 CPO 的交换机，包括 Quantum X-800 3400 的 CPO 版本，该产品本身于一年前在 GTC 2024 上首次亮相。它具有 144 个 800G 端口，总吞吐量为 115T，并将包括 144 个 MPO 端口和 18 个 ELS。这款交换机将于 2025 年下半年推出。具有 512 个 800G 端口的 Spectrum-X 交换机也备受关注，因为它可以在高速下允许非常高的基数——从而实现非常快速和平坦的网络拓扑。这款以太网 CPO 交换机将于 2026 年下半年推出。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58HmJ1dvm2BZcEsdKPWIvCIia6LTMmgtI1msZiatp3qJwuPgpyknIIlqoQ/640?wx_fmt=png&from=appmsg)

来源：Nvidia

尽管今天的发布具有开创性意义，但我们仍然认为 Nvidia 在 CPO 领域的发展才刚刚起步。我们认为，从长远来看，CPO 最大的贡献在于将其部署在扩展网络中，它有可能大幅增加 GPU 的扩展网络基数和聚合带宽 - 从而实现更快、更扁平的扩展网络，并为扩展超过 576 个 GPU 的世界规模打开大门。我们将在即将发布的文章中更深入地探讨 Nvidia 的 CPO 解决方案。 

  

**Nvidia 仍是王者，并将降低你的计算成本**
--------------------------

今天，《信息报》发表了一篇关于亚马逊将 Trainium 芯片定价为 H100 价格 25% 的文章。与此同时，Jensen 正在谈论“在 Blackwell 量产后，你不能免费赠送 H100”。我们认为后一种说法非常有力。技术决定了拥有成本，我们到处（也许除了 TPU）都能看到 Nvidia 路线图的模仿者。与此同时，Jensen 正在推动技术的发展。  

  

新架构、机架结构、算法改进和 CPO 是 Nvidia 与其竞争对手之间的技术差异。如今 Nvidia 几乎在所有方面都处于领先地位，当竞争对手赶上时，他们会在另一个进步方向上向前推进。随着 Nvidia 继续其年度节奏，我们预计这种情况将继续下去。有人说 ASIC 是计算的未来，但我们看到，从 CPU 时代开始，快速改进的通用平台很难被击败。Nvidia 正在用 GPU 再次重建这个平台，我们预计他们会领先一步。  

  

祝你好运能够跟上首席收入破坏者的步伐。