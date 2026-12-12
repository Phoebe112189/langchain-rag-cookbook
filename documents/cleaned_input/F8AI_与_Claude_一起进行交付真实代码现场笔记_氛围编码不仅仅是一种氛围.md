---
eid: d627c900bbde
is_stale: false
matched_chains:
- packaging:ASE
- fsd:特斯拉
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLSyCcJSJuj7rAiahga07Fo6lpicVQh6kUpgiafFLiaEsPbK4MlIxA036IPLzVLjbtBarfAVjE0p69PlA/0?wx_fmt=jpeg)

与 Claude 一起进行交付真实代码现场笔记：氛围编码不仅仅是一种氛围
====================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![闪光物质——杰克逊·波洛克](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLSyCcJSJuj7rAiahga07Fo6qjVvSmlSRm3axulFuMPicuuK66V4dz3zJcExgcuzkCuGEoy1uVZU6ibg/640?wx_fmt=jpeg&from=appmsg)闪光物质——杰克逊·波洛克

> 您可以阅读我在准备这篇文章草稿时与 ChatGPT 的对话。
> 
> 对相关 HN 帖子的评论和讨论。

不妨将这篇文章视为你探索全新软件构建方式的指南。读完之后，你不仅会理解 AI 辅助开发如何运作，还会理解其背后的真正原因。

  

### 以下是你将要学习的内容

  

首先，我们将探索如何真正实现 10 倍生产力提升——不是通过魔法，而是通过刻意练习来放大人工智能的优势，同时弥补其弱点。

  

接下来，我将带您了解Julep在Claude 的帮助下每天交付生产代码所使用的基础设施。您将看到我们的`CLAUDE.md`模板、提交策略和防护措施。

  

最重要的是，你会明白为什么编写自己的测试仍然绝对神圣，即使在人工智能时代也是如此。这一条原则就能让你免去许多深夜调试的烦恼。

> **核心见解如下：**良好的开发实践并非锦上添花，而是 AI 能够增强你的能力，避免你的项目陷入混乱。研究证实了这一点。1采用严格实践的团队部署频率高出 46 倍，从提交到部署的速度快 440 倍。如果再加上强大的 AI 助手，这种效果会更加显著。

这篇文章存在的原因：从模因到方法
----------------

  

让我带你回顾这一切的起源。2 Andrej _Karpathy_ 3在推特上发布了关于“氛围编码”的想法——让人工智能在你感受氛围的同时为你编写代码。开发者社区一片欢笑。这听起来像是开发者的终极幻想：放松一下，喝杯咖啡，让机器来做事。

  

![“氛围编码”的诞生](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLSyCcJSJuj7rAiahga07Fo60RmjRpOicvCUZKCbpbia0Uxib7icrgPSNLcPvNUl6fiavxibibwgIN80jkmRA/640?wx_fmt=png&from=appmsg)“氛围编码”的诞生

  

然后，_Anthropic_ 发布了 Sonnet 3.7 和 Claude Code，意想不到的事情发生了。这个笑话不再好笑，因为它开始变得……可能了？当然，我们值得信赖的朋友Cursor已经存在一段时间了，但这个新界面终于感觉像_真正的 Vibe 编码了_。

  

在Julep，我们构建 AI 工作流编排系统。我们的后端积累了多年的决策、模式以及偶尔出现的技术债务。我们竭尽全力保持代码质量，并为自己准备了充足的文档。

  

然而，代码的规模庞大，以及代码不同部分_为何如此组织的历史背景，即使是优秀的工程师也需要数周时间才能理解。_

> 如果在使用 Claude 时没有适当的保护，你基本上就是在和一个过于热切的实习生玩打地鼠游戏。

理解氛围编码
------

![“请修复”](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLSyCcJSJuj7rAiahga07Fo6xIDQz7Vx9hABq2QtC8OtJ9VlvgoMkAfFf4ice73Wu1uDQK4jMm1yNuw/640?wx_fmt=png&from=appmsg)“请修复”

4 _Steve Yegge_在一篇标题略带戏剧性的文章《初级开发人员之死》中，巧妙地创造了_“CHOP”_ （面向聊天的编程）一词。它完美而毫无废话地描述了使用 Claude 编写代码的感觉。

  

把传统的编程想象成雕刻大理石。你从一块空白的大理石开始，然后小心翼翼地逐行、逐个功能地雕刻。每一笔都经过深思熟虑，每一个决定都由你决定。这个过程令人满意，但进展缓慢。

  

氛围编码更像是指挥一支管弦乐队。你并非演奏所有乐器——而是指挥、塑造、引导。AI 提供了原始的音乐天赋，但如果没有你的视觉，它就只是噪音而已。

  

进行氛围编码时，你可以采取三种不同的姿势，每种姿势适合开发周期的不同阶段：

  

