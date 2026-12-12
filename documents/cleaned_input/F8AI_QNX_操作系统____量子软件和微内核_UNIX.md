---
eid: 05364fd3fa1d
is_stale: false
matched_chains:
- core:NVIDIA
- core:A100
- pcb:EMC
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:12'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmWLKI25d0Nf5uzPBvxDeEliaWeOxKMEp8rdfLDWakDo7CXhH5zdQIViaw/0?wx_fmt=jpeg)

QNX 操作系统 —— 量子软件和微内核 UNIX
=========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

1979年，戈登·贝尔和丹·道奇即将结束他们在安大略省滑铁卢大学的学业。为了攻读硕士学位，他们在实时操作系统课程中开发了一个名为Thoth的系统。Thoth之所以引人注目，不仅因为它是实时的、具有同步消息传递功能，还因为它最初是用B编程语言编写的。后来，它被用华盛顿大学原生的Eh语言（非常适合加拿大大学）重写，最后用Zed重写。贝尔和道奇接触的正是这个Zed编写的Thoth的最终版本。由于该系统始终使用高级语言编写，因此具有可移植性，无论底层硬件如何，程序都相同。无论是惯例还是设计，Thoth都强烈鼓励将程序构建为通信进程网络。作为实时操作系统（RTOS）课程的最终项目，学生们需要实现一个自己的实时系统。这段经历很可能是他们下一次冒险的关键。

  

![[]](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmdfbnUYkp83icvNmchhbu3mywAmXJ3409fnG2Bs24dSPh9Wk9cfnEc0Q/640?wx_fmt=jpeg&from=appmsg "[]")

第一个 QNX 系统是在 QNX 公司阁楼中发现的，由 Paul Leroux 提供

  

两人毕业后的第一年过得非常忙碌。他们搬到卡纳塔，进入北方贝尔研究公司（现为北电网络）工作，并于1980年3月30日创立了量子软件系统公司。为了继续研究和实验操作系统，他们组装了一台基于摩托罗拉6809的微型计算机。随着1981年9月IBM PC的发布，量子软件系统公司的工作重心也转向了这一目标。他们的目标是开发一款实时操作系统，使PC能够应用于工厂、通信系统以及任何需要可靠性的场合。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmyffPjNtbkBdL7qwsPs5q8GP546lL0cgibyqM8dQgfnlVWZyCtkUFa0w/640?wx_fmt=jpeg&from=appmsg)

  

Bell 和 Dodge 操作系统的第一个版本是 QUNIX 0.1（Q 可能代表 Quantum，或者 Quick，我从前 Quantum 员工那里看到过这两个名字），它运行在那台早期的手工组装的 8 位微型计算机上。据我所知，这个最早的作品从未在 Quantum Software 之外发布过。QUNIX 是一个模糊地类似于 UNIX 的微内核实时操作系统。我说它模糊地类似于 UNIX，是因为在这些早期版本中，存在一些严重的差异。在 QUNIX 中，也有类似CP/M的东西。每个磁盘都有一个驱动器号前缀，非磁盘设备文件的名称是保留的，并且命令与 UNIX 中的命令略有不同，通常简化到更像 CP/M 而不是 UNIX。另一个主要区别是目录层次结构。在传统的 UNIX 系统上，二进制文件存储在`/bin`或 中`/usr/bin`，配置存储在 中`/etc`，用户目录存储在 中`/home`。在 QUNIX 上，情况并非如此。路径变量中包含的命令位于 中`/cmds`，配置文件位于 中`/config`，操作系统二进制文件位于 中`/sys`，用户目录位于中`/user`，驱动程序位于 中`/drivers`，实用程序位于 中`/util`。当时，`man`命令不存在，因此使用了 。系统使用`help`代替，并使用_“父”、“子”_和_“兄弟”_标签来表示父进程和子进程。IBM PC 的 QUNIX 第一个版本于 1981 年底之前开发，并于 1981 年 12 月或 1982 年 1 月发布，这使得 QUNIX 成为 PC 平台上第一个已知的微内核操作系统。`ps``task`

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmz5NjKkhzzbM4YicbpMMs4fibfia8jKmIxY0wmqR8dVEeqTznvJFgqesUg/640?wx_fmt=jpeg&from=appmsg)QUNIX产品宣传册图片

  

Paul N. Leroux 有个有趣的小提示：左后方显示器上的条形图是为另一张新闻图片粘贴到显示器上的。它本来不应该出现在这张照片里，但由于当时几乎没有照片编辑工具，要解决这个问题就需要重新拍摄。他们选择在条形图出现的情况下进行印刷。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmXz1WNCm8WIZxoloPzzXgsjhsicBKgnGjUk64S8U4MbObiarn6ayC2j5w/640?wx_fmt=png&from=appmsg)QNX 0.4，图片来自 andreww591.blogspot.com

  

  

![QNX 0.4](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmufuJa3Skt2DBldZUialZUXbNJpUZnxZic5Pcl8oQpg3mGIovxuU3CiaHw/640?wx_fmt=png&from=appmsg "QNX 0.4")QUNIX 0.4，图片来自winworldpc.com

  

1982 年，随着 QUNIX 0.4.33 的发布，QUNIX 成为 IBM PC 上首款支持硬盘的操作系统，尤其值得一提的是，它支持 5MB 的 Davong 硬盘。考虑到 1982 年一张 10MB 的硬盘售价约为 3000 美元，该公司最初的目标价格略低也就不足为奇了。然而，当时 QUNIX 还不支持从硬盘启动。所有软盘内容都可以复制到硬盘上，但用户仍然需要从软盘启动。

  

![QNX 1.2 - 启动](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmPsG93XdARjicF4gCT5ysw2KF0EVwwTdaRGDrRsEnlibiaKViaMVQev4u4g/640?wx_fmt=png&from=appmsg "QNX 1.2 - 启动")QNX 1.2 启动画面，图片来自 winworldpc.com

  

  

![QNX 1.2 - 编译](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmcqyr0RF3J42xvko6P0qlxcIxVmA9SmRGZj4GAa8NaJ8spcg0Vyr1ow/640?wx_fmt=png&from=appmsg "QNX 1.2 - 编译")QNX 1.2 CLI，图片来自 winworldpc.com

  

  

![QNX 1.2 - 塔式](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmQj4beYeChG0EoCAiaQf2mCUoLKKnwMWjMd9iczVs10x5P45vrK2IY1xA/640?wx_fmt=png&from=appmsg "QNX 1.2 - 塔式")QNX 1.2，汉诺塔，图片来自 winworldpc.com

  

