---
eid: 482593624bdd
is_stale: false
matched_chains:
- core:NVIDIA
- core:H100
- storage:HBM
- storage:HBM2
- storage:HBM2E
- storage:HBM3
- packaging:Chiplet
- packaging:小芯片
- asic:Marvell
priority: 8
research_type: T2
source_account: 算泥
strategic_alert: false
triage_date: '2026-02-01 19:47:59'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozDAhCqmheXkyzQgBdQcqgViciaTiaH32EoknEMDO2bCdb3gBX27wnr59hPeYr0I0VkrDrc1kHI3obdQ/0?wx_fmt=jpeg)

150TB/s！d-Matrix用3D堆叠技术终结"内存墙"，AI推理迎来光速时代
=========================================

原创 suani suani [算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

算泥社区是集 “AI 大模型开发服务 + 算法 + 算力” 于一体的开源生态社区，欢迎关注！

  

2025年9月，在芯片设计盛会Hot Chips上，一家名为d-Matrix的公司，展示了一项名为3D堆叠数字内存计算(3DIMC)的颠覆性技术，矛头直指整个AI产业最头疼的难题——"内存墙"。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozDAhCqmheXkyzQgBdQcqgVoTew6CJXgyWIZuFxAfFSEfdbpPVzw2o61TMibYfCC5DG2xey4V1Nsow/640?wx_fmt=png&from=appmsg)

随着AI从幕后训练走向台前应用，我们的芯片越来越像一个饿着肚子的性能猛兽，而内存带宽就是那条细细的补给线，根本喂不饱它。d-Matrix的方案简单粗暴又充满想象力：直接把计算单元塞进SRAM(静态随机存取存储器)模块里。结果呢？高达150 TB/s的内存带宽，把传统HBM(高带宽内存)甩开了将近20倍。这为AI推理开辟了一条全新的赛道。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozDAhCqmheXkyzQgBdQcqgVngJ2Zr1dFFVCZ0iaHgDNZyInhGvyrGalBib0BxdgvsYprV7nKjBkssSw/640?wx_fmt=png&from=appmsg)

#### AI算力的'阿喀琉斯之踵'，谁来解救？

聊到"内存墙"(Memory Wall)，这可不是什么新鲜词。早在1994年，Wulf和McKee就提出了这个概念，用来形容处理器和内存之间日益扩大的速度鸿沟。你可以想象一下，CPU(中央处理器)的时钟速度跟着摩尔定律像坐了火箭一样，每18个月翻一番，可DRAM(动态随机存取存储器)的性能每年只愿意慢悠悠地提升7-10%。到了2000年代，处理器都跑到GHz级别了，内存访问时间还停留在几十纳秒，性能瓶颈就这么卡住了。

到了AI时代，这个问题被无限放大。训练一个深度神经网络，权重、激活值、梯度这些数据得在内存和计算单元之间来回倒腾。带宽跟不上，再昂贵的计算核心也只能干瞪眼，系统效率一塌糊涂。特别是现在，大型语言模型(LLM)的参数动不动就几千亿，内存带宽这点"小水管"早就扛不住了。

d-Matrix的创始人兼CTO(首席技术官)Sudeep Bhoja一针见血地指出："行业基准测试显示，计算性能大约每两年增长3倍，而内存带宽的增速仅为1.6倍。结果是昂贵的处理器闲置等待数据到达，造成了严重的资源浪费。"

当然，业界也不是没想过办法。高带宽内存(HBM)技术就是为了救场而生的。通过垂直堆叠DRAM芯片，HBM确实把带宽提上去了。从2013年的HBM1到2022年的HBM3，带宽一路狂飙。

*   **HBM1（2013年）**：每堆栈约128 GB/s带宽，容量约4GB
    
*   **HBM2（2016年）**：带宽提升至约256 GB/s，容量约8GB
    
*   **HBM2e（2019年）**：达到约460 GB/s每堆栈
    
*   **HBM3（2022年）**：带宽达约819 GB/s，容量约141GB
    

但问题是，即便是强如NVIDIA H100搭载的HBM3，那约819 GB/s的带宽在数千个计算核心面前，依然显得捉襟见肘。更别提HBM本身成本高、散热难、延迟高等一系列“富贵病”，让它在AI推理这个要求越来越苛刻的场景下，显得有些力不从心。

