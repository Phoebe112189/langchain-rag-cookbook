---
eid: 14f8a7994f52
is_stale: false
matched_chains:
- core:NVIDIA
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKibsszsvVmPbftWDLJvLwAP5HhlfVhGAmCmKGSjoVyt6bz3q64nfJibQVGzFVf2XiaqCWjIIcbZ9yIg/0?wx_fmt=jpeg)

注意力机制如何保持语言模型的稳定
================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

#### TL;DR

我们发现了语言模型在长对话中灾难性失败的原因：当为了节省内存而移除旧标记时，模型会产生完全乱码。我们发现模型将大量注意力倾倒在前几个标记上，作为“注意力sink”——因为softmax要求权重总和为1，所以这些地方用来存放未使用的注意力。我们的解决方案StreamingLLM只需永久保留这前4个标记，同时滑动窗口处理其他所有标记，从而能够稳定处理400多万个标记，而不是仅仅数千个。这种机制现已应用于HuggingFace、NVIDIA TensorRT-LLM和OpenAI的最新模型中。

  

本周，OpenAI 发布了其首个开源大型语言模型 GPT-OSS-20B 和 GPT-OSS-120B，成为头条新闻。技术文档中隐藏着一个引人入胜的架构细节：加入了**注意力sink机制**。

他们的实现为每个注意力头的 softmax 计算添加了一个可训练的标量值：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPOibuia2RFJjlVrTSNJm2NToJZe4VRWgiaBKekXMUAfNSRxfQUyRSnZRQQ/640?wx_fmt=png&from=appmsg)

这种简单的修改——每个注意力头只添加一个可学习的参数——使得模型在需要时“不关注任何标记”，OpenAI 的模型卡明确将这一设计选择归功于我们的_StreamingLLM_工作。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPSOy2XcYZePqSQOQjVqx4Gs2smPH0AQVW511TjPqvzvRcssEZfoJvFw/640?wx_fmt=png&from=appmsg)

_OpenAI 的__GPT-OSS-20B 模型卡解释了注意力下沉机制，将设计与我们的研究直接联系起来。‍_

在 OpenAI 的主要版本中看到这个功能，与我 2023 年夏天在 Meta 实习期间开始的研究直接相关，当时我的任务是解决一个看似简单的问题：

> 如何让语言模型处理比训练时更长的对话？

**这是关于注意力sink**的故事：我们如何发现每个 Transformer 所依赖的这种机制，为什么它对模型稳定性至关重要，以及这项研究如何进入生产 AI 系统。

### **流媒体挑战**

2023 年夏初，我面临着一个基本问题：

_我们如何才能让语言模型处理比训练时更长的对话？_

这一挑战影响着现实世界中所有人工智能应用。设想一个正在进行对话的聊天机器人——它需要了解最近的上下文，但它无法承受每次生成新词时都重新处理整个对话历史记录。计算成本将呈二次方增长，使长时间对话的成本高得令人望而却步。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPia9s1pOde9NekuxyBt3xRf8iceK2KicyxXY6hCeJZZjdvYugw6HO82VmQ/640?wx_fmt=png&from=appmsg)

密集注意力机制具有平方时间复杂度和不断增加的缓存大小。当文本长度超过预训练文本长度时，其性能会下降。‍

显而易见的解决方案似乎是**滑动窗口方法**：保留一个固定大小的缓存，用于保存最新令牌的内部状态（它们的键和值向量，称为键值缓存），并随着对话的增长而丢弃最旧的令牌。这种方法很高效，但正如我们发现的那样，它失败得非常惨。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPoJltFPLbqBr7ibw25oEM4HQLKmFonlWHgb8echtiaoE7gADK8h4fwyIw/640?wx_fmt=png&from=appmsg)

窗口注意力机制会缓存最近 token 的键值对。虽然推理效率很高，但一旦起始 token 的键值对被逐出，性能就会急剧下降。

