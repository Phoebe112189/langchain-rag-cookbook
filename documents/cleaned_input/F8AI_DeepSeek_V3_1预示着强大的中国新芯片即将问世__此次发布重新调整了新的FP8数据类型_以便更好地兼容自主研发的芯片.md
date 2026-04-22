---
eid: 9ef3bb0c1bc6
is_stale: false
matched_chains:
- alibaba
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:11'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cY88FYEQZTMS5QUOCibt41f9jgoLNia7LI7OjYMeicicPCKVNjGPersSudg/0?wx_fmt=jpeg)

DeepSeek V3.1预示着强大的中国新芯片即将问世——此次发布重新调整了新的FP8数据类型，以便更好地兼容自主研发的芯片
===============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cYwVCUpWeVvm3PMns8xIG8bAqb62eaJ4nUibslbzZasJrA6kE8eibhfhA/640?wx_fmt=jpeg&from=appmsg)

  

中国人工智能宠儿 DeepSeek 发布了其旗舰大型语言模型的更新版本，该公司声称该模型已经针对新一代自主研发的芯片进行了优化。

据 DeepSeek 称，它使用 UE8M0 数据类型训练了新的 V3.1 模型，扩展了Nvidia 等公司已经支持的FP8 格式。

该组织在微信评论中澄清说，这一变化是为了应对新一代芯片的到来。该公司写道：“UE8M0 FP8 是为即将发布的下一代国产芯片设计的。”

低精度数据类型具有诸多优势，包括减少内存消耗，并提高推理和训练的吞吐量。然而，值得注意的是，DeepSeek 已经在使用 FP8，特别是 E4M3 类型。因此，切换到 UE8M0 似乎更多是为了兼容性，而非效率。

DeepSeek 尚未透露其新模型可使用的芯片来源，但据报道，这家人工智能初创公司一直与华为密切合作，利用其 Ascend 系列神经处理单元 (NPU) 进行训练和推理。

我们上个月看过的华为 CloudMatrix 机架系统所采用的 Ascend 910C本身并不支持 FP8，这表明这家 IT 巨头可能正在研发更强大的加速器。

上周有报道称，DeepSeek 曾尝试在华为的 Ascend 加速器上训练其下一代 R2 模型，但未能成功，最终转而使用 Nvidia H20 加速器。目前，据称 DeepSeek 正在评估华为加速器的推理性能。

目前尚不清楚所谓的 R2 是指本周发布的 V3.1 型号还是即将推出的型号。

### 并不是那么新

###   

DeepSeek V3.1 并不是一个真正的新模型。它是根据早期 V3 检查点进行训练的。

尽管如此，LLM 确实有望带来显著的改进。在 V3.1 中，DeepSeek 不再区分其“思考”模型和“非思考”模型。V3.1 在一个模型中支持两种范式，并使用一对聊天模板在两者之间切换。因此，该公司的聊天机器人界面现在不再引用 R1 了。

建立一个能够进行推理和非推理输出的统一模型的想法并不新鲜。阿里巴巴今年早些时候曾尝试过类似的做法，但在发现该功能会降低其 Qwen 3 模型的质量后放弃了这个想法。

至少在基准测试中，DeepSeek V3.1 似乎避免了这个问题。与 V3 相比，新版本的非思考模型在各方面都取得了显著的提升。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cACEnia32svbkWD5uu3lyuavEhZica2ZGWicFH8chIBq1SHrm1gI3D8sJg/640?wx_fmt=jpeg&from=appmsg)

这是 DeepSeek 将其新的混合推理模型与 R1 进行比较的结果 

启用思考功能后，模型的收益较为温和。然而，这并不能完全说明问题，DeepSeek 指出，该模型现在需要的思考令牌比以前少得多，这应该有助于降低与模型服务相关的成本。

说到词条，DeepSeek 将其上下文窗口（可以理解为短期记忆）中的词条数量从 65,536 个提升到了 131,072 个。虽然这是一个显著的进步，但仍然落后于其他能够处理百万级词条上下文的中国模型，例如 Qwen3。

DeepSeek 还宣称在工具和函数调用能力方面取得了显著进步，这对于必须动态检索外部工具和数据的代理 AI 工作负载至关重要。

例如，在针对自主浏览器使用任务的基准测试 Browsecomp 中，DeepSeek v3.1 获得了 30 分，而 R1 的 5 月份更新版本获得了 8.9 分。

除了通过其聊天机器人服务和 API 端点进行访问之外，DeepSeek 还提供了基础模型和指令调整模型的模式权重，可在Hugging Face和ModeScope上下载。

theregister.com