---
eid: c187ce55e962
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4lEsylAAnCNb7UaR33DQhOESicibsomvKyKGOyEugKq4Aoaf4ia89DYMXQ/0?wx_fmt=jpeg)

软件的风景线：非传统开发人员的代码生成
===================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4514QFTYuvU9lYCY6LoUEE6pQQCuK8nHnWuo3npFlc6Vjmv8nPrFLbg/640?wx_fmt=jpeg&from=appmsg)

过去几周我一直在尝试Cursor ，这让我开始思考 AI 如何重塑像我这样的开发者的可能性——我们这些通过非常规途径进入科技行业的人。当我使用它来构建Zettelgarden时，我意识到这些 AI 编码工具对我这样的人特别有用：技术足以构建东西，但可能不需要每天写八个小时的代码。它们给了我们优势，让我们能够超越自己的能力，构建那些独自一人很难解决的事情。

科技之路风景秀丽


----------

我从小就对计算机很感兴趣，但我在大学学习的是人文学科，最后成为了一名会计师（我以前是一名审计师）。我最接近编程的经历是在大学期间在笔记本电脑上运行 Linux 并使用 Emacs 和 LaTeX 写论文。在 2009 年，这很奇怪，一点也不酷。

但有趣的是：会计工作开启了我的编程之旅。当你整天盯着电子表格时，你会开始想“一定有更好的方法”。所以我写了一些非常糟糕的 Python 脚本来自动化我的工作。这些糟糕的脚本教会了我很多关于如何（以及如何不）构建软件的知识。最终，这让我找到了一份自动化财务流程的工作，现在我从事技术管理工作。

我写代码已经有六七年了，过去一年我加倍努力提高自己的技能——开发了 GameBoy 模拟器，用 Go 开发了分布式系统，做了Advent of Code 。我已经过了“完全初学者”的阶段，但我的知识相当参差不齐。你知道自学时的情况——在某些领域非常深入，在其他领域却存在令人尴尬的差距。

建造真实的东西：Zettelgarden


----------------------

这让我想到了 Zettelgarden，过去一年半我一直在开发它。这是一个有趣的旅程，因为它突出了像我这样的人遇到的所有经典问题。你确切地知道你想构建什么，但如何实现又是另一回事。你需要两行实际的业务逻辑，但首先你必须编写 300 行样板代码才能使路由正常工作。我尝试过不同的框架——Flask、Django、Next.js——但它们都有相同的基本问题。

我在 ChatGPT 的帮助下构建了 Zettelgarden 的大部分内容，这很棒，但也有其局限性。来回复制粘贴代码很快就会让人厌烦，而试图给它提供足够的代码库背景信息是一件很麻烦的事情。这就是为什么我一直在尝试使用 Cursor 等可直接与代码集成的工具。

扩大开发人员产出


----------

我发现，AI 编码工具的迷人之处在于：想想开发人员在不同技能水平下实际上能创造多少成果——实际产出包括工作功能、应用程序和创造的价值。传统上，在很长一段时间内，你有足够的能力去构建东西，但一切都需要大量的时间和精力。你可能确切地知道你需要构建什么，但要做到这一点需要编写数百行样板代码。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4fBwxpNl1icPAHZ7ZA0OicFVKYNV1ia0NYceVQpp5N5icoBhMIuahzr2nqQ/640?wx_fmt=jpeg&from=appmsg)

  

但人工智能工具极大地改变了这一产出曲线。它们让你用同样的技能水平生产出更多产品，帮助你跳过繁琐的实施细节，专注于构建重要的东西。看看这张图——红线显示了这些工具如何在你达到高级开发人员水平之前就扩大你的产出。

需要明确的是，这并不是要取代学习或理解——你仍然需要知道自己在做什么。这些工具不会让你一夜之间成为高级工程师，但它们可以帮助你构建通常需要更多经验的东西。对于像我这样来自非传统背景的人来说，这是一个改变游戏规则的事情。这意味着我可以专注于我正在构建的东西的独特方面，而不是陷入样板和常见模式中。

真实案例：重新设计登陆页面


---------------

让我给你举一个具体的例子来说明我的意思。我的登陆页面是……好吧，让我们说得更圆滑一些，说它需要改进。我最初是用 ChatGPT 构建的，虽然它能用，但看起来像是 2000 年代初期的东西。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4PcGAZFcdvTV59scKTXpWhR8bgTWFuyJNATLQiavWHZ0Wfn3JVujXB2Q/640?wx_fmt=jpeg&from=appmsg)

  

