---
eid: 9fa10298fcbb
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:11'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJXf4dp8SKvbMibj7B87Vzmxraacel5PQw1ExMxNJq4AvLE6jNjMA37Ij7Nr1flLg86CibrUPfMMpLQ/0?wx_fmt=jpeg)

我们如何评估基于向量的代码检索？
================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

几乎所有现代编码助手和代理都利用某种形式的_代码检索 -_从复杂而庞大的存储库中检索相关代码片段、文档字符串或文档等。当今的代码检索系统由嵌入模型提供支持，该模型将查询和代码矢量化为密集索引/表示，以实现基于矢量的搜索。

尽管基于向量的代码检索被广泛使用，但评估用于代码检索的嵌入模型的检索质量是一个常见的痛点。社区缺乏具有多样化推理密集型查询和存储库的高质量基准数据集，以及创建此类数据集的方法。

Voyage AI 从社区（即大约 10 家代码生成公司，他们是 Voyage 的合作伙伴或客户）收集了关于这个问题的反馈和见解，并针对此主题进行了研究。在这篇文章中，我们将讨论代码检索最典型的子任务，调查现有的公共数据集，并探索创建新评估基准的策略。我们还将讨论 Voyage AI 的内部基准测试套件。

### 一个问题，多个子任务

代码检索并不是一项单一的任务——在实际的代码助手或代理中有很多方法可以应用它。这篇文章重点介绍三个常见的子任务，每个子任务都由查询类型定义。现实世界中的应用程序通常会混合使用这些查询类型，但对于评估来说，考虑模块化子任务更为明智。

*   _文本转代码_使用自然语言查询检索代码片段。例如，“编写一个池化标记嵌入的函数”这样的查询可能会检索`nn.AvgPool1d`或的PyTorch 实现`nn.AdaptiveAvgPool1d`。这对于代码生成任务至关重要，可确保输出以现有代码库或最新库为基础。
*   _代码到代码_识别语义上相似的代码片段，即使跨不同的编程语言或库也是如此。例如，自动生成或自动完成执行平均池化的 Typescript 函数将从检索 Python、C++ 或其他语言的参考实现中受益匪浅。
*   _Docstring-to-code_使用函数输入和输出规范检索代码片段。例如，平均池化运算符的函数签名可以检索`nn.AvgPool1d`和其他类似的实现。此子任务增强了代码完成系统，因为它允许在用户输入函数参数时检索相关的代码片段。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJXf4dp8SKvbMibj7B87Vzmx3rAOna0SPzZ1a1WhNd0xOwBzicgCmtacXBWicdNTnRVDCjkoBdjVoO6A/640?wx_fmt=png&from=appmsg)

### 现有的代码检索基准是有限的

据我们所知，现有的公开的代码检索基准有CodeSearchNet、CoSQA、CodeXGLUE和CoIR，它们之间也存在一定的重叠性，下面我们分别从数量、质量、深度、数据污染等方面分析它们的局限性。

**背景/术语。**检索质量的典型评估数据集包括“查询”集合、“文档”集合（应从中检索相关文档）。此外，对于每个查询，数据集都会提供少量（有时甚至单个）黄金文档作为查询的标签，这些文档应该是与查询最相关的真实文档。在某些情况下，数据集还提供黄金文档的排名或其相关性分数，而在其他情况下，所有黄金文档都被视为同等相关。在代码检索的上下文中，“查询”可以是自然语言问题或请求、函数签名或代码片段，如上一节所述。“文档”主要由代码组成，包括代码片段、代码文件、函数定义或文档字符串。

基本评估指标 recall@k 假设每个查询检索到 k 个文档，并测量这些检索到的文档中黄金文档的比例。最广泛采用的指标是_归一化折扣累积增益_(NDCG)，它是召回率的一种变体，它还考虑了检索到的文档和黄金文档的排名之间的匹配度。

**噪声标签**。CoSQA被广泛用于评估代码检索质量，例如CodeSage和Jina-v2-code。然而，正如Gong 等人所指出的，CoSQA 中估计有 51% 的标签是不正确的，即，51%的数据集中所谓的真实代码片段和查询不匹配；如果包含细微的不一致，这个百分比可能会更高。此问题源于查询和代码的来源不匹配：查询来自 Bing 搜索，而代码片段来自 CodeSearchNet。因此，语料库无法可靠地确保查询覆盖范围，因为它的范围太有限。以下是两个示例，说明了黄金代码片段不相关或不正确的情况；我们在补充材料中包含了来自同一页面的另外 10 个示例。

