---
eid: aa187d5855f9
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJWwFmEAFIBLyIlGfo43nabiczrt1D6Q9zJlxkHcFQOqSicbKNFeBAicBNOEiboEYrRzZVos98Jzad5Gg/0?wx_fmt=jpeg)

人工智能时代的高级开发人员技能：利用经验获得更好的结果
===========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

介绍
==

过去几个月，我一直在个人和专业项目中尝试使用人工智能编码工具。无论是对我和我的软件工程师团队来说，这次体验都非常积极。

我们在更短的时间内取得了更好的成果，并且在许多情况下，我们的产出质量得到了显著提高。

有趣的是，这种经历与我从一些软件开发人员那里得到的反馈形成了鲜明对比，他们报告说人工智能工具对他们来说效果不佳。

我现在确信，人工智能辅助软件开发有潜力将我们的技术提升到更高的生产率。这就是为什么我认为我们的社区应该尽早接受它——但就像所有工具和实践一样，要有正确的观点和慎重的方法。

我分享这些经验和我所发现的最佳实践的动机是帮助推动更广泛的软件开发社区在人工智能应用方面的进步——即使实际上，这只是几微米的进步。

> **关于学习和生产力的注释：**正如 HackerNews 上的一些评论者正确指出的那样，人工智能也可以成为强大的学习加速器。通过要求人工智能解释概念、模式或生成的代码，开发人员（初级和高级）可以更快地加深理解。虽然这篇文章侧重于利用人工智能进行实施，但它在学习中的作用同样重要，并有助于提高整体生产力。

人工智能编码的现状
=========

我的 Twitter 推文显示，人工智能编码工具已经在特定领域引起了轰动：非专业开发人员在开发软件产品时获得了极大的乐趣。对他们来说，这些工具主要起到推动作用，让他们能够处理如果没有这些帮助他们可能从未考虑过的项目。

祝他们更加强大——见证他们的奋斗和突破之旅令人兴奋。

然而，这只是潜在用户的一部分，并且肯定不是这些工具能够提供巨大价值的唯一群体。

高级开发人员的优势
---------

我目前的结论是，尽管在这个快速发展的领域还处于初步阶段，但经验丰富的开发人员不仅可以从这项技术中受益，而且他们实际上处于利用其功能的最佳位置。

**重点是：软件工程和项目管理方面的经验和积累的专业知识——在人工智能时代可能看起来已经过时——恰恰是能够最有效地使用这些工具的原因。**

这是因为，虽然我还没有找到在人工智能辅助编码设置中这些基于 LLM 的编程代理的完美比喻，但我目前认为它们“在编程知识方面绝对是资深的，但在特定_环境中的_架构监督方面绝对是初级的”。

这意味着**需要付出一些战略性的努力才能让它们为您节省大量的工作**。

那么，还有谁比高级软件工程师更适合以正确的方式投入这一努力呢？

我们将看到，当我们处理这种新的尖端技术时，经过时间考验的传统实践和工具使我们能够最有效地运用这种新功能。

主要专业领域
======

我确定了使用人工智能辅助编码所需的三个关键专业领域：

*   **结构良好的需求**
*   **基于工具的防护栏**
*   **基于文件的关键帧**

在深入探讨这些概念之前，让我先分享一些我在项目中使用人工智能的真实例子。

我将举两类项目的例子：绿地项目和棕地项目。

对于这两个类别，我将重点关注 AI 处理整个实施或几乎处理整个实施的情况。

虽然我有时确实将 AI 用作“更好的自动完成功能”或作为一般讨论的聊天伴侣，但本文重点关注“真实情况”——AI 工具以代理模式运行并处理所有繁重工作。

为此，我目前选择的工具是Cursor，由 Anthropic 的 Claude Sonnet 3.7 模型提供支持。Cursor 提供了关键功能，可以直接编辑项目中需要更改的所有文件，并执行与软件开发过程相关的命令。

示例1：平台问题监控
----------

Cursor 和 Claude 结合我将在下面讨论的专业领域，使我能够创建并完全实现一个绿地应用程序：_平台问题监控。您可以在_https://github.com/dx-tooling/platform-problem-monitoring-core找到源代码。

该应用程序每小时连接到我们的 ELK 堆栈的 Elasticsearch 服务器，读取最新的错误消息，并向我们发送格式良好的电子邮件，总结我们 Web 平台上当前的问题状态：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJWwFmEAFIBLyIlGfo43nabrW61UqRDT8qx1Yy5ILHD7NuytWKbZsM9EbeXPHA7GZL80nNvpRvf5g/640?wx_fmt=png&from=appmsg)

  

