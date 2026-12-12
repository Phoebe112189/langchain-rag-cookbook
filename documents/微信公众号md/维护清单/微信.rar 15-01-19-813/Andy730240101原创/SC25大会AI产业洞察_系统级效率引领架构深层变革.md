
SC25大会AI产业洞察：系统级效率引领架构深层变革
==========================


SC25大会显示AI基础设施已从早期的“高速扩张”阶段，步入“规模化部署”与“精细化运营”的关键发展阶段。如果说去年的主题是片面的算力堆叠，今年SC25的核心则聚焦于系统级效率。

三大显著的范式转变：

1.  算力与存储的边界消融：为充分支持Blackwell等超级GPU的能效发挥，存储系统不再局限于数据存储，而是通过KV Cache卸载、CXL内存池化等技术，直接深度介入计算流水线中。

2.  主权AI（Sovereign AI）的实践落地：趋势已从概念提出转向具体的国家级/区域级基础设施建设，厂商纷纷推出符合GDPR和本地合规要求的全栈解决方案。

3.  Agentic AI引领架构变革：基础设施的重心已由单纯的“训练”吞吐量，转向支持复杂、长上下文推理和自主代理工作流的“推理”效率。


SC25 关键趋势与行业洞察

1.存储架构范式转移：从“存数据”到“喂数据”

要点：存储的唯一目标是防止GPU空转，通过硬件创新使能GPU直通。

传统的存储层级正面临挑战，新的存储架构仅有一个核心目标：防止GPU空转。

*   极致性能与GPU直通：厂商正通过绕过CPU直接向GPU输送数据来消除瓶颈。Micron展示了单服务器2.3亿IOPS的突破性性能，VDURA与Phison亦刷新了5.1 PB/s的数据传输记录。WEKA和DDN等厂商皆致力于通过GPUDirect Storage和RDMA技术实现存储与GPU内存的零拷贝传输。

*   PCIe Gen6 蓄势待发：Micron和Phison率先展示了PCIe Gen6 SSD，带宽翻倍旨在提升读写效率，更关键在于匹配下一代GPU互连架构（如NVIDIA NVLink）的带宽要求，确保存储带宽不成为系统短板。


2.推理优化的新战场：KV Cache卸载与内存墙突破

要点：长上下文LLM的内存墙限制驱动基础设施将KV Cache从HBM卸载至更经济的内存和存储层。

随着LLM上下文窗口的扩展（128k+），推理阶段的显存瓶颈比算力瓶颈更为严峻。

*   KV Cache硬件卸载：这是SC25上涌现的最具技术创新性的趋势之一。Dell、Pliops、WEKA均发布了将KV Cache从HBM显存卸载到系统内存或高速NVMe SSD的技术。例如，WEKA的Augmented Memory Grid技术将GPU有效内存容量扩展了1000倍，Dell基于NVIDIA合作通过NIXL库实现KV Cache的重用和共享。此举显著降低了长文本推理的成本。

*   CXL 4.0 与内存池化：CXL联盟正式发布了4.0规范，带宽翻倍至128GT/s。XConn和MemVerge展示了机架级CXL内存池解决方案，促成了跨CPU和GPU的动态内存共享。这意味着AI推理可以借用巨大的外部内存池，打破了单卡HBM容量的物理限制。


3.“主权AI”与“AI工厂”的标准化交付

要点：AI基础设施成为国家战略资源，催生了对一站式的、符合本地合规要求的AI系统交付的需求。

AI基础设施建设正在从超大规模云服务商延伸至国家实验室、电信运营商和大型企业。

*   交钥匙（Turnkey）解决方案：DDN、Dell、HPE均推出了基于NVIDIA架构的“AI工厂”框架。特别是DDN的Sovereign AI解决方案和Dell的AI Factory，核心在于在本地部署（On-Prem）环境中提供云一样的体验，并确保满足数据驻留和安全合规要求。

*   全球部署加速期：从印度的Yotta到日本的RIKEN，再到欧洲的Jülich，SC25上公布了全球超过80个新的科学AI系统。这表明各国政府正在将AI算力视为如同电力和水资源般的国家战略资源进行储备。


4.Agentic AI驱动数据管理革新

要点：数据平台需原生支持RAG加速能力和向量检索能力，以支持多步自主智能体的工作流。

AI应用正在从简单的Chatbot演进为能够自主执行多步任务的智能体（Agents），这对数据平台带来了新的能力要求。

*   非结构化数据的语义化：Cloudian和Hitachi Vantara推出的平台侧重于将企业文档直接转化为AI可识别的洞察（Insights）。

*   向量数据库的底层融合：VAST Data与Microsoft的合作，以及Pliops与Zilliz的合作，表明向量检索功能正在被直接集成进存储底层。基础设施必须具备原生的RAG加速能力，支持实时数据流和复杂的语义搜索。


5.液体冷却：从“可选项”变为“必选项”

要点：高密度算力机柜使得热管理成为AI基础设施的核心挑战，能效即竞争力。

随着NVIDIA GB200 NVL72等高密度机柜的出现，单机柜功率突破100千瓦（kW），风冷已触及物理上限。

*   全液冷生态成熟：Supermicro、ASUS、Liteon、HPE全面展示了液冷解决方案，涵盖了冷板式（Cold Plate）和浸没式（Immersion）。Solidigm亦展示了浸没式冷却的企业级SSD。

*   能效即竞争力：SC25上的Green500排名受到高度关注，NVIDIA GH200占据了能效榜单前列。企业不再仅关注Petaflops（算力），更关注Performance/Watt（每瓦性能）。未来的数据中心设计将完全围绕热管理展开。


6.量子计算与HPC的务实融合

要点：量子计算通过混合架构，以加速器的角色融入主流HPC工作流。

量子计算不再是独立的“科学实验”，而是以加速器的角色开始融入HPC工作流。

*   混合计算架构：NVIDIA与Quantinuum的合作展示了通过CUDA-Q平台，使能经典超级计算机（如基于Grace Blackwell的系统）与量子处理器协同工作。这种“混合量子-经典”模式是短期内实现量子优势的最可行的路径，特别是在药物发现和材料科学领域。

*   未来的竞争力取决于能否部署支持长上下文推理（KV Cache卸载）、高并发数据吞吐（PCIe Gen6/CXL）以及可持续运营（液冷）的现代化AI基础设施。传统的NAS和SAN架构若无法契合AI的I/O模式，将在Agentic AI时代面临被迭代的风险。


目录

1\. SNIA

\- SNIA与合作伙伴展示AI和HPC开放标准

2\. IO500

\- IO500列表结果值得关注

3\. ASUS

\- ASUS展示NVIDIA GB300 NVL72系统

4\. Cloudian

\- Cloudian推出Enterprise AI Data Platform，将公司文档转为即时AI洞见

5\. CXL Consortium

\- CXL联盟发布Compute Express Link 4.0规范，提高速度和带宽

6\. DDN

\- DDN发布HPC和AI基础设施进展，聚焦数据智能解决瓶颈

\- DDN推出AI FASTTRACK加速企业AI应用

\- DDN推出DDN CORE统一数据引擎支持AI工厂时代

\- DDN推出基于Nvidia AI Data Platform的AI主权解决方案

7\. Dell Technologies

\- Dell更新现代AI和HPC系统解决方案

\- Dell Technologies推进与Nvidia的企业AI创新

\- 加速企业AI与Dell AI Factory

\- Dell Technologies为TACC新超级计算机Horizon提供动力

8\. d-Matrix

\- d-Matrix与Andes合作开发高性能高效AI推理加速器

9\. Graid Technology

\- Graid Technology完成Intel VROC许可协议

10\. Hammerspace

 - Hammerspace发布Data Platform软件v5.2，提升性能、安全和生态集成

11\. Hitachi Vantara

 - Hitachi Vantara发布Hitachi iQ Studio简化并加速Agentic AI开发

12\. HPE

 - 下一代HPE Cray超级计算产品组合引入计算密度提升AI生产力

 - HPE下一代超级计算蓝图内部

13\. Iceotope Technologies

 - AI数据中心冷却成为焦点

14\. IBM

 - IBM存储关键要点及Storage Scale System 6000容量提升至47PB/机架

15\. Liteon

 - Liteon展示NVIDIA下一代AI工厂和HPC集成解决方案

16\. Micron

 - Micron实现单服务器2.3亿IOPS性能突破

17\. MSI

 - MSI通过下一代服务器解决方案加速AI和数据中心创新

18\. NVIDIA

 - NVIDIA Apollo模型、新RIKEN超级计算机和CPO采用

 - NVIDIA加速全球超过80个新科学系统AI

 - NVIDIA在Green500中保持可持续超级计算领先

19\. Phison

 - Phison加速AI工作负载扩展基础设施组合

