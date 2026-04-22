---
eid: 12234f6c26d2567cd168e7bc6fa2a81b3f0b0f47
research_type: T3
priority: 10
is_stale: false
strategic_alert: true
topic_tags: ["us_macro", "strategy", "ai_supplychain"]
---
Rebellions AI：韩国AI芯片新势力


一、战略定位：避开先驱陷阱的“后来者红利”

Rebellions自诩为“第二只吃到奶酪的老鼠”。相比于Groq、Cerebras等第一代AI芯片公司在架构灵活性与生态上的挣扎，Rebellions战略性地把握了进入时机：

*   资源垄断力：它是全球唯一同时获得Samsung和SK Hynix（两大HBM巨头）注资并保障供应的初创企业。

*   韩国举国体制支持：整合了韩国电信巨头KT和SK Telecom的资源，通过合并Sapeon Korea成为韩国首家AI芯片独角兽。


二、技术架构：CGRA粗粒度可配置阵列

Rebellions的核心竞争力在于其Rebel系列芯片采用的CGRA（Coarse-Grained Reconfigurable Array）架构。

*   可编程的硬件逻辑：借鉴了FPGA的可编程性但剔除了其冗余损耗。芯片内部的“神经核心”路由可随推理作业动态调整。

*   场景自适应：


*   预填充阶段（Prefill）：配置为计算密集型的脉动阵列。


*   解码阶段（Decode）：重新编程为注重内存带宽的模式，优化LLM生成效率。


*   先进工艺与封装：采用Samsung 4nm工艺及ICube-S封装（性能对标TSMC CoWoS-S），深度绑定Samsung生态。


三、核心产品：Rebel Quad的市场冲击力

目前的旗舰产品Rebel Quad旨在对标Nvidia H200：

*   核心规格：单插槽集成四个Rebel Single芯片，FP8性能达2PFLOPS，配有4.8TB/s带宽的HBM3E。

*   竞争优势：


*   能效比：在原始性能对标H200的基础上，功耗控制（600W）更优，每瓦特算力领先约20.7%。


*   韩国本地化与主权AI：由于不依赖美国供应链的部分受限环节，正成为亚洲、非洲及中东地区“主权AI”中心避开出口管制的替代方案。


四、生态联盟：Arm Total Design与软件栈

*   Arm+Samsung 2nm愿景：加入Arm生态，利用Neoverse CPU核心与自身加速器集成，目标直指未来的2nm混合计算平台。

*   软件兼容性：基于PyTorch原生开源栈，开发RBLN CCL通信库（对标Nvidia NCCL），并接入主流的分布式推理框架（如Ray、vLLM）。


Rebellions AI硬件产品关键规格表

**规格维度**

**ATOM™ (****边缘与通用推理)**

**ATOM™-Max (****数据中心增强)**

**REBEL-Quad (****旗舰级大模型加速)**

**工艺节点**

Samsung 5nm EUV

Samsung 5nm EUV

Samsung 4nm (ICube-S封装)

**计算引擎**

8x神经核心(CGRA架构)

16x神经核心(双芯片集群)

256x神经核心(4xChiplet)

**半精度算力(FP16)**

32TFLOPS

64TFLOPS

1PFLOPS

**低精度算力(FP8)**

/

/

2PFLOPS

**整数算力(INT8/4)**

128TOPS/256TOPS

256TOPS/512TOPS

支持多精度混合计算

**显存容量**

16GB GDDR6 (ECC)

最高32GB GDDR6

144GB HBM3E (12层堆叠)

**显存带宽**

256GB/s

512GB/s

4.8TB/s (有效带宽~2.8TB/s)

**片上SRAM**

64MB NoC互连

128MB 线性扩展

256MB 分布式L1缓存

**芯片间互连**

PCIe 5.0

PCIe 5.0 / 自研总线

UCIe-Advanced (1TB/s)

**典型功耗(TDP)**

60W-150W (可调)

300W

600W

**产品形态**

单槽FHFL PCIe卡

双插槽或定制模块

PCIe全高全长卡 / 定制OAM

Rebellions AI组建HBM与Arm联盟挑战Nvidia

全球AI推理芯片初创公司的数量众多，确切地说有整整几十家。但只有一家公司同时获得了三大HBM堆叠内存制造商中两家的注资，并得到本土两大电信巨头的鼎力支持。鉴于能够获得HBM配额是制造数据中心级AI加速器的先决条件，韩国初创公司Rebellions AI虽然起步较晚，但其切入市场的时机堪称完美。

不仅Samsung和SK Hynix为其供应HBM内存，Samsung还是该公司的代工合作伙伴。Rebellions正致力于利用这些资源优势，将其AI加速器从韩国本土推向全球这个对矩阵运算近乎狂热的市场。

回顾第一波AI初创公司（包括Groq、Cerebras Systems、SambaNova Systems、Graphcore、Nervana Systems和Habana Labs），它们大多在自身架构和资金压力下挣扎；而在Nervana和Habana的情况下，被昔日巨头Intel吞并后几乎销声匿迹。

