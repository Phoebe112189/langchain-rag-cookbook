
超大容量SSD：重新定义企业存储，突破200TB
========================


注：本文基于公开信息整理，应以官方发布信息为准。

Kioxia LC9系列（245.76TB）


Kioxia LC9系列推出了245.76TB NVMe SSD，容量是此前122.88TB型号的两倍。该系列采用第八代BiCS8 QLC NAND，结合CMOS直接键合到阵列（CMOS directly Bonded to Array，CBA）技术，通过32个2Tb芯片堆叠，实现每个BGA封装8TB的存储密度。LC9系列针对读密集型工作负载优化，目标应用包括生成式AI数据集、数据湖和超大规模云环境。一个驱动器可替代6至8个30-40TB HDD，将数据中心占地面积减少50-70%。其功耗低（运行时20-25W，空闲时<5W），提升了高密度存储环境的能效。

Micron 6600 ION系列（245TB）


Micron 6600 ION系列采用第九代（G9）QLC NAND，具备276层结构，提供245TB容量，采用EDSFF E3.L外形规格。其完全集成的设计——包括Micron自研ASIC控制器、DRAM、固件和NAND——确保针对AI驱动和超大规模工作负载的优化。相比36TB HDD，该驱动器提供37%的TB每瓦效率，每EB节省高达651兆瓦时（MWh）。适用于数据湖、内容存储库和归档系统，顺序读取速度高达14 GB/s，随机读取IOPS高达200万。

Pure Storage 300TB DirectFlash Module（DFM）


Pure Storage的300TB DFM是一个专有的2.5英寸模块，利用Micron G9 QLC NAND（276层）实现300TB原始容量，是此类产品中目前容量最高的。DFM集成于Pure的FlashArray系统，通过Evergreen架构支持非中断升级，在5U机箱中实现12PB存储，提供比HDD系统高8-15倍的密度。目标应用包括生成式AI、高性能计算（HPC）和基因组学，其功耗仅为同等30TB HDD配置的10%。

Samsung 256TB MVP SSD


Samsung 256TB MVP SSD在2025年Flash Memory Summit（FMS）亮相，是一款基于第七代（V7）QLC NAND的概念验证驱动器，采用C形PCB设计，包含64个NAND芯片和9个DRAM封装，外形类似EDSFF E3.L。该驱动器针对生成式AI、高性能数据分析和超大规模数据中心，满足激增的需求。其功耗效率（运行时20-25W，空闲时<5W）支持在最小机架空间内实现PB级存储。

SanDisk 256TB UltraQLC NVMe SSD


SanDisk 256TB UltraQLC SSD基于UltraQLC平台，采用BiCS8 2Tb QLC NAND（218层）和CBA技术，提供256TB和128TB版本，采用U.2外形规格。其控制器支持直接写入QLC（Direct Write QLC），绕过伪SLC缓存，降低延迟并增强掉电保护（Power-Loss Protection）。该驱动器针对AI训练、高性能数据分析、媒体工作流和科学研究，运行功耗为8W，空闲功耗为3W，并规划了1PB的未来路线图。

技术分析：QLC NAND与可靠性

QLC NAND通过每单元存储4位数据实现超大容量，但其电压裕度较窄，增加了错误风险，因此需要先进的纠错和数据管理策略。

NAND技术

Kioxia和SanDisk采用BiCS8 QLC与CBA技术，通过CMOS与NAND直接键合，提升产量和密度。Micron的G9 QLC拥有276层，实现更高密度，Pure则利用此技术进行专有集成。Samsung的V7 QLC注重高芯片数量设计中的功耗效率，支持紧凑的大容量封装。

控制器与缓存

Kioxia的NVMe 2.0兼容ASIC采用主机内存缓冲（Host Memory Buffer，HMB）或SLC缓存，平衡成本和性能。Micron集成DRAM优化AI工作负载的随机性能。SanDisk的控制器通过直接写入QLC技术减少写放大并降低延迟。Pure的专有控制器优化FlashArray系统中的数据放置和纠错。

性能权衡

