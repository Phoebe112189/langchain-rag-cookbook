---
eid: 5e3db00893f3
is_stale: false
matched_chains:
- packaging:ASE
- pcb:CCL
- asic:定制芯片
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfRr5PcJ9Uia6a3oS7QvQ6EDu48X24qFIcclFS8IlIQlibHK71lNVTkpV5w/0?wx_fmt=jpeg)

ARM 的历史（第一部分）：打造第一款芯片
=====================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfRckQNy1PPqgCewxgDMECdWE1RggLjicxNWLkv3KjBZNLe4UCN4X04tuA/640?wx_fmt=jpeg&from=appmsg)

1983年，Acorn Computers 正处于巅峰时期。不幸的是，麻烦也随之而来。

这家英国小公司因赢得英国广播公司（BBC）的合同而闻名，为一档全国性电视节目生产电脑。其BBC Micro电脑的销量一路飙升，有望突破120万台。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfRv1ibG7NLaONCV4zCNAwqlFHx3liawlmjCyxicluJbL4fraRib1rxsPzdyw/640?wx_fmt=jpeg&from=appmsg)

BBC Micro 杂志广告。标语是“未来之形”。

  

但个人电脑的世界正在发生变化。家长们用来辅导孩子做作业的廉价8位微机市场已经趋于饱和。而来自大洋彼岸的新款电脑，比如IBM PC和即将上市的苹果Macintosh，则承诺提供更强大的性能和更易用性。Acorn需要找到一种竞争方式，但它没有足够的资金用于研发。

一个想法的种子
-------

  

---

BBC Micro 的设计者之一索菲·威尔逊 (Sophie Wilson) 已经预见到了这个问题。她添加了一个名为“Tube”的插槽，可以连接到更强大的中央处理器 (CPU)。插槽中的 CPU 可以接管计算机，让原来的 6502 芯片腾出空间来执行其他任务。

但她应该选择哪种处理器呢？威尔逊和联合设计师史蒂夫·弗伯考虑了各种 16 位处理器，例如英特尔的 80286、美国国家半导体的 32016 和摩托罗拉的 68000。但没有一款处理器完全令人满意。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfRNNBvZsdXP7TU58Hz8UxsQOG7nricWReQ6k9n0V58ENVRemP51nvfTvQ/640?wx_fmt=jpeg&from=appmsg)

286、32016 和 68000 CPU 的大致比例。来源：维基百科

  

在后来 接受计算机历史博物馆采访时，威尔逊解释说：“我们可以看到所有这些处理器的功能和不足之处。它们的第一点不足是没有充分利用内存系统。第二点不足是速度不够快，使用起来也不太方便。我们习惯用机器码来编写 6502 处理器，我们更希望能够达到这样的水平：即使使用更高级的语言编写，也能达到同样的结果。”

但还有什么其他选择呢？对于小小的Acorn来说，从零开始制造自己的CPU真的可行吗？为了找到答案，威尔逊和弗伯参观了美国国家半导体公司位于以色列的工厂。他们看到了数百名工程师和大量昂贵的设备。这证实了他们的怀疑：这项任务可能超出了他们的能力范围。

然后，他们参观了位于亚利桑那州梅萨的西部设计中心。这家公司正在生产备受喜爱的 6502，并设计一款 16 位的继任产品——65C618。威尔逊和弗伯发现，那里只不过是一栋“郊区平房”，里面只有几名工程师和一些学生，正在用老式 Apple II 电脑和一些胶带画图表。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfRkz8VfzZRlQmQKicXoM6WYWFCibtKiaFlyfSqwIiaGPKUVxl3OP2fTXGmcA/640?wx_fmt=png&from=appmsg)

谷歌显示，2022 年的西部设计中心。它甚至可能是同一座平房！

  

突然之间，制造自己的 CPU 似乎成为了可能。Wilson 和 Furber 的小团队之前也开发过定制芯片，比如 BBC Micro 的图形芯片和输入/输出芯片。但这些设计比 CPU 更简单，组件也更少。