“我常说，第一只老鼠掉进陷阱，第二只老鼠才能吃到奶酪，”Rebellions首席业务官Marshall Choy接受采访时表示。

Choy曾在Sun Microsystems负责技术产品与解决方案工程长达12年，并在2010年Sun被Oracle收购后，继续在Oracle工程系统部门担任相同职务超过8年，深谙从互联网泡沫繁荣到技术常态化的转型逻辑。他还是SambaNova的创始团队成员，曾任产品副总裁及首席客户官，一个月前刚刚加入Rebellions。

“坦白说，第一波AI加速器缺乏灵活性和适应性，从未在市场上取得真正意义上的成功，”Choy继续道，“作为第二代参与者，我们就是那只耐心的‘第二只老鼠’。随着生态系统的成熟，我们战略性地把握进入各类市场的时机，显著降低了创新风险。”

试图挑战Nvidia、AMD以及来自超大规模数据中心运营商、云构建者和模型构建者的自研AI加速器，并非Rebellions在2020年9月成立时的初衷，当时其目标是为高频交易公司打造AI推理加速芯片。但正如Nvidia起步于3D图形，后转向HPC仿真与建模，最终深耕AI领域并引领市场十余年一样，行业发展往往会超出预期。

一、晨曦之国

Rebellions总部位于韩国首都首尔。韩国作为工业和金融强国，是全球第14大经济体，预计2025年GDP将达到1.86万亿美元（美国以30.6万亿美元位居第一，其次是中国19.4万亿美元；欧盟约为21.1万亿美元）。

公司拥有四位联合创始人，由Sung-hyun Park担任CEO。Park在KAIST（韩国科学技术院）获得学士学位，并在MIT获得电气工程与计算机科学硕士学位（辅修金融）。随后，Park在Intel担任高级研究科学家两年，并在Samsung Mobile短暂任职，随后在SpaceX的Starlink部门担任ASIC设计师，并在Morgan Stanley负责超低延迟股票交易系统设计，最终创立了Rebellions。


Jinwook Oh是公司联合创始人兼CTO。Oh毕业于首尔国立大学并在KAIST获得高级学位，KAIST与韩国科学技术信息研究所（KISTI）在HPC及AI领域有紧密合作。Oh在加入IBM Research之前，曾在KAIST长期与Microsoft和Texas Instruments合作研究近似计算、粗粒度可重构阵列（CGRA）及神经网络加速器。CPO Hyoeun Kim同样毕业于KAIST，曾任职于Maxwave及Samsung Electronics，并在医疗AI独角兽Lunit担任CPO。最后一位创始人Sungho Shin则是首尔国立大学的AI与算法研究员。

Rebellions在2020年和2022年完成A轮融资（共6100万美元），2024年的B轮由KT Corp（原韩国电信）领投，沙特阿美（Saudi Aramco）风险投资部参投。C轮融资由Arm Holdings领投，跟投方包括Samsung Ventures、Pegatron VC、Korea Development Bank、Korelya Capital、Kindred Ventures和Top Tier Capital。2024年12月，SK Telecom旗下的Sapeon Korea（同样获SK Hynix投资）与Rebellions合并，SK Telecom正式成为其投资者。通过此次合并，Rebellions成为韩国首家AI芯片独角兽，其估值达到15亿美元甚至更高。

关键背景在于：SK Telecom和SK Hynix均隶属于韩国第二大财阀SK集团，而Samsung集团则是最大的财阀。这两大巨头同时投资Rebellions并供应HBM，且Samsung还承担了代工任务。

虽然Rebellions早期的Ion芯片采用TSMC 7纳米工艺，但随后的Atom推理加速器转向5纳米。而目前的Rebel系列芯片是目前的关注焦点，其目标是竞争数据中心级GPU，采用Samsung 4纳米工艺制造。事实上，Rebellions正在协助Samsung推动该工艺的量产，因为IBM在Power11处理器上并未选择该工艺，而是坚持使用Samsung的改进型7纳米。

近期，Rebellions加入Arm Total Design生态系统，使基于Arm Neoverse设计的CPU能与Rebellions的Atom或Rebel加速器集成，利用Samsung即将推出的2纳米工艺打造混合计算平台。此外，Rebellions还与Marvell合作，利用其SerDes、芯片间互连和先进封装技术，为亚洲、非洲或中东等不受美国出口管制约束的主权AI中心提供定制化方案。

这引领我们进入第三代Rebel AI推理芯片。

二、伴随叛逆的呐喊，他们呼唤粗粒度核心……

随着Nvidia GPU、Google TPU和AWS Trainium在混合专家模型时代早期基本锁定AI训练市场，而推理才是真正盈利的领域，Rebellions明智地将Rebel系列芯片的重心放在了推理市场。

Rebel芯片沿用了其前身Atom芯片的架构理念，特别是Oh在IBM时期研究的粗粒度可配置阵列（CGRA）设计，并结合了软件定义的片上网络（NoC）。具体如下：


通过该方案，Rebel芯片上任意两个处理单元（即“神经核心”，Neural Core）之间的路由均可编程，这种网格互连可扩展至Chiplet设计中。其片内及跨芯片的路由调度能根据推理任务的实时流量模式进行动态调整。

