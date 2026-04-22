---
eid: ef8705adac063493fcdd1103d14decefee8861dc
research_type: T2
priority: 5
is_stale: true
strategic_alert: false
topic_tags: ["us_macro", "strategy", "ai_supplychain"]
---
争议：未来五年内，Pure Storage将停止销售新闪存阵列


Thomas Isakovich（CEO，Nimbus Data）

Nimbus Data预测，未来五年内，Pure Storage将停止销售新闪存阵列，原因在于：

**（a） 价格过高、封闭性强，且不适应AI时代的需求，**

**（b） 毛利率受到侵蚀，因为SSD供应商在存储密度上已超越Pure Storage，**

**（c）其商业模式难以为继，自成立以来，累计的美国通用会计准则（GAAP）亏损已超过10亿美元。**

这种情况比他们宣称的HDD消亡更为可能。


Nevzat Bucioglu（合作伙伴主管，VAST Data）

Thomas Isakovich，我非常认同你的观点。我的意思是——你的猜测是合理的，这很正常，但……它引发了……一系列讨论。非常精彩——向你致敬。

Markus Zappolino（企业/公共事业高级售前经理，Pure Storage）

亲爱的Thomas，我觉得你的说法有些夸张，

**A）**为什么Pure Storage的设备性能不佳？是指Flashblade吗？那你可能并不了解这个设备的概念。另请参阅来自B&F的Chris Mellor就AI对我们的采访：https://blocksandfiles.com/2024/04/11/pure-storage-we-are-the-ai-data-platform/ 和 https://blocksandfiles.com/2024/04/11/pure-storage-we-are-the-ai-data-platform-part-2/

**B）**我们已超越SSD供应商，请参阅B&F的采访：https://blocksandfiles.com/2024/03/15/pure-ssd-capacity-increases-will-be-constrained-by-dram-limitations/

**C）**自2022年以来，我们在GAAP和非GAAP方面都表现出积极态势，谁能否认我们的持续发展能力？

HDD的消亡已在眼前，因为欧洲通过的节能法规，将在未来10年内逐步将其从数据中心淘汰，到2030年必须测量并减少冷却和能源消耗。以下是该法于2023年9月生效时德国政府的声明链接：https://www.bundesregierung.de/breg-en/news/the-energy-efficiency-act-2184958

Thomas Isakovich（CEO，Nimbus Data）

Markus Zappolino，针对你的问题，我回答如下：

**A）**Pure Storage应公布详细的IOPS、吞吐量和延迟数据，涵盖各种块大小和工作负载。更好的做法是，我们随时准备与Nimbus Data进行性能对比。

**B）**如果DirectFlash具有密度优势，为何Pure Storage的DirectFlash机架需要3U才能容纳1PB，而Nimbus Data的阵列在2U中即可实现1.5PB（相当于密度提高了2.3倍），且使用的是行业标准的SSD？

**C）**图中显示，GAAP盈利是近期才实现的，而10亿美元的GAAP亏损依然是一个不可忽视的数字。

Pure的DirectFlash耗电量比HDD高，根据你们的数据，1PB需要460瓦，而HDD仅需300瓦。

在可预见的未来，HDD（以及磁带）仍将被用作冷存储。Pure Storage声称2028年后将不再销售HDD的说法在逻辑上站不住脚（且确实过于夸张）。

Nick Triantos（企业级存储售前总监，HPE）

非常有意思！但遗憾的是，很多评论者由于缺乏相关背景知识，未能准确把握问题的核心。

Stuart Gwynn（战略客户主管，MongoDB）

我记得在2012年的一次展会上，我与EMC XtremIO、Nimbus Data、Violin Memory、Tegile、Pure Storage和Nimble Storage并肩而立。十年过去了，这个群体中仅有一家市值超过160亿美元的独立存储公司；显而易见，谁是赢家……

Pankaj Mehra（总裁兼CEO，Elephance Memory）

Thomas Isakovich，否定性的说法往往需要承担很高的举证责任。只是简单一提。AI的发展势头强劲，这对所有数据供应商来说都是好消息。你的评论似乎传达了一种零和游戏的思维方式，但事实并非如此。你的评论中也存在一些误解，可能是关于HDD和SSD在这个机遇中各自扮演的角色。在我看来，Pure在这个领域表现不错，值得更好的评价。我想问，你为什么觉得有必要采取这种态度？

Robert Soderbery（EVP，闪存业务总经理，西部数据）

我对Pure抱有好感，而且我在Pure有很多朋友，但Thomas指出的某些明显的问题确实值得注意。显然，你的观点揭示了Pure的论点所忽略的一个关键细节——即更多性能导向的SSD正在快速增长，但这**并不是以牺牲现有HDD市场机会为代价**。西数最近提出了一个更为理性的论点，只是没有那么引人注目;-）

Ross Cooper-Smith（合作伙伴经理，VAST Data）