在这种情况下，所有的实现逻辑都是由 Cursor/Claude 编写的，不需要我方进行任何手动代码干预。

这一点尤其值得注意，因为我实际上并不了解 Python。是的，凭借 25 年以上的软件开发经验，如果有必要，我可能可以编写几行可用的 Python 代码 - 但我并不真正_了解_这门语言。我缺乏肌肉记忆和对其惯例和最佳实践的深入了解。

然而，我对软件架构、工程最佳实践、系统操作以及如何打造优秀软件项目的广泛了解使开发过程非常顺利。

> **代码质量背景：** HackerNews 讨论包括对此特定 Python 项目示例中的代码质量的有效批评（例如，记录器配置、自定义配置解析、潜在的竞争条件）。这是一个公平的观点，特别是考虑到我不是 Python 专家。对于这个特定的绿地项目，我的主要目标是快速原型化并在_陌生的堆栈中实现__可行的解决方案_，优先考虑功能结果而不是惯用代码完善性或优化此特定实例中的长期可维护性。它作为一个实验，看看人工智能可以在多大程度上弥补知识差距。在我的专业领域内的棕地项目或要求更高长期可维护性的项目中，人工审查、改进和测试过程（使用后面讨论的护栏）必然要严格得多。

示例 2：流程管理 UI 集成
---------------

虽然我无法分享这个棕地示例的源代码，但它演示了一个不同但同样有价值的用例：

我有一个带有“仅限后端”进程协调功能的旧版 PHP/Symfony 应用程序 — 比如通过 cron 运行的服务类、枚举、Doctrine 实体和 CLI 命令。虽然功能齐全，但它缺少用户界面。

虽然不是绝对必要的，但拥有一个基于 Web 的流程协调功能视图将会很有价值——允许用户监控当前操作、调查故障和管理流程执行。

出于战略原因，我希望这个 UI 能够存在于我们较新的应用程序中 — — 该应用程序具有设计更好的代码库、更新的框架版本、改进的测试功能以及具有全面的动态样式指南的卓越前端架构。

任务涉及：

*   通过 HTTP API 集成旧应用程序和新应用程序
*   实现系统间的数据传输
*   创建与我们的设计系统一致的直观 UI
*   在我们的共享 Symfony 包中构建通用 API 客户端

**再一次，AI 代理实现了整个功能，而不需要我手动编写任何代码**（除了_关键帧文件_，我们将会看到）**。**

两个项目的关键见解
---------

这些例子凸显了人工智能辅助的两个明显优势：

1.  在绿地项目中，尽管不熟悉技术堆栈，我仍然可以创建一个功能性应用程序（不过，如上所述，需要专家评审才能达到生产级质量）。
2.  在棕地项目中，我更快地取得了成果——这尤其有价值，因为 UI 开发不是我的强项。

这时，“改变游戏规则”这样的术语开始变得合适，我开始认识到这项技术对个人和团队生产力的重要性。

成功实现人工智能协作的关键
=============

让我们检查一下我所采用的技术，以确保高效的 AI 编码会话能够始终如一地取得成功的结果。

如前所述，利用 AI 大幅节省时间需要一些前期投资。这与管理才华横溢的初级开发人员类似——您不能简单地告诉他们“构建 X”，然后期望获得最佳结果。您需要投入时间来为他们的成功做好准备。

结构良好的需求
-------

任何成功的 AI 编码会话的基础都是一份全面的需求文档。对于平台问题监控项目，我在开始之前创建了这个文档：REQUIREMENTS.md。

它有 371 行，内容丰富，但更重要的是，它遵循清晰的层次结构：

*   _顶层：一行代码即可完成核心要求_
*   _高级：用例和动机_
*   _中层：流程和工作机制_
*   _中级：架构、技术堆栈和约束_
*   _低级：详细的流程步骤_

低级部分将应用程序的操作分解为 12 个不同的步骤，每个步骤都有明确定义的输入、输出和副作用。

正如这种结构能够有效地指导人类开发人员一样，它也为人工智能助手提供了实现可靠结果所需的框架。

您可能认为创建此类文档需要做很多工作。您说得对。但这是取得成功的必要投资。

在这种情况下，我最喜欢的软件开发格言之一是：  
**_“六周的实施时间可以轻松为您节省两个小时的规划时间”_**

