---
eid: 799b98dbb784
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:H200
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:14'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLXic7UvOIhCB7X7uV26pwPFdOtQAuUqTnewhYhn6prWh7qnGmkVKo2P3lO04H9QdXahibZZFL2iayIQ/0?wx_fmt=jpeg)

机器学习测试规模越来越大 —— Nvidia 不断击败竞争对手
===============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![特写：两架装有金色和黑色电脑的机架，以及连接电脑的黑色和金色线路。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLXic7UvOIhCB7X7uV26pwPFw2zDDBiaCcwu8svkMlsZP4gWk0gYuFTwfgPd3KRQbgBBUzwsyic0XmNg/640?wx_fmt=jpeg&from=appmsg)

Nvidia 凭借其采用 GB300 机架式设计的新 Blackwell Ultra GPU 在 MLPerf 的新推理基准测试中名列前茅。英伟达

  

机器学习领域发展迅速，衡量其进步的标准也必须与时俱进。例如，每两年举办一次的机器学习竞赛MLPerf，有时被称为“人工智能界的奥运会”，推出了三项新的基准测试，反映了该领域的新方向。

AMD工程师兼MLPerf 推理工作组联合主席Miro Hodak表示：“最近，很难追踪该领域的进展。我们发现模型规模正在逐渐增大，在过去两轮测试中，我们引入了迄今为止最大的模型。”

参与这些新基准测试的芯片来自老牌厂商——Nvidia、Arm 和Intel。Nvidia位居榜首，推出了采用GB300机架式设计的全新Blackwell Ultra GPU。AMD表现强劲，推出了最新的MI325X GPU。Intel则凭借其Xeon提交的测试证明了 CPU 仍然可以进行推理，同时还凭借Intel Arc Pro提交的测试进入了 GPU 领域。

新的基准

上一轮，MLPerf推出了迄今为止规模最大的基准测试——基于 Llama3.1-403B 的大型语言模型。本轮，他们再次超越自我，推出了基于 Deepseek R1 671B 模型的基准测试——其参数数量是上一轮最大基准测试的 1.5 倍以上。

作为一个推理模型，Deepseek R1 在处理查询时会经历多个思路步骤。这意味着大部分计算发生在推理过程中，而不是在正常的 LLM 操作中，这使得这项基准测试更具挑战性。推理模型据称是最准确的，使其成为科学、数学和复杂编程查询的首选技术。

除了迄今为止最大的 LLM 基准测试之外，MLPerf 还推出了基于 Llama3.1-8B 的最小基准测试。MLPerf 推理任务组主席 Taran Iyengar 解释说，行业对低延迟、高精度推理的需求日益增长。小型 LLM 可以满足这一需求，是文本摘要和边缘应用等任务的绝佳选择。

这使得基于 LLM 的基准测试总数变成了令人困惑的四个。它们包括：最新的、最小的 Llama3.1-8B 基准测试；先前存在的 Llama2-70B 基准测试；上一轮引入的 Llama3.1-403B 基准测试；以及最大的、新的 Deepseek R1 模型。无论如何，这表明 LLM 不会消失。

除了众多 LLM 之外，本轮 MLPerf 推理测试还包含一个基于 Whisper-large-v3 的全新语音转文本模型。该基准测试旨在应对日益增多的语音应用，无论是智能设备还是基于语音的 AI 界面。

MLPerf 推理竞赛分为两大类：“封闭式”要求使用参考神经网络模型，不得修改；“开放式”允许对模型进行一些修改。其中，又细分为几个子类别，分别与测试方式和基础架构类型相关。为了便于理解，我们将重点关注“封闭式”数据中心服务器的测试结果。

Nvidia 领先

毫不意外，至少在“服务器”类别中，每个基准测试中每个加速器的最佳性能是由基于 Nvidia GPU 的系统实现的。Nvidia 还发布了 Blackwell Ultra，在两项最大的基准测试中名列前茅：Lllama3.1-405B 和 DeepSeek R1 推理。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLXic7UvOIhCB7X7uV26pwPF2JOIicm8ERDFsekbLrNoaicSJibaL4FWjz5ITP94kibJiaBztU1jt2GkLsg/640?wx_fmt=png&from=appmsg)

Blackwell Ultra是 Blackwell 架构的更强大迭代，与标准 Blackwell 相比，它拥有显著更大的内存容量、两倍的注意力层加速、1.5 倍的 AI 计算能力以及更快的内存和连接速度。它旨在应对更大规模的 AI 工作负载，正如其在两个基准测试中所做的那样。

除了硬件改进之外，Nvidia 加速计算产品总监Dave Salvator将Blackwell Ultra 的成功归功于两个关键变化。首先，它采用了 Nvidia 专有的 4 位浮点数 格式NVFP4。Salvator表示：“我们可以提供与 BF16 等格式相当的精度，同时消耗更少的计算资源。”

第二种是所谓的分解式服务。分解式服务背后的理念是，推理工作负载主要分为两个部分：预填充，其中查询（“请总结此报告”）及其整个上下文窗口（报告）被加载到 LLM 中；以及生成/解码，其中实际计算输出。这两个阶段有不同的要求。预填充计算量大，而生成/解码则更依赖于内存带宽。Salvator 表示，通过将不同的 GPU 组分配给两个不同的阶段，Nvidia 实现了近 50% 的性能提升。

AMD紧随其后

AMD 最新的加速器芯片 MI355X 于 7 月推出。该公司仅提供“开放”类别的测试结果，该类别允许对模型进行软件修改。与 Blackwell Ultra 一样，MI355x 也支持 4 位浮点运算，并扩展了高带宽内存。AMD数据中心 GPU 产品营销高级总监Mahesh Balasubramanian表示，MI355X 在开放的 Llama2.1-70B 基准测试中，性能比其前代产品 MI325X 高出 2.7 倍。

AMD 的“封闭式”提交包括搭载 AMD MI300X 和 MI325X GPU 的系统。更先进的 MI325X 计算机在 Lllama2-70b 上的表现、专家测试和图像生成基准测试的综合表现与搭载 Nvidia H200 的计算机相当。

本轮比赛还包含首次混合 GPU 提交，其中 AMD MI300X 和 MI325X GPU 均用于同一项推理任务，即 Llama2-70b 基准测试。使用混合 GPU 至关重要，因为新的 GPU每年都会推出，而大量部署的旧型号不会消失。能够在不同类型的 GPU 之间分配工作负载至关重要。

英特尔进军 GPU 领域

过去，英特尔一直坚信机器学习无需 GPU。事实上，使用英特尔至强 CPU 提交的测试在物体检测基准测试中仍与 Nvidia L4 相当，但在推荐系统基准测试中却落后。

本轮比赛中，英特尔 GPU 也首次亮相。英特尔 Arc Pro于 2022 年首次发布。MLPerf 提交的测试使用了一款名为MaxSun Intel Arc Pro B60 Dual 48G Turbo 的显卡，该显卡包含两个 GPU 和 48GB 内存。该系统在小型 LLM 基准测试中的表现与英伟达的 L40S 相当，但在 Llama2-70b 基准测试中则略逊一筹。

Dina Genkina