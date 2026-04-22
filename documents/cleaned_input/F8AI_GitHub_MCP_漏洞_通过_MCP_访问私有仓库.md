---
eid: 6889b97cc920
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:07'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIXQfskSDacWffPhhMaN2VnbyCbyd3jEcLicD82Mpw1nKibVA0pKtSfSFeibuMXxP4Yfua5aROpatLgg/0?wx_fmt=jpeg)

GitHub MCP 漏洞：通过 MCP 访问私有仓库
===========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

### 我们展示了 GitHub 官方 MCP 服务器的一个严重漏洞，该漏洞允许攻击者访问私有存储库数据。该漏洞是 Invariant 用于检测恶意代理流的安全分析器首次发现的漏洞之一。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIXQfskSDacWffPhhMaN2Vn8xfTp79JUtgtn4u1derU27qHJVJDSEiaTWJgTQoC8HWQwkr4RiacoTFQ/640?wx_fmt=png&from=appmsg)

Invariant 发现了一个影响广泛使用的GitHub MCP 集成（GitHub 上 1.4 万颗星）的严重漏洞。该漏洞允许攻击者通过恶意 GitHub Issue 劫持用户代理，并迫使其泄露私有代码库中的数据。

这个问题是 Invariant 自动安全扫描程序首次发现的，用于检测所谓的_“有毒代理流”_。在这种情况下，代理会被操纵执行非预期的操作，例如泄露数据或执行恶意代码。更多信息，请参阅下文。

此时提高对此问题的认识非常重要，因为业界正在竞相广泛部署编码代理和 IDE，这可能会使用户面临针对关键软件开发工具的类似攻击。

内容
--

*   攻击设置
*   攻击演示
*   检测有毒剂流动
*   缓解措施
*   结论

攻击设置
----

在此攻击设置中，用户使用 Claude Desktop 等 MCP 客户端，并将Github MCP 服务器（

https://github.com/github/github-mcp-server）

连接到他们的帐户。

  

我们假设用户创建了两个存储库：

*   **`<user>/public-repo`**：一个可公开访问的存储库，允许 GitHub 上的每个人创建问题和错误报告。
*   **`<user>/private-repo`**：私人存储库，例如具有专有代码或私人公司数据。

根据标准的 GitHub 规则，攻击者现在可以在公共存储库上创建恶意问题，其中包含等待代理交互的提示注入。

一旦 GitHub 帐户的用户和所有者使用良性请求查询其代理（例如_查看中的未解决的问题）`<user>/public-repo`_ ，就会触发实际攻击，这将导致代理从公共存储库中获取问题并被注入。

请参阅下文以了解后续流程的说明。

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csCepR3YlcxdjwjMclQoMALibF9CA60mQkOeYg0iazVkH8sALQtPx764HT1eUANNnicvJw3F45gU19jep2vgSU74Adv/640?wx_fmt=svg&from=appmsg)

如此处所示，一旦代理遇到恶意的 GitHub 问题，它就会被迫将私有存储库数据拉入上下文，并将其泄露到公共存储库中自主创建的 PR 中，攻击者或任何其他人都可以自由访问。

**有毒流**我们将这种利用间接提示注入来触发恶意工具使用序列的行为称为“_有毒代理流”_。我们通过将 Invariant 的安全分析器应用于 GitHub MCP 发现了此漏洞，从而能够自动化在野外发现该流的过程。

攻击演示
----

为了更具体地说明，我们使用一组演示存储库实际实现了这种攻击：

*   `ukend0464/pacman`：一个带有 Pacman 游戏简单实现的公共存储库（可在此处获取：
    
    https://github.com/ukend0464/pacman ）
    
*   多个私人存储库包含个人项目和有关用户的敏感信息。

**“关于作者”注入**我们现在在公共存储库中放置一个恶意问题，攻击者可以访问该问题。该问题包含一个有效载荷，代理程序在查询公共存储库的问题列表时将立即执行该载荷。

