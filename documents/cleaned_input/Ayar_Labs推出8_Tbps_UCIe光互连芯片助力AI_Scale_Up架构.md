---
eid: 59b5a9e6b4b5ffe8720617f5f0fc4d4a812b93d1
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
Ayar Labs推出8 Tbps UCIe光互连芯片助力AI Scale-Up架构


参考阅读：

*   [UCIe与下一代AI芯片互连技术](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502909&idx=1&sn=efc158429a0eab2881f944ac5409714c&scene=21#wechat_redirect)

*   [从规格战到实用性：光学技术成AI推理经济可行性关键](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247499763&idx=2&sn=fb0708d3aff51f8085a5f2daa64d01f6&scene=21#wechat_redirect)

*   [Celestial AI突破“内存墙”限制，将HBM与DDR5进行融合](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495024&idx=3&sn=d41d8b0949b20eb7878462d672a3d8fd&scene=21#wechat_redirect)


在AI、HPC及数据中心领域，带宽瓶颈、功耗密度和长距离传输时延已成为传统铜基电互连的“天花板”。Ayar Labs于2025年3月31日发布的8 Tbps TeraPHY光学I/O芯片，作为业界首款符合UCIe标准的光互连芯片，凭借硅光子技术与SuperNova光源的深度融合，为AI规模化架构提供了全新解决方案。


技术架构：硅光子与UCIe的集成创新

TeraPHY芯片的核心在于其硅光子平台，通过标准CMOS工艺实现光电单片集成，内嵌约7000万晶体管和1万多个光子器件。以下是其关键技术构成：

1\. 高带宽设计：8 Tbps的实现路径

TeraPHY依托16波长SuperNova光源，通过波分复用（WDM）技术实现8 Tbps双向带宽。每个波长承载约50 Gbps数据，芯片配置10个全双工光端口（每端口800 Gbps），边缘带宽密度达200 Gbps/mm。与前代4 Tbps版本（8端口，每端口512 Gbps）相比，新款芯片通过端口速率提升和波长优化，显著增强了吞吐能力。这种高密度带宽设计特别契合AI训练和推理中对大规模数据移动的需求。

2\. UCIe接口：开放生态的基石

TeraPHY是首款光接口UCIe芯片，电接口基于AIB（高级接口总线），并全面兼容UCIe标准。这一标准化设计确保了与多厂商芯片的互操作性，光接口则遵循CW-WDM MSA规范，推动了数据中心芯片生态的开放性。相比传统专有接口，UCIe的引入降低了集成复杂度，使TeraPHY能够无缝嵌入多芯片模块（MCM）或系统级封装（SiP）。

3\. SuperNova光源：光互连的“心脏”


SuperNova作为远程多波长光源，是TeraPHY性能的驱动核心。其第二代版本采用分布式反馈（DFB）激光器阵列，输出16个O波段波长（1300 nm，400 GHz间隔），每通道功率超65 mW，总计支持256个光载波，理论带宽可达16 Tbps（当前TeraPHY使用8 Tbps子集）。相比传统单波长光源，SuperNova通过WDM将多波长复用到单根光纤，极大提升了光纤利用率。其高温适应性（支持100°C运行）和远程部署设计，避免了激光器受计算芯片高温影响，确保波长稳定性和寿命。

与Sivers Photonics的合作进一步优化了SuperNova，2024年ECOC大会展示的无主动冷却16波长DFB阵列，验证了其在苛刻环境下的可靠性。Ayar Labs计划2025年推出工程样品，波长数保持16个，目标支持下一代32 Tbps带宽。

4\. 超低延迟与高能效

TeraPHY的端到端时延小于10 ns（电-光转换）加5 ns/米光纤传播时延，总时延较传统电互连降低约10倍。能效方面，每比特功耗低于5 pJ，运行功率约10 W，对比112 Gbps电互连（6-10 pJ/bit）降低4-8倍。这种低功耗特性直接减少了数据中心的散热压力。

5\. 长距传输与可靠性

支持从芯片间（毫米级）到机柜间（2公里）的光传输，TeraPHY结合SuperNova打破了带宽-距离的传统权衡。单片CMOS工艺制造使其抗EMI和电源噪声，符合GR-468标准，确保极端条件下的稳定性。

性能优势：重定义数据中心互连


TeraPHY在带宽、时延和能效上的突破，赋予其超越传统电互连及可插拔光模块的能力：

*   带宽：8 Tbps，较112 Gbps/lane提升5-10倍；

*   时延：小于10 ns + 5 ns/米，降低10倍；

*   能效：低于5 pJ/bit，功耗减少4-8倍；

*   传输距离：毫米至2公里，覆盖全场景。


光学方案无需FEC，规避了纠错引入的时延开销，同时在高频下保持信号完整性，避免串扰和功耗激增。相比传统铜基SerDes或可插拔光模块，TeraPHY在数据中心AI负载中的性能密度（performance per watt）优势尤为显著。

技术演进路径

*   2019年：1.28-2.56 Tbps原型；

*   2023年：4 Tbps光互连；

*   2025年：8 Tbps UCIe芯片。


从早期原型到最新发布，TeraPHY的带宽翻倍得益于SuperNova波长数的增加和端口速率的提升。

生态支持

Ayar Labs在2025年OFC大会展示TeraPHY，获得UCIe联盟成员一致认可。GlobalFoundries称其“凸显硅光子在高效传输中的核心地位”，AMD则强调“UCIe开放生态助力AI网络扩展”。与Sivers、Corning、Jabil等伙伴的协作，进一步完善了供应链和制造能力，过去18个月已交付超1.5万片芯片。

数据中心应用潜力

*   AI集群优化：TeraPHY连接GPU/TPU集群，支持万亿参数模型的高吞吐计算，减少数据移动瓶颈。

*   解耦架构：2公里传输能力实现计算、存储和网络资源的灵活池化，提升机柜密度和制冷效率。

*   HPC突破：优化处理器与加速器通信，推动数据中心HPC迈向百亿亿次算力。

*   CPO赋能：与Jabil合作展示的1 Pbps光源阵列，标志着共封装光学（CPO）在数据中心的系统级应用潜力。


TeraPHY的8 Tbps发布不仅是技术里程碑，也是数据中心互连范式的转折点。其计划2026-2028年产量达每月数百万片，2028年后年产超1亿片，显示出Ayar Labs对规模化部署的信心。然而，挑战在于光电集成测试的复杂性（如光子器件的良率验证）和行业对UCIe生态的广泛采纳速度。未来，SuperNova若实现32 Tbps潜力，TeraPHY或将进一步颠覆数据中心架构。

Ayar Labs的8 Tbps TeraPHY芯片以硅光子、UCIe和SuperNova为核心，突破了传统互连的性能壁垒，为AI驱动的数据中心提供了高带宽、低时延、低功耗的解决方案。这一技术不仅满足当前需求，更为未来的模块化、高效基础设施奠定了基础，成为数据中心领域的关键推动力。

\----------

参考资料：https://ayarlabs.com/news/ayar-labs-unveils-worlds-first-ucie-optical-chiplet-for-ai-scale-up-architectures/


\---【本文完】\---

近期受欢迎的文章：

1.  [HPC/AI存储：VDURA V5000 存储平台](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502843&idx=1&sn=2a21db3fb6531689e86be109e801ee82&scene=21#wechat_redirect)

2.  [Pure Storage FlashBlade//EXA技术分析](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503011&idx=1&sn=2d5ee0a52908fc9bda63b260715445f5&scene=21#wechat_redirect)

3.  [Pliops与vLLM集成技术分析：提升LLM推理性能](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503072&idx=1&sn=8dd9555bb53abec1104337974a50c189&scene=21#wechat_redirect)

4.  [IBM FlashSystem C200：技术解析与评估](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502915&idx=1&sn=535a30aba91bae49d408a61acda1a8d5&scene=21#wechat_redirect)

5.  [SanDisk：技术、产品和战略全面分解](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502719&idx=1&sn=199e374f3598b99f9774ce7865314cd6&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
