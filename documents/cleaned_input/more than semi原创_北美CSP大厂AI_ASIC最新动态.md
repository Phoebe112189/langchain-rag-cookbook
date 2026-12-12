---
eid: 888f04c7dba7
is_stale: false
matched_chains:
- core:NVIDIA
- storage:HBM
- storage:HBM3
- storage:HBM3E
- packaging:台积电
- packaging:ASE
- packaging:CoWoS
- packaging:CoWoS-S
- packaging:CoWoS-L
- packaging:先进封装
- optical:800G
- optical:1.6T
- optical:光模块
- thermal:富士康
- fsd:特斯拉
- core:人形机器人
- asic:Broadcom
- asic:Marvell
- asic:TPU
- asic:Axion
priority: 8
publish_date: '2025-11-09'
research_type: T2
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:52'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1eib8QDpvnAVgxqJzqohWu2RDLxqMyLFianTzhhbg7FEBKh5KvjM9LFaliaPiaL9Sic5kdvYJSWiafj12Wzg/0?wx_fmt=jpeg)

北美CSP大厂AI ASIC最新动态
==================

原创 Nico Nico [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

关于北美CSP大厂的AI ASIC的进展，我们一直都非常关注，前段时间花旗的报告中，给的AI ASIC的Roadmap和合作厂商的信息如下：

![image-20251109155259584](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eib8QDpvnAVgxqJzqohWu2RDMUG2d7kdMuD3WOIJ8QibKSIn2KYn70BdmZr0UN7H9dUc2icdXjeoficeQ/640?wx_fmt=png&from=appmsg)

  

![image-20251109155459749](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eib8QDpvnAVgxqJzqohWu2RDicQoicQukxBu9bbXrzpdgLg6q0lbE8KiaMXyErxFfhCLdXwApgicY3Sv9Q/640?wx_fmt=png&from=appmsg)

  

但最近AYZ更新了一篇分析，跟花旗的这个信息有些出入，而且有些地方区别较大。有兴趣的读者可以到Substack查看AYZ的原文。

先从 AWS 说起吧，AWS 的 Tranium 系列芯片迭代节奏很明确，Tranium 2 会在 2025 年第四季度收尾，下一代 Tranium 3 预计 2026 年第二季度量产。有意思的是，在这两个时间节点之间，AWS 特意推出了一款过渡性芯片 Tranium 2.5，负责生产的不仅有 AWS 自家的子公司 Annapurna，还有 Marvell，Marvell 每季度大概能出货 20 万台，这也是为什么 Marvell 之前在财报会上提到，第三季度 ASIC 收入触底后，第四季度会反弹。

之所以让两家公司同时参与 Tranium 2.5 的生产，背后其实是为 Tranium 3 做准备。AWS 希望 Alchip 和 Marvell 为 Tranium 3 设计不同的先进封装方案，Alchip 用台积电的封装技术，Marvell 则用 ASE 的。这次让 Marvell 参与 Tranium 2.5，就是为了验证它的封装方案是否可行。目前 AWS 预估 Tranium 3 的总出货量会达到 250 万台，主要由 Annapurna 和 Alchip 联合设计，但如果 Marvell 在 Tranium 2.5 的量产中表现好，说不定能拿到其中 50 万台的份额，用自己的封装方案生产另一版本的 Tranium 3。更远期的 Tranium 4 也已经确定，由 Annapurna 和 Alchip 联手设计，代号 Maverick，预计 2027 年第四季度量产，技术上会采用台积电的 CoWoS-R + MCM 封装，芯片结构很复杂，包含四个计算芯片、四个 I/O 芯片，还有专门的存储缓冲芯片来解决 HBM 带宽问题，光是 HBM4E 立方体就有八个，看得出来 AWS 在算力硬件上的投入力度。

再看微软，它目前有三个 ASIC 项目：Cobalt 200 CPU、MAIA 200 Sphinx 和 MAIA 300 Griffin。前两个项目都由 GUC负责设计，进展比较顺利，但 MAIA 300 的情况有点复杂。微软原本采用双轨策略，让 GUC 和 Marvell 分别推进不同版本的 MAIA 300，GUC 的项目代号 Sphinx，Marvell 的代号 Griffin，想以此作为双重保险。但今年 Marvell 的项目遇到了严重困难，好在微软早有准备，同时在和 Broadcom 接触。微软与 Marvell 的合同会在 2026 年上半年到期，到时候会评估是否续签，如果对 Marvell 的设计能力没信心，可能会转向 Broadcom，不过这大概率会延迟 MAIA 300 的量产时间。

Meta 的 ASIC 路线图则显得更有层次感，一代一代规划得很清晰。第一代推理芯片 Artemis 今年年初已经量产，第二代训练芯片 Athena 在 2025 年第三季度末也开始量产，接下来的第三代 Iris 是训练 + 推理一体的芯片，计划 2026 年第三季度量产，第四代 Arke 专注推理，2027 年第二季度量产，第五代 Olympus 又是训练 + 推理一体，2028 年第二季度量产，甚至连第六代 Etna 都初步计划在 2029 年量产，只不过目前还没有具体细节。在设计合作上，除了 Arke 之外，其他所有芯片都由 Broadcom 全盘负责。Arke 之所以特殊，是因为 Meta 想跟上 NVIDIA 每年迭代芯片的节奏，但连续两年开发全新的训练 + 推理一体芯片难度太大，所以在 Iris 和 Olympus 之间加了个过渡的 Arke，它其实是 Iris 的简化版，前端设计还是交给 Broadcom，后端设计则交给 Marvell，Meta 想通过这个相对简单的项目，看看 Marvell 的实力到底如何。从产量上看，Meta 2025 年预计生产 15 万颗 ASIC 芯片，其中 10 万颗是 Athena，5 万颗是 Artemis；2026 年的产量会大幅提升到 80 万颗，包括 60 万颗 Athena 和 20 万颗 Iris，增长势头很明显。

谷歌的 ASIC 布局分为服务器 CPU 和 TPU两类。服务器 CPU 方面，第一代 Axion 由 Marvell 设计，第二代 Tamar 交给了 GUC，GUC 会在 2025 年第四季度开始量产 Tamar，2026 年预计产量能达到 100 万台。TPU 是谷歌的重点，最新的 TPU V7 有两个版本：V7p 由 Broadcom 设计，代号 Hellcat；V7e 则是谷歌自己的团队设计 ASIC 芯片，I/O 芯片交给了台湾的联发科，代号 A5921。2026 年谷歌计划生产 400 万颗 TPU，其中 300 万颗供内部使用，包括 200 万颗 TPU V6 和 100 万颗 TPU V7，剩下的 100 万颗会卖给外部客户，主要是 Anthropic，Anthropic 已经公开表示，2026 年计划扩大对谷歌 TPU 的使用，会采购大约 100 万颗，还会预留超过 1 吉瓦的算力容量。

需要特别注意的是，V7e 是谷歌自己设计ASIC芯片，而联发科只是做一些外围的，跟之前预想的完全不一样。

谷歌 TPU 的爆发式增长还带动了一个相关领域 ，1.6T 光模块。原本预计 2026 年谷歌 TPU 产量是 200 万台，后来上调到 400 万台，直接让 1.6T 光模块的需求激增。2025 年全球 1.6T 光模块的需求大概是 300 万台，2026 年预计会飙升到 2000 万台，光谷歌的 TPU V7 服务器就需要 600 万台，增长近六倍。这也让 SiTime 和 Macom 两家美国公司受益明显，最近它们的业绩都超出预期。SiTime 生产的 1.6T 光模块用 MEMS 振荡器，单个价值 2 美元，是 800G 模块的两倍；Macom 则是全球最大的 200G 光电二极管供应商，市场份额超过 60%，这种光电二极管是 1.6T 光模块的核心接收组件，目前售价 2 美元一个，是 400G/800G 模块用 100G 光电二极管的四倍，而且全球能生产合格产品的供应商很少，Macom 的优势很突出。

除了这几家头部超算机构，OpenAI、苹果、TikTok 和特斯拉的 ASIC 项目也值得关注。OpenAI 和 Broadcom 合作开发了两代芯片，第一代 Titan 1 是推理芯片，用 CoWoS-S 封装，2026 年第二季度量产；第二代 Titan 2 是训练芯片，用 CoWoS-L 封装，2027 年第二季度推出，预计 2026 年出货 30 万台，2027 年至少 60 万台。同时 OpenAI 还在和 ARM 合作，ARM 不仅帮它定制 ASIC 服务器 CPU，还一起开发 ASIC 加速芯片，硬件生产方面，Broadcom 版本的服务器由 Celestica 做联合设计制造，ARM 版本的由富士康做 ODM。

苹果的项目还在早期阶段，目前在定制两款 ASIC 芯片：Sotra 是 ASIC 服务器 CPU，由自己的团队设计；Baltra 是 ASIC 加速芯片，由 Broadcom 提供设计服务，预计 2027 年之前不会量产，具体产量还不明确。TikTok 的项目则有点一波三折，原本大家以为已经取消了，但经过和 Broadcom、美国政府的多轮谈判，现在有望拿到许可，2026 年第一季度恢复量产，芯片代号 Neptune，原本用台积电的 N4P 工艺和 CoWoS-L 封装，包含四个计算芯片和八个 HBM3e 立方体，不过可能会因为美国政府的要求降低规格，2026 年预计生产 50 万台，而且只能在中国以外的地区部署。

最后聊聊特斯拉，它的 ASIC 项目之前曝光不多，这次报告里提到，马斯克新宣布了 AI5 芯片，后续还有 AI6 到 AI8，这些芯片是专门为自动驾驶和人形机器人设计的，由 GUC 负责设计，2026 年第四季度量产。可能有人会问，之前 Broadcom 不是和马斯克的 XAI 合作过 X1 芯片吗？其实 AI5 和 X1 完全不同，属于两个独立的项目。

说到 GUC，这家台湾上市的设计服务公司在投资者中争议不小。争议点主要在谷歌 Tamar 项目上，虽然 Tamar 2026 年预计产量 100 万台，是个大项目，但 GUC 只提供 Turnkey 3 服务，也就是只负责先进封装设计和流片，很多投资者怀疑这个项目的利润率只有低个位数。投资者可能忽略了 GUC 的核心潜力项目特斯拉 AI5。根据供应链信息，GUC 已经在台积电预订了 2027 年的 5 万片 CoWoS 晶圆，大概能生产 150 万颗 AI5 芯片（每片晶圆产 30 颗），而且 GUC 提供的是 Turnkey 2 服务，从后端 RTL 合成到布局、验证、流片再到先进封装设计，全流程负责。AI5 的单价大概 2000 美元，光是这个项目，2027 年就能给 GUC 带来 30 亿美元的收入，Turnkey 2 项目的运营利润率大概 10%，也就是 3 亿美元，换算成新台币约 90 亿，这已经是 GUC 今年总运营利润的两倍多了。另外 GUC 还会在 2026 年第三季度开始量产微软的 MAIA 200，2027 年推进 Kioxia 的 HBF AI 控制器项目（前端设计由日本 Socionext 负责，后端由 GUC 负责），综合来看，2027 年 GUC 的净利润有望达到新台币 130 到 140 亿，增长潜力很可观。

  

关注我们，后续会分享更多高质量内容。