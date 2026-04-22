---
eid: 36d8634557bd
is_stale: false
matched_chains:
- alibaba
- breakthrough:architecture:DeepSeek.?V3
priority: 10
research_type: T2
source_account: 算泥
strategic_alert: true
triage_date: '2026-02-01 19:48:06'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoxL84iasfnDqXg4Ao2Ovuxd8BsCicZiafVUaVe1JicVnF16Y7QTV5oSEZ1VZx5EvtckD4N7SjRwfSOic1g/0?wx_fmt=jpeg)

字节跳动Seed团队开源Seed-OSS-36B大模型：512K超长上下文，推理能力刷新开源SOTA
==================================================

[算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

算泥社区是集 “AI 大模型开发服务 + 算法 + 算力” 于一体的开源生态社区，欢迎关注！

当整个AI社区还在为128K上下文窗口欢呼时，字节跳动Seed团队突然放出了一个“重磅炸弹”——Seed-OSS-36B，一个支持512K超长上下文的开源大模型。这一举动不仅让国内开源社区为之振奋，更是在全球AI领域掀起了一阵讨论热潮。

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoyCw9JLcBZzmaJeicmicVuOWyza8Lj3Yufl3Wsibe0k7U1QtFyicqKuL8Ng76l1zSu6RSr9IwiaMhbicPzw/640?wx_fmt=jpeg)

就在深夜，字节跳动Seed团队正式在Hugging Face和GitHub上发布了这个系列模型，采用Apache-2.0开源协议，可以免费用于学术研究和商业部署。这不禁让人想起OpenAI此前发布的GPT-OSS系列，Seed-OSS的命名方式，明显是在向OpenAI“致敬”。

512K上下文：碾压主流4倍长度
----------------

  

---

要说Seed-OSS最让人眼前一亮的特性，那必须是原生512K的超长上下文。目前主流的开源模型，比如DeepSeek V3.1的上下文窗口是128K，而Seed-OSS直接翻了4倍。

> 这个512K是在预训练阶段就构建好的，不是后期通过插值等方法硬撑上去的。

这意味着法律文档审查、长篇报告分析、复杂代码库理解等需要处理海量信息的专业场景，Seed-OSS都能轻松拿下。想象一下，一个模型能够一次性处理相当于1600页文本的内容，这将为AI应用带来怎样的可能性？

可控思维预算：让AI“思考”更智能
-----------------

  

---

Seed-OSS的另一大创新是引入了“思考预算"（Thinking Budget）机制。通过设定一个token数量，你就能控制模型思考的深度。

比如你设置512个token的预算，模型在推理过程中会这样工作：

    好的，让我一步步来解决这个问题。题目说的是… 我已经使用了129个token，还剩383个token可用。 使用幂法则，我们可以… 我已经使用了258个token，还剩254个token可用。 另外，记住… 我已经耗尽了token预算，现在开始给出答案。

对于简单任务，可以设置较小的预算让模型快速响应；对于复杂的数学推理或代码生成，你可以给更多预算让它深思熟虑。字节跳动建议使用512的整数倍（比如512、1K、2K、4K、8K或16K），因为模型在这些区间上经过了大量训练。

技术架构：成熟稳定的设计
------------

  

---

模型架构方面，Seed-OSS采用了成熟稳定的设计：

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxL84iasfnDqXg4Ao2Ovuxd8eAmnxNcoAADPJu3fniba2K7VsHwsOU6NvYxjfDjpHKqJ8HFiad3SftvA/640?wx_fmt=png&from=appmsg)

这是一个360亿参数的稠密模型（不是MoE），使用了RoPE位置编码、GQA注意力机制、RMSNorm归一化和SwiGLU激活函数。整个模型有64层，隐藏层维度5120，词汇表大小155K。

考虑到合成指令数据可能影响后训练研究，字节Seed团队提供了两个版本的基座模型，一个包含合成指令数据（性能更强），一个不包含（更纯净），为研究社区提供更多选择。

性能对比：多项基准测试开源SOTA
-----------------

  

---

那么这个模型的实际表现如何呢？

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxL84iasfnDqXg4Ao2Ovuxd8q4nEcVA2dH8Wo3BEnx3OSTncmdWb8wSrCdgphYXDru6MGHIJEV54MQ/640?wx_fmt=png&from=appmsg)

### 基础模型性能对比

在知识理解方面，Seed-OSS-36B-Base在MMLU-Pro上达到了65.1分，超过了同等规模的Qwen2.5-32B-Base的58.5分。在TriviaQA上更是拿下了82.1的高分。

推理能力的BBH基准测试得分87.7，直接刷新了开源模型的记录。在数学能力上，GSM8K达到90.8分，MATH的81.7分。Seed-OSS代码能力同样不俗，HumanEval得分76.8，MBPP达到80.6。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxL84iasfnDqXg4Ao2Ovuxd8N0M7y1OibXT32vmuDXkRYdCMsrNunS4yX6DLeI6icRDxM2WBzMK5E4tw/640?wx_fmt=png&from=appmsg)

### 指令微调模型表现

###   

指令微调版本Seed-OSS-36B-Instruct在AIME24数学竞赛题上达到了91.7分的成绩，仅次于OpenAI的OSS-20B。在LiveCodeBench v6编程基准上达到67.4分，在TAU1-Retail智能体任务上达到70.4分，在SWE-Bench Verified上达到56.0分，均为开源领域的SOTA水平。

并且这些成绩是用仅12T token训练出来的，相比之下，很多同规模模型的训练数据量都在15T以上。这展现了字节跳动团队高效的训练策略和数据质量控制能力。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxL84iasfnDqXg4Ao2Ovuxd8lnO3CqTCdcsribEv2sSysJyXkwkWeyvcGoFz1TXiadickFBUxYOFVOxdg/640?wx_fmt=png&from=appmsg)

