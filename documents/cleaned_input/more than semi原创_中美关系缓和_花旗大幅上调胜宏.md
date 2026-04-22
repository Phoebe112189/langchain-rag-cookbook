---
eid: da49d19f81d1
is_stale: false
matched_chains:
- core:英伟达
- core:B200
- core:GB200
- optical:光模块
- pcb:胜宏科技
- pcb:深南电路
- pcb:覆铜板
- M7:英伟达
- M7:GOOGL
- M7:Google
priority: 8
publish_date: '2025-09-15'
research_type: T3
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:53'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1e9PF1MvicymbeI2RP7k3pWwJADQygjBVrsj1oXf2AgD1qvn7h44Jo6CkAjQheZmeDNcRh9licEPibolQ/0?wx_fmt=jpeg)

中美关系缓和，花旗大幅上调胜宏
===============

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

今天的新闻比较多，一个个来看。

川总表示谈判很顺利，具体谈了啥咱不知道，从市场表现也能看出来，今晚美股开盘后，中概都涨的不错。这是一个好的迹象，合作才能共赢。

![image-20250915224523266](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9PF1MvicymbeI2RP7k3pWwJ4UUdrwibI71IgawLa30EefUkbgE6I8OwgL1icjgQzuMRommmpeBG04icw/640?wx_fmt=png&from=appmsg)

  

再来看花旗上调胜宏这事，好几个群里都在讨论。

花旗的报告质量确实很高，都会直接给出很多他们自己调研到的核心数据，像出货量、产能、价格等，之前大家转发比较多的那篇光模块的报告也是出自花旗。

![image-20250915214720161](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9PF1MvicymbeI2RP7k3pWwJSicyKxJZXnLTv6FIPQvw0K5HXQXte8ypZqVJ7XEY41EgQN8xCHh6skQ/640?wx_fmt=png&from=appmsg)

  

其实花旗给到什么价，意义并不大，哪怕再调高100，也只是吸引一下眼球，我们还是要关注报告中更有意义的部分。

1、PCB的价值量，花旗认为每GPU的PCB价值量，讲从GB200/GB300的375美元，上升到VR200的863美元。跟我们在上周的文章中给的数据基本一致，说明业内对这块的看法基本一致。

