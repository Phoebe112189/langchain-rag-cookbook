---
eid: 2422e19902a4
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:10'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIWqeNLhQtBxEL2iaMYmfZW4DuvKPCBxw3GNkPR4MDPaOIZ7icNaMV90mia9ibIXEAttXJfU61icO3QNTQ/0?wx_fmt=jpeg)

当人工智能推理出错时：微软研究表明，更多的 token 可能意味着更多的问题
======================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![法学硕士推理](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIWqeNLhQtBxEL2iaMYmfZW4ZnQUuSmDibNW089XakFbmjRThZicrukEqMTOKW0XMZw6wk7Lia80ynmJQ/640?wx_fmt=jpeg&from=appmsg)

大型语言模型 (LLM) 通过“推理时间扩展”技术，在推理过程中分配更多计算资源以生成答案，从而增强了其进行复杂推理的能力。然而，微软研究院的一项新研究表明，这些扩展方法的有效性并非放之四海而皆准。性能提升会因模型、任务和问题复杂度的不同而存在显著差异。

核心发现是，仅仅在推理过程中投入更多计算并不能保证获得更好或更高效的结果。这些发现可以帮助企业在将高级AI推理集成到其应用程序中时更好地理解成本波动和模型可靠性。

测试扩展方法
------

微软研究院团队对九个最先进的基础模型进行了广泛的实证分析。这些模型既包括GPT-4o、Claude 3.5 Sonnet、Gemini 2.0 Pro和Llama 3.1 405B等“传统”模型，也包括通过推理时间扩展专门微调以增强推理能力的模型。这些模型包括OpenAI 的 o1和 o3-mini、Anthropic 的 Claude 3.7 Sonnet、谷歌的 Gemini 2 Flash Thinking 和DeepSeek R1。

他们使用三种不同的推理时间缩放方法评估了这些模型：

1.  **标准思路链（CoT）：**提示模型逐步回答的基本方法。
2.  **并行扩展：**模型针对同一个问题生成多个独立答案，并使用聚合器（如多数投票或选择得分最高的答案）得出最终结果。
3.  **顺序扩展：**模型迭代地生成答案，并使用来自评论家（可能来自模型本身）的反馈在后续尝试中完善答案。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIWqeNLhQtBxEL2iaMYmfZW46IcAYtZFNQB5eRSAorQ6lecYibgN8AHNdALic1TnaOstSkNagzVIzc9A/640?wx_fmt=png&from=appmsg)

  

这些方法在八个具有挑战性的基准数据集上进行了测试，涵盖了从逐步解决问题中受益的广泛任务：数学和 STEM 推理（AIME、Omni-MATH、GPQA）、日历规划（BA-Calendar）、NP 难题（3SAT、TSP）、导航（Maze）和空间推理（SpatialMap）。

几个基准测试包括不同难度级别的问题，从而可以更细致地了解随着问题变得越来越难，扩展如何表现。

研究人员在论文中详细阐述了他们的研究成果：“Omni-MATH、TSP、3SAT 和 BA-Calendar 的难度标签使我们能够分析准确性和令牌使用量如何随着推理时间扩展的难度而变化，这是一个尚未得到充分探索的视角。 ”

研究人员通过分析准确率和计算成本（即生成的标记数量）来评估 LLM 推理的帕累托前沿。这有助于确定模型实现结果的效率。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIWqeNLhQtBxEL2iaMYmfZW4dmeHAEibrg57a7YqUF8iaVqkibTbnAiciaWQjuCJCn1bKqCU2ZalzaWWoPA/640?wx_fmt=png&from=appmsg)

_推理时间缩放帕累托前沿 图片来源：arXiv_

他们还引入了“传统与推理差距”测量方法，将传统模型（使用理想的“N 中最佳”选择）的最佳性能与推理模型的平均性能进行比较，估计通过更好的训练或验证技术可以实现的潜在收益。

更多的计算并不总是答案
-----------

该研究提供了几个关键见解，挑战了关于推理时间缩放的常见假设：

**优势差异巨大：**虽然针对推理进行调整的模型在这些任务上通常表现优于传统模型，但提升的程度因具体领域和任务而异。随着问题复杂性的增加，收益往往会减少。例如，在数学问题上看到的性能提升并不总是同样适用于科学推理或规划任务。

**令牌效率低下现象普遍存在：**研究人员观察到，即使在准确率相近的模型之间，令牌消耗也存在很大差异。例如，在 AIME 2025 数学基准测试中，DeepSeek-R1 使用的令牌数量是 Claude 3.7 Sonnet 的五倍多，但平均准确率却大致相当。 

