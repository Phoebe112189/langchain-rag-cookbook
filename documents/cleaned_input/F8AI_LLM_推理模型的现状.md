---
eid: c962ae1243f5
is_stale: false
matched_chains:
- asic:TPU
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:09'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90ATWbMtJAgvq7Mk6LVQ09ofxDDHXs8IdlcjFuCBuKXgpibWI6TWHWmNw/0?wx_fmt=jpeg)

LLM 推理模型的现状
===========

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

提高大型语言模型 (LLM) 的推理能力已成为 2025 年最热门的话题之一，这是有充分理由的。更强的推理能力使 LLM 能够解决更复杂的问题，使其在用户关心的广泛任务中更胜任。

在过去几周中，研究人员分享了大量改进推理的新策略，包括扩展推理时间计算、强化学习、监督微调和提炼。许多方法将这些技术结合起来以获得更大的效果。 

本文探讨了推理优化 LLM 的最新研究进展，特别关注自 DeepSeek R1 发布以来出现的推理时间计算扩展。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90hicwe7XBVGEsCwEGelJ5BHpVJBbA6sadWF6xOibEDmIFAxkoF9ZAkBIg/640?wx_fmt=jpeg&from=appmsg)

我在《理解推理 LLM》中解释了实现推理模型的四个主要类别。本文重点介绍推理时间缩放方法。

在 LLM 中实施和改进推理：四个主要类别

由于大多数读者可能已经熟悉 LLM 推理模型，因此我将简短地介绍其定义：基于 LLM 的推理模型是一种旨在通过生成中间步骤或结构化的“思维”过程来解决多步骤问题的 LLM。与仅共享最终答案的简单问答式 LLM 不同，推理模型要么明确显示其思维过程，要么在内部处理它，这有助于它们在复杂任务（例如谜题、编码挑战和数学问题）中表现更好。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90uibMFib5v81X9q4vLxBh6FNJbyyU0YY5PQeGg1v1syJZ3ElCJRib0uRhA/640?wx_fmt=jpeg&from=appmsg)

并排比较基本 LLM 的单行答案和推理 LLM 的解释性回应。

一般来说，有两种主要策略可以提高推理能力：（1）增加训练计算或（2）增加推理计算，也称为推理时间扩展或测试时间扩展。（推理计算是指训练后响应用户查询生成模型输出所需的处理能力。）

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90Suy1gItxIRl7Gyia90nepD2YZRdLAvKugmYLWxVMYZvjZrHv6PaAPVw/640?wx_fmt=jpeg&from=appmsg)

可以通过增加训练或测试时间计算来提高准确率，其中测试时间计算与推理时间计算和推理时间扩展同义。来源：带注释的图表来自 https://openai.com/index/learning-to-reason-with-llms/

请注意，上图显示我们似乎通过训练时间计算或测试时间计算来改进推理。然而，LLM 通常旨在通过结合大量训练时间计算（大量训练或微调，通常使用强化学习或专用数据）和增加测试时间计算（允许模型“思考更长时间”或在推理期间执行额外计算）来改进推理。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90ezqic0sscTqMk12pgLonrr3UNBVRh0DgAaugcsJdmicjyHuZcicdo1kvw/640?wx_fmt=jpeg&from=appmsg)

与推理时间缩放同义使用的许多术语。

为了理解推理模型是如何发展和改进的，我认为分别研究不同的技术仍然很有用。在我之前的文章《理解推理 LLM》中，我讨论了更精细的四类分类，如下图所示。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90fo6UoibccwWM34iaeNYxMULu1q6gicFMpMrfzO1rWODM0L5UN6gRySzMg/640?wx_fmt=jpeg&from=appmsg)

上图中的方法 2-4 通常会生成生成较长响应的模型，因为它们的输出中包含中间步骤和解释。由于推理成本会随响应长度而变化（例如，两倍长的响应需要两倍的计算量），因此这些训练方法本质上与推理扩展相关。然而，在本节关于推理时间计算扩展的内容中，我将特别关注明确调节生成标记数量的技术，无论是通过额外的采样策略、自我校正机制还是其他方法。