即使在开发的早期阶段，该系统也开始获得认可，这成为了一个小问题。QUNIX 这个名字与 AT&T 的 UNIX 名称过于相似。在 AT&T 的“停止并终止”声明之后，该系统于 1982 年底更名为 QNX。QNX 的第一个官方版本于次年发布。更名时，内核由大约 10,000 行 C 语言代码组成，用于处理任务调度、消息传递和任务优先级。其余所有功能都通过微内核的消息传递机制实现，以便彼此通信（甚至驱动程序、文件系统和网络）。消息队列的一个重要特性是网络透明，因此一台物理机器上的任务可以像本地机器一样轻松地与同一网络上另一台物理机器上的任务通信。这个天生就具有多任务和多用户的系统允许 4 到 16 个用户同时执行 250 个任务。如果 8087 可用，该系统将充分利用它，并且至少需要 96K 的内存。加载 C 编译器需要额外的 32K。这家小公司在 8088 上取得的成就令人印象深刻，即使在当时，RAM 要求相当高。1983 年 3 月，QNX 发布了 1.0 版，在 IBM PC 上运行，根据贝尔实验室的 Rao Mikkilineni 的测试，其速度达到了DEC VAX 11/780的 29% 到 47% ，具体取决于手头的任务。遗憾的是，我一直找不到他最初的测试记录，显然是在出版物_Personna中_。如果您有相关信息，我很想了解一些细节。虽然 RV1 仅限于 C 和 x86 汇编语言，但该公司正在努力开发BASIC 、FORTRAN 和 Pascal 编译器，这些编译器将利用通用代码生成器，允许混合使用多种语言而不会失去优化。随着 Apple Lisa、施乐系统和 VisiCorp 的 Visi-On 引入 GUI，Quantum 也制定了窗口化计划。据 Quantum 总裁 Syd Geraghty 于 1983 年 3 月 21 日在 InfoWorld 上报道，大多数客户都是大型企业的高端系统开发人员。1.0 版在 1983 年的售价为 650 美元（2025 年约为 2100 美元），其中包括 C 编译器、全屏编辑器、读取 MS-DOS 磁盘的功能以及全面的网络支持。我找不到太多关于 1.1 到 1.14 版本的信息，但我找到了一些关于 1984 年 11 月 15 日发布的 1.20 版本的信息。这个版本引入了当前目录中文件名的模式匹配，扩展了 Shell 编程，`login`现在是一个独立的任务，具有快速用户切换和登录堆栈功能`TCAP`（类似 terminfo），`ed`重写并支持全屏可视模式（类似 Vi），并增加了对 IBM AT（实模式）的支持。QNX 的价格也降至 450 美元。

1981年6月，安大略省教育部认定计算机技术对未来发展至关重要，并希望将计算机技术引入学校。他们也非常清楚，一些教师已经主动将微型计算机带入课堂，而Commodore PET是编程课程中最常用的计算机，而Apple II则是其他教育课程中最常用的计算机。如果要使用多台计算机，则意味着在实现标准化的过程中，软件开发成本将相当高昂，因此他们决定只需要一台计算机。1983年，教育部和加拿大先进技术联盟发现，现有的任何计算机都无法完全满足他们教育计算机的目标。到同年3月，一些需求已经起草完毕：类似PET的一体化设计、用于语音和音效的耳机输出、轨迹球、80186 CPU、多任务操作系统、彩色图形、语音合成、带重音符号的键盘以及网络存储（计算机本身没有物理磁盘）。这台机器被描述为有“_仿生海狸”_的绰号。

  

![图标](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmFVnVBtMLbV5ibVEPcCsUPIAEJcAn9yopWITzpDB33UicVOTiapibPqNkwQ/640?wx_fmt=jpeg&from=appmsg "图标")Burroughs ICON，图片来自 jasoneckert.github.io

  

有了这些规格说明后，加拿大教育协会 (CATA) 的罗伯特·阿恩 (Robert Arn) 创立了加拿大教育微处理器公司 (CEMCORP)，并赢得了教育部 1000 万美元的合同，用于开发首批机器。最终，ICON 被选中。这台机器最初由 Microtel 公司制造，运行 Quantum Software Systems 的 QNX 操作系统。首批机器于 1984 年交付。之后，机器由 Burroughs Canada 公司生产、销售和支持，1986 年与Sperry合并后，由 Unisys 公司生产、销售和支持。

  

![赛后内容——Unisys 偶像：一位加拿大 Xennial 人的回忆……](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmk9JkfpkF75JvFPQQJ38byvKFBF8ricttBoXI2rgYyEeIWkgQziaFz3nQ/640?wx_fmt=jpeg&from=appmsg "赛后内容——Unisys 偶像：一位加拿大 Xennial 人的回忆……")患有 Unisys ICON 2 的儿童

  

ICON 基于主频 7.16MHz 的Intel 80186处理器和 512K RAM构建。它缺乏本地存储，既没有硬盘也没有软盘驱动器。启动时，计算机通过 2.5Mbps 的 ARCNET 连接从本地 LexICON 文件服务器获取 QNX，并将操作系统加载到 RAM 中。加载完成后，用户登录系统，其主目录位于文件服务器上。单个局域网上最多可连接 32 台 ICON 计算机。将任何工作保存到软盘意味着将软盘放入文件服务器，然后将文件从 LexICON 硬盘（早期型号为 10MB，后期型号为 64MB）复制到该软盘。这些计算机的成本高达 2500 美元，但任何学校只需支付 495 美元，其余费用由政府承担。其中一项极具前瞻性的功能是课件。这本来是一个超文本系统，教育工作者可以编写页面，链接到其他页面，从而逐步构建庞大的语料库。甚至只需点击链接即可运行应用程序。在 ICON 正式发布之前，教育部就否决了这一模式，取而代之的是自上而下的系统，由教育部自行决定课程安排。这也导致 ICON 的早期型号配备了 QNX CLI 和 CEMCORP 文本编辑器。

  

![Burroughs ICON 电脑 – VintageComputer.ca](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmZDXemS8Yq1FvnibWdTYiaArz1aXkib14dhEMXOmwtIbb4ibu1hVSGUmkLw/640?wx_fmt=jpeg&from=appmsg "Burroughs ICON 电脑 – VintageComputer.ca")Burrougs ICON 内部，图片来自 vintagecomputer.ca

  

ICON 是一个既招人恨又招人爱的项目。批评者认为它成本高昂、浪费资源，而且无法让学生接触行业潮流。支持者则认为它实现了所有目标。它非常适合编程，在多任务处理、网络和运行教育软件方面也表现出色。该软件也非常可靠。QNX 正在发挥其最擅长的特长。

从使用过 ICON 的学生那里，我们得知它确实有教育游戏、文本编辑器、编译器、文字处理器、电子表格、电路设计和仿真软件以及 CAD 软件。当然，由于是联网机器，一些不循规蹈矩的学生想出了通过网络入侵其他机器的方法，将内容打印到其他学生的屏幕上，通常会造成一些混乱。再加上音频功能（后期型号甚至支持 MIDI），这种情况显然时不时会变得有点失控。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmgJ1OtmIUVrvV8zLHtM69vXWZuflTibVCVteSh24DPeia4bISJXF9IcpA/640?wx_fmt=jpeg&from=appmsg)Byte 的 QNX 广告，1986 年 4 月

  

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHme9fDLAEyJTUP0VJB6URJyde8PTlTAzfe7H2rpAW8ceSHECpJeQjia9w/640?wx_fmt=jpeg&from=appmsg)QNX 广告，Byte，1987 年 1 月

  

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmIxGR6A3zXqycKB6jHwKY9svE0FPfrrt2NJPoIDDFGdN0qq62htqeKg/640?wx_fmt=jpeg&from=appmsg)QNX 广告，Byte，1987 年 8 月

  

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmbGWyMkDx0AKlYH5ibVJFSUicnY1yB0GUh4ZN53dNma5BYPJhDeXkHtoQ/640?wx_fmt=jpeg&from=appmsg)QNX 广告，《Byte》，1987 年 11 月

  

