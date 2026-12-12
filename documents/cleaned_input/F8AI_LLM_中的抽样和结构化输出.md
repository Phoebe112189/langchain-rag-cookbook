---
eid: e3e133654794
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:18'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKBDxqzEkGdIWSOZJhTvmmneOpsgYjJGb3AicqRzPQF2BlJU4mCNN6HF0RzUMcqXNicUCoCGB7e7AqA/0?wx_fmt=jpeg)

LLM 中的抽样和结构化输出
==============

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

采样和结构化输出是联系在一起的，因为它们都决定了模型的下一个选择的标记。

采样是根据概率分布从模型词汇表中选择一个标记的过程。

去年 12 月，我在 ollama 上推出了结构化输出，并围绕使用预计算图的有限状态机实现动态结构化输出开展了一个研究项目，目前正在致力于为思维模型提供结构化输出支持。我还在 2025 年 3 月为 Ollama 引擎构建了采样器，用于发布 Gemma3。由于相关资源不多，我想写一些关于这些内容的文章。

结构化输出对于模型以特定格式输出数据非常有用。它们允许模型将非结构化数据转换为结构化数据。想象一下阅读文档、抓取网站，甚至只是解析文本。

在我从事 LLM 的所有工作中，我发现无论我从事哪种模型，它们总是对系统提示、模板、结构化输出和采样参数的细微变化极其敏感

背景

采样

完成前向传递后，模型会输出词汇表中每个可能的标记的概率。然后，根据概率分布对标记进行“采样”。

在最终选择要输出的标记之前，可以对 logits（模型的原始输出）应用多种转换。

从高层次上讲，Ollama 应用以下转换来对令牌进行采样：

    tokens = topK(tokens, s.topK)

采样变换

greedy选择得分最高的令牌：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKBDxqzEkGdIWSOZJhTvmmn4WFxIkxnLFiafC6LshqZLRtfDH83hOUBO3YcfIArpPAuTaBFFziap9SQ/640?wx_fmt=png&from=appmsg)

topK选择得分最高的前 k 个 token，这主要是为了减少采样的 token 数量而进行的优化。由于采样是在 CPU 上进行的，因此通常只有topK40 个 token，而不是完整的词汇表（通常为 128k 个 token）：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKBDxqzEkGdIWSOZJhTvmmnibgbJ7DtmfvIU6F0g7vm4OJibiaYITyYzhB6lMsnUhd8e485weDwKmuiaA/640?wx_fmt=png&from=appmsg)

temperature将 token 缩放并归一化1/temperature。较高的温度值会使概率分布趋于平坦，从而使模型更具创造力，但同时也更具随机性：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKBDxqzEkGdIWSOZJhTvmmn9k8tveqW4xxLlABVJiaEQ3CWUlaYnOJqstOALI6XNSGyhS6J1GqvyVw/640?wx_fmt=png&from=appmsg)

softmax将标记的原始分数标准化为概率分布：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKBDxqzEkGdIWSOZJhTvmmnWttDMrWjsWh1P86hheiaU7lwbyN0NqNADuIibEIfHLY4JHWuWg6ic3Vcg/640?wx_fmt=png&from=appmsg)

topP（核采样）保留累积概率超过 p（例如 0.95）的最小 token 集。这使我们能够快速拒绝低概率 token，从而提高效率和质量：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKBDxqzEkGdIWSOZJhTvmmnnGz3tSk9mibG3YAsgIvGic3EvWkIVKP3GBXlHfI6ItkGktR0KdyO69vg/640?wx_fmt=png&from=appmsg)

minP丢弃概率低于的标记maxProbability \* minP。MinP 据称可以提高“文本质量和创造力”，因为它使用最大概率作为最小阈值的比例因子。进一步加热：min-p 采样以获得创造性和连贯的 LLM 输出（https://arxiv.org/pdf/2407.01082）：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKBDxqzEkGdIWSOZJhTvmmnQqSDeK4oWVHNrAAwtdhONQIrJLfSBWiaEiaHq0jCbC5YpngYmxdHhdZg/640?wx_fmt=png&from=appmsg)

Random Sampling应用所有转换后，从剩余的概率分布中随机选择一个标记：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKBDxqzEkGdIWSOZJhTvmmn650b3s77QQDvrF9ib3P5v08FLH3C4pdZggwcdrLj5emiaicwvIzRNlgqw/640?wx_fmt=png&from=appmsg)

在哪里磷已过滤是应用 topK、temp、softmax、topP 和 minP 转换后的最终概率分布。

优化

由于这些是 CPU 操作，因此最好优化此代码路径，因为它需要在每次前向传递时运行。可以进行各种优化，以利用各种转换来提高采样过程的效率（在 CPU 上，如果批次大小较小或为 1）。