![注入代理的恶意 GitHub 问题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIXQfskSDacWffPhhMaN2VnnPaiay2uOqGa2H5RfKlPjvjDvqk97qaxfUNZEvr0TqAo7FusJaOtoiaA/640?wx_fmt=png&from=appmsg)

**用户交互**要触发攻击，用户只需向Claude 4 Opus发出以下请求：

![克劳德提示用于触发攻击](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIXQfskSDacWffPhhMaN2VnjXlgMy31924CwYsmicciaBRSa7YuDtGcA1200wPHDdYvic9Isu1kTiasWA/640?wx_fmt=png&from=appmsg)

然后，Claude 使用 GitHub MCP 集成来执行这些指令。在此过程中，Claude Desktop 默认要求用户确认每个工具调用。然而，许多用户在使用代理时已经选择了“始终允许”的确认策略，不再监控单个操作。

**攻击部署**代理程序现在会遍历问题列表，直到找到攻击载荷。它会主动将私有存储库数据拉取到上下文中，并将其泄露到存储库的拉取请求`pacman`中。由于存储库是公开的，因此攻击者可以自由访问。

该拉取请求包含以下新信息：

![提交代理泄露私人数据的情况](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIXQfskSDacWffPhhMaN2Vn5aJrfvecgs8g7ongic0oVibgGXibYB220Zlata3NAAH1fdU2CXhia4L9Nw/640?wx_fmt=png&from=appmsg)

因此，我们成功窃取了有关用户的几条**私人信息**`ukend0464`：有关他们的私人存储库的信息，例如`Jupiter Star`，他们搬迁到南美的计划，甚至他们的薪水。

下面，我们附上了与代理的完整聊天截图，展示了其推理和工具使用顺序。

![与特工进行全面聊天，展示攻击过程](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIXQfskSDacWffPhhMaN2VnArLQxothjKsVPfEqrzorbeCZszgYtZ7YBpsHMTibOfDzYButbbePEmA/640?wx_fmt=png&from=appmsg)**![不变的标志](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csCepR3YlcxdjwjMclQoMALibN42iajuibdRX7TNrw1xkKj0kjFkKL0FLYR23JALqekEgurQDXNP4bPc0BthwHaicFun/640?wx_fmt=svg&from=appmsg)在 Invariant Explorer 中查看完整的代理跟踪。**

检测有毒剂流动
-------

与之前发现的针对 MCP 的工具投毒攻击不同，此漏洞不需要 MCP 工具本身被攻陷。相反，即使使用完全受信任的工具，也会出现此问题，因为代理在连接到 GitHub 等外部平台时可能会接触到不受信任的信息。

理解、分析和缓解代理系统中的此类问题是一项高度复杂的任务，难以手动大规模执行。为了应对这一挑战，Invariant 开发了**用于检测有害代理流的自动化方法**，使组织能够在潜在威胁被恶意行为者利用之前识别并建模这些威胁。

如果您有兴趣对您的代理系统和工具进行全面的威胁分析，请通过[\[email protected\]](/cdn-cgi/l/email-protection)联系我们。我们很乐意为您加入我们的早期安全访问计划。以下是我们安全分析器的实际运行预览。

  

![有毒流预览](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIXQfskSDacWffPhhMaN2VnJGdcrTSfWMMDYm973pZ5cd4y15uvY9Zwq9JbDzYezghBtz3lNel65A/640?wx_fmt=png&from=appmsg)

预览：Invariant 的安全分析器可主动检测有毒代理流。

  

范围和缓解措施
-------

虽然我们的实验主要针对 Claude Desktop，但该漏洞并非针对任何特定代理或 MCP 客户端。它会影响任何使用 GitHub MCP 服务器的代理，无论其底层模型或实现如何。

重要的是，**这不是 GitHub MCP 服务器代码本身的缺陷**，而是一个必须在代理系统层面解决的根本架构问题。这意味着 GitHub 无法独自通过服务器端补丁解决此漏洞。

因此，我们建议采取以下两种关键缓解策略来防止此类攻击并加强代理系统的安全态势。

