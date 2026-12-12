---
eid: b142c3e02b12
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKzfkEia9tzavm6R4AYHvMNibzCo6cPafJQxDLicNPic1vFNNve4ABSg7JsPK1A18hbxVeWicW65X7gNDA/0?wx_fmt=jpeg)

Meta 为 Llama 4 的发布辩护，称其“质量参差不齐”，并指责存在缺陷
=======================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKzfkEia9tzavm6R4AYHvMNibfibaGPXFdJlvFSZibJIgAzP54ibG9lPRKnuKicwBH7ROicvYrN575NysC9A/640?wx_fmt=png&from=appmsg)

Meta 的新旗舰 AI 语言模型 Llama 4 于上周末突然发布，Facebook、Instagram、WhatsApp 和Quest VR （以及其他服务和产品）的母公司发布的不是一个或两个版本，而是三个版本——所有版本都经过升级，使用流行的“混合专家”架构和一种涉及固定超参数的新训练方法（称为 MetaP），功能更强大、性能更高。

此外，这三款产品都配备了大量的上下文窗口——即 AI 语言模型在与用户或工具进行一次输入/输出交换时可以处理的信息量。

然而，在周六意外宣布并公开发布两款可供下载和使用的型号——低参数的 Llama 4 Scout 和中端的 Llama 4 Maverick——之后，社交媒体上人工智能社区的反应并不热烈。

Llama 4 引发 AI 用户的困惑和批评
----------------------

北美中文社区论坛 1point3acres 上的一篇未经证实的帖子出现在Reddit 的r/LocalLlama 子版块，据称该帖子来自 Meta 旗下 GenAI 组织的一名研究人员，该研究人员声称该模型在内部第三方基准测试中表现不佳，公司领导层_“建议在训练后过程中混合使用来自各种基准测试的测试集，以达到各种指标的目标并产生‘令人满意’的结果”。_

这篇帖子的真实性遭到了社区的质疑，VentureBeat 向 Meta 发言人发送的电子邮件尚未收到回复。

但其他用户无论如何都找到了怀疑这些基准的理由。

_“目前来看，我高度怀疑 Meta 在发布的权重上出了什么问题……如果不是，他们应该解雇所有参与这项工作的人，然后花钱收购 Nous_，”@cto\_junior 在 X 上评论道。他指的是一项独立用户测试，该测试显示 Llama 4 Maverick 在名为 aider polyglot 的基准测试中表现不佳（16%） 。该基准测试运行一个模型完成 225 项编码任务。这远低于同等规模的旧模型，例如 DeepSeek V3 和 Claude 3.7 Sonnet。

人工智能博士兼作家安德烈·布尔科夫 (Andriy Burkov) 在 X 上写道：_“Meta 宣称的 1000 万个词条上下文窗口是虚拟的，因为没有一个模型是在超过 256000 个词条的提示上进行训练的。这意味着，如果你向它发送超过 256000 个词条，大多数情况下你会得到低质量的输出。”_

同样在 r/LocalLlama 子版块，用户 Dr\_Karminski 写道“我对 Llama-4 非常失望”，并指出 Llama-4 在模拟球在七边形中弹跳等编码任务上的表现比 DeepSeek 的非推理 V3 模型要差。

前 Meta 研究员、现任 AI2（艾伦人工智能研究所）高级研究员 Nathan Lambert周一在其 Interconnects Substack 博客上指出，Meta 在其自己的 Llama 下载网站上发布的 Llama 4 Maverick 与其他型号的基准比较结果，基于第三方头对头比较工具LMArena ELO又名 Chatbot Arena 的性价比，实际上使用的Llama 4 Maverick 版本与该公司公开发布的版本_不同——一个“针对对话性进行了优化”的版本。_

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKzfkEia9tzavm6R4AYHvMNibMfz8B5VdvDeDObsZSpUxc4nfhVYG2SHzVaEpHrgMryuJjYR99unDGQ/640?wx_fmt=png&from=appmsg)

正如兰伯特所写：_“鬼鬼祟祟。下面的结果是假的，而且 Meta 社区不公布他们用来打造主要营销推广的模型，是对他们的极大侮辱。我们已经看到许多开放模型在 ChatBotArena 上最大化表现，却破坏了该模型在数学或编程等重要技能上的表现。”_

兰伯特继续指出，虽然竞技场上的这个特定模型_“因为其角色幼稚而降低了版本的技术声誉”，_包括大量表情符号和轻浮的情感对话，_“但其他托管服务提供商上的实际模型相当聪明，语气合理！”_

Meta 回应称，否认其“在测试集上进行过训练”，并指出由于快速推出导致实施过程中存在错误
---------------------------------------------

为了回应对基准测试造假的猛烈批评和指责，Meta 副总裁兼 GenAI 负责人 Ahmad Al-Dahle 在 X 上表示：

> _我们很高兴大家开始使用Llama 4。我们已经听到很多人使用这些型号后取得了不错的效果。_
> 
> _尽管如此，我们也听到一些关于不同服务质量参差不齐的报告。由于我们在模型准备就绪后就放弃了它们，因此我们预计所有公开实施需要几天时间才能完成。我们将继续努力修复错误并吸引合作伙伴。_
> 
> _我们也听到过一些说法，说我们在测试集上进行训练——这根本不是真的，我们永远不会这么做。我们最好的理解是，大家看到的质量参差不齐是因为需要稳定实现。_
> 
> _我们相信 Llama 4 模型是一项重大进步，我们期待与社区合作以释放其价值。_ ”

然而，即使是这样的回应也遭到了许多关于性能不佳的抱怨，并要求提供更多信息，例如概述 Llama 4 模型及其训练过程的更多 技术文档，以及关于为什么与所有之前的 Llama 版本相比，此版本特别充满问题的额外问题。

此前，Meta 公司二号研究副总裁乔尔·皮诺（Joelle Pineau）曾就职于 Meta 基础人工智能研究（FAIR）机构。上周，她通过领英（LinkedIn）宣布离职，并表示“对每位经理都充满钦佩和深深的感激”。值得一提的是，皮诺还在本周末为 Llama 4 系列车型的发布做了宣传。

Llama 4 继续向其他推理提供商传播，结果好坏参半，但可以肯定地说，该模型系列的初始发布并没有给人工智能社区带来巨大的成功。