---
eid: 260c5e88eb60b3f29720a587c452e2d994fd61f9
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
Celestial AI突破“内存墙”限制，将HBM与DDR5进行融合


到了2024年，当需要将数十、数百、数千乃至数万个加速器连接起来时，会发现互连方案的选择相当丰富。

NVIDIA拥有NVLink和InfiniBand技术，谷歌的TPU Pods则采用光交换机（OCS，Optical Circuit Switch）进行通信。AMD的Infinity Fabric则负责处理器内部、芯片间甚至节点间的数据传输。当然，传统的以太网也是英特尔为Gaudi2和Gaudi3所选的方案。

问题的关键在于，如何避免在构建大规模网格时因脱离封装而导致的性能损失和带宽瓶颈。然而，这些方案并没有解决一个核心问题：所有AI处理都依赖于HBM内存，而HBM内存的容量与计算资源之间存在固定的比例关系。

Dave Lazovsky表示：“这个行业正在将NVIDIA GPU用作全球最昂贵的内存控制器。”他的公司Celestial AI近期通过由USIT和众多风险投资巨头支持的C轮融资，获得了额外的1.75亿美元，用于推动其Photonic Fabric技术的商业化。

去年夏天，我们曾深入探讨了Celestial的Photonic Fabric技术，该技术涵盖了硅光互连、中间接头和Chiplet，旨在将AI计算与内存分离。短短不到一年时间，这些光子专家透露，他们正在与多家超大规模客户及一家大型处理器制造商洽谈，讨论将技术整合到其产品中。虽然Lazovsky并未透露具体的合作伙伴，但这也并不令人意外。

值得注意的是，Celestial的投资者名单中包括AMD Ventures。AMD的高级副总裁兼产品技术架构师Sam Naffziger在融资公告发布当天，讨论了共包装硅光子Chiplet的可能性，这引起了业界的关注。不过，仅仅因为AMD投资了这家光子技术初创公司，并不意味着我们将在Epyc CPU或Instinct GPU加速器中看到Celestial的Chiplet。

尽管Lazovsky对合作伙伴保持保密，但他还是透露了一些关于技术整合方式和即将推出的HBM内存设备的细节。

正如我们初次了解Celestial的产品战略时所讨论的，其产品主要分为三大类：Chiplet、中间接头以及对Intel的EMIB或TSMC的CoWoS进行光学改进的OMIB。

目前，Celestial最受关注的是其Chiplet产品。“我们并不强推客户采用特定的产品实现方式。目前，通过Chiplet进入光子互连技术是最低风险、最快速、最简单的方法。”Lazovsky表示。

从广义上讲，这些Chiplet有两种应用方式：一是增加额外的HBM内存容量，二是作为芯片间的互连，类似于光学NVLink或Infinity Fabric。

这些Chiplet的尺寸略小于HBM堆栈，提供了高达14.4 Tb/sec或1.8 GB/sec的离片光电互连总带宽。

据说，Chiplet具备支持更高带宽的能力，其第一代技术每平方毫米可支持约1.8 Tb/sec的带宽。与此同时，Celestial的第二代光子互连技术也有显著进步，PAM4 SerDes从56 Gb/sec提升至112 Gb/sec，通道数量更是从四条增加到八条，有效将带宽提升了四倍。

因此，14.4 Tb/sec并非带宽的上限，而是现有芯片架构所能达到的实际水平。这也是合理的，因为任何超出这一范围的额外容量都会被浪费。

这种连接让Celestial的互连速度能够接近NVLink，且中间步骤更为简洁。

虽然芯片间的互连相对直观——只需在每个封装上安装一个光子互连Chiplet并正确连接光纤——但内存扩展则显得复杂得多。尽管14.4 Tb/sec的带宽速度已经很快，但对于多个HBM3或HBM3e堆栈来说，这仍是一个瓶颈。这意味着，在一定程度上，增加更多的HBM只能增加容量而已。不过，在同一位置放置两个HBM3e堆栈也并非毫无价值。

对此，Celestial提出了一个值得关注的解决方案，即其内存扩展模块。由于带宽限制在1.8 GB/sec，该模块仅包含两个总计72 GB的HBM堆栈。为了补充这一容量，还配备了一组支持高达2 TB额外容量的四个DDR5 DIMM组件。

谈到该模块的控制器，Lazovsky虽然有些犹豫，但还是透露了相关信息。他告诉我们，该模块将采用Celestial的硅光互连技术，作为HBM、互连和控制器逻辑之间的接口。