1.  **AI 作为初稿撰写者**：AI 负责生成初步实现，而您则专注于架构和设计。这就像拥有一位能够以思维速度打字的初级开发人员，但需要持续的指导。非常适合样板代码、CRUD 操作和标准模式。
    
2.  **AI 结对编程**：这是大多数开发工作的最佳状态。你们积极合作，交流想法。AI 提出方案，你进行改进。你勾勒轮廓，AI 填充细节。这就像和一个读过所有编程书籍但从未真正交付过代码的人结对编程。
    
3.  **AI 作为验证者**：有时你编写代码时需要进行完整性检查。AI 会检查代码中的错误，提出改进建议，并发现你可能遗漏的模式。你可以把它想象成一位博览群书、永不疲倦或烦躁的代码审查员。
    
      
    

> 你不是在精心设计每行代码，而是在审查、改进、指导。但——这一点怎么强调也不为过——你仍然是架构师。克劳德是你的实习生，他知识渊博，但对你的具体系统、你的用户、你的业务逻辑却一无所知。

氛围编码的三种模式：一个实用框架
----------------

  

经过数月的实验和多次生产事故，我最终确定了三种不同的运营模式。每种模式都有各自的节奏、各自的防护措施和各自的用例。

###   

### 模式一：_游乐场_

![打火机油](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLSyCcJSJuj7rAiahga07Fo6lkYXJcAibP5zHGNGm5Ihy6wsp1hXGKWO9EicvJBUZEzsgUgEYiaqhRkEA/640?wx_fmt=png&from=appmsg)打火机油

**何时使用**：周末黑客攻击、个人脚本、概念验证以及那些使编程变得有趣的“我想知道......”时刻。

  

在_Playground 模式_下，你可以拥抱混乱。Claude 负责编写 80-90% 的代码，你只需提供必要的指导，确保一切按计划进行。这感觉自由自在，又略带一丝恐惧。_专业提示：_查看claude-composer，开启完整的 YOLO 模式。

  

Playground 模式是这样的：你有一个脚本想法，可以分析你的 Spotify 历史记录。你打开 Claude，用简单的英语描述你想要的功能，然后看着它生成完整的解决方案。没有`CLAUDE.md`文件，没有仔细的提示——只有原始的、未经过滤的 AI 编写的代码。

  

Playground 模式的魅力在于它的速度。几分钟内，你就能从创意变成可运行的原型。但危险在于，这种“牛仔”式的编码风格绝对不适合任何重要的事情。最好只用它来做实验，千万别用它来生产。相信我，虽然有些牛人鼓吹相反的做法，但良好的工程原则仍然重要，而且现在比以往任何时候都重要。

###   

### 模式二：_结对编程_

![编译](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLSyCcJSJuj7rAiahga07Fo6frG2FfMF195M7ibUlcVIKMBgMpcVq39f3IFutmPhP9XiamBewvnQ0xdQ/640?wx_fmt=other&from=appmsg)编译

**何时使用：**_代码行数约 5,000 行_以下的项目、有真实用户的附带项目、演示（您不想破坏）或大型系统中范围明确的小型服务。

  

这就是氛围编码 (vibe-coding) 大放异彩的地方。你需要结构化，但又不能过于繁琐，以免拖慢你的速度。这里的关键创新在于`CLAUDE.md`文件——Claude 在调用时会自动读取的自定义文档。摘自 Anthropic 的Claude 代码最佳实践：

> `CLAUDE.md`是一个特殊文件，Claude 在开始对话时会自动将其拉入上下文中：
> 
> *   常用 bash 命令
>     
>       
>     
> *   核心文件和实用函数
>     
>       
>     
> *   代码风格指南
>     
>       
>     
> *   测试说明
>     
>       
>     
> *   存储库礼仪（例如，分支命名、合并与变基等）
>     
>       
>     
> *   您希望克劳德记住的其他信息

你无需反复解释项目的约定，只需将它们记录一次即可。以下是最近一个业余项目中的真实示例：

  

    ## Project: Analytics Dashboard  This is a Next.js dashboard for visualizing user analytic:  ### Architecture Decisions  - Server Components by default, Client Components only when necessary  - tRPC for type-safe API calls  - Prisma for database access with explicit select statements  - Tailwind for styling (no custom CSS files)  ### Code Style  - Formatting: Prettier with 100-char lines  - Imports: sorted with simple-import-sort  - Components: Pascal case, co-located with their tests  - Hooks: always prefix with 'use'  ### Patterns to Follow  - Data fetching happens in Server Components  - Client Components receive data as props  - Use Zod schemas for all external data  - Error boundaries around every data display component  ### What NOT to Do  - Don't use useEffect for data fetching  - Don't create global state without explicit approval  - Don't bypass TypeScript with 'any' types  

  

