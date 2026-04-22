---
eid: b63180d5b714
is_stale: false
matched_chains:
- packaging:ASE
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJzFcydkpGgFs5tpfWVj8uG9XbVF2BV6VDmHiaKZwY8I9JBeJEnA9NqFA/0?wx_fmt=jpeg)

我的第一周氛围编码 —— 如果你知道自己在做什么，那就太好了
==============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

by dan （underreacted.leaflet.pub）

上周，我发布了typelex 。

它可能不是一个非常“严肃”的项目，但它确实有效。它涵盖了 513 项测试，我对此非常有信心。

它也是 100% 振动编码的。

我可能手动编辑了一两行，但仅此而已。

事情是这样的

我像往常一样抱怨事情：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJvg4AuIJyNUyzKknUicUP45vicibDR57nM15trG2Cn2E29pbCbZwrByKAA/640?wx_fmt=png&from=appmsg)

然后保罗放了诱饵

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJibEuOtD5ib1zTXWqZogfSFHKRQounrJYAWZzduMQPBFHCkEV5ibyAN3ag/640?wx_fmt=png&from=appmsg)

就上下文而言，TypeSpec是一种完整的语言，具有自己的微型生态系统、LSP、格式化插件和“发射器”，它们将 TypeSpec 代码转换为具体的输出格式（例如，protobuf ）

很难说微软对它的投入程度如何。它同时给人一种超级过度设计的业余项目的感觉，可以满足某人的个人需求，但同时又非常有用。总的来说，我发现用它工作非常愉快。简而言之，它是一个可扩展的模式 DSL，所有工具（如 LSP）都已为您完成。

对我来说，这简直完美。你看，我本来就没打算为词典创建一种真正的语言。这远远超出了我的舒适区（感谢真正做到了这一点的Matt ）

然而，使用 TypeSpec 来运行基本的 Lexicon 发射器听起来在我的技能范围内。但问题是我根本不了解 TypeSpec（更不用说它的松散记录的发射器 API）。我对 Lexicon 也不是很了解。

自然，这使得它非常适合我的第一个氛围编码项目。

* * *

我一直想真正尝试一下 vibecoding。

在这个实验中，我选择了 Claude Code。我已经是 Claude 的重度用户了，所以我这样做，部分是出于对品牌的忠诚度，部分是因为它的 CLI 感觉出奇的精致（有很多精致的小细节）。

几个月前我使用 Claude 代码的经历简直糟透了——它完全忽略了我的明确指示，回避了实际要求，而且不合理。但我知道模型很快就会好起来，如果你启用“思考”并让它们迭代（通过运行测试等），它们就会特别强大。

我决定先做一些研究

* * *

### 阶段 0：你好，世界

这是我最初的提示：

> 我想探索制作一种适当的 idl 语言来编写 atproto 词典的想法。它应该编译为 atproto 词典定义（所以，json）并表达整个词典。它显然也应该禁止词典中无效的任何内容。我认为https://typespec.io/可能是一个很好的起点，但我还没有深入研究它。我希望你研究一下 typespec 的工作原理以及它是否可以达到这个目的。我希望使这个项目尽可能精简，因为我不想维护解析器或复杂的工具等。所以搭载微软项目在理论上听起来很棒。我建议你先研究一下这个问题，并在承诺任何事情之前写一个详细的计划来说明你将如何处理这个问题。但也欢迎你尝试和试验它们。

克劳德接受了提示并开始研究。

它下载了 atproto 词典规范，找到了一些关于创建自定义 typespec 发射器的文档，并编写了一份包含其计划的文档。您可以在初始提交中看到此文档。

（它建议的实施时间为 7-8 周，这很有趣，因为我们实际上在一个周末就完成了该项目。）

该计划中的某些语法不太正确，或者至少不是最好的方法，但从方向上看似乎是有意义的。

至关重要的是，Claude 提供了一个理想的输入→输出示例，我决定将其作为 TDD 的起点。我说：

> 好的，现在编写该事物的初始版本并设置集成测试等，以便您可以正确迭代。从简单的开始，然后迭代 

claude 使用一个准系统发射器和一个带有单个测试的准系统测试套件创建了项目目录，并开始努力让测试通过。最初，什么都不起作用，但它可以访问控制台日志并能够重新运行测试，最终它声称已经完成。

耶！

我尝试运行`npm test`它，结果完全崩溃了。结果发现，Claude 在某个时候放弃了`npm test`，直接开始运行 TypeSpec 编译器（并读取输出进行检查）。所以它确实让“Hello World”发射器工作了——只是不是作为测试。

它还在与使用它的示例项目相同的文件夹中开发了发射器，并且很难将两者分开。

我告诉它清理一下：

