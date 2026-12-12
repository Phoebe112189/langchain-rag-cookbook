---
eid: 56ba202e3865
is_stale: false
matched_chains:
- asic:TPU
priority: 7
publish_date: '2025-07-27'
research_type: T2
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:53'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1eick9sUfb14aVbIE27dG4p5gmD6AJsOW4XsDXMIoWUABahgiclCnIOdVuyXFia36llq9Ik3fqlpWk4ibQ/0?wx_fmt=jpeg)

Google Token使用量是ChatGPT的6倍？
===========================

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

本篇文章的内容来自星球中的一个讨论，Google Gemini的DAU/MAU明明比ChatGPT要少很多，但Google的token使用量却是ChatGPT的6倍。最后还是感谢球友的提醒，发现自己没有好好看报告...
=============================================================================================================

![](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eick9sUfb14aVbIE27dG4p5gP5vx8mwGPg0YkM95SIAh0Fic0Mnc9UEPaQP2wbib2miaP2FnnHKicBBZtw/640?wx_fmt=png&from=appmsg)

  

===

上个月，在Barclays的一份报告中，有这样一张图：Google的Token使用量竟然是微软（大部分都是ChatGPT消耗的）的6倍。

![image-20250727224508400](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eick9sUfb14aVbIE27dG4p5gszicORxGK4jf4vxicz9MCLSogicDIXpnVVg1YrQbnrX9yb1n8gAISR00A/640?wx_fmt=png&from=appmsg)

  

再来看下DAU的数据，semianalysis和Barclays给的不太一样，而且都是今年3月份的数据。semianalysis的数据中，Gemini的DAU连ChatGPT的1/4都不到；Barclays的数据中，Gemini是ChatGPT的一半。

![image-20250727225534399](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eick9sUfb14aVbIE27dG4p5g0NibQQ1BAy2gIeSRb7HFFqqzfE5W39AZNTVCIgfsyeRLaiaibDmCiaWicMA/640?wx_fmt=png&from=appmsg)

  

![image-20250727222631353](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eick9sUfb14aVbIE27dG4p5gaMH6fPv7lEZzPHu3xwHLeZCzxq5AVdnPicNXoEmvgJOIiaApQJT7H7Bg/640?wx_fmt=png&from=appmsg)

  

但无论是哪个数据，ChatGPT都起码比gemini高了一倍，那又是如何算出Google的token消耗量比ChatGPT高6被呢？

在 2025 年第一季度，Google 在 AI 推理方面的 Token 使用量达到了惊人的 634 万亿（Trillion），远远超过了同期微软的 100 万亿。更值得注意的是，Google 在 2025 年 4 月单月的 Token 使用量高达 480T，而一年前的同期仅为 9.7T，短短 12 个月增长了近 50 倍。这一巨大的增幅主要来自搜索业务中引入的 AI Overviews、Lens、Circle to Search 等新功能，以及 Workspace 等产品线对 Gemini 模型的深度集成。

**这个数据就很关键了**，Google 的 Token 使用并不主要来自 Gemini Chat，而是由搜索产品驱动。数据显示，Gemini 在 2025 年 3 月的月度 Token 消耗约为 23T，仅占 Google 整体 Token 使用的约 5%。相比之下，AI Overviews 等搜索增强功能才是 Token 消耗的主力军。这种平台级的调用方式使得即便 Gemini 的日活用户（约 4000 万）只有 ChatGPT（约 8000 万）的一半，Google 的整体 Token 使用量依旧遥遥领先。

用户方面，ChatGPT 在活跃用户数量上依然保持领先，MAU（Monthly Active Users）约为 8 亿，而 Gemini 为 4 亿。不过，**Gemini 与 ChatGPT 在单个用户的 Token 消耗上几乎一致**，月均每个 MAU 使用约 56,000 个 Token，说明用户活跃度与使用强度方面并没有明显差距。这也从侧面印证了 Google 的 Token 消耗高，并不是因为个别用户使用过度，而是系统性地在各类产品中嵌入了 AI 推理能力。

2025 年第一季度，Google 处理这些推理 Token 的成本约为 7.49 亿美元，占当季运营支出（不含流量获取成本 TAC）的 1.63%。即便将这一成本年化，也仅相当于 Google 搜索收入的约 1.4%。相比传统搜索的运营成本约占营收的 18%，AI 带来的成本负担尚属可控。Barclays 的结论是，虽然 AI 推理确实增加了服务器负载和芯片需求，但对 Google 的利润率影响有限。

Barclays 预测，仅为了支撑当前 Token 处理需求，**Google 在 2025 年 Q1 就需要约 27 万颗 TPU v6 芯片**，季度新增芯片支出达 6 亿美元，预计 Q2 将增长至 16 亿美元。这意味着 Google 的 AI 推理已成为支撑其未来基础设施建设的核心动力之一。