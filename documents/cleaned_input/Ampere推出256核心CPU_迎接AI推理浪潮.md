---
eid: 9d56267180c0d7f74c378d468949ac85af9ea0ec
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
Ampere推出256核心CPU，迎接AI推理浪潮


**要点**

*   测试1：80核Ampere Altra CPU对比Nvidia T4 GPU，单位推理成本非常接近，（OpenAI的Whisper自动语音识别系统场景中，Altra CPU的表现显著优于T4）而相较之下，英特尔Ice Lake Xeon和AWS Graviton3芯片逊色不少。

*   测试2：128核的Altra Max M128-30、40核的英特尔Xeon SP-8380、64核的AMD EPYC 7763，Altra Max M128-30表现明显占优。

*   同为60个机架：Altra Max CPU，2400台服务器，成本1720万美元，TPS - 9.01亿TPS，每百万个TPS的价格/性能比为18,979美元；DGX H100，60台服务器，成本2730万美元，TPS - 1.9亿TPS，每百万个TPS的成本为143,684美元，为Altra CPU的**7.6倍**。


\-----\[以下为正文\]-----

服务器CPU需要多少个核心？越多越好，能多则多。

过去二十年来，计算引擎的发展一直围绕着如何在一个插槽中塞入尽可能多的核心和额外功能，并降低每单位功耗和散热量的整体系统价格/性能比展开。

2001年，第一款双核处理器进入了数据中心。大约四年后，登纳德缩放定律（Dennard Scaling）基本停滞，这标志着芯片架构师们最后一次能够免费提升架构的机会结束。当时，摩尔定律依旧强大，但显然已开始显现疲态，因为每个制造节点的晶体管成本虽然在不断降低，但降低的速度却在逐渐减缓。当达到约10纳米的瓶颈时，每个晶体管的成本开始上升而非下降，并且在可预见的未来，这种趋势将持续，直到我们找到替代CMOS芯片蚀刻工艺的技术。

因此，我们期望计算引擎上的核心数量能不断增长，而采用Chiplet技术的插槽正逐渐演变成主板，宛如一个黑洞，吸引着周围的组件。这是因为，任何能维持插槽内部信号稳定的技术，都能提升计算效率和经济效益，尽管转向Chiplet技术可能会对功耗和散热产生一定的挑战。随着互连技术不断发展，它所占用的插槽功耗预算比例也在逐渐增大。然而，采用Chiplet技术不仅提高了产量，降低了制造成本，还带来了行业所期待的灵活性。那么，为何计算引擎插槽必须局限于单一芯片制造商的组件呢？主板的设计历来并非如此。

正是在这样的背景下，为了打造更适合AI推理及其它传统工作负载的计算引擎，Ampere Computing暗示未来将会推出AmpereOne计算引擎。

Ampere Computing最初采用了Applied Micro制造的X-Gene 3核心，这是一家在十年来专注于定制Arm服务器芯片的制造商。在2018年初Ampere成立时，X-Gene 3核心成为了Ampere的重要基石。我们为Ampere Computing的Arm服务器芯片路线图设计了一个“增强版”，其中包括了Magneto这一代号，用于标识2019年的原始eMAG芯片。同时，我们还为最近推出的AmpereOne处理器所使用的自主研发的核心以及AmpereOne芯片世代进行了命名，以避免在谈论公司的芯片阵容时产生混淆。


在路线图上，所标注的日期大致与芯片从晶圆厂出厂并开始供应给早期采用客户的时间相对应。这些芯片通常会在大约一年后实现大规模发货，这在各类ASIC（如交换机芯片）中都是常见的模式。当芯片的速度和规格得到确认，且即将开始大规模发货时，我们称之为芯片的“发布”。

2023年5月，推出的192核的Siryn AmpereOne-1芯片，基于我们称之为“A1核心”的芯片，采用了台积电的5纳米工艺。它是Ampere Computing首个自主研发的Arm核心产品。尽管这是其真正的代号，但为了与后续的AmpereOne芯片相区分，我们将其命名为AmpereOne-1。这款192核的Siryn芯片配备了八个DDR5内存通道，其设计与AWS的Graviton3 Arm服务器CPU类似。AmpereOne-1将所有计算核心集成于单个单片式芯片之上，而内存控制器和I/O控制器Chiplet则环绕在外围。AmpereOne-1有多种SKU可供选择，核心数量分别有136、144、160、176和192个，功耗则从200瓦至350瓦不等，核心频率达3GHz。

