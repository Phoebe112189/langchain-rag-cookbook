---
eid: 7014d9b4dc2e
is_stale: false
matched_chains:
- core:NVIDIA
- core:H100
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8H5wcIcAkwiaJFC6LsOnsUlMj0HWuH518HRJcMicqbseIkwEVBE78QkWQ/0?wx_fmt=jpeg)

AMD 在 Top500 上的计算能力现在超过了 Nvidia
===============================

蒂莫西·摩根 蒂莫西·摩根 [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKJmPgRo88XfCJYPyALI3X80iameQKGLjW9Cn5nH7m4iaes2gvoogj8UibvBgIGW9OmOxNfSc5UAYQFg/640?wx_fmt=png&from=appmsg)

本周，亚特兰大 SC24 会议上热议的 11 月份 Top500 超级计算机排名较 5 月份在德国汉堡 ISC24 会议上发布的 6 月份名单有了很大变化，而且正在安装的新机器也有一些有趣的进展。

当然，最大的新闻是，期待已久的“El Capitan”系统由惠普企业公司打造，采用 AMD 的混合 CPU-GPU 计算引擎，现已投入运行，并且不出所料，成为排行榜上新的失败者。而且，它远远领先于美国的竞争对手，以及中国传闻的百亿亿次级机器的规格。

El Capitan 的很大一部分（截至撰写本文时我们还不知道它到底有多大），包括 43,808 台 AMD“Antares-A”Instinct MI300A 设备（根据我们的计算），已经由劳伦斯利弗莫尔国家实验室根据各种基准进行了测试，包括自 1993 年以来用于对超级计算机进行排名的高性能 Linpack 测试。使用 HPL 测试的 El Capitan 部分的峰值理论性能为 2,746.4 petaflops，明显高于我们预期的 2.3 exaflops 到 2.5 exaflops。（当然，这是针对 64 位精度的浮点运算而言的。）HPL 测试的峰值持续性能为 1,742 petaflops，计算效率为 63.4%。这是我们对新加速系统进入市场时所期望的效率水平（我们的标准是 65%），我们预计在 2025 年的后续排名中，El Capitan 将在基准测试中发挥更多的理论容量，因为该系统正在逐步获得劳伦斯利弗莫尔的认可。

提醒一下，MI300A 于 2023 年 12 月与其兄弟 MI300X（具有八个 GPU 芯片组，没有 CPU 内核）一起发布。MI300A 有三个芯片组，总共有二十四个“Genoa”Epyc 内核和六个 Antares GPU 流式多处理器芯片组，运行频率为 1.8 GHz。在 Cray EX 系统中，所有 MI300A 计算引擎都通过 HPE 的“Rosetta”Slingshot 11 以太网互连相互连接。总而言之，在测试的 El Capitan 部分中，GPU 芯片组上有 105 万个 Genoa 内核和略低于 1000 万个流式多处理器。这显然需要管理大量的并发。但这并不疯狂。位于中国无锡国家超级计算中心的神威“太湖之光”超级计算机自 2016 年以来一直位列 Top500 排行榜，至今仍是全球第十五强大的机器（至少在使用 HPL 测试的机器中），总共拥有 1065 万个核心。

在劳伦斯·利弗莫尔 (Lawrence Livermore) 于 SC24 进行简报之后，我们将单独深入研究 El Capitan 机器的架构，并且我们将在这里链接到该故事。

每一份 Top500 榜单都是新旧机器的混合体，随着新机器使用 HPL 进行测试，其所有者提交结果，之前榜单上性能较差的机器将被淘汰，不再是 Top500 的一部分——即使它们仍在使用。此外，美国、欧洲和中国的许多机器并不将 HPC 模拟和建模作为日常工作，但这些机器也被列入榜单，因为公司及其 OEM 合作伙伴想要操纵榜单。通用集群上的 HPL 信息很有趣，但它会扭曲所谓超级计算机的排名。说实话，我们长期以来只将 Top50 机器视为真正的超级计算机，并一直在努力想出一些方法让这个排名更有用。

早在 6 月份，我们就决定只关注榜单上的新进入者，试图以此作为衡量 HPC 领域发展情况的指标。我们将再次对 2024 年 11 月的排名进行细分，看看人们最近购买和测试了什么。有一些有趣的趋势，我们打算从现在开始以这种方式关注这些变化。

根据 2024 年 6 月的排名，Top500 榜单上有 49 台新机器，这些新机器在 64 位浮点精度下的总峰值性能为 1,226.7 petaflops，其中七台新超级计算机（它们确实是执行 HPC 工作的超级计算机）基于 Nvidia 的“Grace”Arm 服务器 CPU 和“Hopper”H100 GPU 加速器，总峰值为 663.7 petaflops，占 2024 年 6 月榜单新增容量的 54.1%。使用 AMD Epyc 处理器与 Nvidia GPU 相结合的系统占新计算能力的另外 8.1%，使用 Intel Xeon 处理器与 Nvidia GPU 相结合的系统占 2023 年 11 月下旬至 2024 年 6 月初安装并使用 HPL 测试的容量的另外 17.5%。另外还有 23 台全 CPU 机器，这些机器在许多 HPC 环境中出于软件兼容性的原因仍然是必需的，但这些机器的总计算量仍然只占所有新 64 位浮点运算的 12.1%。

这次，在 2024 年 11 月的 Top500 排名中，AMD 在增加 HPC 基础容量方面是最大赢家。列表中有 61 台新机器，这里按计算引擎架构排序：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8TeqicDBusqke7gdWVhYTvS1jvZrOOicFksJfRzOMaicec0pGuKBazKxQw/640?wx_fmt=png&from=appmsg)

  

