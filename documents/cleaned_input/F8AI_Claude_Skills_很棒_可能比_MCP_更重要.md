---
eid: 7e29367bf975
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:08'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJENElQBkw5XVbTAfxCK5nfJYapsCWuVNYdzfS4llkbYZtwbxPibSXd7ZIf8JHvrDvlzMGyUMujXfA/0?wx_fmt=jpeg)

Claude Skills 很棒，可能比 MCP 更重要
============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Simon Willison

Anthropic 今天早上推出了 Claude Skills，这是一种为其模型提供新能力的新模式：

> Claude 现在可以使用_Skills_来改进其执行特定任务的方式。Skills文件夹包含指令、脚本和资源，Claude 可以在需要时加载它们。
> 
> Claude 只会在技能与当前任务相关时才会使用。使用技能后，Claude 能够更好地完成特定任务，例如使用 Excel 或遵循组织的品牌准则。

他们的工程博客有更详细的解释。还有一个新的anthropic/skills GitHub repo。

（上周五，当我进行逆向工程并撰写相关文章时，我无意中抢先宣布了这一功能！）

Skills在概念上非常简单：技能是一个 Markdown 文件，告诉模型如何做某事，可选地附带额外的文档和预先编写的脚本，模型可以运行这些文档和预先编写的脚本来帮助它完成技能描述的任务。

Claude 的新文档创建功能（与其 9 月份的新代码解释器功能一起推出）完全是使用技能实现的。这些功能现已在 Anthropic 的 repo 中提供`.pdf`，涵盖`.docx`、`.xlsx`、 和`.pptx`文件。

还有一个额外的细节使它成为一个功能，而不仅仅是磁盘上的一堆文件。在会话开始时，Claude 的各种工具可以扫描所有可用的技能文件，并从 Markdown 文件中的前置 YAML 文件中读取每个技能文件的简短说明。这_非常_节省 token：每个技能仅占用几十个额外的 token，只有当用户请求该技能能够帮助解决的任务时，才会加载完整的详细信息。

*   尝试 slack-gif-creator 技能
*   技能取决于编码环境
*   克劳德·科德担任通用代理
*   与 MCP 相比的Skills
*   Skills来了
*   简单才是重点

#### 尝试 slack-gif-creator技能 

以下是Anthropic 今早发布的slack-gif-creator 技能示例的元数据：

> 专为 Slack 优化的动画 GIF 创建工具包，包含尺寸约束验证器和可组合动画基元。当用户根据“为我制作一个 X 正在做 Y 的 Slack GIF”之类的描述请求 Slack 动画 GIF 或表情符号动画时，此技能适用。

我刚刚在 Claude 移动网页版中试用了这项技能，测试的是 Sonnet 4.5。首先，我在设置中启用了 slack-gif-creator 技能，然后出现了以下提示：

> `Make me a gif for slack about how Skills are way cooler than MCPs`

Claude给我做了这个 GIF。点击播放（它几乎让人癫痫发作，所以才有点击播放的机制）：

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhJENElQBkw5XVbTAfxCK5nfT8HMxhicGOH2Mq4mzWiaQExbpGznI4zvR8KZE0S3C57nicZBicz9IL6hZA/640?wx_fmt=gif&from=appmsg)

好吧，这个特定的 GIF 很糟糕，但技能的优点在于它们很容易迭代以使其变得更好。

以下是它编写的 Python 脚本中一些值得注意的片段（我的评论）：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJENElQBkw5XVbTAfxCK5nffFG53FpkzBBXiakPiaYrzSYAtvPSkNDFJ43uChbt3MiaoIdbJzoeZCLLA/640?wx_fmt=png&from=appmsg)

这真是太棒了。Slack GIF 的最大尺寸为 2MB，因此该技能包含一个验证函数，模型可以使用它来检查文件大小。如果文件过大，模型可以再次尝试缩小文件大小。

#### 技能取决于编码环境 

技能机制_完全依赖_于模型对文件系统的访问、导航工具以及在该环境中执行命令的能力。

这是当今 LLM 工具的常见模式——ChatGPT 代码解释器是2023 年初的第一个重要示例，后来该模式通过 Cursor、Claude Code、Codex CLI 和 Gemini CLI 等编码代理工具扩展到本地机器。

这一要求是技能与之前扩展 LLM 功能的其他尝试（例如 MCP 和ChatGPT 插件）之间的最大区别。这是一个重要的依赖项，但它解锁了多少新功能却令人有些困惑。

技能如此强大且易于创建，这又是支持为 LLM 提供安全编码环境的另一个理由。**“安全”**这个词本身就意义重大_！_我们真的需要找到最佳的沙盒环境，以便将诸如即时注入之类的攻击限制在可接受的范围内。

#### Claude Code 作为通用代理