**更多标记并不意味着更高的准确率：** 与推理链越长推理效果越好这一直觉相反，研究发现这并非总是如此。 “令人惊讶的是，我们还观察到，相对于同一模型，更长的代数有时可能表明模型性能不佳，而不是反射性能有所提升，”论文指出。“同样，在比较不同的推理模型时，更高的标记使用率并不总是与更高的准确率相关。这些发现促使我们寻求更有针对性、更具成本效益的扩展方法。”

**成本不确定性：**对于企业用户来说，最令人担忧的可能是，针对同一问题对同一模型进行重复查询可能会导致令牌使用量高度波动。这意味着即使模型始终提供正确答案，运行查询的成本也可能出现大幅波动。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIWqeNLhQtBxEL2iaMYmfZW4icibaQ2k3wUTkhdU5ibR7RTkG6rUsd6ibibGp3ib4OQzAlV14wJiaLCwMDosA/640?wx_fmt=png&from=appmsg)

_响应长度的变化（峰值显示较小的变化）来源：arXiv_

  

**验证机制的潜力：**当使用“完美验证器”（使用最佳的 N 个结果）进行模拟时，所有模型和基准的扩展性能都得到持续提高。 

**传统模型有时能与推理模型匹敌：**通过显著增加推理调用次数（在某些实验中高达 50 倍），像 GPT-4o 这样的传统模型有时可以接近专用推理模型的性能水平，尤其是在处理不太复杂的任务时。然而，在高度复杂的环境中，这些提升会迅速减弱，这表明暴力扩展的局限性。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIWqeNLhQtBxEL2iaMYmfZW48ia9qibKt0E0dqMSa1SheWfQkMZzfBjAYCSBuuUS1Vov2ibpxlYqspHCg/640?wx_fmt=png&from=appmsg)

_在某些任务上，GPT-4o 的准确率随着并行和顺序扩展而持续提升。图片来源：arXiv_

**对企业的影响**
----------

这些发现对于 LLM 的开发者和企业用户来说意义重大。“成本不确定性”问题尤为突出，使得预算编制变得困难。正如研究人员指出的那样，“理想情况下，开发者和用户更倾向于每个实例的 token 使用量标准差较低的模型，以实现成本的可预测性。”

微软研究院高级首席研究经理 Besmira Nushi 告诉 VentureBeat：“我们在研究中进行的分析可能对开发人员有用，可以作为一种工具，帮助他们选择哪些模型对于相同或不同的提示波动性较小。理想情况下，人们会选择一个对正确输入具有较低标准差的模型。” 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIWqeNLhQtBxEL2iaMYmfZW4IAZUHWFoyJtZibNAyrns0OutKURdIHlw46JKIazBCW7b66xmD2GStGg/640?wx_fmt=png&from=appmsg)

_左侧蓝色峰值的模型在给定任务中始终生成相同数量的标记 图片来源：arXiv_

这项研究还深入分析了模型准确率与响应长度之间的相关性。例如，下图显示，长度超过约 11,000 个 token 的数学查询的正确率非常低，这些查询的生成应该在该点停止，或者通过一些顺序反馈重新开始。然而，Nushi 指出，允许这些事后缓解措施的模型也能更清晰地区分正确样本和错误样本。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIWqeNLhQtBxEL2iaMYmfZW4HBqCKQtbkWlgET4Ic8XgAFeFK0V0tAMiafJZuibPMastrehexegVicddw/640?wx_fmt=png&from=appmsg)

  

“最终，模型构建者也有责任考虑降低准确性和成本的不确定性，我们预计随着方法的日益成熟，这种情况会逐渐发生，”努什说道。“除了成本不确定性之外，准确性的不确定性也同样适用。”

另一个重要发现是完美验证器的性能持续提升，这突出了未来工作的一个关键领域：构建强大且广泛适用的验证机制。 

“更强大的验证器可以带来不同类型的影响，”努什说道，例如改进推理的基础训练方法。“如果使用得当，这些验证器还可以缩短推理过程。”

强验证器也可以成为企业代理型AI解决方案的核心部分。许多企业利益相关者已经部署了此类验证器，它们可能需要重新利用，以用于更具代理性的解决方案，例如SAT求解器、逻辑有效性检查器等。 

“未来的问题在于如何将这些现有技术与人工智能驱动的界面相结合，以及连接两者的语言是什么，”努什说道。“连接两者的必要性在于，用户并不总是以正式的方式提出他们的问题，他们更倾向于使用自然语言界面，并期望以类似的格式或在最终行动（例如，提出会议邀请）中获得解决方案。”