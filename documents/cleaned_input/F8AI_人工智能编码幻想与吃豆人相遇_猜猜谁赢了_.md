---
eid: 8c3f3c39ea60
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:17'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN3Kp5ML28n1mkR7EPrBQFwAH6spm7ABQj4ibJUiaINF1jbMhfE0djLH5AV377VF4aUhiaQRYxV483g/0?wx_fmt=jpeg)

人工智能编码幻想与吃豆人相遇，猜猜谁赢了？
=====================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

上周，我剖析了 Kevin Roose 的说法，即新手很快就能构建出他们梦想的软件，而无需知道如何编写一行代码，同时也批评了 Roose（和他的硬分叉伙伴 Casey Newton）对 Anthropic 的“代码将全部由机器编写”的夸张说法的相信。

Anthropic 的首席执行官 Dario Amodei 显然没有读到我的反驳。几天前，他得意洋洋地宣称（没有任何证据）明年几乎所有代码都将由人工智能编写：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN3Kp5ML28n1mkR7EPrBQFcpMpWlR4QrH4OibmOPmOF7IfD2ZHEkrhiadK6BJ90nI3UAsjPLRWpiaUQ/640?wx_fmt=jpeg&from=appmsg)

§

我现在很后悔自己对这两点都太宽容了。我认为我提出的大部分或所有观点——关于构建和调试具有足够通用性的新系统的挑战——将经受住时间的考验。

但是，哇，《卫报》真的比我更胜一筹。

一位富有进取心的记者 Rich Pelley 决定对这些无需编程知识的声称进行测试。我指的不是硬测试——比如要求新手构建一个新的实时网络化空中交通控制系统——而是简单测试。这位记者要求七个人构建 1980 年街机畅销游戏Pac-Man的克隆版——这是一款低分辨率、2D 图形游戏，其算法复杂性与几乎所有现代视频游戏相比都相形见绌。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN3Kp5ML28n1mkR7EPrBQFrumdeJPtprx4ficC5jzibQs6XWGZ5ohCSHOPib4DReoOiaTBbUicduGnWvA/640?wx_fmt=png&from=appmsg)

还记得吗？黄色角色，由人控制，在迷宫中游荡，鬼魂追赶黄色用户角色；差不多就是这样。整个游戏玩法可以用一页纸来描述。

你可能会认为这个工作（甚至不要求额外的鬼魂这样的变体）很容易。我不想破坏所有的乐趣，但是......事情进展不顺利：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN3Kp5ML28n1mkR7EPrBQFAQrk9jjYorVcE3HUPnVQ0ic80ll7miaGwDlLBV5ibW37OmibHXSwbHA34A/640?wx_fmt=jpeg&from=appmsg)

可以肯定的是，大多数或所有受过训练的程序员（如果他们还没有这样做的话）很快就会将人工智能作为其工作流程的一部分。作为自动完成的出色增强版，人工智能编码工具在一定程度上提高了生产力。它们可以帮助程序员学习新的 API，甚至可能是新的编程语言。但当前的人工智能工具并不能取代对调试的理解，也不能取代对系统架构的理解，也不能取代对客户需求的理解。而且它们并不能神奇地解决长期维护复杂代码库的挑战。在某些情况下，对新工具的过度依赖会导致初学者编写出难以维护的意大利面条式代码；安全性也会成为一个问题。程序员（以及更普遍的软件架构师）即将消失的想法是荒谬的。人工智能将成为帮助人们编写代码的工具，就像拼写检查器是帮助作者撰写文章和小说的工具一样，但人工智能不会很快取代那些了解如何构思、编写和调试代码的人。

如果你在 2025 年还不能正确玩 Pac-Man（Atari 2600 版本的完整原始源代码可在 github 上找到1)（https://github.com/DillonDepeel/Pacman-Source-Code），明年你究竟打算如何打造下一款高质量的塞尔达克隆版游戏？

Gary Marcus

1 Atari 源代码是用 6502 汇编语言编写的，这是我学过的第一种编程语言之一。我猜想当前的 AI 编码工具很难很好地使用 6502，原因有很多，包括缺乏高级库、可依赖的 Stack Overflow 查询较少，以及编码工具更需要理解高级语言中可能避开的高级架构问题。（想知道当时的程序员要处理什么问题吗？查看_Racing The Beam。_）