我们的实验揭示了一个令人震惊且出乎意料的结果：当我们从缓存中删除最开始的几个标记时，模型的性能就彻底崩溃了。困惑度（即模型预测与真实值之间的差距）急剧上升。原本能够生成完美连贯文本的模型突然开始产生完全无意义的文本。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAP5Cuz1lGvPiaqk7epA9Cia12ZnvqLFwdiclPVGUOcSuJ8nUHWbaTxkHMGw/640?wx_fmt=png&from=appmsg)

_当初始令牌从缓存中被驱逐时，模型的困惑度就会急剧上升，这表明灾难性的失败。_

这很令人费解。前几个标记通常只包含很少的语义信息——有时只是一个序列起始标记，或者像“the”或“a”这样的常用词。为什么删除这些看似无关紧要的标记会导致如此灾难性的失败？

### **发现：当注意力转向sink时**

当我开始将 Llama-2 等模型中的注意力模式可视化时，一个一致且出乎意料的模式出现了。在大多数层中，大量的注意力都被引向序列中的第一个标记。无论当前标记试图预测什么，它通常都会“回头”看向开头。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPJuuVfGRIQbP63yK9UCWGrmNgF4RchXkJNz1e6X588bxibaVjFvmFicFQ/640?wx_fmt=png&from=appmsg)

_注意力可视化显示，重点关注 LLaMA-2 中多个层的第一个标记。‍_

这种行为让我想起了本科学习的图论。_在有向图中，_**_sink节点_**_被定义为没有向外连接的顶点——它接收来自其他节点的流，但不会将其传递出去。_这些初始标记的行为类似：它们吸收了整个序列的注意力。这个类比让我将它们称为“**注意力sink”**。‍

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPCGdq0YsAawquUfVNXKloU8sgQ6SBPWGxdrJtP83D2eATTAkjCyjbkg/640?wx_fmt=png&from=appmsg)

_有向图中sink的可视化表示。（来源：mathworld.wolfram.com）_

#### **数学基础**

这种行为背后的数学原理揭示了 Transformer 架构的一个基本约束。在注意力机制中，我们使用 softmax 函数计算注意力权重：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPG7pB7YIMbhT7ibJJib0BxhLobY2ibo9RgqYS6LquncLMDgH9kd4QjCVVg/640?wx_fmt=png&from=appmsg)

softmax 函数强制所有注意力权重之和正好为 1.0：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPfPllnHyGaGcu66sFcibKguvKlVvHvMn4nSiaRkfibic403iaJtSn1gCcfRg/640?wx_fmt=png&from=appmsg)

‍

这就创造了埃文·米勒雄辩地描述的一种“震耳欲聋的民主，不允许弃权”。每个注意力头_都必须_将注意力分配到某个地方，即使它没有任何有意义的信息可以提供。

当一个 token 遇到没有特别相关的上下文需要关注时，强制的注意力“预算”会去哪里呢？实际上，某些位置（尤其是初始 token）由于在训练样本中始终存在，往往具有略高的基线得分。这种微小的偏差会通过训练被放大，导致这些位置演变成专门的储存库，用于存放原本未使用的注意力——充当计算压力阀。

#### **并非新现象**

这种现象并非新鲜事。研究人员在 BERT 中也观察到了类似的模式，其中“令人惊讶的是，大量的注意力集中在分隔符 \[SEP\] 和句点上”，他们认为这些符号被模型当作了一种无操作。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPiaFOvpVe9qqQ606agiaEo83eZt43CmKMib88sUlLEZUeT8lLgxUV9ibIPw/640?wx_fmt=png&from=appmsg)

BERT 模型重点关注 \[SEP\] 和句号。

我们小组在 2020 年进行的一项关于基于注意力分数的标记修剪的研究也发现 GPT-2 保留了其初始标记，尽管我们没有深入研究这一观察结果。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAP6A3257prkf5ibTWejmq19kiaQibSQiaCjvVHvKH20LoibL7qDP8ap9c4Uyg/640?wx_fmt=png&from=appmsg)

初始标记始终保存在SpAtten 中。

