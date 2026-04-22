---
eid: ff3f5c974264
is_stale: true
matched_chains:
- M7:微软
priority: 3
publish_date: '2025-07-08'
research_type: T3
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKlGDZbibUM6hCYTgj7pZDvEIpZbpU3OEBH15IHawmwCHL3vQRZ81kA8mJiaaDJdC9O1k5t0ZCZ0Iow/0?wx_fmt=jpeg)

MIPS——RISC 架构先驱的活跃历史和遗产
=======================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

读者可能在最近的新闻中注意到了计算机体系结构领域一个著名而杰出的名字：

> **GlobalFoundries 将收购 MIPS，以加速 AI 和计算能力**
> 
> _2025年7月8日_
> 
> GlobalFoundries（纳斯达克股票代码：GFS）（GF）今天宣布达成最终协议，收购领先的人工智能和处理器 IP 供应商 MIPS。
> 
> GlobalFoundries 总裁兼首席运营官 Niels Anderskouv 表示：“MIPS 拥有提供高效、可扩展计算 IP 的优良传统，这些 IP 专为性能关键型应用量身定制，在战略上与不同市场中 AI 平台不断变化的需求相一致。”

不过，这里的 MIPS 指的是 MIPS（公司），而不是 MIPS（CPU 架构）。因为 MIPS（公司）带给 GlobalFoundries 的不是 MIPS（架构），正如 EE Journal报道的那样，MIPS（公司）早在 2021 年就放弃了 MIPS（架构），转而使用 RISC-V ：

> 这是一段多么漫长而奇特的旅程。MIPS 科技公司不再设计 MIPS 处理器，而是加入了 RISC-V 阵营，放弃了其同名架构，转而采用一个有着深厚历史和技术渊源的架构。此举似乎预示着 MIPS 作为 CPU 家族的终结，以及可用处理器种类的进一步（略微）减少。这是一个架构的最终弧线……新的 MIPS 只是名义上的 MIPS。

MIPS（架构）还没有完全消失（稍后会详细介绍），但其下降轨迹现在很陡峭。

MIPS（架构）曾是领先的 RISC 架构，数十年来，它支撑了数百项重要设计，涵盖高性能图形工作站、互联网路由器乃至卫星。三十多年来，数十亿台基于 MIPS 的设备已出货。

有了这些成功，MIPS（架构）为什么会失败呢？

让我们从 MIPS 辉煌时期的巅峰时期开始调查，回顾一位著名的意大利水管工捕捉一只黄兔子的历程……

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKlGDZbibUM6hCYTgj7pZDvEiaIbWuaOXbROwiayeX6bsM0HzhEp7SbfoyLl3FhtQbYuXYn7MkMqvr5w/640?wx_fmt=jpeg&from=appmsg)

马里奥和 MIPS

在任天堂1996年推出的极具影响力和人气的游戏《超级马里奥64》中，一只粗糙绘制的黄色兔子活跃地出现了，但却转瞬即逝。这只兔子被锁在桃子公主的地下室里，帮助游戏中的同名水管工获得了两颗“能量星”。之后，它就消失了，再也没有出现在这款游戏以及其众多后续作品中。

黄兔的名字：_MIPS_

MIPS（兔子）是超级马里奥 64 设计师创造的首批角色之一，并在游戏早期开发中被广泛用于测试。

超级马里奥 64 的 MIPS（兔子）之所以如此命名，是因为该游戏所针对的主机搭载的是“MIPS CPU”，该 CPU 授权给 NEC 并由 NEC 制造。这款“MIPS CPU”兼具以下特点：

*   运行 MIPS“指令集架构”；并且……
    
*   由 MIPS Technologies Inc. 设计。
    
      
    

MIPS 架构和 MIPS 公司都起源于 20 世纪 80 年代初，最初是斯坦福大学的 John Hennessy 开发的首批精简指令集计算机 (RISC) 设计之一，后来 Hennessy 和其他斯坦福研究人员组成的团队创建了同样具有开创性的无晶圆厂微处理器设计公司。

为什么这个架构和公司被称为 MIPS？John Hennessy 解释道：

> 团队希望为这个项目选择一个能够突出性能的名称。大约九个月前，加州大学伯克利分校的 RISC 项目启动了，所以我们需要一个朗朗上口的缩写。“每秒百万指令数”（MIPS）听起来很贴切，符合项目的目标，但这个指标也被认为是“毫无意义的处理器速度指标”。因此，我们最终选择了“无互锁流水线级的微处理器”。

