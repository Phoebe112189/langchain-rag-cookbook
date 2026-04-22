---
eid: 6d7f015e46f3
is_stale: false
matched_chains:
- alibaba
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:20'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIrxU9U9ClKaNmP3C4NLglVxudVTNr77suSKibRAKnAibbltL8G2hEfjjeBib3oqjTaE6tLZBCzYHaWg/0?wx_fmt=jpeg)

阿里巴巴新开源模型 QwQ-32B 与 DeepSeek-R1 相当，但计算要求小得多
===========================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/sz_mmbiz_jpg/M3PrhSUICnFyh3mSjeFnaWpetwjNYWvCkQxTAvTic7FicTneolbCLNc9eDHekhIl4NQzLz7XLyAQiaaHtk2jjDN5g/640?wxfrom=12&tp=wxpic&usePicPrefetch=1&wx_fmt=jpeg)

Qwen 团队是中国电子商务巨头阿里巴巴的一个部门，该团队正在开发其不断壮大的开源 Qwen 大型语言模型 (LLM) 系列，推出了QwQ-32B，这是一种新的 320 亿参数推理模型，旨在通过强化学习 (RL) 提高复杂问题解决任务的性能。

该模型在Hugging Face和ModelScope上以开放权重形式提供，并获得了 Apache 2.0 许可。这意味着它可用于商业和研究用途，因此企业可以立即使用它来支持其产品和应用程序（即使是向客户收费的产品和应用程序）。

个人用户还可以通过Qwen Chat访问。

Quan-with-Questions 是阿里巴巴对 OpenAI 原始推理模型 o1 的回答
-----------------------------------------------

QwQ 是 Qwen-with-Questions 的缩写，由阿里巴巴于 2024 年 11 月首次推出，作为一种开源推理模型，旨在与OpenAI 的 o1-preview 竞争。

在发布时，该模型旨在通过在推理过程中审查和改进自身的反应来增强逻辑推理和规划，这种技术使其在数学和编码任务中特别有效。

QwQ 的初始版本具有 320 亿个参数和 32,000 个标记的上下文长度，阿里巴巴强调了其在 AIME 和 MATH 等数学基准以及 GPQA 等科学推理任务中超越 o1-preview 的能力。

尽管 QwQ 具有诸多优势，但其早期版本在 LiveCodeBench 等编程基准测试中表现不佳，而 OpenAI 的模型则在此类测试中占据优势。此外，与许多新兴推理模型一样，QwQ 也面临着语言混合和偶尔出现的循环推理循环等挑战。

然而，阿里巴巴决定采用 Apache 2.0 许可证发布该模型，确保开发人员和企业可以自由地采用和商业化它，将其与 OpenAI 的 o1 等专有替代品区分开来。

自 QwQ 首次发布以来，人工智能领域发生了迅速发展。传统 LLM 的局限性变得更加明显，缩放定律在性能改进方面产生的收益递减。

这种转变激发了人们对大型推理模型 (LRM) 的兴趣，LRM 是一种新型的人工智能系统，它使用推理时间推理和自我反思来提高准确性。其中包括OpenAI 的 o3 系列和来自竞争对手中国实验室 DeepSeek 的DeepSeek-R1，后者是香港量化分析公司 High-Flyer Capital Management 的分支机构，并取得了巨大成功。

网络流量分析和研究公司 SimilarWeb 的一份新报告发现，自 2024 年 1 月推出 R1 以来，DeepSeek 飙升，成为仅次于 OpenAI 的访问量最大的 AI 模型提供网站。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIrxU9U9ClKaNmP3C4NLglVxPqiahccSvP3x7LkvOln3EoSyXneicvIY7CjvyZl1BqynRAr279zgQ4A/640?wx_fmt=png&from=appmsg)

_来源_：_SimilarWeb、AI Global 生成式人工智能全球行业趋势_

阿里巴巴的最新版本 QwQ-32B 在这些进步的基础上，整合了 RL 和结构化自我提问，使其成为不断发展的以推理为重点的人工智能领域的有力竞争者。

通过多阶段强化学习提高性能
-------------

传统的指令调整模型通常难以应对困难的推理任务，但 Qwen 团队的研究表明，RL 可以显著提高模型解决复杂问题的能力。

QwQ-32B 在此想法的基础上，通过实施多阶段 RL 训练方法来增强数学推理、编码能力和一般问题解决能力。

该模型已与 DeepSeek-R1、o1-mini 和 DeepSeek-R1-Distilled-Qwen-32B 等领先替代方案进行了对比，尽管其参数比其中一些模型少，但仍表现出颇具竞争力的结果。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIrxU9U9ClKaNmP3C4NLglVenWBwflJZQQLWSlmrvvtDOicN0S3eIT66BXByXkoQHEvvS1gL1iauzgQ/640?wx_fmt=png&from=appmsg)