20\. Pliops

 - Pliops与DapuStor合作推进AI和数据加速

 - Pliops加速GenAI数据访问并宣布与Zilliz合作

21\. Quantum

 - Quantum扩展ActiveScale，支持更快Glacier级数据访问的范围恢复

22\. Quantinuum

 - Quantinuum推进量子与HPC集成

23\. Qumulo

 - Qumulo宣布转为AI工厂设计的Global Data Supply Chain

24\. Silicon Motion

 - 发布SM8388高效PCIe Gen5 8通道企业SSD控制器

25\. Solidigm

 - 存储效率驱动AI规模速度

 - AI基础设施升级提升GPU性能

 - 推进eSSD液冷领导力

26\. Spectra Logic

 - Spectra Logic被TACC选中为Horizon超级计算机提供EB级数据档案动力

27\. Supermicro

 - Supermicro展示HPC集群和AI基础设施未来

28\. XConn Technologies & MemVerge

 - XConn Technologies和MemVerge交付可扩展CXL内存解决方案，用于AI推理工作负载中卸载KV Cache和P/D分离

29\. ThinkParQ

 - ThinkParQ推出BeeGFS 8.2，支持完整IPv6、增强ACL性能和后台数据再平衡

30\. VAST Data

 - Agentic AI驱动VAST Data与Microsoft合作

31\. VDURA

 - VDURA和Phison打破AI数据传输记录

 - VDURA发布数据平台v12，特征弹性元数据引擎、快照支持和SMR HDD优化

32\. WEKA

 - WEKA通过NeuralMesh上的Augmented Memory Grid打破AI内存障碍

 - WEKA发布下一代WEKApod设备，重新定义AI存储经济

33\. Western Digital

 - Western Digital展示AI存储下一代创新


SNIA

SNIA与合作伙伴展示AI和HPC开放标准


SNIA在SC25的开放标准展馆展示AI和HPC开放标准，与合作伙伴DMTF、OpenFabrics Alliance (OFA)、Universal Chiplet Interconnect Express (UCIe)、Ultra Accelerator Link (UALink)、NVM Express和Ultra Ethernet Consortium (UEC)合作。演示包括SNIA Swordfish可扩展存储管理和24G+ SAS技术；AI和HPC解决方案，用于持久性和CXL内存编程以及内存到内存数据移动；基于时间和性能的总拥有成本（TCO）模型；以及新的E2 SSD外形标准。特色社区包括SNIA存储管理、计算、内存和存储，以及SCSI贸易协会（STA）。SNIA团队讨论StorageAI项目，解决AI工作负载挑战，如数据管道低效、GPU闲置、内存分层、数据移动和系统延迟。

https://www.storagenewsletter.com/2025/11/21/sc25-snia-and-partners-showcase-open-standards-for-ai-and-hpc/

https://www.snia.org/news\_events/newsroom/and-partners-showcase-open-standards-ai-and-hpc-sc25

IO500

IO500列表结果值得关注

IO500列表于2025年11月在SC会议上更新，涵盖研究、10节点研究、生产、10节点生产和完整类别。DAOS主导多个列表，出现在LRZ（Lenovo系统）、HPE、Core42等新条目中；DDN ExaScaler在10节点生产类别中突出，包括SoftBank Corp、University of Florida等。关键新条目包括LRZ在研究类别排名第6、生产类别第2；IBM在生产类别第14。趋势：DAOS领先，其次DDN ExaScaler；Hammerspace（pNFS）在10节点生产类别首次亮相排名第18。

https://www.storagenewsletter.com/2025/11/25/sc25-the-io500-lists-show-interesting-results-as-usual/

ASUS

ASUS展示NVIDIA GB300 NVL72系统


ASUS在SC25展示基于NVIDIA Blackwell和Blackwell Ultra架构的AI基础设施产品，包括XA GB721-E2 AI POD（配备72个Blackwell Ultra GPU、36个Grace CPU，全液冷设计，集成交换托盘，提供10-petaflops计算能力，支持NVMe驱动器用于可扩展AI工作负载）；ESC NM2N721-E1（基于NVIDIA GB200 NVL72，集成存储和计算用于国家规模AI平台）；ESC8000A-E13X 4U服务器（配备2个AMD EPYC 9005处理器、8个NVIDIA RTX PRO 6000 Blackwell GPU、NVIDIA ConnectX-8 SuperNIC支持400G InfiniBand/Ethernet，以及最多8个NVMe驱动器）。与其他系统如XA NB3I-E12（NVIDIA HGX B300）和ESC NB8-E11（NVIDIA HGX B200）聚焦气冷AI训练。与Vertiv合作提供GB300 NVL72平台的电源和冷却，包括800 VDC架构。

https://www.storagenewsletter.com/2025/11/20/sc25-asus-showcases-nvidia-gb300-nvl72-systems/

https://www.hpcwire.com/off-the-wire/asus-showcases-nvidia-gb300-nvl72-at-sc25/

Cloudian

Cloudian推出Enterprise AI Data Platform，将公司文档转为即时AI洞见


Cloudian Inc.宣布HyperScale AI Data Platform正式发布，基于Nvidia AI Data Platform参考设计。该本地解决方案集成计算、存储和软件，将非结构化数据（如文档、PDF、图像、电子表格）处理为AI洞见，通过聊天机器人接口访问。使用S3原生对象存储和RDMA for S3，提供比基于CPU的文件存储快8倍的向量数据库操作。入门配置包括Nvidia RTX PRO服务器（最多8个Nvidia RTX PRO 6000 Blackwell GPU、双Intel Xeon 6900 CPU、Nvidia BlueField-3 DPU、Nvidia Spectrum-X Ethernet SuperNIC、Nvidia AI Enterprise软件，以及Cloudian HyperStore NVMe存储）。支持从TB到EB的无中断扩展，适用于本地、混合或分布式环境。包括Nvidia AI Blueprints用于企业文档AI，适用于医疗（HIPAA患者记录）和金融（监管文件）。未来扩展包括视频分析蓝图。全球通过认证渠道伙伴网络获取，提供HyperCare支持，包括远程管理和24/7协助，以及气隙配置选项。

https://www.storagenewsletter.com/2025/11/21/sc25-cloudian-launches-enterprise-ai-data-platform-that-turns-company-documents-into-instant-ai-insights/

CXL Consortium

CXL联盟发布Compute Express Link 4.0规范，提高速度和带宽


CXL联盟发布Compute Express Link (CXL) 4.0规范，将带宽从64GT/s加倍至128GT/s，无额外延迟，保留CXL 3.x的256B Flit格式，引入原生x2宽度以增加扇出，支持最多四个重定时器以扩展通道范围。添加捆绑端口功能，将设备端口在主机和CXL加速器（Type 1/2设备）之间组合以提高连接带宽，并增强内存RAS功能以改善可靠性、错误可见性和维护。与CXL 3.x、2.0、1.1和1.0完全向后兼容。在SC25演示CXL技术，包括11月18日12:15–1:15 pm PT的会议，讨论利用CXL内存池化和共享用于AI及HPC工作负载。12月4日8 am PT举办CXL 4.0功能网络研讨会。

https://www.storagenewsletter.com/2025/11/19/sc25-cxl-consortium-unveils-compute-express-link-4-0-specs-increasing-speed-and-bandwidth/

DDN

DDN发布HPC和AI基础设施进展，聚焦数据智能解决瓶颈

预计全球数据中心能耗到2030年翻倍至超过1000TWh。推出DDN CORE统一数据引擎，整合EXAScaler和Infinia，支持文件和对象访问、智能分层（NVMe、HDD、云），混合部署，提供15倍更快检查点、4倍更高摄取吞吐，部署超过100万个GPU，实现99% GPU利用率。验证包括Google Cloud、Oracle Cloud Infrastructure、CoreWeave等。推出AI400X3i设备（2U内140GB/s读、110GB/s写、400万IOPS，机架内7000万IOPS，节省40%能耗、冷却、空间）。AI FASTTRACK计划包括企业AI HyperPOD（Supermicro构建、Nvidia加速，几天部署、22倍更快RAG、18倍更快推理）；云程序如Google Managed Lustre、OCI上Infinia。支持AI工厂和主权平台，与Nvidia、Accenture、Deloitte合作FedRAMP、GDPR、NIST标准。部署案例包括印度Yotta Shakti Cloud（8000 B200 GPU，节省40%能耗）、Singtel和HUMAIM。架构包括多层并行、可扩展多租户、每租户加密、KV-Cache加速（降低30-50% LLM推理延迟）、GPU感知数据路径、AI自愈。支持Dell、HPE、Lenovo、Supermicro硬件，服务11000客户。客户案例（Nvidia、Guardant Health、CINECA、Google Cloud、Supermicro）、AI400X3i集成、RAG优化演示。客户收益包括2倍更快价值实现、40%更低能耗、12个月内回报、每10MW AI工厂节省600-800万美元能源，部署于CERN、NASA、Nvidia、xAI。