在这样的环境下，Claude 的效率显著提升。这就像每天向新员工解释你的项目和让他们读一遍入职文档之间的区别一样。

  

但_结对编程模式_需要的不仅仅是文档。你需要用我称之为“锚点注释”的东西来积极引导人工智能——这些注释就像面包屑一样，可以防止克劳德迷失方向：

  

    // AIDEV-NOTE: This component uses virtual scrolling for performance  // See: https://tanstack.com/virtual/latest  // Don't convert to regular mapping—we handle 10k+ items  exportfunctionDataTable({ items }: DataTableProps) {  // Claude, when you edit this, maintain the virtual scrolling    ...  }  

  

这些注释有双重用途：它们引导人工智能，并为人类记录你的代码。这种文档对人类来说，是双向的。这类“锚点注释”与普通注释之间的**关键区别在于：这些注释是由 Claude 自己**_编写_、_维护_并_使用的_。以下是我们项目 CLAUDE.md中的一个_实际代码片段_：

  

    ## Anchor comments  Add specially formatted comments throughout the codebase, where appropriate, for yourself as inline knowledge that can be easily `grep`ped for.  ### Guidelines:  - Use `AIDEV-NOTE:`, `AIDEV-TODO:`, or `AIDEV-QUESTION:` (all-caps prefix) for comments aimed at AI and developers.  - Keep them concise (≤ 120 chars).  -**Important:** Before scanning files, always first try to **locate existing anchors**`AIDEV-*` in relevant subdirectories.  -**Update relevant anchors** when modifying associated code.  -**Do not remove `AIDEV-NOTE`s** without explicit human instruction.  Example:  # AIDEV-NOTE: perf-hot-path; avoid extra allocations (see ADR-24)  async def render_feed(...):      ...  

###   

### 模式 3：_生产/Monorepo 规模_

![阅读手册](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLSyCcJSJuj7rAiahga07Fo6y9liaiaQSvEU4VGPAMXyrB3FXl8SMiaar3As6y5KPNy8zsK8d1pFWCMmA/640?wx_fmt=other&from=appmsg)阅读手册

**何时使用**：大型代码库、具有真实用户的系统以及任何因错误而造成金钱或声誉损失的情况。

  

Claude 可以生成大量代码，但将其集成到复杂的系统中需要精心编排。

  

首先我要声明一个重要问题：**这种规模的氛围编码目前还不能很好地扩展**。我确实看到这些系统在处理更大的代码库方面取得了显著的进步，_但_为了使它们有效运行，需要付出巨大的努力来帮助它们导航、理解并_安全地_进行攻击，而不会迷失在迷宫中。一般来说，最好将它们划分为单独的服务，并尽可能划分为5个子模块。

良好的工程实践是一条普遍原则，适用于大型项目，无论是否采用氛围编码。例如，在生产规模下，边界至关重要。每个集成点都需要明确的文档：

  

    # AIDEV-NOTE: API Contract Boundary - v2.3.1  # ANY changes require version bump and migration plan  # See: docs/api-versioning.md  @router.get("/users/{user_id}/feed")  asyncdefget_user_feed(user_id: UUID) -> FeedResponse:# Claude: the response shape here is sacred  # Changes break real apps in production      ...  

  

如果没有这些界限，Claude 会很乐意“改进”你的 API，导致生产环境中的每个客户端都崩溃。总之：大型项目_绝对_应该开始部分采用氛围编码，并采用能够增强体验的方法，但不要指望现在就能可靠地实现大型功能。（截至_2025 年 6 月 7 日 / AI 时代_）

  

基础设施：人工智能可持续发展的基础
-----------------

### `   `

### `CLAUDE.md`：您的唯一真相来源

  

让我明确一点：`CLAUDE.md`这不是可选的文档。你花在更新上的每一分钟，都意味着以后可以节省一小时的清理时间。

  

将其视为`CLAUDE.md`代码库的宪法。它确立了代码编写方式、系统交互方式以及应遵循或避免的模式的基本规则。投资于团队技能和能力培养的组织会获得更好的结果——而您的`CLAUDE.md`投资正是体现在文档中的。

  