尽管面临挑战，Acorn 的高层管理人员仍然支持他们的努力。事实上，他们所做的远不止于此。Acorn 联合创始人、物理学博士赫尔曼·豪瑟 (Hermann Hauser) 向团队提供了IBM 研究论文的副本，其中介绍了一种新型、更强大的 CPU。它被称为 RISC，即“精简指令集计算”。

采用 RISC
-------

  

---

这到底是什么意思？为了回答这个问题，我们先来快速了解一下 CPU 的工作原理。首先从晶体管说起，晶体管是一种微型三明治状器件，由硅和不同化学物质混合而成。晶体管有三个连接器。当栅极输入端施加电压时，电流会从源极输入端自由流向漏极输出端。当栅极没有电压时，电流就会停止流动。因此，晶体管就像一个可控开关。

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfRgr4fLD1VwLKqQPibCiaHFozReDsK6fCctN6NV0xryYAlrIAWSKxKZqxg/640?wx_fmt=gif&from=appmsg)

简化的晶体管动画。图片来源：Jeremy Reimer

  

你可以将晶体管组合起来形成逻辑门。例如，两个串联的开关构成一个“与”门，两个并联的开关构成一个“或”门。这些门使计算机能够通过比较数字来做出选择。

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfRrwjCH5j2q4LiaPESy0fWDewnibuEXQYpgXXaojEK7RH5xjXhEiamtNQicw/640?wx_fmt=gif&from=appmsg)

使用晶体管的简化与门和或门。图片来源：Jeremey Reimer

  

但是如何表示数字呢？计算机使用二进制（Base 2），即将一个较小的正电压表示为 1，将零电压表示为 0。这些 1 和 0 被称为位 (bit)。由于二进制运算非常简单，因此很容易制作二进制加法器，它可以将 0 或 1 与 0 或 1 相加，并存储和以及可选的进位。大于 1 的数字可以通过添加更多同时工作的加法器来表示。同时可访问的二进制数字的数量是衡量芯片“位数”的一个指标。像 6502 这样的 8 位 CPU 以 8 位为单位处理数字。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfRKaTOAicLK0XyzvUNTU7n7mcum7Av6wQ59a9FyLOLPX4AW7FDvtB32bQ/640?wx_fmt=png&from=appmsg)

由与门和或门组成的全加器电路。点击此处查看 Charles Petzold 的交互式版本。图片来源：Jeremy Reimer

  

算术和逻辑运算是 CPU 的重要组成部分。但人类需要一种方法来告诉它该做什么。因此，每个 CPU 都有一个指令集，它列出了 CPU 执行数据移入和移出内存、进行数学计算、比较数字以及跳转到程序不同部分的所有方式。

RISC 的理念是大幅减少指令数量，从而简化 CPU 的内部设计。究竟有多大程度上呢？英特尔 80286 是一款 16 位芯片，总共有 357 条独特指令。而 Sophie Wilson 创建的全新 RISC 指令集只有 45 条。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfRMq9hVmVgMEnVq7SwkZOYZZEw6x46q3tjmy6SysibwWZnCzesB59WsFA/640?wx_fmt=png&from=appmsg)

Intel 80286 与 ARM V1 指令集的比较。每种指令变体都有单独的数字代码。（电子表格由作者编制。）

  

为了实现这种简化，Wilson 采用了“加载和存储”架构。传统（复杂）CPU 的指令有所不同，例如将两个内部“寄存器”（芯片内部的小块内存）中的数字相加，将外部存储器中两个地址的数字相加，或者将两者组合在一起。相比之下，RISC 芯片指令只能作用于寄存器。之后，需要使用单独的指令将答案从寄存器移动到外部存储器。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfR5KYuP4XibKdFuzHL35UicxvlxONZAiclhuPzyH4EFia5vKWtsRdUOheULA/640?wx_fmt=png&from=appmsg)

通用CISC CPU与通用RISC CPU的汇编语言比较。RISC处理器必须先将内存值加载到寄存器中，然后才能对其进行操作。

  

