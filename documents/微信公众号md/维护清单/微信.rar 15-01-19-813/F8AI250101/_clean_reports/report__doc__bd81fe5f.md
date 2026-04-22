# 删除报告：我的第一周氛围编码____如果你知道自己在做什么_那就太好了.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/我的第一周氛围编码____如果你知道自己在做什么_那就太好了.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__doc__bd81fe5f.md

## 统计
- 原始行数: 410
- 正则后行数: 396
- 最终行数: 396
- 正则删除行数(估算): 19
- LLM二次删除行数: 0
- 最终删除行数(估算): 19
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJzFcydkpGgFs5tpfWVj8uG9XbVF2BV6VDmHiaKZwY8I9JBeJEnA9NqFA/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJvg4AuIJyNUyzKknUicUP45vicibDR57nM15trG2Cn2E29pbCbZwrByKAA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJibEuOtD5ib1zTXWqZogfSFHKRQounrJYAWZzduMQPBFHCkEV5ibyAN3ag/640?wx_fmt=png&from=appmsg)
- > 好的，现在编写该事物的初始版本并设置集成测试等，以便您可以正确迭代。从简单的开始，然后迭代 
- > 好的，很酷。所以我有点相信你说的，它有效，但 \`npm test\` 仍然失败了。我怎么相信你？你需要真正地运行测试，总是在更改之前运行它们，等等。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJlOibkl60cXrFoB7kSUbic0RB71PAOuwNrUQkBqWkRgXp1aFTNlLAsXcg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJmQZbiawRGj3tYEqqStzMhibhxt4S8QI3LzbM69HXvNHBKz7L8JqfYZDA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJyfoLo47Yeiad10hVYfy2fnHytD4DP6K8HxqoQhmsh8XTd5tuwQXmgkg/640?wx_fmt=png&from=appmsg)
- > 为了使这更容易，我建议像这样开始。采取一些简单的定义，例如`com.atproto.identity.defs`。在镜像目录结构中为其编写一个 typelex 文件，例如  `input/com/atproto/identity/defs.tsp`。编写一个测试，递归检查所有装置/输入子目录是否与输出匹配。然后只运行这一个测试。一旦你完成后，暂停并将控制权交给我。如果它确实有效，你的下一个工作就是逐个移植更复杂的，并在发现问题时实现缺少的功能或修复错误。 
- 我们正在编写一个 typespec 词典发射器。您可以在 中查阅 typespec repo（适用于 openapi 或 protobuf 或 json-schema 等现有发射器）`../typespec`，也可以`lexicons/*`在 中查阅包含所有词典的 atproto repo（带有 ）`../atproto`。您的工作是设计（！！！）最自然、最方便的 typespec -> 词典映射，使两者都感觉惯用，并通过在 中创建新的测试“场景”来逐步实现它`test/scenarios`。如有疑问，请检查其他发射器的工作方式和设计方式。不要急于一次引入一个新的用例/功能，一次移植一个场景。此时最重要的事情可能是找出词典相互引用的模式（通过 ref 和 union）。也许从 ref 开始。（我在想如果它像导入一样工作可能会很好？即强而不是通过字符串，但编译为字符串。但也许你有其他想法。）用于`npm test`运行测试。如果可以的话，请避免添加无意义的代码，并坚持在实施之前弄清楚设计。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJxZrMPdfiaaESK12prhQhjlQqUXGlxc6EFTb8zfjtgwYc7aGV9o6F3Rg/640?wx_fmt=png&from=appmsg)
- > 诊断信息只是文本，这有点糟糕，为什么不让它显示相关的源代码呢，因为它已经知道行和文件。这可以让你更快地迭代错误 
- 好的，这越来越好了。现在我想让你做一些更具挑战性的事情。我希望你把全部内容 1:1`../atproto/lexicon`地放入`output/`那个 Fixture 中，零改动。这样我们的目标是复制整个过程。然后我希望你修改测试运行器，让它不会失败，而是将缺失的测试变成跳过的测试。这可能需要你仔细思考一下这里的测试“单元”是什么。这是全部内容吗？还是应该逐个文件地进行？我问的问题在原则上不可能实现吗？如果有帮助的话，或许值得思考一下 Codegen 的工作原理，因为我们或多或少是在镜像 Lex Codegen。如果这太难了，那就继续往下做，不要敷衍了事。但如果我们可以复制整个预期输出，然后通过逐个添加输入文件（从而使这些测试真正运行并检查输出）逐渐“填充”它，那就太棒了。好好想想吧。 
- > 我不喜欢任何涉及解析 tsp 文件的东西。依赖约定 
- > 好吧，真恶心！现在开始移植东西。也许写一堆，然后删除那些明显难以修复的。然后解决容易获胜的问题，让测试通过。然后报告回来。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJtOP78ib5IGqcQ4M4qbXPDno6DAqJicoriahnUSqEh61qksoq4hFUia1Ufw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJcPwpOqEdUv2Tp2OsRI2Y0dYGI6f0gFibbSRf5rP58LR0fRIhMqIomqQ/640?wx_fmt=jpeg&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJzFcydkpGgFs5tpfWVj8uG9XbVF2BV6VDmHiaKZwY8I9JBeJEnA9NqFA/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJvg4AuIJyNUyzKknUicUP45vicibDR57nM15trG2Cn2E29pbCbZwrByKAA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJibEuOtD5ib1zTXWqZogfSFHKRQounrJYAWZzduMQPBFHCkEV5ibyAN3ag/640?wx_fmt=png&from=appmsg)
- > 好的，现在编写该事物的初始版本并设置集成测试等，以便您可以正确迭代。从简单的开始，然后迭代 
- > 好的，很酷。所以我有点相信你说的，它有效，但 \`npm test\` 仍然失败了。我怎么相信你？你需要真正地运行测试，总是在更改之前运行它们，等等。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJlOibkl60cXrFoB7kSUbic0RB71PAOuwNrUQkBqWkRgXp1aFTNlLAsXcg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJmQZbiawRGj3tYEqqStzMhibhxt4S8QI3LzbM69HXvNHBKz7L8JqfYZDA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJyfoLo47Yeiad10hVYfy2fnHytD4DP6K8HxqoQhmsh8XTd5tuwQXmgkg/640?wx_fmt=png&from=appmsg)
- > 为了使这更容易，我建议像这样开始。采取一些简单的定义，例如`com.atproto.identity.defs`。在镜像目录结构中为其编写一个 typelex 文件，例如  `input/com/atproto/identity/defs.tsp`。编写一个测试，递归检查所有装置/输入子目录是否与输出匹配。然后只运行这一个测试。一旦你完成后，暂停并将控制权交给我。如果它确实有效，你的下一个工作就是逐个移植更复杂的，并在发现问题时实现缺少的功能或修复错误。 
- 我们正在编写一个 typespec 词典发射器。您可以在 中查阅 typespec repo（适用于 openapi 或 protobuf 或 json-schema 等现有发射器）`../typespec`，也可以`lexicons/*`在 中查阅包含所有词典的 atproto repo（带有 ）`../atproto`。您的工作是设计（！！！）最自然、最方便的 typespec -> 词典映射，使两者都感觉惯用，并通过在 中创建新的测试“场景”来逐步实现它`test/scenarios`。如有疑问，请检查其他发射器的工作方式和设计方式。不要急于一次引入一个新的用例/功能，一次移植一个场景。此时最重要的事情可能是找出词典相互引用的模式（通过 ref 和 union）。也许从 ref 开始。（我在想如果它像导入一样工作可能会很好？即强而不是通过字符串，但编译为字符串。但也许你有其他想法。）用于`npm test`运行测试。如果可以的话，请避免添加无意义的代码，并坚持在实施之前弄清楚设计。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJxZrMPdfiaaESK12prhQhjlQqUXGlxc6EFTb8zfjtgwYc7aGV9o6F3Rg/640?wx_fmt=png&from=appmsg)
- > 诊断信息只是文本，这有点糟糕，为什么不让它显示相关的源代码呢，因为它已经知道行和文件。这可以让你更快地迭代错误 
- 好的，这越来越好了。现在我想让你做一些更具挑战性的事情。我希望你把全部内容 1:1`../atproto/lexicon`地放入`output/`那个 Fixture 中，零改动。这样我们的目标是复制整个过程。然后我希望你修改测试运行器，让它不会失败，而是将缺失的测试变成跳过的测试。这可能需要你仔细思考一下这里的测试“单元”是什么。这是全部内容吗？还是应该逐个文件地进行？我问的问题在原则上不可能实现吗？如果有帮助的话，或许值得思考一下 Codegen 的工作原理，因为我们或多或少是在镜像 Lex Codegen。如果这太难了，那就继续往下做，不要敷衍了事。但如果我们可以复制整个预期输出，然后通过逐个添加输入文件（从而使这些测试真正运行并检查输出）逐渐“填充”它，那就太棒了。好好想想吧。 
- > 我不喜欢任何涉及解析 tsp 文件的东西。依赖约定 
- > 好吧，真恶心！现在开始移植东西。也许写一堆，然后删除那些明显难以修复的。然后解决容易获胜的问题，让测试通过。然后报告回来。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJtOP78ib5IGqcQ4M4qbXPDno6DAqJicoriahnUSqEh61qksoq4hFUia1Ufw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHEmg0HXCEnsQMB0YiaSIgJcPwpOqEdUv2Tp2OsRI2Y0dYGI6f0gFibbSRf5rP58LR0fRIhMqIomqQ/640?wx_fmt=jpeg&from=appmsg)