他指出了Pure宣布HDD消亡的讽刺之处，要知道他们自己在闪存市场的份额并不大，几乎**没有占到HDD供应商发货总容量的百分之一**。

他并没有说Pure会崩溃，只是这种情况比Pure声称的“HDD的消亡”更有可能发生。

而讽刺的是，他为自己的论点提供了比Pure更多的数据支持。目前，Pure需要承担更多的举证责任。

https://horizontechnology.com/news/hdd-remains-dominant-storage-technology-1219/

Dan Helmick（首席架构师，三星半导体）

我听到了“麦克风落地”的声音？

Robert Soderbery（EVP，闪存业务总经理，西部数据）

哎呀！

Alex NovikV（系统工程师，Inarado）

你所说的“SSD供应商”具体指的是哪些？Pure Storage本身就是他们的SSD供应商。DirectFlash并非传统的HDD。而且他们销售的是StaaS，而非简单的存储硬件。

Matt Rutledge（HDD市场营销，西部数据）

他们基于HDD/SSD成本交叉点的数据来源于NewEgg对零售硬盘的定价，这对于公关宣传来说确实是一个妙招。

Trent Wilson（供应链运营副总裁，希捷）

Matt Rutledge - 没有什么比一场争论更能引起关注了。所有的新闻都是“好”新闻。

Borislava Althea Tatchev（高级IT架构与咨询，创始人，Alqubit）

Pure Storage的SSD并非普通的SSD，其内部架构也与众不同。你不能简单地将它们与其它产品相提并论。

虽然价格昂贵，但它们具有持久耐用的特性。

Pure Storage擅长定位自己并提取最大价值。

我称他们为存储技术的科学家。你应该深入了解他们的技术，以便更好地理解其背后的卓越工程。甚至他们的FlashBlade实际上是一种超融合解决方案，集成了多个专用控制器和带有集成闪存技术的CPU。

你应该为Pure Storage制定具体的系统要求和使用案例，而不是将AI作为反营销的手段。

在AI时代，我们应该思考这究竟意味着什么。

除了某些特殊情况外，没有任何云服务商曾使用过标准的硬件和架构。

Jeffrey F.（自动化工程师，Experis）

我大约在2014年前往Mountain View参加了Pure Storage的面试。当时办公室里大约有7个人。其中一位创始人让我在一台配置了闪存的Solaris 10 PC上输入一些ZFS命令。我特地从西雅图飞来参加这次面试。但遗憾的是，我只输入了几个命令，面试就结束了，最终也没有被录用。

所以从一开始，这家公司就没有给我留下深刻的印象。它似乎主要依赖于Sun Microsystems的OpenSolaris和ZFS技术。据说，ZFS正是由三位Sun Microsystems的工程师共同开发的。

Tim Kurreck（高级区域销售经理，AMD）

据我有限的了解，他们所谓的AI时代平台并非指的是他们的存储阵列，而是他们的服务阵列平台。

Stephen Bates（副总裁兼新兴存储系统首席架构师，华为）

哈哈，真是太好笑了！干得不错！


\--【本文完】\---

近期受欢迎的文章：

1.  [Pure Storage：我们致力于成为领先的AI数据平台](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495256&idx=1&sn=fc3eeb022de2b8800ff1454bcb206ed8&chksm=ce883553f9ffbc450c8e6d860cb9d3424451553da15e4a187e346dbac74c4cec1429edd8058b&scene=21#wechat_redirect)

2.  [2024年第一季度HDD行业市场概览](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495670&idx=1&sn=da2ffe497019b2712da12cb0f9933f1e&chksm=ce8834fdf9ffbdeb8db519035b4efb3536793acbf4544e48760d8dda8263c43b1fe34aecbe7b&scene=21#wechat_redirect)

3.  [数据中心存储系统市场下降7％](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495024&idx=2&sn=a651ee6f6a667ab7047e2cda65f84d8e&chksm=ce88367bf9ffbf6df2e63eef9912e9bc5b81a59114fc844be7cd617e45612bdf7e3e57f378de&scene=21#wechat_redirect)

4.  [全闪存储市场：VAST Data的市场份额剖析](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493608&idx=2&sn=2572466a90dc5089b2c7c9add1fc56aa&chksm=ce883ce3f9ffb5f56b7bd38659d595f85b1f7fe31ea2c6fac279aab9dcc2e477bb4a4f432708&scene=21#wechat_redirect)

5.  [AI的巨大势能已经显现：财报摘要 NVIDIA/DELL/NetApp/HPE/Pure Storage/IBM](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494113&idx=1&sn=09e1b412c5c4afbb88927ebfbe37d454&chksm=ce8832eaf9ffbbfc74183935899212da7337937fb3e6a7de6b87612d3360eb72de6344a4927b&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/单位/关注领域）


[阅读原文](javascript:;)
