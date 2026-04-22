---
eid: ed9a8fb51e21
is_stale: false
matched_chains:
- core:DGX
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:25'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKKJ8xK3SJ7x70nlqibAib9EDBWSlhys2dGXaiaG5B6TRCeJbKfCJslIJpGbt7yOCDicUn23RFKjlgKOw/0?wx_fmt=jpeg)

Claude 目前还不是高级工程师
=================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![Claude is not a senior engineer (yet)](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKKJ8xK3SJ7x70nlqibAib9EDPLCPN9lnfxTiaSmdAVic6MuGHL3f0D28rUxYgGFuPQlUkicysH7ofd4ag/640?wx_fmt=png&from=appmsg)

Opus 4.5 版本已经发布，人们对此赞不绝口。通用人工智能（AGI）即将到来！它带来了能力上的飞跃！

别误会，这确实很厉害。但经过几周在实际代码库中的试用，我觉得这种看法过于简单了。Claude 现在非常擅长组装设计精良的代码块，但创建代码块时仍然会出错。

为了证明这一点，我将举三个真实的例子：一个 Sentry 调试循环，Claude 自行运行了 90 分钟并解决了问题；一个 AWS 迁移，它在三个小时内一次性完成；以及一个 React 重构，它提出了一种会使我们的代码库变得更糟的 hack 方法。

同样的模式可以解释这三种情况。这样做也揭示了高级工程师的实际工作内容——以及为什么我们在很长一段时间内都不会受到通用人工智能（AGI）的威胁。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKKJ8xK3SJ7x70nlqibAib9EDCFJicKqefJQGyMck9OmmEBIHM5hOlXGUs5GAtjwWRD5blUUlrDN94wg/640?wx_fmt=png&from=appmsg)

优点
--

### 运行 Playwright-and-Sentry 调试循环

Claude Code 最让我印象深刻的是它能够自动调试。

我尝试将 Sentry 集成到我们的系统中。Sentry 是一项非常棒的服务，它可以详细记录代码各个部分的运行情况。这样就能轻松找出代码运行速度低于预期的原因。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKKJ8xK3SJ7x70nlqibAib9EDcKI7Ix5OTdRMYr7obpJSicbB5kF6icozksm1p5kNWOOOtXg7UfaQECrg/640?wx_fmt=png&from=appmsg)

以下是一个哨兵跟踪示例，表明我们需要优化数据库查找……

通常设置起来非常简单，但那天却出了问题。而且没有合适的调试日志，所以只能靠反复尝试来找出问题所在。我得先在前端发送一条测试消息，然后查看 Sentry 日志确认是否设置成功，再根据文档随机尝试另一种方法。真是令人沮丧又繁琐。

于是我让Claude用 Playwright 写了个小测试脚本，它可以登录我们的网站并发送聊天信息。然后我让它通过 MCP 连接到 Sentry，查找我正在调试的确切代码路径。最后，我把 Sentry 的文档给它看，让它继续尝试直到找到问题所在。

花了大约一个半小时，Claude终于搞定了。这真是太棒了！性能工程的核心流程很简单：修改代码、测试、查看跟踪日志、重复。有了这个工具，Claude 就能帮我们完成这些工作了。

（如果你感兴趣的话，问题在于 Sentry 会自动为 FastAPI 端点设置事务_，但不会为返回 StreamingResponse 的端点设置事务_。解决方法是手动编写相关代码。）

### 一晚上完成从 Modal 到 AWS ECS 的迁移

我使用Modal已经一年了，一直都很满意。它拥有_最好的_用户界面，可以按需在云端启动容器。但上周我们达到了它的性能极限，所以我不得不将我们的系统迁移到 AWS。

我想在亚马逊弹性容器服务 (ECS) 上搭建一个自动扩展的容器化工作流，因为我知道这是“正确”的做法。我之前手动配置过很多 Linux 服务器，所以知道该怎么做。但我以前从未接触过 Kubernetes 或 ECS。学习 AWS 的术语总是让我望而却步。

这次，我让 Claude 来做这件事。我给它安装了 Terraform 并授予了它`aws`命令行工具的权限。它一次性就为我们的代码创建了 Dockerfile。然后，它把这些 Dockerfile 推送到了 AWS 的容器镜像仓库，并使用命令行设置了正确的权限，最后在 Terraform 中配置了必要的 AWS ECS 配置。

而且第一次就成功了！太棒了！

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKKJ8xK3SJ7x70nlqibAib9EDbp6gvhWoJmgKYkpU8n9vgnztqK6u63aia6aC75VOiaHmCUxRIyUpvFSw/640?wx_fmt=png&from=appmsg)

这里有一些 Terraform 配置。真令人兴奋！想象一下如果手动编写这些配置该有多费劲！

这明明是个简单的任务，但我估计得花上一两天时间。我肯定会犯很多错误，还得翻阅大量的AWS文档。Claude 却轻松搞定，深夜三个小时就搞定了。

