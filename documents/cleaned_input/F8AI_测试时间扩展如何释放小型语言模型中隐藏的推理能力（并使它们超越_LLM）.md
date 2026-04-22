---
eid: 7d8b804b8511
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:17'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLlGjWSVMAOThaV0tq44FhoLNJ3qKibIAcjXiaZQQzfLWE3zvVEzeu64EwDop2dcgqmDkNvnCeK6cKg/0?wx_fmt=jpeg)

测试时间扩展如何释放小型语言模型中隐藏的推理能力（并使它们超越 LLM）
====================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![机器人版的思想者](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLlGjWSVMAOThaV0tq44Fhol8GftpmNpu5DjsooJqsRNxZLnMFViaiaxpGiaDqhNJtCVn39c03CcMQrw/640?wx_fmt=jpeg&from=appmsg)

上海人工智能实验室的一项新研究表明，在推理任务中，极小语言模型 (SLM) 的表现可以超越领先的大型语言模型 (LLM) 。作者表明，使用正确的工具和测试时间扩展技术，具有 10 亿个参数的 SLM 可以在复杂的数学基准测试中胜过 405B LLM。

在复杂的推理任务中部署 SLM 的能力非常有用，因为企业正在寻找在不同环境和应用程序中使用这些新模型的新方法。

测试时间扩展说明
--------

测试时间扩展 (TTS) 是在推理过程中为 LLM 提供额外的计算周期，以提高其在各种任务上的性能的过程。领先的推理模型（例如OpenAI o1和DeepSeek-R1）使用“内部 TTS”，这意味着它们通过生成一长串思路链(CoT) 标记来训练缓慢“思考”。

另一种方法是“外部 TTS”，即借助（顾名思义）外部帮助来增强模型性能。外部 TTS 适用于将现有模型重新用于推理任务，而无需进一步微调它们。外部 TTS 设置通常由“策略模型”（生成答案的主要 LLM）和评估策略模型答案的过程奖励模型 (PRM) 组成。这两个组件通过采样或搜索方法结合在一起。 

最简单的设置是“best-of-N”，其中策略模型生成多个答案，PRM 选择一个或多个最佳答案来组成最终响应。更高级的外部 TTS 方法使用搜索。在“集束搜索”中，模型将答案分解为多个步骤。

对于每个步骤，它会抽取多个答案并通过 PRM 运行它们。然后选择一个或多个合适的候选答案并生成下一步的答案。并且在“多样化验证器树搜索”（DVTS）中，该模型会生成多个答案分支，以创建一组更加多样化的候选答案，然后将它们合成最终答案。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlGjWSVMAOThaV0tq44FhoPRxT2Yy6gfIZmia0AJ8zvTjuN3iaVSRMcN8iawf0riceJuqYUqR41XUbibA/640?wx_fmt=png&from=appmsg)

_不同的测试时间缩放方法（来源：arXiv）_

什么是正确的扩展策略？
-----------

选择正确的 TTS 策略取决于多种因素。研究作者对不同的策略模型和 PRM 如何影响 TTS 方法的效率进行了系统调查。

他们的研究结果表明，效率在很大程度上取决于策略和 PRM 模型。例如，对于小型策略模型，基于搜索的方法优于 best-of-N。然而，对于大型策略模型，best-of-N 更有效，因为这些模型具有更好的推理能力，并且不需要奖励模型来验证其推理的每一步。

他们的研究结果还表明，正确的 TTS 策略取决于问题的难度。例如，对于参数少于 7B 的小型策略模型，best-of-N 更适合解决简单问题，而集束搜索更适合解决较难的问题。对于参数介于 7B 和 32B 之间的策略模型，多样化树搜索对于简单和中等问题表现良好，而集束搜索最适合解决困难问题。但对于大型策略模型（72B 参数及以上），best-of-N 是所有难度级别的最佳方法。

为什么小模型可以打败大模型
-------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlGjWSVMAOThaV0tq44FhoLhiahXRLbPLY4YFxbxFhpCNOAWctQ9ibvr2W9e8WYPQib7icLSMt9GBZLA/640?wx_fmt=png&from=appmsg)

_SLM 在 MATH 和 AIME-24 上的表现优于大型模型（来源：arXiv）_

基于这些发现，开发人员可以创建计算最优的 TTS 策略，该策略考虑策略模型、PRM 和问题难度，以充分利用计算预算来解决推理问题。

例如，研究人员发现，采用计算优化 TTS 策略的Llama-3.2-3B模型在两个复杂的数学基准测试 MATH-500 和 AIME24 上的表现优于 Llama-3.1-405B。这表明，在使用计算优化 TTS 策略时，SLM 的表现可以优于规模大 135 倍的模型。

在其他实验中，他们发现，如果采用正确的计算优化 TTS 策略，具有 5 亿个参数的 Qwen2.5 模型可以胜过GPT-4o。使用相同策略，DeepSeek-R1 的 1.5B 精简版本在 MATH-500 和 AIME24 上的表现优于 o1-preview 和 o1-mini。

当考虑训练和推理计算预算时，研究结果表明，通过计算优化的扩展策略，SLM 可以胜过更大的模型，但 FLOPS 却减少 100-1000 倍。

研究人员的结果表明，计算优化的 TTS 显著增强了语言模型的推理能力。然而，随着策略模型的增大，TTS 的提升逐渐减小。 

研究人员写道：“这表明 TTS 的有效性与策略模型的推理能力直接相关。具体来说，对于推理能力较弱的模型，扩展测试时间计算会带来显着的改进，而对于推理能力较强的模型，收益有限。”

这项研究证实，在应用计算优化的测试时间扩展方法时，SLM 的表现优于大型模型。虽然这项研究侧重于数学基准测试，但研究人员计划将他们的研究扩展到其他推理任务，例如编码和化学。