这是我们生产`CLAUDE.md`结构的精简版本，经过数千次 AI 辅助提交的完善：

  

    # `CLAUDE.md` - Julep Backend Service  ## The Golden Rule  When unsure about implementation details, ALWAYS ask the developer.  ## Project Context  Julep enables developers to build stateful AI agents using declarative  workflows.  ## Critical Architecture Decisions  ### Why Temporal?  We use Temporal for workflow orchestration because:  1. Workflows can run for days/weeks with perfect reliability  2. Automatic recovery from any failure point  ### Why PostgreSQL + pgvector?  1. ACID compliance for workflow state (can't lose user data)  2. Vector similarity search for agent memory  ### Why TypeSpec?  Single source of truth for API definitions:  - OpenAPI specs  - TypeScript/Python clients  - Validation schemas  ## Code Style and Patterns  ### Anchor comments  Add specially formatted comments throughout the codebase, where appropriate, for yourself as inline knowledge that can be easily `grep`ped for.  ### Guidelines:  - Use `AIDEV-NOTE:`, `AIDEV-TODO:`, or `AIDEV-QUESTION:` (all-caps prefix) for comments aimed at AI and developers.  -**Important:** Before scanning files, always first try to **grep for existing anchors**`AIDEV-*` in relevant subdirectories.  -**Update relevant anchors** when modifying associated code.  -**Do not remove `AIDEV-NOTE`s** without explicit human instruction.  - Make sure to add relevant anchor comments, whenever a file or piece of code is:    * too complex, or    * very important, or    * confusing, or    * could have a bug  ## Domain Glossary (Claude, learn these!)  -**Agent**: AI entity with memory, tools, and defined behavior  -**Task**: Workflow definition composed of steps (NOT a Celery task)  -**Execution**: Running instance of a task  -**Tool**: Function an agent can call (browser, API, etc.)  -**Session**: Conversation context with memory  -**Entry**: Single interaction within a session  ## What AI Must NEVER Do  1.**Never modify test files** - Tests encode human intent  2.**Never change API contracts** - Breaks real applications  3.**Never alter migration files** - Data loss risk  4.**Never commit secrets** - Use environment variables  5.**Never assume business logic** - Always ask  6.**Never remove AIDEV- comments** - They're there for a reason  Remember: We optimize for maintainability over cleverness.  When in doubt, choose the boring solution.  

  

这份文档将成为您和 Claude 之间的共享上下文。这就像在整个编码过程中，一位资深开发人员一直在 Claude 耳边低声指导。

###   

### 锚点评论：规模化的面包屑

  

随着代码库的增长，`CLAUDE.md`单靠代码是不够的。你需要内联指导——我称之为锚点注释。它们充当局部上下文，防止 AI 做出局部错误的决策。

  

把你的代码库想象成一座城市，锚点注释就像路标一样。没有它们，即使是聪明的访客也会迷路。以下是我们如何有效地使用它们：

  

    # AIDEV-NOTE: Critical performance path - this serves 100k req/sec  # DO NOT add database queries here  defget_user_feed(user_id: UUID, cached_data: FeedCache) -> List[FeedItem]:# We need to avoid mutating the cached data      items = cached_data.items[:]  # AIDEV-TODO: Implement pagination (ticket: FEED-123)  # Need cursor-based pagination for infinite scroll  # AIDEV-QUESTION: Why do we filter private items here instead of in cache?  # AIDEV-ANSWER: Historical context: Privacy rules can change between cache updates      filtered = [item for item in items if user_has_access(user_id, item)]  return filtered  

  

这些评论创建了一个叙述，可以帮助人工智能和人类不仅理解代码的作用，还可以理解为什么这样做。

###   

### 用于 AI 开发的 Git 工作流

  

AI辅助开发最容易被低估的方面之一是它如何改变你的git工作流程。现在，你正在以极快的速度生成代码，如果你不小心，这可能会很快污染你的git历史记录。

它实际上只适用于非常大的代码库，因为它_不是_一个非常简单的工具，但我建议使用git worktrees为 AI 实验创建隔离的环境：

  

    # Create an AI playground without polluting main  git worktree add ../ai-experiments/cool-feature -b ai/cool-feature  # Let Claude go wild in the isolated worktree  cd ../ai-experiments/cool-feature  # ... lots of experimental commits ...  # Cherry-pick the good stuff back to main  cd ../main-repo  git cherry-pick abc123  # Just the commits that worked  # Clean up when done  git worktree remove ../ai-experiments/cool-feature  

> **专业提示**：阅读有关如何使用工作树的信息，并查看这个漂亮的`wt`工具。

  

这种方法可以让你获得两全其美的效果：Claude 可以自由地进行实验，同时你的主分支历史保持干净且有意义。

  

对于提交消息，我们已经对标记 AI 辅助提交进行了标准化：

  

    feat: implement user feed caching [AI]  - Add Redis-based cache for user feeds  - Implement cache warming on user login  - Add metrics for cache hit rate  AI-assisted: core logic generated, tests human-written  

  

这种透明度有助于代码审查——审查人员知道要特别注意 AI 生成的代码。

  

神圣规则：人类编写测试
-----------

  

现在我们来谈谈AI辅助开发中最重要的原则。它非常重要，我将以多种方式重复，直到它深深地印在你的脑海里：

**永远不要让人工智能写你的测试。**

  