https://www.ddn.com/blog/ddn-at-sc25-fueling-the-future-of-hpc-and-ai/

DDN推出AI FASTTRACK加速企业AI应用

DDN在SC25推出AI FASTTRACK，针对65%组织面临AI复杂性障碍（阻碍ROI和扩展），统一计算、存储、数据实现3倍更快生产时间、2倍更高ROI。利用DDN CORE提供15倍更快检查点、70%更高吞吐、10倍更低能耗和空间。包括企业AI HyperPOD（Supermicro构建、Nvidia AI Data Platform加速，小时级部署、10倍吞吐提升、60%更低TCO、22倍更快RAG、18倍更快推理通过KV Cache和Token重用）；HPC转换（EXAScaler客户无需新硬件，3倍更快AI准备、90%以上GPU利用率、30天内2倍ROI）；DDN云程序通过cloud.ddn.com连接超大规模云和伙伴，包括Google Managed Lustre（6倍更快深度假检测训练、3倍扩展用于Sony Honda Mobility AFEELA模型）、OCI Marketplace上Infinia（近线性S3扩展）、Nvidia云伙伴如CoreWeave、Nebius、Scaleway。与Nvidia、Google Cloud、Oracle合作。性能强调集成效率，支持训练、推理、分析。

https://www.ddn.com/press-releases/ddn-launches-ai-fasttrack-at-sc25-making-enterprise-ai-deployment-faster-predictable-and-seamless/

https://www.storagenewsletter.com/2025/11/20/sc25-ddn-launches-ai-fasttrack-to-accelerate-enterprise-ai-adoption/

DDN推出DDN CORE统一数据引擎支持AI工厂时代

DDN在SC25推出DDN CORE，整合EXAScaler和Infinia，用于AI/HPC，提供15倍更快检查点、4倍更快模型加载、>99% GPU利用率、11倍更高性能/瓦特、40%更低功耗、自治操作通过DDN Insight遥测和自调优。硬件包括AI400X3系列（2U内140GB/s读、110GB/s写、400万IOPS）和AI2200（Infinia，双倍吞吐和Token/瓦特）。验证Nvidia AI Data Platform，包括GB200 NVL72、Spectrum-X、BlueField DPU。与Google Cloud Managed Lustre（70%更快训练吞吐、15倍更快检查点）、Oracle Cloud（低延迟推理通过Infinia高密度缓存）、CoreWeave、Nebius、Scaleway集成。部署包括印度Yotta Shakti Cloud（8000 Blackwell GPU，99%利用率、40%更低功耗）、CINECA和Helmholtz Munich（15倍更快检查点）、Guardant Health（70%更快数据处理、40%更低计算成本）、SK Telecom Petasus Cloud（实时推理和RAG）。DDN拥有全球IO500前10中7个，Gartner 2025关键能力中企业AI存储排名第一。

https://www.storagenewsletter.com/2025/11/19/sc25-ddn-launches-ddn-core-unified-data-engine-powering-ai-factory-era/

DDN推出基于Nvidia AI Data Platform的AI主权解决方案

DDN在SC25推出主权AI蓝图和Nvidia参考设计，用于政府、企业、研究机构大规模AI部署，符合Nvidia AI Data Platform和认证系统。特征包括数据边界内加密、>99% GPU利用率、40%更低能耗、可验证加密和访问控制、一致性能跨训练/推理/RAG、实时遥测和异常检测。使用AI400X3优化GB200/GB300 NVL72，实现15倍更快检查点、4倍更高摄取吞吐、亚毫秒延迟、多租户加密、不可变存储。部署包括印度Yotta Shakti Cloud（8000 B200 GPU，99%利用率、40%更低能耗、数据主权对齐）、Singtel（Agentic AI和大规模推理）。与Accenture、Deloitte、Wipro、HCL Tech、CoreWeave、Nebius、Scaleway、Lenovo、Supermicro合作。引述包括DDN CEO Alex Bouzari（AI未来由信任定义）、CTO Sven Oehme（拥有数据命运）、Nvidia VP Justin Boitano（AI存储基础）、Oracle VP Sachin Menon（高效AI工厂）、Yotta CEO Sunil Gupta（推进印度AI使命）、Singtel CTO Manoj Prasana Kumar（平衡性能、经济、安全、合规）。

https://www.storagenewsletter.com/2025/11/21/sc25-ddn-launches-sovereign-ai-solutions-based-on-nvidia-ai-data-platform-reference-design-trusted-tested-and-proven-for-sovereign-grade-ai/

Dell Technologies

Dell更新现代AI和HPC系统解决方案


Dell在SC25公布AI和HPC系统更新，针对标准机架GPU密度和数据交付率挑战，以维持大规模工作负载GPU利用率。包括PowerEdge XE8712（IR7000机架内36节点、144 Nvidia Blackwell B200 GPU，直液冷、模块化电源、集成网络，通过OpenManage、iDRAC、集成机架控制器和冷却分配单元实时遥测）；XE9785（气冷）和XE9785L（液冷）（双AMD EPYC处理器、8个AMD Instinct MI355X GPU、Pollara 400 AI NIC，内部MLPerf 5.1结果2.7倍更快训练、每GPU 288GB HBM3、更高内存带宽）。网络包括基于Broadcom Tomahawk 6的PowerSwitch Z9964系列（102.4 Tbps，支持131072 GPU的双层200 GbE结构，自适应路由减少开关、链路、功耗、冷却）。企业SONiC分发支持Nvidia Spectrum-X，SmartFabric Manager提供无损传输、拥塞管理、光学级遥测。存储包括PowerScale和ObjectScale与Nvidia NIXL库集成（KV Cache卸载，内部测试131000Token上下文1秒首Token、19倍更快vLLM）；PowerScale添加并行NFS Flex Files、独立许可于合格PowerEdge服务器（AMD全闪）；ObjectScale引入S3 Tables（Spark/Trino集成，2倍摄取率、4倍更快查询）和S3 Vector（亿级向量1秒查询）。机架级包括集成机架控制器（泄漏检测至数十微升）、PowerCool冷却单元（160 kW）、OpenManage管理25000设备。与Nvidia合作KV卸载。

https://www.hpcwire.com/2025/11/17/dells-sc25-updates-address-constraints-of-modern-ai-and-hpc-systems/

https://www.hpcwire.com/aiwire/2025/11/19/dells-sc25-updates-address-constraints-of-modern-ai-and-hpc-systems/

Dell Technologies推进与Nvidia的企业AI创新

Dell在SC25公布Dell AI Factory与Nvidia进展，加速从传统到Agentic AI部署，通过集成IT环境。包括ObjectScale和PowerScale存储与Nvidia Dynamo通过NIXL库集成，实现可扩展KV Cache存储、重用、共享（131KToken上下文1秒TTFT、19倍更快vLLM，降低成本、解决GPU内存限制）。服务器包括PowerEdge XE7740和XE7745（Nvidia RTX PRO 6000 Blackwell和Hopper GPU，用于多模态模型、Agentic AI、推理、训练）。自动化平台扩展自动化全栈AI部署。软件包括Tabnine AI代码助手和Cohere North代理平台。生态支持Nvidia RTX Blackwell和Ada GPU于Dell AI PC。基础设施包括PowerEdge XE8712（12月发布，IR7000机架144 Blackwell GPU，统一自动化通过iDRAC、OpenManage、集成机架控制器）；企业SONiC支持Nvidia Spectrum-X，SmartFabric Manager扩展更快设置；Red Hat OpenShift验证于额外PowerEdge系统（R760xa、XE9680与H100/H200 GPU）。专业服务提供AI用例试点。发布状态：AI蓝图技术预览；服务试点、XE7740/XE7745更新、ObjectScale/PowerScale与Dynamo、AI PC更新立即全球可售；XE8712 12月；SONiC和SmartFabric Manager支持2026上半年；OpenShift更新已发布。

https://www.storagenewsletter.com/2025/11/19/sc25-dell-technologies-advances-enterprise-ai-innovation-with-nvidia/

加速企业AI与Dell AI Factory