在本文中，我将重点介绍2025 年 1 月 22 日 DeepSeek R1 发布之后发布的关于扩展推理时间计算扩展的有趣的新研究论文和模型发布。（最初，我想在本文中涵盖所有类别的方法，但由于篇幅过长，我决定在未来发布一篇单独的文章，重点介绍训练时间计算方法。）

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90jmaJAwP2ibHov5HAzdmPYBs0d03CbicRyTkLNYJbhQKY45LMFp2UfHRA/640?wx_fmt=jpeg&from=appmsg)

我在上一篇文章《理解推理 LLM》（https://magazine.sebastianraschka.com/p/understanding-reasoning-llms）中讨论过 DeepSeek 推理模型的开发过程。

在我们研究推理时间计算扩展方法和推理模型的不同进展领域（重点关注推理时间计算扩展类别）之前，让我至少对所有不同类别进行简要概述。

1\. 推理时间计算扩展

此类别包括在推理时提高模型推理能力而无需训练或修改底层模型权重的方法。其核心思想是以增加计算资源换取提高性能，这有助于通过思路链推理和各种采样程序等技术使固定模型变得更强大。 

虽然我将推理时间计算扩展单独分类以关注此上下文中的方法，但需要注意的是，此技术可应用于任何 LLM。例如，OpenAI 使用强化学习开发了其 o1 模型，然后又利用了推理时间计算扩展。有趣的是，正如我在上一篇关于推理模型的文章（理解推理 LLM ）中所讨论的那样，DeepSeek R1 论文明确提到 R1 没有使用推理时间扩展。但是，他们承认，他们可以轻松地将其纳入 R1 部署或应用程序中。

2.纯强化学习

这种方法仅专注于强化学习 (RL) 来开发或提高推理能力。它通常涉及使用来自数学或编码领域的可验证奖励信号来训练模型。虽然 RL 允许模型开发更具战略性的思维和自我改进能力，但它也带来了奖励黑客、不稳定和高计算成本等挑战。

3.强化学习和监督微调

这种混合方法将 RL 与监督微调 (SFT) 相结合，以实现比纯 RL 更稳定、更通用的改进。通常，首先使用 SFT 在高质量指令数据上训练模型，然后使用 RL 进一步完善以优化特定行为。

4\. 监督微调和模型蒸馏

该方法通过在高质量标记数据集 (SFT) 上对模型进行指令微调来提高模型的推理能力。如果此高质量数据集由较大的 LLM 生成，则该方法在 LLM 上下文中也称为“知识蒸馏”或简称为“蒸馏”。但是，请注意，这与深度学习中的传统知识蒸馏略有不同，后者通常涉及不仅使用输出（标签）而且还使用较大的教师模型的逻辑来训练较小的模型。

  

推理时间计算扩展方法

上一节已经简要总结了推理时间计算扩展。在讨论此类别的最新研究之前，让我更详细地描述一下推理时间扩展。

推理时间扩展通过增加推理过程中的计算资源（“计算”）来改善 LLM 的推理能力。这可以改善推理能力的原因可以用一个简单的类比来说明：当给予人类更多思考时间时，他们会做出更好的反应，同样，LLM 也可以通过鼓励在生成过程中进行更多“思考”的技术来改进。

一种方法是提示工程，例如思路链 (CoT) 提示，其中“逐步思考”等短语会引导模型生成中间推理步骤。这可以提高复杂问题的准确性，但对于简单的事实查询而言则没有必要。由于 CoT 提示会生成更多标记，因此它们实际上使推理更加昂贵。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90JvWZ2vZKpOpC4Hh4Cx2z5ialHWXicicZUKTibYbu9aLb7ru5w9moU1HdNw/640?wx_fmt=jpeg&from=appmsg)

2022 年大型语言模型中的经典 CoT 提示的一个示例是零样本推理器论文 (https://arxiv.org/abs/2205.11916)。

另一种方法涉及投票和搜索策略，例如多数投票或集束搜索，通过选择最佳输出来改进响应。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90EFO7dYEz2eoTVkFX27zIZsbDKSwzBM7Xib8CcweeeCiavcZ6icuO3PXDA/640?wx_fmt=jpeg&from=appmsg)

