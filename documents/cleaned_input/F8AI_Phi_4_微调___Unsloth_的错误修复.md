---
eid: 944a4e9ae656
is_stale: false
matched_chains:
- storage:HBM
- fsd:Tesla
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJx0gtad5FwQU3sPptgKlV47zJXTnvGVGn6oOyicIhBModGRN6Im6hWBhvzs0yxGX32lb7OUhRN7wQ/0?wx_fmt=jpeg)

Phi-4 微调 + Unsloth 的错误修复
========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Phi-4 是微软的新 14B 模型，其性能可与 OpenAI 的 GPT-4o-mini 相媲美，现已在 Unsloth 中推出！我们发现并修复了 Phi-4 中的 4 个错误，大大提高了模型的准确性 - 详情如下。我们之前曾与 Google 和 Hugging Face 合作修复了 Gemma 错误，与 Meta 合作修复了 Llama 错误。

Unsloth 使 Phi-4 微调速度提高了 2 倍，内存使用量减少了 70%，并且支持 >128K 上下文长度，这比 48GB GPU 上的 Hugging Face + FA2 的 12K 长 12 倍。

我们将 Phi-4 转换为 Llama 的架构，以提高准确性和更易于使用。我们还在此处上传了修复后的 Phi-4 GGUF 和动态 4 位量化。

尝试通过我们的 Phi-4 (14B) Colab Notebook 进行微调，它适用于 Google 的免费 Tesla T4 16GB GPU。

  

 ![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csCepR3Ylcxdj7yUEzBI1nPkpOonIzMEVo14ybfJ34yZttARvQF59gPj8pHw6WGlgLnXjWgicFBmRll53sxribRvGia/640?wx_fmt=svg&from=appmsg) Phi-4 错误修复

  

1\. 标记器错误修复

有趣的是，Phi-4 标记器使用 <|endoftext|> 作为 BOS（句子开头）、EOS（句子结尾）和 PAD（填充）标记。主要问题是 EOS 标记错误 - 它应该是 <|im\_end|>。否则，您将在几代中得到 <|im\_end|><|endoftext|>。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4KYw9pSJzS5soespZYJK8uRB9MQdRHQQPQbiaCq0UZJOaIaPTLC5l5pw/640?wx_fmt=png&from=appmsg)

2\. 微调错误修复

填充标记应为指定的填充标记，如 Llama 中的标记 (<|finetune\_right\_pad\_id|>)，或者我们可以使用未经训练的标记 - 例如我们使用 <|dummy\_87|>。

3\. 聊天模板问题

Phi-4 标记器始终添加助手提示 - 只有在 add\_generation\_prompt 提示时才会这样做。大多数 LLM 服务库都要求非自动助手添加，这可能会在服务期间导致问题。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4aAZtxvmhMCtdaZdfEuptyjibTqdDNcjDu55CcIn5JTKk3kkqtwibfEuA/640?wx_fmt=png&from=appmsg)

💡 我们的修复有效吗？

Redditor 的多份报告显示我们的修复确实有效！例如，使用 Hugging Face OpenLLM 排行榜，我们看到我们的修复和 Phi-4 的 Llama-fication 比微软官方的 Phi-4 模型更好或相当！

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4QFYZibgQsHYznJ1jTn25tI7e8w6wkpDrXp4KNbEt6XsSPL45prRy9EA/640?wx_fmt=png&from=appmsg)

Reddit 评论显示我们的修复使 Phi-4 推理变得更好：

图 1：某人的内部多项选择测试显示我们的修复版本表现更好：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4aHKoXFXCnDBrib6KHzMTcOJX0icYVtNjPibQyTRjcHhWquIdqpkbxKQuw/640?wx_fmt=png&from=appmsg)

图表#2：告诉 Phi-4 画一幅房子的 ASCII 艺术图：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4I42EmPUgVCdHHGVHp3w3ERjNryjaiawObqArWxDT4UibMCHoiaC56ON2A/640?wx_fmt=png&from=appmsg)

🦙 Llama-fication

我们还将 Phi-4 直接移植到 Llama 架构中！这使得微调更加准确，因为 QKV 未合并，门/上也未合并。这使得 LoRA 微调可以为每个矩阵学习单独的 A 矩阵。在此处(https://docs.unsloth.ai/get-started/all-our-models)查看上传内容。

🐒 动态 4 位量化

我们上传了 4 位 bitsandbytes 预量化模型，以实现 4 倍更快的下载速度，但是，Unsloth 的动态 4 位量化表明我们不必量化所有层。这样可以大大提高准确度，同时仅使用 10% 以上的 VRAM。

我们上传了动态 4 位量化，其中某些层保留为 16 位。(https://huggingface.co/unsloth/phi-4-unsloth-bnb-4bit)

请参见下面的激活和权重误差分析图：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4Z1YCLeUq3LzbhABicCFtOaNykhcbKLGe8tVkyWYXW7qibgqic2BfjwexQ/640?wx_fmt=jpeg&from=appmsg)

🛠️ 微调 Phi-4

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4SkuextPUicE8vpYl6LXbtGdlkEQFVOhXJJgI9VZwL4voRIxRw3fIhYg/640?wx_fmt=png&from=appmsg)

Phi-4 微调适用于 15GB 以下 VRAM 的 Unsloth！它的速度也快了 2 倍，并且默认使用我们的动态 4 位量化以获得更高的准确性！推理速度也快了 2 倍！

尝试在我们的免费 Google Colab Notebook 中使用 Unsloth 对 Phi-4 进行微调。要查看我们其他的笔记本和模型上传，请访问我们的文档。

性能基准

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJx0gtad5FwQU3sPptgKlV4WCU975sGK1nqN8cgQorKmj4dic6aiaoibibyiaGE4iaS4bClVc35LmQl2LGg/640?wx_fmt=png&from=appmsg)

我们使用 Alpaca 数据集进行测试，批量大小为 2，梯度累积步长为 4，秩 = 32，并在所有线性层（q、k、v、o、gate、up、down）上应用 QLoRA。

Daniel & Michael Han