---
eid: 4330d12a17c5
is_stale: false
matched_chains:
- core:NVIDIA
- core:H800
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:12'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIndPicqUPmCn1g9qDTFdHXOQXia0v5egtIgm2dwKSZ4BsQSuSvanwzAW7giaIssVuoZfTSromYuvhjA/0?wx_fmt=jpeg)

DeepSeek 对开源 AI 意味着什么：其新的开放推理模型大幅降低了人工智能推理的成本
=============================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIndPicqUPmCn1g9qDTFdHXODHyooEMjlrFUCsaBQ4j87cSYy9j1fzgslXlb6rfZNtRD9qEBWVORcw/640?wx_fmt=jpeg&from=appmsg)

您可能听说过DeepSeek：这家中国公司于 2024 年 12 月发布了一对开放的大型语言模型(LLM)，DeepSeek-V3和DeepSeek-R1，任何人都可以免费使用和修改。随后，今年 1 月，该公司发布了一款免费的聊天机器人应用程序，该应用程序迅速流行起来，并在 Apple 的应用商店中名列前茅。DeepSeek 模型的出色表现可与OpenAI和Anthropic最好的封闭式 LLM 相媲美，这在 1 月 27 日引发了股市大跌，导致领先的AI股票市值蒸发超过 6000 亿美元。

然而，开放AI 模型的支持者对 DeepSeek 的发布表示热烈欢迎。AI社区平台HuggingFace上现在有超过 700 个基于 DeepSeek-V3 和R1 的模型。它们总共获得了超过 500 万次下载。

Netflix高级研究科学家Cameron R. Wolfe表示，这种热情是理所当然的。“DeepSeek-V3 和 R1 确实接近封闭模型。此外，由于美国对Nvidia芯片的出口管制，DeepSeek 能够在严格的硬件限制下制作出这样的模型，这一点令人印象深刻。”

DeepSeek-V3 的训练成本不到 600 万美元

第二点——2022 年美国出口限制导致的硬件限制——凸显了 DeepSeek 最令人惊讶的说法。该公司表示，使用 Nvidia 的 H800 芯片训练 DeepSeek-V3 模型的成本约为 560 万美元。H800 是Nvidia硬件的一个不太理想的版本，旨在通过美国出口禁令设定的标准。该禁令旨在阻止中国公司训练顶级 LLM。（H800 芯片后来也在 2023 年 10 月被禁止。）

DeepSeek 采用了旨在突破 Nvidia H800 限制的“DualPipe”并行算法，在性能较差的硬件上取得了令人印象深刻的成果。它使用低级编程来精确控制训练任务的安排和批处理方式。该模型还使用混合专家 (MoE) 架构，其中包括许多神经网络，即“专家”，可以独立激活。由于每个专家都更小、更专业，因此训练模型所需的内存更少，部署模型后的计算成本也更低。

最终成果是 DeepSeek-V3，这是一个拥有 6710 亿个参数的大型语言模型。虽然OpenAI没有披露其尖端模型中的参数，但据推测这些参数超过 1 万亿个。尽管如此，DeepSeek V3 的基准分数与 OpenAI 的 GPT-4o 和 Anthropic 的 Claude 3.5 Sonnet 相当甚至超过后者。

DeepSeek-V3 并不是该公司唯一的明星产品；该公司还发布了一个推理模型 DeepSeek-R1，其具有与 OpenAI 的 o1 类似的思路链推理功能。虽然 R1 不是第一个开放式推理模型，但它比之前的模型（例如Alibiba 的 QwQ）更强大。与 DeepSeek-V3 一样，它以非常规的方式取得了成果。

大多数 LLM 都经过包括监督微调(SFT)在内的流程进行训练。该技术会从模型对提示的响应中抽样，然后由人工进行审查和标记。他们的评估会反馈到训练中以改进模型的响应。这种方法很有效，但让人工审查和标记响应既费时又费钱。

DeepSeek 最初尝试忽略 SFT，而是依靠强化学习(RL) 来训练 DeepSeek-R1-Zero。该模型的白皮书中描述了一种基于规则的奖励系统，旨在帮助 DeepSeek-R1-Zero 学习推理。但这种方法导致了一些问题，例如语言混合（在单个响应中使用多种语言），这使其响应难以阅读。为了解决这个问题，DeepSeek-R1 使用了一种“冷启动”技术，该技术从只有几千个示例的小型 SFT 数据集开始。然后，使用 RL 来完成训练。沃尔夫称这是一个“非常不平凡的重大发现”。

将 DeepSeek 付诸实践

对于印度公司Krutrim的生成式 AI应用高级总监Rajkiran Panuganti来说，DeepSeek 的收益不仅仅是学术上的。Krutrim为客户提供 AI 服务，并使用了多个开放模型（包括 Meta 的Llama系列模型）来构建其产品和服务。Panuganti 表示，他“绝对”推荐在未来的项目中采用 DeepSeek。

Panuganti 表示：“早期的 Llama 模型是出色的开放式模型，但它们不适合解决复杂问题。有时它们甚至无法回答简单的问题，例如字母r在 strawberry 中出现了多少次。”他警告说，DeepSeek 的模型无法击败领先的封闭式推理模型，例如 OpenAI 的 o1，后者可能更适合最具挑战性的任务。不过，他说 DeepSeek-R1 的成本“乘以很多倍”。

如果你支付了 DeepSeek 的API费用，情况就是这样。虽然该公司有一个商业 API，需要对其模型的访问收费，但根据宽松的许可，它们也可以免费下载、使用和修改。

更棒的是，DeepSeek 提供了几个更小、更高效的主模型版本，称为“精简模型”。这些模型的参数更少，更容易在性能较差的设备上运行。YouTuber Jeff Geerling 已经演示了在 Raspberry Pi 上运行 DeepSeek R1。在自己的计算机上本地运行 LLM 的流行界面（如Ollama）已经支持 DeepSeek R1。我在不到 10 分钟的时间内就让第二小的精简模型 DeepSeek-R1-7B 在具有 16 GB RAM的Mac Mini M4 上运行。

从单纯“开放”到开源

尽管 DeepSeek 是“开放的”，但一些细节仍被隐藏在幕后。DeepSeek 不会透露用于训练其模型的数据集或训练代码。

这是开源社区的争论点。大多数“开放”模型仅提供运行或微调模型所需的模型权重。完整的训练数据集以及训练中使用的代码仍然隐藏。开放源代码倡议主任 Stefano Maffulli曾多次在社交媒体上点名 Meta，称其将 Llama 模型标记为开源的决定是一个“令人发指的谎言”。

DeepSeek 的模型同样不透明，但 HuggingFace 正在努力解开这个谜团。1 月 28 日，它宣布推出Open-R1，旨在创建 DeepSeek-R1 的完全开源版本。

HuggingFace 的AI 研究工程师Elie Bakouch表示：“强化学习非常棘手，微小的实施差异可能会导致巨大的性能差距。”重新生成 DeepSeek 数据集（重现模型所需的数据集）的计算成本也将很高。 不过，Bakouch 表示 HuggingFace 拥有一个“科学集群”，应该可以胜任这项任务。 研究人员和工程师可以在HuggingFace和Github上关注 Open-R1 的进展。

然而，无论 Open-R1 是否成功，Bakouch 表示 DeepSeek 的影响远远超出了开放 AI 社区。“兴奋不仅仅存在于开源社区，而是无处不在。研究人员、工程师、公司，甚至非技术人员都在关注，”他说。

Matthew S. Smith