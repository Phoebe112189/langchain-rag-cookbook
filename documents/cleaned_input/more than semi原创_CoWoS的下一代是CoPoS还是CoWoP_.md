---
eid: df44f316486f
is_stale: false
matched_chains:
- storage:HBM
- storage:HBM3
- packaging:TSMC
- packaging:台积电
- packaging:ASE
- packaging:CoWoS
- packaging:CoWoS-L
- thermal:液冷
- asic:TPU
priority: 8
research_type: T2
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:52'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1eicHcIRpN5zYJkw3KNa6GFrCGrUAzdWTH4fpI03Sv6FgfTXYLNuAGB7qgbnic6HKI5ZtWXC4xmD5Fzw/0?wx_fmt=jpeg)

CoWoS的下一代是CoPoS还是CoWoP？
=======================

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

  

===

我们之前写过一篇文章，专门介绍了CoWoS：
======================

[CoWos是什么？台积电是如何凭借CoWos独霸世界？](https://mp.weixin.qq.com/s?__biz=MzU4ODY5ODU5Ng==&mid=2247491421&idx=1&sn=b64c7bf5e4e1b520ccf9e8d03985c65b&scene=21#wechat_redirect)
==================================================================================================================================================================

今天市场上突然传出CoWoP的消息，即用PCB取代CoWoS，晶片可以直接封装到PCB上。一开始还挺惊讶，印象中TSMC的下一代应该是CoPoS，怎么又冒出来了CoWoP？

赶紧Google搜了一下，可惜并没有搜到。

![image-20250728222108924](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicHcIRpN5zYJkw3KNa6GFrC3ebj6PnuiciaHTHoT4uJdd8NsLHicmRboo3fS4tbBLF30mYg27jF1vuAg/640?wx_fmt=png&from=appmsg)

  

又搜简称，再加个PCB，结果都是中文的结果。

![image-20250728222148750](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicHcIRpN5zYJkw3KNa6GFrCJKLt8S0BWeEy9Jaz3gQwD7fr80Gib9mkCGGoEemk5c50l2zibFicibahZg/640?wx_fmt=png&from=appmsg)

  

也就是说，这东西就只有我们在提。这么牛逼的东西，老外完全不知道？一点信息都没有？

于是看了一下那几篇中文的资料，其中华尔街见闻上的一篇文章介绍的是最全的。

链接如下： https://wallstreetcn.com/articles/3752054

我们先回顾一下什么是CoWoS：**Chip-on-Wafer-on-Substrate**。

CoWoS 封装流程可大致划分为三个阶段。在第一阶段，将裸片（Die）与中介层（Interposer）借由微凸块（uBump）进行连接，并通过底部填充保护芯片与中介层的连接处。在第二阶段，将包含裸片的中介层与封装基板连接，在第三阶段，切割晶圆形成芯片，并将芯片连结至封装基板。最后加上保护封装的环形框和盖板，使用热介面金属（TIM）填补与盖板接合时所产生的空隙。

![image-20250728223231797](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicHcIRpN5zYJkw3KNa6GFrCDY90uj299X41VVMhKV3iaHLxpZqrTwueEYsesE5XoCGstAMJibSog8cA/640?wx_fmt=png&from=appmsg)

  

那TSMC规划的CoPoS（Chip-on-Panel-on-Substrate）呢？

从名字也能看出来，CoPoS和CoWoS的区别就在于吧Wafer换成了Panel，也就是下图中，Base Die本来放置于硅中介层，在CoPoS中换成了Base Die放置于板级的RDL层。

![image-20250728223545209](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicHcIRpN5zYJkw3KNa6GFrCopgUO8dZC3hTPUOVOibN2eLJn57XYWEEB4RoTFD7y919tYBbGX9WAqw/640?wx_fmt=png&from=appmsg)

  

为何 CoWoS 要向 CoPoS 转型？

首先要说明的是，CoPoS 是一项尚未完全成熟的新技术。CoWoS 的结构是芯片通过中间硅中介层互联（即 2.5D 封装），底层为基板。随着芯片尺寸增大（如 AI 芯片可能达 80×84 毫米），12 英寸晶圆仅能容纳 4 颗，且受良率影响，成本会大幅上升。而 CoPoS 将中介层 “面板化”（即面板级重分布层），即便 510×515 毫米的面板，容纳的芯片数量也是 300 毫米晶圆的数倍，能提高面积利用率和产能。CoPoS 可能旨在部分替代 CoWoS-R 和 CoWoS-L，目前封装大型 AI 芯片的面板尺寸可能局限于 510×515 毫米，更大面板会给曝光等工艺带来更大挑战。

那CoWoP（Chip-on-Wafer-on-PCB）又是什么？

从下面这个图中，可以看到，把那些“中间商”都干掉，封装基板（Package Substrate)就直接没了，右边的图中使用uBump和C4 Bump连接Base Die和PCB。首先这个图中，使用C4 Bump直接连接die，在7nm以下的先进工艺中，应该是很难做到，不知道下面图中的C4 Bump是连接什么的，有明白的读者可以留言解释一下。

![image-20250728224911139](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicHcIRpN5zYJkw3KNa6GFrCfZK3AntwTZwAicMV9TmhX2eUicltMq3egIctZDWKF9xgg9kgC90CLiaVA/640?wx_fmt=png&from=appmsg)

  

由于确实没有接触过直接把Die放到PCB上的技术，也没有查到相关的资料，那就借助ChatGPT来分下一下CoWoP的优势和劣势吧：

### CoWoP 的优势：

CoWoP 最大的好处，是它在不牺牲性能的前提下，尽可能地压缩了封装成本。原本 CoWoS 结构中那块昂贵的封装基板，在 CoWoP 中被彻底省略，芯片与中介层可以直接焊接到 PCB 板上。这种“省一道”的设计，不仅节约了材料费用，也减少了封装层级，降低了工艺复杂性。

另外，从电气性能的角度来看，CoWoP 的信号路径更短。传统封装中信号要先通过中介层、封装基板，再传输到主板，而 CoWoP 直接将中介层与 PCB 连通，等于是把系统互联的最短路径拉直了，对高速接口如 PCIe 6.0 或 HBM3 来说，等效带宽利用率会更高，延迟更低。

还有一点值得注意，去掉封装盖以后，整块芯片区域暴露出来，为散热设计提供了更多自由度。像液冷、热管、直触式冷头等新型热管理技术，更容易和芯片实现结构贴合，在应对高功耗AI芯片时，这是一项非常实用的改进。

CoWoP 的劣势：

首先，封装基板被拿掉之后，整个芯片-中介层结构要直接贴装在 PCB 上，这对 PCB 的可靠性和精密度提出了更高要求。传统 PCB 在承载BGA器件时还能容忍一定的翘曲或封装公差，但 CoWoP 中的直接连接要求焊接精度非常高，容错空间变得很小。

其次，因为芯片和中介层直接暴露在平台PCB上，没有封装壳体保护，这样的结构在热循环、机械应力或者运输震动过程中可能会更容易出现裂纹或互联疲劳的问题，可靠性挑战加剧。尤其是芯片面积大、堆叠多的情况下，热膨胀系数不匹配的问题会更加突出。

还有一点不可忽视，整个封装和PCB的协同必须前置规划。也就是说，芯片封装厂和下游PCB制造厂必须从设计阶段就深入配合。这对供应链管理、交期协调提出了更高要求，对于习惯于模块化采购模式的整机厂来说，会带来一定的适应成本。

总结
--

只能说这种技术比较激进，目前来看难度还是比较大的，即便最终能成，短期内对所有的PCB公司也没有任何影响。