在最近一次关于CPU上AI推理的会议中，Ampere Computing首席产品官Jeff Wittich透露，今年晚些时候将发布一款更新的AmpereOne芯片，具备12个内存通道。在产品路线图中，这款芯片被称为Polaris（这是我们为其设定的代号）。这款芯片采用了性能更强、功能更丰富的A2核心。

我们称这款芯片为AmpereOne-2，其DDR5内存控制器将提升33%，根据支持的内存速度和容量，预计容量将增加三分之一，内存带宽可能提升40%至50%。虽然AmpereOne-1的DDR5内存运行在4.8 GHz，但新型芯片可支持高达6 GHz或7.8 GHz的DIMM。如果散热问题得到妥善解决，以7.8 GHz运行的12个内存控制器将使AmpereOne-2芯片的带宽提升2.25倍。我们预计Ampere Computing将可能采用6.4 GHz的DDR5内存，使每个插槽的带宽翻倍，这将有助于其在CPU上进行AI推理的应用。

这款内存控制器的升级可能为未来的AmpereOne-3芯片奠定基础，并计划采用台积电的改进3纳米（准确地说是3N）制程技术。我们推测，这款芯片将采用性能更佳的A2+核心。Wittich确认，未来的AmpereOne芯片正在使用3N制程，目前正在台积电进行蚀刻工序，即将发布。他还透露，这款未来芯片将拥有256个核心。虽然他没有详细介绍Chiplet架构，但表示Ampere Computing正计划在未来设计中采用UCIe（PCIe的插槽内变体）作为Chiplet互连技术。

“我们在计算方面进展相当迅速，”Wittich表示，“这款设计融入了众多其它云特性，涉及性能管理，以充分发挥所有核心的优势。每次芯片发布，我们都会在CPU核心上进行通常被认为是代际变革的改进。每一代产品都带来了众多增强功能。因此，我们将看到性能提升、效率提高以及更多功能，如安全增强功能，这些都发生在微架构层面。但我们已投入大量工作，确保所有AmpereOne芯片在性能上保持高度一致。在这款256核心设计中，我们也采用了Chiplet方法，这是战略发展的又一重要步骤。Chiplet是我们整体战略中不可或缺的一部分。”

我们推测，这款未来的AmpereOne-3芯片可能采用双Chiplet设计，每个Chiplet包含128个核心；或者采用四Chiplet设计，每个Chiplet包含64个核心。

AWS似乎采用了Arm的Demeter V2核心，每个计算Chiplet包含48个核心，从而构建了包含两个Chiplet的Graviton4。此外，Graviton4还配备了十几个DDR5内存控制器。如果AWS能够成功拆分其单片计算芯片，那么Ampere Computing也有可能实现类似的技术。

我们进一步推测，AmpereOne-3可能会支持PCIe 6.0 I/O控制器，这对于AI推理工作负载而言，带宽至关重要。

AmpereOne-3极有可能具备更宽的向量处理能力——考虑到AmpereOne-1已拥有两个128位向量，与Neoverse N1和N2核心相似，但我们认为，这可能需要扩展至四个128位向量，或者可能添加真正的张量核心矩阵数学单元，这可以作为核心的一部分或作为附属组件。尽管存在多种可能性，但有一点可以肯定：Ampere Computing正在全力以赴，力求在CPU上实现技术可行的AI推理。

正如大型语言模型改变了AI市场的格局，使其变得触手可及，英特尔和IBM也在其Xeon 5（前身是Xeon SP）和Power10处理器中添加了矩阵数学单元。我们相信，尽管最初GPT-4需要多达8或16个GPU进行模型托管以实现低于200毫秒的响应时间进行推理，但AI推理将主要继续在CPU上运行。而且，随着GPT-4模型参数规模的扩大，现在已需要大约32个GPU。


在上面测试中，我们使用的机器均运行在Oracle或AWS云（左侧）的单插槽实例上，或者是在测试实验室中的OEM设备（右侧）上。DLRM是Meta Platforms的深度学习推荐引擎；BERT则是Google早期的自然语言转换器；Whisper代表OpenAI的自动语音识别系统；而ResNet-50则是推动整个机器学习AI领域发展的经典图像识别模型。

在左侧图中，80核Ampere Altra CPU，与一块Nvidia T4 GPU加速器，每美元的推理成本非常接近，除了在OpenAI的Whisper自动语音识别系统场景中，Altra CPU的表现显著优于T4，而相较之下，英特尔Ice Lake Xeon和AWS Graviton3芯片的表现则显得逊色不少。

