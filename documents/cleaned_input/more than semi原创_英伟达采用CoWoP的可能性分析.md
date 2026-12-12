---
eid: 86b4cf4a6b40
is_stale: false
matched_chains:
- core:英伟达
- core:NVLink
- storage:HBM
- packaging:台积电
- packaging:日月光
- packaging:ASE
- packaging:CoWoS
- packaging:CoWoS-S
- packaging:CoWoS-L
- packaging:先进封装
- packaging:欣兴电子
- packaging:小芯片
- pcb:EMC
- pcb:覆铜板
- pcb:CCL
priority: 8
research_type: T2
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:53'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1e8lzIjicCGSVtGjmzs4jVm9UR9TbaEibM1c0VmSHIXhRcScQfCIbMluC4QZjzl9RTTeSGQvRMYsFubA/0?wx_fmt=jpeg)

英伟达采用CoWoP的可能性分析
================

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

CoWoP这个概念是是上周突然火起来的，也带动了PCB厂商的一波行情，我们也写文章分析过CoWoP。
==================================================

[CoWoS的下一代是CoPoS还是CoWoP？](https://mp.weixin.qq.com/s?__biz=MzE5MTMxMDk1NA==&mid=2247483785&idx=1&sn=4fc96427a1e63df9a3cd5699c9029008&scene=21#wechat_redirect)
==============================================================================================================================================================

今天JP Morgan也对这项技术进行了分析，并讨论了英伟达采用CoWoP的可能性。之前网上大部分的分析都是从技术层面，JP Morgan的分析中提到一点，就是没有台积电的参与，如果仅靠PCB厂商，很难推动CoWoP的发展。

星球中上传过多篇对CoWoP的分析，有兴趣的朋友可以到星球查看。

  

  

正文

  

过去一周，亚洲科技供应链因英伟达传出的一项技术方案而热度高涨 —— 该方案拟用 CoWoP（Chip-on-Wafer-on-PCB，即晶圆上芯片贴装印刷电路板）替代 CoWoS 封装技术。其核心是借助先进的高密度 PCB 技术（如 mSAP 改良半加成法、SLP 类基板印刷电路板等），省去 CoWoS 封装中的 ABF 基板层，让中介层直接与 PCB 实现互连。从当前规划来看，Rubin Ultra 可能会同时推进 CoWoS 和 CoWoP 两种工艺，后续将根据 CoWoP 的发展状况来确定最终采用的封装技术。

CoWoS：

![image-20250805173223461](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8lzIjicCGSVtGjmzs4jVm9UibyFvXsXmwHnItHzcR6aqe8x8xiaIzbicxocibTb1HYGtcooZtg2jSiaFFQ/640?wx_fmt=png&from=appmsg)

  

CoWoP：

![image-20250805173243936](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8lzIjicCGSVtGjmzs4jVm9UgzBRvSOUme1VI3quV0gc7lFY28vuibNiaOZCoL2jQcO3suJIIBV00wxg/640?wx_fmt=png&from=appmsg)

  

### CoWoP 究竟是什么？有哪些优缺点？

CoWoP 是 “Chip-on-Wafer-on-PCB” 的缩写，即晶圆上芯片贴装印刷电路板。在完成 “晶圆上芯片” 中介层的制造后，带有芯片的中介层会直接安装到 PCB（有时也称为平台 PCB）上，而不是像 CoWoS 工艺那样将其键合到 ABF 基板上（这是 CoWoS 中的 “基板上” 环节）。

目前讨论中（尚未证实），移除基板层的优势包括：

*   简化系统结构，减少传输损耗，提升数据传输效率，同时扩大 NVLink 互连的适用范围；
    
*   优化热管理性能，降低功耗；
    
*   降低基板成本（基板成本每代都在上涨）；
    
*   可能减少部分后端测试步骤。
    

但该技术存在明显短板：它尚未经过充分验证，目前只有苹果在使用 mSAP 或 SLP PCB 技术，且苹果所用的 PCB 线路间距更大、板面积更小。要将其应用到载流能力更高的大型 GPU 上，在技术和操作层面都面临不小的挑战。

### CoWoP 商业化的可能性有多大？

综合多项技术挑战来看，我们初步判断 CoWoP 在中期内实现商业化的可能性**较低**。CoWoP 是先进封装领域一条全新的探索性研究路径。从过往情况来看，更高的 I/O 数量和更精细的线宽 / 线距（L/S）（CoWoS-L 已达 5 微米，CoWoS-S 约 10 微米）推动了技术向 ABF 基板迁移；而对于 AI 加速器，即便 ABF 基板，在超越 5/5 微米线宽 / 线距后也可能难以满足需求，因此需要采用玻璃芯基板等其他技术。

与此同时，即便采用 mSAP 技术，当前 PCB 的线宽 / 线距最多只能达到 20-30 微米，与期望性能之间仍有较大差距。此外，**英伟达当前既定的技术路线（向 CoWoS-L、CoPoS 推进，在 Cordelia 主板中采用 GPU 插槽）与 CoWoP 这一新方向也存在明显冲突。**

据我们研究，CoWoP 仍处于探索阶段，**对于 Rubin Ultra，其研发很可能会同时推进 CoWoS-L 和 CoWoP**。不过，考虑到 CoWoS-L 技术成熟，且能满足更精细的线宽 / 线距（可能约 5/5 微米）和更大的封装尺寸需求，Rubin Ultra 更可能采用 CoWoS-L。

在 Rubin Ultra 之后，技术走向还有待观察，CoPoS（面板级封装）、CoWoP 以及 CoWoS 的延伸技术都可能出现在规划中。理论上，CoWoP 的应用可能有两条技术路径：

1.  若大部分复杂信号布线能转移到重布线层（RDL）中介层（即把基板级功能融入 RDL 中介层），那么剩余的电源线路和较简单的信号布线可通过高密度 mSAP PCB 层实现，但前提是其线宽 / 线距能缩小到 10-20 微米；
    
2.  若光互连技术（替代铜互连）在信号通信中得到广泛应用，那么采用高密度 PCB 互连实现电源线路的 CoWoP 结构可能更具现实意义。但目前这些都还处于技术发展的早期阶段。
    

值得注意的是，我们对供应链的研究发现，封装领域的高附加值企业（如台积电）参与度较低，主要参与者是 PCB 厂商和部分 OSAT（外包半导体封装测试厂商），这在我们看来也降低了 CoWoP 商业化的可能性。

### 若 CoWoP 成为现实，会带来什么影响？

尽管我们认为 CoWoP 在中期内成功的可能性较低，但仍需评估其若被采用对半导体供应链的影响。

#### 对 IC 基板的影响

从表面看，这对 ABF 基板厂商不利：随着更复杂、细间距的信号布线转移到中介层的 RDL 层，高端 PCB 层承担起封装内布线任务，基板的附加值可能大幅降低甚至完全消失。

而对于同时涉足 PCB 业务的基板厂商，所受影响可能较小 —— 因为 PCB 规格的提升可能带来显著的收入增长（这种大型 mSAP 板的平均售价至少是现有 AI GPU 模块 HDI 的 1-2 倍，而现有 HDI 的价值已是基板总价值的 2 倍），这说明成本节约并非 CoWoP 技术的主要目标。

不过，竞争加剧带来的不确定性在增加，且新兴 PCB 技术往往面临良率提升的巨大难题。这也会对 ABF 材料厂商造成不利影响，因为 ABF 层的使用将大幅减少，取而代之的是 PCB 层。

#### 对 PCB 制造商的影响

高速性能（ABF 基板的性能略优于 M8/9 PCB）与主板对高电流 / 电压的需求之间的平衡，是阻碍平台 PCB 达到真正基板规格的主要障碍。mSAP 是目前能实现最细线宽 / 线距（25/25 微米）的 PCB（包括 HDI）技术，但与 ABF 基板的亚 10 微米线宽 / 线距能力（且 ABF 还在向更小尺寸发展）相比，仍有较大差距。

因此，具备先进 mSAP 能力且熟悉基板 / 封装工艺的厂商更有机会把握这一机遇。欣兴电子在这方面处于有利地位 —— 它既是苹果 SLP（目前规模最大的 mSAP 项目）的供应商，也涉足 ABF 业务。

同时需要注意的是，与当前 SLP 相比，这种平台 PCB 的挑战更大，因为其板面积非常大（轻易就是现有 SLP 的 50 倍以上，而现有 SLP 的良率问题多年未彻底解决，花了 3-4 年才最终在 iPhone X 上实现商业化）。因此，可能需要大规模投资，尤其是在洁净室、自动化设备和高性能光刻工具方面。那些在 PCB 资本支出上较为激进的投资者也可能参与其中。

#### 对覆铜板（CCL）及其他 PCB 材料的影响

PCB 对高电流 / 电压的需求可能会排除无玻璃纤维的材料（如 ABF 或 RCC），尽管这些材料能实现极高的高速数据传输。因此，平台 PCB 很可能基于现有 mSAP 材料的改进版本（含玻璃纤维）。

自 2019 年以来，EMC 一直是苹果 SLP 的主要供应商（占比超 95%），而苹果 SLP 是目前规模最大的 mSAP 项目（另一主要应用是高性能光收发模块的模块 PCB）。凭借其规模、技术领先地位和与客户的紧密关系，EMC 很可能继续作为主要供应商。

此外，由于当前苹果 SLP 本质上是 M6 级，我们预计更高等级的玻璃纤维（如 NE 或 NER）将被采用，以进一步提升高速特性，全球领先企业Nittobo也可能因此受益。

#### 对半导体测试的影响

根据我们对供应链的研究，CoWoP 可能减少最终测试和系统级测试的步骤，转而采用板级测试。但这需要各步骤的良率极高，而考虑到英伟达产品推出节奏快，且每个环节都采用前沿技术，这一条件很难满足。

研究显示，芯片探针测试步骤可能增加，最终测试需求可能下降（因集成直接在板级进行），而系统级测试（SLT）和板级测试（BLT）需求可能大幅上升（我们认为板级测试的规模会大得多）。若情况属实，可能会改变测试设备的支出结构（更多用于 BLT/SLT 和芯片探针测试，更少用于最终测试）。

不过，我们认为整体测试强度不太可能下降，因为它主要取决于产品推出节奏和产品复杂度，而这两者都在上升。

#### 对晶圆代工厂和 OSAT 的影响

这对台积电不会有重大影响 ——“晶圆上芯片” 步骤基本不变，且随着复合芯片（逻辑小芯片和 HBM 立方体）日益复杂，这些步骤甚至可能需要更多升级。

值得关注的是，英伟达正主导与 PCB 厂商合作推进这一技术变革，而我们的研究显示台积电目前并未积极参与这一方向（它正与日月光（ASE）一起将 CoPoS 作为 Rubin Ultra 之后的主要路线），这在我们看来降低了该技术成功的可信度。

研究还显示，日月光旗下的矽品（SPIL）探索这一路线已有一段时间，说明英伟达似乎在探索多种封装路线。对 OSAT 而言，CoWoP 的商业化可能意味着封装结构与当前 CoWoS-L 明确的任务分工有所不同，但芯片贴装步骤（将 C4 凸点连接到高端 PCB 而非基板）仍需由 OSAT 完成。

  

知识星球

  

  

我们在星球中，每天都会更新行业信息、投行数据和精选分析报告，我们还会把关键的信息整理到网盘中，持续更新。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8lzIjicCGSVtGjmzs4jVm9U7FqfibD9zPKIGCeHDIlLvZJ1lsejHCyUWxwqf6MhFiavpgbaMbZI6HWA/640?wx_fmt=png&from=appmsg)

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicib9ac4XdUyRwbleaVHE401bialJ8M5jfqdQuvotK28miadmQYcBX0KG59HrFJxOLemS8719UYZW57g/640?wx_fmt=png&from=appmsg&randomid=xnedp6rj&watermark=1&wxfrom=5&wx_lazy=1&tp=webp)