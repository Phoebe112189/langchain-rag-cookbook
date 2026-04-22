---
eid: f533d039d7553eecbae342a8163bb48de1937263
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
AmpereOne全新256核12通道Arm CPU即将问世


今日，Ampere的年度视频发布了多项重要更新，其中一款备受瞩目的产品为计划在2025年面市的256核3纳米Arm服务器CPU，它将搭载12通道DDR5内存。据悉，Ampere AmpereOne系列已在规划阶段，预计于2026年正式推出。

Ampere AmpereOne更新

256核12通道Arm CPU即将发布

首先，聚焦产品路线图。AmpereOne采用公司定制的Arm核心，并计划扩展至192个核心。我们在Ampere Altra（Max）上已有多年的研发经验，该设计基于Arm Neoverse核心，每个插槽可扩展至128个核心，并支持DDR4。尽管AmpereOne系列尚未经过测试，但我们已观察到其两种不同平台。一种是8通道DDR5平台，如上图所示；另一种是尚未展示的12通道DDR5平台，但我们在大约一年前的2023年台北国际电脑展上已有所耳闻。其中一个AmpereOne平台创新地采用了分裂主板设计，插槽上下排列并通过电缆连接。我们期待展示这一独特设计。


除了新款SKU，AmpereOne还带来了诸多新功能。首先是AmpereOne FlexSpeed，它能在不重启的情况下提供确定性的时钟速度提升。其次是AmpereOne FlexSKU，它允许在BIOS中调整芯片的核心数量和频率，从而部署更高核心数量的SKU，并重新配置服务器以拥有不同数量的活动核心、时钟频率和TDP。我们已注意到Intel的CPU通过Intel Speed Select Technology - Performance Profile（SST-PP）实现了类似功能。


Ampere表示，AmpereOne将提供比AMD EPYC “Bergamo”更高的每瓦性能。据称，这两款产品自2023年以来一直在出货。我们将在文末附上注释，但值得注意的是，Ampere使用的是其部件的估计得分，并对AMD EPYC Bergamo的性能进行了降级处理，使其标准化为GCC 13的性能。若733 SPECrate2017\_int\_base得分看似低于我们通常期望的950+的Bergamo官方得分，那是由于编译器差异所致。


若Ampere提高时钟速度和电压以获取与Bergamo相近的得分，观察这些部件在效率基础上的接近程度将十分值得关注。将AmpereOne从2.6GHz提升至3.1GHz后，192核的CPU2017整数率增加了78，但功耗也增加了62W，效率为每瓦1.25。按此速度，AmpereOne仍占据领先地位，但若随着V/F曲线的上升，效率未能同步提升，最终可能相差无几。

Ampere还进行了不同应用的机架级比较。


Ampere的另一大亮点是CPU推理的理念。Ampere将其与NVIDIA A10 GPU进行比较，尽管NVIDIA A10是2021年的产品，并非NVIDIA性能最佳之作。但核心思想在于，CPU推理可在通用基础设施上完成，无需部署专用加速器。


Ampere还希望成为其他公司制造的AI加速器背后的CPU核心，作为AI平台联盟的一部分。


作为其年度更新及AI战略的一部分，Ampere特别介绍了在Supermicro服务器中集成的高通AI 100 Ultra加速器方案。我们还评测了搭载16个NVIDIA GPU的Supermicro与Ampere Altra Max平台上的NVIDIA版本。


Ampere还推出了一款Supermicro设备，该设备配备NETINT Smart VPU Quadra T1U，专门用于视频转码。


以下是合作伙伴的幻灯片，内容比我们在2020年Ampere总部所见的Ampere Altra Q80-30行动计划更为丰富。


我们期待Rascom/Noctua也能出现在这张幻灯片上，因为他们在推进高核心数Arm台式机的可行性上做出了努力，如Ampere Altra Noctua NH-D9 AMP-4926 4U和NH-U14S AMP-4926等产品。

结语

我们已经听闻AmpereOne很久了。我曾带着AmpereOne跨越太平洋飞行，它就安置在我座位上方的行李架中，我也曾亲手接触过它。我深知它们的存在并非空谈。


同时，我也认为是时候展示这些芯片的实际性能了，因为Ampere Altra Max在市场上开始显得略显陈旧，尽管它在许多应用场景中仍极具价值。期待我们能尽快展示AmpereOne的风采。

演示文稿结尾注释

鉴于Ampere在展示其竞争对手的测试结果时采用了不同的数据处理方法，如SPEC CPU2017等基准测试的官方结果，我们在此发布以下注释以作说明。


这些幻灯片中包含了更多关于AmpereOne扩展性和功耗的详细数据。


我们相信这些数据将引起大家的兴趣。


\-----

Source:Patrick Kennedy; Ampere AmpereOne Update 256 Core 12-Channel Arm CPU Coming; May 16, 20240


\--【本文完】\---

近期受欢迎的文章：

1.  [英特尔：基于Xeon CPU的AI解决方案](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494248&idx=1&sn=882c0d1a782e3496a185a9545dff8c7d&chksm=ce883163f9ffb8756047e300c2f88c2df023815bc70937d86e1b49f0636a2eb1612f610c82fa&scene=21#wechat_redirect)

2.  [创新之源：RISC-V CPU的崭新视野](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247492322&idx=2&sn=db7527f0e4a6772c5ac9c7fd86c4feb6&chksm=ce8839e9f9ffb0ff0c1ba404e3260987aefce6bd29311c9abac81e3de4ae6ce4acb7f8e0154d&scene=21#wechat_redirect)

3.  [为AI从InfiniBand转向以太网铺路](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495820&idx=2&sn=502f9e43955a4af962c4d823a98bebdd&chksm=ce882b87f9ffa291e8844e2087af3a4209c001956c2017362e137c561471d029dbf6c0f61297&scene=21#wechat_redirect)

4.  [不使用GPU的AI：VMware + Intel](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495588&idx=1&sn=8ba5b664a25ad51f92a2e563ecf4383d&chksm=ce8834aff9ffbdb9a9f417f39617334b3846bdfaf3199152d11a0aff624097ac6f65f4693d23&scene=21#wechat_redirect)

5.  [GPU计算的工作原理](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495461&idx=1&sn=3ae0b64235237bf96050354d224718c2&chksm=ce88342ef9ffbd384785555cb2f26493676f32ea088ce084eaaef011f292c6e96c2116cfe68e&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/单位/关注领域）


[阅读原文](javascript:;)