Dell在SC25公布Dell AI Factory超过20项进展，扩展自动化平台集成AI Factory，自动化验证AI解决方案安全框架。新蓝图支持Cohere安全可定制代理工作流和Tabnine AI代码助手提升开发者效率。与Nvidia合作增强Dell AI Factory，提供全栈集成环境。基础设施包括PowerEdge XE9785（气冷）和XE9785L（液冷）服务器（AMD Instinct MI355X加速器、AMD Pollara 400 AI NIC，用于AI训练/推理）；R770AP（Intel Xeon 6 P-core处理器，用于HPC/AI）；PowerSwitch Z9964开关（102.4 Tbps，支持Dell Enterprise SONiC）；PowerScale独立软件许可于合格硬件、并行NFS支持；ObjectScale AI优化搜索通过S3 Tables和S3 Vector。最新SmartFabric Manager集成AI Factory，自动化PowerScale存储部署、机架级集成OpenManage Enterprise、全栈Fabric可见性GPU加速基础设施。专业服务包括专家主导AI用例试点，使用真实客户数据于Dell基础设施，评估成功指标，如Nvidia NeMo Agent Toolkit高级研究助手（摄取企业数据、多步推理、数分钟结果，减少研究时间）。2025 IT策略脉冲调查显示95%领导者视信任伙伴减少采用风险、90%同意将AI带到控制数据实现更大价值。Dell声称最广AI组合基于Prowess Consulting 2025年10月论文、IDC 2025Q2 AI基础设施跟踪器顶级销售。

https://www.dell.com/en-us/blog/sc25-accelerating-enterprise-ai-with-the-dell-ai-factory/

Dell Technologies为TACC新超级计算机Horizon提供动力

Dell与德克萨斯大学奥斯汀分校TACC和Nvidia合作构建Horizon，美国最大学术HPC集群，由NSF资助，聚焦开放科学、研究和数据可访问，解决健康、气候、能源、国家安全、医疗、基础物理挑战。包括Dell集成机架可扩展系统（IRSS）、直液冷PowerEdge服务器（Nvidia Grace Blackwell平台、Vera CPU、100万CPU核心、4000 Nvidia GPU）、Nvidia Quantum-X800 InfiniBand互联。基于Dell AI Factory与Nvidia。性能300 petaflops，比TACC Frontera（美国学术HPC第一）模拟速度提升10倍。2026年运营，用于研究人员先进计算科学发现。合作包括Dell、TACC、Nvidia。Dell高级副总裁Arun Narayanan表示延续Stampede和Frontera承诺。TACC执行总监Dan Stanzione表示突破AI能力、NSF最大计算基础设施投资。

https://www.storagenewsletter.com/2025/11/20/sc25-dell-technologies-powers-taccs-new-supercomputer-horizon/

d-Matrix

d-Matrix与Andes合作开发高性能高效AI推理加速器

d-Matrix与Andes Technology在SC25宣布合作，将Andes AX46MPV RISC-V CPU IP集成到d-Matrix Raptor加速器中，该加速器采用3D In-Memory Compute（3DIMC）技术，用于数据中心规模AI推理。3DIMC芯片堆叠计算和内存，与传统系统相比，将能耗和延迟降低10倍。AX46MPV为64位多核CPU，支持最多2048位向量处理（RVV 1.0），处理编排、工作负载分配、内存协调和激活函数卸载。Transformer和大型语言模型参考内核显示性能较AX45MPV提升高达2.3倍。该合作利用RISC-V提升生成AI推理效率和可扩展性。

https://www.storagenewsletter.com/2025/11/18/sc25-d-matrix-and-andes-team-on-worlds-highest-performing-most-efficient-accelerator-for-ai-inference-at-scale/

Graid Technology

Graid Technology完成Intel VROC许可协议


Graid Technology Inc.与Intel Corp.在SC25完成协议，许可、营销、销售并开发Intel Virtual RAID on CPU（Intel VROC）。该交易确保现有客户连续性，并加速企业存储创新。CEO Leander Yu和SVP Thomas Paquette指出VROC客户、OEM和伙伴反馈积极。Graid负责许可和开发，但尚未制定新功能路线图，重点关注客户反馈。

https://www.storagenewsletter.com/2025/11/19/sc25-graid-technology-finalizes-intel-vroc-licensing-agreement/

Hammerspace

Hammerspace发布Data Platform软件v5.2，提升性能、安全和生态集成


Hammerspace宣布即将发布Data Platform软件v5.2，针对AI和HPC工作负载，在本地、混合和云基础设施中提升性能、安全和生态集成。v5.2的IO500整体分数较5个月前的v5.0提升33.7%，总带宽翻倍，IOR-Hard-Read子测试提升超过800%，通过客户端NFS增强贡献到Linux内核。关键功能包括Tier 0亲和性自动化，用于GPU集群数据放置减少网络流量，以及Share Referrals用于跨元数据服务器线性扩展命名空间。安全添加Kerberos认证和Labeled NFS支持SELinux及强制访问控制。云集成扩展到Oracle Cloud Infrastructure（OCI），包括裸金属形状和专用区域，通过S3连接器无缝桥接AWS和Azure，无需数据迁移。预计12月发布。

https://www.storagenewsletter.com/2025/11/18/sc25-hammerspace-announces-latest-version-of-its-data-platform-software-with-significant-performance-security-ecosystem-enhancements/

Hitachi Vantara

Hitachi Vantara发布Hitachi iQ Studio简化并加速Agentic AI开发

Hitachi Vantara（Hitachi Ltd.子公司）在SC25于2025年11月12日宣布Hitachi iQ Studio，该AI软件基于Nvidia AI Data Platform参考设计，支持无代码和低代码设计、部署及治理AI代理，内置蓝图和主权数据控制。关键基础设施包括预集成检索增强生成（RAG）管道用于AI就绪数据、Model Context Protocol（MCP）用于快速数据访问和自动化，以及内置模型管理系统用于本地部署大型语言和机器学习模型。支持本地环境以维护数据控制和合规，适用于受监管行业。Hitachi Content Software for File（HCSF）通过Nvidia企业存储认证验证，用于大规模AI工作负载，并在云原生多租户环境中获得Nvidia Cloud Partner认证，确保与Nvidia AI Enterprise兼容。Boston Consulting Group报告显示74%公司因人员和流程问题难以运营化AI，Precisely研究显示62%视数据治理为主要挑战。Hitachi iQ Studio提供治理、安全数据环境和工业应用模板，如预测维护。引述包括CTO Jason Hardy（Hitachi Vantara）、Jacob Liberman（Nvidia企业产品总监）和Ashish Nadkarni（IDC基础设施研究集团VP）。

https://www.storagenewsletter.com/2025/11/12/sc25-hitachi-vantara-unveils-hitachi-iq-studio-to-simplify-and-accelerate-agentic-ai-development/

HPE

下一代HPE Cray超级计算产品组合引入计算密度提升AI生产力


HPE为其下一代HPE Cray Supercomputing GX5000平台引入三种多伙伴、多工作负载计算刀片，支持100%直液冷和高计算密度：GX440n每机架最多192个Nvidia Rubin GPU（每刀片4个Nvidia Vera CPU和8个Nvidia Rubin GPU）；GX350a每机架最多112个AMD Instinct MI430X GPU（每刀片1个下一代AMD EPYC“Venice”CPU和4个AMD Instinct MI430X GPU）；GX250提供旗舰x86 CPU核心密度（每刀片8个下一代AMD EPYC“Venice”CPU，每机架最多40个刀片）。每个刀片支持4或8个HPE Slingshot 400 Gbps端点和可选2个NVMe SSD。平台包括HPE Supercomputing Management Software，用于统一、安全管理AI和HPC基础设施，支持多租户环境、功率监控和能效。HPE Slingshot 400互连提供400 Gb/s端口，配置最多2048端口。存储由HPE Cray Supercomputing Storage Systems K3000提供，基于HPE ProLiant DL360 Gen12服务器和嵌入DAOS软件，NVMe驱动器容量3.84TB至15.36TB（8-20个驱动器），DRAM最多2TB，连接通过Slingshot 200/400、InfiniBand NDR或400 Gb/s Ethernet。斯图加特大学HLRS和莱布尼茨超级计算中心LRZ分别选择GX5000用于Herder和Blue Lion超级计算机，Blue Lion采用100%直液冷高达40°C用于废热再利用，性能提升30倍。发布状态：K3000于2026年初；刀片、软件和Slingshot 400于2027年初。

https://www.storagenewsletter.com/2025/11/14/sc25-next-gen-hpe-cray-supercomputing-portfolio-introduces-compute-density-to-boost-ai-productivity/

HPE下一代超级计算蓝图内部

