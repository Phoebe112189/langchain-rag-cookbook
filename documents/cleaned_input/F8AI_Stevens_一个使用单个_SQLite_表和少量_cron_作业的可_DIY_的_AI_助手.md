---
eid: 22209de25a85
is_stale: false
matched_chains:
- fsd:FSD
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7H5BiatWajRudVbQk9OqCvqw6iafxoicsPdpicf7cb3PEJEBCxk27AG4EFw/0?wx_fmt=jpeg)

Stevens：一个使用单个 SQLite 表和少量 cron 作业的可 DIY 的 AI 助手
================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

如今，围绕人工智能构建模式的炒作层出不穷。代理、记忆、RAG、助手——这么多热门术语！但事实上，**你不需要花哨的技术或库，就能用 LLM 构建实用的个人工具。**

在这篇短文中，我将向你展示如何用一个极其简单的架构为我的家人构建一个实用的人工智能助手：一个存储记忆的 SQLite 表，以及一些用于提取记忆和发送更新的 cron 作业，所有这些都托管在Val.town上。整个架构非常简单，你可以轻松地复制并自行扩展。

认识史蒂文斯（Stevens）
---------------

这位助手名叫史蒂文斯，以石黑一雄的伟大小说《长日留痕》中的管家史蒂文斯命名。每天早上，它都会通过 Telegram 向我和妻子发送一份简报，包括我们当天的日程安排、天气预报预览、预计收到的邮件或包裹，以及我们要求它记录的所有提醒。所有信息都写得井井有条，就像一位真正的管家会做的那样。

以下是一个例子。（由于实际更新包含隐私信息，因此我将在整篇文章中使用虚假数据。）

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7OOvNibgoGe6lak7gy5tA4tnLv3o8mLsTibTNIu3MxONo5sqdKabwp7QQ/640?wx_fmt=png&from=appmsg)

除了每日简报之外，我们还可以按需与史蒂文斯沟通——我们可以转发包含一些重要信息的电子邮件，或者只是留下提醒或通过 Telegram 聊天提出问题。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7DOmAiadCwicicpULOkbsr5MDRD3S8S0O1XDJP00iarphgV7muJgC7vibDVA/640?wx_fmt=png&from=appmsg)

这就是史蒂文斯。虽然功能简陋，但对我来说已经比 Siri 好用多了！

幕后
--

让我们来剖析一下 Stevens 背后的简单架构。整个系统托管在Val.town上，这是一个很棒的平台，提供 SQLite 存储、HTTP 请求处理、定时任务以及邮件收发功能：这些功能对于这个项目来说堪称完美。

首先，史蒂文斯是如何知道晨间简报的内容的？关键在于管家的笔记本，它记录了史蒂文斯所知的一切。在管理员视图中，我们可以查看笔记本的内容——让我们来看看里面都有些什么：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7A9EIOr5JrlC64RcRBotqQviczNsiaYtc2Cd99TCc1PIc49MM391qQlFQ/640?wx_fmt=png&from=appmsg)

您可以看到上面晨间简报中的一些条目 - 例如，家长会有一个日志条目。

除了一些文本外，条目还可以包含预计相关的_日期_。还有一些没有日期的条目，它们作为一般背景信息，并且始终包含在内。您可以看到这些特定的背景记忆来自 Telegram 聊天，因为 Stevens 在您刚开始使用 Telegram 时会进行一次面试：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc70ibsDzjibHpFA12Bwf8ic9xJvG30NcORYzxfgWfebV3dp3d5jkibDvvvRw/640?wx_fmt=png&from=appmsg)

**有了这本笔记本，发送晨间简报就变得轻而易举了**：只需运行一个 cron 作业，它会调用 Claude API 编写更新，然后将文本发送到 Telegram 线程。作为模型的上下文，我们包含了所有日期为下周的日志条目，以及未注明日期的后台条目。

本质上，“笔记本”只是一个包含几列的 SQLite 表。以下是一个更简单的视图：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc730edLdxxA5CYYXm8Id8eJzlqD6kZRdooalbzyiaYfSJXSv39KsXkmhw/640?wx_fmt=png&from=appmsg)

但是等等：这些日志条目是怎么到那里的呢？在管理员视图中，我们可以看到 Stevens 忙着从各种来源输入信息：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7YwkdYib74QteJ7wIKpibxvEvmhXLGB3AKlOqhaf3b1kicQ3NUuWnfsdLw/640?wx_fmt=png&from=appmsg)

https://www.geoffreylitt.com/images/article\_images/stevens/cron.mp4

这只是填充表的一些数据导入器：

*   每小时从 Google 日历 API 提取数据
*   使用天气 API 每小时检查一次当地天气预报
*   我转发了包含我们邮件扫描件的USPS Informed Delivery ，Stevens 使用 Claude 进行 OCR 识别
*   入站电报和电子邮件消息也可能导致日志条目
*   每周，一些“有趣的事实”都会被添加到日志中，为未来的每日更新增添一些色彩。

**该系统可以轻松扩展，添加新的导入器。**导入器是指在日志中添加/编辑记忆的任何进程。记忆内容可以是任意文本，因为它们稍后都会被反馈到LLM中。

反思
--

关于这个项目的一些快速思考：

**对于个人人工智能工具来说，能够从其他信息源获取更广泛的背景信息非常有用。**能够感知我的日历和天气预报等信息，可以将一个愚蠢的聊天机器人变成一个有用的助手。ChatGPT 最近添加了对过去对话的记忆功能，但还有很多信息并未存储在这个“孤岛”中。我之前写过，人工智能驱动的个人软件的最终目标不是更多的应用程序孤岛，而是运行在我们生活共享背景池中的小型工具。

**“记忆”可以从简单开始。**在这种情况下，助手的用例有限，其信息本质上受时间限制，因此查询相关上下文并提供给LLM相当容易。一些现代模型拥有较长的上下文窗口，这也有所帮助。随着可用信息量的增长，可能需要RAG和更高级的记忆 方法，但你可以从简单开始。

**氛围编码让一些项目变得轻松有趣。**起初，Stevens 的语气有些枯燥，就像普通的苹果或谷歌产品一样。但事实证明，让助手像正式的管家一样说话更有趣_。_这很简单，只需在提示符中输入几行代码即可。同样，我决定让管理仪表板视图感觉像电子游戏一样，何乐而不为呢？我在 ChatGPT 中生成了图像资源，并使用 Cursor + Claude 3.7 Sonnet 对整个 UI 进行了氛围编码；这只花费了一点点额外的努力，却换来了更多乐趣。

亲自尝试
----

Stevens 不是一个可以开箱即用的产品，它只是我为自己制作的一个个人项目。

但如果你好奇，可以在这里查看代码并 fork 这个项目（https://www.val.town/x/geoffreylitt/stevensDemo）。你应该能够运用这个基本模式——一个记忆表和一个可扩展的 cron 作业集合——来做很多其他有用的事情。

我建议使用您选择的 AI 编辑器和Val Town CLI来编辑代码（https://github.com/val-town/vt），以同步到本地文件系统。