询问

代码

退出cmd中运行的python

`def call_and_exit(self, cmd, shell=True):`

  
  
`"""Run the _cmd_ and exit with the proper exit code."""`  
  
`sys.exit(subprocess.call(cmd, shell=shell))`

python 检查两个集合是否相等需要多长时间

`def sets_are_rooted_compat(one_set, other):`

  
  
`"""treats the 2 sets are sets of taxon IDs on the same (unstated) universe of taxon ids. Returns True clades implied by each are compatible and False otherwise """`  
  
`if one_set.issubset(other) or other.issubset(one_set): return True`  
  
`return not intersection_not_empty(one_set, other)`

噪声标签限制了数据集的有效性，因为即使是优秀的模型也无法实现强大的性能。事实上，如下图或CoIR 基准中的 CoSQA 条目所示，几乎所有模型的性能都相同。准确率高于正确标签比例的模型可能由于数据泄漏/污染而过度拟合测试数据集（请参阅下一小节中的更多讨论）。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJXf4dp8SKvbMibj7B87Vzmx2om2FiayQmHIG2eO0LwBiaS0ibiaOOE7MfSOAh8n5h2r54EE4oNkyOovvQ/640?wx_fmt=png&from=appmsg)

**缺乏深度算法推理。**理解数据结构和算法对于代码检索至关重要，因为它允许系统根据其功能和结构识别、匹配和排序相关实现（例如二分搜索、图遍历）。许多现有的学术数据集没有正确测试此功能。

例如，CodeSearchNet 是另一套流行的代码检索数据集。如以下从CodeSearchNet Python 语料库中随机选择的“页面”中随机选取的三行所示，由于查询直接来自代码逐字，因此任务变得过于简单。这人为地夸大了包含 CodeSearchNet 数据集的代码基准（例如CoIR 基准）的检索准确率。

询问

代码

将给定的论坛移向请求的方向。

`def moveforum_view(self, request, forum_id, direction):   """   Moves the given forum toward the requested direction.   """      forum = get_object_or_404(Forum, pk=forum_id)      …`

允许选择如何编辑论坛权限。视图显示一个表单，用于选择用户或组，以便编辑其针对所考虑论坛的权限。

`def editpermissions_index_view(self, request, forum_id=None):   """   Allows to select how to edit forum permissions. The view displays a form to select a user or a group in order to edit its permissions for the considered forum.   """      forum = get_object_or_404(Forum, pk=forum_id) if forum_id \ else None      …`

允许编辑所考虑论坛的用户权限。视图显示一个表单，定义向所考虑论坛的给定用户授予哪些权限。

`def editpermissions_user_view(self, request, user_id, forum_id=None): """Allows to edit user permissions for the considered forum. The view displays a form to define which permissions are granted for the given user for the considered forum."""      user_model = get_user_model()      …`

**数据污染和过度拟合**。大多数现有的评估数据集都是公开的。故意在测试集上进行训练是一种明显的作弊行为，这种作弊行为发生的频率比大多数人意识到的要高得多。此外，由于历史原因，许多数据集都包含与测试集相同的分布的相应训练集和验证集。在训练集或验证集上训练嵌入模型可能会过度拟合其特定分布。这种过度拟合会削弱模型推广到其他数据集的能力，并且无法准确反映现实世界的检索质量。

这种现象通常出现在模型质量在某些数据集上特别好，但在其他新数据集、保留数据集或私有数据集上却不好的时候。例如，Jina-v2-code 在低质量 CoSQA 数据集上的 NDCG@10 得分高达 0.41 — 明显高于其他模型，例如 OpenAI-v3-large、`voyage-code-3`BGE 和 E5 模型（这些模型的得分都在 0.28 到 0.33 之间）。如下图所示，CoSQA 上的这种强劲表现并未扩展到任何其他测试数据集，包括从 SWE-bench 挖掘出的新型检索数据集（详细信息见下一节）。

在评估集上进行训练通常是一个严重的问题，这种错位也适用于其他流行的通用检索基准，如MTEB 排行榜。