“... 没有互锁流水线阶段”是 MIPS 处理器设计的显著特征之一。

与 David Patterson 的伯克利 RISC 项目一起，MIPS 在 20 世纪 80 年代初开辟了 RISC 概念的道路。

在接下来的十年里，MIPS 的设计愈发精良，最终在 1991 年发布的 R4000 系列上达到顶峰，这是首批 64 位微处理器设计之一。此时，MIPS 已被其主要客户之一——工作站制造商 Silicon Graphics Inc (SGI) 收购。

R4000 被应用于众多创新型计算机设计。然而，要真正挑战英特尔的 x86 PC 架构，它需要一件事……产量。而能够满足这一需求的一个市场就是日益增长的游戏机市场。

索尼的 PlayStation 游戏机采用了 MIPS 的 R3000 32 位 CPU，该游戏机于 1991 年首次发布，并于 1995 年上市，从而进入了游戏机市场。不过，游戏机市场的明显领导者是任天堂，其超级任天堂娱乐系统 (SNES) 在全球的销量接近 5000 万台。

因此，当宣布任天堂的下一代游戏机将使用 64 位 MIPS CPU 以及由 MIPS 所有者 Silicon Graphics 设计的定制硅片时，人们对新游戏机的期望（和炒作）很快就超出了预期。

> 从项目伊始，我们的目标就是打造前所未有的最佳视频游戏平台。Silicon Graphics 子公司 MIPS Technologies Inc. 的 64 位处理器是该系统的核心，能够提供媲美好莱坞顶级特效的画质，并满足实时游戏所需的速度。
> 
> _任天堂力量杂志 1995 年 4 月_

CPU 是 NEC VR4300 的版本，本身是 MIPS R4300i 的授权版本，而 MIPS R4300i 又是 MIPS R4200 的低成本、低功耗衍生产品，旨在用于嵌入式应用。

VR4300 的“64 位”特性非常引人注目，因此该游戏机被命名为：_**Nintendo 64**_。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKlGDZbibUM6hCYTgj7pZDvEFsCPxNrQ2olWZpvVgGOKCWibgFOSbHkz45qmgT0MHbLHwP0nkeJFsuw/640?wx_fmt=jpeg&from=appmsg)

任天堂 64 主板。CPU 是左侧的大芯片。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKlGDZbibUM6hCYTgj7pZDvEZaiarxVWDYe0JBQ5xQIaGmpY3zvljyvsAQNRYzD3gN3Ymp6qWPZtZdg/640?wx_fmt=jpeg&from=appmsg)

NEC VR4300 CPU 芯片照片，用于 Nintendo 64 CC-BY-SA 4.0 来源：https://n64brew.dev/wiki/VR4300

那么，凭借如此先进的 MIPS 设计和任天堂在游戏开发方面的专业知识，Nintendo 64 是否能给这两款游戏带来不可逾越的领先优势呢？但事实并非如此。

任天堂 64 的 64 位 MIPS CPU 或许有点被夸大了：例如，它使用 32 位总线与内存之间传输数据，导致速度变慢。此外，任天堂 64 的上市时间较晚，以及使用 ROM 卡带而非 CD-ROM 光盘也阻碍了其发展。

索尼 PlayStation 的销量最终以超过 3 倍（1.02 亿台对 3200 万台）超越任天堂 64。索尼 PlayStation 2 采用了另一种 MIPS 设计，销量非常大（160 台），但任天堂（以及最终的索尼）在其下一代 GameCube 中放弃了 MIPS，转而采用 IBM 的 POWER 架构。在同一代游戏机中，微软的 Xbox 采用了英特尔奔腾 III 处理器，充分利用了微软的 x86 软件基础以及英特尔的产量和制造实力。

因此，尽管 MIPS 在几代游戏机上取得了成功，但它从未成功捍卫其作为最新设计首选 CPU 的地位。

* * *

MIPS（公司）于 1998 年被陷入困境的 Silicon Graphics 出售。它最终将受到 MIPS（兔子）一系列过度活跃的公司行动的影响：

*   2012年被Imagination Technologies收购；
    
*   2017 年出售给 Tailwood Venture Capital；
    
*   2018 年出售给 Wave Computing；
    
*   Wave Computing 于 2020 年宣布破产；
    
