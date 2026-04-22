---
eid: 51c542c1cb27
is_stale: false
matched_chains:
- alibaba
- M7:Microsoft
- M7:微软
- M7:NVIDIA
priority: 7
research_type: T3
source_account: AGI小咖
strategic_alert: false
triage_date: '2026-02-01 19:48:38'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/UPhWkN3gKG7EHiaibJiaglDNXicfFsvnGSVpxwWSdaLd4gMd1RFILdP9SDqPRrfc8a9mZcMrpHia0AN0oOibVm5WWAFg/0?wx_fmt=jpeg)

吉瓦级 (GW) 算力来临：深度解构 SRv6 (uSID vs G-SID)，揭秘息壤、阿里、Meta、AWS 的最佳实践
==============================================================

原创 AGI小咖 AGI小咖 [AGI小咖](javascript:void\(0\);)

在小说阅读器中沉浸阅读

**摘要**

  

  

  

在\[[超节点](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483935&idx=1&sn=2da40d0e77626d9132b6a8d0bd4a4fab&scene=21#wechat_redirect)\]、\[[UALink](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483845&idx=1&sn=1ca22137928bd5c401aca02c8f09ccdc&scene=21#wechat_redirect)\]、\[[博通SUE](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483859&idx=1&sn=805fb3ea86be7d9cf02999644f95055f&scene=21#wechat_redirect)\]、\[[ESUN](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483992&idx=1&sn=b647415608178d93bd4c0e409a627348&scene=21#wechat_redirect)\]、\[[字节EthLink](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483872&idx=1&sn=d26436f2f713535cbbaaa1bb3cf98ddf&scene=21#wechat_redirect)\]等Scale-Up篇章后，吉瓦级（GW）AI数据中心的真正挑战转向Scale-Across。本文基于RFC、draft及OCP 2024/2025峰会等为参考基准，深度解构SRv6的核心冲突——uSID（AI/DC阵营）与G-SID（运营商阵营）的“标准化休战”，复盘息壤SRv6、Meta（DSF/NSF）、阿里（HPN）、AWS（SRD）最佳实践，看看SRv6如何助力实现OpenAI “星际之门”/马斯克 xAI/Meta “Prometheus”等吉瓦级（GW）AI数据中心端到端互联，有不妥之处欢迎指点迷津！！！

01

“超节点”之后，吉瓦级（GW）算力的Scale-Across困局

1.1 万卡/十万卡/百万卡AI集群时代：为何 SRv6 成为必然选择？

随着AI大模型广泛采用MoE等并行计算架构，超节点规模的扩展正面临机柜互联能力的严峻挑战，非超节点的Scale-up组网也同样诸侯各凭能力各占山头（如前序文章\[[超节点](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483935&idx=1&sn=2da40d0e77626d9132b6a8d0bd4a4fab&scene=21#wechat_redirect)\]、\[[UALink](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483845&idx=1&sn=1ca22137928bd5c401aca02c8f09ccdc&scene=21#wechat_redirect)\]、\[[博通SUE](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483859&idx=1&sn=805fb3ea86be7d9cf02999644f95055f&scene=21#wechat_redirect)\]、\[[ESUN](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483992&idx=1&sn=b647415608178d93bd4c0e409a627348&scene=21#wechat_redirect)\]、\[[字节EthLink](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483872&idx=1&sn=d26436f2f713535cbbaaa1bb3cf98ddf&scene=21#wechat_redirect)\]），唯一不变的主线是开放以太网生态持续向前迭代发展，若以太网路线的Scale-up网络的演进主线为ESUN统一网络层，传输层为ESUN-T与UALink的两强争霸，那么以太网的Scale-out网络的Rocev2网络显得有点高处不胜寒，而以太网的Scale-accross网络赛道也比较宽敞，毕竟只有SRv6一家，可能前期还有SR-MPLS (Segment Routing over MPLS) ——SR-MPLS 本质上是一种依赖于MPLS数据平面的 overlay 技术，当流量跨越数据中心 (DC) 和广域网 (WAN) 边界时，必须部署协议“拼接”(stitching) 网关（例如，VXLAN-to-MPLS），这显著增加了延迟、资本支出 (CAPEX) 和运维 (O&M) 负担；另外，其可拓展性、可编程性相对SRv6而言也没有什么优势，在国内已经很久没有听到SR-MPLS的声音了，虽然前期SR-MPLS刚推出的时候“AGI小咖”还做过一些BGP SR-policy、BGP SR-TE、SR-TE等的海外运营商全球骨干网、全国省级资源池互联DCI网络上的技术创新应用实践，目前看起来成为AI时代的标本了。

接下来我们一起从SRv6的技术原理出发，结合RFC标准和Draft草案，以及SRv6在运营商、国内和国际知名大厂的AI落地实践中看看SRv6如何定义确定性、无损、“AI+”的智能高速公路。

02

SRv6架构解构——赋能吉瓦级（GW）Fabric的“智能API”

要理解 SRv6 如何赋能 AI，必须深入其协议架构，特别是那些使其具备强大可编程性的核心 RFC（Request for Comments）标准 。

2.1 SRv6 基础架构 (RFC 8402, 8754, 8986)
------------------------------------

2.1.1 核心架构 (RFC 8402)

RFC 8402《Segment Routing Architecture》是SR的基本概念的纲领性文件 ——定义了Segment Routing (SR)、Segment ID (SID)、SR Domain、SR Policy等最核心的概念。另外也明确提出了SR架构可以应用于两种数据平面：SR-MPLS (使用MPLS标签作为SID)+SRv6 (使用IPv6地址作为SID)；

2.1.2 分段路由报头 (SRH) (RFC 8754)

RFC 8754《IPv6 Segment Routing Header》是SRv6数据包格式和转发行为的“黄金标准”，其核心内容是定义了SRv6的路径转发信息放置在一个全新的IPv6扩展头（Routing Type 4）、规定了指针（Segments Left）执行动作和联动路由器执行下一步封装解封装的动作。

2.1.3 “可编程”的灵魂（RFC 8986）：

SRv6的革命性在于RFC 8986（SRv6 Network Programming）标准——RFC 8986 的核心是定义了 SID 的“可编程性”，它规定了128位SID必须遵循 {Locator:Function:Argument} 结构，其中“Locator”负责可达性，“Function”则定义了节点必须执行的具体网络指令（如 End.X 的强制转发或 End.DT4 的VPN解封装），而‘Argument’则为这些指令传递可选参数。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7EHiaibJiaglDNXicfFsvnGSVpM7TLzHcKb68kHILOyYzmx4c7LaiaEiargZ3uVSGhWwS42qQQGuHh3TjA/640?wx_fmt=png&from=appmsg)

图1：SRv6 报头与可编程性示意图 

SRv6将网络智能从核心交换机转移到了源头（主机/NIC/DPU），实现了真正的源路由（Source-Routing）。

2.1.4 面向 AI 的关键 IETF 草案

draft-filsfils-srv6ops-srv6-ai-backend (SRv6 for Deterministic Path Placement in AI Backends) 是定义 SRv6 AI 集群网络架构中里程碑式草案，核心是规范了智能网卡 (NIC)  如何使用封装行为（如H.Encaps.Red一种 RFC 8986 行为的变体）将 RoCEv2 流量封装在 IPv6 报头中），明确引用 uSID (Micro-Segment) 或其 IETF 标准名称 NEXT-CSID作为在AI Fabric中实现确定性路径的核心机制。

2.1.5 AI 集群的 SID 组合拳：SRH-Less 架构

该架构的核心是放弃SRH，转而利用RFC 8986的 {LOC:FUNCT:ARG} 结构，将uSID（压缩指令）编码到128位IPv6目的地址的ARG字段中；这使得每一跳交换机能通过“移位”操作就地更新DA来执行下一跳指令，从而在零SRH开销下实现完整的路径编程

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7EHiaibJiaglDNXicfFsvnGSVp5cwYvpH1fz6IEFGLJeHwIGoYuYG1TebfDGrNd1vLB4Lpmic9ZpSsnxA/640?wx_fmt=png&from=appmsg)

图2：uSID (NEXT-C-SID) SRH-less 转发模型

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7EHiaibJiaglDNXicfFsvnGSVpyILlwicZ0M8vH5MIRA095tXylZcWrnMLM1vXzicHIVicZLstLOONEEB1Q/640?wx_fmt=png&from=appmsg)

图3：uSID 结构 (uSID Carrier) 

在实际的 AI 集群部署中（如微软和阿里的案例所示）尤其是在AI Fabric内部流量并不会频繁使用 RFC 8754 定义的庞大 SRH 报头，相反采用一种高效的压缩机制——核心是利用RFC 8986的ARG字段来“重载”携带后续的微指令（uSID），从而将完整的路径指令压缩并编码到128位的IPv6目的地址（DA）中。

总体而言，在AI Fabric中，RFC 8986（网络可编程性）与RFC 9800（压缩SRH实现了SRH-less架构）的组合共同构成了SRv6的“杀手级应用”：一个标准的IPv6目的地址（DA）本身就是一个承载多跳确定性路径的压缩程序，完美的解决了ipv6可编程特性与SRH头开销大的问题。

在此基础上，SRv6网络利用BGP "Color"将业务“意图”映射到SRv6 TE Policy (RFC 9256)实现意图转发，并结合SBFD提供（小于50ms的）电信级OAM故障检测与保护倒换，同时依靠iFIT随流检测技术，通过“数据包即探针”的方式对真实业务流进行逐跳SLA性能（如时延、丢包）的可视化监控，这三者的协同共同构成了完整的、意图驱动、高可靠且SLA可视的可运营SRv6服务体系。

2.2 开销之争：G-SID vs uSID

SRv6最大的争议是其128位/跳的SRH（RFC 8754）报头开销，这对于AI（RoCEv2）和5G的小包负载是不可接受的。对此，2025年6月发布的RFC 9800（压缩编码）极具智慧地定义了一个通用的C-SID（Compressed SRv6 Segment List Encoding）框架，最终形成了两大阵营的“标准化休战”。这不是技术优劣，而是“场景权衡”：NEXT-C-SID（源自uSID）和REPLACE-C-SID（源自G-SID）。

*   G-SID (REPLACE-C-SID 风格)：
    

由华为、中国移动、中兴阵营主导设计的一种专为运营商广域网（5G/WAN）“替换”压缩方案。G-SID的核心特点是始终需要SRH：将公共Locator前缀放在IPv6 DA中，而SRH列表仅携带压缩后的G-SID。在SRv6数据包经过的每一跳，节点从SRH中取出G-SID“替换”DA的一部分，进而动态构造出下一个128位完整SID。G-SID的设计初衷是为了解决广域网场景中路径可能非常长（例如超过10跳）且需要使用SRH进行确定性路径规划的问题，通过最大化压缩SRH列表本身来实现卓越的长路径扩展性。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7EHiaibJiaglDNXicfFsvnGSVpZfmrcIfyxEFL5YSjuNjpMYBM8r86CSGABINB2Car9Jfa2QurxCVs7g/640?wx_fmt=png&from=appmsg)

