---
eid: b01236456b06
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:23'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJfYwYs4kWTYclITj5hlyXoPADZCwLGAp6aa5rLV0NVKjQjVaYUPlibAEViazC9ibPyreJ8WqQm4lvSg/0?wx_fmt=jpeg)

GPT-5.2 —— Simon Willison 的鹈鹕评测
===============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Simon Willison

据报道，OpenAI于 12 月 1 日宣布进入“红色警戒”状态，以应对来自谷歌 Gemini 3 等日益强大的竞争对手。不到两周后，他们就发布了 GPT-5.2，称其为“迄今为止功能最强大的专业知识模型系列”。

#### GPT- 5.2的主要特征 

新型号有两个版本：GPT-5.2 和 GPT-5.2 Pro。目前还没有迷你版。

GPT-5.2 可通过其用户界面以“即时”和“思考”两种模式使用，这大概仍然与 API 中不同推理努力程度的概念相对应。

这两个版本的知识截止日期现在都定**为 2025 年 8 月 31 日**。这一点意义重大——GPT 5.1 和 5 的截止日期都是 2024 年 9 月 30 日，而 GPT-5 mini 的截止日期是 2024 年 5 月 31 日。

5.2 的两个模型都具有 400,000 个标记上下文窗口和 128,000 个最大输出标记——与 5.1 或 5 版本没有区别。

_定价方面，GPT 5.2 的涨幅_实属罕见——其价格是 GPT 5.1 的 1.4 倍，输入价格为每百万条数据 1.75 美元，输出价格为每百万条数据 14 美元。GPT-5.2 Pro 的输入价格为每百万条数据 21.00 美元，输出价格更是高达每百万条数据 168.00 美元，与之前最昂贵的型号 GPT-1 Pro 和 GPT-4.5 的价格不相上下。

目前我们掌握的主要基准测试结果均由 OpenAI 自行公布。其中最引人注目的是，GPT-5 在其 GDPval“知识工作任务”基准测试中取得了 70.9% 的分数（GPT-5 的分数为 38.8%），以及在 ARC-AGI-2 测试中取得了 52.9% 的分数（高于 GPT-5.1 Thinking 的 17.6%）。

ARC Prize 官方推特账号发布了一条关于 GPT-5.2 Pro 效率提升的有趣消息（https://x.com/arcprize/status/1999182732845547795）。

> 一年前，我们验证了@OpenAI o3（High）未发布版本的预览版，该版本在ARC-AGI-1测试中得分88%，预计每个任务的成本为4500美元。
> 
> 今天，我们验证了 GPT-5.2 Pro (X-High) 的最新 SOTA 得分为 90.5%，单项任务成本为 11.64 美元。
> 
> 这意味着一年内效率提高了约390倍。

可以通过 OpenAI 的 Codex CLI 工具访问 GPT-5.2，方法如下：

    codex -m gpt-5.2

新增了三种 API 模型：

*   gpt-5.2 — 我想如果你在 ChatGPT 中选择“GPT-5.2 Thinking”，就会得到这个结果，但我有点困惑。
*   gpt-5.2-chat-latest是 ChatGPT 用于“GPT-5.2 Instant”模式的模型。它的价格与 GPT-5.2 相同，但上下文窗口缩小至 128,000，最大输出词元数为 16,384。
*   gpt-5.2-pro
    
      
    

OpenAI 发布了新的GPT-5.2 提示指南。该文档中一个有趣的要点是，现在可以使用新的专用服务器端 API来运行压缩操作：

> 对于长时间运行且工具密集型的、超出标准上下文窗口的工作流，GPT-5.2 推理版支持通过端点进行响应压缩`/responses/compact`。压缩操作会对先前的对话状态执行一种考虑数据丢失的压缩过程，返回加密的、不透明的条目，这些条目既保留了与任务相关的信息，又显著减少了令牌占用空间。这使得模型能够在扩展的工作流中持续进行推理，而不会触及上下文限制。

#### 它在视觉方面表现更好

公告中有一点引起了我的注意：

> GPT-5.2 Thinking 是我们迄今为止最强大的视觉模型，在图表推理和软件界面理解方面的错误率降低了大约一半。

前段时间我用GPT-5 做 OCR 任务，结果令人失望。后来我用 GPT-5.2 做了对比测试，结果_好得多_：

llm -m gpt-5.2 ocr -a https://static.simonwillison.net/static/2025/ft.jpeg

结果在这里 （https://gist.github.com/simonw/b4a13f1e424e58b8b0aca72ae2c3cb00），输入成本为 1,520 token，输出成本为 1,022 token，总计成本为1.6968 美分。

#### 渲染一些鹈鹕

我经典的“生成鹈鹕骑自行车的SVG图形”测试：

llm -m gpt-5.2 "生成一只骑自行车的鹈鹕的SVG图像"

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJfYwYs4kWTYclITj5hlyXoUzC2e9nu3RiaOE2cHZCraJN1KmxN2GUl5vdnET2sReXhEcL3VicZYrbQ/640?wx_fmt=png&from=appmsg)

  

还有一种更高级的替代测试，它能更深入地测试指令遵循能力：

llm -m gpt-5.2 "生成一个加州棕鹈鹕骑自行车的 SVG 图形。自行车必须有辐条和正确的车架形状。鹈鹕必须有其标志性的大喉囊，并且羽毛清晰可见。鹈鹕必须清楚地踩着脚蹬自行车。图像应展现加州棕鹈鹕完整的繁殖羽。"

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJfYwYs4kWTYclITj5hlyXolhzNN1A6MDOfUfRqZ17gSarLNpMvGobIopUZyxrhcJcNgrCuvYm7Kg/640?wx_fmt=png&from=appmsg)