Hewlett Packard Enterprise（HPE）在2025年11月SC25高性能计算会议宣布大规模计算进展。与AMD合作，HPE为橡树岭国家实验室开发Discovery exascale机器和Lux AI集群，支持模拟和AI训练结合工作负载。HPE还为洛斯阿拉莫斯国家实验室构建Mission和Vision超级计算机，使用Nvidia辅助研究和国家安全。HPE为Top500榜单前十中三台系统供电，并在Green500能效榜单中多个条目，利用HPE Labs内部研发以及Cray和SGI收购产品组合。在欧洲，HPE的IsambardAI超级计算机位于布里斯托大学，使用模块化数据中心设计（ModPod）为学术和工业提供开放、主权计算，应用于材料科学和气候建模。可持续性特征包括超过300项专利的直液冷技术，支持废热捕获和再利用，如Lumi站点用于本地能源网络。HPE蓝图强调效率、可扩展性和数字主权，用于国家研究和商业AI工厂处理Token处理、模拟和数字孪生应用。

https://www.nextplatform.com/2025/11/18/inside-hpes-blueprint-for-next-generation-supercomputing/

Iceotope Technologies

AI数据中心冷却成为焦点

Iceotope Technologies Ltd.CEO Jonathan Ballon和SolidigmAI与生态营销总监Ace Stryker在theCUBE访谈中讨论AI数据中心冷却挑战。高密度处理器产生过多热量，使传统空气冷却不适用于GPU、电源、网络和存储。Iceotope开发精密液冷系统，消除机架强制空气，功率需求降低超过80%，无需额外水。公司与Solidigm合作创建100%液冷高密度存储解决方案，为2027-28年数据中心准备，其中所有IT组件包括存储将液冷。Stryker指出当前PCIe Gen 4和Gen 5 SSD功耗20-25瓦可空气冷却，但即将采用的PCIe Gen 6（2026年）和Gen 7 SSD可能达40-60瓦/驱动器，需要液冷维持性能。存储冷却不足影响整个AI栈性能。

https://siliconangle.com/2025/11/20/ai-data-center-cooling-becomes-boiling-point-sc25/

IBM

IBM存储关键要点及Storage Scale System 6000容量提升至47PB/机架


IBM在SC25展示存储进展，Storage Scale用户组会议吸引约300人。Storage Scale赢得HPCwire读者选择奖，用于AI增强非侵入性癌症检测。Storage Scale System 6000支持122TB QLC闪存，实现47PB/机架容量、340GB/s吞吐、2800万IOPS，利用数据加速层（DAT）和NVMe-oF，与NVIDIA AI Data Platform集成。Storage Fusion HCI为容器化AI工作负载提供集成环境，包括watsonx和内容感知存储（CAS）用于RAG。Diamondback磁带库单帧存储>116PB压缩数据，空气间隙架构用于网络弹性，比旋转磁盘碳足迹低97%。软件7.0.0更新增强数据保护，支持更宽擦除码（16+2/3P），提升磁盘效率、性能和写入速度。与NVIDIA Spectrum-X以太网交换机和BlueField-3 DPU集成，支持AI/HPC多租户。Sam Werner（IBM存储总经理）强调。

https://community.ibm.com/community/user/blogs/sanjay-patel1/2025/11/21/key-takeaways-from-ibm-storage-at-sc25

https://www.hpcwire.com/2025/11/21/ibm-triples-capacity-of-storage-scale-system-6000-47pb-in-a-single-rack/

Liteon

Liteon展示NVIDIA下一代AI工厂和HPC集成解决方案

Liteon在SC25展示基于NVIDIA MGX架构的ORV3标准解决方案，集成电源、机架和液冷。关键规格包括800VDC电源机架（输出至1.2MW，大容量电容稳定GPU负载）；电源容量600kW至1.2MW/机架，支持多区GPU配置，结构强度>3500kg；液冷包括2.1MW行内CDU（宽电压输入、25微米过滤、4对3冗余、在线维护、冷却液监测）、280kW机架内CDU和140kW液对空气侧车。其他组件包括BBU、电容架、33kW电源架（出货增长）和110kW电源架（验证中）。Liteon连续第四年参展，液冷系统用于AI数据中心批量生产。

https://www.storagenewsletter.com/2025/11/21/sc25-liteon-showcasing-nvidia-next-gen-ai-factory-and-hpc-integrated-solutions/

Micron

Micron实现单服务器2.3亿IOPS性能突破


Micron Technology在SC25宣布性能突破，在单服务器中使用NVIDIA SCADA编程模型实现2.3亿512B随机读IOPS。组件包括44个Micron 9650 PCIe Gen6 SSD（每个E1.S形式因子容量7.68TB）；3个NVIDIA H100 PCIe Gen5 GPU（NVL 96GB HBM3）；1个Intel PCIe Gen5 CPU；3个Broadcom PEX90000 PCIe Gen6系列开关（每个144通道）。Micron 9650 SSD在FMS 2025宣布，为世界上第一个PCIe Gen6 SSD，优化于GPU驱动环境中的小块操作。演示在H3 Platform Falcon 6048 PCIe Gen6服务器上，支持44个E1.S Micron 9650 SSD通过PCIe Gen6 x4连接，使用SOL基准SCADA工作负载调整为三个实例跨44设备、256迭代（每队列对I/O \* 512）、八个队列对，实现从1到44 SSD的线性扩展。该设置由Broadcom的超低延迟PCIe Gen6开关支持，用于无缝GPU到NVMe互连，演示AI工作负载如图神经网络和大尺度推理。

https://www.micron.com/about/blog/storage/ssd/sc25-performance-breakthrough-230m-iops-in-a-single-server

MSI

MSI通过下一代服务器解决方案加速AI和数据中心创新

MSI在SC25展示AI和数据中心服务器。存储规格包括ORv3机架（16个2OU DC-MHS服务器，如CD281-S4051-X2，每节点12 DDR5 DIMM槽和12 E3.S 1T PCIe 5.0 x4 NVMe托架）；核心计算服务器（如CD270-S4051-X4，2U 4节点，每节点12 DDR5槽、3 PCIe 5.0 x4 U.2 NVMe托架；CD270-S3071-X2，2U 2节点，每节点12 DDR5槽、6 PCIe 5.0 x4 U.2 NVMe托架）；企业服务器（如CX271-S4056，2U 24 DDR5槽、8/24 PCIe 5.0 U.2 NVMe托架；CX170-S5062，1U 32 DDR5槽、12 PCIe 5.0 U.2 NVMe托架）；AI服务器（如CG481-S6053，8个2.5英寸U.2 NVMe托架；CG480-S5063，20个PCIe 5.0 E1.S NVMe托架）。AI基础设施基于NVIDIA MGX和DGX架构，支持Hopper GPU、RTX PRO 6000 Blackwell服务器版GPU和Blackwell Ultra GPU，至600W GPU。AI服务器包括CG481-S6053（双AMD EPYC 9005 CPU、8 PCIe 5.0 x16 FHFL槽、24 DDR5 DIMM、8个400G以太网端口通过NVIDIA ConnectX-8 SuperNIC）；CG480-S5063（双Intel Xeon 6 CPU、8 PCIe 5.0 x16 FHFL槽、32 DDR5 DIMM）；CG290-S3063（单Intel Xeon 6 CPU、16 DDR5 DIMM、4 FHFL槽至600W）。AI站CT60-S8060配备NVIDIA GB300 Grace Blackwell Ultra桌面超级芯片，至784GB统一内存。与AMD、Intel、NVIDIA合作。Danny Hsu（MSI企业平台解决方案总经理）引述。

https://www.msi.com/news/detail/MSI-Accelerates-AI-and-Data-Center-Innovation-with-Next-Gen-Server-Solutions-at-SC25-147446

NVIDIA

NVIDIA Apollo模型、新RIKEN超级计算机和CPO采用


NVIDIA在SC25（2025年11月17日）推出Apollo物理模拟AI模型家族，将模拟时间从天缩短至小时，包括缺陷建模（半导体）、结构力学（汽车/航空）、天气/气候、电磁学（无线/雷达）和计算流体力学模型。提供预训练检查点和工作流，与Applied Materials、Cadence、LAM Research、Luminary Cloud、KLA、PhysicsX、Rescale、Siemens、Synopsys合作。RIKEN两系统使用Grace-Blackwell架构和InfiniBand：第一个1600 Blackwell GPU（GB200 NVL4）用于生命科学、材料、气候、制造；第二个540 Blackwell GPU用于量子主题。与RIKEN计算科学中心合作，Satoshi Matsuoka领导。Quantum-X800 CPO（共封装光学）与Q3450交换机和ConnectX-8 SuperNIC被TACC、CoreWeave、Lambda采用，用于HPC/AI数据中心高效网络。超过12个中心采用NVQLink用于量子-经典集成，包括Brookhaven、Fermi、Lawrence Berkeley、Los Alamos、MIT Lincoln、NERSC、Oak Ridge、Pacific Northwest、Sandia国家实验室，以及国际如AIST G-QuAT（日本）、KISTI（韩国）、NCHC（台湾）、新加坡国家量子计算中心、Pawsey（澳大利亚）、DCAI（丹麦）、IT4Innovations（捷克）、Jülich（德国）、Poznań（波兰）、TII（阿联酋）、KAUST（沙特阿拉伯）。

