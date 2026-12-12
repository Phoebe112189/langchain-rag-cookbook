
2025 MSST大会：NFS四十年回顾与AI存储技术的复兴
==============================


2025年的Massive Storage Systems and Technology大会（简称MSST）如期在Santa Clara University工程学院的传统场地举行。本届会议的焦点集中在NFS以及分布式/网络文件存储技术上。这主要是因为2025年恰逢NFS诞生40周年，该技术最初由SUN公司于1985年首次发布。

本次会议吸引了多家公司参与，按字母顺序包括 Backblaze、DDN、Hammerspace、JRLabs、LANL、Leil Storage、META、Micron、MinIO、PeakAIO、Pure Storage、Samsung、Seagate、Versity、Xinnor和Zilliz。所有分享内容都深入技术核心，严格避免了商业宣传。

我们有幸听取了多位推动NFS诞生与发展的关键人物的演讲，会议的氛围充满了技术同仁间的交流与合作，充分体现了MSST的独特魅力。

Tom Lyon，SUN的第八号员工及NFS核心早期成员，分享了NFS的起源故事，阐述了SUN在20世纪80年代初期，面对不同机器资源和操作系统环境的挑战时，推出文件共享服务的最初设想。这项服务原生集成于操作系统中（甚至非Unix系统），由此开启了NFS的辉煌历程。

Brian Pawlowski（昵称BeePee），NFSv3协议的共同架构师，曾任职于SUN、NetApp、Pure Storage、DriveScale、Quantum以及现任的Hammerspace，他详细介绍了NFS的成熟阶段，并分享了多项关键功能和多年来的技术演进。

Trond Myklebust，Linux NFS客户端的维护者及Hammerspace首席技术官，Garth Gibson，Panasas联合创始人、Carnegie Mellon大学计算机科学教授、RAID的共同发明者，现任Vdura首席技术官及AI负责人，以及David Hitz，NetApp联合创始人及Auspex早期员工，也出席了会议，共同探讨NFS的过去与未来。

Tom Lyon着重回顾了NFS的诞生背景，介绍了SUN为何在资源受限的环境下推动这一开放标准，以及早期的成功与挑战。BeePee则深入讲解了NFSv3和NFSv4（包括其子版本）的技术细节，其中pNFS是重要亮点。

pNFS于2010年随NFSv4.1推出，至今已有15年历史，其核心理念是分离元数据和数据流量，支持在专用系统上运行独立服务。这一开放标准的设计极大地促进了用户社区和供应商的广泛采纳。然而，自2010年以来，真正实现并推广pNFS的厂商并不多。Panasas（现为Vdura）是最早的实践者之一，Garth Gibson此次重返Vdura担任首席技术官也备受关注。

此外，Tonian Systems（2013年被David Flynn收购并整合为Primary Data，后转型为Hammerspace）以及Red Hat（2015年收购CohortFS）也曾积极推动pNFS的发展。直到近期，受AI需求的强劲推动，pNFS才迎来了新的发展热潮。

目前，Hammerspace、NetApp、PeakAIO、Pure Storage（通过FlashBlade//EXA）以及Dell（Project Lightning）等厂商均提供了pNFS相关解决方案和参考架构。未来，基于NFS的文件服务器厂商可能会进一步丰富pNFS的元数据实现和设计。

专有并行文件存储与AI需求

此外，专有、商业及开源的并行文件存储领域依然保持活跃，受到HPC和AI需求的双重推动。AI对高吞吐量I/O的大量需求，使得并行文件存储正迎来最佳发展时期。

会议亮点与技术分享

会议的另一核心部分为与会者提供了了解新兴公司、深入探讨技术和设计的机会。

Xinnor分享了关于NFS优化的深入内容，介绍了他们在存储软件栈上的最新工作，包括xiRAID层、XFS文件系统、NFSoRDMA技术，以及LOCALIO NFS属性、nConnect和多路径等方案的测试与优化成果。


Hammerspace重点讲解了FlexFiles布局，并作为LOCALIO功能的积极倡导者，详细介绍了其实现方式。


Leil Storage向部分观众介绍了SaunaFS的起源及其围绕该技术创新的二级存储解决方案。


PeakAIO展示了其开源pNFS模型，其中包含了高可用性（HA）扩展、数据条带化及其他高级功能。


Pure Storage分享了FpNFS Flexfile布局及其条带化实现方式，并介绍了相关的实践经验。


Micron介绍了FAMFS（File-Aware Memory File System），该技术此前在SC24大会上已有所介绍，可与pNFS结合，提供独特价值。

Gary Grider（LANL）详细讲解了GUFI（Grand Unified File Index，统一文件索引），强调了其在大规模存储系统中的重要性，指出传统文件列举工具已无法满足超大规模配置的需求。

对象存储与AI需求

对象存储也是本次会议的重要议题，多个会话专门对此进行了探讨。

DDN和MinIO分别通过Infinia和AIStor解决方案，共同强调了S3协议在支持AI工作负载高性能需求中的关键作用。Versity详细介绍了S3兼容性及其网关模型如何作为Versity ScoutFS的前端，支持大规模数据归档场景。Spectra Logic则分享了LTO-10磁带技术及远程访问磁带库的解决方案。

Solidigm的会话聚焦于闪存技术，介绍了Cloud Storage Acceleration Layer（CSAL，云存储加速层）。Samsung分享了MLPerf基准测试以及Kdevops自动化工具和VectorDB的最新进展。Backblaze推广了其定期发布的存储可靠性研究，提供了基于真实经验的宝贵数据。

Seagate的演讲围绕HAMR技术，分享了其技术路线图，并确认了超大规模云服务商采购的核心标准是TCO和$/TB（每TB成本）。Seagate和WDC凭借优异的财务表现，在这一领域表现突出。


META介绍了其基于QLC的闪存存储策略，着重强调了对OCP标准的支持，并解释了为何偏好E.2规格和大容量SSD。

\----------

参考资料：Nicolas, P. (2025, September 26). Recap of MSST Conference 2025. StorageNewsletter. Retrieved from https://www.storagenewsletter.com/2025/09/26/recap-of-msst-conference-2025/


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）