同年夏天，在 Meta 中，研究视觉转换器的研究人员也发现了类似的行为，他们观察到模型会将无信息的背景块重新用作计算便笺簿。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAP2UrznTIF9Y8gSP0Qicl30zDmXHDwt8lAPa5T9Z3pTTS6bPBZpC1dE4g/640?wx_fmt=png&from=appmsg)

在 ViT 中，高注意力标记通常出现在信息量较低的背景区域。

#### **启示录**

我们的发现突然解释了为什么滑动窗口方法会如此灾难性地失败。当我们移除这些初始标记时，我们不仅仅是移除了旧的上下文——我们还移除了softmax函数中很大一部分的分母，从而破坏了模型维持注意力稳定性的基本机制。我们无意中移除了它的压力阀。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPhxbooEYdD3AhHl9KQqF7zllJyibugsgVyVWU3hyHSojHSPSJSuy9Zsw/640?wx_fmt=png&from=appmsg)

_说明当注意力sink被移除时滑动窗口方法为何会失败。_

  

### **简单的解决办法：不要扔掉sink**

理解这个问题让我们找到了一个几乎令人尴尬的简单解决方案：如果这些已经训练好的模型迫切需要注意力sink，为什么干脆不把它们扔掉呢？

我们的工作**StreamingLLM**对标准键值缓存管理进行了一项出人意料的直接修改。我们不再像丢弃其他令牌那样丢弃前几个令牌，而是永久保留它们的键和值状态，同时为其他所有令牌维护一个滑动窗口。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPmxm7cUV4jichQDjibjTbQaoiboPdLpUw94Fecm6YLcVfDb853tUQViab6Q/640?wx_fmt=png&from=appmsg)

_图表比较了标准滑动窗口和 StreamingLLM 方法，其中前几个“sink”令牌始终保存在缓存中。_

实现起来再简单不过了：

    # StreamingLLM: Always keep the first few tokens as attention sinks

结果令人瞩目。像 LLaMA 这样的模型，之前处理几千个 token 后就崩溃了，现在却能在处理**400 万个 token**时保持稳定的困惑度——处理的序列比其原始训练上下文长几个数量级。我们只需遵循模型现有的注意力模式，就解锁了无限长度的生成。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPe6owQOW0LY7pVlOVmP18ibnlFcozWYEFkht8EU1OeyLYFu7z4QHlXEg/640?wx_fmt=png&from=appmsg)

_StreamingLLM 的困惑度在 400 万个标记中保持较低且稳定，而其他方法则失败了。_

‍

### **但为什么是四个sink？训练前的问题**

这一成功引发了一个耐人寻味的后续问题：为什么我们需要保留**四个**注意力sink？我们只用一个就够了吗？

出于好奇心，我们进行了预训练实验。我们从零开始训练了两个完全相同的 1.6 亿个参数模型——一个采用标准训练，另一个在每个训练样本的开头都包含一个专用的 \[SINK\] 标记。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPJoxQQZBStyO6SexDG8K9xW7DNnXGTM1708tIkaiaW3VhPscVg92cI7Q/640?wx_fmt=png&from=appmsg)

_在预训练期间添加sink令牌有利于模型在多个 NLP 基准测试中的收敛趋势和零样本性能。‍_

结果揭示了一些深刻的道理：使用专用sink标记训练的模型在流媒体播放期间只需要**一个**注意力sink，而原始模型则需要**四个**重新利用的内容标记才能保持稳定性。此外，使用专用sink的模型在训练过程中实际上收敛得更好。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPQib7ujw7VbUfP6N5zPibZxRH8L339ibWG7oGt3X0y7bJD8j22yicOcwyEQ/640?wx_fmt=png&from=appmsg)

_在没有专用sink的情况下进行训练并使用 SoftMax-off-by-one（零sink）仍然需要多个初始标记来稳定性能 - 表明有多个隐式sink - 而仅一个可学习的sink标记就足够了。_