图4：G-SID (REPLACE-C-SID) “替换”转发模型

*   uSID (NEXT-C-SID 风格)
    

由思科、微软、阿里巴巴等阵营推动设计的一种专为AI数据中心（AI Fabric）的“容器化”压缩方案。uSID的核心特点是将多个16位或32位的uSID（微型分段）“打包”进一个128位的“容器”中。在数据中心这种短路径（例如少于6跳）的特定场景下，这个128位的“容器”可以直接被用作IPv6的目的地址（DA），从而实现了完全不需要SRH扩展报头（SRH-less）的架构。uSID的核心优势在于一个40字节的标准IPv6报头就能承载多达6跳的确定性路径，对开销和延迟极其敏感的RoCEv2流量场景极具诱惑性，加上uSID能够与SONiC、eBPF等开放生态的深度集成，成为微软和阿里AI Fabric的首选方案。

2.3 压缩方案的SWOT战略分析 (uSID vs G-SID)

技术选型是生态、成本和演进路径的战略问题。此SWOT分析旨在为决策者提供一个清晰的战略对比框架。

**维度**

**uSID (NEXT-C-SID)**

**G-SID (REPLACE-C-SID)**

优势(Strengths)

1.SRH-less 极致效率：3-6跳内零开销（40B IPv6头）；

