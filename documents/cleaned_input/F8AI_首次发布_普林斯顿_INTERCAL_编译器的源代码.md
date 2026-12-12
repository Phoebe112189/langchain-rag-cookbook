---
eid: 3353cb0294fe
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:12'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIusTm2V9ZDjrrGPWzWgXhdIYic8H7jTdA8QokCiaZ1fBmsJdT8IibJ0D2ibNr2Yh6zlOg7upgs6VHt9w/0?wx_fmt=jpeg)

首次发布：普林斯顿 INTERCAL 编译器的源代码
==========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIusTm2V9ZDjrrGPWzWgXhdZTLr6zFLf3I3Naibtvib7N3ZmlRic8vI61Q6JrkZKf9c8Zvt54hWSeJUg/640?wx_fmt=png&from=appmsg)

我们非常高兴地与大家分享 INTERCAL-72 编译器的原始源代码，包括扫描版和转录版（见下文）。INTERCAL 是由 Don Woods（之前曾在此处接受采访 https://esoteric.codes/blog/don-woods）和 Jim Lyon 在普林斯顿大学读本科时于 1972 年大一期末考试后一次臭名昭著的深夜会议上创建的。Don 最近重新发现了一份打印出来的带有绿色横条、连续进纸的原始编译器 SPITBOL 源代码。如果传说属实，那么自从 Woods 和 Lyon 在普林斯顿大学读书以来，这段代码就再也没有运行过。我和 Sean Haas（来自Advent of Computing播客 https://adventofcomputing.com/）根据这些扫描件转录了代码，互相校对了彼此对逐渐消失的字符的解释。Haas 还制作了一个经过改进的可运行版本的脚本。

INTERCAL（“没有可发音首字母缩略词的编译器语言”）是第一个可以明确称为esolang的语言。虽然之前的语言在程序设计研究和实验中设计得有些奇怪，但INTERCAL却有意颠覆了程序员编写Dijkstra所说的“好代码”的努力：即“缩短静态程序和动态过程之间的概念差距”。在INTERCAL中，代码迂回曲折，充满了以怪异方式使用的符号和独特的标识（例如#就是“网格”符号）。即使对于那些深深沉浸于该语言的人来说，阅读或在脑海中运行它都是一项挑战。此外，它这样做只是为了戏仿和玩耍，而不是出于任何实际目的。

INTERCAL 的影响之深远，毋庸置疑。在它诞生二十年后，一系列极简主义语言（FALSE、Befunge、brainfuck）迈出了走向 esolang 运动的下一步。INTERCAL-72 则提供了一条与这些语言略有不同的道路；它不太注重极简主义，而是更明确地将编程行为戏剧化。Woods 和 Lyon 将其描述为避开了 ALGOL、SNOBOL、FOCAL 和 AP/I 等语言的惯例，但它也明显是戏仿，为了营造一种令人疏离的体验，它拥抱并夸大了这些语言最糟糕的怪癖和低效之处。

INTERCAL 最引人注目的特点是将解释器人性化，解释器是一个反复无常的存在，我们恳求它让我们的程序运行。如果使用 PLEASE 命令太少，解释器会生气并忽略整个程序；如果使用太多，它会把你当成马屁精，而且……还会忽略整个程序。在人工智能系统旨在故意混淆人类和算法的时代，它的主观性显得尤为重要。仅这一特点的影响就可以在早期的戏仿语言中看到，比如 Chicken 和 Ook!，它们破坏了解释器的严肃性，对于英语来说，解释器曾经是另一个人，但现在被降级为人工智能提示系统。更个人而言，我的语言奥林匹斯（https://github.com/rottytooth/Olympus）的解释器以希腊诸神的形式具有许多相互竞争的性格，其中任何一个都可能被冒犯并忽略程序的其余部分，就像 INTERCAL 风格一样。

然而，对于如此有影响力的esolang，我们主要以它的衍生形式体验它。最著名的INTERCAL关键字（除了PLEASE之外）根本不是INTERCAL-72语言的一部分。那就是COME FROM语句，它是GOTO的逆操作，需要从目标跳转到源，就像在自选冒险故事书中作弊一样。它是Eric S Raymond（采访见此处 https://esoteric.codes/blog/interview-with-eric-s-raymond）于1990年为他的改编版C-INTERCAL添加的。根据Woods的说法，最初的INTERCAL-72编译器从未离开过普林斯顿；ESR很可能是根据INTERCAL-72手册进行的，而没有使用参考编译器。从那时起，几乎所有使用该语言的人实际上都使用过C-INTERCAL或其后续版本（CLC-INTERCAL等）。这些后续版本捕捉了原始版本的大部分精髓，但在风格和内容上存在显著差异。现在，有了原始版本，我们可以亲身体验INTERCAL-72并获得新的发现。

Sean Haas 描述了使用 SPITBOLx64 在现代系统上运行 ical.sbl（INTERCAL 编译器）程序的过程。正如他指出的，ICAL 实际上是一个转译器；它臭名昭著的缓慢部分源于生成并执行 SPITBOL 程序的开销。更令人惊讶的是，它避开了 SPITBOL 的数学函数，而是通过纯字符串操作来执行数学运算。Sean 在他的播客《 Advent of Code》的最新一集中讨论了这一点（https://adventofcomputing.libsyn.com/website/episode-158-intercal-rides-again-restoring-a-lost-compiler），并解释了执行一次除法所需的臭名昭著的 30 秒：

>  您得到的两个操作，称为 MINGLE 和 SELECT，是对二进制数据进行操作的。在内部，ICAL 会将数字存储为二进制数字字符串。例如，4 会变成“100”。当您对该数字进行操作时，它会以字符串操作的形式完成。结果是，任何与数字相关的操作都会变得如此复杂混乱，无论是在 INTERCAL 中还是在最终输出 SPITBOL 中。因此，30 秒的除法。

完整的扫描和转录代码可以在 GitHub 上找到（https://github.com/rottytooth/INTERCAL72）。

 ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIusTm2V9ZDjrrGPWzWgXhdrgJ46pUlrA0jQb8fDlicEWhVXbA1ia2TibXOvz658RskDGfVPKCLCaloA/640?wx_fmt=jpeg&from=appmsg) ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIusTm2V9ZDjrrGPWzWgXhdWaJibNUviazZSq6aO87sUeXF1XfvprN1ic5MicepCjnnf3fRmYB0CcZ03g/640?wx_fmt=jpeg&from=appmsg)

ESOTERIC.CODES