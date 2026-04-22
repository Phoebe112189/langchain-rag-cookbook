---
eid: 70097cbe9204
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:25'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLrfHGpTAMEqawnF0CDB6hVaIMkrVaetcSgWUhg94r3cYqfr1P0D03b8HFQ0ycZpLuxegEuz9aFyg/0?wx_fmt=jpeg)

AMD 推出 Gaia 开源项目，可在任何 PC 上本地运行 LLM
==================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Gaia 使用 XDNA NPU 和 RDNA iGPU 在 Ryzen AI PC 上运行速度更快。

![锐龙 AI](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLrfHGpTAMEqawnF0CDB6hVMiafW18NMl58Msv6AMXPvcncNhc70iaIqxpnhVAx9StwxpaxVGWroqicQ/640?wx_fmt=jpeg&from=appmsg)

(图片来源：AMD)

在本地 PC 上运行大型语言模型 (LLM) 在全球范围内越来越受欢迎。为此，AMD 推出了自己的 LLM 应用程序Gaia，这是一个开源项目，用于在任何 Windows 机器上运行本地 LLM。

Gaia 旨在在 Windows PC 上运行各种 LLM 模型，并为配备其Ryzen AI处理器（包括Ryzen AI Max 395+）的机器提供进一步的性能优化。Gaia 使用 ONNX TurnkeyML 的开源 Lemonade SDK 进行 LLM 推理。据称，模型可以借助 Gaia 适应不同的目的，包括总结和复杂的推理任务。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLrfHGpTAMEqawnF0CDB6hVs1RMWhdSns3BAybgR6HkMKtnhySg0qr8Ag3B2o9pqVwUIeaibSD3obA/640?wx_fmt=png&from=appmsg)

(图片来源：AMD)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLrfHGpTAMEqawnF0CDB6hVjXYCHviaTGibwGVrcqYxNlT0y4KZDKibbTM82H1VOynPicCGKH9mMhH9Ng/640?wx_fmt=png&from=appmsg)

Gaia 工作原理说明(图片来源：AMD)

据称，Gaia 通过检索增强生成代理 (RAG) 工作。RAG 将 LLM 与知识库相结合，使 LLM 能够为最终用户提供交互式 AI 体验以及更准确、更符合情境的响应。RAG 目前包含四个 Gaia 代理：简单提示完成，一种专为直接模型交互而设计的代理，用于测试和评估；Chaty，与用户交互的 LLM 聊天机器人部分；Clip，具有 YouTube 搜索和问答功能的代理；以及 Joker，一个为聊天机器人增添幽默个性的笑话生成器。

AMD 的新开源项目通过 Lemonade SDK 提供特定于 LLM 的任务，并在多个运行时提供服务。据称，Lemonade“公开了一个 LLM Web 服务，该服务通过与 OpenAI 兼容的 Rest API 与 GAIA 应用程序通信”。Gaia 本身充当 AI 驱动的代理，用于检索和处理数据。它还“将外部内容（例如 GitHub、YouTube、文本文件）矢量化并将其存储在本地矢量索引中。”

换句话说，Gaia 可以在 LLM 处理用户查询之前增强查询，从而提高响应的准确性和相关性。

这款新的 AI 聊天机器人有两个安装程序：一个适用于任何 Windows PC（无论该 PC 是否配备 AMD 硬件）的主流安装程序，以及一个针对 Ryzen AI PC 优化的“混合”安装程序。后者特别允许 Gaia 在 Ryzen AI CPU 的神经处理单元 ( NPU ) 和集成显卡上运行计算，以获得更好的性能。

Gaia 是LM Studio和ChatRTX等本地化 LLM 应用程序领域的最新竞争对手。与基于云的解决方案相比，在本地运行 LLM 具有显著优势，包括更高的安全性、更低的延迟，以及在某些情况下更好的性能（具体取决于系统硬件）。最重要的是，本地 LLM 可以离线工作，不需要互联网连接。