2.高压缩率：平均达62%；

3.无状态转发：逻辑在包头内（移位），节点无需维护状态；

4.开放生态成熟：深度集成SONiC/eBPF，获微软/阿里采纳。

1.长路径扩展性：压缩SRH列表，支持任意跳数，契合WAN；

2.地址规划灵活：仅替换DA部分，对现有Locator规划要求低；

3.运营商主导：中移动/华为推动，在电信骨干网优势明显。

劣势(Weaknesses)

1.SRH-less 路径受限：DA容器仅支持约6跳，超长仍需SRH；

2.地址规划要求高：高压缩率依赖严格的Block Prefix规划。

1.强制SRH开销：即使1跳也必须携带SRH，基础开销高；

2.压缩率低：平均仅29%-39%，低于 uSID；

3.有状态：需分发和维护SID映射，控制平面复杂。

机会(Opportunities)

1.AI/DC 事实标准：凭AI Fabric（低延迟/短路径）压倒性优势；

2.边缘与主机：SRH-less特性适合资源受限的主机(eBPF)和5G边缘。

1.5G/算力骨干网：“东数西算”等长距跨域场景的关键优势；

2.SR-MPLS 迁移：操作模式近SR-MPLS，为运营商提供平滑迁移路径。

威胁(Threats)