这意味着 RISC CPU 的程序通常需要更多指令才能产生相同的结果。那么它们如何才能更快呢？一个答案是，更简单的设计可以在更高的时钟速度下运行。但另一个原因是，芯片执行更复杂的指令需要更长的时间。通过保持指令简单，可以让每条指令在一个时钟周期内执行。这使得流水线技术更容易使用。

通常，CPU 必须分阶段处理指令。它需要从内存中获取指令，解码指令，然后执行指令。Acorn 设计的 RISC CPU 拥有三级流水线。当芯片的一部分执行当前指令时，另一部分则获取下一条指令，依此类推。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfRSFGYtUXR7hmz0UCIovRGlicygCocDNTBFicfEzH9n6eypYuKB9q6eDgQ/640?wx_fmt=png&from=appmsg)

ARM V1 流水线。每个阶段的完成时间相同。图片来源：WikiChip.org

  

RISC 设计的一个缺点是，由于程序需要更多指令，它们会占用更多内存空间。早在 20 世纪 70 年代末，第一代 CPU 设计之初，1MB 内存的成本约为 5,000 美元。因此，任何能够减少程序内存占用的方法（而复杂的指令集有助于实现这一点）都弥足珍贵。正因如此，像英特尔 8080、8088 和 80286 这样的芯片才拥有如此多的指令。

但内存价格正在迅速下降。到 1994 年，1MB 的价格已低于 6 美元。因此，RISC CPU 所需的额外内存在未来将不再是问题。

为了进一步确保新款 Acorn CPU 的未来发展，团队决定跳过 16 位，直接采用 32 位设计。这实际上简化了芯片内部结构，因为无需频繁拆分大数字，而且可以直接访问所有内存地址。（事实上，第一款芯片只暴露了 32 条地址线中的 26 根引脚，因为 2 的 26 次方，即 64MB，在当时是一个相当夸张的内存容量。）

团队现在只需要为新 CPU 起个名字。他们考虑了各种方案，最终将其命名为 Acorn RISC Machine，简称 ARM。

靠手臂和祈祷
------

  

---

第一款 ARM 芯片的开发耗时 18 个月。为了节省成本，团队在将设计投入芯片生产之前花费了大量时间进行测试。Furber 在 BBC Micro 上用解释型 BASIC 语言编写了一个 ARM CPU 的模拟器。当然，这非常慢，但它有助于验证这一概念，并确认 Wilson 的指令集能够按设计运行。

据威尔逊称，开发过程雄心勃勃但简单明了。

“我们觉得自己疯了，”她说，“我们觉得自己做不到。但我们不断发现，根本没有停下来的地方。这只是一个继续工作的问题。”

Furber 负责芯片本身的大部分布局和设计，而 Wilson 则专注于指令集。但事实上，这两项工作紧密相连。为每条指令选择代码编号并非随意之举。每个编号的选择都经过精心考量，以便在将其转换为二进制数字时，指令总线上相应的线路能够激活正确的解码和路由电路。

测试流程日趋成熟，Wilson 带领团队编写了更先进的模拟器。“有了纯指令模拟器，我们可以在 6502 秒的处理器上以每秒数十万条 ARM 指令的速度运行程序，”她解释道。“我们可以编写大量软件，将 BBC BASIC 移植到 ARM 以及其他所有东西，包括第二个处理器和操作系统。这让我们信心倍增。即使我们解释的是 ARM 机器码，其中一些程序的运行效果也比我们见过的任何东西都要好。ARM 机器码本身性能非常高，以至于在同一平台上，解释后的 ARM 机器码的结果通常比编译后的代码更好。”

这些惊人的成果激励着这个小团队完成了这项工作。首款 ARM CPU 的设计被送往美国半导体制造公司 VLSI Technology Inc. 进行生产。1985 年 4 月 26 日，芯片的首个版本返回 Acorn 公司。威尔逊将它插入 BBC Micro 的 Tube 插槽，加载了移植到 ARM 版本的 BBC BASIC，并用特殊的 PRINT 命令进行了测试。芯片回复道：“ Hello World, I am ARM ”，团队打开了一瓶香槟庆祝。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfRUTIr3OxnonmSeuHAVjZng7BwCnE1teTYJngF48424r8SwSlsDqPibicQ/640?wx_fmt=jpeg&from=appmsg)

