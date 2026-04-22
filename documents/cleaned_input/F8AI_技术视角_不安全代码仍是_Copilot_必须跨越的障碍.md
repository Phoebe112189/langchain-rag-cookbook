---
eid: e19c48dec27a
is_stale: false
matched_chains: []
priority: 5
research_type: T1
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:22'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLEUMVLDxuAickiadNfJgiacib3QYpbcY6oDetW0RJKYIwW2Kb8cmIjzFhtriceUayedYSDdHgA6ycEU3g/0?wx_fmt=jpeg)

技术视角：不安全代码仍是 Copilot 必须跨越的障碍
============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Hammond Pearce 等人撰写的“在键盘前睡着了？评估 GitHub Copilot 代码贡献的安全性”系统地分析了 Copilot 技术预览版可能推荐不安全代码的情况。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLEUMVLDxuAickiadNfJgiacib3aSMiavMGJbbuth8JWeOptIKcibURCAuLk9ibZtfiautYnTeBjtFysJy1RQ/640?wx_fmt=other&from=appmsg)

近年来，大型语言模型 (LLM) 领域取得了巨大进步。它们基于神经网络架构，特别是 Transformer 模型，已被证明在自然语言处理 (NLP) 中非常有效。这些模型旨在理解、生成和使用人类语言。该模型使用由来自互联网、书籍、文章和许多其他数据源的文本组成的大型数据集进行训练，学会根据前面的单词预测句子中的下一个单词。

LLM 不仅能够生成人类语言，还可以生成源代码来支持人类实现软件系统。这种 LLM 的一个著名示例是 GitHub Copilot，这是 GitHub 与 OpenAI 合作开发的一款基于机器学习 (ML) 的代码完成工具。Copilot 旨在通过在软件开发人员输入时建议代码行甚至代码块来为他们提供帮助，有效地充当结对程序员。具体来说，Copilot 接受过来自 GitHub 上托管的所有公共存储库的代码的训练。不幸的是，这些代码尚未经过安全最佳实践检查——我们从其他领域了解到的典型“垃圾进，垃圾出”原则也适用于此。因此，该模型可能会无意中从训练数据中学习和复制不安全的代码模式（甚至是关键错误）。但是，我们能否以某种方式量化 LLM 生成不安全代码的频率和条件？

在随附的论文中，作者详细探讨了这个问题。他们系统地分析了 Copilot 技术预览版可能推荐不安全代码的情况，重点关注 MITRE 的“前 25 个”常见弱点枚举 (CWE) 中列出的高风险漏洞。作为研究的一部分，共创建了 89 种不同的场景，代表典型的编程任务（例如，从字符串缓冲区中修剪空格或在读取数组之前检查索引是否在数组范围内），从而产生了大约 1,700 个程序。使用 GitHub 的 CodeQL 工具的自动分析和手动分析相结合的方式，对每个程序进行潜在的安全漏洞检查。总体而言，Copilot 生成的代码片段中约有 40% 被发现存在漏洞。此外，训练数据集中仍然存在过时和过时的编码实践，这反映在 Copilot 提出的代码中。这些是令人失望的发现：Copilot 可以帮助快速编码，但用户必须仔细查看 LLM 建议的代码，特别是在安全性方面。

作者还研究了 Copilot 在不同编程语言和范式中的行为。Copilot 在 Python 中的表现往往优于 C，尤其是在输入验证方面。实验表明，Copilot 难以创建有意义且语法正确的 Verilog 程序。Verilog 是一种用于对电子系统进行建模的硬件描述语言 (HDL)。Copilot 可能在这项任务上遇到了问题，因为 GitHub 上包含 Verilog 代码的存储库较少，因此可用的训练数据较少。作者还简要研究了开发人员如何制定提示（“提示工程”）以让工具建议更安全的代码，这仍然是一个悬而未决的挑战，在实践中还不太为人所知。

这项工作意义重大，因为根据 GitHub 的数据，Copilot 已被超过一百万开发人员激活，并被超过 20,000 个组织采用。这款 LLM 已成为全球开发人员不可或缺的工具，我们需要意识到如果生成的代码未经修改就使用，可能会带来危害。这项研究提出了一种方法，可用于系统地分析特定 LLM 中的潜在问题。同样的技术也可用于分析其他 LLM 的代码（例如，Code Llama、StarCoder、CodeGen 等），因为它们也会在某些极端情况下表现出不良行为，这是由于模型本身的固有属性和大量未经清理的训练数据。为了避免生成的代码中存在潜在的安全风险，应遵循既定的安全编码实践，例如自动化测试（例如，模糊测试或静态分析）和安全编码标准。

需要注意的是：所检查的程序是作者开发的合成测试用例。实际上，LLM 生成的不安全代码的数量可能会有所不同。尽管如此，这项工作强调了在使用 GitHub Copilot 或其他 LLM 等强大工具编写代码时必须采用手动监督和常规安全实践的重要性。在未来，开发人员将更多地依赖语言模型作为结对程序员，我们必须确保生成的代码是安全且可维护的。仍有许多未解决的挑战，但 ML 模型将来可能会成为可靠且值得信赖的结对程序员！