这种讽刺凸显了一个基本的事实：实施阶段是弥补规划不足的最昂贵的阶段。

我总是鼓励我的团队与产品经理一起从白板开始，而不是从键盘开始。这一原则同样适用于人工智能协作。

关于要求的另一个重要点是：我以“询问”模式启动每个 Cursor 会话，请求 AI：

1.  用自己的话总结要求
2.  制定行动计划
3.  提出澄清问题

只有在这个验证步骤之后，我才会将其切换到“代理”模式并让它开始执行。

基于工具的防护栏
--------

虽然需求决定了目的地，但基于工具的护栏确保我们采取最直接的路线到达目的地。

想想我们在开发过程中如何重视实时反馈系统。没有什么比在发布几周后通过客户服务投诉发现缺少空值检查更糟糕的了。

在开发过程中捕捉问题的静态分析工具非常有价值——对于人工智能代理来说也同样有价值。

这就是为什么我在开始 AI 会话之前优先设置全面的质量工具。我们的 Python 项目的Makefile演示了这种方法：

*   使用 black 和 isort 进行代码格式化
*   用绒布擦拭
*   使用 mypy 进行类型检查
*   使用老虎机进行安全性分析
*   综合测试套件

人工智能理解这些工具并有效地使用它们。当更改破坏类型检查时，它会自动调整其实现以保持合规性。

我还确保 AI 能够验证其工作的功能方面。对于 API 实现，我提供了 curl 命令，以便它可以直接测试其端点。观察 AI 使用和改进自己的代码是一件了不起的事情。

基于文件的关键帧
--------

尽管 AI 代理擅长创造性地解决问题，但有时我们需要限制这种创造力，尤其是在代码组织方面。这就是基于文件的关键帧发挥作用的地方。

该技术借鉴了动画工作室的工作流程，由动画大师制作关键帧（动画序列中的关键时刻），而初级动画师则填充中间帧。这种方法既能保证质量，又能优化资源利用率。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJWwFmEAFIBLyIlGfo43nabqOXCmqqau4t6bebe58Btqw6MevdibeWSXsGAURqOqnvR2McrqDdZaAw/640?wx_fmt=png&from=appmsg)

通过关键帧，动画大师可以确保一定的风格和特定动画步骤的发生，而无需亲自创建完整的动画。

### 实际应用

在使用 AI 时，我会在开始编辑之前在代码库中创建“空壳”文件。例如，在我们的棕地项目中，AI 需要实现各种组件：

*   API 端点
*   API 客户端
*   控制器类
*   Twig 模板

等等。

我没有让 AI 决定文件位置和名称，也没有在提示中指定这些详细信息，而是创建了最少的存根文件：

    <?phpdeclare(strict_types=1);namespace App\HighVolumeProcessManagement\Presentation\Service;readonly class HighVolumeProcessManagementPresentationService{}