1\. 跨域复杂度：与G-SID等域互通时，边界网关需重封装。

1\. 丢失 AI/DC 市场：因SRH开销和低压缩率，在DC竞争中处劣势；

2. 开放生态滞后：G-SID更依赖私有实现，不如uSID开放（SONiC）。

RFC 9800 表面上是“统一标准”，实则是“标准化休战”，也是两种不同场景（AI/DC 场景 vs. Telco/WAN 场景）在网络架构上的根本性分歧，这种分歧也体现在两种不同的实现目标上：uSID 优化的是绝对开销（40字节 vs >48字节）、G-SID 优化的是 SRH 列表扩展性（支持20跳 vs 6跳），也形成两种市场分化阵营：uSID 阵营（Cisco/Microsoft/Alibaba）通过拥抱开源 (SONiC)获得在增长最快的 AI/Cloud 市场获得了事实上的主导地位；而 G-SID 阵营（China Mobile/Huawei）继续巩固传统运营商优势市场。这是否意味着未来网络的异构组网呢？即uSID 主导 DC 内部，G-SID 主导 WAN 骨干网，两者在 DCI 网关处互通。

03

SRv6最佳实践

3.1 案例实战：SRv6的规模化部署

*   中国移动 (China Mobile)：G-SRv6 与 L4 自治网络 (AN)
    

为应对全球最大规模骨干网和智算中心的报头开销与运维（O&M）复杂性挑战，移动牵头开发了G-SRv6（REPLACE-C-SID）以压缩广域网报头。更关键的是将SRv6 TE Fabric与SDN 控制器和 AI Agent 深度集成，实现了L4级别自治网络（AN），还将故障平均修复时间 (MTTR) 降低了 30%。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7EHiaibJiaglDNXicfFsvnGSVp1gXwXgDpErIA4qpMEmUMYupYdQbkRjbNxFdEvic11blZZZQ9SRnx5ibg/640?wx_fmt=png&from=appmsg)

图5：SRv6 TE-based L3VPN (广域网/算力网) 应用示意图 

另外，中国移动在2025年7月主导的 IETF 关键草案，主要如下：

○draft-cheng-spring-srv6-for-ai-network-00 ：专门为 AI 网络（大象流、低熵）提出的 SRv6 TE 方案，核心是利用 CSID (G-SID) 和 SDN 控制器满足 AI 训练的 QoS 需求；

○draft-cheng-spring-srv6-encoding-network-sliceid-11 ：定义了如何在 SRv6 报头中编码网络切片 ID (NRP-ID)，为 5G 和算力网络所需的端到端切片提供了标准的、与路径无关的标识符；

○draft-cheng-lsr-extension-opt-srv6-sid-adv-02 ：针对Flex-Algo（见 4.2.1 节）场景提出通过“基准 SID + 偏移量”批量生成 SID，大幅减少 LSDB 的大小，解决了骨干网扩展性问题。

*   中国电信 (China Telecom) (天翼云, 息壤)
    

为支撑“东数西算”战略，中国电信“息壤”平台率先构建了全国一体化SRv6算力网络——以SRv6为统一Overlay，消除了VXLAN-to-MPLS网关（运维降低40%），且在AI训练场景中实现了1.5TB数据跨2000公里仅需42分钟（提速90%）的卓越性能。另外，“息壤”的底座全面采用IETF标准C-SID (RFC 9556)以确保跨厂商互操作性，将其部署在联合Broadcom/NVIDIA开发的SONiC白盒交换机上。还利用SRv6 Endpoint行为（如End.DT46）、SR Policy按需编排高带宽通道和集成iFIT保障传输质量SLA，正如《“息壤”算力调度平台技术白皮书（2024版）》所强调，该架构不仅打通了云、网、算边界，更以“全 IPv6 + 可编程 SRv6 + 标准化压缩”奠定了智能云网新底座，真正实现“算力像水电一样即取即用”。

