---
eid: 68ad5428b140
is_stale: false
matched_chains:
- core:英伟达
- core:B200
- core:A100
- optical:光模块
- optical:CPO
- optical:共封装光学
- thermal:液冷
- asic:博通
priority: 8
publish_date: '2025-06-27'
research_type: T2
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:52'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1eibn72VwiacpbXjnbTH1wxIsIia9VzsscpVQ50ze2v3RUddzHEwq7frfYxtBzrias0T3sH588hlU9meuw/0?wx_fmt=jpeg)

超节点中的光互联和光交换
============

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

本篇文章的内容，参考自曦智科技孟怀宇博士的一次演讲，内容非常硬核，有兴趣的朋友可以多关注一下曦智科技，他们是全球领先的光电混合算力提供商。

在高性能计算领域，超节点的出现为大规模模型的训练与推理提供了全新的解决方案，而光学技术的应用则成为推动超节点性能提升的关键驱动力。光学技术通过其高效、低延迟和高可靠性的特性，不仅解决了传统互联方案的瓶颈，还为超节点的架构设计和实际部署带来了革命性的价值。

超节点的诞生源于对大规模模型计算需求的激增，其核心价值在于显著提升训练和推理的效率。在训练层面，自第三代大模型问世以来，模型规模呈现指数级增长，对GPU算力的需求也随之快速攀升。当前主流大模型可能需要数千甚至上万张GPU协同工作，而超节点通过高效的互联架构，能够大幅提升训练效率，尤其是在超大规模模型的场景下，其优势尤为突出。超节点通过优化计算资源分配和数据传输，减少了训练过程中的瓶颈，使模型训练时间显著缩短。

在推理层面，2025年以来，国内市场对大模型推理的关注度持续升温。推理场景的核心在于如何高效地生成结果，同时兼顾用户体验和系统成本。正如今年上半年GTC大会上展示的一张经典图表所揭示的，大模型推理的性能可以通过两个维度来衡量：横轴代表单个用户生成token的速度，直接影响用户体验，也可以近似等同于价格；纵轴代表每张卡能够同时服务的模型数量，从经济学角度看，这可以理解为系统的产量。这两个维度的交汇处，定义了超节点在特定运营点下的总价值产出。以英伟达的NVL72超节点为例，其价值产出远超传统八卡集群，展现了超节点在推理场景中的巨大潜力。

![image-20250627124209401](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eibn72VwiacpbXjnbTH1wxIsImrica34LAhyWS6ic9PXNEyV9pEmekV3JmQxBRjcST5BfIqM2VRyibz31g/640?wx_fmt=png&from=appmsg)

  

超节点的架构设计是实现其高效性能的关键。当前，超节点的架构主要分为单层和两层两种逻辑。单层架构通过最少层级的交换机连接所有计算卡，能够实现最低的延迟、最优的成本和最高的可靠性，尤其在推理场景中表现尤为突出。然而，现实中往往面临硬件限制，交换机规模不足或互联技术效率较低，导致部分场景只能采用两层架构。尽管如此，行业普遍认为，单层架构是超节点发展的终极目标。单层架构的优势在于其简化的拓扑结构，能够最大程度减少数据传输的延迟和复杂性，从而提升整体系统性能。

![image-20250627124225920](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eibn72VwiacpbXjnbTH1wxIsIPG53SFvfsGheIHUUxMvpXRnPFaRtvRdupdoI6EJ2wdWq0BbMibvFXHA/640?wx_fmt=png&from=appmsg)

  

在国产生态中，超节点的实现面临更大的挑战。受限于制程工艺（如7纳米），国产GPU的单卡算力与国际主流产品（如NVL72使用的B200芯片）相比存在明显差距。性能指标如带宽、显存容量和显存带宽，可能相差两倍、四倍甚至七倍。若以7纳米制程的国产GPU性能大致等同于A100，要达到与72个B200相当的算力，可能需要数百个国产GPU。这意味着，构建一个对标国际领先水平的超节点，必须通过高效的互联技术，将数百个GPU整合为一个单层架构。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eibn72VwiacpbXjnbTH1wxIsI9IbjIWT0rSL0AUlThqcTWicvT0HcRCZ4XcHq5icwflVzvJGXFnwjM8nw/640?wx_fmt=png&from=appmsg)

  

为实现这一目标，行业提出了两种主要的发展路径。第一种路径是通过提高单个机柜的功耗，尽可能多地部署GPU。传统数据中心机柜的功耗通常在27千瓦以下，但未来可能支持更高的功耗规划，以容纳更多GPU。英伟达近年来通过不断优化单机柜的GPU密度，展现了这一路径的潜力。然而，受限于国产机柜的功耗上限，一个机柜可能仅能容纳100个GPU，要实现数百个GPU的规模，就需要多个机柜协同工作。第二种路径则是通过增加机柜数量，先确保GPU总量，再通过高效互联技术组成超节点。谷歌的GPU系统是一个典型案例，其展示的拥有数千个GPU的超级系统，通过多机柜互联实现了超大规模计算能力。

![image-20250627124313159](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eibn72VwiacpbXjnbTH1wxIsIyicbLYoVVjGvICR7uolPp8Yia6dmbVrxVibBUGq5QSgIM8nUkib78AVt2w/640?wx_fmt=png&from=appmsg)

  

在多机柜场景下，光互联技术成为不可或缺的解决方案。相比传统的铜缆，光缆在传输距离上具有显著优势。铜缆的传输距离通常在1至7米，而光缆可以轻松达到50米、100米甚至2000米。这种特性为超节点的布局带来了极大的灵活性，计算节点可以根据实际需求分散部署，不再受限于物理距离。

