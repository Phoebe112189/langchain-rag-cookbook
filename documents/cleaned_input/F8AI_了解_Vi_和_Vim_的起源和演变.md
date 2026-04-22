---
eid: 9623a22c0b2c
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeAnYqdDnX2A7WeiaQibSfR97OKdw41aCGT7gDmmFVGOM6TE4wcBlRGDsvw/0?wx_fmt=jpeg)

了解 Vi 和 Vim 的起源和演变
==================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

_Vi 和 Vim_的历史与开源软件本身的历史息息相关。本文将回顾 UNIX 文本编辑器的起源。让我们回顾一下塑造其发展的重要参与者和历史事件。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeA0RWn0IvNRE1tjDwqyEQf9HPmE6WCZV8UtvzMibDRAm4YCcMCReBcVCA/640?wx_fmt=png&from=appmsg)

上周我去了伦敦东区，拜访了我妻子的母校——玛丽女王大学。当我停下来喝杯咖啡时，收到一条消息，说Vim 的创始人Bram Moolenaar去世了。

说实话，家里新添了一位成员，让我忙得不可开交，而且学校还录制了一门关于MIPS汇编程序的新课程，我很难及时了解最新消息。所以，我承认，我收到布拉姆去世的消息晚了将近一周。

我并不认识 Bram，也远非 Vim_鉴赏家，_但参观玛丽女王大学这一事实迫使我停下来思考这个地方与 Vim 悠久而充满活力的历史有何关联。

玛丽女王大学在 Vim 编辑器的发展史上扮演着重要的角色。1973 年，英国第一台 UNIX 系统正是在这里安装的，乔治·库卢里斯 (George Coulouris)教授也正是在这里开发了一款名为em的编辑_器_。em 的诞生最终引发了_vi_以及之后众多_vi 克隆版本_的开发。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeAyO8utTXrsHBsNvTNMGcKEKNWfn8cia708lUArib0Szic79pP0RLDibPPvw/640?wx_fmt=png&from=appmsg)

伦敦玛丽女王大学，乔治·库卢里斯于 1976 年在此任教。

### Ed

UNIX Shell 极其依赖文本。可执行文件通过文本调用，参数通过文本传递，数据流通过文本在系统中上下流动，操作系统 Shell 中的几乎所有操作都通过文本标记完成。难怪 UNIX 用户对文本编辑器如此热衷。

我们应该从ed开始，这是 Ken Thompson 创建的命令行编辑器，旨在与电传打字机而不是显示终端配合使用。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeAdeVt68lT3un7XphV1e5RibB1qiapACPq77dpyFibtHXRbGBUCxhhF5ppQ/640?wx_fmt=png&from=appmsg)

电传打字机型号 15 电传打字机。

Ed 就是我们所说的_行编辑器。_对于电传打字机来说，一次编辑一行非常合理_，_但随着视频显示器的普及，大多数用户发现使用_ed 非常麻烦。_其中包括玛丽女王号的乔治·库卢里斯 (George Coulouris)，他认为_ed 的_命令晦涩难懂，不适合_“普通人”。_

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeAOqHSgUJLhL0NxFw4MyQlj5yLXStZ8Ldq0vfzblk3KiaV7S4H2LUDpeg/640?wx_fmt=png&from=appmsg)

Ed（行）编辑。

Ken Thompson 的_编辑_受到了另一款名为QED（快速编辑器）的编辑器的启发。QED 也是一款面向行的电传打字机编辑器，专为SDS 940 控制台开发。Ken Thompson 使用BCPL重写了 QED，使其能够在MULTICS（UNIX 的前身）上运行。

**有趣的是**：Ed 成为了 UNIX 事实上的行模式编辑器，并且至今仍是POSIX标准的一部分。毕竟，_“Ed 就是标准文本编辑器”_。

### Em

在经历了一系列使用_ed 的挫折之后，_1976 年 2 月，在担任玛丽女王学院讲师期间，Coulouris 决定以 Ken Thompson 的原始源代码为起点，对_ed进行增强。编辑器_em（Ed for Mortals）就这样诞生了。

