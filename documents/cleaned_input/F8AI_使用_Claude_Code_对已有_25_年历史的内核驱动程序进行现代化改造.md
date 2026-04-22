---
eid: 0f7bbdd0ad63
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:22'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKADbicBO7NNKxnTBcH5lDubWnaYSHpA8fIwjWaeiauaHeUCF3dpSQiazFwNjSZspxChhlX8r5hGTtRA/0?wx_fmt=jpeg)

使用 Claude Code 对已有 25 年历史的内核驱动程序进行现代化改造
=======================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

简单介绍一下背景：我的爱好之一是帮助人们从旧磁带盒（例如 QIC-80 磁带）中恢复数据。这种磁带在 20 世纪 90 年代曾是个人、小型企业、BBS 运营商等群体中颇受欢迎的备份介质。我对磁带介质情有独钟；即使QIC磁带因其诸多设计缺陷而臭名昭著，但握在手中的触感却让我感到无比愉悦。经过仔细检查和修复，即使过了这么多年，这些磁带上的数据仍然可以完全恢复。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKADbicBO7NNKxnTBcH5lDub6KlpfuKtbicZN0PPXKI5B9oMKRFzoiclhDO1fQnENxJ6UyDjKsG9KQ7Q/640?wx_fmt=png&from=appmsg)

  

每当我收到一盘用于恢复的 QIC-80 磁带时，我都会启动一台连接有相应磁带驱动器的旧 PC 工作站，并启动一个非常老版本的 Linux（即 CentOS 3.5），因为这是使用驱动程序的唯一方法`ftape`，该驱动程序是与该磁带驱动器通信所必需的内核驱动程序，允许用户转储磁带的二进制内容。

你知道，读取这些磁带的驱动器连接到主板上的_软盘控制器_。这个巧妙的设计是为了节省成本：无需购买单独的 SCSI 适配器（高端磁带介质的标准接口），只需将磁带驱动器连接到大多数 PC 上已有的软盘控制器即可。它甚至可以与现有的软盘驱动器一起使用，只需使用同一条带状电缆！当然，这样做的缺点是数据速率受限于软盘控制器的速度，大约为 500 Kbps（是千比特，而不是字节）。

另一个缺点是，通过软盘控制器与这些磁带机通信的协议非常混乱、不标准，而且支持度很低。这完全是一种“黑客行为”：主板的BIOS根本不知道连接的磁带机，完全取决于最终用户软件如何精确地操作硬件I/O端口、时序、中断等，从而欺骗软盘控制器向磁带机发送正确的命令。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKADbicBO7NNKxnTBcH5lDubeKhyZib6bMMaljTib9PtYYibHVlbqO1CicAn2n5OK1OQJbicadHnKoKdHKg/640?wx_fmt=png&from=appmsg)

有少量适用于 MS-DOS 和 Windows 3.x/9x 的专有工具可用于处理这些驱动器，而 Linux 只有一个开源实现，即`ftape`。当然，也可以使用这些原始的 DOS/Windows 工具来读取磁带，但实际上只有它`ftape`才能让我们读取磁带的“原始”二进制内容，而不管最初是由哪个专有软件编写的。这就是为什么我更喜欢用它来转储内容，然后再解码专有逻辑格式，然后从中提取文件。

问题是，该`ftape`驱动程序大约从 2000 年起就不再受支持，并因此很快从 Linux 内核中移除。这就是为什么每次我需要使用这些驱动器时，都需要运行一个老旧的 Linux 版本。如果能`ftape`在现代发行版上运行就好了，因为它能提供所有好处和功能。

\*\*\*

因此几周前，我突然想到向 Claude Code 提出一个简单的请求：

    > This repository is a Linux kernel driver that communicates with legacy tape drives connected to the floppy  controller (FDC) on the motherboard. Unfortunately, this driver hasn't been maintained for a long time, and  can only compile under kernel version 2.4. I'd like to modernize this driver, allowing it to be built with  the latest versions of the kernel.● I'll help you modernize this Linux kernel driver for legacy tape drives. This is a significant task that  will require updating the code to work with modern kernel APIs and conventions.

经过几次“组合”迭代以及 Claude 声称的其他功能后，我突然有了一个编译无误的内核驱动程序。这是因为 Claude 能够获取编译器的输出并将其反馈给自身，直到编译正确运行。在内核版本 2.4 和 6.8 之间漫长的版本更迭中，有大量的内核函数和结构被弃用或替换，这可以理解。令人惊讶的是，Claude 找到了所有过时的代码，并用正确的现代等效代码替换了它们，只需要对代码进行一些手动修改（稍后会详细介绍）。

然而，此时内核驱动程序仍然需要作为完整内核树的一部分进行编译，而我只想让它成为一个独立的可加载内核模块。好的，没问题：

    > Is there a way to compile just this module in-place, instead of copying it into a kernel source tree?● Yes! You can compile kernel modules out-of-tree without copying them into the kernel source. Let me create  a proper standalone build system for the ftape driver.

……果然成功了。没有任何提示。在这个阶段结束时，我得到了一个可加载的内核模块（`.ko`），可以开始尝试在实际的硬件上使用。不出所料，该模块还没有“工作”——它正在加载，但有什么东西阻止了它与磁带驱动器正确通信。但我还是继续前进。

