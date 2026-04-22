---
eid: eaa9d4c53d8f
is_stale: false
matched_chains:
- core:NVIDIA
- storage:HBM
- storage:DDR5
- packaging:TSMC
- packaging:台积电
- packaging:CoWoS
- packaging:CoWoS-S
- packaging:CoWoS-L
- optical:CPO
- asic:Broadcom
- asic:TPU
priority: 8
research_type: T2
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:52'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1e9pekPsQKHkhQ7964lI7JEvC3joG7j8k7DHNOMY4C9kodnuUdibic1yKbVvopREZAv5vyqqMknBgAkA/0?wx_fmt=jpeg)

JP Morgan--台积电CoWoS和WMCM的客户和产能分析
================================

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

平时看研报比较喜欢看的是能给出一些比较核心数据的报告，当然我们之前也强调过，每个机构给出的预测或者统计数据都会有些差别，我们要综合来看。今天这篇文章，我们来看下JP Morgan对台积电的CoWos和WWCM的一个分析，包含对客户需求的分析和产能的预测，报告中还给出了一些投资的分析和展望，为了公众号的合规性要求，这些内容就不在文章中展示了，有兴趣的读者可以到星球看报告的原文。

客户需求分析
------

### GPU客户

对于NVIDIA，JP Morgan预计其2026年CoWoS需求将增长25%，达到58%的份额，主要由Rubin平台的迁移驱动。Rubin平台预计将导致封装尺寸增加50%，从而减少每片晶圆的CoWoS封装数量。此外，NVIDIA的Vera CPU将迁移到CoWoS-R封装（不含HBM，仅使用LPDDR5），这进一步推动了需求。JP Morgan调整了2026年CoWoS预测，反映出Blackwell在2025年上半年的库存调整以及中国GPU市场需求的减少。预计2025年将生产520万个Blackwell单元，2026年生产180万个Blackwell单元和570万个Rubin GPU单元，以及150万个Vera CPU。NVIDIA的GPU单位出货量在2026年预计没有增长，主要是由于对Blackwell出货量的保守调整。然而，如果Rubin平台推出速度加快或Vera CPU的CoWoS-R封装规格显著扩大，可能会带来上行空间。到2027年，NVIDIA的需求预计继续强劲增长，Rubin和Rubin Ultra（封装尺寸增加近80%）将进一步推高CoWoS需求。JP Morgan还提到，NVIDIA近期在倒挂的N4优先订单中增加了5-7%，主要来自RTX 50系列（包括基于GB202芯片的中国专用AI加速器）。

对于AMD，JP Morgan指出其CoWoS需求在2025年和2026年表现低迷，主要受到MI300系列在中国市场出货限制的影响。供应链研究显示，MI300系列市场需求乏力，但对MI400系列（特别是MI450系列）在2026年下半年及以后的前景更为乐观。一些AI实验室客户可能会推出基于MI450系列的半定制版本，通过软件和硬件优化确保更稳定的出货量，这为AMD在2026年底至2027年的增长提供了潜力。

### ASIC客户

Broadcom被认为是ASIC客户中的领导者，预计到2027年将实现稳定增长，这主要得益于其在Google TPU（张量处理单元）市场的主导地位。Google TPU的复杂性和封装尺寸不断增加，推动了Broadcom对CoWoS的持续需求。预计Meta将在2025年开始量产其首款基于CoWoS的AI加速器，2026年初期产量可能达到50万个单位，但具体增长轨迹取决于工程测试的进展。展望2027年，一些新兴ASIC项目（如OpenAI、SoftBank、Izanagi、ARM的XPU等）预计将开始大规模量产，进一步支撑CoWoS需求的增长。然而，JP Morgan略微下调了2026年的CoWoS预测，原因是MediaTek的TPU项目（TPUv）推迟量产。尽管MediaTek仍与Google的TPU项目合作，并取得了工程执行上的进展，但其量产节奏放缓。MediaTek的AI加速器可能与Meta等其他云服务提供商（CSP）有合作，但在第二代AI ASIC中，Broadcom仍将是主要供应商，而MediaTek可能从XPU附加机会中受益。

对于Alchip和AWS，Alchip在AWS的Trainium 3项目中占据有利地位，预计2026年CoWoS-R的产量将显著增加。尽管关于Trainium 3项目归属存在不同意见，但供应链研究表明，Alchip仍主要负责TSMC的CoWoS-R后端工艺和N3前端工艺的布局。JP Morgan提到一个并行的N3项目可能采用非TSMC后端（如SPIL的FOCOS方案），但该项目的活跃度较低。预计Trainium 2和Trainium 3项目将在2026年并存，Trainium 3将在2026年下半年成为主流，并持续到2027年和2028年初。基于N2的Trainium 4项目的设计合作伙伴预计将在2025年第三季度确定，该项目可能采用CoWoS-L和3D SoIC技术，执行复杂度较高。

### 非AI应用

CoWoS的生态系统日趋成熟，越来越多的非AI处理器开始采用CoWoS封装。网络设备一直是CoWoS封装的高端应用市场，例如NVIDIA的部分CPO交换机配置已采用CoWoS-S。如前所述，NVIDIA的Vera CPU预计在2026年开始采用CoWoS-R封装（结合处理器芯片和LPDDR5）。同样，AMD的高端Venice服务器CPU也可能采用CoWoS封装，并结合HBM。随着内存互连延迟成为系统性能的瓶颈，更多处理器类别预计将采用CoWoS-R封装，以优化性能。这一趋势表明CoWoS的应用范围正在从AI扩展到更广泛的计算领域。