不同的基于搜索的方法依赖于基于过程奖励的模型来选择最佳答案。注释图来自 LLM Test-Time Compute 论文，https://arxiv.org/abs/2408.03314

1.“s1：简单测试时间缩放”

本文的其余部分将重点介绍推理时间扩展类别的最新研究进展，以提高 LLM 的推理能力。首先，我将更详细地讨论一篇作为推理时间扩展示例的论文。

因此，该类别中最近一篇有趣的研究论文是s1：简单测试时间缩放（2025 年 1 月 31 日），它引入了所谓的“等待”标记，可以将其视为前面提到的“逐步思考”提示修改的更现代版本。

请注意，这涉及监督微调 (SFT) 来生成初始模型，因此它不是纯粹的推理时间扩展方法。但是，最终目标是通过推理时间扩展主动控制推理行为；因此，我认为这篇论文属于“1. 推理时间计算扩展”类别。

简而言之，他们的方法有两个：

1.  创建包含 1k 个包含推理痕迹的训练示例的精选 SFT 数据集。
    
2.  通过以下方式控制响应的长度：
    
3.  a) 附加“等待”标记，让 LLM 生成更长的响应、自我验证和自我纠正，或者
    
4.  b) 通过添加思考结束标记分隔符来停止生成（“最终答案：”）。他们称这种长度控制为“预算强制”。
    

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90XdZmWKLFlKO4gYHm6eo2f0Rr53jdfVtkaiafNjzM0IZRhYSWhTDlSMQ/640?wx_fmt=jpeg&from=appmsg)

插入“wait”标记以控制输出长度的图示。注释图来自 https://arxiv.org/abs/2501.19393。

预算强制可以看作是一种顺序推理扩展技术，因为它仍然一次生成一个 token（但数量更多）。相比之下，我们有多数表决等并行技术，可以聚合多个独立的完成。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90EjwH40EicGFOs6RJcxL2iaweJ6oyr9hdWEWibcH3KCnPePQbBjic46Iibbw/640?wx_fmt=jpeg&from=appmsg)

响应准确度与长度之间的相关性。注释图来自 https://arxiv.org/abs/2501.19393。

他们发现他们的强制预算方法比我讨论过的其他推理扩展技术（如多数表决）更有效。如果有什么需要批评或改进的地方，我希望看到更复杂的并行推理扩展方法的结果，如波束搜索、前瞻搜索，或谷歌去年发表的论文《扩展 LLM 测试时间计算优化比扩展模型参数更有效》中描述的最佳计算优化搜索。或者甚至与经典的顺序方法（如思维链提示（“逐步思考”））进行简单的比较。

无论如何，这是一篇非常有趣的论文和方法！

PS：为什么是“等待”标记？我猜研究人员受到了 DeepSeek-R1 论文中的“顿悟时刻”图的启发，研究人员看到 LLM 想出了类似“等一下，等一下。等一下。这是我可以在这里标记的顿悟时刻。” 的东西。这表明纯强化学习可以在 LLM 中诱导推理行为。

有趣的是，他们还尝试了其他标记，例如“嗯”，但发现“等待”的表现略好一些。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90YLxWblzRhiaib945ygCFciaHvYh9kPoaXOsesEKZKECFTC6P5MI5PfsOA/640?wx_fmt=jpeg&from=appmsg)

“等待”与“嗯”标记。注释图来自 https://arxiv.org/abs/2501.19393。

关于推理时间计算扩展的其他值得注意的研究论文

由于本月在推理模型研究方面非常活跃，我需要对其他论文的总结保持相对简短，以控制本文的合理长度。因此，下面是与推理时间计算扩展相关的其他有趣研究文章的简要总结，按出版日期升序排列。