从现在开始，由于加载/卸载内核模块需要 sudo，我不能再让 Claude 自己“迭代”这些敏感操作了。幸运的是，`ftape`驱动程序已经慷慨地记录了大量日志消息（`printk()`打印到 的调用`dmesg`），所以我自己加载了模块，并`dmesg`手动将 的输出反复粘贴到 Claude 中，然后让 Claude 将其与我之前从成功的磁带读取中保存的“已知良好”的 dmesg 日志进行比较。经过几次迭代，Claude 确定了阻止模块与硬件通信的剩余问题。

    ● Perfect! The module has parameters that can be set. The issue is that without configuration, all the base  addresses default to -1, which gets converted to 0xffff in the config function, causing the detection to fail.● The "No such device or address" (ENXIO) error occurs because the ftape-internal module is not configured  with the correct I/O port base address for your floppy controller.  The issue is in fdc-internal.c:735-737: if fdc->sra == 0xffff, it returns -ENXIO. Since no configuration was  provided, all values default to -1, which becomes 0xffff....

最后，我有一个内核模块，它能够 a) 加载、b) 检测磁带驱动器以及 c) 转储测试磁带的内容！

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKADbicBO7NNKxnTBcH5lDub3XFvMCvcLABOERHUtpBRjhbk45DChSDjdJhr3bybyekaGPIGicHRPZQ/640?wx_fmt=png&from=appmsg)

  

\*\*\*

在现代内核上使用`ftape`驱动程序，这原本是我认为遥不可及的壮举，却**在两个晚上的时间里**突然完成了 。

需要特别声明的是，我之前有过一些内核模块方面的工作经验，并且总体来说对 C 语言也相当熟悉，所以我不想夸大 Claude 这次的成功。也就是说，Claude 并非真的只需要_三遍_提示就能搞定一个可以运行的内核模块，而是经过了反复沟通，当然，还有好几次手动修改代码。如果没有内核模块内部结构的基本知识，_绝对不可能完成这样的现代化改造。_

这让我对当前使用此类编码代理的一些想法有了清晰的认识：

#### 敞开心扉，利用这些工具进行真正的合作。

与 Claude Code 的互动感觉就像与一位工程师同事进行真正的合作。人们喜欢将其比作与一位“初级”工程师共事，我认为这大致准确：它会按照你的指令行事，它渴望取悦他人，它过于自信，当你指出它的错误时，它会迅速道歉并称赞你“完全正确”，等等。正因如此，你（人类）仍然必须提供护栏，做出产品决策，执行架构指南，并尽早发现潜在问题。

#### 尽可能具体，确保使用特定领域的关键字来完成任务。

我并不是声称自己突然成为了提示工程方面的专家，但我发现最成功的提示是那些清晰地列出某个功能的语言框架，然后描述 LLM 应该填补的框架空白的提示。（出于某种原因，我脑海中浮现的图像是那些人造人耳将在其中生长的生物干细胞支架之一。）

#### 培养对“适合”代理完成的任务类型的直觉。

这些代理并非万能，也无法完全满足你的所有需求。如果你要求它们执行一些它并不擅长的任务，你会感到沮丧，并在它们真正发挥作用之前就过早地拒绝这些工具。因此，了解 LLM 的实际工作原理非常有用，这样你就能了解它们的优缺点。

#### 使用这些工具可以极大地增强您的技能。

我确信，如果我真的想做，我可以自己完成这项现代化工作。但那样的话，我就_得像25年前那样学习内核开发了_。这可能需要我花上几周时间不停地钻研文档，而这些_知识_在今天看来完全是无用的。我没有这样做，而是花了几天时间与一位客服人员沟通，让他向我解释它所做的一切。

当然，我验证并测试了它所做的更改，在此过程中，我最终学到了大量对我未来_真正有用的_东西，例如现代内核约定、x86 架构的一些有趣细节，以及我将保留在我的武器库中的几个命令行咒语。

#### 使用这些工具可以快速加入新的框架。

我绝对算不上内核开发者，但这段经历点燃了我未来从事更多内核级工作的火花，最终发现内核开发远没有听起来那么难。在另一个无关的“vibe-coding”环节中，我构建了一个 Flutter 应用，尽管我之前从未使用过 Flutter。如果你和我一样，学习风格是边做边学，那么这些工具可以极大地加快你学习新框架的速度，让你有更多时间进行更深入的架构思考。

\*\*\*

无论如何，一路回溯，我很高兴地说它依然`ftape` 存在！距离它上次正式发布已经过去了25年，它再次可以在现代Linux上构建和使用。我仍在进行一些进一步的调整和添加新功能，但我已经验证了它可以与我收藏的软盘磁带驱动器以及它也支持的并行端口驱动器兼容。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKADbicBO7NNKxnTBcH5lDubfnPpouHwYZsD4XbZsC1iberjRPjkFjr05fov1UZicSEicmjfrTO42gfdg/640?wx_fmt=png&from=appmsg)

物理设置看起来非常相似，但现在的操作系统是 Xubuntu 24.04，而不是 CentOS 3.5！

Dmitry Brant