#### 把计算塞进内存，一个'离经叛道'的天才想法

就在整个行业都为内存墙头疼的时候，d-Matrix这匹黑马杀了出来。这家公司成立于2019年，创始人Sid Sheth和Sudeep Bhoja是半导体行业的老兵，曾在Inphi（现为Marvell的一部分）共事多年，经手过的芯片出货量超过1亿颗，创造了超过50亿美元的价值。

他们的使命从一开始就非常清晰："将AI从不可持续转变为可实现"，并且精准地瞄准了数据中心推理市场。他们没有走寻常路，而是用第一性原理重新思考，试图在性能、功耗、成本和易用性上找到最优解。

d-Matrix的CEO(首席执行官)兼联合创始人Sid Sheth，这位拥有普渡大学电子工程硕士学位的大佬，展现出了惊人的远见。早在2022年初，也就是ChatGPT引爆全球的前夕，他就公开表示看好transformer架构的未来，并断言它将成为AI计算的主力工作负载。这个在当时看来颇为大胆的预测，后来被证明是神准。他不仅预见了transformer模型的崛起，更洞察到这将引爆AI推理需求的激增，这正是d-Matrix的机会所在。

他们的核心武器，就是数字内存计算(DIMC)。这个想法听起来有点“离经叛道”：打破传统计算和存储分离的冯·诺依曼架构，直接把乘法器集成到内存的位单元里。这么做的好处是立竿见影的，数据不用再长途跋涉于内存和处理器之间，那个困扰计算机科学几十年的“冯·诺依曼瓶颈”被大大缓解了。

与模拟内存计算相比，d-Matrix选择的数字路线优势明显：没有模拟电路的噪声干扰，对未来的AI算法演进适应性更强，还能支持多种数值格式，精度更高。根据d-Matrix的白皮书，这种设计带来的内存带宽，比现在最顶级的HBM高出了整整一个数量级。

在内存介质的选择上，他们也做出了一个关键决策：使用SRAM，而不是更主流的DRAM。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozDAhCqmheXkyzQgBdQcqgV4HOqb68pMv73gC2wx7nHf77FoMefFtiaEEgsFKiae4A5PaCYzxAWKjrw/640?wx_fmt=png&from=appmsg)

没错，SRAM又贵密度又低，但它快啊！功耗还低！对于延迟极其敏感的AI推理来说，这简直是天作之合。d-Matrix用自己巧妙的架构设计和先进的封装技术，硬是把SRAM的短板给补上了。

#### Corsair登场，一块'堆'出来的性能猛兽

d-Matrix当前的主力产品Corsair，被誉为"世界上最密集的集成计算和内存解决方案"，这话可不是吹的。我们来看看这块性能猛兽的肌肉：

单张Corsair卡，集成了3200平方毫米的硅片，上面有2GB的片上性能内存，能提供150 TB/s的恐怖带宽。还有高达256GB的片外容量内存，以及在MXINT8格式下2400 TFLOPs的峰值算力。

如果是双卡配置，所有数据直接翻倍：6400平方毫米的硅片，堆了超过2500亿个晶体管，16个chiplet(小芯片)全连接，MXINT4格式下算力高达19.2 PFLOPs，性能内存4GB，带宽冲到300 TB/s。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozDAhCqmheXkyzQgBdQcqgVb6UCXcGyYbnRU543LzODLRJpfufzRuE7oVA4G4NcE9jx24m8iaB8o3g/640?wx_fmt=png&from=appmsg)

Corsair成功的秘诀之一是采用了chiplet架构。把一个大芯片拆成多个小芯片，不仅能提高良率、降低成本，还能突破光罩尺寸的物理限制。每个chiplet内部，又被划分为更小的单元，并通过专有的片上网络和定制的DMX Link™芯片间互连技术高效通信，实现了无错误、低延迟、低功耗的数据传输。

这种从里到外、层层递进的全连接拓扑结构，是实现低延迟的关键。它确保了数据在系统内部能够像水银泻地一样顺畅流动，为更快的令牌生成速度打下了坚实的基础。