Coulouris 的_em_被设计为与显示终端兼容。它是一个一次输入一行的可视化编辑器，也是 UNIX 上第一个大量使用_“原始终端输入模式”的程序之一，_在该模式下，所有按键操作都由正在运行的程序（而不是终端设备驱动程序）处理。

但乔治·库卢里斯并非唯一对_编辑感到失望的人。_在大西洋彼岸，更多人也对与肯·汤普森的行编辑合作感到沮丧。

### Vi

1976年，汤普森访问加州大学伯克利分校时，带来了一个损坏的Unix Pascal编译器，需要修复。加州大学伯克利分校的学生比尔·乔伊（Bill Joy）负责修复汤普森的Pascal系统。日子一天天过去，乔伊发现这_阻碍_了他的进度。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeAOHN27aD4f2Q8pqG6AC4oPVEUQpSurszNOhibb5URRUDtNKS2naEAqJQ/640?wx_fmt=png&from=appmsg)

加州大学伯克利分校，比尔乔伊开发_vi_时还是该校的研究生。

1976年夏天，乔治·库卢里斯（George Coulouris）访问加州大学伯克利分校时，带了一盘包含_em的_DECtape磁带，并向学校里的很多人展示。一些人认为这种新型文本编辑器非常耗资源，而包括比尔·乔伊（Bill Joy）在内的其他人则对库卢里斯的程序印象深刻。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeAnViaze6HIRibtIZ3ahpDFw3sawO6jZCnh4WCZzccqicJpYtGc5yaQZQOA/640?wx_fmt=png&from=appmsg)

Bill Joy 是加州大学伯克利分校的研究生，他编写了vi文本编辑器。

受到 Coulouris 的_em_的启发，并对 Ken Thompson 的ed 进行了改进_，_Bill Joy 和 Chuck Haley（两人均为加州大学伯克利分校的研究生）创建了一个名为_en 的新编辑器。_不久之后，他们“扩展”了_en_编辑器，创建了ex。1977 年 10 月，Bill Joy 为 ex 添加了全屏可视化模式_，_也就是后来的vi。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeAI5iaMJVwoODCNS2tyibqtz3xRdxicWnW8uCJgGm3eibHR3ww4lNQze2lIw/640?wx_fmt=png&from=appmsg)

_vi_编辑 器能够以全屏模式呈现和编辑文本。

vi和_ex_共享代码。你可以将_vi_理解为启动_ex 时添加一个额外的参数__，_从而启用在计算机显示终端上渲染和编辑文本的功能。实际上，_vi_基本上就是_ex 的可视化模式_。

“vi” 这个名字来源于缩写的 ex 命令（vi），用于从编辑器内部进入可视模式。后来，正如我们大多数人可能知道的那样，_vi_成为了我们从 UNIX shell 调用的实际可执行文件名称。

Joy 还提到，_vi_的许多特性都受到了一款名为Bravo的编辑器的启发。Bravo 是施乐 PARC 为施乐 Alto开发的一款双模式文本编辑器。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeA23ScicshVMIW5Tv21Vg84dKZeDbPZkW5RAdSp6LIAnd9ptX9VImTCOA/640?wx_fmt=png&from=appmsg)

Bravo 是一个所见即所得的文档编辑器，使用 Xerox Alto 的位图显示，具有多字体功能。

值得一提的是，Bill Joy 使用ADM-3A终端开发了_vi。_在 ADM-3A 中，**Esc**键位于键盘最左侧，与大多数现代键盘中**Tab键的位置类似。**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeAF46AJtNwGgu3ic1jHYoucDUwPR2xlEIenAUzlI8bSA3SvW8IrnCAtUw/640?wx_fmt=png&from=appmsg)

我们今天仍在使用的许多_vi_快捷键和导航键都是基于 ADM-3A 键盘布局。

除了 ADM-3A 对 vi 快捷键的影响之外，我们还必须注意到 Bill Joy 正在开发连接到极慢的 300 波特调制解调器的编辑器。

Bill Joy 在一次采访中谈到了他编写_ex_和_vi_的过程：