**现有代码检索数据集的总结。**在下表中，我们总结了现有的学术检索数据集，并附上简短描述、它们在现有基准中的用途以及与使用它们相关的任何风险。基于所有这些，我们还给出了建议，即我们是否认为应该在针对现实世界代码检索的基准中使用它们。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJXf4dp8SKvbMibj7B87VzmxPXU7ibDiaELsVbWR7Og1tibnWwgH9O9CQviavkBpmbaWoXUOIDrYA6RMfQ/640?wx_fmt=png&from=appmsg)

### 创建新的代码检索数据集

我们如何创建更高质量的推理广泛的代码检索数据集？下面我们讨论两种从现有数据创建它们的策略。另一种评估方法是使用 LLMs-as-a-judge，这种方法更为微妙，将在未来的博客文章中讨论。

**将问答数据集重新用于检索任务。**每个 QA 数据集（由许多问答对组成）都可以重新用于检索数据集；文档集合（代码片段）是原始 QA 数据集中所有答案的集合，查询集合是问题的集合。检索数据集的目标是从答案池中检索出给定问题的正确答案。

有时，每个问答对还与一个上下文相关联。在这些情况下，可以选择使用上下文集合作为要检索的文档集合。

从设计上讲，QA 数据集尽量减少了假阳性标签，因为主观性很小；问题的答案_必须_是正确的。两个问题匹配相同答案的可能性也很小。这确保了生成的检索数据集具有最少的假标签，从而解决了标签噪声问题。

一个潜在的担忧是答案彼此之间差异太大，导致正确答案的检索过于简单。然而，不同模型在这些数据集上的实证表现差异很大，这表明这些数据集仍然非常具有挑战性且信息量丰富。

我们在补充材料中提供了有关重新利用 QA 数据集进行检索的更正式的描述。

**利用代码存储库和问题/票证。**来自 GitHub 等编码社区的代码存储库是检索数据集的绝佳语料库，因为它们非常适用于实际用例。诀窍是找到合适的查询。幸运的是，由于 GitHub 允许讨论、问题和拉取请求，我们可以使用问题作为查询，并使用编辑的文件成功解决问题作为真实相关文档。我们将这种方法用于 SWE-bench 的数据，SWE-bench 是一个测试 LLM 自动解决 GitHub 问题的能力的数据集。

我们在补充材料中提供了从 GitHub 存储库构建检索数据集的更正式的描述。

### Voyage 的代码评估数据集

在 Voyage，我们利用公共数据集和专有数据集的组合来评估代码检索性能。其中许多数据集是使用上述方法创建的；下表详细讨论了数据集的详细信息。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJXf4dp8SKvbMibj7B87VzmxlBsJwUsSNXjzXhcFYaD6t1KthpcTlPypLqJKntMqOJOVzxs1gwZia0w/640?wx_fmt=png&from=appmsg)

内部数据集扩展了本已强大的评估套件，其中包含九种编程语言、八个重新利用的 QA 数据集以及针对 SQL 映射、函数检索和代码执行的特定领域基准。这些数据集经过精心挑选，以避免污染，确保在训练期间不会让任何模型（包括 Voyage 的模型）接触到它们。

我们对八个代码嵌入模型套件中的每个数据集进行评估。其中三个（`voyage-3`、`voyage-3-lite`和 OpenAI-v3-large）是通用模型，而其他五个（`voyage-code-3`、、`voyage-code-2`CodeSage large、CodeRankEmbed 和 Jina-v2-code）是代码检索模型。结果如下所示；SWE-Bench Lite-rtl 上 CodeRankEmbed (8.99) 的评估结果明显低于图表底部，因此我们没有显示结果条形图。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJXf4dp8SKvbMibj7B87VzmxpytFicFSFok4tnR0XNGOU15FEWhnsFsNlSYkibhWyjqwJgQPRGGAuQ5A/640?wx_fmt=png&from=appmsg)

`voyage-code-3`，性能最佳的型号，现已上市；点击此处了解更多信息。

### 代码检索评估的未来方向

许多内部数据集可以在 MNDA 下共享，以支持协作研究和评估。为了进一步支持社区，这些数据集的部分内容将公开发布，以建立新的基准，解决常见挑战，例如嘈杂的标签和缺乏推理密集型任务。我们还使用大型语言模型 (LLM) 作为检索性能的评判标准；有关这方面的博客即将发布