测试不仅仅是验证其他代码是否正常工作的代码。测试是可执行的规范。它们编码了您的实际意图、您的边缘情况以及您对问题域的理解。高性能代码在速度和稳定性方面都表现出色——两者之间无需权衡。测试是您实现两者的途径。

  

![提防…](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLSyCcJSJuj7rAiahga07Fo67iaJwT68lep4ibK0h6RGl8r1U3RWeGDsgewz1FJE2yz3cMmjZLq5oIKw/640?wx_fmt=png&from=appmsg)提防…

  

让我用一个例子来说明为什么这很重要。假设我们要求 Claude 实现一个速率限制器：

  

    classRateLimiter:def__init__(self, max_requests: int, window_seconds: int):        self.max_requests = max_requests          self.window_seconds = window_seconds          self.requests = defaultdict(list)  defis_allowed(self, user_id: str) -> bool:        now = time.time()          user_requests = self.requests[user_id]  # Clean old requests          self.requests[user_id] = [              req_time for req_time in user_requests  if now - req_time < self.window_seconds          ]  iflen(self.requests[user_id]) < self.max_requests:              self.requests[user_id].append(now)  returnTruereturnFalse

  

看起来很合理，对吧？Claude 甚至还生成了测试：

  

    deftest_rate_limiter():    limiter = RateLimiter(max_requests=3, window_seconds=60)  assert limiter.is_allowed("user1") == Trueassert limiter.is_allowed("user1") == Trueassert limiter.is_allowed("user1") == Trueassert limiter.is_allowed("user1") == False# Limit reached  

  

但 Claude 的测试忽略了一点——只有真正了解业务需求的人才会测试：Claude 的实现存在内存泄漏。用户调用 API 一次后就再也没有返回，他们的数据永远留在内存中。AI 生成的测试虽然检查了快乐路径，但却忽略了这个关键的生产问题。

  

![最佳的 Vibe 编码](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLSyCcJSJuj7rAiahga07Fo6Cn19uh5EuHKI54cicwbj8icDxzGia1WRkRJFWmZxkYTz62ShPz5EPW8hg/640?wx_fmt=png&from=appmsg)最佳的 Vibe 编码

  

这就是人类编写测试的原因。我们了解上下文、生产环境以及重要的边缘情况。在 Julep，我们的规则是绝对的：

  

    ## Testing Discipline  | What | AI CAN Do | AI MUST NOT Do |  |------|-----------|----------------|  | Implementation | Generate business logic | Touch test files |  | Test Planning | Suggest test scenarios | Write test code |  | Debugging | Analyze test failures | Modify test expectations |  If an AI tool touches a test file, the PR gets rejected. No exceptions.  

  

你的测试就是你的规范。它们是你的安全网。它们是你修复的每一个错误和发现的每一个边缘情况的编码智慧。请用心守护它们。

  

不溺亡的扩展：代币经济学和上下文管理
------------------

  

人工智能辅助开发中最违反直觉的教训之一是，为了节省代币而吝惜上下文信息实际上会让你付出更多代价。这就像为了省油只加一半油一样——最终你只会跑更多趟加油站。

  

标记预算很重要。提供重点提示，减少 diff 长度，并通过提前总结意图来避免文件膨胀。但“重点”并不意味着“最小化”，而是意味着“相关且完整”。

  

让我向你展示一下饥饿提示的虚假经济：

**饥饿提示尝试：**

    "Add caching to the user endpoint"  

**克劳德的回应：**实现缓存……但是：

  

*   使用内存缓存（不适用于多台服务器）
    
      
    
*   无缓存失效策略
    
      
    
*   没有指标或监控
    
      
    
*   没有考虑缓存踩踏
    
      
    

**结果：**又进行了 3 轮修复，_花费了 4 倍的代币_。

  

**适当的、富有上下文的提示：**

    Add Redis caching to the GET /users/{id} endpoint.  Context:  - This endpoint serves 50k requests/minute  - We run 12 API servers behind a load balancer  - User data changes infrequently (few times per day)  - We already have Redis at cache.redis.internal:6379  - Use our standard cache key pattern: "user:v1:{id}"  - Include cache hit/miss metrics (we use Prometheus)  - Implement cache-aside pattern with 1 hour TTL  - Handle cache stampede with probabilistic early expiration  See our caching guide: docs/patterns/caching.md  

  

教训是什么？提前加载上下文，避免迭代循环。把代币想象成投资于好的工具——前期投入最终会获得数倍的回报。

  

事实上，我建议所有项目都应该定期要求 Claude 查看代码库更改，并添加上下文`CLAUDE.md`

###   

### 新鲜会议和心智模型

  

还有另一种违反直觉的做法：针对不同的任务使用新的 Claude 会话。保留一个长时间运行的对话很诱人，但这会导致上下文污染。

  