这次，只有 4 台新的 Grace-Hopper 系统，规模相当适中，仅占名单上新机器总峰值性能 5,211.6 petaflops 的 3.8%。

不过，有 25 台新机器在主机上安装了 Intel Xeon CPU，并以 Nvidia GPU 作为卸载引擎，这些机器合计拥有 969.6 petaflops 的计算能力，占榜单上新计算总量的 18.6%。有趣的是，戴尔为自己制造了一台 5.3 petaflops 的机器，绰号“钢铁侠”，将 AMD Instinct MI300A 加速器与 Intel Xeon CPU 配对。(_为什么？_ ) 还有 11 台机器拥有支持 Nvidia GPU 加速器的 AMD Epyc CPU 主机，峰值性能总计为 247.7 petaflops。合并后的 Nvidia GPU 机器占 2024 年 11 月 Top500 榜单新增总计算量的 39%。

这次，El Capitan 及其四款基于 MI300A 混合计算引擎的小型同类产品完全击败了 Nvidia，FP64 性能达到 3,134.6 千万亿次浮点运算，占总计算量的 60.1%，是当前 Top500 榜单中首次亮相的机型。这在很大程度上要归功于意大利 Eni SpA 安装的 HPC6 机器（我们在 1 月份写过这台机器），它基本上是安装在美国橡树岭国家实验室的“Frontier”超级计算机的小型克隆版，11 月榜单中又增加了 619.3 千万亿次浮点运算，这是两台基于 AMD CPU 和 AMD MI250X GPU 的机器的功力。

总而言之，AMD GPU 为 2024 年 11 月的排名贡献了 72.1% 的新增性能。

现在，让我们将目光放宽到 11 月份的完整 Top500 榜单，并查看榜单中所有 209 个加速系统。看看这个漂亮的树形图中是如何细分的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8MzvbicQibEBDKx8rUc3fD7AiczNpiacMY4PXmlZXwVoZzhAwTvV7Wq2zrA/640?wx_fmt=png&from=appmsg)

上图中的框大小代表 HPL 的总体持续表现。

左上角的绿色区域以 El Capitan 和 Frontier 为基准，包括所有使用 AMD CPU 和 GPU 组合的机器。Nvidia Grace-Hopper 机器位于右上方，使用各种 Nvidia GPU 的机器位于蓝色、灰色和红色框中；Intel GPU 机器（少数）位于右下方的青色中，焦橙色机器是仅使用 CPU 的系统。

只是为了好玩，我们根据加速器类型和总系统数量、峰值每秒万亿次浮点运算次数以及按架构划分的总核心数对列表中的 209 台加速机器进行了排序。请看下面：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8mrQm8ia9iaeprwNdX3IbdDBqZhI6FKryjvaYYjuUo16NcI7ksCMPP7Tw/640?wx_fmt=png&from=appmsg)

目前，使用英特尔“Ponte Vecchio”Max GPU 加速器的机器仅占 4 个系统（500 台中的 1.9%），但占峰值性能的 14%，其中绝大部分来自安装在阿贡国家实验室的“Aurora”系统。

有 183 台机器在任何主机上使用 Nvidia GPU，它们占 2024 年 11 月列表中已安装加速机器的 87.6%，但仅占 FP64 精度总峰值容量的 40.3%。有 19 台机器使用 AMD GPU 进行大部分计算，这仅占加速机器的 9.1%。但这占 FP64 总峰值容量的 44.9%。得益于 El Capitan、Frontier、HPC6 和其他 16 台机器，AMD 现在在 Top500 榜单上在这方面击败了 Nvidia。

如果你查看列表中的所有 500 台机器，加速系统占 2024 年 11 月列表中机器总数的 41.8%，总计 17,705 千万亿次浮点运算的 83.4%，以及总核心数 1.286 亿个加上流式多处理器的 55.4%。

### 放眼更广泛的趋势

突破百亿亿次级障碍比很多人想象的要困难得多，这主要是由于预算和功耗的限制，而不是任何潜在的技术问题。中国的百亿亿次级机器——“天河三号”和“海洋之光”——尚未向 Top500 组织者提交正式的 HPL 性能结果，因此没有排名，但它们表明，如果您不关心使用了多少电力或机器的成本，那么几年前在现场使用百亿亿次级机器不仅是可能的，而且已经做到了。（一年前我们最好的猜测是天河三号的峰值 FP64 性能为 2.05 百亿亿次浮点运算，而海洋之光的峰值为 1.5 百亿亿次浮点运算。）

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8HmgfynOg2IGzKYQIn8kEboR3S0qCrLFcIIjAyMgeW8pkEzK3TTLibqw/640?wx_fmt=png&from=appmsg)

Top500 榜单的末尾确实很难跟上我们过去对 HPC 系统所预期的对数图，而且我们也没有理由相信，未来 10 百亿亿次浮点运算和更大的机器（如果它们实现的话）会拉高同类平均水平。如果我们想回到对数曲线上，机器必须变得更便宜，而即使每单位性能的成本不断下降，它们的价格也在不断上涨。

这一次，要进入 Top500，需要一台在 HPL 基准测试中至少有 2.31 千万亿次浮点运算的机器。进入 Top100 的机器是 12.8 千万亿次浮点运算。有趣的是，名单上的总体 HPL 性能为 11.72 百亿亿次浮点运算，高于 2024 年 6 月的 8.21 百亿亿次浮点运算、2023 年 11 月的 7.01 百亿亿次浮点运算和 2023 年 6 月的 5.24 百亿亿次浮点运算。这些大型机器正在提高总体性能，但较小的 HPC 中心增加容量的速度不够快，无法在名单上的五百台机器上每两年翻一番。这可能与云端 HPC 的兴起相吻合，也可能不相吻合。如果没有来自云构建者的一些数据，很难说。