> 这花了很长时间。这真的很难做到，因为你必须记住，我当时试图让它能在 300 波特的调制解调器上使用。这也是你看到所有这些奇怪命令的原因。通过调制解调器使用屏幕编辑器勉强能用。速度勉强够快。1200 波特的调制解调器是一种升级。1200 波特现在相当慢。9600 波特比你读的速度还快。1200 波特则慢得多。所以，编辑器进行了优化，这样即使绘制速度比你想象的要慢，你仍然可以编辑并感觉高效。现在计算机的速度比你想象的要快得多，没有人再理解这一点了。

_Joy 还比较了vi_和_Emacs_的发展：

> “当时开发 Emacs 的人坐在麻省理工学院的实验室里，用当时的标准来说，基本上就是通过光纤通道连接到主机。他们当时在一台 PDP-10 上工作，相比之下，这台机器体积巨大，屏幕速度也快得惊人。所以他们可以输入一些奇怪的命令，让屏幕闪闪发光等等。而与此同时，我却坐在伯克利的家中，住在类似二战时期剩余房屋的房子里，手里拿着调制解调器和一个勉强能把光标从底线上拉下来的终端……那样的世界如今已经消失了。”

比尔·乔伊 (Bill Joy) 还负责在 1978 年在伯克利开发第一个BSDUNIX 版本，其中包括编辑器_ex。_这使得他的编辑器在加州大学伯克利分校之外也广受欢迎。

大多数用户将所有时间都花在_ex 的可视模式上，_因此 Bill Joy 决定创建一个名为“**vi**”的硬链接，并将其添加到 1979 年 5 月的 BSD 第二个发行版中。

_Joy 还声称， vi 的_流行主要源于它易于获取且与 BSD 捆绑在一起，而其他编辑器（如 Emacs）则需要花费数百美元。

### Vi 克隆

许多克隆编辑器都是基于_vi 开发的。_其理念要么是通过添加功能来改进原始编辑器，要么将_vi 的使用体验_移植到其他平台（Atari ST、Amiga、MS-DOS、OS/2 等）。Bram Moolenaar 的Vim就是其中一个移植版本。

##### Stevie

Stevie（VI 爱好者的 ST 编辑器）是为Atari ST开发的_vi 克隆版_。

蒂姆·汤普森 (Tim Thompson) 编写了 Stevie 的原始版本，并于 1987 年 6 月将其源代码作为免费软件发布到comp.sys.atari.st新闻组。Stevie 后来也被移植到 UNIX、OS/2 和 Amiga。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeAoNgUxQ2wY6HK3hvEQqB7RicsZHbCiavEeJo0icmdu2TM9w2Uxibu4Uk3zg/640?wx_fmt=png&from=appmsg)

在 Atari ST 上运行的Stevie文本编辑 器。

一个非常重要的细节是，Stevie 是从零开始编写的，没有使用任何_vi 的_源代码。vi_的_代码基于_ed 的源代码_，而 ed 的源代码是由 AT&T 开发的。理论上，这意味着只有持有 AT&T 源代码许可证的人才能使用_vi 。这也是为什么许多__vi 的克隆版本_会选择使用 Stevie 的源代码而不是_vi 的源代码。_

##### 猫王 Elvis

Elvis是一款在我心中占据特殊位置的编辑器，因为它是我在工作中使用的第一个_vi 克隆_版本。我以前住在巴西南部，刚刚找到第一份程序员的工作。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeAl8FiacfU6kyXp4tyUZA7GDjEH7nicJ53gRnHqXlhWxd9VJo8gFiazBjlA/640?wx_fmt=png&from=appmsg)

Elvis 是我第一次接触到完整的_vi“做事方式”_。早在 90 年代，我们就用 Elvis 编辑过MUMPS和ZIM 的源代码，以便在HP-UX和Solaris服务器上运行。我的第一项工作是将旧的 MUMPS 数据库迁移到名为 ZIM（现已停用）的第四代编程语言上。

