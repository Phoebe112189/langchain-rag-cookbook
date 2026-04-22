---
eid: 0f3b038a1d8a62e3f9b738ae010680cf403cc036
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
TACC Horizon超级计算机存储架构解析


德克萨斯高级计算中心（TACC）的“地平线”（Horizon）超级计算机，作为美国国家科学基金会（NSF）领导级计算设施（LCCF）的核心投资，旨在为全美研究人员提供Exascale级的计算和AI能力。面对该系统比前代模拟性能提升十倍、AI处理能力（FP4精度下峰值可达80 Exaflops）增强百倍所带来的海量数据挑战，TACC彻底放弃了传统的多层磁盘和并行文件系统（如其前身Frontera曾使用的Lustre架构），构建了一套革命性的存储基础设施。


该方案由VAST Data（高性能全闪存AI OS）、Versity（智能数据管理软件）、Spectra Logic（Exascale级磁带库）和 Dell Technologies（核心服务器与高速缓存）联合打造。它确立了高效、开放的闪存到磁带（Flash-to-Tape）两级存储新范式，不仅满足了性能需求，也成为全球科研机构处理未来Exascale数据增长的行业新典范。Horizon已于2025年11月开始安装，预计2026年1月启动早期科学（Early Science）项目，并于2026年6月全面投入生产。

Horizon的技术背景与存储挑战

1.跨越式性能与部署环境

Horizon基于NVIDIA Grace Blackwell平台，配备百万级CPU核心和4000个GPU，并通过NVIDIA Quantum-2 InfiniBand互连。其主要技术指标包括：

*   模拟性能：300 Petaflops，比前代Frontera提升10倍。

*   AI性能：在bf16/fp16精度下达20 Exaflops，FP4精度下达80 Exaflops，实现了AI能力100倍的飞跃。


*   物理基础：系统部署在为高密度AI应用设计、使用低成本可再生能源的Sabey数据中心。


2.存储架构的范式转变

Horizon的巨大计算产出将带来海量、AI驱动的数据集，对存储提出两大核心要求：

1.  面向AI的极高随机I/O：AI/ML工作负载对随机读取操作的要求极为苛刻，传统并行文件系统（如TACC先前在Frontera上使用的DDN EXAScaler Lustre）的复杂性及其处理大规模元数据时的局限性已无法承受。

2.  EB级的长期归档与成本效益：需要一个可扩展且经济的长期存储系统，以超过1EB的容量安全保留科学发现。


TACC因此决定抛弃传统多层磁盘存储的“遗留包袱”，转而寻求一种兼顾极致性能、成本效益和运维简易性的现代化解决方案。


高性能前端：全闪存

VAST Data AI Operating System（AI OS）被选为Horizon系统的高速活跃数据层，这是VAST与TACC继Stampede3和Vista项目后的又一次战略合作。

1.统一的全闪存层与卓越I/O

VAST方案实现了将传统的临时存储（/scratch）和近线存储（/nearline）整合为单一、统一、更快的全闪存存储层。

*   容量与带宽：Horizon配置了400PB的本地全闪存存储，提供超过10TB/秒的读/写带宽，并具备多租户与服务质量（QoS）保障，确保关键任务的响应速度。

*   成本与效率：采用低成本的QLC闪存、革命性的数据缩减技术，并实现平均2:1的数据缩减率，使全闪存的单位成本与传统磁盘存储相匹敌，解决了性能与成本的矛盾。

*   HPC与AI并行支持：VAST AI OS支持研究人员将AI/ML训练和推理与传统模拟工作负载并排运行，无需重新架构数据路径，极大提升了工作流程效率。


2.DASE架构：高弹性与高效运维

VAST的核心技术是分离式共享一切（DASE）架构，它通过元数据和数据的并行分布，带来显著的运维优势和更高的系统利用率。

*   非中断性运维：DASE允许在系统运行时进行非中断性的软件升级和自动化数据耐久性维护，显著增加了CPU和GPU的利用率，最大程度减少了停机维护窗口。

*   高效元数据管理：VAST Catalog是管理数十亿文件和数据集的关键工具。TACC高级系统管理员Nic Lewis指出，VAST Catalog将文件清理（purge）效率大幅提升：“我最近一次清理了8.75亿个文件，在Lustre系统上进行这种大规模元数据爬取将耗费巨大。”此次任务仅用4小时完成，避免了传统文件系统可能需要的数周时间。


Exascale归档：两级架构

