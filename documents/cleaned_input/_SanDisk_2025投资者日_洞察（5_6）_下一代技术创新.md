---
eid: 4970e5e972b637fe126e90b4bf102de1dbfe7f43
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
《SanDisk 2025投资者日》洞察（5/6）：下一代技术创新


《SanDisk 2025投资者日》洞察

一、关键数据

二、公司概况

三、产品和技术战略

四、财务与经营

五、下一代技术创新（本文）

六、分析师问答

一、创新背景

1\. 行业挑战：

*   DRAM摩尔定律放缓，扩展速度降至每年5%，AI驱动的LLM需求内存带宽与容量每1-2年增长十倍，形成内存墙。

*   GPU成本68%归因于HBM，凸显内存成本瓶颈。


2\. SanDisk定位：

*   依托NAND与半导体专长，开发可扩展内存技术，解决内存墙，支撑AI计算与边缘应用。


二、3D矩阵内存

1\. 技术概述：

*   基于3D XPoint传统，开发3D矩阵内存，提供DRAM性能与NAND容量和成本优势。

*   采用新型内存单元，支持高密度阵列架构，连接CXL总线，结合系统与介质管理专长。

*   扩展性提供随时间增加的DRAM成本优势。


2\. 开发进展：

*   2017年启动，2023年通过测试载体准备生产，2024年起与imec合作，使用比利时勒文300mm设施（含7亿美元工具及EUV光刻）。

*   imec合作基于访问（300mm工具）、专长（技术互补）、IP（SanDisk保有核心所有权）、可移植性（工艺转移至生产）四大支柱。


3\. 应用场景：

*   航空航天与国防：获美国国防部资助，开发抗辐射内存，比现有方案提升16倍性能。

*   AI基础设施：提供低成本、高性能内存，应对LLM驱动的容量需求。


三、高带宽闪存（HBF）

1\. 技术概述：

*   优化NAND架构，将大规模阵列分割为并行访问的小型阵列，提供HBM级带宽，容量提升8-16倍，成本相当。

*   基于BiCS8，采用CBA与16层芯片堆叠技术，降低翘曲，匹配AI推理工作负载。


2\. 应用场景：

*   云端AI：替代GPU部分HBM芯片，支持4TB内存，适配GPT-4（1.8万亿参数，3.6TB）等LLM，减少数据混洗，兼容多模态与专家混合模型。

*   边缘AI：支持640亿参数模型（如LLaMA 3.1），单芯片提供64GB内存，满足移动设备AI需求，提升边缘推理体验。


3\. 生态与路线图：

*   利用NAND技术路线图，持续提升容量、带宽、能效。

*   与HBM机械与电气特性接近，需主机设备微调，推动开放标准生态系统，组建行业专家技术顾问委员会。


四、战略意义

1\. 市场定位：

*   3D矩阵内存与HBF针对DRAM瓶颈，分别面向高性能AI计算与大容量推理需求，拓展SanDisk在AI与边缘市场的技术影响力。

*   未纳入2025年财务模型，属长期增长潜力。


2\. 合作与创新：

*   imec合作加速3D矩阵内存从实验室到晶圆厂，美国国防部资助强化战略应用。

*   HBF与AI参与者合作开发，开放标准推动行业颠覆。


David Goeckeler

下一波技术创新

感谢你，Luis。我们迎来了最后一个环节，这是一个难得的机会——讨论未来的创新。我们的演讲以创新开始，也将以创新结束。我感到非常幸运，从在创新中心贝尔实验室（Bell Labs）开始职业生涯，到后来领导团队为互联网的发明做出贡献。在Western Digital，如今的SanDisk，我见证了材料科学和物理学领域的卓越创新。对于SanDisk，我们的半导体专长和NAND闪存的基础创新正在融合。

接下来，我将请Alper Ilkbahar再次上台，介绍公司内部正在开发的两个项目。这些项目尚未完全成熟，未包含在Luis的模型中，但它们对当今世界非常重要。AI领域正在快速发展，架构变化（Architectural Changes）不断发生。这是一个根本性的行业转变。Alper将讨论一个多年来在材料科学领域取得进展的项目，以及另一个在过去12-18个月内涌现的项目。Alper，请开始吧。


Alper Ilkbahar

再次早上好，感谢大家在这漫长的上午一直坚持。我很荣幸能分享我们研究人员和工程师的卓越工作。我将重点介绍两个已经开发一段时间的项目。虽然我们已与客户和合作伙伴分享过这些项目，但今天是首次公开披露，这对我们技术人员来说是个特别的日子。这两个项目都针对DRAM摩尔定律（Moore's Law）的终结。