CGRA架构最核心的优势在于其神经核心内部的缓存、加载/存储单元、张量单元和向量单元均配备了带有自定义指令集的可编程输入缓冲区（IBUF）。这意味着在LLM推理的Prefill阶段，神经核心可以被配置为计算密集型的脉动阵列；而在Decode阶段，则可重新编程为更注重内存带宽的模式。

简而言之，CGRA在借鉴FPGA可编程性的同时，规避了其复杂的电路冗余和效率损失。

与其他AI计算引擎类似，Rebel神经核心内集成了多种计算引擎：


Rebel神经核心上每个计算元素的细节目前保密，但每个核心拥有4MB的L1 SRAM内存。这些单元支持FP16、FP8、FP4、NF4和MXFP4等目前主流的推理精度。Rebel Single上的神经核心在FP16下提供16 TFLOPS算力，在FP8下提供32 TFLOPS。虽然时钟频率尚未官宣，但预计在2GHz左右。

每组8个神经核心通过SRAM块与网格互连耦合，一对这样的分组构成了名为Rebel Single的Chiplet：


Rebel Single配备PCIe 5.0 x16接口、三个UCIe-A互连端口以及HBM3E内存控制器。目前它使用Samsung的HBM3E，但未来很有可能支持SK Hynix的产品。

其HBM3E带宽达1.2TB/sec，PCIe带宽达128GB/sec，三个UCIe端口总带宽达3TB/sec。单颗Rebel Single拥有64个神经核心，共享64MB L1缓存，网格互连为缓存及神经核心分别分配了16TB/sec的带宽。

在Rebel Single芯片的左上角，包含了一个独立的控制模块，由TDMA、CP和Sync Man组成：


命令处理器（CP）由两组四核Arm Neoverse内核组成，配有4MB L2缓存，主要任务是协助同步管理器（Sync Man）和Task DMA，确保计算单元在恰当的时间获取数据。从逻辑上看，它类似于Socket内HBM内存的NUMA控制器。

这些神经核心集群链接在一起，在单个套接字中形成计算引擎。我们假设，从长远来看，多个套接字将使用基于UALink或ESUN的扩展网络互连，甚至是授权的NVLink Fusion互连（Rebellions目前对此保持沉默）。

为了构建更强大的计算复合体，可将四颗Rebel Single互连，形成Rebel Quad：


该示意图显示了四个Rebel Single的组合，称为Rebel Quad。正如你所见，你可以继续增加芯片对，以扩展到非常大的互连计算和内存平面空间。Rebellions甚至展示了将CPU与多颗加速芯片混合封装的可能性：


目前的重点是Rebel Quad，这是目前已落地的成品加速器：


该加速器采用Samsung ICube-S封装技术（类似于TSMC CoWoS-S），集成了四个12层HBM3E堆栈（总带宽4.8TB/sec）和两个PCIe 5.0 x16通道（总带宽256GB/sec）。由于封装结构限制，其中两个PCIe控制器位于Quad复合体的中间。

关于UCIe-A芯片间互连的细节如下：


Rebellions从Alphawave Semi（刚被Qualcomm收购）授权了其UCIe-A控制器。

所有这些努力的结果是，Rebel Quad在FP16精度下提供1 PFLOPS算力，FP8精度下提供2 PFLOPS。目前尚不清楚在FP4精度下吞吐量是否会翻倍。

Rebel Quad功耗为600W，低于Nvidia、AMD的主流产品以及Intel Gaudi 3。具体对比如下：


有趣的是，Rebel Quad目前仅提供PCIe卡规格，但也可根据客户需求提供OAM规格。在原始性能上，它与Nvidia H200基本持平（FP16/FP8性能高出3.4%），但能效比（每瓦算力）高出20.7%。虽然Nvidia B200的性能是其2.2倍，但后者的带宽需求和功耗也成比例增加。

实际性能由于架构差异可能大不相同，我们期待看到真实推理场景下的基准测试对比。

目前价格尚未公布，但可以合理假设Rebellions拥有一定的议价空间，将根据价值定价。随着HBM需求超过供给，发起价格战显然并非明智之举。

Rebel Single已于2024年11月流片（Tape out），Rebel Quad目前正向核心客户提供样片，用于概念验证（PoC）设计。

在硬件架构之上，Rebellions构建了完整的软件栈。它采用基于PyTorch的开源方案，支持Triton推理引擎和vLLM库。此外，公司还开发了高性能集合通信库RBLN CCL（类似于Nvidia的NCCL）。


Rebellions还有一个推理服务层称为Raise，并已完成与Red Hat OpenShift及Ray分布式框架的对接，同时也支持基于容器的Red Hat Enterprise Linux（这是多年前从CoreOS收购而来的技术资产变体）。

\----------

参考文章：Morgan, T. P. (2025, December 23). Rebellions AI puts together an HBM and Arm alliance to take on Nvidia. The Next Platform. https://www.nextplatform.com/2025/12/23/rebellions-ai-puts-together-an-hbm-and-arm-alliance-to-take-on-nvidia/


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）