如前所述，并非所有这些文章都完全属于推理时间计算扩展类别，因为其中一些文章还涉及特定训练。但是，这些论文的共同点是控制推理时间计算是一种特定的作用机制。（我将在后续文章中介绍的许多提炼或 SFT 方法将导致更长的响应，这可以看作是推理时间计算扩展的一种形式。但是，它们不会在推理过程中主动控制长度，这使得这些方法与此处介绍的方法不同。）

2.测试时间偏好优化

📄 1 月 22 日，测试时间偏好优化：通过迭代文本反馈进行动态对齐，https://arxiv.org/abs/2501.12895

测试时偏好优化 (TPO) 是一个迭代过程，在推理过程中将 LLM 输出与人类偏好对齐（这不会改变其底层模型权重）。在每次迭代中，模型：

针对给定的提示生成多个响应。

使用奖励模型对答案进行评分，以选择得分最高和最低的答案作为“选定”和“拒绝”的答案

提示模型比较和批评“选择”和“拒绝”的答案

通过将批评转换为文本建议来优化输出，以更新原始模型响应

通过迭代执行步骤 1-4，模型可以改进其原始响应。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90hoMdt5fdLfFB7BdaH5pctNOuYlPxDVsgYak23pNWnDSmBHVtwfllWQ/640?wx_fmt=jpeg&from=appmsg)

注释图来自“测试时间偏好优化：通过迭代文本反馈进行动态对齐”，https://arxiv.org/abs/2501.12895

3\. 思绪万千

📄 1 月 30 日，思绪万千：论 o1 类 LLM 的不足之处，https://arxiv.org/abs/2501.18585

研究人员探索了一种名为“思考不足”的现象，即推理模型频繁在推理路径之间切换，而不是完全专注于探索有希望的路径，从而降低了解决问题的准确性。

为了解决这个“思考不足”的问题，他们引入了一种称为思维转换惩罚（TIP）的方法，该方法修改了思维转换标记的逻辑，以阻止过早的推理路径转换。 

他们的方法不需要模型微调，并且通过经验提高了多个具有挑战性的测试集的准确性。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90PSTsd3TtdD99PvD7fo4Bgvy9PuPcI7GOXJNb0XBakMH1Yicy6qO9eFQ/640?wx_fmt=jpeg&from=appmsg)

注释图来自“思想无处不在：论 o1 类 LLM 的不足之处”，https://arxiv.org/abs/2501.18585

4\. 用推理时间计算换取对抗鲁棒性

📄 1 月 31 日，用推理时间计算换取对抗鲁棒性，https://arxiv.org/abs/2501.18841

在许多情况下，增加推理时间计算可以提高推理 LLM 的对抗鲁棒性，从而降低成功攻击的概率。与对抗训练不同，这种方法不需要任何特殊训练，也不需要事先了解特定的攻击类型。 

然而，也存在一些重要的例外。例如，在涉及策略模糊性或漏洞利用的设置中，改进的效果有限。此外，推理改进带来的鲁棒性提升可能会被“Think Less”和“Nerd Sniping”等新攻击策略所削弱。 

因此，虽然这些发现表明扩展推理时间计算可以提高 LLM 安全性，但仅靠这一点并不能完全解决对抗鲁棒性问题。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90hyFdk9y32BLS6rIvbv4ric32RKsMejVFhqLlzCPP7S4ztFNAGpqCxRA/640?wx_fmt=jpeg&from=appmsg)

注释图来自“Trading Inference-Time Compute for Adversarial Robustness”，https://arxiv.org/abs/2501.18841

5\. 联想链

📄 2 月 4 日，CoAT：用于增强大型语言模型推理的关联思维链框架，https://arxiv.org/abs/2502.02390

研究人员将经典的蒙特卡洛树搜索推理时间缩放与“联想记忆”相结合，后者在探索推理路径时充当 LLM 的知识库。使用这种所谓的联想记忆，LLM 可以更轻松地考虑早期的推理路径，并在生成响应时动态使用相关信息。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90ibY7IXz9mUib4YukIp5kjJNWicUOzX0I4cNTS2TXUvoJ5icj9JdRKeHpuQ/640?wx_fmt=jpeg&from=appmsg)