https://www.hpcwire.com/2025/11/17/nvidia-at-sc25-apollo-models-new-supers-for-riken-and-cpo-buyers/

NVIDIA加速全球超过80个新科学系统AI

过去一年全球公布超过80个NVIDIA加速科学系统，总计4500 exaflops AI性能（2025年11月17日SC25公布，Chris Porter，NVIDIA高级技术营销经理）。Horizon（TACC，美国）：300 petaflops学术超级计算机，4000 Blackwell GPU，至80 exaflops FP4精度，使用GB200 NVL4和Vera CPU服务器、Quantum-X800 InfiniBand，2026年上线，用于病毒分子动力学、天体物理模拟、原子级材料、地震波映射（John Cazes，TACC主任）。DOE系统（美国）：与NVIDIA合作七个AI超级计算机，ANL：Solstice（10万Blackwell GPU，1000 exaflops AI训练）、Equinox（1万Blackwell GPU）、Minerva/Janus/Tara（AI推理）；LANL：Mission和Vision（Vera Rubin平台、Quantum-X800 InfiniBand，2027年运营）；继Lawrence Berkeley Doudna（Vera Rubin，2026年上线，用于融合能源、材料科学、药物发现、天文学）。欧洲系统：JUPITER（德国Jülich，欧洲首exaflops系统，2.4万GH200 Grace Hopper Superchips、Quantum-2 InfiniBand，>1 exaflop HPL基准，2025年9月上线）；Blue Lion（德国LRZ，Vera Rubin，2027年初上线，用于气候/湍流）；Gefion（丹麦，DGX SuperPOD、Quantum-2 InfiniBand，主权AI用于量子/清洁能源）；Isambard-AI（英国布里斯托大学，用于Nightingale AI和UK-LLM）。亚洲系统：RIKEN（日本）两个系统GB200 NVL4（1600 GPU用于AI科学，540用于量子）；FugakuNEXT与Fujitsu MONAKA-X CPU、NVLink Fusion；东京工业大学DGX B200（<100 GPU，2 exaflops FP4，用于LLM、数字孪生）；ABCI-Q（日本国家先进工业科学技术研究所，>2000 H100 GPU用于量子）；韩国：>5万NVIDIA GPU用于三星、SK集团、现代主权云/AI工厂；台湾：Foxconn Hon Hai AI工厂10,000 Blackwell GPU。存储连接包括DAOS、DDN、HPE、IBM、Vast Data、WEKA、Lustre产品，支持并行和高吞吐喂养GPU；SC25新存储包括控制器、闪存/SSD、HDD、Bluefield-4支持、文件/对象融合、S3/RDMA、并行访问。

https://www.storagenewsletter.com/2025/11/18/sc25-nvidia-accelerates-ai-for-over-80-new-science-systems-worldwide/

https://blogs.nvidia.com/blog/sc25-new-science-systems-worldwide/

NVIDIA在Green500中保持可持续超级计算领先

2025年11月Green500排名基于HPL基准测量gigaFLOPS/瓦特能效，NVIDIA Grace Hopper GH200超级芯片占据前四：Kairos（排名1，73.28 gigaFLOPS/瓦特，NVIDIA GH200，13056核，3.05 petaFLOPS Rmax，46 kW，Top500排名420）；Romeo-2025（排名2，70.91 gigaFLOPS/瓦特，NVIDIA GH200，47328核，9.86 petaFLOPS，160 kW，Top500排名171）；Levante GPU扩展（排名3，69.43 gigaFLOPS/瓦特，NVIDIA GH200，35904核，6.75 petaFLOPS，110 kW，Top500排名225）；Isambard-AI Phase 1（排名4，68.84 gigaFLOPS/瓦特，NVIDIA GH200，34272核，7.42 petaFLOPS，117 kW，Top500排名213）。每个GH200集成72核Grace CPU、480GB LPDDR5x内存、144GB H200 GPU、900GB/s NVLink-C2C互连。AMD系统较低排名，如Otus（排名5，68.18 gigaFLOPS/瓦特，AMD EPYC 9655 CPU和NVIDIA H100 GPU）；Capella（排名6，68.05 gigaFLOPS/瓦特）；SSC-24能源模块（排名7，67.25 gigaFLOPS/瓦特）；AMD Ouranos（排名9，66.46 gigaFLOPS/瓦特，AMD Instinct MI300A）；Portage（排名10，66.28 gigaFLOPS/瓦特）。GH200在小系统如Kairos高效，大系统如Jülich Jupiter（63.3 gigaFLOPS/瓦特，Top500排名4，exaFLOP FP64）效率降低因InfiniBand NDR200互连非线性扩展。未来Blackwell提供40%更快双精度矢量操作但矩阵操作慢三分之一；Blackwell Ultra优先生成AI而非FP64；Vera Rubin超级芯片明年支持FP64（NVIDIA副总裁Ian Buck确认）。计划系统包括DOE Mission、Vision和Doudna，使用Vera Rubin，2026年上线但2027年Top500合格。AMD MI430X（FP64优化）将竞争。

https://www.theregister.com/2025/11/21/nvidia\_green500/

Phison

Phison加速AI工作负载扩展基础设施组合

Phison在SC25推出Pascari X201和D201企业级SSD，基于PCIe Gen5，支持AI、分析、HPC和超大规模云环境。X201针对性能密集应用，提供14.5GB/s顺序读、12GB/s写、3300K/1050K IOPS，容量至30.72TB，耐久1或3 DWPD，形式U.2和E3.S。D201针对容量和可扩展性，提供相同性能，容量至15.36TB，形式E1.S 15mm。两者使用Phison自家控制器和固件，支持低延迟和QoS。展示aiDAPTIV+技术，在iGPU笔记本/桌面实现25倍更快性能，将GenAI推理响应从73秒降至4秒。SSD初步出货2025年底给选定客户，aiDAPTIV+ PC 2026年初发布。继Pascari D205V 122.88TB SSD后扩展组合。

https://phisonblog.com/phison-delivers-next-gen-performance-and-capacity-at-sc25/

https://www.phison.com/en/category/article/press-releases/sc25-phison-accelerates-ai-workloads-with-expanded-infrastructure-portfolio

https://www.storagenewsletter.com/2025/11/19/sc25-phison-accelerates-ai-workloads-with-expanded-infrastructure-portfolio/

https://www.phison.com/en/category/article/press-releases/sc25-phison-accelerates-ai-workloads-with-expanded-infrastructure-portfolio

Pliops

Pliops与DapuStor合作推进AI和数据加速

Pliops与DapuStor合作，将DapuStor高性能SSD集成到Pliops LightningAI KV-Cache卸载解决方案，用于AI和数据密集工作负载。结合Pliops KV-Cache加速与DapuStor企业级SSD，使用DapuStor R6101 NVMe SSD和Pliops XDP LightningAI加速卡验证。测试使用Llama-3.1-8B-Instruct模型和vLLM多轮基准，确认兼容性，支持vLLM等AI推理环境。早期部署提升性能和效率。DapuStor亚太市场支持加速采用。在SC25（展位4608）演示LightningAI针对NVIDIA和AMD GPU优化。

https://www.storagenewsletter.com/2025/11/17/sc25-pliops-and-dapustor-join-forces-to-advance-ai-and-data-acceleration/

Pliops加速GenAI数据访问并宣布与Zilliz合作

Pliops在SC25展示AI基础设施进展，并宣布与Zilliz合作，实现大规模RAG，支持数十亿规模向量数据库，成本相当于存储级。结合Pliops LightningAI架构与Zilliz Milvus向量数据库，解决GenAI扩展成本和性能障碍，通过硬件加速KV-Cache卸载。Milvus为开源向量数据库，支持亿级嵌入向量搜索，用于RAG和语义搜索。增强包括存储API和分层、多层架构（闪存热数据层、S3冷存储层）、KV映射高效缓存。基于近计算存储（NCS）公开RFC作为共享热层。技术细节将在GitHub发布。Pliops LightningAI KV-Cache卸载和LLM推理平台由Viking Enterprise Solutions（展位1107）和Giga Computing（展位1117）展示。

https://www.storagenewsletter.com/2025/11/18/sc25-pliops-accelerates-genai-data-access-and-announces-collaboration-with-zilliz/

Quantum

Quantum扩展ActiveScale，支持更快Glacier级数据访问的范围恢复

Quantum Corporation宣布ActiveScale对象存储平台增强，引入Glacier级冷存储范围恢复，使用专利纠删码对象-on-tape架构。从大型对象恢复特定字节范围，而非整个文件，减少检索时间。更新提供5倍更快小对象恢复，通过新恢复引擎智能批处理和排序。支持AI、分析和HPC工作负载的磁带档案。功能立即可售。