该实验表明，模型可以学会更有效地使用专门构建的注意力sink，而不是劫持现有的内容标记——这一发现将影响注意力机制从头开始的设计方式。

### **通往同一解决方案的两条路径：我们的设计 vs. OpenAI 的设计**

有趣的是，OpenAI 最近的实现代表了解决同一问题的不同方法。我们在序列开始时使用了一个专用的sink令牌 k 0 ：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPrcztuXsEFFgBmLvDic2HHwNIe9UqVibdJ6diaN9wIntAML8uDqoticlU1Q/640?wx_fmt=png&from=appmsg)

OpenAI 使用通用标量方法简化了这一过程：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPBgsQN2ibVNbpQ02PH2U6EMKhzJQyMIckkuy6LPic0HYm9BvTEG0icuKug/640?wx_fmt=png&from=appmsg)

关键区别在于灵活性与简单性。我们的方法学习一个完整的 token 嵌入，它可以与每个查询进行不同的交互——根据学习到的表征，某些 token 可能比其他 token 更“需要”sink。OpenAI 的标量方法则添加了一个可学习的单一值，充当通用的安全阀，无论其内容如何，所有 token 都适用。  

OpenAI 的设计参数效率更高——每个注意力头只需一个标量，而不是完整的键值嵌入——并且更容易融入现有架构。我们的方法可能提供更强的表达能力，但需要修改训练数据以包含sink标记。两者都成功地解决了根本问题：当注意力没有有意义的事情需要关注时，如何让注意力转移到其他地方。

### **Sink背后的科学：最新发现**

自我们开展工作以来，研究人员加深了对注意力sink出现的原因及其功能的理解。

Barbero 等人已经证明，注意力sink就像“压力阀”，可以防止研究人员所说的**“过度混合”** ——一种病态，即处理长序列的深度模型会模糊标记之间的重要区别。注意力sink的存在会将注意力从其他标记上转移开，从而限制信息（和噪声）的传播，并产生更稳定的嵌入。这种效应在更大的模型中更为明显；LLaMA 3.1 405B 的**注意力头中，高达 80% 的**注意力都存在注意力sink。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPnmib28cJ5DkzwKMAq8wNnzD4AnicJUkr48UXibc0Mozkt2cZYId7miczEg/640?wx_fmt=png&from=appmsg)

_研究表明，sink会减缓信息的混合，从而使 Transformer 更加健壮。扰动（红色）在有sink（右）的情况下的扩散比没有sink（左）的情况下的扩散要小。（来源：__Barbero 等人__）_

Gu 等人将sink的形成归因于 Softmax 正则化的基本约束。正如我们之前提到的，当注意力权重总和必须为 1.0 时，模型需要一个默认位置来分配其注意力预算。值得注意的是，用其他不受此约束的注意力操作替换 Softmax 可以完全阻止sink的形成。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAP5bl71kBqYYk4AztXsNKUjFuwh3MR8fibiaF15ZSUmkIibxs01NGU6emMw/640?wx_fmt=png&from=appmsg)

_Gu 等人__的表格__展示了 KV 偏差如何阻止sink形成。‍_

#### **实际应用**

这些洞见启发了实际应用。Sun等人直接将可学习的键值参数（**KV 偏差**）引入注意力机制，发现这种设计可以缓解推理过程中出现的大量激活——本质上与我们的可学习sink实验方法相同。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPmmrqbMxNdMxicsKibz3eoh7PnDOIIUWY57owTypGl3y2bfXY3EO7ibGeA/640?wx_fmt=png&from=appmsg)

_Sun 等人的图表__展示了可学习的 KV 偏差的架构添加。_

基于这种理解，Son 等人的**“CushionCache”**使用了精心设计的注意力sink前缀，通过减少激活异常值来改善模型量化。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPiaMtaTb1ueroEgsSMTMw3f3YsrFFGq0N02pbicib4ud3CD1ytj3NTQNhw/640?wx_fmt=png&from=appmsg)

_CushionCache（Son 等人）等技术__使用sink来控制激活尖峰，从而改善量化。_