在右侧图中，我们仅测量了四种工作负载的每秒推理次数。此次对比涉及一个128核的Altra Max M128-30、一个40核的英特尔Xeon SP-8380以及一个64核的AMD EPYC 7763。当然，市面上还有许多最新的英特尔和AMD处理器，它们将更多的核心集成在一个插槽中。

不过，Ampere即将推出的192核AmpereOne A192-32X格外引人注目，其整数性能约为Altra Max M128-30的两倍，向量单元性能可能提升1.5倍，甚至在有架构变化的情况下可能达到两倍。我们预测，明年即将面世的256核芯片将在整数和向量性能上实现显著跃升。

值得一提的是，在使用OpenAI Whisper语音到文本平台的对比中，我们以TPS为指标进行了测试：


在whisper-medium模型的测试中，Altra Max M128-30每秒能处理375415个事务，而Nvidia的Hopper H100 GPU则能处理395500个事务。

若考虑到企业级数据中心的实际情况，将机架功率限制在15千瓦是合理的。在此限制下，使用Altra Max CPU在60个机架中部署2400台服务器的成本为1720万美元，可提供TPS高达9.01亿，每百万个TPS的价格/性能比为18979美元。相比之下，仅部署一套DGX H100机架的成本高达2730万美元，能提供的TPS仅为1.9亿，每百万个TPS的成本高达143684美元。显然，CPU推理的价格/性能比高出GPU达7.6倍。

尽管我们尝试通过增加DGX机架数量来提高性能，但购买240个DGX以达到7.6亿个TPS的成本为1.092亿美元，然而价格/性能比并未明显改善。我们推测这可能是因为模型采用了FP16半精度数据处理。若Nvidia转向使用FP8，差距可能缩小一半，但Ampere Computing的Arm CPU的性价比仍然高出Nvidia GPU达3.8倍。随着Nvidia在推理上采用FP4处理，以及Blackwell B100 GPU提供更高的性能，同时AmpereOne-3推出更多核心并提升推理性能，Nvidia与Ampere之间的差距可能会进一步缩小。

但无论如何，在处理数百亿参数规模适中的AI模型时，CPU的作用不容忽视。我们拭目以待这些技术的发展和市场竞争的演变。

尽管如此，我们非常期待看到192核的AmpereOne-2与AMD Genoa EPYC 9004s、AMD Bergamo EPYC 9004s、Intel Sapphire Rapids Xeon SPs以及配备比H100更强大内存的Nvidia Hopper H200s进行对比。Intel预计将于今年第二季度推出的Sierra Forest Xeon 6处理器可扩展至288核，但由于没有AVX-512向量或AMX矩阵数学单元，基本上对AI推理并无太大帮助。


\--【本文完】\---

近期受欢迎的文章：

1.  [2024年计算趋势：云原生和高效计算](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493768&idx=1&sn=1a0978eccd00dbb4795741844493fb32&chksm=ce883383f9ffba957f2a00e1ba1377666818da16badb885335f577b2497dca1bb9b6dfe4a542&scene=21#wechat_redirect)

2.  [重塑HPC：拥抱新范式并追随资金](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247488727&idx=1&sn=4f0089ca6e3baa567671e601123dd33e&chksm=ce8bcfdcf9fc46caccce6cc31d8d4f4361c600ebf109bb86f84ccc2e11b3b926ded4e7b57cce&scene=21#wechat_redirect)

3.  [AWS的AI战略与最新进展（2篇）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494957&idx=1&sn=d3139c85e15960f1a1c3882aa570cde2&chksm=ce883626f9ffbf3062e1b73880679477e03534121a40db3c82014a22532972a76abbc2587f43&scene=21#wechat_redirect)

4.  [AWS re:Invent 2023 - CEO Adam Selipsky 主题演讲（全文）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247491958&idx=2&sn=8792bba8099a4e568cdb3d2c571cff42&chksm=ce883a7df9ffb36b960e5fb26d7aaf4ad8cbd2be958cd43bc50d6a5dfccfae210bc1b4a19049&scene=21#wechat_redirect)

5.  [NVIDIA首席科学家Bill Dally：深度学习硬件趋势](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493827&idx=1&sn=df30f475fe4a8d4345794d5b7e4dee1b&chksm=ce8833c8f9ffbade66d729d036e395de09d83fda34e7edcd166faa9e2562b7660d30dc956926&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/关注领域）


[阅读原文](javascript:;)