在最近两年的（即OCP 2024/2025）的峰会上，微软分享了利用基于SRv6 uSID（$NEXT-C-SID$）的完全源路由AI后端网络，架构核心是将路径选择的“最终控制权”交给终端主机 (Host/NIC/DPU) ，完全部署在SONiC (开源网络操作系统) 和 FRR (开源路由软件栈)组成的开放平台之上，且方案已经在生产环境中得到应用部署，在 OCP 2025 峰会上，微软证实了该方案已在生产中部署，支持洲际规模 (continental-scale) 的 GPU AI 集群，为未来吉瓦级（GW）AI数据中心服务。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7EHiaibJiaglDNXicfFsvnGSVpO3WdbC6XzHQ6B9epOsDZD4GumosbLL6SqH9yDB4o9P0jBHIJsicicR1g/640?wx_fmt=png&from=appmsg)

图6：Rich SRv6 uSID 开放生态图

另外，在2024/2025年云栖大会上，为解决SR-MPLS无法满足AI和游戏所需的“可预测网络”（低延迟/抖动）问题，阿里巴巴转向了SRv6-only架构。在下一代高性能网络HPN 8.0中核心技术栈之一SRv6 uSID on SONiC，另外，作为SONiC社区SRv6 uSID的主要贡献者，阿里正通过“PhoenixWing ”计划将此技术开源回馈社区。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7EHiaibJiaglDNXicfFsvnGSVpHDLZNgSS2dZjuvXTJ27TKRYl0JeWFIgtT6PDBJC1FMUcfuhjgHAwDA/640?wx_fmt=png&from=appmsg)

图7：阿里云 HPN 宏观架构 (SRv6 构建新型智算网络) 

3.2 战略分歧：SRv6的替代路线 (Meta & AWS)

SRv6并非唯一的解决方案。Meta和AWS这两大巨头，选择了截然不同的、非SRv6的私有路径。

为解决 RoCEv2 在 AI 大象流下的 ECMP 失效及 PFC 导致的线头阻塞 (HOLB) 难题，Meta (Facebook) 选择了“重新发明 Fabric”——DSF+NSF的组合方案：在 OCP 2024 峰会上Meta 详细介绍了DSF (Disaggregated Scheduled Fabric) 架构：一种类 InfiniBand 的设计已应用部署在18,000 GPU 的集群的生产环境中，通过虚拟输出队列 (VOQ)、报文喷洒 (packet spraying) 和中心化调度器实现严格的信用调度；

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7EHiaibJiaglDNXicfFsvnGSVp8rtVgRGWUJkEWMoca1C23QD42XbD343obSqaY5QtOic6eKYfrXcQTfA/640?wx_fmt=png&from=appmsg)

图8：Meta DSF L1 AI Zone 架构 (OCP 2024) 

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7EHiaibJiaglDNXicfFsvnGSVpMRTuDK5CgIwsD3RP09l5dYEuVO8xia0ibx8LMAbl7aGZFBGY2vozaLuQ/640?wx_fmt=png&from=appmsg)

图9：Meta DSF L2 双层扩展架构 (18k GPU) 

而在 OCP 2025 峰会上Meta 揭示了其面向未来吉瓦级 (Gigawatt-scale) "Prometheus" AI 集群设计的一套全新的 NSF (Non-Scheduled Fabric) 架构：与 DSF 的“调度型”相反，NSF 是一种基于浅缓存 (shallow-buffer) 和自适应路由 (adaptive routing)的以太网 Fabric。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7EHiaibJiaglDNXicfFsvnGSVpt4czzCLLBk5kjBVvRyTNoGzHp239KEXjESxv0HhI5O6nX2R7J6g2CQ/640?wx_fmt=png&from=appmsg)

图10：Meta NSF (Non-Scheduled Fabric) 架构 (OCP 2025) 

同样面临 TCP/ECMP 的 HOLB 和长尾延迟 (tail latency) 问题，AWS (Amazon)的解决方案是私有传输协议—— SRD (Scalable Reliable Datagram) ，SRD 完全在 Nitro DPU 硬件上实现，对上层应用（TCP/UDP）透明，但在 DPU 层面实现了 智能多路径传输 (Multi-pathing)、高级拥塞控制 和 快速重传，ENA Express (即 SRD 的商业名称)  通过在多条网络路径上“喷洒”数据包，从根本上规避了 ECMP 的热点和 HOLB 问题，提供了极低的尾延迟 (tail latency)。

