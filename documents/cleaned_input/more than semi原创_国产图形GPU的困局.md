---
eid: 475dddb41a04
is_stale: false
matched_chains:
- core:英伟达
- packaging:台积电
priority: 8
publish_date: '2025-08-03'
research_type: T2
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:52'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1e8zlowGKicyUQnhwtrAoiaiblYOcZYnibsbL7YwJykDVGLfwjuDl831fKx1VA0hyT9Zicu2oQQ8xjjtk5A/0?wx_fmt=jpeg)

国产图形GPU的困局
==========

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

今天星球中有球友提问关于国产图形GPU的问题，刚好我们也有计划分析一下这个问题。
========================================

前几天，砺算科技发布了其7G100系列GPU产品，从发布会现场实测的三款游戏来看，7G100跟英伟达的RTX 4060 属于同级的定位。《黑神话：悟空》在1080p + 高画质跑到了平均 >70 fps，4K + 高画质平均同样 70 fps 左右。

至于跑Deepseek的演示，个人认为纯属伪需求，现在不会有人拿像RTX4060一样性能的GPU来真的去跑Deepseek。

首先我们肯定的要祝贺砺算科技，经历了前段时间的风波，现在第一款流片的芯片就非常成功，这篇文章我们来分析几个问题。

文章参考的几篇中文资料已传到星球，有兴趣的读者可以到星球查看。

1、全球、中国的图形GPU市场有多大？
-------------------

由于咨询公司给的数据也并非完全准确，我们只能作参考，而且还得有其他数据作为佐证，这样才能看出来这个数据的准确性多大。

查到两份关于图形GPU市场的数据，一个是Mordor Intelligence，一个是market.US。两个机构给的数据差不多，说明这个数字相对可靠。对2025年的预测，一个是82.68 Billion美元，一个是80.7 Billion美元，我们就取个整，算800亿美元。这里的数据指的应该都是GPU芯片，不是GPU的卡。

![image-20250803121037291](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8zlowGKicyUQnhwtrAoiaiblYQSdxD9KWzbPl8QibbiajvMYNHX1LGp85KcYyLqqKM5ibwicRGQI86bOg1Q/640?wx_fmt=png&from=appmsg)

  

![image-20250803122212124](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8zlowGKicyUQnhwtrAoiaiblYU6bJDVkiaWqJqMvjibfoFq2EWofhEOBPH6g50UB0nPwJiaNYB1O4Tqn3A/640?wx_fmt=png&from=appmsg)

  

中国的图形GPU市场，根据market.us报告中的数据，在2025年预估是13.18 Billion，在2024年是10.08 Billion。

![image-20250803154053445](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8zlowGKicyUQnhwtrAoiaiblYUlBFGDp6ajWYbCJCbQadt7GKiaLibLMBREIe0sNfz4BaOcWaD0cP0icbA/640?wx_fmt=png&from=appmsg)

  

但需要注意是，这是全部GPU的市场规模，而砺算科技做的显然只有独立显卡，也就是上面图中的“Discrete GPU”。

![image-20250803153708623](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8zlowGKicyUQnhwtrAoiaiblYXAc0EtsU11jDoOHgykkoicDeED00X6hTz3yj5uXLT4Qad9JjZoGak5A/640?wx_fmt=png&from=appmsg)

  

根据market.us的报告，2024年GPU市场中，集成GPU占了大头，大约69.7%市场份额，而独显只有30.3%市场份额。我们按照这个比例来计算中国图形GPU的市场：2024年中国独显GPU的市场规模就是在100.8\*30.3%=30.54亿美元。

2、英伟达、AMD在中国独显市场占比多大
--------------------

在民生证券的一个报告中提到，根据 JPR 机构的数据，独立显卡市场份额如下：

![image-20250803104848886](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8zlowGKicyUQnhwtrAoiaiblYicO1qq1xVO8uRvwMYr1BjW5kxyzgU7a2be1Hgn5SibsibMkoh35bg0R6Q/640?wx_fmt=png&from=appmsg)

  

可以看到，英伟达和AMD基本占了98%的市场，剩下的厂商分2%左右的市场。没有找到中国区的占比数据，我们也还是按照全球的这个数据进行计算，那中国区的独显市场排除英伟达和AMD后，留给其他GPU厂商的市场只有不到5个亿（30.54亿美元 \* 0.02  = 4.4亿人民币，这里指的也是GPU芯片，并非GPU卡）。

可能有读者会问，为什么要排除英伟达和AMD，明明也可以抢占他们的市场。

这是因为国产化图形 GPU 芯片面临着几个问题，在“图形化GPU产业调研报告”中，给出了下面三个：

1.  技术差距： 国产 GPU 芯片与国外领先品牌如英伟达相比， 在单片性能上存在较大差距， 通常只能达到英伟达同类产品的约 60%-70%水平。 这种性能差距主要源于技术积累不足和研发能力的限制。
    