更酷的是，Corsair还是业界首批原生支持块浮点数值格式的硬件之一，现在这种格式已经成为OCP(开放计算项目)的标准，叫做微缩放格式(MX)。它巧妙地结合了整数运算的能效和浮点数的高动态范围，简直是为AI推理量身定制。从MXINT4到MXINT16，再加上对稀疏性、在线量化等高级功能的支持，让Corsair能够灵活应对各种AI模型的需求。

#### 从平面到三维，AI芯片的'升维打击'

就在大家还在惊叹Corsair的强大时，d-Matrix在2025年的Hot Chips大会上，又往前迈了一大步，展示了他们最新的Pavehawk架构，其核心正是革命性的三维堆叠数字内存计算(3DIMC)技术。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozDAhCqmheXkyzQgBdQcqgVYLGdCp7m9vuvCn8zX9DctgVXuxNVeyc5dkfGMOF5GCaTpEqgQo6JeA/640?wx_fmt=png&from=appmsg)

如果说Corsair是在二维平面上把集成度做到了极致，那么Pavehawk就是一次真正的“升维打击”。通过在垂直方向上把内存和计算层堆叠起来，数据移动的距离被缩短到了极致。d-Matrix甚至已经将DRAM三维堆叠在了Corsair chiplet的下方。

为了实现这个构想，他们解决了一系列工程难题：36微米的芯片到芯片堆叠间距，同时还要把热密度控制在0.3W/mm²以下，避免把底下的DRAM给“烤熟”了。从他们已经拿出的3D DRAM测试载体来看，这项技术已经相当成熟。

这次技术跃迁带来的性能提升有多夸张？d-Matrix官方给出的数据是，相比未来的HBM4，3DIMC技术有望实现10倍的内存带宽和10倍的能源效率提升。

d-Matrix的CTO Sudeep Bhoja对此评价道："这些不是渐进式的改进，而是阶跃式的提升，重新定义了大规模推理的可能性。"

这还没完，d-Matrix已经在研发下一代架构Raptor，它将全面整合3DIMC技术，并吸取Pavehawk的经验教训。预计在2026年推出的Raptor，将专为AI代理等实时场景下的快速LLM推理而设计，野心可见一斑。

#### AI推理时代，机遇与变革并行

d-Matrix的崛起，恰好踩在了AI从训练全面转向推理的历史节点上。市场研究机构的数据显示，全球AI推理市场规模预计将从2025年的1061.5亿美元暴增至2030年的2549.8亿美元。这是一个巨大的蛋糕。

AI推理和训练的需求差异，正是d-Matrix这样的专业选手机会所在。推理对延迟的要求是毫秒级的，对功耗和成本极其敏感，而这些恰恰是传统GPU的痛点，却是d-Matrix内存计算架构的优势区。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozDAhCqmheXkyzQgBdQcqgVRqDiacEwTeFTdegDmsCvibo3dRkjZxuH4Whqm3D1yhlOOrWwglm1a19g/640?wx_fmt=png&from=appmsg)

d-Matrix的白皮书宣称，Corsair平台能将AI推理的成本性能和能效都提升3倍，令牌生成速度更是提升10倍。在实际测试中，即便是面对Llama3-70B这样的大模型，它也能做到每个输出令牌的生成时间仅为2毫秒。这样的性能对于实时语音交互、AI代理等应用来说，是决定体验好坏的生命线。

尽管面临着热管理、制造复杂性和来自NVIDIA等巨头的竞争压力，d-Matrix通过持续的技术迭代、开放的生态合作以及专注细分市场的策略，正在稳步前行。他们不仅开发了与硬件协同设计的Aviator软件栈，还积极与OEM(原始设备制造商)和系统集成商合作，让部署变得更加简单。

d-Matrix的故事，预示着在AI推理成为计算主力的时代，传统的计算架构正在迎来一场深刻的范式革命。

通过将内存与计算以前所未有的方式深度融合，d-Matrix不仅为自己，也为整个行业推开了一扇通往更高性能、更低成本AI未来的大门。

参考资料:

https://d-matrix.ai/pdf/d-Matrix-WhitePaper-Technical-FINAL.pdf

https://www.d-matrix.ai/

https://www.d-matrix.ai/scaling-ai-inference-with-3dimc

  

END

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)