最早的 ARM 芯片之一。图片来源：英国计算机历史中心

  

让我们回顾一下，反思一下这是多么令人惊叹的成就。整个 ARM 设计团队由 Sophie Wilson、Steve Furber、几位芯片设计师以及一个编写测试和验证软件的四人小组组成。这款基于先进 RISC 设计的全新 32 位 CPU 由不到 10 人开发，并且首次运行正常。相比之下，美国国家半导体公司已经开发了 32016 的第 10 个版本，但仍在不断发现错误。

Acorn 团队是如何做到这一点的？他们将 ARM 设计得尽可能简洁。V1 芯片只有 27,000 个晶体管（80286 有 134,000 个！），并且采用 3 微米工艺制造——也就是 3,000 纳米，比今天的 CPU 精细约一千倍。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfREOEMw9MCzofibCts982icib7Ey94PEqnbmeHu2kaH52fxjnuRyRuiachmA/640?wx_fmt=jpeg&from=appmsg)

ARM V1 芯片及其框图。来源：WikiChip.org

  

在这种细节层面上，你几乎可以辨认出单个晶体管。例如，查看寄存器文件，并将其与这张关于随机存取存储器工作原理的交互式框图进行比较。你可以看到指令总线从输入引脚传输数据，并将其路由到解码器和寄存器控制器。

尽管首款 ARM CPU 令人印象深刻，但指出它缺少的东西也很重要。它没有板载缓存。它没有乘法或除法电路。它也没有浮点单元，因此非整数运算速度比应有的慢。不过，使用一个简单的桶形移位器有助于处理浮点数。该芯片的运行频率非常适中，只有 6 MHz。

那么这款勇敢的 ARM V1 处理器性能如何呢？基准测试显示，在相同时钟速度下，它的速度大约是英特尔 80286 的 10 倍，相当于运行频率为 17 MHz 的 32 位摩托罗拉 68020。

ARM 芯片的设计也考虑到了极低的功耗。威尔逊解释说，这完全是为了节省成本——团队希望用塑料外壳代替陶瓷外壳来封装芯片，因此他们设定的最大功耗目标为 1 瓦。

但他们当时估算功耗的工具非常原始。为了确保不超过极限并熔化塑料，他们对每个设计细节都非常谨慎。由于设计简单且时钟频率较低，实际功耗最终只有 0.1 瓦。

事实上，团队最初将 ARM 插入的测试板中，有一块连接断开，根本没有连接任何电源。当他们发现故障时，他们大吃一惊，因为 CPU 一直在工作。它只是因为支持芯片漏电而启动的。

威尔逊表示，ARM 芯片的极低功耗完全是“意外”，但它后来变得非常重要。

武装新电脑
-----

  

---

所以Acorn拥有这项令人惊叹的技术，领先竞争对手好几年。想必很快就会获得财务上的成功，对吧？嗯，如果你了解计算机历史，你大概就能猜到答案了。

到1985年，BBC Micro的销量开始萎缩，一方面受到廉价的Sinclair Spectrums电脑的挤压，另一方面又受到IBM PC仿制电脑的冲击。Acorn将其公司的控股权出售给了Olivetti，此前该公司曾与Olivetti合作为BBC Micro生产打印机。一般来说，如果你把自己的电脑公司卖给一家打字机公司，那可不是什么好兆头。

Acorn 向研究人员和爱好者出售了搭载 ARM 芯片的开发板，但仅限于现有的 BBC Micro 用户。该公司需要的是一台全新的计算机，才能真正展示这款新 CPU 的强大功能。

在实现这一目标之前，Acorn 需要对原有的 ARM 架构进行一些升级。ARM V2 于 1986 年问世，增加了对协处理器（例如浮点协处理器，这在当时是计算机的流行附加组件）和内置硬件乘法电路的支持。它采用 2 微米工艺制造，这意味着 Acorn 可以在不消耗更多功耗的情况下将时钟频率提升至 8 MHz。