我通常不会展示这么多广告，但这里有一个相当有趣的发展。OS /2于 1987 年 4 月 2 日发布，Quantum 将该操作系统视为真正的威胁。现在，与 UNIX 的比较又加入了与 OS/2 的比较，QNX 希望确保人们了解 QNX 的优越性。这则广告还向我们展示了 QNX 对 OS/2 运行 DOS 软件的能力的响应，通过使用 QDOS II（调用为`QDOS`）模拟器将该功能添加到 QNX，或者通过将 DOS 应用程序作为任务运行`RUNDOS`。QNX 也已移植到 IBM PS/2。这是 QNX 版本 2。  

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmQZQaYZnfHPdOenYibKnM9GWU7t9X7SfyvP8h6QCQEe4t2q9xRwPK1GA/640?wx_fmt=jpeg&from=appmsg)QNX 磁盘和手册来自 VirtuallyFun.com（通过 archive.org）

  

据我所知，QNX 2.0 的发布日期与 1.2 版的发布日期一致。但这个版本的发布似乎有些晚，直到 1987 年秋季才发布（比最初公布的发布日期晚了两年）。该版本提供了对 IBM AT 的保护模式支持、完整的 LAN 支持以及一些从BSD移植过来的网络增强功能、对高达 1TB 的文件的支持、单机最多 32 个串口，以及一个名为 House 的略显原始的 GUI，除了名字之外，我找不到任何相关信息。

  

![qnx-windows2](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmxb5HlQIdUoAE9BHztmbkgpmlIeOhz9nibib7gZphgh8IPJ0oibQeIDFibw/640?wx_fmt=png&from=appmsg "qnx-windows2")QNX 2.2 上的 QNX Windows 2.3，图片来自 VirtuallyFun.com

  

虽然我找不到有关 House 图形环境的任何信息，但可以使用运行 Open Look Window Manager (OLWM) 的 QNX Windows 。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmJoiaU0TeJecDTyzTdmps85zB1cwhF65Xcvdu6e1J6S1dwZ8UDzBf9NA/640?wx_fmt=jpeg&from=appmsg)上图为道奇和贝尔剪彩仪式；中图为扩建工程；第三阶段为最后阶段，第二栋建筑竣工

  

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmgMtGiatL1rgia6zyLQc32kYUP7lBDIzrc8MQ0EnfGc1tBGEUvv1xgNnQ/640?wx_fmt=jpeg&from=appmsg)这些建筑太大了，无法在 Google 地图上用一张照片拍下……甚至两张照片也拍不下。

  

1987年6月，量子软件系统公司停止租用办公空间，搬进了一栋专门为他们建造的大楼。此后，公司对这栋大楼进行了三次扩建，最终又添置了一栋大楼。就这样，公司从斯塔福德路215号搬到了特伦斯·马修斯新月街175号。

直到 1990 年，QNX 的广告仍然提到其在 80286 上的性能。这更像是 Quantum 在营销上投入不多，而不是没有取得任何进展。在 Dan Hildebrand于 1992 年 4 月_撰写的《QNX 架构概述》_中，我们发现该公司已经开发了 QNX 3.15 版本，科技媒体上关于操作系统的文章也提到 QNX 是利用 80386 特性的系统之一。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmZshib7Eqn41xETQEznDJ7937QyicX5w0EIMfCR44pMKxWkicuSAOD2kHw/640?wx_fmt=png&from=appmsg)QNX 4 演示软盘

  

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmrld2p5OLmvBiaQiamuf7YcOq8p2OREvia0ah8kwnxPFiaurejlI7jzOdTA/640?wx_fmt=png&from=appmsg)QNX 4 演示软盘、菜单和许可证

  

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmDmRVpXZibic6319icAc4D3SSApNm7IM4fuquF5yqsW6Jtr8DqRhxm6WjA/640?wx_fmt=png&from=appmsg)带有应用程序的 QNX 演示软盘

  

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmV8hJLAHic3qXXVCNTeg61qRS5PbbukfK9WicBKg8d1TjBxicnblHJzMTw/640?wx_fmt=png&from=appmsg)QNX 演示软盘，显示文件浏览器

  

1989 年，量子软件系统公司 (Quantum Software Systems) 开始对操作系统进行彻底的革新。新版本完全兼容 POSIX 标准，性能远超上一代 QNX 操作系统。4.0 版本于 1991 年发布。内核现在仅包含 14 个与 IPC、网络、调度和中断相关的调用，内核大小仅为 7K（605 行代码），这使得整个内核能够轻松放入当时的 CPU 缓存中。与早期版本不同，消息不再按队列排列，而是在进程之间复制。兼容 POSIX 标准使得软件移植更加便捷，也意味着目录层次结构对于 UNIX 老手来说更加熟悉。除了源代码兼容性之外，自 1992 年起，量子软件公司还积极致力于实现与 UNIX 的二进制兼容。1994 年，除了 POSIX 标准和性能之外，QNX 4.1 还引入了 QNX Photon microGUI。该系统由 Patrick Hayden 和 Robin Burgener 开发。与底层系统类似，Photon 是基于微内核（约 20K）构建的，并且对网络透明。Photon 应用程序可以随时将其界面_传送_到另一台 QNX 4 机器，或者可以轻松地将其从一台设备拖到另一台设备。Photon 同样允许远程监控或控制用户界面。无论设备类型（台式机、笔记本电脑、手持设备、服务器）如何，此功能均可正常工作。对于需要 X Windows 系统（X11R5、Motif Window Manager）的用户，Photon 也提供了相应的支持，尽管 Photon 确实实现了一个与 X 兼容的二进制接口库。由于其轻量级的特性，该公司得以发布一个演示光盘，将网络、Web 浏览器、Web 服务器、图形环境、文件管理器、文本编辑器、矢量动画演示和汉诺塔游戏集成到一张 1.44MB 的软盘上。与之前的 QNX 版本不同，版本 4 至少需要 Intel 80386 处理器和 VGA 显卡。不支持 16 位系统。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHm3In2OU8IIJGlGfjsiaicfnWlYGYPtgouK8HgciagicWPtUFpXssUf8gqGg/640?wx_fmt=jpeg&from=appmsg)

  

_**安大略省卡纳塔，1994 年 9 月 —** QNX 软件系统有限公司，QNX 实时操作系统的开发商，宣布推出一款专为手持设备和嵌入式应用打造的独特窗口系统。  
  
据公司通讯和产品管理部门的 Rob Oakley 称：“Photon 窗口系统是同类产品中的首创——它是基于图形微内核构建的图形用户界面 (GUI)。QNX  
  
软件系统公司将 Photon 窗口系统设计为一个图形微内核和一个协作进程组，该设计基于该公司的 QNX 操作系统（一个微内核网络分布式系统）。Photon  
  
