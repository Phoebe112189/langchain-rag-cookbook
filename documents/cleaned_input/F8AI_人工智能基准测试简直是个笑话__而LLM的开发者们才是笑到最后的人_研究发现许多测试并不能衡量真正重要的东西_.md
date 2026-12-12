---
eid: 70b65306d0c1
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:17'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLsKBfxXhsG3v1TiaKZ91OhvPQ4ZTBbcxsSGicUamIkFPI3iaJwHJ4pEuf4ZESodicBszyUEOFvNNQHicQ/0?wx_fmt=jpeg)

人工智能基准测试简直是个笑话——而LLM的开发者们才是笑到最后的人。研究发现许多测试并不能衡量真正重要的东西。
=======================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLsKBfxXhsG3v1TiaKZ91Ohvldx4pnFROphuKOIhNjkYIeRlG0tJ4ZGApybibNGoH1O1jpuNDjoDzrQ/640?wx_fmt=jpeg&from=appmsg)

人工智能公司经常吹嘘其模型在基准测试中的表现，以此作为技术和智力优势的标志。但这些被广泛用于市场营销的结果可能并不具有实际意义。

牛津互联网研究所 (OII) 和其他几所大学及组织的研究人员进行的一项研究\[https://openreview.net/pdf?id=mdA5lVvNcU\]发现，在 445 个自然语言处理和机器学习的 LLM 基准测试中，只有 16% 使用严格的科学方法来比较模型性能。

此外，大约一半的基准声称衡量推理能力或无害性等抽象概念，但没有提供这些术语的明确定义或如何衡量它们。

该研究的主要作者安德鲁·比恩在一份声明中表示：“基准测试几乎支撑了所有关于人工智能进步的说法。但如果没有共同的定义和可靠的衡量标准，就很难知道模型是在真正改进，还是只是看起来在改进。”

今年早些时候，OpenAI 发布 GPT-5 时，该公司的宣传重点是基准测试分数，例如 AIME 2025、SWE-bench Verified、Aider Polyglot、MMMU 和 HealthBench Hard 的分数。

这些测试会向人工智能模型提出一系列问题，模型开发者力求让他们的机器人尽可能多地回答这些问题。问题或挑战会根据测试的侧重点而有所不同。例如，对于像 AIME 2025 这样以数学为导向的基准测试，人工智能模型需要回答以下问题：

`Find the sum of all positive integers $n$ such that $n+2$ divides the product $3(n+3)(n^2+9)$.`

OpenAI当时表示：“GPT-5在数学（AIME 2025测试中，不使用工具的正确率达到94.6%）、实际编程（SWE-bench Verified测试中达到74.9%，Aider Polyglot测试中达到88%）、多模态理解（MMMU测试中达到84.2%）和健康（HealthBench Hard测试中达到46.2%）等领域均创下了新的最高水平——而且这些优势在日常使用中也得到了体现。凭借GPT-5 Pro的扩展推理能力，该模型在GPQA测试中也取得了新的最高水平，在不使用工具的情况下获得了88.4%的分数。”

但是，正如 OII 研究“衡量重要的东西：大型语言模型基准中的结构效度”中所指出的那样，27% 的审查基准依赖于便利抽样，这意味着样本数据是为了方便而选择的，而不是使用随机抽样或分层抽样等方法。

“例如，如果基准测试重复使用像 AIME 这样不允许使用计算器的考试中的题目，”该研究指出，“每道题中的数字都是为了方便进行基本算术运算而选择的。仅仅测试这些题目并不能预测学生在处理较大数字时的表现，而这正是 LLM 的弱项。”

OII研究的作者们制定了一份包含八项建议的清单，旨在改进基准测试。这些建议包括明确定义所测量的现象、做好应对污染的准备以及使用统计方法比较模型。除了OII之外，该研究的其他作者还分别来自洛桑联邦理工学院（EPFL）、斯坦福大学、慕尼黑工业大学、加州大学伯克利分校、英国人工智能安全研究所、魏岑鲍姆研究所和耶鲁大学。

Bean等人并非第一个质疑人工智能基准测试有效性的人。例如，今年2月，欧盟委员会联合研究中心的研究人员发表了一篇题为《我们能信任人工智能基准测试吗？人工智能评估当前问题的跨学科综述》的论文。 

正如我们当时指出的那样，该研究的作者发现“当前基准测试实践中存在一系列系统性缺陷，例如激励机制错位、结构效度问题、未知未知因素以及基准测试结果造假问题”。

至少有一些基准测试的设计者意识到了这些问题。就在 OII 研究公布的同一天，Arc Prize 基金会主席 Greg Kamradt 宣布启动“ ARC Prize Verified”项目。Arc Prize 基金会是一个非营利组织，负责管理基于通用人工智能抽象推理语料库 (ARC-AGI) 基准测试的奖项计划。该项目旨在提高对前沿系统在 ARC-AGI 基准测试上的评估严谨性。

Kamradt 指出，验证和测试的严格性是必要的，因为模型制作者或第三方报告的分数可能来自不同的数据集和提示方法，这使得比较变得困难。

“这造成了市场混乱，最终会阻碍我们衡量前沿人工智能进展的目标，”卡姆拉特解释说。

据报道，OpenAI 和微软各自制定了一套内部基准，用于衡量何时达到通用人工智能（AGI）的水平——OpenAI 将 AGI 模糊地定义为“通常比人类更聪明的 AI 系统”。这一里程碑对两家公司至关重要，因为它将使 OpenAI 解除其与微软之间的知识产权和 Azure API 独占协议。

据《The Information》报道，OpenAI 开发的 AI 系统若能创造至少 1000 亿美元的利润，即可达到这一通用人工智能 (AGI) 基准。事实证明，衡量金钱比衡量智能更容易。

theregister.com