注释图来自“CoAT：用于增强大型语言模型推理的关联思维链框架”，https://arxiv.org/abs/2502.02390

6\. 后退一步，向前迈进

📄 2 月 6 日，退一步，向前迈进：自我回溯以增强语言模型的推理能力，https://arxiv.org/abs/2502.0440

本文提出了一种自回溯机制，允许 LLM 通过学习在训练和推理期间何时何地回溯来改进其推理能力。虽然训练涉及使用 <backtrack> 标记教模型识别和纠正次优推理路径，但关键贡献是基于推理时间树的搜索，它使用这种学习到的回溯能力来探索替代解决方案。 

独特之处在于，这种探索不需要依赖外部奖励模型（与我在本文“1. 推理时间计算扩展方法”部分开头提到的使用基于过程奖励模型的基于搜索的方法不同）。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90u4TjLOI4aYHqKck4g1wqeLHsqCvPehqhSVvO41ecEOOxJCI4Rc4OfQ/640?wx_fmt=jpeg&from=appmsg)

注释图来自《退一步，跃进一步：自我回溯以增强语言模型的推理》，https://arxiv.org/abs/2502.04404

我在这里添加了这篇论文，因为它主要关注提出的回溯推理时间缩放方法，该方法通过动态调整搜索深度和广度而不是从根本上改变训练范式来改进推理（尽管需要使用 <backtrack> 标记进行训练）。 

7\. 利用潜在推理扩展测试时间计算

📄 2 月 7 日，使用潜在推理扩展测试时间计算：一种循环深度方法，https://arxiv.org/abs/2502.05171

研究人员并没有通过生成更多 token 来改进推理，而是提出了一个模型，通过在潜在空间中迭代循环深度块来扩展推理时间计算。该块的功能类似于 RNN 中的隐藏状态，它允许模型改进其推理，而无需更长的 token 输出。 

然而，一个关键的缺点是缺乏明确的推理步骤，这（在我看来）对于人类的可解释性很有用，并且是思路链方法的一大优势。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90I1pA5vhLyCDibo9ejhfcay6MtBCRdUQC6oMsujRK8gVvfh9sjSyy8EA/640?wx_fmt=jpeg&from=appmsg)

注释图来自“使用潜在推理扩展测试时间计算：一种循环深度方法”，https://arxiv.org/abs/2502.05171

8\. 1B LLM 能超越 405B LLM 吗？

📄 2 月 10 日，1B LLM 能否超越 405B LLM？重新思考计算最优测试时间扩展，https://arxiv.org/abs/2502.06703

许多推理时间扩展技术依赖于采样，这需要过程奖励模型 (PRM) 来选择最佳解决方案。本文系统地分析了推理时间计算扩展如何与 PRM 和问题难度相互作用。 

研究人员开发了一种计算优化扩展策略，该策略可适应 PRM、策略模型和任务复杂性的选择。他们的结果表明，通过正确的推理时间扩展方法，1B 参数模型可以胜过缺乏推理时间扩展的 405B Llama 3 模型。 

同样，他们展示了具有推理时间缩放的 7B 模型如何超越 DeepSeek-R1，同时保持更高的推理效率。 

这些发现强调了推理时间扩展如何显著改善 LLM，其中具有正确推理计算预算的小型 LLM 可以胜过更大的模型。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90ia9kcGwDO4ubibHBQdHH4QJic4yNPc9dU2Pzu4aSVJMScaNGRvZDia1rnQ/640?wx_fmt=jpeg&from=appmsg)

注释图来自“1B LLM 能否超越 405B LLM？重新思考计算最优测试时间扩展”，https://arxiv.org/abs/2502.06703

9.学会根据测试时的反馈进行推理

📄 2 月 16 日，学习根据测试时的反馈进行推理，https://www.arxiv.org/abs/2502.12521

将其归类为推理时间或训练时间方法有点困难，因为它在推理时间优化了 LLM，改变了其权重参数。