的协作进程能够将系统扩展为功能齐全的窗口系统，或缩小到适合资源受限的环境，例如手持个人电脑 (HPC) 和紧凑型嵌入式系统。Photon  
  
提供了一个丰富的窗口部件库，其操作方式与 X Window 系统窗口部件集非常相似，并采用了 X 风格的 API。此外，还提供类似 Motif 的窗口管理器和代码生成的可视化应用程序构建器。  
  
Oakley 表示：“Photon 极其轻巧快速。它仅占用 256K 内存，却提供了强大的 GUI 功能。”  
  
与 QNX 操作系统本身一样，Photon 也具备网络透明性——运行 Photon 和 QNX 的 HPC 配备无线 LAN 接口，即可成为 LAN 的透明扩展，能够使用 LAN 的所有资源，就像它们直接集成到 HPC 中一样。这为 HPC 用户带来的强大功能难以言喻——想象一下，掌中拥有 100 台奔腾处理器的强大性能！  
  
研发副总裁 Dan Dodge 表示：“Photon 应用程序高度网络化。从应用程序的角度来看，LAN 上所有节点的所有资源看起来就像一台逻辑机器。环境非常透明，用户可以将应用程序从一个物理屏幕拖到另一个物理屏幕。”  
  
例如，工厂控制环境中的用户可以走到计算机前，将应用程序从控制屏幕拖到 HPC 上，然后带着它走到工厂车间，与实时应用程序进行交互。  
  
尽管 Photon 的目标客户是紧凑型环境，但其动态范围非常广泛。“Photon 的 API 和丰富的小部件库可以支持高性能 GUI 应用程序，这些应用程序拥有足够的功能来进入 X 领域，同时仅消耗极少的资源，”Dodge 说道。QNX  
  
操作系统是一款经过 POSIX 认证的实时操作系统，适用于英特尔和 AMD 处理器。QNX 具有可扩展性和模块化的特点，适用于各种环境，从紧凑型嵌入式控制器到资源丰富的基于 X 的开发系统，再到运行数百个 CPU 的分布式实时系统。_

4.2、4.22 和 4.24 版本均于 1995 年发布。最终的 QNX 4 版本发布于 1997 年，为 4.25。在 ESA，至少有一套 QNX 4 系统运行了 20 多年，无需重启。这得益于外设可以热插拔、驱动程序可以更改，以及网络节点可以在不关闭系统的情况下添加或移除。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmomz7dw7gIW0VIf3JjKsUzwteeVZdGJQOCjwqPcUmhL0rgJUTquicwKw/640?wx_fmt=jpeg&from=appmsg)

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmp3wNS1QDjFAl2NosEqbEcC1N50cmyH9Im4wOmWoWySQSEicmFEdEgfw/640?wx_fmt=jpeg&from=appmsg)

  

值得注意的是，1994年，Quantum更名为QNX软件系统有限公司。凭借新名称和新版本的操作系统，该公司赢得了一些重要的应用。从FasFax的POS系统（该系统允许从不同地理位置实时获取销售数据），到佐治亚州立大学的视频会议系统，再到工厂、发电厂、医院、机顶盒、电话系统、火车、喷气式飞机、航天飞机、互联网服务提供商（ISP），甚至交通信号灯。当时，单个许可证的价格降至285美元左右，到1995年，QNX已成为x86系统领先的实时操作系统。该公司的大部分收入来自大型企业。

当然，20 世纪 90 年代变革即将到来，QSSL 对此心知肚明。该公司从 QNX 4.24 版本内核中抽取了一部分，并对其进行了分叉。此次分叉有多个目标：系统需要支持对称多处理 (SMP)、POSIX 以及更易于移植到新硬件。内核仅处理进程间通信 (IPC)、消息传递、中断和定时。线程成为调度的最小单位。新的进程管理器使用加载线程将进程的映像复制到内存中，从而释放进程管理器以在程序继续加载的同时处理其他请求。当然，作为一个实时系统，在调度任何时间关键型进程时都会使用优先级，并且新进程默认继承其父进程的优先级。进程管理器的大小为 32K（与内核本身大小相同），但增加了内存分配、进程上下文、资源管理器命名空间等功能。在这个新的 QNX 版本中，进程管理器在微内核的地址空间内运行，但它是操作系统中唯一这样做的元素。此版本的大部分网络堆栈来自 NetBSD，因此可以使用 NetBSD 网络驱动程序。另一个重大变化来自更广泛的 UNIX 世界——GCC。这自然意味着语言支持范围得到了相当大的扩展，不仅包括 C、C++，还包括 GNU 编译器集合支持的所有其他语言。这成为了 1996 年发布的 QNX Neutrino 1.0。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmEMsdrOLv5cbYMw2NPx4tkGUSITR0R5NoHricCo88fCwb6HIUG9ATL8A/640?wx_fmt=jpeg&from=appmsg)

  

1998年10月19日，QSSL发布了QNX Neutrino 2.0，其特点是UPM（通用过程模型）。用首席技术官 Dan Dodge 的话说：

> _UPM 的理念很简单。它超越了其他主流嵌入式操作系统提供的有限 MMU 保护（这些操作系统仅阻止应用程序破坏内存），并将这种保护扩展到内核级别的服务。结果如何？基于 MIPS 和 PowerPC 的嵌入式系统首次能够智能地从驱动程序、协议栈和自定义操作系统扩展中的软件故障中恢复，通常无需重启。_

QNX 当时正向非 x86 平台发展，包括 PowerPC 处理器：401、403GC、603e、821、823、860；MIPS处理器 R4000 和 R5000；当然还有 80386 及之后的所有 x86 CPU。然而，当时的开发环境仅限于 QNX 4 和Windows 95 / 98 / NT 。

随后又发布了另一份关于与Amiga合作的公告：

_**德国科隆，11 月 13 日**——Amiga 公司今日宣布与 QNX 软件系统有限公司合作，利用 QNX 实时操作系统 (RTOS) 作为下一代 Amiga 架构的基础。该声明于科隆 98 计算机展上发布。_

_Amiga 公司总经理 Jeff Schindler 表示：“Amiga 凭借其世界领先的多媒体架构在 80 年代震撼了整个行业。QNX 的 RTOS 与 Amiga 的许多独特品质如出一辙。它为我们实现 Amiga 在新千年重生的愿景奠定了基础。”_

_QNX 软件系统有限公司首席技术官兼联合创始人 Dan Dodge 表示：“我们认为此次合作是卓越操作系统技术、共同企业文化和共同商业愿景的强大结合。”_

_**关于 Amiga**_

_Amiga Inc. 是一家专注于下一代 Amiga 架构的科技公司，持续关注多媒体和互联网领域。自 1985 年推出 Amiga A1000 以来，Amiga 一直是高效利用内存和硬盘容量的典范，并在多媒体、32 位多任务处理和自动配置领域引领行业发展。Amiga 引领行业将计算机图形、动画、电影片段与立体声（即如今的多媒体）完美融合。访问 http://www.amiga.com 和 http://www.amiga.de。_

_**关于 QSSL**_