https://www.hpcwire.com/off-the-wire/quantum-expands-activescale-with-ranged-restore-for-faster-glacier-class-data-access/

Quantinuum

Quantinuum推进量子与HPC集成

Quantinuum在SC25展示量子硬件和软件与HPC集成，包括Helios实时演示、Helios复制品和芯片。Helios（下一代硬件平台）、Nexus（一体量子计算平台）和混合工作流，使用NVIDIA CUDA-Q与Quantinuum系统。演讲“量子时代HPC：路线图、挑战和机会”，Kentaro Yamamoto参与；BoF“弥合差距：使量子-经典混合在HPC中工作”，Grahame Vittorini共同领导。与NVIDIA合作集成Helios与Grace Blackwell和NVQLink，实现混合量子-经典超算，GPU解码提升3%保真度。ADAPT-GQE框架与NVIDIA和制药伙伴合作，实现234倍更快生成咪唑胺训练数据。研究进展包括级联辛普莱克蒂克双码纠错，结合genon码与\[\[4,2,2\]\] Iceberg码，支持高率逻辑比特、SWAP横向门和高保真（~1.2×10⁻⁵单比特操作），目标2029年数百逻辑比特~1×10⁻⁸错误率。Helios模拟非平衡费米-哈伯德模型于6×6晶格（90比特，2⁷²维状态空间），测量光诱导超导配对相关，推进室温超导研究。

https://www.hpcwire.com/off-the-wire/quantinuum-at-sc25-advancing-the-integration-of-quantum-and-hpc/

https://www.quantinuum.com/blog/quantinuum-at-sc25-advancing-the-integration-of-quantum-and-high-performance-computing

Qumulo

Qumulo宣布转为AI工厂设计的Global Data Supply Chain

Qumulo在SC25宣布三项AI工厂创新：Helios AI代理、云AI加速器和AI网络。Helios集成遥测用于自我管理、诊断和优化数据环境，每天分析数十亿事件，跨混合和多云基础设施预测问题并提供建议。云AI加速器将Qumulo云数据结构与AWS、Azure、Google Cloud和Oracle Cloud Infrastructure等公共云连接，使用NeuralCache进行预测预取和低延迟数据移动，支持EB级数据集。AI网络支持RDMA、RoCEv2和NFS over RDMA（S3 over RDMA开发中），用于基于GPU环境的高性能数据移动，与NVIDIA DGX和AMD Instinct集成。这些功能统一云、边缘和数据中心数据，从2025年11月21日起为选定客户预览，下季度正式发布。

https://www.storagenewsletter.com/2025/11/21/sc25-qumulo-announces-global-data-supply-chain-for-ai-factories/

Silicon Motion

发布SM8388高效PCIe Gen5 8通道企业SSD控制器


Silicon Motion Technology Corp在SC25宣布SM8388 8通道PCIe Gen5企业SSD控制器，支持每通道至3200MT/s，实现14.4GB/s顺序读吞吐、350万IOPS随机读性能，使用QLC NAND支持至128TB SSD容量。符合NVMe 2.6，支持EDSFF（E1.S/E3.S）和U.2/U.3形式，安全功能包括认证、安全引导、密钥包装、AES-256加密、TCG Opal和硬件信任根。典型功耗低于5W，使用基于硬件的通道速度加速器（Separate Command Address）提升并行性。基于MonTitan平台，针对AI和云存储的近线SSD。与AIC Inc合作AI服务器平台。

https://www.storagenewsletter.com/2025/11/17/sc25-silicon-motion-unveils-sm8388-power-efficient-pcie-gen5-8-channel-enterprise-ssd-controller/

https://www.guru3d.com/story/silicon-motion-shows-dualrole-ssd-controller-sm8008-at-sc25/

Solidigm

存储效率驱动AI规模速度

2025年11月18日在SC25，WEKAIO产品管理主管Isaiah Weiner和Solidigm AI启用高级总监Avi Shetty与theCUBE的Dave Vellante和Savannah Peterson讨论AI数据管道存储效率。在处理训练、推理和分布式工作负载的AI系统中，存储效率平衡性能、密度和成本，受计算、网络和存储层需求驱动。Solidigm关注低延迟高性能存储和高密度经济解决方案，WEKAIO宣布改进允许QLC驱动器90%性能并降低成本，建立在合作伙伴关系基础上。这些发展解决GPU馈送系统和推理应用的预测响应性、可扩展性和效率需求。

https://siliconangle.com/2025/11/18/storage-efficiency-data-pipeline-sc25/

AI基础设施升级提升GPU性能

2025年11月19日在SC25，MinIO Inc.联合创始人兼联合CEO Garima Kapoor和Solidigm AI启用与伙伴关系高级总监Avi Shetty与theCUBE的Dave Vellante和Savannah Peterson讨论AI基础设施升级。Solidigm和MinIO合作推出AI Central Lab，特征包括使用Solidigm PS1010 Gen5 TLC SSD和122TB驱动器（16 1U槽中192单位，总23 PB）的先进SSD基准测试。实验室集成最新Nvidia GPU、800 Gbit网络用于GPU-to-GPU和GPU-to-storage通信，以及MinIO软件用于集群管理。该设置启用真实世界AI架构测试，以识别性能、瓶颈和兼容性，支持可扩展、经济部署。访问说明在storageforai.com。合作涉及Intel和Supermicro，关注高性能SSD和企业对象存储以提升数据密集AI工作负载的GPU效率。

https://siliconangle.com/2025/11/19/ai-infrastructure-upgrades-boost-gpu-performance-sc25/

推进eSSD液冷领导力


Solidigm在SC25演示企业SSD（eSSD）液冷领导力，使用基于灵活I/O测试器（FIO）的AI性能工作负载于Solidigm D5-P5430 E1.S SSD。该SSD连接到Hypertec服务器，浸没在Midas罐中使用Valvoline介电流体，带有SMART温度监测。涉及方—Hypertec（服务器/计算）、Midas（浸没罐）和Valvoline（流体）—形成组合栈，用于AI规模机架的高功率密度、更低冷却开销和改善可持续性。Solidigm eSSD在高密度浸没设置中支持每单位2个。此后继2025年9月引入的Cold-Plate-Cooled eSSD Solidigm D7-PS1010，行业首款单面直接芯片液冷用于PCIe 5.0 SSD的无风扇GPU服务器配置。

https://news.solidigm.com/en-WW/257819-solidigm-extends-essd-liquid-cooling-leadership-at-sc25/

Spectra Logic

Spectra Logic被TACC选中为Horizon超级计算机提供EB级数据档案动力

Spectra Logic的TFinity Plus磁带库，包括两个15帧库和20个LTO-9驱动器，支持1 EB存储容量并可升级至16个LTO-10驱动器，被德克萨斯大学奥斯汀分校TACC选中为Horizon超级计算机的Ranch存储系统提供动力。该NSF领导级计算设施系统将于2026年生效，是最大的学术超级计算机，专用于开放科学研究，模拟性能提升10倍，AI能力跃升100倍。与Dell Technologies和Versity合作，包括运行于13个Dell PowerEdge R760服务器的Versity Scale Out Archive Manager（ScoutAM），自动化数据移动跨5个Dell ME5存储阵列、16 PB Dell ECS对象存储和Spectra库。

https://www.storagenewsletter.com/2025/11/19/sc25-spectra-logic-selected-by-tacc-to-power-exabyte-scale-data-archive-for-horizon-supercomputer/

Supermicro

Supermicro展示HPC集群和AI基础设施未来


2025年11月17日，Super Micro Computer, Inc.（SMCI）展示HPC集群和AI基础设施创新。主要产品包括NVIDIA GB300 NVL72机架级解决方案，每机架72个NVIDIA Blackwell Ultra GPU和36个Grace CPU，每GPU 279GB HBM3e；4U HGX B300服务器带机架内CDU；1U NVIDIA GB200 NVL4服务器（型号ARS-121GL-NB2B-LCC）；Super AI Stations（ARS-511GD-NB-LCC）；液冷8U 20节点和6U 10节点SuperBlade系统，支持Intel Xeon 6900、6700和6500系列处理器至500W；液冷2U FlexTwin多节点系统，至95%热捕获，支持AMD EPYC 9005或Intel Xeon 6900系列处理器至500W。DCBBS集成计算、存储、网络和热管理。冷却特征包括后门热交换器（50kW或80kW）、液对空气侧车CDU（至200kW）和使用干塔的闭环水冷。系统支持金融服务、制造、气候建模、石油天然气和科学研究用例。

