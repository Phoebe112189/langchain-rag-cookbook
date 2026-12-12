---
eid: 750d5c08fe8b
is_stale: false
matched_chains:
- core:NVIDIA
- core:B200
- storage:HBM
- thermal:液冷
- asic:TPU
- asic:Trillium
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJkE9PelnQA6Sfp5iaVXicw5GfI7qyeRGIibiaKMt7wn1LNZ0iaPqBhwqZlaYDicoBPOvR0lW53RLcpMDUg/0?wx_fmt=jpeg)

谷歌推出用于AI的第7代Ironwood TPU，并进行AI启发式比较：我们正在进行FP8与超算的FP64的比较。结果如何？
==============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

谷歌于周三宣布推出第七代张量处理单元 (TPU)，云客户将很快可以租用 256 个或 9,216 个芯片的 TPU。

巧克力工厂俏皮地表示，一个拥有 9,216 个自主研发的 AI 加速器的集群将提供相当于全球最强大的超级计算机——美国的El Capitan——的 24 倍计算能力，即 42.5 exaFLOPS，而后者仅为 1.7。

尽管这听起来令人印象深刻，但谷歌的营销团队却忽略了一个相当重要的细节。42.5 exaFLOPS 的峰值性能数据使用的是 FP8 精度，而 El Cap 在以 HPC 为中心的 LINPACK 基准测试中以 FP64 精度实现了 1.74 exaFLOPS。其峰值理论性能实际上更接近 2.74 FP64 exaFLOPS。

以 FP8 为基准，AMD 驱动的 HPE-Cray Super 的峰值理论性能在密集工作负载下略高于 87 exaFLOPS，在稀疏工作负载下则达到其两倍。谷歌营销将 FP8 的 42.5 exaFLOPS 与 FP64 的 1.74 exaFLOPS 进行了比较，而实际应该是 42.5 exaFLOPS，而 FP64 至少应该达到 87 exaFLOPS，这意味着 El Capitan 轻松超越了 9,216-TPU v7 pod。24 倍的声称对我们来说并不准确。

我们向谷歌询问了此事，一位发言人表示，这家云计算巨头只是在比较当时能找到的 El Capitan 的最佳版本。我们敢说，Gemini AI 会为此感到自豪。

我们被告知：“我们没有关于 El Capitan 持续 FP8 性能的信息。”

“我们在比较背后的假设是，鉴于 El Capitan 的重点也包括人工智能，因此它在人工智能工作负载的峰值计算方面表现出色。

虽然 El Capitan 或许能够支持 FP8，但如果缺乏持续性能方面的额外数据，我们无法进行比较。我们无法自动假设在精度较低的情况下峰值性能会线性提升。此外，需要注意的是，Ironwood 可以通过我们的高速 Jupiter 数据中心网络连接，从单个 pod 扩展到 40 万个芯片，或 43 个 TPU v7x pod。

抛开这些比较，谷歌最新的 TPU（代号为 Ironwood）比去年的Trillium部件有了重大升级。

![看看谷歌的 TPU-v7，每块板子上有四个芯片](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJkE9PelnQA6Sfp5iaVXicw5G4yUYw393xC726fkeljvBagVrEibiafIqcFiapJwmM3iciaP9SeQCFN4qL7Q/640?wx_fmt=jpeg&from=appmsg "看看谷歌的 TPU-v7，每块板子上有四个芯片")

看看谷歌的 TPU v7，每块主板有四个芯片

  

每个 TPU 的设计都充分考虑了大型语言模型 (LLM) 推理能力，拥有高达 192 GB 的高带宽内存 (HBM)，带宽可达 7.2 TB/s 至 7.4 TB/s。谷歌的发布公告中分别引用了这两个 TPU ，一个是文字说明，一个是图表。

正如我们之前所讨论的，内存带宽是推理工作负载的主要瓶颈。更大的内存容量意味着芯片可以容纳更大的模型。就原始浮点性能而言，谷歌宣称每个液冷 TPU v7 能够产生 4.6 petaFLOPS 的密集 FP8 运算能力。这使得其性能与 Nvidia 的 Blackwell B200 相当。

除了同名的张量处理引擎外，Ironwood 还采用了 Google 的 SparseCore，旨在加速排名和推荐系统中常见的“超大嵌入”。

该系列芯片将在_The Next Platform_上进一步详细介绍，预计将于今年晚些时候全面上市。

为了构建这些吊舱，每个 TPU 都配备了专门的芯片间互连 (ICI)，谷歌表示这可以实现每秒 1.2 太比特的双向链路带宽，比 Trillium 提高 1.5 倍。

据谷歌称，两款产品中较大的一款在满负荷下功耗约为 10 兆瓦。谷歌并未透露每芯片的 TDP 是多少，但这表明其功耗在同级别 GPU 上观察到的 700 瓦到 1 千瓦之间。虽然这听起来功率很大，但谷歌强调，这些部件的效率仍比 2015 年的第一批 TPU 高出 30 倍，每瓦性能是去年芯片的 2 倍。®