### 结论

这两个用例都太棒了！它们需要非常细致的设计和周密的考虑。它们大概都帮我节省了一天半的低价值、繁琐的工作。而且 Claude 能够追踪自身状态并持续运行，这真是太厉害了！我终于明白为什么大家对 Opus 4.5 赞不绝口了。

缺点
--

### 优秀工程师需要具备哪些素质？

我曾认识一位名叫斯威克斯的杰出工程师。斯威克斯以其优秀的代码而闻名。人们私下议论纷纷，说我雇主公司使用 OCaml 编程的许多范式都是他一手创造的。

斯威克斯并非神明。他写的代码和我们一样，都是些普通的、容易出错的代码。他之所以擅长编程，是因为他是个园丁。每次走进他的代码库，他都会拿起剪刀，修剪掉一些零散的代码。久而久之，他一遍又一遍地重写每一行代码，最终只保留了那些完美抽象的本质功能。

Sweeks 真是我的灵感来源。所以，每当我修改代码库时，我都会问自己，这是否是最优雅的解决方案。如果不是，我会重写代码，直到它达到最佳状态。临时拼凑一个蹩脚的修复方案可能只需要五分钟；而修复修改后的所有代码可能需要三十分钟。但除非时间紧迫，否则我总是会选择后者。

我之所以提起这件事，是因为它体现了高级工程师工作的缩影。高级工程师能够发现那些不易察觉的改进之处，并迅速付诸实施。他们能够识别出那些虽然初期投入巨大但未来收益巨大的变革，并会竭尽全力推动这些变革的实施。

Opus 不是高级工程师。

### Claude 尝试编写 React，但失败了。

我最近在写一些非常糟糕的 React 代码。（事实上，之所以糟糕，是因为我圣诞节期间随性而写，而且没有好好清理就发布了。）

我们有两个组件，它们都需要访问相同的数据：组件 A 有一个“键”，组件 B 有一个“ID”。我们有以下数据结构：

`keyIdPairs: [(key, id)] // a list of tuples   idToData: Map<id, data>`

我们问题的核心在于组件 A`data`也需要按需查找。该怎么办？

我们这位白痴天才Claude提出了一种线性查找法：

`// Scan the list to find the matching id   id = keyIdPairs.find(pair => pair.key == key).id   data = idToData.get(id)`

但结合上下文来看，这显然是荒谬的。我知道这一点，`key`而且`id`它来自同一个上游源。因此，正确的解决方案是让上游源也向`id`包含该参数的代码传递参数`key`，以便它进行快速查找。\*

如果把纯粹的数据问题交给 Claude，它能给出正确的解决方案。但在我们的实际代码库中，它就束手无策了。它无法在一堆糟糕的 React 代码中找到真正的数据问题。如果我放任它胡乱运行，只会让我们的前端代码库变得更糟。

Claude 需要好的乐高积木
---------------

如今，我觉得Claude是个非常聪明的孩子——一个喜欢拼乐高积木的孩子。良好的基础设施和抽象概念就像是乐高积木。它们越大越好，你能做的事情就越多。

当我给它配置 Sentry 时，我可以把它放在循环里运行。当我给它配置 Terraform 并让它在 AWS CLI 上自由操作时，它也能成功，因为 Terraform 对云计算资源提供了一个优秀的抽象层。

但是，当没有好的抽象时——就像我们复杂的 React 代码一样——Claude 就会迷失方向，无法自救。

格兰特·斯莱顿说得非常好：

> 显然，这只是一个非常粗略的类比，只是对概念的一个粗略概括，  
>   
> 但总体思路是，LLM 不擅长在概念图中做出清晰的划分。
> 
> ——格兰特·斯莱顿（@GrantSlatton）2025年12月27日

由于 Claude 无法_创建_优秀的抽象层，它的能力受限于你提供的代码块的质量。不要抱有任何幻想，Claude 无法复制 Sentry、Terraform 和 Playwright。这些都是极其复杂且设计精良的代码。正因为 Claude 自身无法创建优秀的抽象层，所以仅凭 Claude 所能做的事情也是有限的。尽管 X 上的每个人都认为你可以凭感觉编写所有软件，但我认为事实恰恰相反：优秀的抽象层和精心设计的底层架构的价值从未如此之高。

如果非要用一句话概括我对 Claude 的批评，那就是：Claude 没有灵魂。它什么都不想要。它当然也不渴望创造美好的事物。所以它无法提供好的解决方案。它不会在没有优雅抽象的地方编写优雅的抽象；它也不会精心维护代码花园。

这一切都很好！它仍然是个很棒的工具。但在它拥有灵魂之前，我们都应该冷静一些。它远不会取代所有工程师。恰恰相反，它让我们所有人变得更加重要。

  

approachwithalacrity.com