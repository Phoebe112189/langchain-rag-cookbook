---
eid: c9206c76eabb
is_stale: false
matched_chains:
- core:英伟达
- core:H100
- core:NVLink
- core:NVSwitch
- optical:新易盛
- optical:光模块
- asic:博通
- asic:TPU
- asic:定制芯片
- odm:广达
- M7:英伟达
- M7:谷歌
- M7:META
priority: 8
research_type: T3
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:53'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1e9qniceAmic6YJuvcqRruvdLnYHZkVTTfozicicC13qLShdxXrzXZBYpkKCibpBicibUPIlribiaJrRyQP2WSg/0?wx_fmt=jpeg)

国外大厂GPU和ASIC的对比
===============

原创 Nico Nico [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

TPU和GPU网络架构与成本
--------------

英伟达的架构依赖NVLink和NVSwitch，延迟低到100纳秒，带宽18通道×200G，特别适合高性能AI计算，尤其在训练大模型时表现亮眼。但扩展到大规模集群（scale-out）时，英伟达得靠InfiniBand交换机，兼容性稍弱，部署成本和复杂性也会增加。谷歌TPU则走以太网中心化路线，当前用Tomahawk Archer，带宽16通道×200G，延迟200纳秒。下一代Tomahawk H2将推到32通道×200G，延迟压到100纳秒以内，还通过OCS光互联实现跨机柜集群，扩展性更强，但部署难度也高。光模块方面，TPU的超级节点集群架构导致用量远超英伟达的InfiniBand，需求呈指数增长。PCB上，TPU单卡集成4颗芯片，需32层以上板，相比英伟达的24层，复杂度和成本都高出不少。

推理成本上，TPU针对谷歌自有模型优化，性价比突出。比如TPU V5E租用成本约0.4美元/小时，V5P约0.8美元/小时，而英伟达H100早期训练成本在2-3美元/小时，通用芯片效率低、功耗高，整体运营成本（包括功耗和时间效率）远超TPU。英伟达更注重单位算力成本，单芯片算力大，分母大，显得成本低；谷歌等云厂商则看重数据中心整体成本，TPU在实际场景中更经济。这反映了两家在商业模式上的差异：英伟达卖芯片，谷歌卖云服务，成本考量点不一样。

TPU的出货与技术迭代
-----------

谷歌TPU的出货量今年从250万片上调到300万片，明年预计350万到400万片，需求旺盛。谷歌不仅在自家云服务上用TPU，还开始在欧洲中小客户中推广，进展不错。OpenAI对TPU的需求也很大，可能是因为其模型训练和推理的特定需求。技术上，TPU V7引入了混合专家模型（MOE），能更好支持复杂模型，明年会成为出货主力。老型号如V5和V5E会逐渐退出，谷歌的迭代节奏很清晰：双数型号（如V6）主攻推理，单数型号（如V7）偏重训练，避免研发资源浪费。这种分化让谷歌在AI芯片的专用性上更进一步，同时保持了技术更新的稳定性。

OpenAI的芯片计划
-----------

OpenAI的定制芯片计划挺引人注目，目前了解下来是已经回片测试。明年部署规模从年初预计的60万片上调到80万片，甚至可能接近100万片，前提是流片和性能测试顺利。这芯片性能超预期，目标是3-5年内把对英伟达芯片的依赖降到50%左右，主要用于推理任务，部分场景会与英伟达芯片混训。相比TPU，OpenAI芯片尺寸更大，采用传统PCIe或以太网架构，未来可能用博通的Scale-out Fabric 1.0或Tomahawk 5，互联技术上没谷歌那么激进。效率上，OpenAI针对ChatGPT优化，算力效率高达95%，远超英伟达通用的80%，但通用性差。TPU则针对Gemini 3.0/3.2优化，兼顾训练和推理，灵活性更强。这种差异反映了两家定位：OpenAI聚焦自有模型，谷歌追求云服务生态。

Meta与字节的ASIC
------------

Meta的MTIA 2.0是训推一体芯片，训练和推理需求各占一半，深度绑定Facebook的社交数据，主要优化推荐算法，不对外开放。字节跳动的芯片架构类似，但业务更混杂，既服务抖音、TikTok的推荐系统，也通过豆包等工具提供推理服务，野心更大，想在AI服务市场分杯羹。两家都在ASIC上投入重金，目标是降低对英伟达的依赖，同时贴合自家业务需求。这种“自给自足”的趋势在AI行业越来越明显，尤其是对数据驱动型企业来说，定制芯片能省成本、提效率。

产业链与供应链
-------

谷歌TPU的产业链很成熟，服务器有台达、广达，交换机用Arista、Celestica，光模块靠新易盛、旭创，光纤和互联组件则有康宁和Anritsu的MPO。OpenAI现在100%依赖英伟达GPU，未来ASIC芯片的服务器可能由台达代工，交换机涉及思科、Arista，但具体细节多由下游厂商决定。博通作为芯片设计方，只提供芯片和SDK，PCB、光模块和ODM的选择权在客户手里。谷歌深度参与供应链决策，字节则更多交给服务器厂商。这种分化说明供应链主导权和企业技术能力密切相关，谷歌的垂直整合能力明显更强。

总的来说，AI芯片的竞争已经不只是算力堆叠，架构设计、成本控制、供应链整合都在决定胜负。谷歌TPU在云服务场景下效率和成本占优，OpenAI的芯片计划则直指降本和自主化，Meta和字节的ASIC更专注自家业务。

  

星球中还有更多的国内外GPU/ASIC数据：性能、市场表现等。

知识星球

  

  

我们在星球中，每天都会更新行业信息、投行数据和精选分析报告，我们还会把关键的信息整理到网盘中，持续更新。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eibUqLtN7iawQjIPCdH6J5HQQh7Zib1eWicDMjEA4CY7LdQPdKKVj8ydA6ldthd4TC4nFW1c6CcroL8uA/640?wx_fmt=png&from=appmsg&watermark=1&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=1)