_QNX 软件系统公司成立于 1980 年，是全球三大实时操作系统供应商之一，其产品已授权应用于全球超过一百万个系统。公司已在航空航天、电信、医疗仪器、过程控制、销售点、消费电子、金融和电话等多个行业建立了强大的客户群。公司总部位于加拿大渥太华，产品销往 100 多个国家。_

考虑到 Amiga 加速器一直使用 PowerPC 芯片，而这些芯片现在得到了 QNX 的支持，Amiga 的移植应该比较简单。Gateway 的 Amiga 团队正与 QSSL 密切合作，围绕运行 QNX 的 PowerPC G3 和 G4 芯片构建新的 Amiga（Amiga NG），这些芯片显然被设计为单处理器、双处理器和四处理器机器。在 alpha 测试期间，Gateway PowerPC 主板显然存在一些问题，双方互相指责。到 1999 年中期，Gateway、QSSL 以及某种程度上的摩托罗拉为该项目投入了巨额资金，Gateway 开始坚持要求确定 QNX Neutrino 移植的确切日期。显然他们并不满意，我认为两个团队之间的沟通（其中一个团队一直很好）到此时已经不太顺畅了。1999 年 7 月 8 日中午，Dan Dodge 宣布成立_Amigans 的 QNX 开发者网络_。随后，第二天 15:15 又发布公告：

_八个月前，我们被 Amiga 选为其基础操作系统合作伙伴。我们的开发团队非常高兴能够参与到这样一款创新产品的重生中。为了应对这一挑战，我们深知需要付出巨大的努力。联盟宣布后不久，我们就安排了一支团队负责 Amiga NG 的开发工作。在接下来的几个月里，我们投入了越来越多的工程资源，致力于将 QNX 打造为一个先进的多媒体平台。迄今为止，我们的投入巨大。这些成本都是我们自己承担的。_

_今天从吉姆的信中可以清楚地看出，我们未能入选下一代 Amiga 的开发团队。我们当然感到失望。那么，我们现在的立场是什么呢？我们无意混淆 Amiga 社区。我们为我们所取得的成就感到自豪，并希望 Amiga 人也能参与其中。我确实承诺过要推出一款操作系统，我打算信守承诺。我不想分裂社区，也不想卷入口水战。我不要求你们“相信”我或相信我的话。QNX 和 Amiga 都承诺在不久的将来将技术交付到你们手中。我只希望你们对 QNX 的评价基于我们的工作和成果。_

_感谢迄今为止我们所得到的大力支持。_

吉姆·科拉斯的信部分内容如下：

_亲爱的朋友们，_

_经过数月的研究以及与所有技术合作伙伴的深入讨论，我们决定将 Linux 作为全新 Amiga 操作环境 (OE) 的主要操作系统内核。我知道，鉴于之前关于 QNX 的公告和活动，这个决定对很多人来说可能令人震惊。这是一个非常复杂且艰难的决定，我向各位保证，我做出这个决定之前经过了大量的研究和深思熟虑。我们从二月份就开始研究 Linux，但直到几周前才最终敲定。我们计划在未来几天发布的技术简报中向 Amiga 社区通报这一消息。_

_由于 QNX 在过去几天发布的信息，我不得不在技术简报会之前告知大家关于 Linux 的决定。这些信息尚未经过 Amiga 的审核或批准发布。鉴于我们关于 Linux 的决定，这些信息令人困惑且具有误导性，因此我想花点时间澄清一下情况。由于具有法律约束力的保密协议，我无法透露 Amiga/QNX 讨论的任何细节，但我可以与您谈谈我们使用 Linux 内核的决定。我相信，一旦您了解了这一决定的理由，您就会同意这是一个正确的决定。_

_在继续之前，我应该指出，我们的技术决策不会对 QNX 产生负面影响。我相信 QNX 是一家拥有卓越技术的优秀公司。我只是相信 Linux 能让我们更有机会成功执行我们的计划。去年年底，我们决定选择 QNX 作为我们下一代多媒体融合计算机 (MCC) 的操作系统合作伙伴。今年 2 月，当我接任 Amiga 总裁时，我启动了对现有 Amiga 计划和决策的深入审查。作为 Amiga 总裁，我必须确保我们制定的战略和执行计划能够帮助 Amiga 和 Amiga 社区取得成功。我们审查了我们的战略、架构决策、技术合作伙伴和执行计划。在此期间，我们还吸纳了一些非常有才华且经验丰富的人才，帮助我们最终确定技术和产品决策。我相信，我们现在拥有一个坚实而激动人心的计划，值得大家信赖。_

_过去一年，Linux 作为市场上一种可行的开放式操作系统替代方案，发展势头强劲。这种势头、众多软件供应商对 Linux 应用程序的投入日益增长，以及硬件供应商提供的 Linux 设备驱动程序日益丰富，使其成为一个极具吸引力的候选方案。此外，由于所有重要的组件供应商都投入资源编写 Linux 驱动程序，因此很难将它们移植到另一个操作系统。使用 Linux 操作系统作为 Amiga 操作系统的基础，使我们能够利用大量可用的软件驱动程序和实用程序。这使我们能够快速支持多种显卡和其他外设。_

_鉴于上述优势，我们决定对 Linux 进行深入的技术分析，以确定它是否适合我们新的 Amiga 操作环境 (OE)。在将部分高级操作环境和 AmigaObject 架构移植到 Linux 的过程中，我们发现 Linux 内核在跨网络的分布式对象消息传递等方面具有显著的性能优势（性能比 Windows NT 提升了 10 倍）。_

_这是否意味着下一代 Amiga 不会独一无二？绝对不是！请记住，操作系统内核只是全新 Amiga 操作系统的一个组件，其硬件是独一无二的。Amiga 操作系统的革命性之处在于它扩展了传统操作系统，为新型便携式应用程序（存在于普适网络计算环境中的应用程序）提供了宿主环境。我们将集成多种技术，包括高效的窗口环境和独特的用户界面。总而言之，我们决定使用 Linux，因为它发展势头强劲，而且它是一项扎实的技术，为我们的全新 Amiga 操作系统奠定了良好的基础。_

_此外，Linux 社区是一股令人印象深刻的力量，我们应该与之保持一致。我们与 Linux 社区拥有许多共同的价值观和目标。使用 Linux 作为我们的操作系统内核，使我们能够构建一个独特且革命性的操作环境，同时充分利用 Linux 的巨大发展势头。即将发布的技术简介将进一步阐述我们的架构以及整合所有选定技术的计划。我相信，您读完之后，就能理解下一代 Amiga 的革命性本质。我向您保证，Amiga 和 Amiga 社区将成为下一场计算机  
革命的驱动力。_

作为当时使用Linux的用户，我认为这是一个错误的决定。尽管 Linux 势头强劲，但它并不像 QNX 那样稳定、可靠或高效（现在仍然如此）。如果认真考虑网络性能，那么 BSD 系统会是更好的选择。Linux 的硬件支持实际上也并不那么出色。虽然它可以在相当多的设备上运行，但它并不总是能很好地支持这些硬件，也并不总是支持所有功能。此外，QNX 当时正在为新款 Amiga 开发驱动程序。当然，这些都不重要。Gateway 最终选择完全剥离 Amiga。新 Amiga 公司随后转向 AmigaOne Partners 开发 Amiga OS 4。