我们许多客户的服务器都位于偏远的农村地区，这意味着网络连接速度极慢，甚至根本没有网络连接。如果您曾经在服务器上连接并编辑文本，而输入的所有内容都需要花费数秒才能显示在屏幕上，那么您很快就会明白 Bill Joy 所说的_vi_命令看起来很奇怪，而且经常通过单字母指令调用。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeAFrxQKEk2TUQK518phD9vuMamMpycjrxw0dvyBa8vPaSxyVRqAOQZbQ/640?wx_fmt=png&from=appmsg)

Elvis是首批提供 GUI 和语法高亮支持的_vi 克隆版本之一。_

_Elvis 的创造者 Steve Kirkendall 在Stevie_撞到他之后，开始考虑编写自己的编辑器，这导致他浪费了数小时的工作时间并损害了他对编辑器的信心。

_Stevie将编辑缓冲区存储在 RAM 中，而 Kirkendall 认为这在_MINIX操作系统上不切实际。Kirkendall 编写自己的_vi 克隆版本_的主要动机之一是，他的新编辑器将编辑缓冲区存储在文件中，而不是 RAM 中。因此，即使他的编辑器崩溃了，仍然可以从该外部文件中检索已编辑的文本。

**有趣的是**：当被问及为什么选择“Elvis”这个名字时，Kirkendall 提到，他选择这个名字的部分原因至少是想看看有多少人会问他为什么选择这个名字！除此之外，_vi 的克隆版本_通常会在名称中包含字母“vi”。

Elvis 开创了许多被后来的克隆版本所采纳的理念。它因其简洁性和丰富的功能而备受赞誉，此外，它还是第一个提供语法高亮功能并将语法高亮功能推广到多种文件类型的克隆版本。

MINIX 的创建者Andrew Tanenbaum曾向社区征求意见，在_Stevie_和_Elvis_之间选择一个作为其操作系统的主要文本编辑器。Elvis最终被选中，并且它至今仍是_MINIX_的默认文本编辑器。

### Vim

我们终于要说到Vim了！Vim 可以说是有史以来最受欢迎的_vi 克隆版本。它不断发展演变，最终成为一个庞大的程序，拥有一个充满活力且持续壮大的社区。称 Vim 为__vi 克隆版本_似乎有些不妥，但从历史上看，Vim 确实如此。

_受到Stevie_之前为Commodore Amiga移植的启发，Bram Moolenaar 于 1988 年开始为 Amiga 开发 Vim。

是的，你没看错……Vim 最初是为 Commodore Amiga 开发的！我一直很惊讶，很多程序员，包括那些每天都用 Vim 的程序员，都不知道这一点。

Vim 的第一个公开版本（v1.14）于 1991 年发布。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeA0E5uFiafEs4Igxib3lfhntYr9VrTWeGKlARKBmPUYmQZzB0kc4P2zecw/640?wx_fmt=png&from=appmsg)

Vimv1.14 在 Commodore Amiga 的工作台上运行。

如上图所示，“Vim”是“Vi IMitation”的缩写。1993 年，Vim 更名为“Vi iMproved”。

**有趣的是：**Fred Fish 的 591 号磁盘中包含了 Amiga 版 Vim 的公开版本。Fred Fish 是一位计算机程序员，因其在 GNU 的GDB方面的工作以及为 Amiga 发布了一系列免费软件磁盘而闻名。Fish磁盘系列从 1986 年一直持续到 1994 年。Fish 会将他的磁盘分发到世界各地，然后再在电脑商店和 Amiga 爱好者俱乐部中销售。

Vim 基于_Stevie 的_源代码，而非使用原始的_vi_代码，这意味着该程序无需 AT&T 源代码许可证即可发布。Vim 采用Vim 许可证发布，该许可证包含一些慈善软件条款，鼓励用户考虑向乌干达儿童捐款。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeAmYCT5JdSWbavSwdNH00hibiak1hVelqbEXO3ibkibH5fqialJibZolkugpZA/640?wx_fmt=png&from=appmsg)

Vim启动屏幕。