因此，本文探讨了一种方法，让 LLM 在推理时从错误中吸取教训，而无需在提示中存储失败的尝试（这会很昂贵）。这种方法不是通过将之前的尝试添加到上下文中（顺序修订）或盲目生成新答案（并行采样）来完善答案的常用方法，而是在推理时更新模型的权重。

为此，作者引入了 OpTune，这是一个小型的可训练优化器，它根据模型在前一次尝试中所犯的错误更新模型的权重。这意味着模型会记住它做错了什么，而无需在提示/上下文中保留错误答案。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90XS8bS5I0DNjCBjXibsTNxv4Wvy3tEsI1f2IA8XVa5Q2nT9JHYbdiab6A/640?wx_fmt=jpeg&from=appmsg)

注释图来自“学习从测试时的反馈中推理” ，https://www.arxiv.org/abs/2502.12521

10\. LLM 推理和规划的推理时间计算

📄 2 月 18 日，LLM 推理和规划的推理时间计算：基准和见解，https://www.arxiv.org/abs/2502.12521

本文对推理和规划任务的各种推理时间计算扩展技术进行了基准测试，重点分析了它们在计算成本和性能之间的权衡。

作者对多种技术进行了评估，例如思路链、思路树和推理规划，涵盖了算术、逻辑、常识、算法推理和规划等十一项任务。 

主要发现是，虽然扩展推理时间计算可以提高推理能力，但没有一种技术能够在所有任务中始终优于其他技术。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90peL4JJOiah15fv2qcbrtgYickgcGZOCtgVQFWeaJyWzkrnhiawPa98FRg/640?wx_fmt=jpeg&from=appmsg)

注释图来自《LLM 推理和规划的推理时间计算：基准和见解》，https://www.arxiv.org/abs/2502.12521

11\. 内在思维转换器

📄 2 月 19 日，内在思维转换器：利用动态深度扩展来促进自适应内部思维，https://arxiv.org/abs/2502.13842

内部思维转换器 (ITT) 在推理过程中动态分配更多计算。与基于标准转换器的 LLM 中对所有标记使用固定深度（= 使用相同数量的层）不同，ITT 采用自适应标记路由为困难标记分配更多计算。这些困难标记多次通过同一层进行额外处理，从而增加了这些困难标记的推理计算预算。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90g7hB5Cicjen5nbyG17tsnC7H8jheqWPrl5Bw3eJ1g1IZcm1iaBPKOicZA/640?wx_fmt=jpeg&from=appmsg)

注释图来自“内在思考转换器：利用动态深度缩放来促进自适应内部思考”，https://arxiv.org/abs/2502.13842

12\. 代码生成的测试时间缩放

📄 2 月 20 日，S\*：代码生成的测试时间缩放，https://arxiv.org/abs/2502.14382

推理时间扩展可以通过并行扩展（生成多个答案）、顺序扩展（迭代地细化答案）或两者来实现，如 2024 年夏季的 Google 论文中所述（优化扩展 LLM 测试时间计算比扩展模型参数更有效）。

S\* 是一种专为代码生成设计的测试时计算扩展方法，可改善并行扩展（生成多个解决方案）和顺序扩展（迭代调试）。 

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90fVRqSLLGCXiczhLZMbPfXyRbZ4ib2tG9DAQcIcBBhlXNhBiangQfHLgZA/640?wx_fmt=jpeg&from=appmsg)

注释图来自“S\*：代码生成的测试时间缩放”，https://arxiv.org/abs/2502.14382

该方法分为两个阶段：

第一阶段：生成

该模型生成多个代码解决方案，并使用问题提示中提供的执行结果和测试用例迭代地完善它们。

可以将其想象成一场编码竞赛，其中模型提交解决方案、运行测试并修复错误：

1.模型生成多个候选解决方案。

2\. 每个解决方案都在公共测试用例（预定义的输入输出对）上执行。

3\. 如果解决方案失败（输出不正确或崩溃），模型会分析执行结果（错误、输出）并修改代码以改进它。

4\. 这个改进过程不断迭代，直到模型找到通过测试用例的解决方案。

例如，假设要求模型实现一个函数 is\_even(n)，该函数对于偶数返回 True，否则返回 False。