2.  产能问题： 国产 GPU 芯片的产能问题也是一个重要挑战。 由于国内制造工艺和技术尚未完全成熟， 大部分国产 GPU 芯片的制造仍依赖台积电， 导致在排期 和成本上缺乏话语权。 此外， 资金投入和技术突破也是产能问题的关键。
    
3.  软件配套： 除了硬件性能和产能， 软件配套也是一个重要问题。 目前， 大多数模型和算法都是基于英伟达的芯片开发和优化的， 国产 GPU 在软件方面面临较大的挑战
    

其实还有个重要原因，就是图形GPU是一个相对纯粹的市场，不像AI芯片一样，美国和我国对这方面的限制都很大。

虽然美国限制高端的显卡芯片（如4090和5090等）对我国的出口，但这两个产品的价位较高，个人消费者一般不会选择，主要客户都是B端的挖矿需求。所以在游戏显卡这一领域，我们国家也没有限制消费者的购买选择，完全是消费者根据自己的意愿去购买，这种情况下，还有多少人愿意抱着显卡不稳定或者游戏运行不顺畅的风险去选择国产卡。

3、摩尔线程
------

由于摩尔线程正在上市，所以很多人会拿砺算和摩尔线程做比较。

在游戏显卡方面，摩尔线程目前的主力产品是S80，官方是跟RTX 3060对标，目前京东上的售价是1500左右。

![image-20250803164859675](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8zlowGKicyUQnhwtrAoiaiblYT60A3aqdhtm30ibsr2lZsFkVUMLOZvenIefwMVq4kyPtSDMyYW0Y1fQ/640?wx_fmt=png&from=appmsg)

  

但显卡好不好用，跟驱动关系很大，而且驱动还一直在更新，我就查了一个数码博主上个月才对S80的测评。这种评测很容易搜到，我就不放原始链接了，结论就是不好用，无论是跑分还是实际的游戏体验，都很难让消费者下单。可以说目前来看，S80并不算一个很成功的产品。

所以摩尔线程也积极转变了思路，他们目前的重心也不在游戏显卡上了，从摩尔线程的招股说明中可以看到，桌面级的图形卡只占到营收的2.48%，而AI智算的营收占到了77.63%。

龙芯中科的董事长在前段时间的一次采访中讲到，从设计的复杂度来讲，通用CPU是最难的，其次是图形GPU，而AI用的NPU/GPU是比较容易的。如果CPU复杂度是1的话，那么图形GPU的复杂度是0.3-0.4，而AI芯片的复杂度还不到0.1，它就是矩阵乘法和卷积运算，就是需要堆料。

![image-20250803164156024](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8zlowGKicyUQnhwtrAoiaiblYelouP6BficYQGQib7xTG6hrQxg631ymHS8kQp7DicyzIeScUQp78SVw4Q/640?wx_fmt=png&from=appmsg)

  

而且AI用的GPU，主要都是B端的客户在用，只要把前几大客户的问题解决就可以了，不像C端客户，不同的消费者可能碰到各种奇奇怪怪的问题。

![image-20250803165847821](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8zlowGKicyUQnhwtrAoiaiblYoFB4YxuHJSpMTkXmfduH0evSX5iaCmibsB6B9OyHtszMcTMzEoiaHmoqA/640?wx_fmt=png&from=appmsg)

  

4、景嘉微
-----

也有人会拿景嘉微来跟砺算做对比，但其实景嘉微的产品对标的都是中低端的显卡，JM9 系列的光线追踪性能接近 RTX 3080，但 FP32 算力仅为其 1/8；JM11 的虚拟化能力达到 T4 水平，但显存带宽（128GB/s）仅为后者的 1/3。

而且景嘉微的日子也不好过：

![a1038d78746f22161a801630cfcf293](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1e8zlowGKicyUQnhwtrAoiaiblYkoFjsQOSOxYBA7aBcXaNXcGbokb3ztRTW3CpXtoMwSH6UKWyEqPiaLg/640?wx_fmt=jpeg&from=appmsg)

  

总结一下，我们上面提到摩尔线程和景嘉微，是想说明这个市场并不好做，而砺算在产品会上展示出来的技术，确实也证明过了国产显卡的技术实力。

独显GPU这个市场其实并不小，砺算如果想在市场站稳，想让消费者放弃英伟达和AMD，短期内还是很艰辛。

  

知识星球

  

  

我们在星球中，每天都会更新行业信息、投行数据和精选分析报告，我们还会把关键的信息整理到网盘中，持续更新。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8zlowGKicyUQnhwtrAoiaiblYsibmiayicH7q7FRRddib6h32qMPUVVYqOcdsG7gmKxlW79e27VZQayGiauQ/640?wx_fmt=png&from=appmsg)