DRAM于1967年发明，1970年实现产品化，在摩尔定律下扩展了40年。然而，过去10-15年，扩展速度放缓至每年约5%。与此同时，受AI中大型语言模型（LLM）的驱动，内存带宽和容量需求呈指数级增长，每一两年可能增长十倍。这种差距，即内存墙（Memory Wall），正导致AI计算成本显著增加。Tachyum的研究表明，现代GPU成本的68%归因于HBM（DRAM组件），凸显了这一问题。

解决内存墙（Memory Wall）


解决内存墙有三种方法。首先是行业已采用的暴力投资法（Brute-Force Method）。其次是探索3D DRAM架构，类似于3D NAND，但技术挑战使其难以实现。第三是开发新的可扩展内存技术，这是我们的追求方向。

3D矩阵内存（3D Matrix Memory）


我很自豪地介绍SanDisk的3D矩阵内存（3D Matrix Memory），它建立在我们作为3D XPoint内存发明者的传统之上。这种创新、可扩展的3D架构提供DRAM般的性能，同时具有NAND闪存的容量和成本。其核心是一种新型内存单元（Memory Cell），支持高密度阵列架构（Dense Array Architectures）。在产品层面，我们将这种内存连接到行业标准的CXL总线，利用我们的系统和介质管理专长。我们预计其高扩展性将随时间增加对DRAM的成本优势。


该项目于2017年在我们的研究机构内启动，使用150mm工具集。到2023年，通过测试载体（Test Vehicles）的推进，我们已准备进入生产。开发使用新材料的新内存技术需要大量资本投入，形成了从实验室到晶圆厂的差距（Lab-to-Fab Gap）。为弥合这一差距，自2024年起，我们与imec合作，在其位于比利时勒文（Leuven）的300mm尖端设施中开展工作。

imec是半导体行业的顶级研究组织，被誉为行业的“瑞士”，通过预竞争研究（Pre-Competitive Research）促进技术路线图对齐。我们参与imec的计划已有十多年，对此次合作感到兴奋。imec全球战略伙伴关系执行副总裁Max Mirgoli深入参与半导体项目。我最近与他讨论了这一合作，我想分享那次谈话的内容。


Alper Ilkbahar与Max Mirgoli对话

Alper Ilkbahar

Max，今天很高兴有你加入。感谢你从繁忙的日程中抽出时间。你对SanDisk的3D矩阵内存（3D Matrix Memory）技术开发有独特见解。在这个AI驱动的内存与计算时代，我很期待你分享你的观点。

首先，请谈谈SanDisk与imec在名为Project Neo的项目中的独特合作结构。

Max Mirgoli

感谢给我这个机会。Project Neo基于四个支柱快速构建：访问（Access）、专长（Expertise）、知识产权（IP）和可移植性（Portability）。在访问方面，imec拥有最先进的300mm工具，你们的工程团队认为这些工具是必需的。在专长方面，我们的团队认可彼此的优势，构建项目以利用这些优势确保成功。在知识产权方面，我们设计了一个结构，确保SanDisk保有开发的核心IP所有权。在可移植性方面，我们确保工艺能够无缝转移到生产设施。

Alper Ilkbahar

访问是我们项目的主要支柱。你能详细说明imec在勒文（Leuven）设施的基础设施投资，以及Project Neo的特别之处吗？

Max Mirgoli

imec在过去40年中对先进工具投资超过45亿美元。与SanDisk的技术开发团队一起，我们为该项目确定了价值7亿美元的工具。SanDisk还带来了我们适配的特定工具。关键差异化因素是我们与ASML长达40年的合作，使SanDisk能够使用EUV光刻工具（EUV Lithography Tools），加速开发并更快验证概念。

Alper Ilkbahar

从宏观层面看，当前全球内存行业的主要驱动因素是什么？

Max Mirgoli

AI基础设施正吸引巨额投资，主要集中在计算而非内存领域，大量投资仅带来微小的技术进步。Project Neo是完美的解决方案，提供DRAM般的性能，成本更低，并拥有强大的扩展路径（Scaling Path）。

Alper Ilkbahar

我们完全同意，这就是我们对3D矩阵内存感到兴奋的原因。开发有用的产品需要与市场和客户紧密结合（Market and Customer Coupling）。SanDisk有创造市场驱动技术（Market-Driven Technologies）的历史。鉴于我们自2017年以来的投入和去年加速的开发，你是否相信SanDisk拥有满足市场需求的正确技术？