我决定尝试重新设计 Cursor，并得到了以下输出：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJx0gtad5FwQU3sPptgKlV46GN8Dvicaic5Q1VogGibIFGrdPtUq8mEpF4xiaWO6ZDssqQLzBboaSNv2A/640?wx_fmt=jpeg&from=appmsg)

  

差别非常显著，对吧？而且这只花了几分钟，而不是几小时或几天。当然，它与我应用程序其余部分的设计系统并不完美匹配（这是 AI 生成代码的一个缺点），但它比我以前的要好得多。有时“现在足够好”胜过“最终完美”。

最棒的是，我只需要付出很少的努力就能得到这个结果。这是我给 Cursor 的第一个提示：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4fSvshoopUZ8WiauYhYXunicwrCyLicmQp23PK6XO21Ts843whUkO7Pr3A/640?wx_fmt=jpeg&from=appmsg)

  

与过去（2023 年初的太平日子）不同，我不需要“设计”提示，我所做的就是告诉它我想要什么。

它甚至可以自己运行代码，尽管我已将其配置为需要我单击“运行”。在这个特定实例中，它没有成功。它尝试运行 npm 来安装新包，但最终将其全局安装（因为它在错误的文件夹中运行了命令）。然后，它有点偏离轨道，想使用 yarn 来安装它。此时，我自己运行了命令，它很顺利。这只是向您表明它需要警惕。

更新登录页面后，我想添加更多功能 - Twitter 图标和显示我最新博客文章的部分。Twitter 图标很简单 - Cursor 甚至为我生成了 SVG。但是博客集成比较棘手。它需要了解我的博客系统如何工作，找到正确的文件，并与现有代码集成。我只需将它指向我的博客文件夹，它就能搞定。代码第一次尝试就成功了。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4ThLH69PodfibUultLteBNrg4vibCsbcaHXhibQJcsiaaENHH19eNpyJxJQ/640?wx_fmt=jpeg&from=appmsg)

  

这正是那种通常会耗费我数小时时间的任务 - 阅读文档、测试不同的方法、调试集成问题。相反，它只花了几分钟。它是完美的吗？不。但它是一个巨大的进步，让我可以继续解决更有趣的问题。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4wykcKkzIsJibOt2ALuJPiaCh6z5sjGLFX3K8icZcsczrSDicQkaoxxvSGQ/640?wx_fmt=png&from=appmsg)

  

学习不是捷径


--------

虽然这些工具功能强大，但我认为 Cursor 和类似的代码生成工具并不适合初学者。原因很简单：您需要足够的知识来指导该工具并了解其生成的内容。这就像锤子和钉枪之间的区别。锤子可能速度较慢，但它可以帮助您感觉到每个钉子进入并了解正在发生的事情。钉枪更快、更高效，但您需要已经知道自己在做什么，否则您可能会犯一些严重的错误。

这是我所看到的一个关键区别：像 ChatGPT 这样的聊天界面是很好的学习工具。它们可以解释概念，帮助你理解错误，并一步步指导你解决问题。你需要了解基础知识——如何构造代码、基本模式、调试方法——然后才能有效地指导和验证人工智能正在产生什么。

这些工具的威力不在于逃避学习，而在于扩大你已经知道的知识。当你能说“我知道如何做这件事，但我想做得更快”而不是“我完全不知道怎么做这件事”时，它们是最有效的。

未来已来（只是分布不均）


--------------

你知道威廉·吉布森说过未来就在眼前，只是分布不均吗？我认为这就是我们目前使用人工智能编码工具的情况。它们不是魔法——正如你在我的 npm/yarn 冒险经历中看到的那样，它们仍然需要人类来掌控。但它们正在改变像我这样通过风景优美的道路进入科技领域的开发人员的可能性。

几年前，对于像我这样有背景的人来说，构建像 Zettelgarden 这样的东西是一项艰巨的任务。“我知道我想构建什么”和“我真的能构建它”之间的差距是巨大的。现在呢？这个差距正在迅速缩小。这些工具让我专注于有趣的问题——使 Zettelgarden 独一无二的实际功能——而不是陷入样板和基本实现中。

它是完美的吗？不。有时代码并不像高级开发人员编写的那么优雅，你可能会为了速度而牺牲一些一致性。但对我们许多人来说，这是一个合理的权衡。毕竟，完美是交付的敌人。

真正的力量不只是更快地编写代码 - 而是降低构建真实事物的门槛。对于走上科技之路的人来说，这非常令人兴奋。