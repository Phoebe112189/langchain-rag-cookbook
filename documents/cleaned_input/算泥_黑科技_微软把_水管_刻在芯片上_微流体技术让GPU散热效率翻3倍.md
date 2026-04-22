---
eid: 7be69f0cc1f7
is_stale: false
matched_chains:
- storage:HBM
- thermal:Vertiv
- thermal:液冷
priority: 8
research_type: T2
source_account: 算泥
strategic_alert: false
triage_date: '2026-02-01 19:47:59'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsowKRKpuMVkXBKCh7oE0bxXyJdpiaOib0gfNnYqM5hKldREZJzzc1YYwtF9lMZwMkKY6uBXskUHKJ6Tw/0?wx_fmt=jpeg)

黑科技！微软把“水管”刻在芯片上，微流体技术让GPU散热效率翻3倍
=================================

原创 suani suani [算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

[![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozm1f5IVDjbb02aCxUxVtC8EE2H12ScaYS5ibMf6jQe2yIy6vYb2UzwAV3vYicBlvvVH1jspPZ9LtTQ/640?wx_fmt=jpeg&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247485114&idx=1&sn=e1e4d2cbebc62c14833e8607479598ac&scene=21#wechat_redirect)

微软刚刚搞出了一种微流体冷却技术，直接把芯片的散热效率干到了传统方式的3倍。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowKRKpuMVkXBKCh7oE0bxXy7jxmREETicQaYgKtZ2ssGx5oYVSeAhSibLl7nO3T4RUeuicqQ3rPwCVeQ/640?wx_fmt=png&from=appmsg)

随着AI的火热，AI芯片的“热情”也像把火。数据中心的处理器们成了一个个高烧不退的“病人”。

现在最新的AI芯片跑起来，一平方厘米的面积上要承受400瓦的热量，这叫热通量。GPU、的温度能轻松冲到90.5摄氏度，而整个系统的功耗接近1900瓦。

你家的电磁炉开到猛火爆炒，功率也就2000瓦上下。想象一下，把这么个热源塞进一个火柴盒大小的空间里，那温度有多恐怖。

传统散热方式，比如风冷，早就力不从心了。后来大家普遍用上了液体冷却，就是用个金属板（冷板）贴在芯片上，让液体在板子里循环带走热量。但这终究是隔靴搔痒，热量从芯片传到金属板，再传到液体，中间有好几层，效率损失严重。

微软对这个问题的感受比谁都深。就在过去一年，微软新增的数据中心容量超过了2吉瓦。“当你用这种规模运营时，效率就是命根子”。

芯片性能越强，发热就越厉害，散热跟不上，性能就被死死按住。

正是这种被逼到墙角的危机感，催生了这次的技术突破。

### 把“水管”直接刻在芯片上

微软这个微流体冷却技术，思路非常直接：既然隔着一层散热效率低，那干脆就不要那层了，让冷却液直接冲刷芯片的热源。

他们和一家瑞士初创公司Corintis合作，直接在芯片的硅基背面，用蚀刻技术开凿出无数条微米级别的通道。这些通道有多细？跟你的头发丝差不多，直径在10到1000微米之间。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowKRKpuMVkXBKCh7oE0bxXyu0JrbYqfSpntHQuS64HyZZoNZVNQSQsevHmGq2xvHyPYGI6UJEKxicQ/640?wx_fmt=png&from=appmsg)

冷却液就从这些密密麻麻的“毛细血管”里流过，哪里最热就冲向哪里，直接、高效地把热量带走。

Corintis这家公司也挺有来头，2022年才成立，是从著名的洛桑瑞士联邦理工学院（EPFL）孵化出来的。他们专攻的就是数据中心芯片的液体冷却方案。微软和他们还用上了AI技术，来优化这些微通道的设计。AI会根据不同芯片的发热特点，智能地规划“水管”的走向，确保冷却液能精准抵达每一个发热核心。

听起来简单，做起来难。

这些通道挖多深是个大学问。挖深了，硅片就变脆了，结构强度不够，芯片容易废掉。挖浅了，液体流过去容易堵塞。

得保证绝对不能漏液。液体和芯片封装在一起，一旦泄漏，后果不堪设想。用什么配方的冷却液效果最好？用什么蚀刻方法最精确？怎么把这套工艺无缝整合到现有的芯片制造流程里？这些都是要一个个啃下来的硬骨头。

微软在过去一年里，光设计方案就迭代了四次。最终攻克难关。

### 性能到底有多炸裂？

微软在实验室里把新旧两种技术做了个全方位对比。结果非常惊人。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowKRKpuMVkXBKCh7oE0bxXyPgK4mEgiaFO8XtDuibltWha3nakJ3lwSD8jicTsJ5p7ibUf7Nx9QkBUbFA/640?wx_fmt=png&from=appmsg)