https://ir.supermicro.com/news/news-details/2025/Supermicro-Showcases-the-Future-of-HPC-Clusters-and-AI-Infrastructure-at-Supercomputing-2025/default.aspx

XConn Technologies & MemVerge

XConn Technologies和MemVerge交付可扩展CXL内存解决方案，用于AI推理工作负载中卸载KV Cache和P/D分离

在SC25上，XConn Technologies和MemVerge演示机架级CXL内存池解决方案，使用XConn的Apollo混合CXL/PCIe交换机和MemVerge的Gismo技术，优化于Nvidia的Dynamo架构和NIXL软件栈。该解决方案启用跨CPU和GPU动态共享100 TiB规模CXL内存池，卸载KV Cache并分离AI推理工作负载中的预填充和解码阶段。相比基于SSD的缓存或基于RDMA的KV Cache卸载，实现>5x性能改进，同时通过更好内存利用和可扩展性降低总拥有成本。

https://www.storagenewsletter.com/2025/11/21/sc25-xconn-technologies-and-memverge-to-deliver-breakthrough-scalable-cxl-memory-solution-to-offload-kv-cache-and-prefill-decode-disaggregation-in-ai-inference-workloads/

ThinkParQ

ThinkParQ推出BeeGFS 8.2，支持完整IPv6、增强ACL性能和后台数据再平衡


ThinkParQ发布BeeGFS 8.2，高性能并行文件系统用于企业、AI和HPC环境。关键特征包括所有组件完整IPv6支持，默认优先IPv4；通过客户端侧ACL缓存和sysACLsRevalidate选项增强ACL性能；后台数据再平衡，用于在存储目标间迁移文件内容而不重写整个文件；以及SELinux集成，支持持久每个文件和目录安全上下文，包括传播和缓存。

https://www.storagenewsletter.com/2025/11/20/sc25-thinkparq-launches-beegfs-8-2-with-full-ipv6-support-enhanced-acl-performance-and-background-data-rebalancing/

VAST Data

Agentic AI驱动VAST Data与Microsoft合作

VAST Data Inc.于2025年11月18日宣布与Microsoft Corp.合作，在Azure平台上提供高性能AI基础设施。合作启用Azure客户访问VAST数据服务，包括复杂AI工作流的统一存储和数据编目。关键特征包括InsightEngine和AgentEngine用于智能数据驱动工作流、向量搜索加速、检索增强生成管道和数据准备。AgentEngine支持Agentic AI，具有实时数据流用于跨混合云环境的连续推理。VAST AI操作系统将分布式计算服务、存储和推理集成到统一层，跨云、边缘和数据中心。VAST与Microsoft合作近两年，以开放数据访问跨Microsoft计算平台。该合作继2025年3月与Akamai Technologies Inc.的类似边缘AI推理合作。VAST Data维持12个连续季度正现金流和近90%毛利率。联合创始人Jeff Denworth在2025年11月19日SC25访谈中表示，公司准备潜在公开发行，但距就绪还有几个季度。

https://siliconangle.com/2025/11/19/vast-data-microsoft-partnership-agentic-ai-sc25/

VDURA

VDURA和Phison打破AI数据传输记录

2025年11月19日，VDURA和Phison Electronics在SC25展位2033实现数据传输记录，在27秒内传输136.5 PB数据，持续速率5.1 PB/秒（约303 PB/分钟）。演示利用Phison Pascari D205V NVMe驱动器和VDURA的Flash优化基础设施，包括DirectFlow®客户端、真并行文件系统和VeLO元数据引擎。此基于SC24先前记录，提升282.6 PB数据。VDURA提供AI和HPC数据存储软件，具有flash-first速度、hyperscale容量和12-nines耐久性。Phison专注于NAND闪存控制器和存储解决方案，包括Pascari企业SSD组合。

https://www.VDURA.com/2025/11/19/VDURA-and-phison-shatter-the-ai-data-transfer-record-with-hafthor-the-mountain-bjornsson-at-sc25/

VDURA发布数据平台v12，特征弹性元数据引擎、快照支持和SMR HDD优化

VDURA于2025年11月21日在SC25宣布VDURA数据平台版本12。发布包括弹性元数据引擎，跨节点扩展元数据操作，提高性能至20x；快照支持，用于数据集点时间副本，手动和基于策略保留；以及Shingled Magnetic Recording (SMR) HDD优化，实现每机架25-30%更多容量，同时维持吞吐和数据完整性。聚合吞吐性能增加>20%。版本12将于2026年Q2发布，用于V5000和V7000级系统，从v11或更高通过在线软件更新和零停机原地升级。

https://www.storagenewsletter.com/2025/11/21/sc25-VDURA-unveils-data-platform-v12-featuring-elastic-metadata-engine-snapshot-support-and-smr-hdd-optimization/

WEKA

WEKA通过NeuralMesh上的Augmented Memory Grid打破AI内存障碍

WEKA.IO Ltd在SC25宣布Augmented Memory Grid于NeuralMesh商用发布，该内存扩展技术将GPU内存容量从GB扩展至PB 1000x，并将首Token时间减少至20x。在Oracle Cloud Infrastructure (OCI)和其他AI云平台验证，用于长上下文推理和Agentic AI工作流，通过RDMA和Nvidia Magnum IO GPUDirect Storage在GPU内存和基于闪存存储间流式传输KV Cache数据。于2025年Nvidia GTC引入，解决GPU内存瓶颈，其中HBM容量有限，系统DRAM带宽较低，防止Token重计算。它与Nvidia GPUDirect Storage、Nvidia Dynamo和Nvidia NIXL集成，WEKA开源Nvidia Inference Transfer Library (NIXL)插件。在OCI性能验证包括1000x更多KV Cache容量近内存性能、128000Token首Token时间比预填充阶段重计算快20x，以及八节点集群中750万读IO/s和100万写IO/s。现包含于OCI和Oracle Cloud Marketplace上的NeuralMesh部署，支持额外云平台即将到来。

https://www.storagenewsletter.com/2025/11/19/sc25-WEKA-breaks-ai-memory-barrier-with-augmented-memory-grid-on-neuralmesh/

WEKA发布下一代WEKApod设备，重新定义AI存储经济


在SC25，WEKA.IO Ltd宣布下一代WEKApod设备，包括WEKApod Prime和WEKApod Nitro。WEKApod Prime通过AlloyFlash技术实现65%更好价格性能，在混合TLC和eTLC闪存驱动器间智能放置数据，支持1U机架至20驱动器或2U至40驱动器配置。提供一致操作性能，包括无节流全写性能，并提供4.6x更好容量密度、每机架单位5x更好写IO、4x更好功率密度为23000 IO/kW（或1.6PB/kW），以及比前代设备每TB功耗低68%。支持NeuralMesh软件定义存储，具有分布式数据保护、即时快照、多协议访问、自动化分层、加密和混合云能力，从八服务器部署开始扩展至数百。WEKApod Nitro提供2x更快性能和60%更好价格性能，使用升级硬件，包括Nvidia ConnectX-8 SuperNIC用于800Gb吞吐和1U形式中20 TLC驱动器。两者为即插即用Nvidia DGX SuperPOD-和Nvidia Cloud Partner认证。设备解决AI基础设施挑战如GPU利用不足和数据中心约束。

https://www.storagenewsletter.com/2025/11/20/sc25-WEKA-unveils-next-gen-WEKApod-appliances-to-redefine-ai-storage-economics/

Western Digital

Western Digital展示AI存储下一代创新


Western Digital展示下一代存储解决方案和伙伴关系。焦点包括平台存储解决方案、Open Composable Compatibility Lab (OCCL)扩展和战略伙伴关系，以提升AI和HPC工作负载性能、容量、灵活性和可扩展性。关键产品包括Ultrastar SMR启用JBOD平台如Ultrastar Data60（至1.8 PB容量）和Data102（至3.06 PB，使用32TB UltraSMR HDD启用单一外壳3.26 PB）。OpenFlex Data24 NVMe-oF存储平台（sku: data24-4200）和RapidFlex NVMe-oF控制器（A1000系列）解决性能瓶颈。UltraSMR技术提供高容量存储，每TB功耗降低，通过伙伴关系扩展超出hyperscalers。演示特征包括与PEAK:AIO的软件定义存储集成用于可扩展NVMe-oF架构，以及与Leil Storage和Swiss Vault的SMR优化用于非hyperscale环境文件系统益处。OCCL生态扩展包括新参与者ASUS、Leil Storage、Open-E、Solidigm和Swiss Vault，与现有如DapuStor、Phison和SanDisk，验证互操作SSD以减少供应商锁定和集成风险。

https://www.storagenewsletter.com/2025/11/14/sc25-western-digital-showcases-ai-storage-next-gen-innovation/


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）