鉴于注意力集中sink和量化稳定性之间的这种联系，值得推测的是，OpenAI 内置的注意力sink机制可能在其开源模型中部分实现**积极的 4 位权重量化。**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKibsszsvVmPbftWDLJvLwAPKWruQcxGgzCiaGzHG7SQ9NGh9mWicu0DBRaOQEUaOibYQm1iamlQGH4NBg/640?wx_fmt=png&from=appmsg)

OpenAI在其开源模型中采用 的积极的 4 位量化可能受益于内置的注意力sink机制，这有助于防止通常困扰极端量化的激活异常值。

  

### **从研究到现实**

最初是我实习期间遇到的一个实际工程问题，如今已发展成为对 Transformer 架构的根本性洞察。我们发现的注意力sink机制已被整个行业采用，并应用于 OpenAI 模型等生产系统，并启发了量化和模型优化领域的新研究方向。

采用速度惊人。到 2023 年 10 月，英特尔将 StreamingLLM 集成到其 Transformers 扩展中，仅需 3 行代码即可在 CPU 上实现连续的 LLM 推理。2023 年 12 月，该技术迎来了爆发式增长：HuggingFace 将注意力sink集成到其主要的 Transformers 分支中；几天后，卡内基梅隆大学 (CMU)、华盛顿大学 (UW) 和 OctoAI 的研究人员演示了如何在 iPhone 上直接运行无休止的 LLM 生成，并指出“注意力sink对于更长时间的生成和更少的内存需求尤为有用”。这一势头持续到 2024 年，NVIDIA 于 1 月将 StreamingLLM 集成到 TensorRT-LLM 中。现在，在 2025 年 8 月，OpenAI 发布了内置注意力sink参数的开源模型，使该机制从研究发现到生产实施完成了完整的循环。

有时，重大发现并非源于宏大的理论突破，而是源于仔细探究他人可能忽略的奇特细节。在我们的案例中，我们探究了几个看似毫无意义的标记为何如此重要，最终发现了每个 Transformer 模型都依赖的机制——一个显而易见却又隐藏的机制。

参考
--

1.  **Xiao, G., Tian, Y., Chen, B., Han, S., & Lewis, M.** (2024)._具有注意力sink机制的高效流式语言模型_。
2.  **OpenAI** (2025)。GPT _\-OSS 模型卡片_。https ://cdn.openai.com/pdf/419b6906-9da6-406c-a19d-1bb078ac7637/oai\_gpt-oss\_model\_card.pdf
3.  **Miller, E.** (2021)。_注意力分散了一点_。https ://www.evanmiller.org/attention-is-off-by-one.html
4.  **Clark, K., Khandelwal, U., Levy, O., & Manning, CD** (2019). _BERT 关注什么？BERT 注意力机制分析_。
5.  **Wang, H., Zhang, Z., & Han, S.** (2020). SpAtten：基于级联标记和头部剪枝的高效稀疏注意力架构。
6.  **Darcet, T.、Oquab, M.、Mairal, J. 和 Bojanowski, P.** (2024)。_视觉变压器需要寄存器。_
7.  **Barbero, F., Arroyo, Á., Gu, X., Perivolaropoulos, C., Bronstein, M., Veličković, P., & Pascanu, R.** (2024)._为什么 LLM  要关注第一个标记？_
8.  **顾晓燕, 庞婷, 杜晨, 刘倩, 张锋, 杜晨, 和王艳**(2024)._注意力sink在语言模型中出现时：一个实证视角_。
9.  **Sun, M., Chen, X., Kolter, JZ, & Liu, Z.** (2024)._大型语言模型中的大规模激活_。
10.  **Son, S., Park, W., Han, W., Kim, K., & Lee, J.** (2024)。_前缀注意力sink可以减轻大型语言模型量化的激活异常值_。
11.  **Wolfram 研究公司**(2024)。_有向图Sink_。https ://mathworld.wolfram.com/DigraphSink.html

  

Guangxuan Xiao