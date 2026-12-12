---
eid: c9d5e4ed407f
is_stale: false
matched_chains:
- core:NVIDIA
- storage:HBM
- storage:HBM3
- storage:HBM3E
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:23'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJaIPJicY0KJZgjW69K3aBo5QqibkBiaLuA0xUiaicdKXhpGicf2QtLo0xwibEctibB21t4sjUJmibsZkGUVpQ/0?wx_fmt=jpeg)

据报道，AMD 的 Instinct MI355X GPU 功耗将达到 1,400 瓦
===========================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![AMD](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJaIPJicY0KJZgjW69K3aBo5Vy1XFHQo2xRwiaKh7zibABfI7Zza1T8jTdE2zYCoesA4G4BRrU1Jb1wg/640?wx_fmt=png&from=appmsg)

（图片来源：AMD）

据 ComputerBase 报道，AMD 首席技术官 Mark Papermaster 在 ISC 2025 上正式推出了该公司用于 AI 和 HPC 的 Instinct MI355X 加速器——展示了 AI 推理的巨大性能改进，同时也指出新旗舰 GPU 的功耗与 2023 年的前代产品相比几乎翻了一番。

AMD 的 CDNA 4 登场
---------------

  

---

AMD 的 Instinct MI350X 系列 GPU 基于 CDNA 4 架构，该架构除了 FP8 和 FP16 之外，还支持 FP4 和 FP6 精度格式。这些低精度格式在 AI 工作负载（尤其是在推理领域）中的重要性日益提升。AMD 将其 Instinct MI350X 处理器主要定位于推理，这很合理，因为 MI350X 的横向扩展世界规模仍然限制在 8 个 GPU，这削弱了其与 Nvidia Blackwell GPU 相比的竞争力。不过，和硕仍在研发128 路 MI350X 处理器。

AMD 的 Instinct MI350X 系列 AI 和 HPC GPU 包含两种型号：默认的 Instinct MI350X 模块，其功耗为 1000W，设计用于空气冷却；性能更高的 Instinct MI355X，其功耗高达 1400W，主要用于直接液体冷却（尽管 AMD 认为其部分客户将能够将空气冷却与 MI355X 一起使用）。

两款 SKU 均配备 288GB HBM3E 内存，可提供高达 8 TB/s 的带宽，但 MI350X 的最高 FP4/FP6 性能为 18.45 PFLOPS，而 MI355X 的最高 FP4/FP6 性能据称可达到 20.1 PFLOPS。理论上，两款 Instinct MI350X 型号的性能均优于 Nvidia 的 B300 (Blackwell Ultra) GPU，后者的最高 FP4 性能为 15 PFLOPS，不过 AMD 的 MI350X 和 MI355X 在实际应用中的表现如何还有待观察。

第 0 行 - 第 0 单元格

AMD Instinct MI325X GPU

AMD Instinct MI350X GPU

AMD Instinct MI350X 平台 (8x OAM)

AMD Instinct MI355X GPU

AMD Instinct MI355X 平台 (8x OAM)

GPU

Instinct MI325X OAM

Instinct MI350X OAM

8个本能MI350X OAM

Instinct MI355X OAM

8个本能MI355X OAM

GPU架构

互补脱氧核糖核酸 3

互补DNA 4

互补DNA 4

互补DNA 4

互补DNA 4

专用内存大小

256 GB HBM3E

288 GB HBM3E

2.3 TB HBM3E

288 GB HBM3E

2.3 TB HBM3E

内存带宽

6 TB/秒

8 TB/秒

每 OAM 8 TB/s

8 TB/秒

每 OAM 8 TB/s

峰值半精度（FP16）性能

2.61 PFLOPS

4.6 PFLOPS

36.8 PFLOPS

5.03 PFLOPS

40.27 PFLOPS

峰值八位精度（FP8）性能

5.22 PFLOPS

9.228 PFLOPS

72 PFLOPS

10.1 PFLOPS

80.53 PFLOPS

峰值六位精度（FP6）性能

