---
eid: c052440b738a
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:25'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIrrpNcetUYqmHmWehPfT8d0w8Cfb3jgYAvZVJ8gvgQGbRkZx4Ax5rcXbf5AAMqOeP5OcxvnX3ZXQ/0?wx_fmt=jpeg)

重温氛围编码：从周末的混乱到可重复的工艺——《十种编码方法》续集
================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIrrpNcetUYqmHmWehPfT8diaSRMbE3ODWFYL1LtJvYehJX0JXYyPkiaQLUDNsLwSQCee9P5c5KdvoQ/640?wx_fmt=png&from=appmsg)

几周前，我们庆祝了氛围编码，认为它是一种快速、随意的代码草图，非常适合实验，但对于生产环境来说却很危险。从那时起，我一直在分析 Tom Blomfield 最近在 YC 的演讲。1他的教诲并不违背最初的精神，而是对其进行了拓展。不妨将本文视为第二部分，展示如何保持氛围，同时仍然交付你愿意维护的产品。

  

从计划/规范开始，即使是氛围

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIrrpNcetUYqmHmWehPfT8dmk0yJCUn2X6NJBianpckOJfvZf6HYGHHIpxyN5FPCibOlarobTgLqiaLA/640?wx_fmt=png&from=appmsg)

  

Tom 花了前十分钟反复强调一点：在动手之前，先和 LLM 一起制定一个计划。

一个轻量级的PLAN.md、与模型共同编写的计划，可以让你：

*   北极星
    
*   积压的“不该做的事”不影响你的差异
    
*   每次绿色测试运行后您可以勾选的复选框列表
    

保持计划的灵活性。用删除线划掉任务，而不是直接删除；纸质记录会提醒你为什么某个想法被推迟了。

  

Git 是你的重置按钮

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIrrpNcetUYqmHmWehPfT8d86qXRO0ia2z2akVsGFDMPf2jibYmib42Qx3v0GtHribPsEMRCg5vIUjicqw/640?wx_fmt=png&from=appmsg)

认真使用版本控制，提交所有有用的代码。如果你在 LLM 的学习中陷入困境，那么这git reset --hard HEAD就是你的逃生出口。每当 LLM 连续三次猜错，就删除该分支，并在干净的记录上重试唯一一次正确的尝试。你用历史换取清晰的思路，当代码是黏土而不是合同时，这笔交易是正确的。

  

测试驱动开发

人工编写测试用例（在规范中），LLM 编写实现。进行端到端测试（点击按钮，预期 JSON 格式）。有了这些工具，你可以：

1.  要求模型无所畏惧地重构
    
2.  怀疑出现幻觉时立即检测附带损害
    
3.  将每个通过的提交视为更多实验的检查点
    
      
    

结构化调试循环

演讲中最快的 bug 搜寻秘诀：

1.  将原始错误（无解释）粘贴到聊天中。
    
2.  如果模型在两个周期内没有修复任何问题，请运行git reset并尝试不同的模型，无论是 Claude、GPT-4.1 还是 Gemini。
    
3.  一旦修复出现，就在原始分支上重播它。
    

放弃部分进展可以防止藤壶效应，即你和人工智能都无法在之后推理出的半思考补丁层。

  

本地扩展模型的上下文

在线文档可能不太可靠。建议下载 API 文档，/docs并告诉代理“编码前请阅读”。并附上项目特定的说明文件（cursor‑rules.json等等.windsurf.md）。几位 YC 创始人维护着 300 行的规则手册，并声称一旦基础工作完成，开发速度就会提高三倍。

  

堆栈选择仍然很重要

像 Python、Java、JavaScript 这样的流行语言，以及像 Rails、React 这样的框架之所以能够脱颖而出，是因为数十年来的惯例积累了丰富的训练集。Rust、Zig 和 Elixir 则不然，至少目前如此。除非目标是通过艰苦的方式学习，否则请选择模型已经掌握的技术栈。

  

输入技巧：截图和语音

*   截取 UI 错误或灵感并直接粘贴；模型差异像素比散文更好。
    
*   使用Aqua或 macOS 语音控制听写提示。每分钟 140 个字的速度甚至比打字员还要快，而且标点符号错误几乎无关紧要。
    

  

重构、冲洗、重复

测试通过后，要求模型识别重复内容并进行压缩。文件越小，氛围就越清晰，未来提示也越好，从而让势头滚雪球般越滚越大。

  

那我们的原始规则又该如何呢？

即兴演奏的氛围依然存在，但现在有了专业实践的支撑。这可以称之为结构化的混乱。

氛围编码并非旨在取代工程严谨性；它旨在降低好奇心的成本。汤姆的策略展示了如何在保持创造力的同时，悄悄地搭建脚手架，防止周末项目因自身熵值过高而崩溃。

一如既往，分享你的战斗故事和应对技巧。我们的集体氛围只会更加浓烈。

  

Anup Jadhav