今年 1 月，我曾对 AI/LLM 做出过一些愚蠢的预测，包括“代理”将再次失败：

> 我认为到2025年，我们将会看到更多_有关_经纪人的泡沫，但我预计最终结果会让大多数对这个术语充满热情的人大失所望。我预计，追逐几个同名同姓、定义不明确的梦想将会损失大量资金。

我完全错了。2025 年确实是“代理”之年，无论你决定使用哪一个相互矛盾的定义（我最终选择了“循环工具”）。

事后看来， Claude Code这个名字不太恰当。它并非纯粹的编程工具，而是一个通用计算机自动化工具。_任何_你之前在电脑里输入命令就能实现的功能，现在都能用 Claude Code 自动完成。它最好被描述为一个**通用代理**。技能的使用让这一点更加明显和清晰。

我发现这个技巧的潜在应用有点令人眼花缭乱。我戴上数据新闻帽思考一下：想象一下一个装满技能的文件夹，涵盖了以下任务：

*   从哪里获取美国人口普查数据以及如何理解其结构
*   如何使用适当的 Python 库将不同格式的数据加载到 SQLite 或 DuckDB 中
*   如何在线发布数据，以 S3 中的 Parquet 文件形式发布，或以表格形式推送到 Datasette Cloud
*   经验丰富的数据记者定义的一项技能，讨论如何在一组新数据中最好地找到有趣的故事
*   描述如何使用 D3 构建干净、可读的数据可视化的技能

恭喜！你刚刚构建了一个“数据新闻代理”，它可以发现并帮助发布基于最新美国人口普查数据的新闻报道。你用一个装满 Markdown 文件的文件夹，或许还附带一些 Python 示例脚本，就完成了这一切。

#### 与MCP相比的Skills 

自去年 11 月首次发布以来，模型上下文协议 (MCP)就引起了巨大的关注。我喜欢开玩笑说，它之所以能火起来，原因之一是每家公司都知道他们需要一个“AI 战略”，而构建（或宣布）MCP 实现是满足这一需求的简单方法。

随着时间的推移，MCP 的局限性开始显现。最显著的是在 token 的使用方面：众所周知，GitHub 官方的 MCP 本身就消耗了数以万计的上下文 token，而一旦你添加了更多 token，留给 LLM 真正做有用工作的空间就所剩无几了。

自从我开始认真对待编码代理以来，我对 MCP 的兴趣就逐渐消退了。几乎所有我能用 MCP 实现的功能，现在都可以用 CLI 工具来处理了。LLM 知道如何调用`cli-tool --help`，这意味着你无需花费大量精力来描述如何使用它们——模型可以在需要的时候自行处理。

Skills 也拥有同样的优势，只是现在我甚至不需要实现一个新的 CLI 工具。我可以不用 Markdown 文件来描述如何完成任务，而是只在需要提高可靠性或效率时才添加额外的脚本。

#### Skills来了 

Skills最令人兴奋的一点是它们非常易于共享。我预计许多技能将以单个文件的形式实现——更复杂的技能将以包含多个文件的文件夹的形式实现。

Anthropic 有Agent Skills 文档和Claude Skills Cookbook。我已经在思考自己可以构建哪些技能了，比如如何构建 Datasette 插件。

我喜欢技能设计的另一个原因是，没有任何东西可以阻止它们与其他模型一起使用。

您现在可以抓取一个技能文件夹，将 Codex CLI 或 Gemini CLI 指向它并说“阅读 pdf/SKILL.md 然后为我创建一个描述该项目的 PDF”，它就会起作用，尽管这些工具和模型没有技能系统的知识。

我预计我们将看到Skills的寒武纪大爆发，相比之下，今年的 MCP 热潮将显得平淡无奇。

#### 简单就是重点 

我见过一些人反对这些技能，认为它们太简单了，根本算不上什么功能。很多人尝试过在 Markdown 文件中添加额外的指令，告诉编码代理在继续执行任务之前先读取该文件。AGENTS.md是一个成熟的模式，该文件已经可以包含“在尝试创建 PDF 之前先读取 PDF.md”的指令。

Skills设计的核心简单性正是我对此如此兴奋的原因。

MCP 是一个完整的协议规范，涵盖主机、客户端、服务器、资源、提示、工具、采样、根、引出和三种不同的传输（stdio、可流式传输的 HTTP 和最初的 SSE）。

这些技能是 Markdown 代码，其中包含少量 YAML 元数据和一些可选脚本，这些脚本可以在环境中执行。它们感觉更接近 LLM 的精髓——添加一些文本，然后让模型自行处理。

他们将最难的部分外包给LLM工具和相关的计算机环境。考虑到过去几年我们对LLM工具运行能力的了解，我认为这是一个非常明智的策略。