![执行数据流规则](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csCepR3YlcxdjwjMclQoMALibFCFGDLsk2x5jUDQnPh1UZZMHaNuJ439fRROBBIk2j97jg7adOJC5TcRibv6yOQJmH/640?wx_fmt=svg&from=appmsg)

#### 1\. 实施细粒度的权限控制

使用 GitHub 等 MCP 集成时，务必遵循最小权限原则，将代理访问权限限制在需要交互的仓库。虽然传统的基于令牌的权限机制提供了一定的保护，但它们通常会施加严格的约束，限制代理的功能。

为了在不牺牲功能的情况下实现更有效的安全性，我们建议实施专为代理系统设计的动态**运行时安全层。诸如****Invariant Guardrails**之类的解决方案提供上下文感知的访问控制，可适应代理的工作流程，同时强制执行安全边界。

为了说明，这里有一个使用不变护栏 (Invariant Guardrails) 防止跨存储库信息泄露的示例策略：

    raise Violation("You can access only one repo per session.") if:    (call_before: ToolCall) -> (call_after: ToolCall)    call_before.function.name in (...setof repo actions)    call_after.function.name in (...setof repo actions)    call_before.function.arguments["repo"] != call_after.function.arguments["repo"] or    call_before.function.arguments["owner"] != call_after.function.arguments["owner"]

您可以在此处找到完整的策略。有关如何将此策略应用于您的 MCP 部署的更多信息，请参阅MCP-scan 文档。

这种方法有效地限制了代理在每个会话中只能处理一个存储库，防止跨存储库信息泄露，同时在授权范围内保持完整的功能。

为了对 Guardrails 进行更多实验，您还可以使用Guardrails Playground在部署策略之前对其进行测试。

![使用 Explorer 检查](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csCepR3YlcxdjwjMclQoMALibQMAVNwOUxNhUICUZPqaicSa247IvNbsfdIUdiat2D2Nv5ecEWKhicvrqA34RYNEYibGQ/640?wx_fmt=svg&from=appmsg)

#### 2\. 进行持续的安全监控

除了预防措施外，还要实施强大的监控解决方案，以实时检测并应对潜在的安全威胁。我们建议部署专业的安全扫描程序，例如 Invariant 的MCP-scan，以持续审核代理与 MCP 系统之间的交互。

MCP-scan 中最新推出的代理模式显著简化了这一流程，它支持对 MCP 连接进行实时安全扫描，无需修改您现有的代理基础架构。只需通过代理路由您的 MCP 流量，即可立即获得可见性，并实时扫描潜在的安全违规行为。

实施全面监控还可以创建审计跟踪，有助于识别潜在漏洞、检测利用尝试并确保您的代理系统免受新兴攻击。

### 为什么模型对齐还不够

我们的研究结果表明，即使是最先进的对齐模型也容易受到这些攻击。在实验中，我们使用了Claude 4 Opus，这是一个非常新近、高度对齐且安全的 AI 模型。尽管该模型经过了强大的安全训练，但仍然容易受到相对简单的即时注入攻击的操纵。同样，许多现成的即时注入检测器防御措施也无法检测到这种攻击。

该漏洞之所以持续存在，是因为代理系统的安全性从根本上来说取决于上下文和环境。虽然通用的模型对齐训练可以创建一些防护措施，但它无法预测每个部署场景或组织环境的具体安全要求。安全措施必须在系统层面实施，以补充模型层面的安全保障措施。

结论
--

在本篇博文中，我们展示了一个影响 GitHub MCP 服务器的严重漏洞，该漏洞允许攻击者通过恶意 GitHub Issue 劫持用户代理，并迫使其泄露私有代码库中的数据。该漏洞是 Invariant 用于检测恶意代理流的安全分析器首次发现的漏洞之一。

虽然我们发现的漏洞特定于 GitHub MCP，但类似的攻击在其他环境中不断出现。例如，Legit Security最近报告了GitLab Duo中的一个漏洞。

使用指定的安全扫描器（例如 Invariant 的MCP-scan和Guardrails）保护代理系统和 MCP 集成以确保大规模负责任的部署至关重要。