---
eid: c4481dbcd286
is_stale: true
matched_chains:
- core:NVIDIA
- core:英伟达
- asic:TPU
- M7:苹果
- M7:Microsoft
- M7:微软
priority: 3
publish_date: '2025-06-30'
research_type: T3
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:52'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1eiciatWTUzz2ebhlQRNp2gXiavk8NmRTG3GQLDW5Glc6urMZsNvYzj4G7pXFFiagK0PCSdXBibiacHVOtEQ/0?wx_fmt=jpeg)

Google说服OpenAI使用TPU来对抗英伟达？
==========================

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

这两天大家都在谈论OpenAI要使用Google TPU的信息，这件事的源头是The Information的一个报道：

![image-20250630195134953](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eiciatWTUzz2ebhlQRNp2gXiavQQhMiaEBu20cxz0KS3FqNfNia0CyRn6GwibREzZLhuQbZM7B2nyXwS6eg/640?wx_fmt=png&from=appmsg)

  

这篇报告都讲了什么？
----------

### OpenAI 的芯片策略调整

OpenAI 作为英伟达人工智能芯片的大型客户之一，**长期以来主要通过微软和甲骨文租赁英伟达服务器芯片**，用于开发、训练模型以及为 ChatGPT 提供算力支持 。过去一年，其在这类服务器上的投入**超 40 亿美元**，**训练和推理环节支出近乎对半分**，且预计 2025 年在 AI 芯片服务器上的花费将接近**140 亿美元** 。

伴随 ChatGPT 发展，其付费订阅用户从年初 1500 万增长至超 2500 万，每周还有数亿人免费使用，算力需求急剧攀升 。在此背景下，OpenAI 近期开始尝试从 Google Cloud 租赁 TPU 芯片，用于为 ChatGPT 等产品提供算力，这是其首次以有实际意义的方式使用非英伟达芯片，期望借此降低推理计算成本 。不过，OpenAI 发言人曾在相关报道发布前拒绝置评，报道发布数日后又表示 “目前没有专门使用 TPU 的计划”，使得合作细节尚不明朗 。这一点很重要，就是到现在其实双方都还未证实。

### Google 的 TPU 布局与博弈

约 10 年前，Google 启动 TPU 研发，2017 年起向有训练自家 AI 模型需求的云客户开放 。在 AI 软硬件生态中，Google 是唯一在九大类别（涵盖 AI 服务器芯片、训练集群、云服务器租赁、AI 应用程序接口等 ）均布局相关技术或业务的主要企业，构建起从芯片到 AI 全栈生态，强化竞争壁垒 。

![image-20250630200153091](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eiciatWTUzz2ebhlQRNp2gXiavxbzCTvfSxGZED2I0OrpicEMW6Y3kKlddrVHrDoBOSQ30xic7WNjUGIpw/640?wx_fmt=png&from=appmsg)

  

尽管 Google Cloud 向客户出租英伟达芯片服务器带来的收益，仍显著高于出租 TPU（因英伟达芯片是行业标准，开发者对控制芯片的专用软件更熟悉 ），但 TPU 是 Google 开展差异化竞争的重要筹码 。在与 OpenAI 的合作中，Google 并未将最强大的 TPU 租予对方，而是优先预留，供自家 AI 团队开发 Gemini 模型 。这一举措，一方面保障自身 AI 研发的算力需求，另一方面也可试探 OpenAI 对 TPU 的需求究竟聚焦于推理环节，还是涉及训练环节 。

由于与 OpenAI 的合作使自身数据中心面临算力紧张，Google 近期主动接触其他主要出租英伟达 GPU 的云服务商（如 CoreWeave ），探讨在其数据中心安装 TPU，为特定 Google Cloud 客户服务的可能性 。虽然目前尚未确认是否达成协议，但这一动作彰显出 Google 扩大 TPU 覆盖范围、挑战英伟达生态主导地位的意图 。

### 行业竞争：多方对英伟达的角力

除 OpenAI 外，苹果、Safe Superintelligence、Cohere 等企业也从 Google Cloud 租赁 TPU，部分原因在于这些企业的员工曾在 Google 工作，对 TPU 技术较为熟悉 。Meta 作为与 OpenAI 类似的英伟达 AI 芯片大客户，近期也考虑过使用 TPU，不过官方称暂未采用，反映出行业内企业对英伟达芯片 “替代方案” 的持续探索 。

微软作为 OpenAI 紧密的合作伙伴和早期投资者，投入大量资源研发 AI 芯片，期望 OpenAI 采用 。但研发过程中遭遇问题，不得不推迟新版本发布时间，导致其芯片短期内难以与英伟达竞争 。OpenAI 转向与 Google 合作，可能使微软在这场 AI 算力博弈中遭遇挫折，凸显出 AI 芯片自研的高难度，以及生态博弈的残酷性 。