QNX Neutrino 2.1 于 1999 年发布，支持 Java、Glide API、各种微控制器、ARM 、StrongARM和 Hitachi SH-4。有趣的是，此版本包含包括 RealPlayer 和 Photon 中的 X 在内的测试版软件包，以及包括 Quake 3 Arena 和 Doom 在内的实验性软件包。

1999年9月14日，QNX发布了一项决定其未来命运的声明。该公司与摩托罗拉合作开发汽车驾驶员信息系统，其中包括车载导航、互联网接入、自然语言处理、汽车音响、多媒体和车辆信息仪表盘。虽然摩托罗拉负责mobileGT的部门未能存续，IBM负责Java的部门也未能存续，但QNX却在该领域生存下来并蓬勃发展。

  

![截图：os qnx621 01](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmAic9iarTmszmG0ibZnRZj9WwAS93hKqmO2r8zflEBDOLiaajTlCxmM0tDg/640?wx_fmt=png&from=appmsg "截图：os qnx621 01")QNX 6.2.1

  

  

![截图：os qnx621 02](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmXMVIlVffO2f8F6kueOP1T72ueJ0iaEKIOFE7yXDbYGKxMia3mTL8ctfw/640?wx_fmt=png&from=appmsg "截图：os qnx621 02")QNX 6.2.1 软件安装程序

  

  

![截图：os qnx621 03](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHm4E5Z3al9TzTL4YVtiawicvt8q370tFviaIvYxEZAQIc3FvLxKTiaw1uUAg/640?wx_fmt=png&from=appmsg "截图：os qnx621 03")QNX 6.2.1 文件管理器

  

  

![截图：os qnx621 05](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmf7nB4aJxkziaRKCoYfL25z9eWGkhiaVP7APCjvibeW7vO6fOPfNyZq0rQ/640?wx_fmt=png&from=appmsg "截图：os qnx621 05")QNX 6.2.1 Voyager 网络浏览器

  

QNX 6 版本于 2001 年 1 月 18 日发布。新版本专注于多媒体，包括流媒体视频和音频以及硬件加速的 MPEG 编解码。新系统包含一个基于 Web 的软件包管理器，大大简化了可用软件的安装。值得庆幸的是，所有受支持的架构现在都可以用于开发 QNX 原生软件。6.1 版本主要是一个补丁版本，并于同年晚些时候发布。QSSL 是 Eclipse 基金会的创始成员之一，随着 2002 年 6 月 4 日 Momentics 工具套件（以及 QNX 6.2）的发布，QNX 软件开发得到了显著的提升。这主要是 Eclipse IDE 与一系列面向 QNX 和 Photon 的插件的结合。

  

![截图：os qnx630 22](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHm8Tdqwo4HMPSxia6E3JbRRINFH2kQOb57yc74CQ8QjG9I8gnsmchibrIg/640?wx_fmt=jpeg&from=appmsg "截图：os qnx630 22")6.3版本登录

  

  

![截图：os qnx630 23](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHm17uDdadGrc5QZiasXEsesibKscTictRc7zZrqzFp0qtk7GKuuStZ4xZkg/640?wx_fmt=jpeg&from=appmsg "截图：os qnx630 23")Mozilla 6.3 版

  

  

![截图：os qnx630 24](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmTsDNxWDUarOoJdhYtibz5moibsuPJtUs70TusL0LpFVApz3jP2eIYv9A/640?wx_fmt=jpeg&from=appmsg "截图：os qnx630 24")带有文件管理器和终端仿真器的 6.3 版

  

QSSL 于 2004 年 6 月 3 日发布了 QNX 6.3 版本。该版本在视觉上略有不同，Voyager 也被 Mozilla Suite 取代。开发环境得到了改进，现在提供了一个集群框架，用于开发利用分布式处理的网络应用程序。此版本的亮点包括 SCTP 支持、IP 过滤器和 NAT 支持、IPv6 支持、2D 和 3D 图形分层/合成、Photon 中完整的 UTF8 支持、USB2 主机支持，以及在 x86 和 PPC 上支持高达 64GB 的 RAM，在 MIPS 上支持高达 1TB 的 RAM。

2004年10月27日，QNX软件系统有限公司被哈曼国际工业公司收购。哈曼特别希望将QNX Neutrino的重点放在嵌入式市场，并在该市场中，尤其是在汽车应用领域，哈曼此前已在音频领域发现了市场。在哈曼的领导下，QNX作为一个独立部门运营，由丹·道奇担任首席执行官。虽然QNX继续服务于网络、医疗和工业市场，但其发展方向已非常明确。与摩托罗拉在汽车领域的合作将成为其主要市场。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmz4OGh6M0NVGO2CVZmtYOiabt3vPdvhp3pLsM2vANbNuYZ4z7T2U3aCA/640?wx_fmt=jpeg&from=appmsg)2009 年左右的 QNX CAR

  

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmJYQpf137a6zCdz2HgIeayQP9MVSgJKibkRmwOKhAM6G7CoRUiaicce6pw/640?wx_fmt=jpeg&from=appmsg)与 2009 年不同的 QNX CAR 界面

  

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHm2T0B9e2bkwgsYfnHlib96JBMnHgHKkT5lxzZPpSicBetzRDoP3icqpib9g/640?wx_fmt=jpeg&from=appmsg)QNX CAR 概念硬件，图片来自 Paul Leroux

  

QNX 的开发持续进行，先后推出了 6.3 SP1、SP2 和 SP3。6.3.2 版本于 2006 年 8 月 16 日发布，6.4 版本于 2008 年 10 月 30 日发布，6.4.1 版本于 2009 年 5 月发布。在此期间，QNX 引入了对 Adobe Flash 的支持，并开发了 QNX CAR 平台，并因其努力而荣获 Adobe 颁发的奖杯。该平台由模块化组件构建，允许制造商根据细分市场进行组合和搭配。宝马、奔驰、道奇、丰田、大众和奥迪等公司都选择了 QNX。QNX 在 2007 年至 2009 年期间演示其汽车系统时，推出了概念仪表盘。这些设备均在 ARM CPU（通常是 Freescale i.MX6 或 TI Sitara \[Cortex A8\]）上运行 QNX Neutrino，并搭载 EtherCAT 运动控制库。许多演示单元的 UI 均采用 Qt5 和 QML 创建，少数演示单元则配备了硬件加速的 OpenGL 接口。从 2008 年到 2010 年，QNX 已获授权用于超过 1700 万套车载系统，两年内增长了约 130%。截至 2010 年 3 月，已有超过 200 辆汽车搭载 QNX 系统出货，QNX CAR 平台的参与者超过 60 家。这些参与者包括 17 家汽车制造商和 26 家汽车供应商。

2010 年 4 月 9 日，RIM 宣布以 2 亿美元从 Harman 手中收购 QSS：