TACC部署了名为Ranch的归档系统，旨在实现科研数据的长期安全保留，设计容量超过1EB。Ranch采用了高效的两级闪存到磁带架构，取消了中间层磁盘，平衡了性能与长期存储成本。


1.Ranch系统架构与关键组件

Ranch归档系统由Versity ScoutAM软件驱动，运行在Dell Technologies提供的核心服务器和缓存硬件上，并以Spectra Logic的磁带库为容量支柱。

*   管理中枢：Versity ScoutAM软件运行在 13台Dell PowerEdge R760服务器上。

*   高速缓存层（Dell硬件）：Ranch在磁带前端设置了扩展缓存，包括：


*   4 PB闪存层：由 5个Dell ME5存储阵列组成。


*   16 PB扩展缓存：由Dell ECS对象存储提供。


*   数据迁移协议：数据从VAST Data平台流入Ranch归档系统，主要通过研究人员发起的 GridFTP协议进行传输。GridFTP通过第三方传输和并行流（Mode E）等技术，成为科学界进行海量数据远距离、高效率传输的事实标准。


2.Versity ScoutAM：智能管理与开放性保障


Versity ScoutAM作为智能数据管理软件，负责数据在闪存缓存和磁带归档之间的自动迁移，其核心价值在于开放性和可读性。

*   供应商中立与开放性：TACC存储经理Junseong Heo高度赞扬了Versity的开放性：“TACC一直非常推崇开源软件。Versity的软件是透明且简单的...不像其他供应商会将其锁定在特定的文件系统或格式中，Versity平台没有锁定，这给了我们更大的灵活性。”

*   长期可读性与灾难恢复：ScoutAM将数据以 TAR等开放格式 连同所有恢复所需的元数据一并归档，确保即使几十年后，TACC仍能使用标准工具独立恢复数据，避免对专有软件的依赖。此外，系统还提供了“非常优雅和简单”的内置灾难恢复架构，支持多磁带副本和元数据异步复制。


EB级磁带的容量与耐久性支柱

Spectra Logic为Ranch系统提供了物理容量层：大规模、高密度的企业级磁带库，确保数据长期、安全、经济地保存。

*   TFinity Plus配置：Ranch采用了 两台15框架的Spectra TFinity Plus磁带库，该系列产品具备高密度和在关键任务环境中的可靠性。


*   系统初步配置20个LTO-9驱动器，并计划未来升级以增加16个LTO-10驱动器。


*   磁带库内部的TeraPorter（自动机械臂）实现了对归档数据的快速、无缝存取。


*   成本与安全性：磁带在EB级存储中提供了最高的容量价格比和最高的存储密度，是实现长期、低成本和高安全性存储的理想选择。TACC的高级系统管理员David Cooper表示：“我们当然会向其他大学推荐Spectra，事实上，大多数高等教育研究机构似乎都在使用Spectra的解决方案。”

*   可维护性：Spectra Logic通过TFinity Plus模型、LumOS管理软件和辅助自我维护（ASM）工具包，确保了系统的可维护性和最低的停机时间。


结论

TACC Horizon的存储生态系统成功地实现了HPC、AI工作负载与Exascale级数据归档的创新融合。

这一由多家供应商（VAST Data、Dell、Versity、Spectra Logic）合作构建的架构，其核心价值在于：

1.  解放性能：VAST的DASE/全闪存技术解决了传统并行文件系统的复杂性和I/O瓶颈，支持AI/ML与HPC工作负载在统一平台上高效运行。

2.  运维极简：如TACC所述，该系统的“强大之处在于其简洁性”，通过VAST DASE和Versity ScoutAM的结合，实现了非中断性运维，并消除了传统多层架构的“遗留包袱”。

3.  开放与长久：Versity ScoutAM保障了供应商中立和数据开放性，确保了科学数据能够以开放格式保存和访问几十年。


正如Versity副总裁Meghan McClelland所言，该架构是“未来十年科学存储的蓝图”。它为全球学术和研究机构处理未来的Exascale数据，提供了一个新的行业标准和实践。

\----------

参考资料：Faith Singer.NSF LCCF Horizon Supercomputer To Power Breakthroughs for the Nation’s Leading Scientists\[J/OL\].TACC, 2025-11-17.https://tacc.utexas.edu/news/latest-news/2025/11/17/nsf-lccf-horizon-supercomputer-to-power-breakthroughs-for-the-nations-leading-scientists/


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）