关于模块的控制器，我们进一步了解到，5纳米交换ASIC有效地将HBM转变为DDR5的透写（write-through）缓存。Lazovsky解释说：“这提供了DDR的容量和成本优势，以及HBM的带宽和32个伪通道的互连性，这有助于隐藏延迟。”

他补充说，这与英特尔的Xeon Max或Nvidia的GH200 Superchips所做的事情相差无几。“这基本上就是一个加强版的Grace-Hopper，没有额外的成本开销，而且效率要高得多。”

那么效率提高了多少呢？Lazovsky声称：“我们的内存事务能源开销约为每比特6.2皮焦耳，而通过NVLink、NVSwitch进行远程内存事务的能源开销则高达62.5皮焦耳。”他还补充说，延迟问题并不严重。

“这些远程内存事务的总往返延迟，包括通过光子互连技术和内存读取时间的两次往返，达到120纳秒。”Lazovsky补充说，“因此，虽然它的延迟比大约80纳秒的本地内存稍长一些，但比从Grace读取参数再传输到Hopper要快得多。”

据了解，这种内存模块能够以网格形式组合成一个内存交换机，并通过光纤混洗接口连接多个设备。

这意味着，除了计算、存储和管理网络之外，使用Celestial的互连技术构建的芯片不仅能够相互连接，还能接入一个共享的内存池。

Lazovsky表示：“这让您能够以非常高效的方式执行机器学习操作，如广播和缩减，无需使用交换机。”

然而，Celestial面临的一个主要挑战是时机问题。Lazovsky透露，他们预计将在2025年下半年开始向客户提供光子互连技术Chiplet的样品。之后，至少还需要再过一年，才能看到采用该设计的产品正式进入市场，而产量预计将在2027年逐步增加。

不过，Celestial并非唯一一家致力于硅光互连技术的初创公司。另一家受到英特尔资本支持的光子技术初创公司Ayar Labs，已经将其光子互连技术整合到了一个原型加速器中。

此外，去年12月获得1.55亿美元C轮融资的Lightmatter也在尝试与Celestial做类似的事情，其推出的Passage中间层器备受关注。当时，Lightmatter的首席执行官Nick Harris声称，他们的客户正在使用Passage“扩展到30万节点的超级计算机”。然而，和Lazovsky一样，Harris也没有透露具体的客户是谁。

还有一家名为Eliyan的公司，他们正试图通过其NuLink PHYs技术完全摆脱中间层器，或者在必须使用中间层器的情况下，提升其性能和规模。

无论最终谁在这场技术竞赛中胜出，向共包装光学和硅光互连中间层器转变的趋势似乎已经势不可挡。


\--【本文完】\---

近期受欢迎的文章：

1.  [2024年HPC-AI领域预测：存储和数据管理、光学计算、容器、GenAI、Quantum](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493146&idx=1&sn=c7c2620996097d132f363216786a9c9c&chksm=ce883d11f9ffb4070b69999dbca38e94befc9a9e678b0f451b0b9ef23e65c21cc13f3a7dcf4e&scene=21#wechat_redirect)

2.  [共封装光学I/O：为新一代生成式AI架构提供了可能](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493050&idx=2&sn=468c886537afb0b5aadccff4df723065&chksm=ce883eb1f9ffb7a731dc60a3ae5ae302991a2e68ad81f756fa08f728baed752eeb354912d4d7&scene=21#wechat_redirect)

3.  [Hyperion Research：光学I/O连接备受瞩目](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247491400&idx=1&sn=fea85457ac4eb6c7d60c3ec139174474&chksm=ce8bc443f9fc4d556cf90fbfd76d79acf5c4d3e5883ff9065b37c751177cd7bd35aff7e5aa3a&scene=21#wechat_redirect)

4.  [超级以太网联盟规范概述及动机](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494879&idx=2&sn=4de0eb9f775c7759e16ecbdb180ea532&chksm=ce8837d4f9ffbec2f0114c4ea39fabcc3a12351c58555da266db7e0e58d7d5779d0ab19fa5c1&scene=21#wechat_redirect)

5.  [分析：英伟达、博通与AI发展势头正猛](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494687&idx=1&sn=8d5536eda4171d0e64eed317b75fefea&chksm=ce883714f9ffbe024dba109093bc401fb379a26dd3d27b90e5212a52549c9ccc99277b863098&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/关注领域）


[阅读原文](javascript:;)