该模型的首次尝试可能是：

def is\_even(n):

    return n % 2  # ❌ Incorrect: should be \`== 0\`

  

该模型使用公共测试用例来测试此实现：

Input        Expected Model Output Status

is\_even(4) True        False        ❌ Fail

is\_even(3) False        True        ❌ Fail

  

在检查结果后，模型意识到 4 % 2 返回的是 0，而不是 True，因此修改了函数：

def is\_even(n):

    return n % 2 == 0  # ✅ Corrected

  

现在该函数通过了所有公共测试，完成了调试阶段。

第二阶段：选择

一旦多个解决方案通过了公开测试，模型必须选择最佳解决方案（如果可能）。这里，S\* 引入了自适应输入合成，以避免随机选择：

1\. 该模型比较了两种均通过公开测试的解决方案。

2\. 它会问自己：“我能否生成一个输入来揭示这些解决方案之间的差异？”

3\. 它创建一个新的测试输入并在其上运行两种解决方案。

4\. 如果一个解决方案产生了正确的输出而另一个失败了，那么模型会选择更好的一个。

5\. 如果两种解决方案的表现相同，模型将随机选择其中一个。

例如，考虑两种不同的实现is\_perfect\_square(n)：

import math

def is\_perfect\_square\_A(n):

    return math.isqrt(n) \*\* 2 == n

def is\_perfect\_square\_B(n):

    return math.sqrt(n).is\_integer()

两者都通过了提供的简单示例测试用例：

n = 25

print(is\_perfect\_square\_A(n))  # ✅ True (Correct)

print(is\_perfect\_square\_B(n))  # ✅ True (Correct)

但是当 LLM 生成边缘情况时，我们可以看到其中一个会失败，因此在这种情况下模型会选择解决方案 A：

n = 10\*\*16 + 1

print(is\_perfect\_square\_A(n))  # ✅ False (Correct)

print(is\_perfect\_square\_B(n))  # ❌ True (Incorrect)

13\. 草案链

📄 2 月 25 日，草稿链：少写，思考更快，https://arxiv.org/abs/2502.18600

研究人员观察到，虽然推理 LLM 通常会生成详细的逐步解释，但人类通常依赖仅捕捉基本信息的简洁草稿。 

受此启发，他们提出了 Chain of Draft (CoD)，这是一种提示策略，通过生成最少但信息丰富的中间步骤来减少冗长的内容。因此，从某种意义上说，这是一种推理时间扩展的方法，通过生成更少的 token 来提高推理时间扩展的效率。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE905Wx7uBJDpibiaZSncOZtO5LHdj3Im24C8aT3aZJzd5djMZrt55TVZxcQ/640?wx_fmt=jpeg&from=appmsg)

注释图来自《Chain of Draft: Thinking Faster by Writing Less》，https://arxiv.org/abs/2502.18600

从结果来看，CoD 似乎与标准提示一样简短，但与思维链 (CoT) 提示一样准确。正如我之前提到的，在我看来，推理模型的优势之一是用户可以阅读推理痕迹来学习并更好地评估/信任响应。CoD 在一定程度上削弱了 CoD 的优势。然而，它可能在不需要冗长的中间步骤的情况下非常有用，因为它可以加快生成速度，同时保持 CoT 的准确性。

14\. 更好的反馈和编辑模型

📄 3 月 6 日，专用反馈和编辑模型为开放式通用领域任务提供推理时间扩展能力，https://arxiv.org/abs/2503.04378

许多扩展推理时间推理的技术依赖于具有可验证答案的任务（如可检查的数学和代码），这使得它们难以应用于写作和一般问题解决等开放式任务。

为了解决可验证答案的这种限制，研究人员开发了一个系统，其中一个模型生成初始响应，另一个模型提供反馈（“反馈模型”），第三个模型根据该反馈改进响应（“编辑模型”）。