![image-20250627124353798](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eibn72VwiacpbXjnbTH1wxIsILM8PUMdB0RibzzibKqNrSVu8n5CL2lfQLU4KLEWeia4iayicYY21mcpMu4Q/640?wx_fmt=png&from=appmsg)

  

一个由4个服务器组成的超节点，若因功耗或散热问题无法部署在单个机柜内，可通过光缆分散在多个机柜中，依然保持高效互联。此外，光缆的纤细特性也优于铜缆。在实际部署中，铜缆的粗大体积可能堵塞风道，影响风冷散热效果，甚至因重量导致接口可靠性下降。而光缆的轻薄设计有效规避了这些问题，显著提升了系统的稳定性和散热效率。

尽管光互联技术优势明显，但在实际应用中仍面临功耗、成本和可靠性的挑战。以华为CloudMatrix384集群为例，其二层网络使用了3000多根光缆和6000多个光模块，这对系统的功耗和成本提出了极高要求。

![image-20250627124439004](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eibn72VwiacpbXjnbTH1wxIsI5eS1DAtPLwOjjiaTYjeIc9po2fHEoHicUnJVP8ppqlOpUbEGSQD7fXRQ/640?wx_fmt=png&from=appmsg)

  

传统光模块由数十个分立零件组成，包括激光器、隔离器、棱镜等，通过机械方式组合，非半导体化的设计导致其复杂性和可靠性问题。为解决这一问题，业界正在向更高集成度的光学产品演进。从可插拔光模块到共封装光学（CPO），技术的进步显著提升了系统的性能。可插拔光模块与主芯片的距离较远（约几十厘米），而将光电转换模块集成到PCB板上可将距离缩短至3-5厘米。进一步地，共封装光学通过将光电转换模块与主芯片垂直堆叠，实现光电融合。博通的51.2T CPO交换机是一个典型案例，其集成的光电转换引擎大幅减少了体积和复杂性，相比传统光模块方案（需要128个光模块支持51.2T带宽），集成度显著提升。

![image-20250627124520360](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eibn72VwiacpbXjnbTH1wxIsIr4wxNODFkyDbnmCicVzWGN4OO9fj4vxXNgJ4Zia8iaxvU5N8DDUTc3qdw/640?wx_fmt=png&from=appmsg)

  

在功耗方面，共封装光学通常能节省1/3至2/3的功耗。尽管在GPU整体功耗（1000瓦以上）中，通讯功耗占比相对较小，但这一优化仍具有重要意义。

![image-20250627124542269](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eibn72VwiacpbXjnbTH1wxIsI20sric1s1o5BDo1o4PnXXcF1w7LAoNicsASNs2FXB5nIicfbHBN2yYh9A/640?wx_fmt=png&from=appmsg)

  

更关键的是可靠性。在大规模集群训练或推理中，超节点作为一个协同作战的整体，任何一个节点的故障都可能导致整个系统瘫痪，甚至需要重新启动，代价极高。共封装光学的应用通过减少分立器件和连接点，显著提升了系统的可靠性。传统光模块的机械连接点容易因灰尘或热源影响而失效，而集成光学技术通过将激光光源远离热源、减少分离器件数量，大幅降低了故障概率。

现有的超节点架构：

![image-20250627124725456](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eibn72VwiacpbXjnbTH1wxIsI5Oqudq0iaH2XHRqke3L8pvIrXku44sM2aiacOWD9rRmNQY6luqlOhqkQ/640?wx_fmt=png&from=appmsg)

  

分布式光交换（dOCS）技术的应用进一步提升了超节点的灵活性和可靠性。通过在光互联出口处增加交换功能，系统能够在故障发生时动态调整拓扑结构。一个由12个服务器（共32卡）组成的超节点，可通过光互联与备份服务器相连。当检测到故障时，系统可自动移除故障节点，接入备份服务器，实现服务器级别的冗余管理。这种灵活性不仅降低了冗余成本，还能根据模型需求动态调整超节点规模。大模型可能需要更大的超节点，而较小的图模型可能仅需2至8个服务器的配置。通过分布式光交换，系统能够实现拓扑的灵活切换，从而优化资源配置。

光互联技术的另一个优势在于供应链的相对简单性。光纤本身不依赖先进制程，且国内在光纤领域的技术差距较小，相比依赖先进制程的交换芯片，供应链更加可控。这为分布式光交换的推广提供了有利条件。

此外，光互联技术还为数据中心的建设带来了灵活性。传统高电机柜面临土建、供电和液冷等技术挑战，而光互联允许计算节点分散部署，短期内即可解决这些问题。，通过光缆将超节点分散在多个机柜中，不仅解决了功耗和散热问题，还能根据客户需求灵活配置4个、6个或8个服务器的超节点规模。

![image-20250627124843986](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eibn72VwiacpbXjnbTH1wxIsIRFbCSECH7WBPbUXTKJjDssEZESo6DW1UyiaEeI8Pe80sUzKT5htgnqw/640?wx_fmt=png&from=appmsg)

  

随着国产GPU性能的提升和光互联技术的成熟，超节点生态有望实现更大突破。共封装光学和分布式光交换等技术的持续发展，将进一步降低功耗、成本和复杂性，同时提升系统的可靠性和灵活性。无论是训练还是推理场景，超节点都将在高性能计算领域扮演越来越重要的角色，为人工智能的快速发展提供坚实的技术支撑。通过持续优化光学技术与超节点架构的结合，我们有理由相信，超节点将在未来释放更大的价值潜力，为行业开辟全新的可能性。

  

半导体、GPU、AI交流，请备注具体行业：

![](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eibn72VwiacpbXjnbTH1wxIsI33wWSVLqHicLbNia4Vy85LzUXHRSu7omvTxOTWVParAGMfwnD0ZL8Eeg/640?wx_fmt=png&from=appmsg)