_RIM 总裁兼联席首席执行官 Mike Lazaridis 表示：“RIM 对收购 QNX 软件系统公司 (QNX Software Systems) 的计划感到非常兴奋，我们期待 Harman、QNX 和 RIM 之间持续合作，进一步整合并提升智能手机与车载音响及信息娱乐系统之间的用户体验。除了我们有意拓展 QNX 在汽车及其他市场的机会之外，我们相信，收购 QNX 还将为 RIM 带来其他价值，包括支持某些尚未公布的智能外设产品计划、为 RIM 的产品组合增添宝贵的知识产权，并基于 RIM 和 QNX 团队目前在操作系统领域拥有的丰富且互补的专业知识，为两家公司带来长期的协同效应。”_

_哈曼董事长、总裁兼首席执行官迪内希·C·包利瓦尔 (Dinesh C. Paliwal) 表示：“我们非常高兴与 RIM 加强合作关系，这将带来更多机遇，两家创新领导者将携手为行业带来全新的连接解决方案。我们期待与 QNX 保持密切合作，并继续利用其为哈曼和我们的客户提供的尖端软件解决方案。我们相信，我们的主要客户将全力支持这一举措，并将其视为推动智能设备无缝连接和集成的重要一步。”_

_QNX 软件系统公司首席执行官丹·道奇 (Dan Dodge) 表示：“与哈曼一样，RIM 也同样热衷于创新和可靠性，因此我们对此次合作感到非常激动。此外，RIM 将给予我们最好的授权：继续我们的创新之路，并加大对核心产品、专业服务和市场推广渠道的投资。现在是成为 QNX 客户的绝佳时机，我们专注于与 RIM 合作，为下一代互联和嵌入式设备打造一个更加激动人心的平台。”_

同样在 2010 年，QNX 推出了 QNX Safety 内核版本。这是 Neutrino 的一个版本，专门针对关键任务应用进行了安全加固。该版本一直沿用至今，最新版本 (8.0) 已通过 TÜV Rheinland 的独立认证，符合多项标准，包括 ISO 26262 ASIL D、IEC 61508 SIL3、IEC 62304 Class C 和 ISO/SAE 21434。除了安全加固之外，QNX Safety 版本仍然与 Neutrino 的原生 API 和 POSIX 完全兼容。

  

![自托管 QNX Neutrino RTOS](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmTvMxTPE0nsqArLoobaNyDXgTuxLP9N6MRAViavibtsflSNuMzuehBtibg/640?wx_fmt=png&from=appmsg "自托管 QNX Neutrino RTOS")QNX Neutrino 6.5

  

2010 年 7 月，QNX Neutrino 6.5 发布。此版本在系统内存利用率过高时提升了内核性能，并增加了僵尸收割功能和地址空间随机化功能。此外，SMP 支持也得到了增强，CPU 支持也扩展到了 ARMv7 Cortex A-9。Photon microGUI 也得到了一些改进。正如预期的那样，所有从 BSD、Linux 和 GNU 导入的程序都进行了版本更新。此版本可以使用 NetBSD 的 Pkgsrc 工具。

  

![img-00000025.jpg](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmeATb5Us1jC6xhr2ViaBFbCWKySA5p53Ia4aibd41oKU55kf1iccPVgJbA/640?wx_fmt=jpeg&from=appmsg "img-00000025.jpg")BlackBerry PlayBook 主屏幕

  

  

![img-00000022.jpg](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmSIK7uq2XoeB0xb0VOtIjQsR1cn17MI3ZbzibWGBpwUBayBiaMuAGmmSw/640?wx_fmt=jpeg&from=appmsg "img-00000022.jpg")BlackBerry PlayBook 应用程序切换器

  

6.5 版本发布后不久，就被分叉用于创建 BlackBerry Tablet OS 和 BBX。首款搭载 RIM QNX 衍生操作系统的设备是 PlayBook，它搭载 OMAP 4430 SoC（1.5 GHz 双核 A9 处理器）、PowerVR SGX540 GPU、1GB RAM、16GB eMMC 闪存、1024 x 600 分辨率的 7 英寸 LCD 显示屏、蓝牙、802.11n、USB2、micro HDMI 接口、500 万像素后置摄像头和 300 万像素前置摄像头。PlayBook 尺寸为 5.1 英寸 x 7.6 英寸，厚度约为 2/5 英寸，重量略低于一磅。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmu9LPviaH7H0443Fx23W5EEOBIaGsF97Rd7kkmoxvQvy8KCWsbWfGB9g/640?wx_fmt=jpeg&from=appmsg)BlackBerry Playbook，图片来自pcper

  

PlayBook 于 2011 年 4 月 19 日发布，市场评价褒贬不一。虽然许多人喜欢它的 WebKit 浏览器、用户界面、HDMI 输出和多任务处理功能，但也有人对某些应用程序需要黑莓手机才能运行感到不满。此外，第三方应用程序也比较匮乏。不过，后一个问题后来有所改善。虽然发布时应用程序数量不多，但到第二年同期，应用程序数量已超过 2.4 万个。截至 2013 年 6 月，PlayBook 的销量约为 246.5 万台。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmQf17R83cTNPh07ldBX2ZNpPXpT9cZYC5icQN2pfPTov9G5v8gEb1SRQ/640?wx_fmt=jpeg&from=appmsg)BlackBerry Z10，图片来自 CNET，作者：Josh Miller

  

BlackBerry Z10 于 2013 年 1 月 31 日发布，搭载 BBX 系统（由于商标纠纷，官方名称为 BlackBerry 10，在 BBX 发布会上，RIM 宣布将公司名称更改为 BlackBerry Limited）。Z10 LTE 版搭载高通骁龙 S4 Plus SoC（双核 1.5GHz Krait CPU、Adreno 225 GPU），非 LTE 版搭载 TI OMAP 4470。外壳为塑料材质，内框为不锈钢，右侧的开/关机、语音控制和音量按钮均为金属材质。虽然它没有 iPhone 那样高端大气上档次，但拿在手里感觉不错。Z10 的尺寸为 5.1 英寸 x 2.6 英寸，厚度略大于 1/3 英寸（略大于 iPhone 5）。这款设备外观时尚，售价 599 美元，在当时来说价格不菲。然而，它的屏幕却非常出色。它配备了一块 4.2 英寸 LCD 屏幕，分辨率为 1280 x 768，ppi 为 355（iPhone 5 为 326ppi）。该设备配备一个 200 万像素前置摄像头和一个 800 万像素后置摄像头，支持 HDR、全景拍摄和 30fps 的 1080p 视频录制。Wi-Fi 为双频 802.11n，并支持蓝牙、GPS 和 NFC。当然，连接功能远不止于此。这款设备还配备了物理端口：micro USB2、micro HDMI 和 3.5mm 音频接口。

BBX 大量使用了手势操作，从底部向上滑动即可返回主屏幕，向右滑动即可进入应用程序库，向左滑动即可进入 BlackBerry Hub。Hub 将短信/彩信、电子邮件、社交媒体、聊天、通知和通话功能整合到一个统一的位置。BBX 采用了 QNX Neutrino 技术，但又有所不同。多任务处理限制为同时运行 8 个应用程序，我认为这是由于应用程序框架的原因。开发人员可以选择使用 C/C++ 和 Cascades UI 框架，或者使用结合了 HTML5 和 Zepto.js（JQuery API，但压缩后为 8.4k）的 WebWorks，或者 WebKit，或者 Adobe AIR（Flash），或者 Android 运行时。由于应用程序类型如此之多，必须围绕资源管理做出决策，并对性能何时会变得不可接受做出最佳预测。