\-

18.45 PFLOPS

148 PFLOPS

20.1 PFLOPS

161.06 PFLOPS

峰值四位精度（FP4）性能

\-

18.45 PFLOPS

148 PFLOPS

20.1 PFLOPS

161.06 PFLOPS

冷却

空气

空气

空气

DLC / 空气

DLC / 空气

典型电路板功率 (TBP)

峰值 1000W

峰值 1000W

每 OAM 峰值 1000W

峰值 1400W

每 OAM 峰值 1400W

与上一代产品相比，MI350X 的 FP8 计算吞吐量约为 9.3 PFLOPS，而速度更快的 MI355X 则为 10.1 PFLOPS，远高于 Instinct MI325X的 2.61/5.22 FP8 FLOPS（启用/禁用结构化稀疏性） ，这代表着显著的性能提升。同时，MI355X 的性能也比 Nvidia 的 B300 高出 0.1 FP8 PFLOPS。

更快的 GPU 即将到来
------------

  

---

佩珀马斯特表示，他相信业界将继续开发更强大的CPU和加速器，使超级计算机在未来大约十年内实现泽塔级性能。然而，这种性能的提升将以功耗的大幅提升为代价，因此，一台提供ZetaFLOPS性能的超级计算机可能消耗500兆瓦的电力——相当于一座核电站发电量的一半。

在 ISC 2025 大会上，AMD 公布的数据显示，顶级超级计算机始终遵循着计算性能大约每 1.2 年翻一番的轨迹。该图表涵盖了从 1990 年至今的性能，展示了系统峰值 GFLOP。早期的增长是由纯 CPU 系统推动的，但从 2005 年左右开始，向异构架构（将 CPU 与 GPU 和加速器混合）的转变占据了主导地位。如今，在 AMD 所谓的“AI 加速时代”，El Capitan 和 Frontier 等系统的性能正在突破 1 ExaFLOP，随着 AI 专用硬件的日益增多，其指数级增长趋势仍在延续。

但性能的提升是以功耗为代价的。为了保持性能增长，内存带宽和功耗调整已成为紧迫的挑战。AMD 的演示文稿指出，GPU 内存带宽必须每两年翻一番以上，才能保持每秒浮点运算次数 (FLOPS) 的带宽比率。这需要增加每个 GPU 的 HBM 堆栈数量，从而导致 GPU 和模块体积更大、功耗更高。

事实上，超级计算机加速器的功耗正在迅速增长。AMD于 2023 年年中推出的 Instinct MI300X峰值功耗为 750W，而本周即将正式发布的 Instinct MI355X 峰值功耗将达到 1,400W。Papermaster 预计 2026 年至 2027 年将出现 1,600W 的加速器，并在本世纪末实现 2,000W 的处理器。相比之下，AMD 的同行 Nvidia 在功耗方面似乎更加雄心勃勃，其 Rubin Ultra GPU 配备四个光罩大小的计算芯片，预计功耗高达 3,600W。

好消息是，除了功耗增加之外，超级计算机和加速器的性能效率也在迅速提升。AMD 在 ISC 2025 主题演讲的另一张幻灯片显示，性能效率从 2010 年的约 3.2 GFLOPS/W 提升到了 Frontier 等百亿亿次级系统问世时的约 52 GFLOPS/W。

展望未来，要保持这种性能扩展速度，需要每2.2年将能源效率翻一番。预计一个泽塔级系统要实现1000倍百亿亿次浮点运算的性能，需要约500兆瓦的电力，才能达到2140 GFLOP/W的效率水平（比现在高出41倍）。如果没有这样的提升，未来的超级计算机可能需要千兆瓦级的能源——相当于一座核电站，这将使其运行成本过高。

AMD 认为，要想在十年后大幅提升超级计算机的性能，不仅需要实现多项架构突破，整个行业也必须跟上计算能力的步伐，以提供足够的内存带宽。不过，在 2030 年代，使用核反应堆为超级计算机提供动力似乎越来越有可能。

tomshardware