训练效率对比
------

  

---

从训练效率来看，Seed-OSS-36B仅用12T tokens就达到了优异性能，而Qwen3-30B-A3B用了32T，Qwen2.5-32B用了18T。这表明字节跳动团队在训练策略和数据质量控制方面有着独到之处。

Seed-OSS-36B的发布在国内AI圈引起了广泛讨论。

“Seed-OSS-36B的512K超长上下文和可控思维预算机制，这两项技术在业界都是首创，展现了字节跳动团队的技术实力。”

另一位专注于大模型研究的大学教授评论：“Seed-OSS-36B在多项基准测试中取得SOTA成绩，尤其是在数学推理和代码能力方面，这对于推动开源大模型在科研和工业界的应用具有重要意义。”

在微博上，有网友评论道：“字节这次是真的下了血本啊，36B参数的模型完全开源，还支持商用，这对于国内AI创业者来说是个重大利好。”

从研究到商业的全方位覆盖
------------

  

---

Seed-OSS-36B的发布为AI应用带来了新的可能性。根据其技术特点，我们可以预见以下几个主要应用场景：

### 1\. 长文档处理与分析

凭借512K超长上下文能力，Seed-OSS-36B可以一次性处理大量文本，适用于：

*   法律文档审查与分析
    
*   长篇报告摘要与解读
    
*   学术论文深度理解与综述
    
*   复杂合同条款分析与风险识别
    

###   

### 2\. 复杂推理任务

###   

可控思维预算机制使Seed-OSS-36B在复杂推理任务中表现出色，适用于：

*   数学问题求解与证明
    
*   逻辑推理与决策支持
    
*   复杂代码生成与调试
    
*   多步骤问题解决
    

###   

### 3\. 智能体应用

###   

Seed-OSS-36B在智能体相关任务中表现优异，适用于：

*   自动化工具使用与操作
    
*   多步骤任务规划与执行
    
*   复杂问题分解与解决
    
*   人机协作与交互
    

  

---

字节Seed团队的开源版图
-------------

  

---

字节Seed团队成立于2023年，定位是“打造业界最先进的AI基础模型”，研究方向覆盖大语言模型、多模态、AI基础设施等多个前沿领域。

过去一年多时间里，已经陆续开源了多个有影响力的项目，只不过多是细分领域模型，而不是受关注的基座语言模型。

今年5月，他们发布了Seed-Coder，一个8B规模的代码生成模型，最大的创新是让LLM自己管理和筛选训练数据，大幅提升了代码生成能力。

紧接着又推出了BAGEL，一个能同时处理文本、图像和视频的统一多模态模型，真正实现了“万物皆可输入输出”。

更早之前，他们还发布了Seed Diffusion，这是一个基于离散状态扩散技术的实验性语言模型，在代码生成任务上实现了极高的推理速度。

为了支撑这些模型的训练，团队还开源了VeOmni，一个PyTorch原生的全模态分布式训练框架。

最近他们还搞了个Seed LiveInterpret端到端的同声传译模型，不仅翻译准确率高，延迟低，还能复刻说话人的声音特征。

随着Seed-OSS的开源，国产开源Base模型又添一员猛将。

Seed-OSS-36B的发布对开源大模型领域产生了深远影响。它填补了当前开源大模型在长上下文支持方面的空白，推动了自然语言处理、内容生成等方向的技术进步。

Seed-OSS-36B的开源策略（Apache-2.0许可证，允许商业使用）为企业和开发者提供了更多选择。这可能会促使其他科技公司也采取更开放的开源策略，进一步推动开源大模型生态的发展。

Seed-OSS-36B在多项基准测试中取得SOTA成绩，特别是在数学推理和代码能力方面

Seed-OSS-36B的可控思维预算机制为AI推理过程提供了新的控制方式，这可能会成为未来大模型设计的一个重要方向。

随着Seed-OSS-36B的开源，我们可以期待更多创新应用的出现。同时，业内也在期待字节跳动Seed团队未来可能发布的更大规模模型，如传闻中的200B MoE模型。

Seed-OSS-36B应该只是字节加入开源大模型社区的开始，后面应该有更多的开源模型。“

从技术发展趋势来看，未来大模型可能会在以下几个方向继续发展：

1.  更长的上下文窗口
    
2.  更高效的推理机制
    
3.  更强的多模态能力
    
4.  更好的可控性和可解释性
    
5.  更低的部署门槛
    

  

---

中国开源 VS 美国闭源？？后续如何发展，静待。

项目开源地址：

**GitHub****：** https://github.com/ByteDance-Seed/seed-oss

**HuggingFace：** https://huggingface.co/ByteDance-Seed

以上内容来源于算泥社区用户投稿。  

如果你是深耕算力技术的研究者、一线实践者，或是对算力生态、行业趋势、技术应用有独到见解的观察者，欢迎将你的思考与成果形成文字，发送至邮箱[\[email protected\]](/cdn-cgi/l/email-protection)投稿。

  

END

欢迎加入算泥开发者社群！这里有 AI 大模型、算法、算力的前沿交流，有开发者同行的互助探讨，更有从学习到落地的全链路支持 —— 期待和你一起在 AI 世界里深耕成长！

![图片](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoz1Qgewibut1jcznQdC7fDcclb0nTnKvnqkY0lKOS2Zs9d0qZbwlR8eQib3YSFkPeJaLgdrt8ZZhLBQ/640?wx_fmt=png&from=appmsg&watermark=1&wxfrom=5&wx_lazy=1&tp=webp)

修改于