Max Mirgoli

SanDisk拥有规模、专长和承诺，使Project Neo成功，开发出满足市场需求的产品。

Alper Ilkbahar

感谢你，Max，以及整个imec团队的合作。我们之间的那片晶圆每天在imec运行3D矩阵内存。


Alper Ilkbahar

我们对这项技术充满热情，志向甚至超越这个世界——字面意义上。去年，我们获得美国国防部（U.S. Department of Defense）的一项资助，用于开发面向航空航天和国防的下一代战略抗辐射内存（Strategic Radiation-Hard Memory），利用3D矩阵内存架构和材料。这种设备比现有解决方案提供16倍的优势，开启了新能力。从十个申请中脱颖而出，我们为这一奖项感到荣幸和肯定。


高带宽闪存（High Bandwidth Flash, HBF）


解决内存墙（Memory Wall）的第四种方案是重新构想NAND闪存。我们已优化NAND闪存的成本和密度，构建了大规模内存阵列（Massive Memory Arrays）。我们挑战工程师探索其它优化机会，开发出一种将大规模阵列分割为多个并行访问的小型阵列（Smaller Arrays）的架构，提供巨大带宽。


这催生了高带宽闪存（High Bandwidth Flash, HBF），用于增强HBM在AI推理工作负载中的应用。HBF匹配HBM的带宽，同时提供8-16倍的容量，成本相当，采用BiCS8结合CMOS键合阵列（CMOS Bonded Array, CBA）和专有堆叠技术，实现超低翘曲的16层芯片堆叠（Die Stacked 16-High）。过去一年，我们与主要AI参与者合作开发，设想HBF替代GPU中的部分HBM芯片，显著增加容量。


最初，我们假设HBM对于需要频繁更新的数据结构（如KV缓存，KV Caches）是必需的。然而，DeepSeek宣布的多头潜注意力（Multi-Headed Latent Attention）等创新将KV缓存大小减少了93%。这使得单个GPU上可容纳4TB内存，足以支持像GPT-4（1.8万亿参数，3.6TB）这样的前沿大型语言模型（Frontier LLM）。这消除了数据混洗（Data Shuffling），支持更大的LLM、专家混合模型（Mixture of Experts Models）以及结合文本、音频和视频的多模态模型（Multimodal Models）。


边缘设备上的HBF（HBF at the Edge）


在边缘设备（Edge）的AI应用中，移动设备缺乏空间、功耗和内存来支持强大的AI。数十亿参数的小型模型表现不佳。一个假设的640亿参数模型，如LLaMA 3.1或DeepSeek 70B，需要64GB内存，单个HBF芯片即可提供。DeepSeek推广的专家混合模型将大型模型拆分为较小的模型，每个token仅激活少量模型，降低计算需求但增加内存需求。HBF支持这些模型，为边缘设备带来变革性的AI体验。

HBF技术路线图与生态系统


HBF利用我们可扩展的NAND闪存技术路线图，预计在容量、带宽和能效（Energy Efficiency）方面持续进步。虽然HBF与HBM并非直接兼容，但其机械和电气特性接近，仅需主机设备微小调整。我们正组建一个由行业专家组成的技术顾问委员会，推动HBF的开放标准生态系统，重现SanDisk的创新精神，颠覆内存行业。

\----------

参考资料：SanDisk. (2025, February 11). SanDisk investor day 2025. Retrieved from https://shop.sandisk.com/company/newsroom/press-releases/2025/sandisk-investor-day-2025


\---【本文完】\---

近期受欢迎的文章：

1.  [UALink 1.0发布：AI与HPC互连技术的开放革命](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503374&idx=2&sn=2c0a92ae15f4266bbe2f95fafc7c6fd8&scene=21#wechat_redirect)

2.  [OpenAI研究科学家：从Transformer的历史塑造AI的未来（演讲）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503235&idx=1&sn=ee4bf45ffe773dc3ea468cb2ad1d4670&scene=21#wechat_redirect)

3.  [数据存储元数据服务的趋势](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503213&idx=1&sn=411cc9b639d3da2fdae2af37041b8b3c&scene=21#wechat_redirect)

4.  [NVIDIA Dynamo：大规模AI推理的操作系统](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503645&idx=1&sn=84e6b93b49003e2221e011fb5eeef604&scene=21#wechat_redirect)

5.  [Meta力推QLC SSD：数据中心存储新范式？](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503257&idx=1&sn=8213eaa1f0b825becef7c6da98463d6e&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