他们使用大量人工注释的响应和反馈数据集来训练这些专门的“反馈”和“编辑”模型。然后，这些模型通过在推理时间内生成更好的反馈和进行更有效的编辑来帮助改善响应。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJGsmVjadNFPCoAotWsTE90MVB6yJgkyQrg2RicbjQvY74aoWWWg0XCpicSfG10K0IxQODJM6M4h8xg/640?wx_fmt=png&from=appmsg)

  

结论

推理时间计算扩展已成为今年最热门的研究课题之一，它可以在不需要修改模型权重的情况下提高大型语言模型的推理能力。 

我上面总结的许多技术包括从简单的基于标记的干预（如“等待”标记）到复杂的基于搜索和优化的策略（如测试时间偏好优化和关联思维链）。 

从总体层面来看，一个反复出现的主题是，与标准方法相比，增加推理计算能力甚至可以让相对较小的模型实现显着的改进（在推理基准上）。 

这表明推理策略可以帮助缩小较小、更具成本效益的模型与较大模型之间的性能差距。 

成本警告

需要注意的是，推理时间扩展会增加推理成本，因此，是否使用具有大量推理扩展的小模型，还是训练更大的模型并使用较少或不使用推理扩展，是一个必须根据模型的使用量来计算的数学问题。

举例来说，使用重度推理时间缩放的 o1 模型实际上仍然比可能不使用推理时间缩放的更大的 GPT-4.5 模型稍微便宜一些。 

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90gTYGE3rQJ59C6Ctp45vLN8G95FaicK8FQpHiaIgnA6Bn3MS5emmicBNDw/640?wx_fmt=jpeg&from=appmsg)

（看看 GPT-4.5 在 o1 或 o3 风格的推理时间缩放下的表现如何将会很有趣。）

哪种技术？

然而，推理时间计算扩展并不是灵丹妙药。虽然蒙特卡洛树搜索、自回溯和动态深度扩展等方法可以显著提高推理性能，但其有效性仍然取决于任务和难度。正如一篇早期论文所表明的那样，没有一种推理时间计算扩展技术在所有任务中表现最佳。

此外，许多此类方法都以牺牲响应延迟为代价来提高推理能力，而响应缓慢可能会让某些用户感到厌烦。例如，如果我有简单的任务，我通常会从 o1 切换到 GPT4o，因为它的响应时间更快。

下一步

展望未来，我认为今年我们将看到更多围绕“通过推理时间计算扩展进行推理”研究的两个主要分支的论文： 

1\. 纯粹以开发达到基准的最佳模型为中心的研究。

2\. 涉及平衡不同推理任务之间的成本和性能权衡的研究。

无论哪种方式，推理时间计算扩展的优点在于它可以应用于任何类型的现有 LLM，以使其更好地完成特定任务。

按需思考

行业方面一个有趣的趋势就是我所说的“按需思考”。在 DeepSeek R1 发布之后，感觉各家公司都在争相为其产品添加推理功能。 

一个有趣的发展是，大多数 LLM 提供商开始为用户添加启用或禁用思考的选项。一个有趣的发展是，大多数 LLM 提供商现在允许用户启用或禁用这些“思考”功能。该机制并未公开分享，但它可能是具有回拨推理时间计算扩展的相同模型。 

例如，Claude 3.7 Sonnet和Grok 3现在具有用户可以为其模型启用的“思考”功能，而 OpenAI 则要求用户在模型之间切换。例如，如果他们想使用显式推理模型，则可以使用 GPT4o/4.5 和 o1/o3-mini。然而，OpenAI 首席执行官提到，GPT4.5 很可能是他们的最后一个模型，它没有明确的推理或“思考”模式。在开源方面，甚至 IBM 也为他们的Granite 模型添加了一个显式的“思考”切换。

总体而言，无论是通过推理时间还是训练时间计算扩展来增加推理能力的趋势都是 2025 年 LLM 向前迈出的重要一步。 

随着时间的推移，我预计推理将不再被视为可选或特殊功能，而是成为标准，就像指令微调或 RLHF 调整模型现在成为原始预训练模型的标准一样。

如前所述，由于推理研究活动非常活跃，本文仅关注推理时间计算长度，因为它的长度已经很长。