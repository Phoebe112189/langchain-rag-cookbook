---
eid: 25c068e17cfe
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:CUDA
- packaging:台积电
priority: 8
research_type: T1
source_account: 算泥
strategic_alert: false
triage_date: '2026-02-01 19:48:02'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsowUDSSoc0ol0ibqbVqumnKVfI47pWNibZfdtWyI5ibYV3RfPKxRObIkZHiarmeNWibEZIURZ1VDicfYo43w/0?wx_fmt=jpeg)

英伟达斥资141亿入股全球EDA巨头新思科技，一场用GPU重构芯片设计的效率革命
========================================

原创 suani suani [算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

算泥社区是集 “AI 大模型开发服务 + 算法 + 算力” 于一体的开源生态社区，欢迎关注！

  

英伟达刚刚宣布，与全球EDA巨头新思科技达成战略合作，斥资20亿美元（约合人民币141亿元）入股新思科技。

12月1日新思科技盘前应声大涨超10%。

英伟达以每股414.79美元的价格入场，用真金白银买入新思科技股份，并非一次财务投资那么简单，而是对芯片制造物理极限的一次算力突围。

这两家位于产业链顶端的公司究竟想干什么。

简单来说，他们把过去需要数周才能完成的芯片光刻计算和物理验证工作，压缩到了几个小时。

用暴力算力和AI算法撕开了效率裂缝。

### 工业软件母机的进化逻辑与垄断版图

要理解这次合作的份量，得先看懂新思科技（Synopsys）这家公司。

在芯片行业，它是处于上帝视角的角色。

新思科技成立于1986年，创始人Aart de Geus博士做了一件彻底改变电子行业的事情：推出Design Compiler，世界上第一个商业化的逻辑综合工具。

逻辑综合的出现，让芯片设计从绘画变成了写作。

工程师只需要用硬件描述语言写出代码，软件就会自动把它翻译成电路网表。

这一步跨越，直接把芯片设计的效率拉升了10倍，也奠定了新思科技在数字前端设计领域长达30多年的绝对统治地位。

随后的几十年，新思科技没有停留在前端。

2002年，它收购了Avant!公司，尽管过程曲折，但这块拼图补齐了它在物理设计层面的短板。

至此，从写代码到生成版图，新思科技打通了全流程。

到了2010年，战略再次升级为从芯片到软件。

芯片不仅要设计出来，还得好用。新思科技开始大规模布局接口IP，比如大家熟悉的USB、DDR控制器，你不需要自己设计，直接买他们的模块放进去就能用。

现在，它是全球排名第二的IP供应商，仅次于ARM。

这就是新思科技的基本盘：左手握着EDA工具链，决定了芯片能不能造出来；右手握着核心IP，决定了芯片好不好造。

它是半导体行业的工业软件母机，任何想要设计高端芯片的公司，都绕不开它的技术栈。

### 物理极限下的算力救赎

现在的芯片行业面临一个巨大的物理难题。

随着工艺制程推进到2nm甚至更小的埃米级，光刻机的工作变得异常艰难。

光刻机使用的光源波长是193nm，要用这么粗的笔，画出2nm的线条，光线会发生严重的衍射和干涉。

为了抵消这种物理效应，必须在掩膜版上进行反向光刻技术（ILT）运算，把掩膜版的图形设计成奇形怪状的样子，以此来预判并修正光线的路径。

这是一个巨大的计算量。

在传统模式下，处理一个全芯片的掩膜数据，需要数万台x86架构的CPU服务器满负荷运行两周。

这不仅耗电，更耗时间。对于分秒必争的消费电子和AI芯片市场，两周的等待是巨大的成本。

这就是英伟达入局的逻辑。

CPU擅长串行处理复杂的逻辑控制，但在大规模并行运算面前效率低下。

而反向光刻技术的本质，就是海量的矩阵运算，这恰恰是GPU的舒适区。

新思科技将光刻软件堆栈，特别是核心的Proteus工具，移植到了英伟达的CUDA架构上，推出了cuLitho项目。

效果是惊人的，原本需要运行数周的工作量，现在只需要8小时。

根据台积电、新思科技和英伟达的联合测试数据，处理同样的工作量，GPU方案的能耗只有传统CPU方案的九分之一。

### 智能体工程师与数字孪生的边界扩张

这次合作并没有止步于加速计算，双方把触角伸向了更前沿的Agentic AI（代理AI）。

目前的AI辅助设计，大多停留在建议层面。

比如新思科技之前的DSO.ai，它能帮工程师在成千上万种布局方案中找到功耗、性能和面积的最优解。

但这还不够，还需要人去操作。

新的合作方向是打造新思科技智能体工程师。

这种智能体AI不再是简单的工具，它具备了自主解决问题的能力。

在芯片设计流程中，经常会遇到时序违例的问题，过去需要工程师手动编写脚本去修复。

现在，基于英伟达算力支持的智能体工程师，可以自动识别问题，拆解任务，并调用工具链进行修复。

它把工程师从繁琐的重复劳动中解放出来，去专注于架构层面的创新。

这种能力的溢出效应十分明显。

新思科技和英伟达将合作范围从半导体扩展到了汽车、航空航天和工业领域。

在汽车行业，软件定义的趋势越来越明显。

一辆智能汽车的研发，不仅仅是机械结构的堆叠，更是电子系统和软件代码的耦合。

利用英伟达的Omniverse平台，结合新思科技的电子系统仿真数据，车企可以在虚拟世界中构建一个高精度的数字孪生体。

这不仅仅是画一张3D图那么简单。这个数字孪生体包含了真实的物理参数。

你可以在虚拟环境中，模拟汽车电子控制单元在极端高温、强电磁干扰下的真实表现。

在物理样车造出来之前，软件和电子架构的验证就已经在云端完成了。

这对于缩短研发周期，降低试错成本，具有决定性的意义。

### 行业格局的底层重构

新思科技首席执行官萨辛·加齐说，这次合作将革新全球计算密集度最高的行业。

这种革新带来的是成本结构的改变。

虽然英伟达的GPU服务器价格不菲，但考虑到计算时间从周缩短到小时，以及电力成本的节省，总体拥有成本实际上是下降的。

更关键的是，它让研发团队有了更多试错的机会。以前跑一次验证要两周，工程师不敢轻易改动设计；现在只要几小时，工程师可以尝试更大胆的架构。

英伟达与新思科技均强调他们的合作并非排他性，将继续与更广泛的行业合作。

其实这种合作，也带来了一种隐性的排他性。

英伟达的CUDA生态本身具有很强的粘性。

新思科技的工具链一旦针对CUDA进行了深度优化，用户为了获得极致的性能，必然会首选英伟达的硬件。

反过来，已经在英伟达硬件上投入巨资的芯片公司，也会更倾向于使用新思科技的软件，以榨干硬件的每一滴性能。

这在无形中抬高了EDA行业的门槛。

后来者如果想要达到同样的效率，不仅要开发出优秀的EDA算法，还得在软件架构上适配GPU加速，这需要巨大的研发投入和生态号召力。

从半导体到航空航天，研发团队面临的挑战本质上是一样的：复杂度指数级上升，而上市时间窗口被死死锁住。

新思科技与英伟达的联手，给出了一种解题思路，那就是用物理AI和异构计算，去对抗物理世界的复杂性。

这一波技术浪潮之后，芯片设计的门槛变了。

不再单纯比拼工程师的人数，而是比拼谁能更高效地驾驭算力和算法。

参考资料：

https://news.synopsys.com/2025-12-01-NVIDIA-and-Synopsys-Announce-Strategic-Partnership-to-Revolutionize-Engineering-and-Design

https://nvidianews.nvidia.com/news/nvidia-and-synopsys-announce-strategic-partnership-to-revolutionize-engineering-and-design

  

END

‍‍

[![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozz7fwicJ1vuRVkBsUqFp9AoxCQzIyECeCK50mcyicW1MY6JONjrSGYQ2P8wTQS9L7OA3U3EhlFNQPA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247487173&idx=1&sn=8860cb7487215f5869c13e134821dc2a&scene=21#wechat_redirect)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4Lct0eC9OInUTV3Zd1Ld4Y7TZ9PpxUkp0ibH7PxHls5xuBEBKwpDZ2cvBw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4LcYy0gSUDfBojibibCKNJ0TyoiccdVs3hFTGGTLpp89vCoRJ3sedDZV6WMg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)