例如，虽然 DeepSeek-R1 使用 6710 亿个参数（其中 370 亿个参数被激活），但 QwQ-32B 却以更小的占用空间实现了相当的性能——通常需要GPU 上 24 GB 的 vRAM（Nvidia 的 H100 有 80GB），而运行完整的 DeepSeek R1（16 个 Nvidia A100 GPU）则需要超过1500 GB 的 vRAM——这凸显了 Qwen 的 RL 方法的效率。

QwQ-32B 遵循因果语言模型架构并包含多项优化：

*   64 个变换器层，具有 RoPE、SwiGLU、RMSNorm 和 Attention QKV 偏差；
*   广义查询注意力（GQA），有 40 个用于查询的注意力头和 8 个用于键值对的注意力头；
*   扩展上下文长度至 131,072 个标记，可以更好地处理长序列输入；
*   多阶段训练包括预训练、监督微调和 RL。

QwQ-32B 的 RL 过程分两个阶段执行：

1.  **数学和编码重点：**该模型使用准确性验证器进行数学推理，使用代码执行服务器进行编码任务训练。这种方法确保生成的答案在强化之前得到正确性的验证。
2.  **通用能力增强：**在第二阶段，该模型使用通用奖励模型和基于规则的验证器接受基于奖励的训练。此阶段改进了指令遵循、人类协调和代理推理，同时不损害其数学和编码能力。

这对企业决策者意味着什么
------------

对于企业领导者（包括首席执行官、首席技术官、IT 领导者、团队经理和 AI 应用程序开发人员）来说，QwQ-32B 代表着 AI 如何支持业务决策和技术创新的潜在转变。

凭借其 RL 驱动的推理能力，该模型可以提供更准确、结构化和情境感知的洞察，使其对于自动数据分析、战略规划、软件开发和智能自动化等用例具有价值。

希望部署 AI 解决方案来解决复杂问题、协助编码、财务建模或客户服务自动化的公司可能会发现 QwQ-32B 的效率是一个有吸引力的选择。此外，其开放权重可用性允许组织针对特定领域的应用程序微调和定制模型，而不受专有限制，使其成为企业 AI 战略的灵活选择。

该模型来自中国电子商务巨头，这可能会引起一些非中国用户的安全和偏见担忧，尤其是在使用 Qwen Chat 界面时。但与 DeepSeek-R1 一样，该模型可以在 Hugging Face 上下载和离线使用以及微调或重新训练，这表明这些问题可以相当容易地克服。它是 DeepSeek-R1 的可行替代方案。

AI 高级用户和影响者的早期反应
----------------

QwQ-32B 的发布已经引起了人工智能研发界的关注，多位开发人员和行业专业人士在 X（原 Twitter）上分享了他们的第一印象：

*   Hugging Face 的Vaibhav Srivastav (@reach\_vb)强调 QwQ-32B 的推理速度得益于提供商Hyperbolic Labs，称其“速度极快”，堪比顶级模型。他还指出，该模型“击败了 DeepSeek-R1 和采用 Apache 2.0 许可证的 OpenAI o1-mini”。
*   AI 新闻和谣言出版商Chubby (@kimmonismus)对该模型的性能印象深刻，强调 QwQ-32B 有时表现优于 DeepSeek-R1，尽管它小 20 倍。“天哪！Qwen 成功了！”他们写道。
*   **Hyperbolic Labs联合**创始人兼首席技术官Yuchen Jin (@Yuchenj\_UW)在发布时指出了效率的提升。“小模型太强大了！阿里巴巴 Qwen 发布了 QwQ-32B，这个推理模型击败了 DeepSeek-R1 (671B) 和 OpenAI o1-mini！”
*   Hugging Face 团队的另一位成员Erik Kaunismäki（@ErikKaum）强调了部署的简易性，他表示该模型可在 Hugging Face 端点上一键部署，开发人员无需进行大量设置即可访问。

代理能力
----

QwQ-32B 具有代理能力，使其能够根据环境反馈动态调整推理过程。

为了获得最佳性能，Qwen 团队建议使用以下推理设置：

*   **温度**：0.6
*   **最高点**：0.95
*   **TopK**：20-40之间
*   **YaRN Scaling**：建议用于处理长度超过 32,768 个 token 的序列

该模型支持使用高吞吐量推理框架 vLLM 进行部署。但是，vLLM 的当前实现仅支持静态 YaRN 缩放，无论输入长度如何，它都会保持固定的缩放因子。

未来发展
----

Qwen 的团队将 QwQ-32B 视为扩展 RL 以增强推理能力的第一步。展望未来，该团队计划：

*   进一步探索扩展 RL 以提高模型智能；
*   将代理与 RL 相结合，实现长期推理；
*   继续开发针对 RL 优化的基础模型；
*   通过更先进的训练技术迈向通用人工智能（AGI）。

通过 QwQ-32B，Qwen 团队将 RL 定位为下一代 AI 模型的关键驱动因素，证明扩展可以产生高性能和有效的推理系统。