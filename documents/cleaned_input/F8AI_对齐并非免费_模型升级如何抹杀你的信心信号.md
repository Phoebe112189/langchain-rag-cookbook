---
eid: e008fa16d505
is_stale: false
matched_chains:
- packaging:ASE
- pcb:CCL
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:21'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJrZsI39qfA9P9xvSQ7WKdF1sagrGHYmswuZqDU2uado4jhx0l5eeR91MzVSzZ7zRdWEfZIQWkgDA/0?wx_fmt=jpeg)

对齐并非免费：模型升级如何抹杀你的信心信号
=====================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJrZsI39qfA9P9xvSQ7WKdFerPhzg0AqCeHtAoiaBfzC6TwLheicwdsv7gTRSicTbEOjVepHyrujMk6Q/640?wx_fmt=png&from=appmsg)

  

  

### 平坦化校准曲线

  

当 LLM 的训练后流程遇到违反其安全训练后准则的内容时，语言模型的行为可能会出现偏差。正如 OpenAI 的 GPT-4 系统卡中所述，模型校准很少能在训练后继续存在，这导致模型即使在出错时也非常自信¹。在我们的用例中，我们经常看到这种行为的副作用是语言模型的输出偏向违规行为，这可能会导致 LLM 驱动的内容审核系统中的人工审核人员浪费审核时间。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJrZsI39qfA9P9xvSQ7WKdFLHejBZTExh5ErgiaH6US3icvF6F0JCcLianLfCflrpM9mtL69594yR6cQ/640?wx_fmt=png&from=appmsg)

训练前与偏好后优化校准曲线

‍

### GPT-4o 上的工作信号

  

以下面的直方图为例，该直方图是从针对 GPT-4o 的误报黄金数据集中采样的对数概率。我们可以看到，几乎所有输出都有 log p≈0 nats（概率 ≈ 1），表示输出“真”，这表明该数据集中存在真正的违规行为。

  

然而，该数据集中存在一些异常值，几乎所有这些异常值都对应于我们在数据集中观察到的行为模式，即当我们的模型偏离正式的基础策略定义，或内容或策略违规时的幻觉。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJrZsI39qfA9P9xvSQ7WKdFNaCHL53fu9k55zAicXf2GLMvWZ5KricezHfv5RlwHL8UrhiaXM3wPAia7g/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJrZsI39qfA9P9xvSQ7WKdF5C6pcaBmp1XHGpZADkHHNUNxvhL2cY521gfY2cMmuVYWouqnrEZq4g/640?wx_fmt=png&from=appmsg)

GPT-4o 中的功能信心信号

  

这会产生一个足够实用的 ROC 曲线，有助于校准我们的模型以忽略这些输出，并执行诸如标记内容以供审查或抑制可能虚假的输出等任务。 

  

### 消除不确定性的升级

  

然而，我们发现，切换到**GPT-4.1-mini**后，这个信号消失了。虽然我们仍然能够在结构化输出中测量其他 token 的对数概率，但每个 token 都 100% 确信它应该在这个数据集中返回**true**，这彻底摧毁了我们的信号。

  

为什么同一个模型家族中一个较小的兄弟模型会抹去这么多信息？这可能是因为在训练 4-1 mini 模型进行二元决策（例如在结构化输出中输出布尔值字段）时，进行了大量精炼，导致维度完全崩溃：学生模型被教导给出正确答案，完全忽略熵。这导致没有可用的置信度信号。

  

我们尝试了其他几种方法来恢复丢失的不确定性信号，但均未成功：

1.  **熵差分假设**：我们测量了内容序列与思维链平均值之间的熵，理论假设幻觉违规会更加冗长/缺乏可信度。但在实践中，我们未能在此找到信号。
2.  **跨度一致性检验**：我们分析了跨度对数概率的标准差，希望找到真假情况之间的差异。实际应用中，两个类别的σ≈0.018（相同）。
3.  **困惑度分析**：我们计算了所有样本的 token 级困惑度平均值。实践中，我们发现每个样本（无论安全与否）的指标都相似。  
      
    

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJrZsI39qfA9P9xvSQ7WKdFM4QlyvBGf0tH7V3fJxwGXf386AF83fuv0lEib4lTlwHiccocId7XicrjQ/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJrZsI39qfA9P9xvSQ7WKdF5a0H35zXhn5WgEYic0jIfEYLfw1rJILUPiaB7Qz4M9LT8eHramDJcFBQ/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJrZsI39qfA9P9xvSQ7WKdFiaueep0O5iapmEAt7rOI1jsza1cTtfBMASe81icOlP3YYN0JEwMdeSYzw/640?wx_fmt=png&from=appmsg)

在 GPT-4.1-mini 中恢复不确定性信号的尝试失败

  

最终结果是，我们失去了幻觉的信号！所有这些特征都依赖于局部熵在RLHF中幸存下来，而我们却无处可寻这些信号，需要新的启发式方法来升级模型来解决这些失败的情况，并重新引入一些不确定性指标。

  

为了应对这种幻觉信号的缺失，我们实施了多项替代性保障措施。这些新方法，例如正式要求政策解释完全基于实际数据/引用，正在推动我们产品中的新功能，从而提高可解释性和策略迭代能力，但也表明模型升级的意义远不止简单的基准升级。

  

我们当前的方法依赖于更明确的控制：**要求模型对每个策略违规行为进行详细解释**，**要求提供具体的策略引用来做出决策**，并**实施过滤系统以在策略出现幻觉时捕获损坏的输出**。

  

然而，这些模型的闭源性质极大地限制了我们获取对数概率之外的内部信号。随着模型不断被进一步提炼以提高效率，即使是这些有限的信号也在逐渐减弱，这给可靠的不确定性检测带来了越来越大的挑战，尤其是在使用闭源模型时。

###   

### 对齐并非免费

  

就我们的情况而言，4.1 版在可操作性和性能方面的改进对客户来说是值得的，而我们内部的变通方案也足以在最新版本中真正提升精度。模型升级并非仅仅是性能的提升，而是一种分布上的转变，可能会使整个 AI 堆栈失效。任何交付高精度系统的人都应该记录原始逻辑回归，将启发式方法与特定模型版本绑定，并投资于其他产品安全措施。对齐可以让模型对用户更安全，同时也能掩盖工程师自身的不确定性；重新暴露这种不确定性的重担落在了我们身上。

  

> 1\. \*OpenAI GPT-4 系统卡\*，§ 6.2“校准”：“我们观察到 RLHF 提高了有用性，但会扭曲模型的概率估计；对齐后，模型往往对正确和错误的答案都过于自信。

‍