穆勒纳尔是乌干达基巴莱一家非政府组织的倡导者，该组织由他创立，旨在帮助父母死于艾滋病的儿童。1994年，他志愿担任基巴莱儿童中心的水和卫生工程师，并在随后的25年里多次往返于该中心。

Vim 的界面与_vi_类似，并非基于菜单或图标，而是基于文本界面的命令。Vim 也提供 GUI 模式，允许用户使用菜单和工具栏，但最流行的 Vim 模式仍然是UNIX 命令行下的_文本用户界面。_

Vim 具有_vi 兼容模式，_但当不使用该模式时，Vim 比 vi 具有许多增强功能。例如，Unicode 支持、扩展正则表达式、自动补全、语法高亮以及许多其他类似 IDE 的小功能。

##### Vim 今日

与其他_vi 克隆版本不同，_Vim 仍在积极开发中，并拥有庞大的用户和开发者社区。每年都有新功能被开发和添加到文本编辑器中，使其功能更加强大。

毋庸置疑，除了原生功能外，Vim 还可以扩展，包含众多（很多！）第三方插件。结合强大的自定义脚本语言VimScript，Vim 可以转变为一款高效的编程工具。

我决定不在本文中提及任何 Vim 插件，也不打算列出不同的 Vim 配置，因为这不是这篇博文的初衷。如果你看过我的任何讲座，就会发现我**确实**使用 Vim，但我的编辑器配置极其简单，说实话，可能不太令人满意。除了一些小的修饰外，我添加的唯一插件是一个名为YouCompleteMe 的插件。但是，正如我提到的，如果你只是想提升你的 Vim 的品质，我相信网上有更好的资源。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeA9ibXRM2WSDgmaEvX2K4yNYN1NXib2lytl1aPkLp4X02ib7neLlcdWxZwQ/640?wx_fmt=png&from=appmsg)

Vim 可以通过插件进行扩展，几乎可以将您的编辑器转变为类似 IDE 的程序。

Vim 开发早期的一些重要里程碑：

*   **1988 年**：（Vim 1.0）在 Amiga 上开发 Vi IMitation
*   **1991**: （Vim 1.14）首次公开发布于 Fred Fish 磁盘 #591
*   **1993**: (Vim 1.22) 移植到 UNIX 并更名为 Vi 改进
*   **1994**：（Vim 3.0）多个窗口
*   **1996 年**：（Vim 4.0）图形用户界面
*   **1998**：（Vim 5.0）语法高亮
*   **2001**：（Vim 6.0）折叠和多语言
*   **2006**：（Vim 7.0）即时拼写检查器和制表符支持

Vim 现在已经 30 多年了！下面的图表展示了 Vim 在过去 20 年里的一些里程碑和改进。该可视化图表由@mpereira创建，概述了 Vim 的开发历史，这些历史是从2004 年创建的git 仓库中看到的。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxzCJNBDUYbnP2qpLk6ibeAJEk7ic4DjKFNV7Lf7xS3ZZAqvx4b74uLNcRmDvuVqQOUpdX0UgcedvQ/640?wx_fmt=png&from=appmsg)

从 git 存储库中可以看到Vim过去20 年的发展。

Brem Moolenaar 的文本编辑器在软件开发人员中享有盛誉；它在调查中多次被评为最广泛使用的文本编辑器或 IDE 之一，并且它仍然是许多现代 Linux 发行版中的默认文本编辑器。

Moolenaar 一直持续更新 Vim，直到去世前几周。我们今天所知的计算技术在很大程度上是由 Bram 这样的个人创造的，很少有开源工具能像 Vim 一样具有传奇色彩和影响力。

回顾和思考这些编辑的历史令人感到谦卑，因为他们在计算机科学的历史中发挥了直接的作用。

身处玛丽女王大学的教学楼，见证了近50年前那些事件的发生，用 Vim 写下这篇文章，简直是超现实的体验！凝视着闪烁的 Vim 光标，我心中涌起一股温暖的情感，如同凝视大海或百年古树般感受。它引领我们反思过去的岁月，以及塑造我们现代生活的那些事件。

  
  
  
  

_还有... Emacs 太烂了！_😅

  

  

Gustavo Pezzi

修改于