最核心的散热效率，直接提升了3倍。GPU内部硅片的最高温度上升幅度，降低了整整65%。芯片冷静下来了，性能自然就能大胆释放。

在处理热量的能力上，传统冷板技术处理每平方厘米0.3到0.5千瓦的热量就差不多到头了，而微流体技术能轻松搞定超过1千瓦，翻了一倍还多。

更有意思的一点是冷却液的温度。传统方式需要把冷却液先降到很低的温度，才能有效吸热。而新技术因为是直接接触，效率奇高，所以哪怕用高达70摄氏度的“热水”去冷却，效果依然拔群。

这些性能优势最终指向一个让所有硬件玩家都兴奋不已的能力：安全超频。就是让芯片跑得比出厂设定的频率更高，以换取更强的性能。

微软365核心管理技术研究员Jim Kleewein举了个绝佳的例子：微软的Teams会议软件，每到整点和半点，用户量会瞬间暴增，因为绝大多数会议都是那个时候开始。以前要应对这种突发流量高峰，唯一的办法就是堆服务器，准备大量闲置硬件。

有了微流体冷却技术，高峰期一来，直接给现有服务器的芯片超频几分钟，把性能拉满，轻松扛过去。高峰一过，再降回正常频率。整个过程不需要增加一台新服务器。

### 不只是技术，更是笔经济账

这项技术的价值，远远超出了实验室的性能参数。

微软云运营和创新的企业副总裁兼首席技术官Judy Priest指出，微流体技术将允许更高功率密度的设计。就是在同样大小的空间里，可以塞进更多、更强的芯片，为客户提供更牛的性能。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowKRKpuMVkXBKCh7oE0bxXyspevbTJtDzh7mChXEdQ0305kbmibibcuswtCntYlLLhs7ItX68kctPNA/640?wx_fmt=png&from=appmsg)

它还解决了AI计算中一个关键部件HBM（高带宽内存）的散热难题。HBM对温度极其敏感，是AI芯片里的“娇小姐”，传统散热很难伺候好它。现在，微流体可以直接给这些敏感区域“开小灶”，确保整个AI芯片在高负载下稳定输出。

从数据中心运营的角度看，这就是一笔巨大的经济账和环保账。

微软的研究显示，光是把散热从风冷换成液冷，就能减少15-21%的温室气体排放，节省15-20%的能源。微流体作为液冷技术的究极进化版，带来的节能减排效果只会更显著。

Corintis公司网站上的数据更吓人：全球数据中心每年光是为了冷却，就要消耗掉1000亿升水，用掉的电比纽约和伦敦两个超级城市加起来还多。

在这种背景下，微流体冷却技术不仅仅是为了让芯片跑得更快，它更是一项意义重大的绿色技术。它能实实在在地帮微软朝着自己立下的环保目标前进：成为碳负排放、水正效益、零废物的公司。

这项技术的发布，在资本市场也激起了涟漪。消息一公布，给数据中心造冷却系统的老牌厂商Vertiv Holdings Co.的股票应声下跌8.4%，创下两个多月来的最大单日跌幅。资本嗅到了“颠覆者”的气味。

当然，技术制造工艺复杂，长期运行的可靠性还需要海量数据来验证，成本能不能打得过传统方案，这些都是摆在微软面前的现实问题。

微软也坦诚，下一步就是要严酷地测试它的可靠性，并和芯片制造伙伴们一起，想办法把它应用到自家设计的Cobalt和Maia系列芯片上，最终推广到所有数据中心。

现在，散热不再是瓶颈了。

参考资料：

https://news.microsoft.com/source/features/innovation/microfluidics-liquid-cooling-ai-chips

https://www.datacenterdynamics.com/en/news/microsoft-partners-with-corintis-for-bio-inspired-in-chip-microfluidic-cooling

https://corintis.com

https://datacenters.microsoft.com/wp-content/uploads/2025/09/Microfluidic-Cooling-Infographic.pdf

  

END

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)