但仅靠CPU不足以构建一台完整的计算机。因此，该团队构建了图形控制器芯片、输入/输出控制器和内存控制器。到1987年，包括ARM V2在内的所有四种芯片都已准备就绪，并配备了一台用于安装这些芯片的原型计算机。为了体现其先进的思维能力，该公司将其命名为Acorn Archimedes。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfRtl9x8ibVVYzyHMeNVe57XxUY6lz3hmmXEg6b9EQtnqfj0QbRtmdv39Q/640?wx_fmt=jpeg&from=appmsg)

Acorn Archimedes 的首批模型之一。来源：维基百科

  

当时正值 1987 年，个人电脑的功能远不止输入 BASIC 指令那么简单。用户要求拥有像 Amiga、Atari ST 和 Macintosh 那样精美的图形用户界面。

Acorn 在加州帕洛阿尔托（施乐帕克研究中心所在地）成立了一个远程软件开发团队，为阿基米德设计下一代操作系统。该系统名为 ARX，承诺支持抢占式多任务和多用户功能。ARX 速度很慢，但更大的问题是它发布得太晚了。非常晚。

Acorn Archimedes 即将上市，但公司却没有合适的操作系统。情况危急。于是 Acorn 管理层联系了 Acornsoft 团队负责人 Paul Fellows，他曾为 BBC Micro 编写过多种编程语言。他们问他：“你和你的团队能在五个月内为 Archimedes 编写并发布一个操作系统吗？”

费洛斯表示：“我当时真是个傻瓜，竟然说‘是的，我们能做到’。”

五个月的时间对于从零开始开发一个操作系统来说并不算长。这个草草了事的操作系统被称为“亚瑟计划”，可能以英国著名计算机科学家亚瑟·诺曼命名，也可能是“ARm by THURsday!”的缩写。它最初是BBC BASIC语言的扩展。理查德·曼比用BASIC编写了一个名为“亚瑟桌面”的程序，仅仅是为了演示团队开发的窗口管理器的功能。但由于时间紧迫，这个演示程序被刻录到了第一批计算机的只读存储器（ROM）中。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKh6ZfBuds52BnPBBpGFEfRnlYyGtxk5RgyLq5VopkjBYiaGCNtKvAhp3kO7BMW6JYpOow1emN78qQ/640?wx_fmt=png&from=appmsg)

Arthur操作系统截图。图片来源：Guidebook Gallery

  

首批阿基米德电脑于1987年6月上市，其中一些仍然贴着BBC的标志。这些电脑速度确实很快，而且性价比很高——首发价800英镑，当时约合1300美元。相比之下，1987年售价5500美元、计算能力也相当的Macintosh II则更具竞争力。

但 Macintosh 拥有 PageMaker、Microsoft Word 和 Excel，以及大量其他实用软件。阿基米德是一个新的计算机平台，发布时可用的软件并不多。当时的计算机世界正迅速向 IBM PC 兼容机和 Macintosh（以及随后几年的 Amigas）靠拢，其他所有电脑都发现自己被挤出了市场。阿基米德电脑在英国媒体上获得了好评，并积累了一批狂热的粉丝，但在最初的几年里，销量不到 10 万台。

种子生长
----

  

---

Acorn 迅速修复了 Arthur 中的漏洞，并着手开发具有更多现代功能的替代操作系统 RISC OS。RISC OS 于 1989 年发布，随后不久，ARM CPU 的新版本 V3 也随之发布。

V3 芯片采用 1.5 微米工艺制造，ARM2 核心的尺寸缩小至可用芯片空间的约四分之一，从而留出了容纳 4 KB 快速一级缓存的空间。时钟速度也提升至 25 MHz。

虽然这些改进令人印象深刻，但像索菲·威尔逊这样的工程师相信 ARM 芯片还有进一步的发展空间。然而，Acorn 的资源迅速减少，能力有限。为了实现这些梦想，ARM 团队需要寻找外部投资者。

就在这时，另一家以流行水果命名的计算机公司的代表走进了门。

Jeremy Reimer