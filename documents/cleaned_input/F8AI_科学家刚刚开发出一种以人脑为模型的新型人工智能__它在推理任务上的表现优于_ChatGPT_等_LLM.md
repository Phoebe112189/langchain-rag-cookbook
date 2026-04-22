---
eid: aac2170aa2fc
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:25'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLjDrCIo5h1OWvPY09q0PcmlvCgL5Q4RTAPm6B9lZxf5FU8Rku6dDiclRoKUia7oQWVSk6QmIeRQVng/0?wx_fmt=jpeg)

科学家刚刚开发出一种以人脑为模型的新型人工智能——它在推理任务上的表现优于 ChatGPT 等 LLM
===================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

层次推理模型 (HRM) 系统以人脑处理复杂信息的方式建模，其在众所周知的难以超越的基准测试中超越了领先的 LLM。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLjDrCIo5h1OWvPY09q0PcmWPWdiaW647bsxw7FKoY8dDXHIFBb3BQynAoR4fnOX6uzavs5aAIW3tA/640?wx_fmt=jpeg&from=appmsg)

（图片来源：Eugene Mymrin/Getty Images）

  

科学家们开发了一种新型人工智能(AI) 模型，其推理方式与 ChatGPT 等大多数大型语言模型 (LLM) 不同，从而在关键基准测试中获得了更佳的性能。

这种新的推理人工智能被称为分层推理模型 (HRM)，其灵感来自于人类大脑中的分层和多时间尺度处理——不同大脑区域在不同持续时间（从毫秒到几分钟）内整合信息的方式。

新加坡人工智能公司 Sapient 的科学家表示，该推理模型能够实现更佳性能，工作效率更高，这得益于该模型所需的参数和训练示例更少。

科学家们在6月26日上传到预印本arXiv数据库（尚未经过同行评审）的一项研究（https://arxiv.org/abs/2506.21734）中表示，HRM模型在使用1000个训练样本的情况下拥有2700万个参数。相比之下，大多数先进的LLM模型拥有数十亿甚至数万亿个参数。虽然具体数字尚未公布，但一些估计表明，新发布的GPT-5拥有3万亿到5万亿个参数。

人工智能的新思维方式
----------

  

---

研究表明，当研究人员在ARC-AGI 基准测试 HRM 时——这是一项众所周知的严格考试，旨在测试模型距离实现通用人工智能(AGI) 的距离有多远——该系统取得了令人印象深刻的成果。

HRM 在 ARC-AGI-1 测试中得分为 40.3%，而 OpenAI 的 o3-mini-high 得分为 34.5%，Anthropic 的 Claude 3.7 得分为 21.2%，Deepseek R1 得分为 15.8%。在更严格的 ARC-AGI-2 测试中，HRM 得分为 5%，而 o3-mini-high 得分为 3%，Deepseek R1 得分为 1.3%，Claude 3.7 得分为 0.9%。

大多数高级 LLM 都采用思路链 (CoT) 推理，即将复杂问题分解为多个更简单的中间步骤，并用自然语言表达。CoT 通过将复杂的问题分解成易于理解的块，模拟了人类的思维过程。

但 Sapient 的科学家在研究中指出，CoT 存在关键缺陷，即“任务分解脆弱、数据要求高、延迟高”。

相反，HRM 通过两个模块，在单次前向传递中执行顺序推理任务，无需对中间步骤进行任何明确的监督。一个高级模块负责缓慢、抽象的规划，而一个低级模块则负责快速、详细的计算。这类似于人类大脑在不同区域处理信息的方式。

它通过应用迭代改进来运作——这是一种计算技术，通过反复改进初始近似值来提高解决方案的准确性——在几次短暂的“思考”中。每次思考都会考虑思考过程是否应该继续，还是应该作为初始提示的“最终”答案提交。

HRM 在诸如复杂数独谜题等传统 LLM 无法完成的挑战性任务上取得了近乎完美的表现，并且在迷宫中寻找最佳路径方面表现出色。

该论文尚未经过同行评审，但 ARC-AGI 基准的组织者在研究科学家在 GitHub 上开源他们的模型后，尝试为自己重现结果。

代表们在一篇博客文章中表示，尽管他们重现了这些数字，但他们发现了一些令人惊讶的事情，包括分层架构对性能的影响微乎其微——相反，在训练过程中存在一个记录不足的改进过程，这推动了性能的大幅提升。