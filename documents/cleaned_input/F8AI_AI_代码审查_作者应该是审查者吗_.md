---
eid: 8209c3e7aa0e
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIlIp8qB0cgWjNmue22OHEQtx3fiaGb8ZkFfMR5ficWETtFiaXLZnrICuicZibESoRMxEib1A47yCzbEDUQ/0?wx_fmt=jpeg)

AI 代码审查：作者应该是审查者吗？
==================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

_替代标题：我正在使用AI编写代码。用AI来审查代码是不是有点傻？_

我是 Daksh，Greptile 的联合创始人。我们的产品使用AI 来审查拉取请求，以发现人类可能忽略的 bug 和反模式。以下是一个例子。

最近，我很好奇 Greptile 用户个人提交的 PR 数量是否存在幂律。换句话说，有些用户提交的 PR 数量是否比其他用户多几个数量级？后来，我快速查询了一下 SQL，发现确实存在幂律。

我还注意到一些非常有趣的事情：

![图表显示，PR 作者中 Devin AI 位居榜首](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIlIp8qB0cgWjNmue22OHEQxj4mMI5ibk77oIMdYJdHNJ9bf5I7Xcowiaz6N6epVTVBArUpokKhKK0g/640?wx_fmt=png&from=appmsg)

在长长的 GitHub 用户名列表的最左边，是“devin-ai-integration\[bot\]”。**这个 AI 机器人编写的拉取请求比任何人类个体都要多。\[1\]**

鉴于Devin使用与 Greptile 相同的 LLM，这确实提出了一个有趣的问题——作者应该是审阅者吗？

* * *

\[1\] 诚然，这多少有点技术性。Devin 在多家机构的贡献在这里被汇总计算。更准确的方法是，将“Devin @ 公司 A”和“Devin @ 公司 B”分别视为图表中的独立条目。

* * *

作者应该是审稿人吗？
----------

大多数软件公司不希望 PR 审核员和 PR 作者是同一个人。PR 审核的很大一部分原因是为了确保每一段新代码都能得到_全新的_审视。让Claude Sonnet 生成一堆代码，然后指望他能从中找出 bug，这似乎有点愚蠢。

有几点反驳值得讨论：

#### 无国籍

如果您使用过LLM API，就会注意到它们是无状态的。每次推理调用都是一次全新的智能请求。因此，要求 LLM 审查其代码，_就像是_用全新的视角来审视它。

#### 脚手架

脚手架通常指工具用来包装 LLM 调用以使其能够执行手头任务的特定工作流程。对于 AI 代码审阅者来说，它可能是审阅差异、检查错误、编写注释以及最终自我评估注释严重性所需的一系列步骤，此外还包括在此过程中检索上下文以确保其查看的是相关的文档文件和代码库中的其他代码文件。对于Devin来说，它可能同样复杂且完全不同。换句话说，审阅者实际上与作者有着本质的区别。这是两辆不同的汽车，只是恰好拥有相同的_引擎_。

#### 两个人到底有多大区别？

在人工智能出现之前，PR 的作者和审阅者是两个截然不同的人。然而，他们的核心智能却相同，就像两种人工智能工具一样。从生物学角度来看，他们不仅共享功能相同的大脑，而且由于都是训练有素的工程师，他们甚至拥有共享的知识；由于是同一家公司的同事，他们也拥有共享的工作环境。

###   

人工智能生成的代码需要更仔细的审查
-----------------

  

---

### AI 代码并不糟糕，但确实有点粗糙

毫无疑问，人工智能让程序员的工作速度更快、效率更高。然而，在我看来，人工智能**降低了**_优秀_工程师编写的代码的平均质量。这并非完全是因为模型编写的代码比优秀工程师编写的代码更差，而是因为：

1.  提示是一种向人工智能传达需求的不完善且有损的方式
2.  工程师低估了这种情况的真实程度，并没有像审查自己的代码那样仔细审查人工智能生成的代码。
    
      
    

原因 #2 不是自满，人们可以按照他们思考和打字的速度来审查代码，但不能按照 LLM 生成的速度来审查代码。当你输入代码时，你会边写边审查，但当你使用 AI 生成代码时，你不会这样做。

有趣的是，对于平庸的工程师来说，情况恰恰相反。AI实际上提高了他们编写的代码质量。AI只是让优秀工程师和糟糕工程师趋于同一中位数，因为他们更加依赖这个中位数。

![图表显示了使用人工智能时优秀工程师和普通工程师之间的代码质量趋同](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIlIp8qB0cgWjNmue22OHEQFxRUYPUyT5hCdhTUUVOhlakBWnfUOPmHnaibnHpR4lL9MxAZp2bMianQ/640?wx_fmt=png&from=appmsg)

### 人类不擅长捕捉人工智能引入的错误类型

AI 生成的代码通常包含更多 bug。而且，这些 bug 并非人类会引入的。您是否经常发现Cursor的“Apply”函数修改了一行您原本以为不会修改的代码，而您直到后来才注意到？这些 bug 中有多少是即使没有 AI 也能由您自己引入的？

此外，PR 评审并非发现 bug 的好方法。**人类本身并不擅长发现 bug，**因此 PR 评审更像是一种代码风格/模式的强化练习，有时也是一种架构评审。

奇怪的是，事实证明，AI_在_代码漏洞查找方面比人类强得多。在我们的测试中，我们发现最新的Anthropic Sonnet 模型在我们漏洞查找基准测试的“困难”类别中，正确识别了 209 个漏洞中的 32 个。相比之下，Greptile 的资深工程师中，没有一个人能识别出超过 5-7 个漏洞。

![图表展示了 AI 错误检测性能与人类的比较](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIlIp8qB0cgWjNmue22OHEQBW3KF9neon1NSaYyXWLRK6MMg5Jp6bSoDIlJKAdYTzn7TLWCtqqtibQ/640?wx_fmt=png&from=appmsg)

请注意，32/209 也不是_很好_，只是比人类开发人员要好。

最新消息：二手车销售员真心觉得你需要一辆二手车
-----------------------

  

---

免责声明：如果您不清楚，我们出售的是 AI 代码审查器，所以您可以自行判断。这并非为了说服您购买而进行的学术欺诈行为，而是我们最初致力于AI 代码审查的真诚尝试。

Daksh Gupta

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIlIp8qB0cgWjNmue22OHEQCKqSWelU2kdl68ENNzNQ6WTVJbib1XNnt4xzUDXY2D0W6iaaaXV3tn5g/640?wx_fmt=png&from=appmsg)