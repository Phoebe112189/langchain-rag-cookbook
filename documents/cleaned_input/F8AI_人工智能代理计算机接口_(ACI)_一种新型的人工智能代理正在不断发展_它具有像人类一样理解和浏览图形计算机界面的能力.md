---
eid: b308e6b26675
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL8swKyxnQ8agGVyXXtFHWgib81W3ibibYEYAo5qsehnZ5nZicczBfghib8LQpicfoscEXsLpk5wH9t1rbA/0?wx_fmt=jpeg)

人工智能代理计算机接口 (ACI)：一种新型的人工智能代理正在不断发展，它具有像人类一样理解和浏览图形计算机界面的能力
===========================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

介绍
==

**基础模型**的最新进展，尤其是**大型语言模型 (LLM)**和**多模式语言模型 (MLM)**，使得**AI 代理**能够完成复杂的任务。

一些具有视觉功能的**AI 代理**利用**MLM**来解释图形用户界面 (GUI) 并与之交互，模拟人类与 GUI 交互的方式。通过执行单击和键入等操作来满足用户请求。

**本研究回顾并描绘了人工智能代理计算机接口 (ACI)**的进展，重点关注数据、框架和应用方面的创新。

图形用户界面 (GUI)
============

由于图形用户界面 (GUI) 是人与数字设备之间的主要交互点，因此让 AI 代理模拟人类才有意义。

由于用户界面已经存在，因此不需要 API 或额外的应用程序集成。

**直到最近， AI代理**像人类一样与GUI交互的想法似乎还是难以想象的。

这一突破得益于**两项关键进步：**

1.  开发具有推理和行动能力的**人工智能代理，并将视觉能力集成到语言模型中。**
2.  视觉**功能**使这些模型能够分析屏幕截图，为符号推理和与图形界面的有效交互提供视觉环境。

  

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhL8swKyxnQ8agGVyXXtFHWg8F9QfBq6Cez0LmhwMVLGT7QicPkDazX6IIZeJpicb9wRLUsDk7ShfK9g/640?wx_fmt=gif&from=appmsg)

  

框架
==

下面的矩阵展示了一段时间内纯文本和文本与视觉 AI 代理的发展。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL8swKyxnQ8agGVyXXtFHWgPOxPkht6CKpV0jwcLL8W4qIaO8wAAfOPZDZoVWgEctp5pichkqGe97w/640?wx_fmt=png&from=appmsg)

  

这个矩阵是探索现有 ACI 框架的一个非常好的起点。需要注意的是，AI 代理本身并不是语言模型。

AI 代理以一个或多个语言模型为骨干，在模型具有视觉功能的情况下，模型需要为 AI 代理提供此功能。

AI 代理是一个作为模型扩展的框架，下图展示了人机交互 AI 代理的基本架构。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL8swKyxnQ8agGVyXXtFHWgwY6S4jI9OXHBFrUnqokdjoWNuWVRMEcic3TQdh2VzFwr9LnVP60Mic1g/640?wx_fmt=jpeg&from=appmsg)

  

AI代理架构
======

我个人喜欢 AI 代理计算机接口 (ACI) 这个术语，但该研究使用了 GUI 代理这个术语……

原则上，GUI Agent 旨在自动控制设备完成用户指定的任务。

它们处理用户的查询和设备当前的 UI 状态，然后执行一系列类似人类的操作来实现所需的结果。

这些代理通常由五个关键组件组成：

**GUI 感知器，**分析设备的界面。  
**任务规划器，**将任务分解为可操作的步骤。  
**决策者，**选择最佳行动。  
**记忆检索器，**访问相关的过去交互或数据。  
**执行器**，在设备上执行计划的操作。

这种结构存在多种变体。例如，一个框架包括专门的代理，用于规划、决策和反思，以有效地引导移动设备操作。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL8swKyxnQ8agGVyXXtFHWgsgia0sPeMlrzx94iaUiciaSQYRbl7FmmEo6DDHicfrTkouSTyrkqvlvibjcg/640?wx_fmt=png&from=appmsg)

  

最后
==

由于界面的多变性和动态性，处理跨不同 GUI 的复杂、多步骤任务尤其具有挑战性。

此外，推理效率也是一个关键因素。

人类对响应时间非常敏感，200 毫秒以下的延迟通常被认为是可以接受的，而较长的延迟会很快降低用户体验。

当前的 GUI 代理通常面临以秒为单位的推理和通信延迟，严重影响用户满意度。最小化这些延迟或使 (M)LLM 能够直接在移动设备上运行是一项迫切需要解决的挑战。

  

https://arxiv.org/abs/2411.04890