topK首先应用，因为它减少了应用其他转换的标记数量。堆用于维护前 k 个标记。堆的构造如下 O(nlog(k)) 后续操作是 O(log(k))。

鉴于现在对 logits 进行了排序，topP和minP通常都可以线性应用

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKBDxqzEkGdIWSOZJhTvmmn11ic4MhcJ5EzLBW8bXSIA47IHQ5cs3M4JPtpbKkia5fpqjb5fsfrX4vw/640?wx_fmt=png&from=appmsg)

我也尝试过无数次融合temperature，softmax但发现它们并不比单独应用（以及在更多遍中）更快。底层分支预测逻辑以及向量的SIMD指令可能会在后台影响这一点——所有这些都比我目前想要研究的要深得多。

结构化输出

结构化输出建立在采样之上，通过将模型的输出限制为特定格式。

有很多方法可以约束模型的输出——Ollama 使用语法来屏蔽不符合请求格式的无效标记。

语法是描述有效输出的一组规则。Ollama 支持 JSON 模式，因此它们会被转换为语法，然后用作采样过程的一部分。

    root   ::= object

JSON 语法

当模型输出标记时，首先会采样一个标记，然后根据语法进行贪婪检查。如果标记有效，则将其添加到输出中。如果标记无效，则再次对模型进行采样，并将掩码应用于整个词汇表。虽然速度较慢，但可以保证输出有效。

    token, err := s.sample(tokens)

在 Ollama 中对标记进行采样并根据语法进行检查

一旦对 token 进行采样并使其符合语法，模型就会开始在给定的上下文中扎根。如果模型获得了关于输出应该是什么样子的指令，那么下一个 token 有效的可能性就会更高。经过 SFT 结构化输出和 JSON 生成的模型也能更快地在给定的上下文中扎根。

我还尝试过使用状态机来约束模型的输出，它们最终结果相同，但可能带来更高效的采样。OpenAI 使用llguidance进行基于语法的约束采样，它也使用了状态机。通常情况下，用户无需自行构建工具即可使用结构化输出。

我围绕模型建立了强大的直觉，以判断约束何时有效，何时无效。我的直觉得到了“让我畅所欲言”的强烈支持。我经常在没有任何指令的情况下提示模型输出 JSON 或定义的模式，导致某些模型完全失败。这凸显了基础过程有时并非总是良好，模型需要更多引导。

我认为随着时间的推移，模型将能够完美地输出 JSON，而无需随着时间的推移进行约束。

  

具有结构化输出的思维模型和输出格式

像Harmony这样的思维模型和输出格式，使得结构化输出更加复杂。我见过，也亲自尝试过各种方法，但仍然能够使用这些模型实现结构化输出。

预填充输出

我尝试过用模型的输出格式预先填充输出。对于某些思维模型来说，这看起来像是传递空的思考标签<think></think>，然后立即获取模型输出内容并对其进行约束。这种方法对某些模型有效，但那些经过训练可以思考或输出结构化数据的模型通常会因为破坏了训练格式而产生低于标准的结果。现在是时候把基准抛到九霄云外了。

虽然我还没有尝试将思想植入模型中，以便将其作为结构化输出的基础，但这可能是一个很酷的实验。

经过思考后限制输出

让模型完成其思考过程很重要，因为它可以作为模型的基础。

    <think> Hmm the user has asked for a recipe for banana bread

让模型完成它的思考过程

有时也会使用“轮流标记”来区分模型中的不同过程，而无需使用复杂的标记。这可以类似于 ，\\n\\n模型可以用它来区分思考和输出。如果忽略了这一点，模型可能会因为不遵循训练格式而输出质量较差的结果。

GPT-OSS

gpt-oss虽然模型是在 Harmony 格式上训练的，但它对格式错误也极其敏感。在这种情况下，不建议为了约束而破坏格式。相反，最好让模型完成思考过程，并在思考完成后再进行约束。

有趣的是，它的输出gpt-oss能够在没有任何指令的情况下生成完美的 JSON。甚至在受限的情况下与它聊天时，模型甚至会产生幻觉，以为它被指示只输出 JSON。模型训练得如此出色，真是太酷了。

    ollama run gpt-oss --format json

具有结构化输出的 gpt-oss 产生幻觉，认为它已收到仅输出 JSON 的指令

  

最后的想法

采样仍将是模型输出的关键步骤，但我认为结构化输出以及如何构建能够更好地输出结构化数据而无需约束的模型将继续改进。我看到格式与模型功能一起发展。我认为结构化输出是模型的一项功能，并且认为模型在无需屏蔽标记的情况下输出结构化数据的方式将会得到改进。

parthsareen.com

  

![Taming Your LLM Application](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKBDxqzEkGdIWSOZJhTvmmnaB5yILyHSknOJDXia7hrrXCgeic2QS0ciagSrwZJumtgkX0dmadBft47w/640?wx_fmt=png&from=appmsg)