可以这样想：你不会在切完生鸡肉后用同一块砧板切蔬菜。同样，在讨论完前端样式后，也不要用同一个 Claude 会话进行数据库迁移。上下文会以微妙的方式渗透进来。

  

我们的规则：一个任务，一个环节。任务完成后，重新开始。这能让克劳德的“心智模型”保持清晰和专注。

  

案例研究：生产过程中的交付结构化错误
------------------

  

让我带你了解一下我们在 Julep 做的一个真正的重构，它展示了生产级的氛围编码。我们需要用一个覆盖 500 多个端点的结构化错误层级结构来取代临时的错误处理机制。

**人类的决定（原因）：**

  

首先，我们必须确定错误分类法。这纯粹是架构工作——Claude 无法做出这些决定，因为这需要我们理解我们的业务、用户和运营需求：

  

    # SPEC.md - Error Hierarchy Design (Human-Written)  ## Error Philosophy  - Client errors (4xx) must include actionable feedback  - System errors (5xx) must include trace IDs for debugging  - All errors must be JSON-serializable  - Error codes must be stable (clients depend on them)  ## Hierarchy  BaseError  ├── ClientError (4xx)  │   ├── ValidationError  │   │   ├── SchemaValidationError - Request doesn't match schema  │   │   ├── BusinessRuleError - Valid schema, invalid business logic  │   │   └── RateLimitError - Too many requests  │   └── AuthError  │       ├── AuthenticationError - Who are you?  │       └── AuthorizationError - You can't do that  └── SystemError (5xx)      ├── DatabaseError - Connection, timeout, deadlock      ├── ExternalServiceError - APIs, webhooks failing      └── InfrastructureError - Disk full, OOM, etc.  ## Error Response Format  {    "error": {      "code": "VALIDATION_FAILED",     // Stable code for clients      "message": "Email already exists", // Human-readable      "details": { ... },               // Structured data      "trace_id": "abc-123-def"         // For debugging    }  }  

**人工智能执行（方法）：**

  

在规范明确之后，我们让 Claude 进行机械重构：

  

    ### Prompt to Claude:  Refactor our error handling to match SPEC.md.  Current state:  - raise ValueError("Invalid email")  - return {"error": "Something went wrong"}, 500  Target state:  - Use error hierarchy from SPEC.md  - Include proper error codes  - Add trace_id to all 5xx errors  Start with the auth module. Show me the plan before implementing.  

  

克劳德的计划很周全：

  

    1. Create error hierarchy in `common/errors.py`  2. Create error response formatter  3. Update each module systematically  4. Add error handling middleware  

  

Claude 能够处理查找和更新 500 多个错误站点的繁琐工作，而我们则专注于审查：

  

    # Before (Claude found these patterns):  ifnot user:  raise Exception("User not found")  # After (Claude's refactoring):  ifnot user:  raise AuthenticationError(          message="User not found",          code="USER_NOT_FOUND",          details={"identifier": email}      )  

> 结合我们精心编写的`CLAUDE.md`文件、细致的文档、定期更新的锚点评论和清晰的说明，结果如下：
> 
> *   时间：4 小时而不是 2 天
>     
>       
>     
> *   覆盖范围：所有 500 多个错误站点均已更新
>     
>       
>     

人工智能时代的领导力与文化
-------------

  

作为一名高级工程师，你的角色已经发生了根本性的转变。你不再只是编写代码——你还要整理知识、设定界限，并教导人类和人工智能系统如何有效地工作。

  

精益管理和持续交付实践有助于提高软件交付性能，从而提高组织绩效——这包括如何管理人工智能协作。

###   

### 新的入职检查清单

  

新开发者加入我们的团队时，会获得两条入职培训路径：一条是面向人类开发者的培训，一条是面向 AI 开发者的培训。以下是我们的综合清单：

**第一周：基础**

    □ Read team `CLAUDE.md` files (start with root, then service-specific)  □ Set up development environment  □ Make first PR (human-written, no AI)  

**第 2 周：引导式 AI 协作**

    □ Set up Claude with team templates  □ Complete "toy problem" with AI assistance  □ Practice prompt patterns  □ Create first AI-assisted PR (with supervision)  

**第3周：独立工作**

    □ Ship first significant AI-assisted feature  □ Write tests for another developer's AI output  □ Lead one code review session  

###   

### 建立透明的文化

  

一项至关重要的文化转变：规范 AI 辅助的披露。我们并非试图隐瞒我们使用 AI 的事实，而是试图以负责任的方式使用它。每条包含 AI 工作的提交消息都会被标记：

  

    # Our .gitmessage template  # feat/fix/docs: <description> [AI]?  #  # [AI] - Significant AI assistance (>50% generated)  # [AI-minor] - Minor AI assistance (<50% generated)  # [AI-review] - AI used for code review only  #   # Example:  # feat: add Redis caching to user service [AI]  #  # AI generated the cache implementation and Redis client setup.  # I designed the cache key structure and wrote all tests.  # Manually verified cache invalidation logic works correctly.  

  