> 说实话，你的设置方式有点让人困惑。我希望你遵循其他 typespec 发射器包遵循的约定（不要乱放“demo”之类的文件）。或许你可以创建两个同级文件夹，一个包含发射器，另一个包含使用它的小型示例项目。第二个文件夹只需要包含普通的 Lexixon 定义（但在 TSP 中）和一个在输出文件夹中构建 JSON 文件的命令即可。只需将发射器的实际实现与看起来像真实项目的内容分开即可。

还有更多：

> 我仍然在根文件夹中看到一些不相关的内容，应该清理一下吗？如果你愿意，可以创建一个合适的项目自述文件。只要让它看起来随时可以发布就行了。

还有更多：

> 好的，很酷。所以我有点相信你说的，它有效，但 \`npm test\` 仍然失败了。我怎么相信你？你需要真正地运行测试，总是在更改之前运行它们，等等。 

因此几分钟后，我就得到了一些我可以运行的东西`npm test`，一个基本发射器的真实代码，甚至是一个示例输入文件。

我跑了`npm test`，它就过去了。耶！

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJlOibkl60cXrFoB7kSUbic0RB71PAOuwNrUQkBqWkRgXp1aFTNlLAsXcg/640?wx_fmt=png&from=appmsg)

当然，有一个问题，那就是这些测试完全是胡说八道。

他们根本没有运行发射器。这是其中一个测试：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJmQZbiawRGj3tYEqqStzMhibhxt4S8QI3LzbM69HXvNHBKz7L8JqfYZDA/640?wx_fmt=png&from=appmsg)

这是另一个：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJyfoLo47Yeiad10hVYfy2fnHytD4DP6K8HxqoQhmsh8XTd5tuwQXmgkg/640?wx_fmt=png&from=appmsg)

这不是我们想要测试的！

尽管可以手动运行“hello world”版本的发射器，但我需要向克劳德强调测试真实版本的重要性。

我需要给它一些结构。

* * *

### 第一阶段：适应 TDD

我们怎么知道发射器是否工作？

我们怎么知道它是否有缺陷？

我怎么知道它是否有缺陷？

验收标准是什么？

我认为，如果这个项目能够“表达”来自 atproto repo 的所有 Bluesky 和内置 AT 词典，我就可以放心地公开分享它。目前已经有几百个词典被签入。所以，如果我的“语言”足够具有表达能力，能够针对每一个词典（如预期输出），那么它可能是可行的，而且可能不是完全有缺陷的。

当然，仍然有可能它在某种程度上是有缺陷的，但仍然可以解决正确的输出，所以我需要抽查输入是否是合理的等价物。还有一种可能性是，通过硬编码或依赖意外模式，它会使发射器“过度拟合”我的输入/输出对，所以我还需要通读发射器来寻找可疑代码。

尽管如此，让发射器发出预期的 JSON 是一个很好的目标。

以下是我对克劳德说的话

> 好的，现在给你一个挑战。我已将所有词典从 atproto 存储库添加到 test/fixtures/output。你的工作是编写相应的 typelex 定义，并编写一个测试来遍历每个装置并验证 typelex 编译输出是否与签入的 JSON 匹配。你不能更改任何 json。

> 为了使这更容易，我建议像这样开始。采取一些简单的定义，例如`com.atproto.identity.defs`。在镜像目录结构中为其编写一个 typelex 文件，例如  `input/com/atproto/identity/defs.tsp`。编写一个测试，递归检查所有装置/输入子目录是否与输出匹配。然后只运行这一个测试。一旦你完成后，暂停并将控制权交给我。如果它确实有效，你的下一个工作就是逐个移植更复杂的，并在发现问题时实现缺少的功能或修复错误。 

在这个指导下，克劳德创建了一个实际上尝试运行编译器的新装置，并花了一些时间修复它。

同时使用所有词典变得非常困难（所有测试都失败了），因此我将其限制为十几个以减少噪音。

它最初通过生成进程来运行编译器，但这会在每次测试运行时留下一堆剩余文件，非常烦人。我要求它在内存中运行测试。它一开始很难做到这一点。

灵光一闪，我从 GitHub 下载了 typespec repo，并将其放在我的项目文件夹旁边。我指示 Claude 查阅其他发射器的源代码并复制它们的测试设置。

最后！

我知道每个人都已经知道这一点，但亲眼见证当它能够接触到模式并从中获得“灵感”时变得多么“聪明”还是很有力量的。我最终下载了 typespec repo（包括其网站和所有官方发射器的源代码）和 atproto 规范，并将它们并排放在本地，以便可以查阅它们。

它仍然在某些功能上感到困惑——它试图实现的 API 看起来也有点笨重。但现在我知道该怎么做了。

* * *

### 第二阶段：培养品味

我写了一个更好的提示，并在接下来的课程中继续使用：

我们正在编写一个 typespec 词典发射器。您可以在 中查阅 typespec repo（适用于 openapi 或 protobuf 或 json-schema 等现有发射器）`../typespec`，也可以`lexicons/*`在 中查阅包含所有词典的 atproto repo（带有 ）`../atproto`。您的工作是设计（！！！）最自然、最方便的 typespec -> 词典映射，使两者都感觉惯用，并通过在 中创建新的测试“场景”来逐步实现它`test/scenarios`。如有疑问，请检查其他发射器的工作方式和设计方式。不要急于一次引入一个新的用例/功能，一次移植一个场景。此时最重要的事情可能是找出词典相互引用的模式（通过 ref 和 union）。也许从 ref 开始。（我在想如果它像导入一样工作可能会很好？即强而不是通过字符串，但编译为字符串。但也许你有其他想法。）用于`npm test`运行测试。如果可以的话，请避免添加无意义的代码，并坚持在实施之前弄清楚设计。 

所有这些事情都对它处理事情的方式产生了真正的影响：

*   它开始`npm test`更频繁地做事，并且每次只专注于一件特定的事情，这防止它偏离轨道太远并迷失在自身的变化中。
    
*   API 和实现中的模式与其他发射器的做法非常接近，从而减少了出现 bug 的可能性
    
*   它开始更加“关心” API 的美学
    

让我给你一个具体的例子。以前，为了表示从一个对象到另一个对象的 AT 引用，它添加了一个`@ref`装饰器：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJxZrMPdfiaaESK12prhQhjlQqUXGlxc6EFTb8zfjtgwYc7aGV9o6F3Rg/640?wx_fmt=png&from=appmsg)

我对 TypeSpec 或 Lexicons 了解不多，但我觉得这很糟糕。这感觉与我们正在尝试做的事情背道而驰！

一定有更好的方法来做到这一点。

但同时，我也不知道正确的解决方法是什么或者如何表达它。所以现在有了我的这个新方向，克劳德开始调查：

    ⏺ I'll help you design a natural TypeSpec → Lexicon mapping. Let me start by exploring the  existing structure and understanding the patterns from other emitters and actual lexicons.⏺ Search(pattern: "**/*.ts", path: "~/p/typelex")  ⎿  Found 100 files (ctrl+o to expand)...⏺ Search(pattern: "**/*.json", path: "~/p/atproto/lexicons/app/bsky/feed")  ⎿  Found 25 files (ctrl+o to expand)⏺ Read(~/p/atproto/lexicons/app/bsky/feed/post.json)  ⎿  Read 97 lines⏺ Read(~/p/atproto/lexicons/app/bsky/feed/defs.json)  ⎿  Read 328 lines...⏺ Now let me look at how TypeSpec emitters handle references and imports:⏺ Search(pattern: "packages/protobuf/src/*.ts", path: "~/p/typespec")  ⎿  Found 6 files (ctrl+o to expand)⏺ Search(pattern: "packages/openapi3/src/*.ts", path: "~/p/typespec")  ⎿  Found 24 files (ctrl+o to expand)...⏺ Let me look at how other TypeSpec emitters handle cross-references naturally:⏺ Task(Research TypeSpec reference patterns)...⏺ Excellent research! Now I have a clear picture of how TypeSpec emitters naturally detect  references. Let me design the most natural TypeSpec → Lexicon mapping for refs.  Design Proposal: Natural Reference Handling  Based on how protobuf and openapi3 emitters work, here's my design for lexicon references:  Key Principles:  1. Detect references from type system, not string decorators    - If a property's type is a named Model → emit { type: "ref", ref: "..." }    - If a property's type is an anonymous Model → emit inline object    - Calculate ref string from model's namespace and name  2. Reference format:    - Same namespace: #defName    - Cross-namespace: namespace.defs#defName  3. Remove string-based @ref() decorator - it's not idiomatic TypeSpec

这完全正确！

事实上，表达 ref 的惯用方式就是

    author: app.bsky.actor.defs.ProfileViewBasic;

（为了在测试中使其工作，我们必须将它们全部连接到一个文件中 - 那是在我添加“外部”以避免这种情况之前）

回想起来，这种语法是显而易见的，但克劳德根据我的直觉并查看其他发射器中的惯用代码提出了这个建议，这对我很有帮助。在我看来，这样的研究是最好的氛围编码。

我并不总是有精力去扫描几十个文件来寻找模式，并综合这些模式如何应用到我现在正在尝试做的事情上。这正是法律硕士 (LLM) 所擅长的东西。

我们继续这个循环，寻找下一个特性，讨论最惯用的方式来连接它（这突然间克劳德似乎更加有意为之），并让克劳德为它编写失败的测试，然后让这些测试通过。

* * *

### 插曲：摆脱痛苦循环

有一次我注意到它卡在了语法错误上，因为我们的测试运行器只报告了文件和行号，但没有报告实际的行。因此，单独打开这些文件来尝试了解出了什么问题，这浪费了大量的时间。

所以我告诉它：

> 诊断信息只是文本，这有点糟糕，为什么不让它显示相关的源代码呢，因为它已经知道行和文件。这可以让你更快地迭代错误 

正如我猜测的那样，修复这个问题有助于提高迭代速度

总的来说，我发现跟踪它的自动化操作以及它们的顺序是否与我要做的相匹配是有帮助的。如果它过于自信地更改文件，然后出现数十次失败，那么值得`npm test`在每次更改之前催促它运行。如果它出现错误，但这些错误不是描述性的，那么值得暂停它并建议改进测试装置，直到当前错误包含解决问题所需的所有信息。如果它很难从一百个失败中解析出一个错误，那么教它“专注于”一个测试。如果它正在编写测试，但它们意外通过，告诉它“先让测试失败，然后修复”或“打破每个条件并验证是否存在一个失败的测试；如果没有，则添加一个”。

这与与经验不足的同事结对并没有太大区别。你会看到他们陷入痛苦的循环中，但他们可能还没有意识到这一点，或者可能太接近问题而看不到攻击他们糟糕工具的元问题可能会更有影响力。与人类不同，克劳德并没有真正学习，所以你必须将你的“最佳命中”保存到下一次会议并根据需要部署它们。但当出现好的提示时，它会出奇地好。从这个意义上说，它与初级同事非常不同\- 一旦你告诉克劳德为什么它目前的设置非常糟糕，它可以排除一切来改进它并为此编写不平凡的代码 - 给出良好的指导。

然而，如果你不把它从痛苦中“拯救”出来，它就无法自我拯救。也许，感到无聊实际上是工程师的一个重要品质。

* * *

### 第三阶段：磨合

至此，我有一个可靠的提示，取得了不错的结果。每当上下文变得嘈杂时，我都会重新开始同一个故事：我们正在为给定的 JSON 文件创建 typelex 文件，我们正在查看 atproto spec 和 typespec 发射器以获得灵感，我们尝试找到两者惯用的方法，我们`npm test`经常使用，并且我们试图在跳入解决方案之前停下来思考。

是时候对其进行真正的测试了！

好的，这越来越好了。现在我想让你做一些更具挑战性的事情。我希望你把全部内容 1:1`../atproto/lexicon`地放入`output/`那个 Fixture 中，零改动。这样我们的目标是复制整个过程。然后我希望你修改测试运行器，让它不会失败，而是将缺失的测试变成跳过的测试。这可能需要你仔细思考一下这里的测试“单元”是什么。这是全部内容吗？还是应该逐个文件地进行？我问的问题在原则上不可能实现吗？如果有帮助的话，或许值得思考一下 Codegen 的工作原理，因为我们或多或少是在镜像 Lex Codegen。如果这太难了，那就继续往下做，不要敷衍了事。但如果我们可以复制整个预期输出，然后通过逐个添加输入文件（从而使这些测试真正运行并检查输出）逐渐“填充”它，那就太棒了。好好想想吧。 

说到这儿，我几乎像是在胡言乱语，但我惊讶地发现，克劳德似乎很擅长从高深的胡言乱语中推断出意图。在我脑海中，当我思考问题和解决方法时，我通常从事物的“形状”开始，或者我希望它具有的约束或属性，然后再缩小到更具体的范围。我以前认为在指导 LLM 之前“缩小范围”很重要，但现在我只是播送我的意识流，有时这就足够了。

    ⏺ Let me ultrathink this...  The core insight: We want to mirror how lex codegen works - it processes whatever lexicons  exist and generates outputs. But for testing, we want to:  1. Have the "gold standard" outputs (all of atproto/lexicons)  2. Gradually add inputs  3. Tests check only what's been implemented, skip the rest  Key design questions:  1. What's the unit of testing?    - Per .json file (per lexicon ID like app.bsky.feed.post)    - A .tsp file can define multiple namespaces → multiple .json outputs    - So unit = lexicon/namespace, NOT .tsp file  2. How to determine "has input"?    - Parse input .tsp files for namespace declarations    - Match namespace → lexicon ID → expected output file    - If namespace exists in input: test it    - If not: skip it  3. Test structure?    - Can't dynamically generate it() blocks (vitest limitation)    - Single test that partitions expected files: implemented vs todo    - Assert only on implemented, report todo count  Implementation approach:  // For each expected .json:  //   Extract lexicon ID (e.g., "app.bsky.feed.post")  //   Check if that namespace is defined in inputs  //   If yes: verify output matches  //   If no: skip (report as todo)  This lets you:  - Copy ALL atproto lexicons to output/  - Add .tsp files incrementally  - Tests automatically expand coverage as you add inputs  - Clear "X/Y lexicons implemented" reporting

明白了！但这激发了我的蜘蛛感应

它太复杂了，违反了我头脑中的约束

> 我不喜欢任何涉及解析 tsp 文件的东西。依赖约定 

    ⏺ Right! Convention-based is much simpler.  The convention:  output/app/bsky/feed/post.json → expects input/app/bsky/feed/post.tsp  output/com/atproto/repo/defs.json → expects input/com/atproto/repo/defs.tsp  Test logic:  for each expected .json file:    derive input path: s/\.json$/.tsp/    if input file exists:      compile and verify output matches    else:      skip (mark as todo)  Or even simpler - just check what got actually produced:  Run compilation on whatever inputs exist  For each expected output:    if was produced: verify it matches    if not produced: skip as "not implemented yet"  No parsing, just file existence. You copy all 200+ atproto lexicons to output/, add inputs  one by one, and tests automatically expand coverage.  This work?

这是有道理的，但是有一个问题。目前，测试设置还没有“准备好”跳过测试，因为我们将所有输入文件连接成一个（以避免未定义的引用），所以它实际上只是一个测试。我们如何将它分开？

我也闻到了 vitest 的胡说八道

> 好吧，用一个小例子（也许是几个文件）来验证你的方法。你希望任何有输入的内容都被视为测试（即使它失败了），但缺少输入应该本质上只是一个待办事项。理想情况下，你会生成一个 it.skip() 但我相信你不能在 vitest 中这样做（你确定吗）

    ⏺ Let me test if we CAN dynamically generate tests in vitest:...⏺ Perfect! Dynamic it.skip() DOES work in vitest!  Now let me implement this properly - I'll remove main.tsp and make it work file-by-file:...       51 +      // Special handling for atproto: test each lexicon individually       52 +      if (scenarioName === "atproto") {       53 +        describe("atproto (incremental)", async function () {       54 +          const inputFiles = await readdirRecursive(path.join(scenario,           + "input"));       55 +          const expectedFiles = await readdirRecursive(path.join(scenario,           + "output"));

呃等等 \[逃跑\]

> 等等，为什么要特殊处理？只需让所有装置都像这样工作即可。不要增加复杂性

    ⏺ You're right, let me simplify:...⏺ Perfect! The test framework is working - 276 skipped tests (TODOs)! But the 12 existing  inputs are failing. Let me check why:...⏺ Perfect! All tests passing! Let me verify the setup:...⏺ Perfect! The system is working exactly as designed:  Summary:  - 289 total atproto lexicons (all copied to output/)  - 13 implemented (.tsp files in input/)  - 25 tests passing (13 atproto + feature tests)  - 276 tests skipped (TODOs - lexicons not yet ported)  How it works:  - Convention: output/app/bsky/feed/post.json expects input/app/bsky/feed/post.tsp  - Has input → runs test, checks output matches  - No input → it.skip("TODO: add input/app/bsky/feed/post.tsp")  - All files compiled together (cross-references work)  - Each .tsp imports its dependencies explicitly  To add a new lexicon:  1. Create .tsp file mirroring output path  2. Add imports for dependencies  3. Test automatically runs and checks output  Progress tracker built-in: 13/289 lexicons (4.5%) complete!

耶

> 好吧，真恶心！现在开始移植东西。也许写一堆，然后删除那些明显难以修复的。然后解决容易获胜的问题，让测试通过。然后报告回来。 

所以现在我们有一个要跟踪的目标和一个没有太多噪音的良好设置（跳过逐渐转换为绿色测试的测试）。

我们开始取得良好的进展。克劳德将移植一些文件，遇到缺少的功能，实现它们，然后继续。

有时它会变得懒惰..

    ⏺ Right, so the issue is: the test framework expects  complete files - if you have input/app/bsky/graph/defs.tsp,  it must emit ALL the defs from output/app/bsky/graph/defs.json.  But we want incremental porting within a defs file  (implement 4/12 defs, then gradually add more).  We have a few options:  ...

但我可以就此说出来

> 我们不想进行增量移植，只想把整个东西写下来哈哈。

每当它开始变得懒惰或困惑时，我就会重新启动会话。通常，一次失败就会“挫败”它，或者一次马虎就会导致马虎持续下去。特别是，我注意到，不堪重负会导致它以一种混乱的“把任何东西都扔到墙上”的方式处理问题。有时，如果太多新跳过的测试导致失败，它就会“士气低落”，我会再次跳过它们，让它一次专注于一两个。有了更少的噪音输出和“真正深入研究发生了什么”的许可（并且通常会明确建议从示例中删除一些东西，直到它不再崩溃），它通常就能找到根本原因。

从那时起，这基本上就是我们采用的方法。

* * *

### 阶段 4：第一次代码审查

我们通过了大部分测试，但仍有一堆 bug 无法解决，只能原地打转。代码也变得相当复杂，看起来像是一堆乱七八糟的想法和特殊情况。而且，我知道它没有完全正常工作，因为我有新的测试用例，但就是无法通过。

如何解决这个问题？

高级代码看起来还不错。正如我所料，发射器正在对输入进行树形遍历，将其映射到我们想要发射的 JSON 片段。问题是我对输入（TypeSpec 模型树）不太熟悉，对输出（atproto Lexicon JSON）也不太熟悉，而且我对自己映射每个特定案例也不太感兴趣。

我很好奇我是否可以避免涉及细节。如果我指导一名开发人员，我肯定会鼓励他们先做一些高层次的事情，然后我自己再去阅读规范。

我决定首先减少虫子的表面积。

我希望实际函数中的实际代码（而不仅仅是它的高级形状）看起来令人信服。到处`any`都有，有很多防御性编码，奇怪的变异和令我不舒服的全局状态，以及许多带有注释的特殊情况，这些注释似乎散发出信心，但却让我更加怀疑代码。

我认为从 TypeSpec 到词典的映射应该更优雅，因为这两种模型都相对简单。

我以为如果我向克劳德提出类似“你是一位经验丰富的高级工程师，请寻找改进这段代码的机会，并为你的重构制定一个计划”之类的建议，它就能帮我实现一些唾手可得的目标。可惜的是，经过几分钟的思考，克劳德提出的计划完全是一派胡言，专注于一些影响不大甚至完全有害的事情，比如将所有现有代码拆分成更小的“模块化”函数。我尝试让它这样做，但最终还是惨败，破坏了测试，而且无法恢复。

在第二次尝试中，我只是告诉它尽量减少复杂性。删除任何可以删除的特殊情况（同时测试每个编辑以进行`npm test`回归），删除任何可以安全翻转而不会破坏测试的条件，删除每个死代码分支，内联任何仅调用一次的函数。

不知怎么的，这确实很有效。我想，之前说“高级”这个词，是想把它带入一个充斥着 LinkedIn 帖子和 Medium 评论文章的世界。而要求它删除特殊情况之类的，只是在提醒它什么是好的工程——只是没有指明它的名字。

我告诉它再做一次删除`any`s 的操作。它一开始很挣扎，但我提醒它看看其他发射器。然后它就读取了 TypeSpec 源代码本身，并熟练地掌握了它的类型，解决了`any`s。

这真是又一个奇迹时刻，“我知道功夫”。我喜欢这个功能，你只要让它吃掉一些源代码，它就会开始说出那些类型和惯用语。太棒了！

由于属性的逐渐积累，一些`any`问题很难解决。我建议摆脱这种模式，并以更不可变的风格重写代码，我们只是将已经完全类型化的较小部分组合成更大的部分，而不是在部分对象上积累东西。它进行了重构，然后能够简化类型。这发现了更多不必要的抽象和内联机会，因为现在更容易看到什么是可以安全地内联的，数据如何向下流动，以及什么依赖于什么。

这时我养成了一个新的有趣习惯，就是将一段代码复制粘贴到聊天中，并附上评论，例如“这个逻辑看起来真的很狡猾”或“呃，我不喜欢这种结构”或“应该有一个更简单的方法来做同样的事情”或“这看起来很脆弱”

再次令我惊讶的是，它实际上对这种基于氛围的反馈反应非常好，了解了我所担心的实际原因，而我无需花费宝贵的时间来解开它。这是它的奇怪之处 - 它表现得好像不知道哪些代码看起来可疑，但一旦你说某些特定的东西是可疑的，它通常就会找出原因，甚至可以一次性找到一个很好的解决方案。

我们对整个代码进行了多次检查，我只是不断指出所有我觉得不可靠的部分，然后它参考规范来纠正它们，删除条件，有时还会发现导致复杂性增加的错误假设。

这次返工总共花了一两个小时，那时我对代码感到有些满意，即使还没有仔细查看细节。读完之后，它符合我预期的形状

* * *

### 第五阶段：达到 100%

从这一点开始，我们有了不错的起始代码和不错的工作流程。

消除复杂性是一个很好的选择，因为它可以解除修复新测试的障碍。旧测试依赖于与新测试相矛盾的微妙错误的启发式方法。因此，尝试修复新测试会破坏旧测试，反之亦然。但是现在我们修复了启发式方法，新测试就可以“适应”而不会产生矛盾。

奇怪的是，我注意到到目前为止，Claude 在实际修复方面已经做得更好了。在我们进行了一系列重构之后，代码已经形成了一种机械的“结构”——更具功能性，将事物组合在一起，用一些“定向”注释来命名枯燥乏味的代码，用长而简单的开关来枚举案例。在某些方面，它感觉比我通常留给人类的冗余度要高，但 Claude 更好地利用了这种冗余度，似乎依靠它自己的注释来知道在哪里放置新行。

此时，我遇到了一些由于对 TypeSpec 和 Lexicon 的误解而导致的设计难题，但 Claude 并没有给我带来太多麻烦，他让我快速尝试不同的想法（包括语法和实现）。这也感觉像是最佳的 vibecoding —— 一些可能需要几个小时的事情（比如在三百个测试中使用不同的语法）只需要一两分钟。我几乎可以以想到的速度探索和放弃想法。这帮助我很快解决了一些阻碍设计的问题。

但有一个问题。

有一次，新添加的测试让克劳德感到困惑。它会完全卡在这些测试上，一次又一次地失败，修复一件事却破坏另一件事，试图关闭这些测试或改变预期的输出（尽管我告诉它永远不要这样做！）并且总体上看起来漫无目的且心烦意乱（在描述意义上）。

我不得不`git reset --hard`多次陷入这种混乱之中。

最终，我放弃了批量移植这些测试，而是重新将它们一个一个地交给 Claude。此时，我注意到这些测试中的目录结构与它们的名称不匹配。您会看到，所有测试都是根据它们所代表的词典的命名空间构建的 - 也就是说，`app.bsky.feed.post`将进入`app/bsky/feed/post.json`。但对于某些测试（来自其他存储库），存在命名不一致的问题。有时，它们位于不同的文件夹中，有些甚至有错误的文件名。我甚至没有注意到其中任何一个，但 Claude 非常依赖测试套件的一致结构，以至于引入少量的不一致性已经完全破坏了它的推理。

一旦我弄清楚了这一点，我就会手动检查这些文件，对它们进行重命名，使它们与既定的命名方案保持一致，然后将它们重新引入到项目中。这一次，克劳德对它们没有任何问题，并顺利地移植了它们。

几个小时后，我们就达到了 100%。

* * *

### 第六阶段：更加自信

能够从 atproto repo 生成所有词典（约 340 个）以及从其他 repo 生成大量词典（约 160 个以上）已经很不错了

我抽查了其中的很多，发现了一些错误，对 Claude 提出了一些修复建议，我们反复进行，直到我找不到任何没有我期望的确切输出的输入文件。

我也重新阅读了发射器代码，没有发现什么问题

为了更好的衡量，我还让克劳德仔细检查了规范，为更具体的情况创建了更小的孤立案例（这暴露了一些我们没有处理的代码路径），为我们的套件添加了大约 50 个测试。可能有一些我没有注意到的东西（值得注意的是，我们可能允许“太多”的 TypeSpec 语法，而这些语法在 Leixcon 中无法编译成任何有用的东西）。

但目前总体而言，我对我们所处的状况感到很满意。

是时候发货了

* * *

### 第七阶段：网站

是时候发货了！

于是我请克劳德帮我设计了一个简单的 Astro 网站。最初的几次迭代下来，效果其实还不错，大部分时间我甚至都没怎么看代码。我只是给了克劳德一些视觉上的指导，比如我想要什么样的配色方案，或者“让它更圆润一些”，或者“让这个代码对比块分成两列，左列确定整个高度，右列可以垂直滚动，以此固定高度”，以及“哦，顺便说一下，我想在视觉上强调一下这个 JSON 比较长，你能不能在底部加点渐变色，让它在滚动的时候消失，不，不要那么大，让它更微妙一些，嗯，这样就很好了”。

我真正想要在该网站上实现的一件事是一个游乐场，以便有人可以插入一些 typelex 代码并查看结果 json。

TypeSpec 确实有一个类似的 Playground。它是一个 React 组件，但它集成到了 Vite 构建过程中，因此你可以将预先存在的示例输入其中。它还提供了我想要的“通过 URL 分享代码片段”功能。所以我只需要用到它就行了。

我曾让克劳德尝试将其放入 Astro 网站，但克劳德拒绝了，并表示这最终太复杂了。所以我实际上同意了这一点。克劳德用 vite 建立了一个单独的游乐场网站，并参考插件集成 repo 来了解如何设置它。这种对构建配置的干扰是我自己试图避免的事情，但克劳德基本上在几次尝试中就解决了这个问题，并且带有我的发射器的游乐场正在运行。

然后神奇的时刻就发生了。

我希望主站点上的代码块具有微妙的“在操场上打开”按钮，可以在操场上打开该代码片段。但为了实现这一点，我需要为操场生成链接，而该代码位于库的深处 - 我不知道它是如何工作的。

所以我刚刚请克劳德来解决这个问题。

它查看了我正在使用的游乐场组件的源代码，追踪了通过 url 保存/加载游乐场状态的逻辑（我认为其中一些甚至被最小化或在 node\_modules 中），找到了用于编码游乐场链接的方法，并在我的 astro 代码中编写了一个对称方法，该方法为每个片段从我的主页代码生成这样的链接。

我自己能做吗？可以。我会觉得值得追下去吗？还是觉得它太脆弱了？或者试着“好好”做一下？我不知道。

但谁在乎呢，现在只需一分钟就能解决

我还意识到我不想让主页的“原始”与“编译”比较被硬编码，因为我一直在调整原始代码。所以我要求克劳德使用我在测试装置中使用的相同设置代码，在内存中使用我的发射器进行实际编译，结果确实如此。

然后在 Playground 上，我想找一些例子。还有什么比我测试过的真实词典更好的例子吗？例如，参见https://playground.typelex.org/?sample=app.bsky.feed.like

但是我该如何把它们放到那里呢？当时的一个问题是，我对如何处理外部引用——一个词典引用另一个词典——没有任何概念上的理解。在 JSON 中，它们只是字符串，但在 TypeSpec 中，我希望它们是普通的引用，这意味着需要以某种方式声明外部词典。那时我已经很累了，所以还没有想到像现在这样直接为它们生成填充程序。（类似于进行互操作时库定义中的“外部”）。

但这并没有阻止我。我有一个更复杂的想法，那就是递归地获取当前词典所依赖的所有词典，并将它们捆绑在一起。这就是我当时测试的工作原理。所以我告诉克劳德添加一个构建过程来预处理我的测试，用于游乐场。我大概花了5分钟的迭代，才让我的所有测试都以交互式示例的形式出现。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJtOP78ib5IGqcQ4M4qbXPDno6DAqJicoriahnUSqEh61qksoq4hFUia1Ufw/640?wx_fmt=png&from=appmsg)

这是实现这个功能的最佳方式吗？不是，打包太复杂了，我只需要外部组件。但这是我的第一个想法，而且它有效，我不需要自己实现这种复杂的正则表达式解析、依赖关系图绘制、拓扑排序之类的工作。克劳德写了我的垃圾想法，我可以发布。

总的来说，我花了几个小时才从一个库开始，到有一个登陆页面（我很难做到！我不会用 CSS），并且有一个已经植入了我的测试用例的交互式游乐场。

所有这些事情都是可行的，我只是没想到一个晚上就能完成

整个项目从零到交付只花了一个周末的时间。而且考虑到我刚开始时对 TypeSpec 一无所知，也不知道 Lexicon 的细节（现在我有点知道了）。

从那时起，我又对其进行了多次迭代。就在今天，我花了几个小时添加了一个命令行工具，其中包含一堆回归测试。我从来不会为一个业余项目写这样的测试，但我实在忍不住，因为（在相当多的推动和设计指导下）现在可以在不真正感到无聊的情况下完成无聊的工程了。

* * *

### 综上所述

也许我的项目是个玩具（它是），或者你认为它质量很差（它不是），但我可以在几分钟内完成以前需要几天才能完成的事情

这并不意味着克劳德总是对的（通常情况下并非如此）。公平地说，我也没有努力去做适当的“上下文工程”或为它写十几本指南，因为我懒得去做。

所以也许还可以更好；但这对我来说已经足够好了

这种编程风格中存在一种心流状态，但它是更高层次的。当你对自己想要做什么以及如果有一周时间会怎么做有一个很好的更高层次的理解时，克劳德可能会让你在一两个小时内完成这件事。它也能让你快速地生成垃圾代码。

我仍然对真正为这个项目“写代码”感到很抗拒。感觉就像我一开始只是用振动编码（vibecoding）来做，就得一直坚持下去。我不确定自己是否喜欢这种态度。但感觉就像混合媒体一样。也许这对我来说只是一个“锤子项目”，没关系。

我很好奇这会走向何方

说实话我真的很喜欢它

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJcPwpOqEdUv2Tp2OsRI2Y0dYGI6f0gFibbSRf5rP58LR0fRIhMqIomqQ/640?wx_fmt=jpeg&from=appmsg)