对于控制器，我可能会包含少量必要的细节，例如路线名称：

    <?phpdeclare(strict_types=1);namespaceApp\HighVolumeProcessManagement\Presentation\Controller;useSymfony\Bundle\FrameworkBundle\Controller\AbstractController;useSymfony\Component\HttpFoundation\Response;useSymfony\Component\Routing\Attribute\Route;classHighVolumeProcessManagementControllerextendsAbstractController{    #[Route(        '/volumen-prozesse/übersicht',        name:'high_volume_process_management.presentation.controller.show_dashboard',        methods: ['GET']    )]    publicfunctionshowDashboardAction():Response    {    }}

这些存根可能看起来很小，但它们非常有效。它们为人工智能提供了有关以下方面的关键背景信息：

*   文件组织
*   命名空间结构
*   命名约定
*   代码模式

这种方法凸显了人工智能时代另一项至关重要的永恒实践：命名事物。

因为毕竟，像 Cursor 这样的工具的核心 AI 模型是大语言模型——它们处理文本，而具有意义和意图的文本对于良好的编码体验至关重要。

综合起来：一个真实的例子
============

为了展示这些原则在实践中如何协同工作，让我分享一个最近的项目，其中我应用了所有三种关键技术：结构良好的需求、基于工具的护栏和基于文件的关键帧。

该任务与我们之前的棕地示例类似：实现一个 UI 仪表板来显示来自我们平台的订阅合同信息。

以下是我用来启动这个项目的实际提示。当你阅读它时，请注意它如何融入我们的三个关键原则：**结构良好的需求**、**基于工具的防护栏**和**基于文件的关键帧**：

我需要你实现一个只读的基于 Web 的用户界面，它将以表格概览的形式显示一些现有的数据库持久数据。

这里提到的数据叫做“合同”，是我们在平台上持有的一些订阅合同信息。

该功能需要在包含多个代码库的 monorepo 中实现。对于该功能，四个代码库发挥着作用：

*   “backend-app” 中的 Symfony 5 应用程序
    
*   “janus-christophorus” 中的 Symfony 7 应用程序
    
*   “janus-christophorus” 使用的 Symfony 包，位于文件夹“janus-shared-bundle”中
    
*   “janus-christophorus” 使用的另一个 Symfony 包，位于文件夹“janus-webui-bundle”中
    

代码库的作用如下：

*   backend-app 目前保存着相关数据，但没有提供 UI 来呈现数据
    
*   janus-christophorus 旨在提供呈现数据的 UI
    
*   janus-shared-bundle 托管了 backend-app 提供的 API 端点的 API 客户端实现；janus-christophorus 利用这些客户端从 backend-app 中提取数据
    
*   janus-webui-bundle 包含适用于 janus-christophorus 的 UI 的 Living Styleguide 的 tailwind 设置、css 和 Twig 模板。
    

你现在的任务是：

*   在 backend-app 中实现所需的 API 端点，以提供要在 janus-christophorus 的 Web UI 上显示的数据；此 API 还将支持集成 API 的“演示模式”功能，这需要 backend-app 实现的测试工具层中的演示数据服务，以便在 API 客户端请求时提供虚假数据
    
*   实现一个匹配的 API 客户端，可用于从这些新的 API 端点读取数据
    
*   在 janus-christophorus 中实现一个表示层服务类，它将使用新的 API 客户端
    
*   实现表示层控制器和 Twig 模板，利用表示服务显示通过 API 集成收集的信息
    

为了准备这个实现，我在不同的代码库中创建了一些“空船体”文件。

考虑提供的合同、用户和工作提供者配置文件实体，以确定您需要从 MariaDB 数据库中提取哪些数据（或通过演示服务伪造）以便为 UI 的 API 提供有用的信息。

此外，我还提供了其他文件，例如来自样式指南、UI 导航服务等的文件。还可以将我提供的其他现有功能的文件视为指导方针和灵感。

该功能的目标是提供一个用户界面，允许快速收集系统中可用合约的概览。

重要提示：您可以而且应该使用多种工具来检查您自己的工作。

每个代码库都允许您运行质量工具，其中包含 PHPStan 检查和其他工具。您可以像这样运行它们：

cd ~/Projects/website/backend-app && /usr/bin/env bash .dxcli/dxcli.sh 质量

cd ~/Projects/website/janus-shared-bundle && /usr/bin/env bash .dxcli/dxcli.sh 质量

cd ~/Projects/website/janus-christophorus && /usr/bin/env bash .dxcli/dxcli.sh 质量

您可以像这样请求将要实现的 API 端点：

curl -H “接受：application/json” -H “内容类型：application/json” “ http://127.0.0.1/\_/janus-integration-api/membership/contracts/”

您可以像这样请求您将要实现的 Web UI：

curl http://127.0.0.1/\_jc/mitgliedschaftsverwaltung/verträge/

请制定实施计划并提出有关您的任务需要解答的任何问题。

@Contract.php @User.php @Profile.php @JoboffererProfile.php @MembershipContractsApiController.php @DemoDataService.php @AbstractJanusIntegrationApiController.php @MainNavigationPresentationService.php @ContractsDashboardController.php @contracts\_list.html.twig @ContractsDashboardPresentationService.php @services.yaml @AbstractBackendAppApiClient.php @BackendAppMembershipContractsApiClient.php @ContractApiDto.php @BackendAppMembershipContractsApiClientInterface.php @ContractsApiDto.php @NothingApiDto.php @janus-webui.css @living\_styleguide.html.twig

结论
==

通过提供结构良好的需求，通过 AI 代理可以使用的工具实施适当的护栏，并使用基于文件的“关键帧”，可以利用 AI 的强大功能，同时保持代码质量和架构完整性。

这些经过时间考验的实践，以及最重要的是**人类通过这些实践所获得的来之不易的经验**，在人工智能辅助开发的时代比以往任何时候都更有价值——而且远未过时。