这种透明度有多种目的：

  

1.  审稿人知道要格外注意
    
      
    
2.  未来的调试者了解代码的来源
    
      
    
3.  没有人会因为使用现有工具而感到羞耻
    
      
    

创建一个让开发人员可以有效利用人工智能而无所畏惧或感到羞耻的环境是构建高效文化的一部分。

  

克劳德绝对不能碰的东西（刻在石头上）
------------------

  

让我们清晰地界定界限。这些不是建议，而是诫命。违反这些，后果自负。

###   

### 永不触碰的神圣名单

**❌ 测试文件**

    # This is SACRED GROUND  # No AI shall pass  deftest_critical_business_logic():"""This test encodes $10M worth of domain knowledge"""pass

  

测试编码了人类的理解。它们是你的安全网，你的规范，你积累的智慧。Claude 编写测试时，只是验证代码是否执行了它应该执行的操作，而不是它应该执行的操作。

**❌ 数据库迁移**

    -- migrations/2024_01_15_restructure_users.sql  -- DO NOT LET AI TOUCH THIS  -- One wrong move = data loss = career loss  ALTERTABLEusersADDCOLUMN subscription_tier VARCHAR(20);  UPDATEusersSET subscription_tier = 'free'WHERE subscription_tier ISNULL;  ALTERTABLEusersALTERCOLUMN subscription_tier SETNOTNULL;  

  

迁移在生产环境中是不可逆的。迁移需要了解数据模式、部署时机和回滚策略，而这些都是人工智能无法掌握的。

**❌ 安全关键代码**

    # auth/jwt_validator.py  # HUMAN EYES ONLY - Security boundary  defvalidate_token(token: str) -> Optional[UserClaims]:# Every line here has been security-reviewed  # Changes require security team approval  # AI suggestions actively dangerous here  

**❌ 无版本控制的 API 契约**

    # openapi.yaml  # Breaking this = breaking every client  # AI doesn't understand mobile app release cycles  paths:/api/v1/users/{id}:get:responses:200:schema:$ref:'#/definitions/UserResponse'# FROZEN until v2  

**❌ 配置和机密**

    # config/production.py  DATABASE_URL = os.environ["DATABASE_URL"]  # Never hardcode  STRIPE_SECRET_KEY = os.environ["STRIPE_SECRET_KEY"]  # Obviously  FEATURE_FLAGS = {  "new_pricing": False,  # Requires product decision  }  

###   

### 人工智能错误的层次

  

并非所有人工智能的错误都是一样的。我们将其分类如下：

**第一级：烦人但无害**

*   格式错误（你的 linter 会发现它）
    
      
    
*   详细代码（稍后重构）
    
      
    
*   次优算法（配置文件将会揭示）

**第二级：修复成本高昂**

*   破坏内部 API（需要协调）
    
      
    
*   改变既定模式（使团队困惑）
    
      
    
*   添加不必要的依赖项（膨胀）

**第三级：职业限制**

*   修改测试以使其通过
    
      
    
*   违反 API 契约
    
      
    
*   泄露机密或 PII
    
      
    
*   破坏数据迁移
    
      
    

你的防护栏应该与错误级别成正比。1级错误会给初级员工上课。3级错误会教你如何更新你的领英。

  

发展的未来：走向何方
----------

  

当我在2025年写下这篇文章时，我们正处于人工智能辅助开发的尴尬青春期。这些工具功能强大却又笨拙，就像一个刚刚进入快速成长期的青少年。但其发展轨迹清晰可见，而且正在加速。

  

良好的文档是成功实施 DevOps 功能的基础。优秀的团队会将文档视为代码，并`CLAUDE.md`以与测试套件同等严谨的方式维护文档。

  

我所看到的（大致按照到达顺序）：

*   主动人工智能无需提示即可提出改进建议
    
      
    
*   学习团队模式和偏好的人工智能
    
      
    
*   跨会话和项目的持久内存
    
      
    
*   人工智能不仅能理解文件，还能理解整个代码库

  

但即使能力不断扩展，基本原则依然不变：人类设定方向，人工智能提供杠杆。我们是工具使用者，而这些正是我们创造的最强大的工具。

底线：从这里开始，今天开始
-------------

  

如果你已经读到这里，你可能会感到既兴奋又忐忑。这才是你应该有的反应。人工智能辅助开发功能强大，但需要自律和专注。

  

这是你的行动计划：

**今天：**

1.  `CLAUDE.md`为您当前的项目创建一个
    
      
    