3.3 终极选型：全球顶级玩家AI Fabric架构对比

**组织**

**AI/SLA 核心挑战**

**Fabric 核心哲学**

**关键协议/技术** 

**控制平面**

**生态战略**

**中国移动**

WAN 开销 & 算网切片

可编程 IP (骨干网 TE)

**SRv6 G-SID (REPLACE-C-SID)**

L4 自治网络 (AN) / AI Agent

IETF 标准主导 (G-SID, SliceID)

**天翼云**

"东数西算" (AI 算力迁移)

算网一体 (统一 Overlay)

**SRv6 C-SID (RFC 9556) + SONiC**

“息壤”算力调度平台

IETF 标准践行 (C-SID)

**微软 (Microsoft)**

BGP+ECMP 失效

可编程 IP (主机控制)

**SRv6 uSID (NEXT-C-SID)** 

主机源路由 (NIC/DPU)

开源驱动 (SONiC, FRR)

**阿里巴巴 (Alibaba)**

需"可预测网络" (AI/游戏)

可编程 IP (SDN 控制)

**SRv6 uSID / HPN 8.0** 

SDN 集中控制 (SR Policy)

开源贡献 (SONiC, Phoenix)

**Meta (Facebook)**

ECMP/PFC 失效 (HOLB)

私有 Fabric (调度/自适应)

**DSF + NSF  (非 SRv6)**

中心化调度器 / 自适应路由

开放硬件 (OCP) + 私有软件

**AWS (Amazon)**

TCP/ECP 失效 (长尾延迟)

私有传输层 (硬件卸载)

**SRD (ENA Express) (非 SRv6)**

Nitro DPU (硬件多路径)

垂直整合 (私有生态)

  

04

SRv6，通往“AI+”与吉瓦级（GW）算力网的协议基石

如前序文章所描述，\[[超节点](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483935&idx=1&sn=2da40d0e77626d9132b6a8d0bd4a4fab&scene=21#wechat_redirect)\]、\[[UALink](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483845&idx=1&sn=1ca22137928bd5c401aca02c8f09ccdc&scene=21#wechat_redirect)\]、\[[博通SUE](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483859&idx=1&sn=805fb3ea86be7d9cf02999644f95055f&scene=21#wechat_redirect)\]、\[[ESUN](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483992&idx=1&sn=b647415608178d93bd4c0e409a627348&scene=21#wechat_redirect)\]、\[[字节EthLink](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483872&idx=1&sn=d26436f2f713535cbbaaa1bb3cf98ddf&scene=21#wechat_redirect)\]、UB等负责Scale-up生态的蓬勃发展，而SRv6负责超节点集群间、万卡/十万卡/百万卡集群间、跨域集群间的毫秒级“智能路由”，实现所有“算力孤岛”的Scale-Accross的通用语言。

“AI+行动”的本质是将“算力”从物理资源（如“东数西算”）转变为可智能调度的“生产力”。SRv6的“网络可编程性”正是实现这一升级（将“重大科技基础设施”升级为“智能化基础设施”）的关键协议API，让上层应用如AI调度器（如Kubernetes）得以消费（Consume）全网的实时遥测数据（Telemetry）以及反向编程（Program）网络路径形成“应用与网络的闭环”，SRv6的源路由、可编程能力等优势是组件确定性、智能无损网络的关键，也是支撑“AI+行动”、赋能“新质生产力” 的“智能高速公路网”。

往

期

回

顾

  

[媲美英伟达下一代GPU Scale-up：字节版NVLink重塑MegaScale万卡集群网络？](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483830&idx=1&sn=9854cc0dea136df12e7fe9a8a319e621&scene=21#wechat_redirect)  
[博通一统以太网江湖阳谋：SUE一超多强（字节Ethlink、NVLink与UALink）？](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483859&idx=1&sn=805fb3ea86be7d9cf02999644f95055f&scene=21#wechat_redirect)  
[字节跳动MegaScale万卡集群复盘与推演](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483697&idx=1&sn=71a3612b974677097ef812a9e1be1e70&scene=21#wechat_redirect)