黑莓一直无法与 iPhone 和安卓竞争，BBX 是他们最后的希望。到 2014 年，BBX 已位居 Windows Phone 之后，位居第四。到 2017 年，很明显，他们在移动市场上已经无法生存。由于粉丝的极度忠诚，他们决定将 BBX 维持到 2022 年。作为一款运行在优质硬件上的优秀操作系统，BBX 为何会失败？最紧迫的问题可能是应用程序支持。虽然 BBX 可以运行一些安卓应用程序，但支持有限。由于 iOS 和安卓系统现有的用户基数巨大，该平台同样未能吸引到大量开发者。为 BBX 开发的应用程序通常成本低廉。最后，转向触摸屏激怒了黑莓现有的粉丝群。对于那些仍然依赖黑莓生态系统的用户来说，键盘是主要原因之一。取消实体键盘让许多粉丝感到被背叛。当黑莓有限公司发布另一款带有物理键盘的手机时，已经有点太晚了。

2013年9月20日，黑莓有限公司宣布裁员4500人，亏损10亿加元。23日，该公司宣布被费尔法克斯金融控股公司以每股9美元的价格收购。这笔交易于11月取消。程守宗出任首席执行官，并启动了一项扭转乾坤的计划，专注于QNX原有的医疗、金融、法律和关键任务系统市场。这一战略重心使得该公司于2014年12月11日将福特汽车公司纳入其QNX客户（福特此前曾使用微软汽车）。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmPa0TfhrXqd7EicIibO95bFicKgvibRMHHlh2EtwEBiahqdYjmlSusVza72Q/640?wx_fmt=jpeg&from=appmsg)

  

2014年2月28日，黑莓发布了QNX 6.6。支持的平台现在是预期的x86和ARM CPU，没有提及任何其他平台。尽管这只是一个小版本，但这仍然是一个重大变化。Photon支持被移除，取而代之的是屏幕图形子系统。屏幕作为一项较低级别的服务运行，其优势在于支持离屏渲染和各种图像源的合成。由于QNX软件越来越多地使用Qt、HTML5或OpenGL，而不是Photon自带的工具包，因此这在逻辑上是合理的。

QNX 7 版本于 2017 年 1 月 4 日发布，适用于 ARM v7、ARM v8、x86 和 AMD64。此版本包含重写的 PCI 服务器（API 从 libc 移至 libpci）、重写的虚拟内存管理器、减少同步对象数量并增加限制，以及将文件系统加密移至 QNX 软件中心提供的加密文件系统包中。

到 2023 年 6 月，QNX 已应用于全球超过 2.55 亿辆汽车，这也解释了为什么黑莓博客中有一个相当大的汽车版块：

_汽车向 SDV 和“联网汽车”的演变需要一个能够快速、安全、可靠的操作系统，同时释放创新的力量。_

_全球领先的汽车技术研究和咨询公司 SBD Automotive 北美总监 Alex Oyler 表示：“预计到 2032 年，全球上路行驶的汽车将超过 3 亿辆，能够进行无线软件更新，汽车制造商迫切需要更好的工具来帮助他们在软件定义汽车中开发引人注目的技术功能。”_

_“汽车制造商和供应商都依赖经过验证的软件和高度集成的开发工具，来帮助他们更高效地为车队构建和维护差异化的软件，”Oyler补充道。“像下一代QNX OS这样安全设计的操作系统，能够与高性能片上系统上的其他软件组件无缝集成，是安全、可靠、无缝驾驶体验的基础。”_

_此外，对新款 QNX SDP 8.0 的早期评测让汽车行业领导者得以一窥其未来的可能性。_

_NVIDIA 汽车业务副总裁兼总经理 Ali Kani 表示：“我们的 DRIVE Thor 集中式计算机与全新 QNX 操作系统的结合，将为 OEM 打造提供最高安全保障的下一代汽车系统奠定坚实的基础。这标志着我们与 BlackBerry QNX 近 20 年合作的又一个重要里程碑，双方携手迈向汽车行业的前沿。”_

QNX 8.0 于 2023 年 12 月正式发布，并于 2024 年 1 月正式发布。8.0 版本很快停产，由 8.0.1 版本取代。8.0.3 版本于 2024 年 3 月 21 日发布。最新版本适用于包括 Raspberry Pi 在内的多种 Aarch64 平台，也支持 AMD64。QNX 8 支持多达 64 个内核的 SoC，并具有近乎线性的性能扩展。网络堆栈现在基于 FreeBSD 13.2，Wi-Fi 6 支持 WPA3 和 TLS 1.3，Screen 可以完全无头运行，现在支持 Vulkan 1.3 和 OpenCL 3，Screen 现在支持 Wayland 1.21。现在鼓励开发人员使用 LLVM 和 libc++ 16，尽管 GCC 仍然支持 libstdc++ 12.2。 Python 3.11、valgrind、libasan（地址清理器）、libubsan（未定义行为检测）和 libunwind 均可使用。对于 UNIX 用户来说，Toybox 已经取代了许多常见的 GNU 实用程序。

如果您对 Raspberry Pi 移植感兴趣，可以通过QNX Everywhere免费将其用于非商业用途。该镜像需要配备至少 2GB RAM 和 8GB 或更大容量 MicroSD 卡的 Raspberry Pi 4。

2025年1月2日，BlackBerry IoT 宣布更名为 QNX。这一决定主要是为了回应那些认可并渴望 QNX 品牌的客户。QNX 首席执行官 John Giamatteo 表示：

> _重新推出 QNX 品牌是 BlackBerry 更广泛战略的重要一步，旨在提升我们在汽车和嵌入式行业的知名度并巩固其领导地位，从而更好地定位我们，实现持续增长和成功。QNX 所秉持的价值观一直是我们客户的基石，此次品牌重新发布不仅致敬了 QNX 的辉煌历史，也为该部门全力以赴，通过精准工程设计的性能推动更智能、更安全、更快速的创新奠定了基础。_

QNX 是一款令人着迷的操作系统。它从一开始就设计得极其精良，虽然历经重写，但使其屹立 45 年的核心理念至今依然屹立不倒。虽然我对 Photon 的弃用感到惋惜，但其背后的原因却并非空穴来风。大多数使用 QNX 的供应商要么不需要 GUI，要么自行开发。例如，波士顿动力公司虽然在其机器人中使用 QNX，但他们实际上并不需要 Photon，SpaceX 的猎鹰火箭也同样如此。虽然汽车确实有显示屏，但大多数汽车制造商都希望其屏幕界面拥有独特的外观和体验。当然，仅仅列举机器人、火箭和汽车等用例就足以说明 QNX 卓越的可靠性和多功能性。更好的操作系统并非不可能，而 QNX 正是证明。

abortretry.fail