### Apple WMCM采用

苹果在2026年对WMCM的采用规模将显著扩大，预计覆盖所有高端iPhone型号（包括折叠、Pro和Pro Max型号），使用A20 Pro应用处理器（基于N2工艺）。预计WMCM产能到2026年底将达到每月2.7万片晶圆，到2027年底进一步增至每月4万片晶圆。长期来看，所有iPhone型号可能都会迁移到WMCM，这将需要每月约10万片的WMCM产能，代表未来几年显著的产能扩张计划。WMCM工艺相比CoWoS较为简单，可视为一种简化版的CoW-R工艺，使用更便宜的RDL（重布线层）工艺且无需基板附着。JP Morgan估计WMCM的晶圆价格约为InFO工艺的1/2，每片晶圆约2200至2500美元，但由于应用处理器耗用的晶圆数量较多，仍将为TSMC带来可观的收入增长。WMCM产能的建设将通过转换部分InFO产能（特别是3-4层RDL，因其与InFO的间距大小相似，仅需小幅调整）以及新增产能（主要用于芯片附着和检测/计量步骤）来实现。JP Morgan还提到，当前的InFO产能最终将从每月23万片逐步缩减，以支持WMCM的增长。

产能与技术分析
-------

TSMC的CoWoS产能到2027年基本保持稳定，但由于中国市场对GPU（特别是NVIDIA和AMD）的需求减少，以及WMCM产能的单独建模，2025年下半年的产能扩张计划略有放缓。JP Morgan预计，TSMC的CoWoS产能到2025年底将达到每月69,000至84,000片晶圆（wpfm），低于之前的预测。这一调整反映了2025年下半年中国GPU需求的损失以及更谨慎的产能建设节奏。尽管如此，JP Morgan认为CoWoS供需将在2026年下半年达到平衡，除非NVIDIA的Rubin平台或A1 ASIC需求在2026至2027年出现显著超预期增长。非TSMC的CoWoS产能（即由其他OSATs，如外包半导体封装与测试厂商）被认为非常有限，尤其是在向CoWoS-L（局部互连技术）迁移后，用于大批量项目的非TSMC产能规模较小。未来可能会有一些CoWoS-R（基于重布线层的CoWoS变种）等项目外包给OSATs，但规模预计仍将较小。

![image-20250629180406652](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9pekPsQKHkhQ7964lI7JEvQgak2AfwibYxsZnUYWGCpus04AMlhhuudAp64cUqyPyaibI6NBBqZl6g/640?wx_fmt=png&from=appmsg)

  

![image-20250629180439403](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9pekPsQKHkhQ7964lI7JEvPmHDFdx4MNibu4PKkv6bK4ibFKPDaf2bCcXIT9efJUbCGz98Ndq2xy6w/640?wx_fmt=png&from=appmsg)

  

在技术层面，预计到2026年，CoWoS-L将占TSMC CoWoS总产量的64%。这一比例的提升得益于更多客户（不仅是NVIDIA）开始从2026年下半年起迁移到CoWoS-L，例如AMD的MI450系列和Broadcom的高端TPU版本。这种技术迁移显著提高了CoWoS的平均售价（ASP），因为CoWoS-L能够支持更复杂和大尺寸的封装需求。JP Morgan还通过与前端晶圆和HBM（高带宽内存）出货量的三角验证，调整了对后端CoWoS产能的预期，指出一些市场预测（2026年CoWoS产能达到每月100,000至120,000片晶圆）过于乐观。TSMC的CoWoS产能规划与前端晶圆生产和HBM出货量保持一致，以确保供需平衡。

![image-20250629180522041](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9pekPsQKHkhQ7964lI7JEvzgqwia8z8M1xlaPD2y79dsyYUzYmvIvy9nRiaE0yAWPQ0sujo7VBwVwA/640?wx_fmt=png&from=appmsg)

  

关于WMCM，JP Morgan指出其工艺相比CoWoS更为简单，可视为一种简化版的CoW-R（Chip-on-Wafer with Redistribution Layer）工艺，使用更便宜的RDL工艺且无需基板附着。WMCM的晶圆价格预计约为InFO（Integrated Fan-Out）工艺的1/2，每片晶圆价格在2,200至2,500美元之间。尽管价格较低，但由于应用处理器（如苹果的A20 Pro）耗用的晶圆数量较多，WMCM仍将为TSMC带来显著的收入贡献。JP Morgan预计WMCM产能到2026年底将达到每月27,000片晶圆，到2027年底进一步增至每月40,000片晶圆。长期来看，如果所有iPhone型号都迁移到WMCM，TSMC可能需要每月约100,000片晶圆的WMCM产能，这意味着未来几年需要大规模的产能扩张。WMCM产能的建设将通过两方面实现：一是将部分InFO产能转换为WMCM（特别是3-4层RDL，因其间距大小与InFO相似，仅需小幅调整）；二是新增产能，主要用于芯片附着和检测/计量步骤。JP Morgan还提到，TSMC当前的InFO产能（每月约230,000片晶圆）将逐步缩减，以支持WMCM产能的增长。