2.  **自己**在最粗糙的代码中添加三个锚注释
    
      
    
3.  尝试一项具有适当边界的 AI 辅助功能

**本星期：**

1.  与您的团队建立 AI 提交消息约定
    
      
    
2.  与初级开发人员一起运行 AI 辅助编码会话
    
      
    
3.  为一段 AI 生成的代码编写测试

**本月：**

1.  在采用人工智能之前/之后测量部署频率
    
      
    
2.  为常见任务创建提示模式库
    
      
    
3.  举办 AI 辅助开发团队回顾会

  

最重要的是什么？开始。从小事做起，谨慎行事，但一定要开始。掌握这种工作流程的开发人员并不一定更聪明或更有天赋——他们只是更早开始并从更多错误中吸取教训的人。

  

软件交付绩效可以预测组织绩效。在一个速度和质量决定成败的行业中，人工智能辅助并非可有可无，而是竞争的必需品。但前提是正确使用。

  

氛围编码，尽管名字听起来有点俏皮，却是一项严肃的工作。它是一种全新的软件开发思维方式，旨在增强人类的能力，而不是取代它们。掌握它，你就能以超乎想象的速度交付更优秀的软件。而忽略它，你只能眼睁睁地看着竞争对手在你还在敲着一堆样板代码的时候就把你甩在身后。

  

工具已到位，模式也已验证。唯一的问题是：你会指挥乐队，还是仍然亲自演奏每件乐器？

###   

### 准备好了吗？入门资源：

  

📄**我们经过实战检验的`CLAUDE.md`模板：**  
github.com/julep-ai/julep/blob/main/AGENTS.md

  

🤝**有疑问？在 Twitter 上关注我：** @diwanksingh

  

💬**加入讨论：**分享你自己的模式和学习成果

  

📚**推荐阅读：**

*   彼得·圣吉—— _《第五项修炼》_（2010）
    
      
    
*   _“超越 70%：最大限度地发挥人工智能辅助编码中人类 30% 的作用”_ (2025 年 3 月 13 日) – Addy Osmani
    
      
    
*   Mark Richards 和 Neal Ford – _《软件架构基础》_，第 2 版。（2025 年）
    
      
    
*   Nicole Forsgren、Jez Humble、Gene Kim -_加速：精益软件和 DevOps 的科学_

**记住**：完美是交付的敌人。从一个小项目开始，设定界限，然后不断迭代。开发的未来就在这里——只是尚未均匀分布。

  

> 成为分销的一部分。

* * *

1.  该统计数据来自 Nicole Forsgren、Jez Humble 和 Gene Kim 所著的《加速：精益软件和 DevOps 的科学》一书中的开创性研究。
    
    作者开展了一项为期四年（2014-2017）的严谨研究，调查了2000多家机构的31000多名专业人士。他们运用学术研究方法，探究了高绩效科技机构与低绩效机构之间的差异。
    
    您所询问的具体统计数据将他们研究中**表现最好的人和****表现最差的人**进行了比较：
    
    高绩效者与低绩效者：软件交付
    
    “Accelerate” 研究证明，实践比工具更重要。人工智能是一个非常强大的工具，但如果没有持续集成、自动化测试、基于主干的开发和监控等实践，你就无法看到这些乘数效应。
    
    这就是为什么我强调`CLAUDE.md`文件、人工编写的测试以及谨慎的界限。这些正是区分高绩效者和低绩效者的方法，只是适应了人工智能辅助的时代。↩︎
    

*   代码部署量增加 46 倍
    
      
    
*   部署时间缩短 440 倍
    
      
    
*   平均恢复时间快 170 倍
    
      
    
*   变更失败率降低 5 倍

3.  安德烈·卡帕西（Andrej Karpathy）是一位斯洛伐克裔加拿大计算机科学家，曾担任特斯拉人工智能和自动驾驶视觉总监。他是OpenAI的联合创始人，并曾在OpenAI工作，专注于深度学习和计算机视觉领域。
    
    https://karpathy.ai/ ↩︎
    
4.    
    

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLSyCcJSJuj7rAiahga07Fo6On5DTarYpjgoSyKpgHWictvSkibFyGmibrvMJVCavEEYv58ceH8MZUrLA/640?wx_fmt=png&from=appmsg)

↩︎

  

4\. 史蒂夫·耶格 (Steve Yegge) 是一位美国计算机程序员和博主，他通过自己的“Stevey's Drunken Blog Rants”网站撰写有关编程语言、生产力和软件文化的文章而闻名，随后是“Stevey's Blog Rants”。

https://en.wikipedia.org/wiki/Steve\_Yegge ↩︎

  

5\. 我的意思不是`git submodule`s —— 事实上，绝对不要将它们与编码助手一起使用，它们是模型的雷区。↩︎