*   Wave Computing 将于 2021 年摆脱破产，更名为 MIPS。
    
      
    

问题就在这里：不稳定的母公司是指令集架构最不需要的。

随着公司控制权的变化，公司战略也发生了一些变化，也许事后看来，这些变化是明显的失误和失败。

与 RISC CPU 的长期竞争对手 ARM 一贯的专注、商业模式和稳定的公司结构形成鲜明对比。前 ARM 副总裁 Keith Clarke 撰写的《文化胜出》一书中，有一节详细阐述了 ARM 和 MIPS 多年来的各种竞争，首先是 MIPS（无论是架构还是公司本身）都比 ARM 领先多年：

> ...MIPS 计算机系统的 R3000 是一款 RISC 处理器，在高级 RISC 机器成立前两年即可作为嵌入式微单元获得许可。

本书最后对 MIPS 的消亡进行了反思：

> ARM 并不乐见如此强大的技术竞争对手的消亡。MIPS 处理器曾激励 ARM 开发出许多功能和产品，以帮助其合作伙伴赢得新的接口市场。这场竞争对 ARM 来说非常有利。

* * *

所以，MIPS 现在实际上已经成为技术史上的一个注脚。但它却是一个重要的注脚。以下是 MIPS 架构设计在其 40 年历史中所扮演的重要角色的几个亮点：

*   开创早期（1984 年）无晶圆厂半导体设计公司；
    
*   早期向制造合作伙伴授权嵌入式处理器设计（如前所述，1988 年的 R3000，比 ARM 领先几年）；
    
*   第二种架构（x86 之前）用作微软 Windows NT 开发的目标；
    
      
    

在此过程中，MIPS 为一些有趣的机器提供了动力，例如2003 年的图形工作站SGI Tezro ，运行 IRIX 并配备多达四个MIPS 16000处理器。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKlGDZbibUM6hCYTgj7pZDvEnwiaicyQ2uV8IxMMRe0ZnkDZpNPCI5Quy4ts1HAQszRwicGzHJic1ArJ7w/640?wx_fmt=jpeg&from=appmsg)

SGI Tezro 工作站 - 照片由 Thomas Amberg CC-BY-SA 2.0 拍摄 https://www.flickr.com/photos/tamberg/49152899957/

* * *

我们提到过，MIPS 架构并没有完全消失。它仍然活跃在（可能数亿台）仍在使用的设备中。Linux 内核支持它，您仍然可以使用流行的编译器为各种 MIPS 架构编译代码（以下是 Compiler Explorer 输出的一些 MIPS 汇编代码）。

不过，MIPS 最重要的遗产或许在中国。首款龙芯处理器于 2001 年设计，采用了类似 MIPS 的指令集：只是省略了少量受专利保护的 MIPS 指令。龙芯科技随后于 2007 年获得了完整的 MIPS 架构授权，并于 2021 年转向了自己的 LoongArch 架构，该架构被广泛认为是 MIPS 架构的一个分支。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKlGDZbibUM6hCYTgj7pZDvEvfvesrBhFATQg77DyMCK8fQuM9xrSkAohByKXTMicUbnZJQC0icvBQPg/640?wx_fmt=jpeg&from=appmsg)

龙芯 LS3A300-LP CPU - Von Windows1089 - Eigenes Werk，CC BY-SA 4.0，https://commons.wikimedia.org/w/index.php?curid=81445736

因此，MIPS 遗产（架构）中最重要的部分可能是中国用来构建其技术能力的步骤之一。

* * *

不过，MIPS（公司）的最终命运似乎只是给 GlobalFoundries 带来些许助力，从此销声匿迹。有点像 MIPS（兔子）。

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhKlGDZbibUM6hCYTgj7pZDvECYE9CAYUOwLyRmFia3M2zfdRoANloDE4dQ6JPgduib82B0A1hWiaK6CkA/640?wx_fmt=gif&from=appmsg)

MIPS（兔子）在超级马里奥 64 中可能只扮演了一个小角色，但它并没有被完全遗忘，例如在这个有趣的 YouTube 纪录片中 - 该纪录片还提供了上面使用的马里奥/MIPS 图像。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKlGDZbibUM6hCYTgj7pZDvE7EicicIZtKhhkH9J0UV2OwRYBWAec6PM54896aNIiaPcK1fQARJnbQmBQ/640?wx_fmt=png&from=appmsg)

https://youtu.be/lhvi38lRQsE

Babbage