顺序读取速度在12-14 GB/s之间，适合生成式AI数据集和顺序工作负载，但由于QLC编程速度较慢，写入速度限制在3 GB/s。随机读取IOPS最高达200万（Micron），而写入IOPS在40K-100K之间，反映QLC的读密集型优化。Kioxia的灵活数据放置（Flexible Data Placement，FDP）在RocksDB中将写放大降低至约1.1倍，延长驱动器寿命。

可靠性与安全性

所有驱动器均配备芯片级纠错码（ECC）、掉电保护和符合CNSA 2.0标准的AES-256加密及Leighton-Micali签名，用于固件完整性验证。Kioxia和SanDisk支持FIPS 140-3自加密驱动器（SED），Micron符合OCP 2.6标准。耐久性额定为5年内0.3-1次驱动器全写（DWPD），Micron的平均故障间隔时间（MTTF）为250万小时，不可恢复比特错误率（UBER）<1e-17。SanDisk的数据保持优化将刷新周期减少约33%，提升寿命和能效。

功耗保持在运行时20-25W、空闲时3-5W，使机架密度比HDD高3-10倍。Micron的4.9 TB每瓦效率和Pure的5U机箱12PB容量凸显QLC在可持续数据中心中的作用，显著降低冷却和空间需求。

规格对比表


Kioxia LC9   (245.76TB)

Micron 6600 ION   (245TB)

Pure Storage DFM   (300TB)

Samsung MVP   (256TB)

SanDisk UltraQLC   (256TB)

NAND技术

BiCS8 QLC（32芯片，2Tb，CBA）

G9 QLC（276层）

G9 QLC（276层）

V7 QLC

BiCS8 QLC（218层，2Tb，CBA）

外形规格

U.2 / E3.L

E3.L

2.5英寸（专有）

类似EDSFF E3.L

U.2（15mm）

接口

PCIe 5.0 x4（NVMe 2.0）

PCIe 5.0 x4（NVMe 2.0d）

专有

PCIe 5.0 x4

PCIe 5.0 x4（NVMe 1.4）

顺序读取（GB/s）

12

14

\-

\-

\-

顺序写入（GB/s）

3

3

\-

\-

\-

随机读取IOPS

130万

200万

\-

\-

\-

随机写入IOPS

高达5万

4万\-10万

\-

\-

\-

耐久性（DWPD，5年）

0.3

0.3-1（顺序），0.075-0.3（随机）

\-

\-

0.3-1.5

功耗（运行/空闲）

20-25W/<5W

25W/5W

\-

20-25W/<5W

8W/3W

可用性

2025年Q1采样，Q4量产

2025年Q3采样，2026年H1量产

2025年底采样，2026年初量产

2025年底采样，2026年量产

2025年Q3测试，2026年H1量产

关键创新

FDP降低写放大

集成ASIC/DRAM

Evergreen升级

C形PCB

直接写入QLC


这些SSD专为数据密集型环境设计。在生成式AI中，它们支持PB级数据集，用于大型语言模型（LLM）训练和向量数据库，Kioxia的RocksDB插件优化数据库性能，SanDisk的设计加速媒体工作流。在超大规模云中，它们替代HDD，提供10-100倍的访问速度，减少50-70%的占地面积。它们在数据湖、内容分发网络（CDN）和分析中表现出色，利用QLC的读密集型优势实现快速数据摄取和查询。

结论

企业存储正在经历一场革命性的转变，超大容量SSD的出现标志着一个新时代的开始。QLC NAND的高密度和高效率是推动这一变革的核心技术。

这些容量超过200TB的SSD专为读密集型工作负载设计，并集成了多项创新技术，如FDP、直接写入QLC以及先进的ECC。通过解决QLC NAND的耐久性和写入性能挑战，这些SSD正在为PB级存储成为数据中心常态铺平道路，重新定义了数据中心的可扩展性和效率。

展望未来，业界正迈向更大容量。Kioxia计划在2026-2027年推出332层的BiCS 10 NAND，单盘容量可达368TB。同时，Micron和Pure也正在利用G10 NAND瞄准更大容量。Samsung和SanDisk预计将分别推出容量超过500TB的SSD，并结合下一代NAND技术和PCIe 6.0接口。这些进步预计将有效降低TCO达30-50%，从而加速全闪存数据中心对传统HDD的替代。


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）