[英伟达Rubin CPX 的产业链逻辑](https://mp.weixin.qq.com/s?__biz=MzU4ODY5ODU5Ng==&mid=2247493693&idx=1&sn=9eb1d53e0612e17e5c82ee9c31beb572&scene=21#wechat_redirect)

![image-20250915215320255](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9PF1MvicymbeI2RP7k3pWwJQhrcnau8sMjEex4FFWRAdKLoUjCT8p2V2gP4Zp6J5688njjuem8Kibw/640?wx_fmt=png&from=appmsg)

  

再补充个背景知识，可能有些对Rubin不太了解的同学不清楚上面提到的VR 和VR Ultra的区别。

这里的VR机架就是指Rubin NVL144 机架，也就是VR200，而VR Ultra是指Rubin NVL576机架，今天刚在星球中放过这样的对比数据：（更多的Vera Rubin资料，后面都会放到星球中）

![image-20250915215815944](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9PF1MvicymbeI2RP7k3pWwJBiaqnsKuj3Q15zPLroHicr0uFPbGcPupWeMZ97gfFmNmic4uxibiceeHiaGA/640?wx_fmt=png&from=appmsg)

  

又有同学会问，为什么同样的CPU和GPU数量，一个叫NVL72，一个叫NVL144？

这个问题我们之前的文章讲过很多次了，这里不再赘述。（又涉及到了复杂的Jensen Math...）

2、还是我们之前文章讲过的，无线缆设计的趋势。

之前的 GB200 机架用的是电缆 + PCB的连接方式，飞线又多又乱，装配时容易坏，还占空间，导致每个计算托盘里塞不下太多芯片。Rubin 系列直接搞了无电缆设计：用 Amphenol 的板对板连接器，配合中间的 PCB 中板，所有信号都走电路板，没有一根飞线。

好处很明显：一是故障点少了，可靠性提升；二是空间省出来了。比如 VR200 NVL144 CPX 机架，每个计算托盘里能塞 4 个 R200 GPU + 8 个 Rubin CPX + 2 个 Vera CPU，整个机架算下来有 396 个计算和网络芯片，密度比前两代高了一大截。

花旗认为，从VR机型开始，可能会采用中板（连接VeraCPU与CX-9及Bluefield芯片）；从VR Ultra 机型开始，可能会采用背板连接计算托盘与交换机托盘。

这样直接导致了PCB价值量的提升。

3、供需关系依然紧张

随着下一代 GPU 平台采用中板/背板、ASIC 需求上调，花旗预计2026 年 AI - PCB 需求规模可能达到 720 亿元人民币；由于高端设备和材料短缺，且从土地平整到产能完全释放平均需要约 18 个月时间，产能扩张速度可能低于预期；PCB 行业并非单纯的产能竞争，产品质量和良率至关重要。

再补充一点上面说的“高端设备和材料短缺”，PCB是一个重资产的行业，这本身就是一个护城河，后来者从立项到做出产品、提高良率、产能爬坡，都是需要很长时间。

4、midplane的规格为 40 层以上且采用 M9 覆铜板，这一块沪电优势比较大，应该是主要供应商，胜宏大概占20%。

5、Rubin Ultra 机型采用正交背板的可能性增加，这将使每块 GPU 对应的 PCB 价值量额外增加 486 美元，其潜在规格为 78 层且采用 M9 覆铜板。citi估算，胜宏在背板领域可能获得约 50% 的份额，且将于 2026 年第四季度开始出货。

![image-20250915223010060](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9PF1MvicymbeI2RP7k3pWwJhPLUsoUNQ1qMkDsvDzdoNby22NkHyVRGRWicA0vY2ksaKiaLuu3DJmOA/640?wx_fmt=png&from=appmsg)

  

下面这个图的数据很不错。

![image-20250915223108565](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9PF1MvicymbeI2RP7k3pWwJH1ssNibbaWc1MEqeBF3MicicWMBWweHypWuMQcepvicVm8icHibQpT6a0WKg/640?wx_fmt=png&from=appmsg)

  

胜宏的几个核心数据
---------

在报告中的这一章节，花旗明确的给出了胜宏的很多核心数据。

citi估算，截至 2025/26/27 年末，胜宏科技的产能可能分别达到 310 亿 / 560 亿 / 830 亿元人民币，具体如下：

1.  惠州工厂：截至 2025 年第二季度末，产能为 200 亿元人民币；截至 2027 年第一季度末，产能有望达到 400 亿元人民币。值得注意的是，6 月已有新产能投产，我们认为这将为 2025 年第三季度的盈利增长提供支撑。
    
2.  泰国工厂：截至 2025/26/27 年末，产能可能分别达到 50 亿 / 90 亿 / 190 亿元人民币。
    
3.  越南工厂：预计于 2026 年年中开始量产，截至 2026/27 年末，产能可能分别达到 70 亿 / 220 亿元人民币。
    

据此，citi估算，2025 - 2027 年胜宏科技的资本支出分别为 60 亿 / 120 亿 / 130 亿元人民币。

![image-20250915223437063](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9PF1MvicymbeI2RP7k3pWwJ8ue46ziboVPtyWkWcCHjnDFlnXcQ0aEB5MXoC3wgMael987un2ZBp2Q/640?wx_fmt=png&from=appmsg)

  

胜宏科技各工厂营收细分和工厂利用率：

![image-20250915223504532](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9PF1MvicymbeI2RP7k3pWwJBI9IicBN1kDzib1CyVMmWPERBWJOmEA0YHq7zxk00cnvia0LibsCwNur4Q/640?wx_fmt=png&from=appmsg)

  

花旗认为，凭借高端高密度互联（HDI）量产经验和强大的产能支持，胜宏能够维持其在英伟达供应链中的核心 PCB 供应商地位。citi估算，2025 - 2027 年，英伟达将为胜宏科技贡献 89 亿 / 147 亿 / 260 亿元人民币的营收（意味着年复合增长率达 71%），占胜宏总营收的比例分别为 42%/36%/43%，依据如下：

1.  胜宏科技在 GB300 计算托盘 / 交换机托盘的份额可能维持在 70%/50%。
    
2.  胜宏科技在 VR 计算托盘 / 交换机托盘 / 中板的份额可能分别为 65%/50%/20%。
    
3.  胜宏科技在 VR Ultra 计算托盘 / 交换机托盘 / 中板 / 背板的份额可能分别为 60%/50%/30%/50%。
    

![image-20250915223609959](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9PF1MvicymbeI2RP7k3pWwJkAqDhMxN56LJcca0pno1vG7TvlhgLttnQVdCUH64u4HWO544l4DkXA/640?wx_fmt=png&from=appmsg)

  

而胜宏还有个很大的优势是远超同行的产能扩张速度，工厂建设周期为 5 - 6 个月，而同行约为 12 个月；产能爬坡期为 3 个月，而同行约为 6 个月，所以花旗认为胜宏将成为 2026 年及以后 AI - PCB 超级周期的核心受益者。

其他北美CSP大厂的PCB需求
---------------

1、谷歌

聊到PCB，我们就把之前星球中放过的PCB的部分信息在这里简单讲一下。供大家参考。也欢迎大家到星球中讨论AI产业链。

2026年，谷歌的PCB订单预计达到100亿元，需求集中在30到40层的高层数板，属于多层厚板产品。这类板材主要用于224G服务器，起步材料为M6级别，部分高端产品采用M8或M9材料。板厚方面，谷歌要求起步厚度为4毫米，常规规格包括4毫米、5毫米和6毫米。

能够生产这类高厚度、高层数PCB的厂商主要包括沪电、深南电路、生益电子和TTM。具体占比，有兴趣的朋友可以到星球中查看。

2、亚马逊

亚马逊的PCB需求在2025年已达110亿元，是北美除英伟达外最大的订单来源，2026年预计继续增长。TTM和生益电子是其主要供应商，深南电路预计明年也将进入亚马逊计算板供应链。

3、Meta

Meta的PCB需求同样集中在高端市场，国内厂商如方正、景旺、崇达和博敏都在争取其订单。

  

星球中最近刚放了国外CSP大厂的ASIC情况：Google、Meta、xAI等自研芯片的进展、出货量、价格等，有兴趣的读者可以来星球查看。

知识星球

  

  

我们在星球中，每天都会更新行业信息、投行数据和精选分析报告，我们还会把关键的信息整理到网盘中，持续更新。

  

![](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9PF1MvicymbeI2RP7k3pWwJfKJTr4FJfrqKTnxmv23Mic7QugTqojvXqibXfSwIicLSLf3s1zBBibjoPA/640?wx_fmt=png&from=appmsg)