当前，尚无企业能在 AI 训练芯片性能上与英伟达匹敌，但推理芯片研发热潮已起，云服务商、AI 大厂纷纷布局，试图减少对英伟达的依赖，并长期降低成本 。不过，云服务商推广替代芯片时，常需借助 “财务激励”（如向 Anthropic 等企业提供数十亿美元融资，换取其使用自家芯片 ），可见生态替换之路充满挑战 。

怎么看这件事对各方的影响？
-------------

首先，上面我们也提过，OpenAI和Google都还没确认这件事，我们先假设这件事成立。

### 为什么OpenAI会选择TPU？

The Information的报道中也提了，OpenAI的算力需求在急剧攀升，一是因为大家对AI的使用频率越来越高，也是因为现在OpenAI 推出新的图像生成平台后，计算需求激增，运营成本上升。

所以降低成本是OpenAI最优先考虑的问题，而且现在OpenAI增加的需求绝大多数都是推理需求，而TPU也非常适合做推理的任务，在推理任务上具有高效性和较低的能耗。

还一个考量是OpenAI 可能希望减少对单一供应商（如 Nvidia）和特定基础设施（如 Microsoft 托管数据中心）的依赖，以增强灵活性和谈判能力。

在Morgan Stanley的一个分析中，还认为英伟达的产能限制可能也是 OpenAI 做此决定的一个因素，大摩认为虽然Google有自己的TPU，但Google同样也是英伟达的大客户，今年光在Google的业务就增长了超过3倍，虽然 Google会称英伟达的出货量仅针对其业务的云部分，但大摩还是认为英伟达在业务的非云部分的影响力也在扩大。英伟达的产品已售罄，尤其是机架规模的产品。在大摩看来，替代架构的发展至少部分是由推理能力短缺驱动的。

![image-20250630210108645](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eiciatWTUzz2ebhlQRNp2gXiavma6FUibjNGWSn5vPkhiaRPcMcFLCeOB5WydTzvollWPwrN5xdWeWzobg/640?wx_fmt=png&from=appmsg)

  

对OpenAI来说，目前最大的挑战也就是将之前运行在英伟达GPU上的软件适配到TPU上。

### 对Google的影响

TPU 技术的验证和推广，OpenAI 的采用验证了 Google 在 TPU 技术上的长期投资。TPU 是专为机器学习设计的 ASIC，在推理任务上具有高效性和较低的能耗。OpenAI 的选择不仅证明了 TPU 的商业价值，还可能吸引更多 AI 公司转向 Google Cloud，使用 TPU 作为其计算基础设施的一部分。

通过向 OpenAI 提供 TPU，Google 不仅在 AI 硬件市场上挑战了 Nvidia 的主导地位，还在云服务领域增强了其竞争力。Google TPU的竞争对手不只有英伟达的GPU，还有其他公司的自研ASIC。

### 对英伟达的影响

即便考虑到目前英伟达GPU的稀缺性，OpenAI 转向 TPU 仍然标志着对 Nvidia 芯片的需求可能开始下降，尤其是对于推理任务。后面如果OpenAI在TPU上推理确实发现有很高的性价比，那就会有更多的推理任务选择非英伟达的平台。

OpenAI 的这一举动对 Nvidia 来说是一个警醒，表明其客户开始寻求更具成本效益的计算解决方案。Nvidia 可能需要在推理任务的硬件优化上加大投资，以保持其在 AI 计算市场的竞争力。

但总归来说，短期内对Nvidia 的影响可能有限，因为 OpenAI 和其他大厂们仍依赖 Nvidia 的 GPU 进行模型训练。

### 对亚马逊的影响

看到这里，可能有些读者会有疑问，这跟亚马逊有啥关系？

还是根据大摩的分析，若 OpenAI 与谷歌的合作得到证实，OpenAI 如今将在大多数主要云供应商（包括谷歌云、Azure、甲骨文和 CoreWeave ）上运行人AI的训练和推理任务，而亚马逊却不在这个名单中。

![image-20250630211721332](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eiciatWTUzz2ebhlQRNp2gXiavlbaIV8W7C1q7yuQL1LTkD5uiazWs7rsMDpFzxmBppVJSe9bRPJyFkicA/640?wx_fmt=png&from=appmsg)

  

大摩还说而且有报道称OpenAI 选择使用上一代 TPU，都不没有选择亚马逊的Trainium。其实我并没有很清楚大摩在这里想表达什么意思，Trainium最新的也是第二代的Trainium2，Trainium也是上一代产品了。

总结一下，这次OpenAI 与 Google 在 TPU 上的合作，是 AI 算力军备竞赛的一个缩影 。OpenAI 因算力需求调整芯片策略 “投石问路”，Google 借 TPU 拓展生态、挑战英伟达，多方围绕芯片控制权、成本、生态展开博弈 。尽管英伟达凭借技术与生态优势，仍在训练芯片领域占据主导，但 TPU 等替代方案若能在性能、成本、生态协同上实现突破，行业格局有望迎来新变化 。