# 同封光学（CPO）— 英伟达的下一个重要突破？ --- Co-Packaged Optics (CPO) – The Next Big Thing for Nvidia?

globaltechresearch.substack.com/p/co-packaged-optics-cpo-the-next-big

AYZ

October 20, 2024

Disclaimer: This newsletter’s content aims to provide readers with the latest technology trends and changes in the industry, and should not be construed as business or financial advice. You should always do your own research before making any investment decisions. Please see the About page for more details.

免责声明：本通讯的内容旨在向读者提供最新的技术趋势和行业变动，不应被视为商业或金融建议。在做出任何投资决策之前，您应始终自行进行研究。更多详情请参见“关于"页面。

In the previous article that I wrote back in July this year (The Bonder War – An update on ASMPT (522 HK)，BESI (BESI NA), Shibaura (6590 JP), Tazmo (6266 JP) and other advanced packaging equipment players), I mentioned that NVIDIA's next-generation CPO product would use a hybrid bonding process. Recently, there has been increasing interest in NVIDIA's CPO adoption, so today I will talk about NVIDIA's next-generation CPO product. 在我今年七月写的上一篇文章（《键合机之战 —— 关于 ASMPT (522 HK)、BESI (BESI NA)、 柴浦（6590 JP）、Tazmo（6266 JP）及其他先进封装设备厂商的更新》）中，我提到英伟达 下一代 CPO 产品将采用混合键合工艺。最近市场上对英伟达采纳 CPO 的兴趣日益浓厚，所以 今天我将谈谈英伟达的下一代 CPO 产品。

We know that as SerDes speed increases, the traditional solution of pluggable optical modules will have higher signal loss due to the use of multiple copper channels and longer distances to the chip (as shown in the figure below). Therefore, moving the placement of optical modules is the next-generation solution proposed by the industry. This involves integrating several optical modules into more compact optical engines and packaging them together with compute chips, which is the concept of Co-Packaged Optics (CPO).

我们知道，随着 SerDes 速率的提高，传统的可插拔光模块方案由于需要经过多段铜通道并距离芯片更远（如下图所示），会导致更高的信号损耗。因此，将光模块的放置位置前移是业界提出的下一代解决方案。这涉及将若干光模块集成到更紧凑的光引擎中，并与计算芯片一同封装，这就是协同封装光学（Co-Packaged Optics，CPO）的概念。

# Serdes Migrationto 20oGbps Limits Electrical I/O Reach

![](images/2fb36648f4d26dac7faa2e220cdd5891bd663e4bfd3c2c99c37b56aef885b079.jpg)

Here, I want to first clarify a common misunderstanding by the market. NVIDIA’s first CPO product, set to be released next year, is not a CPO rack system (as shown below) that is highly anticipated by some people, but rather an Infiniband (IB) switch.

在这里，我想先澄清市场上的一个常见误解。英伟达首款 CPO 产品（计划于明年发布）并不是一些人高度期待的那种 CPO 机架系统（如下图所示），而是一款 Infiniband（IB）交换机。

# SYSTEM CONCEPT

![](images/3ff21b8f91e2f3e95dfc4d644bc62394ca81182101a599053382f29b472484f6.jpg)

![](images/e2540dbe7943a322559b3c910e8cb6bd4a944b03928904c79a962715e1372525.jpg)

According to NVIDIA's latest product roadmap (see the switch section in the bottom row of the table below), the company plans to launch the Quantum 3400 X800 IB switch in Q4 2024. The traditional pluggable optical module version of this switch will begin mass production at the end of this year. In addition, what is not shown in the diagram below is that there is also a hidden

CPO version of this IB switch planned, which will begin mass production in Q3 2025. This will be NVIDIA's first mass-produced CPO product. Development on this CPO version of Quantum 3400 X800 IB switch began in late last year, and it has already been demonstrated to customers, so its market launch is pretty certain. After the IB switch, NVIDIA also plans to launch a CPO version of the Spectrum 5 X800 Ethernet switch in 2026.

根据英伟达最新的产品路线图（见下表底行的交换机部分），公司计划在 2024 年第四季度推出Quantum 3400 X800 IB 交换机。该交换机的传统可插拔光模块版本将于今年年底开始量产。另外，下图未显示的是，还计划有该 IB 交换机的一个隐藏 CPO 版本，预计将于 2025 年第三季度开始量产。这将是英伟达的首款量产 CPO 产品。Quantum 3400 X800 IB 交换机的 CPO 版本开发始于去年底，且已向客户演示过，因此其上市基本是确定的。在 IB 交换机之后，英伟达还计划在 2026 年推出 Spectrum 5 X800 以太网交换机的 CPO 版本。

![](images/21f09af7ca50d954cbbea158696f460262f12d3cfcbe7413af4b8d69a9b1530a.jpg)  
NVIDIA PRODUCTROADMAP UPDATE

Now let’s take a closer look at the appearance of this CPO version of Quantum 3400 X800 IB switch: It is a 4U-height switch with six rows of 24 MPO (Multi-fiber Push On, a standardized optical fiber connector) ports per row. Each port supports 800G, so totalling 144 800G ports. Additionally, the switch has 18 external pluggable laser light source modules (ELS modules) on the lower left side of the panel, and the lower right side of the panel includes debug ports, serial ports, and LED indicators (see the first diagram below). It is designed as a fully liquid-cooled system, with the power supply located in the central rear of the back panel and cold water inlet and hot water outlet pipes on the sides (see the second diagram below, the blue section represents the cold water inlet, and the red section represents the hot water outlet).

现在让我们更近一步看看这款 CPO 版本的 Quantum 3400 X800 IB 交换机的外观：它是一台4U 高的交换机，面板上每行有六排、每排 24 个 MPO（Multi-fiber Push On，一种标准化的光纤连接器）端口。每个端口支持 800G，因此总计 144 个 800G 端口。此外，面板左下侧有 18

个外置可插拔激光光源模块（ELS 模块），面板右下侧则包含调试端口、串口和 LED 指示灯（见下方第一个示意图）。它被设计为全液冷系统，电源位于后面板中央后方，冷水入口和热水出口管道位于两侧（见下方第二个示意图，蓝色部分表示冷水入口，红色部分表示热水出口）。

![](images/80d779d0c8901a142311264ceb63773414facbb1b651ed7c6293e3799e88d98c.jpg)

![](images/909c327e483f31946edfe6cc9f6aae24a5863b8bbea75754d1f4ba54db45f267.jpg)

Next, let me introduce the internal structure of this CPO version of Quantum 3400 X800 IB switch:

接下来，让我介绍一下这款用于 Quantum 3400 X800 IB 交换机的 CPO 版本的内部结构：

The Quantum 3400 CPO switch （Codename: Taipan）features four 28.8T switch chips （Codename: Gigoran）, providing a total switching capacity of 115.2T. Each switch chip adopts a chiplet architecture consisting of six small chips（Codename: Bantha）, and each small chip contains three optical engines（Codename: Sagitta）. Each optical engine has a switching capacity of 1.6T, so the total switching capacity of a single large switch chip is 1.6T ×

$3 \times 6 = 2 8 . 8  { \mathsf { T } } .$ . The entire chiplet package size is $1 2 0 \mathrm { m m } \times 1 2 0 \mathrm { m m }$ , surrounded by 18 1.6T optical engines that connect to optical fibers via fiber array units (FAU). Each optical engine contains 8 optical waveguide channels, each precisely coupled to an optical fiber. Two 28.8T switch chips are placed on a single PCB, and each switch includes two stacked PCBs (four switch chips in total) to optimize space usage.

Quantum 3400 CPO 交换机（代号：Taipan）配备了四个 28.8T 交换芯片（代号：Gigoran）总交换容量为 115.2T。每个交换芯片采用由六个小芯片（代号：Bantha）组成的 chiplet 架构，每个小芯片包含三个光引擎（代号：Sagitta）。每个光引擎的交换容量为 1.6T，因此单个大交换芯片的总交换容量为 $1 . 6 \mathsf { T } \times 3 \times 6 = 2 8 . 8 \mathsf { T }$ 。整个 chiplet 封装尺寸为 120mm $\widehat { \mathbf { x } }$ 120mm，周围布置有 18 个 1.6T 光引擎，通过光纤阵列单元（FAU）与光纤连接。每个光引擎包含 8 条光波导通道，每条通道都与一根光纤精确耦合。两个 28.8T 交换芯片被放置在同一块 PCB 上，每个交换机包含两层堆叠的 PCB（共四个交换芯片），以优化空间使用。

However, the four switch chips do not communicate directly with each other. Instead, they use multi-plane topology in the switch architecture. In multi-plane technology, each external optical fiber entering from the MPO port is split into four paths by fiber shuffle box and then connected to four different switch chips (i.e., four independent switching planes), which divides the data signal into the smallest unit. This architecture allows multiple independent switch planes to operate simultaneously (hence the name multi-plane) and the data is eventually aggregated at the CX8 network card end.

然而，这四个交换芯片并不直接相互通信。相反，它们在交换架构中采用多平面拓扑。在多平面技术中，从 MPO 端口进入的每根外部光纤先由光纤重排盒分为四条路径，然后分别连接到四个不同的交换芯片（即四个独立的交换平面），将数据信号划分为最小单元。该架构允许多个独立的交换平面同时工作（因此称为多平面），数据最终在 CX8 网卡端汇聚。

In other words, NVIDIA’s CX8 network card splits the data into four parts, each part is processed and forwarded by a different switch chip, without the need for an additional coordination mechanism, since each data sub-stream is handled independently and merged at the network card end. Compared to the single-chip architecture of traditional switches, this multi-plane architecture can effectively expand the number of ports a single-layer network device can support.

换句话说，NVIDIA的 CX8 网卡将数据分成四部分，每一部分由不同的交换芯片处理并转发，无需额外的协调机制，因为每个数据子流独立处理并在网卡端合并。与传统交换机的单芯片架构相比，这种多平面架构可以有效扩展单层网络设备所能支持的端口数量。

Inside the CPO switch, the CW laser in the ELS module transmits the signal directly to the fiber array through passive lens and thin-film filter, and then pulls it to the MPO ports on the switch panel (as shown in the diagram). This method functions as a relay between two fibers, directly transmitting the signal. In the upper half of the diagram, we can see the current solution used by NVIDIA’s CPO switch, where the switch chip and optical engine are packaged on the same substrate. In the next generation, NVIDIA will use the lower half of the diagram’s solution, placing the switch chip and optical engine on the same interposer to achieve wafer-level CPO (i.e. CoW).

在 CPO 交换机内部，ELS 模块中的 CW 激光通过被动透镜和薄膜滤光片将信号直接传输到光纤阵列，然后将其引到交换机面板上的 MPO 端口（如图所示）。这种方法起到两根光纤之间的中

继作用，直接传输信号。在图的上半部分，我们可以看到 NVIDIA现有 CPO 交换机所采用的方案，即交换芯片和光学引擎封装在同一基板上。在下一代中，NVIDIA将采用图下半部分的方案，将交换芯片和光学引擎放在同一中介板上，以实现晶圆级 CPO（即 CoW）。

![](images/de2f33e71c860699179c08dc179595f865d5767b2e49fa534734e268f416ca26.jpg)

The so-called optical engines can be regarded as integrated optical modules. By packaging optical modules into an optical engine, multiple traditional optical modules (such as four or eight) can be physically integrated into a single engine. These engines, packaged together with the switch chip on the same substrate (or in the future on the same interposer), transmit the optical-electrical converted signal directly to the vicinity of the switch chip. This reduces the required physical space and increases integration density of the switch. In my previous article (The Bonder War – An update on ASMPT (522 HK)，BESI (BESI NA), Shibaura (6590 JP), Tazmo (6266 JP) and other advanced packaging equipment players), I showed a concept diagram of TSMC's optical engine:

所谓的光学引擎可以被视为集成光模块。通过将光模块封装到光学引擎中，多个传统光模块（例如四个或八个）可以物理集成到单个引擎中。这些引擎与交换芯片一起封装在同一基板上（或未来在同一中介层上），将光电转换后的信号直接传输到交换芯片的附近。这减少了所需的物理空间并提高了交换机的集成密度。在我之前的文章（The Bonder War – An update on ASMPT(522 HK)，BESI (BESI NA), Shibaura (6590 JP), Tazmo (6266 JP) and other advancedpackaging equipment players）中，我展示了台积电光学引擎的概念图：

![](images/d3bb3b1bef2e8d9ac9e63abfa13acdf8f24e7fb4a3069cdad2f7e7cb5bf0800b.jpg)

![](images/e02dc6badfd912857f105584b13b7f245e581a209132ff2d14dda6036f723c5d.jpg)

Now we know that each switch chip inside NVIDIA’s Q3400 X800 CPO switch has a capacity of 28.8T, while each incoming optical fiber supports 200G (i.e. 0.2T). Hence, a single switch chip requires $2 8 . 8 / 0 . 2 = 1 4 4$ channels. Each optical engine handles 8 channels, so each switch chip needs to be paired with $1 4 4 / 8 = 1 8$ optical engines.

现在我们知道，NVIDIA 的 Q3400 X800 CPO 交换机内的每个交换芯片容量为 28.8T，而每根入线光纤支持 200G（即 0.2T）。因此，单个交换芯片需要 $2 8 . 8 / 0 . 2 = 1 4 4$ 条通道。每个光引擎处理 8 条通道，所以每个交换芯片需要配对 $1 4 4 / 8 = 1 8$ 个光引擎。

Last but not least, let’s take a look at the suppliers of the key components of this NVIDIA’s CPO switch and their respective content value:

最后但同样重要的是，让我们来看看这款 NVIDIA CPO 交换机关键组件的供应商及其各自的内容价值：

Substack now supports friends referral programme. If you enjoy my newsletter, it would mean the world to me if you could invite friends to subscribe and read with us. When you use the “Share” button or the “Refer a friend” link below, you’ll get credit for any new subscribers.

Simply send the link in a text, email, or share it on social media with friends:

Substack 现在支持朋友推荐计划。 如果你喜欢我的简报， 若你能邀请朋友订阅并与我们一起阅读，对我意义重大。当你使用下面的“分享"按钮或“推荐朋友"链接时，任何新的订阅者都会记在你的名下。只需通过短信、电子邮件发送该链接，或在社交媒体上与朋友分享即可：

When more friends use your referral link to subscribe, you’ll receive special benefits:

当更多朋友使用您的推荐链接订阅时，您将获得特别福利：

- 5 referrals for a free 3-month compensation   
- 5 个推荐可获免费 3 个月补偿   
- 10 referrals for a free half-year compensation   
- 10 个推荐可获免费半年补偿   
- 20 referrals for a free full-year compensation   
- 20 个推荐可获免费 一年补偿

From the inside to outside:

由内到外：

The EIC and PIC packaging in the CPO switch is exclusively handled by TSMC (2330 TT) using hybrid bonding.

该 CPO 交换机中的 EIC 和 PIC 封装由台积电（2330 TT）独家采用混合键合工艺完成。

The FAU assembly was initially handled by Tianfu Communications (300394 CH) for the Quantum 3400 InfiniBand switch, but Corning (GLW US) and Senko will join for the Spectrum 5/6 Ethernet switches.

FAU 装配最初由天孚通信（300394 CH）负责，用于 Quantum 3400 InfiniBand 交换机，但康宁（Corning，GLW US）和千住（Senko）将加入用于 Spectrum 5/6 以太网交换机。

Similarly, the optical engine socket in the Quantum 3400 InfiniBand switch is supplied by Tianfu Communications (300394 CH), while the Spectrum 5/6 Ethernet switches use pluggable connectors from Corning (GLW US) and Senko.

类似地，Quantum 3400 InfiniBand 交换机中的光学引擎插座由天孚通信（300394 CH）提供，而 Spectrum 5/6 以太网交换机则使用康宁（GLW US）和森科的可插拔连接器。

The optical engine packaging $( \mathsf { E } | \mathsf { C } + \mathsf { P } | \mathsf { C } + \mathsf { F } \mathsf { A } \mathsf { U } )$ was handled by Fabrinet (FN US).

光学引擎封装（ $\mathsf { E l C } + \mathsf { P l C } + \mathsf { F A U } ,$ ）由富士康精密（Fabrinet，FN US）负责。

The switch chip $^ +$ optical engine packaging was initially assembled by Amkor (AMKR US) for the Quantum 3400 InfiniBand switch, then transferred to TSMC (2330 TT) for the Spectrum 5/6 Ethernet switch.

交换机芯片 $^ +$ 光学引擎封装最初由安靠（Amkor，AMKR US）为 Quantum 3400

InfiniBand 交换机组装，随后在 Spectrum 5/6 以太网交换机上转由台积电（2330 TT）负责。

The substrate used in the package is exclusively supplied by Unimicron (3037 TT).

封装中使用的基板由景硕（Unimicron，3037 TT）独家供应。

The MPO fiber and connectors are solely supplied by Corning (GLW US), with subcontracting to T&S Communications (300570 CH).

MPO 光纤和连接器仅由康宁（Corning，GLW US）供应，分包给 T&S Communications（300570 CH）。

The shuffle box is exclusively supplied by T&S Communications (300570 CH).

shuffle 盒仅由 T&S Communications（300570 CH）独家供应。

The CW laser chips in the ELS (external laser source) are exclusively supplied by

Lumentum (LITE US), with module assembly handled by Fabrinet (FN US) and ONET.

ELS（外部激光源）中的连续波激光芯片由 Lumentum（LITE US）独家供应，模块组装由 Fabrinet（FN US）和 ONET 负责。

Now, let’s discuss the content value estimates for key components:

现在，让我们来讨论关键组件的内容价值估算：

The four 28.8T switch chips in the Quantum 3400 CPO switch have an ASP of approximately $\$ 3,000$ each, totaling $\$ 3,000\times4=\$ 12,000$ .

Quantum 3400 CPO 交换机中的四个 28.8T 交换芯片单价（ASP）约为每个 $3,000，总

计 $\$ 3,000\times4=\$ \mathbb { 12},000$

The 16-lane FAUs used in the Quantum 3400 CPO switch have an ASP of approximately $\$ 50$ each, with 72 FAUs per switch, totaling $\$ 50\times72=\$ 53,600$ .

Quantum 3400 CPO 交换机中使用的 16 通道 FAU 单价约为每个 $\$ 50$ ，每台交换机有 72个 FAU，总计 $\$ 50\times72=93,600$ 。

Each 1.6T optical engine has an ASP of approximately $\$ 500$ , with 72 per switch, totaling $\$ 500\times72=456,000$ .

每个 1.6T 光引擎单价约为 $\$ 500$ ，每台交换机有 72 个，总计 $\$ 500\times72=\ S 36,000$

Each MPO connector and fiber has an ASP of approximately $\$ 50$ , with 144 MPO ports per switch, totaling $\$ 50\times 144=37,200$ .

每个 MPO 连接器和光纤单价约为 $\$ 50$ ，每台交换机有 144 个 MPO 端口，总计 $\$ 50\times$ 144 $\yen 900$ 。

The shuffle box used in Quantum 3400 CPO switch is a large shuffle box with 16 slots, each capable of connecting up to 16 MPOs, for a total value of approximately $\$ 3,000$ . Quantum 3400 CPO 交换机中使用的分光箱是一个大型分光箱，具有 16 个插槽，每个插 槽最多可连接 16 个 MPO，总价值约为 3,000 美元。   
A 300mW CWDFB chip has an ASP of approximately $\$ 30$ , with 8 chips per 800G CWlaser, totaling $\$ 30\times8=\$ 240$ per laser. With 18 CW lasers per Quantum 3400 CPOswitch, the total CW laser chip content value is $\$ 240\times 18=\$ 4,320$ .一颗 300mW CWDFB 芯片的平均售价约为片，因此每个激光器的芯片总价为 30 美元 $\times 8 = 2 4 0$ 每个 800G CW 激光器使用 8 颗芯  美元。每台 Quantum 3400 CPO 交换机有 18 个 CW 激光器，因此 CW 激光芯片的总价值为 240 美元 $\yen 123,456$ 美元。  
The ASP of an ELS module is approximately $\$ 1,000$ , with 18 per switch, totaling $\$ 1,000$ $1 8 = \$ 1 8,000$ ELS 模块的平均售价约为 1,000 美元，每台交换机有 18 个，因此总计为 1,000 美元 $\times 1 8$ = 18,000 美元。

Substack now supports friends referral programme. If you enjoy my newsletter, it would mean the world to me if you could invite friends to subscribe and read with us. When you use the “Share” button or the “Refer a friend” link below, you’ll get credit for any new subscribers.

Simply send the link in a text, email, or share it on social media with friends:

Substack 现在支持朋友推荐计划 如果你喜欢我的简报 若你能邀请朋友订阅并与我们一起阅读，对我意义重大。当你使用下面的“分享"按钮或“推荐朋友"链接时，任何新的订阅者都会记在你的名下。只需通过短信、电子邮件发送该链接，或在社交媒体上与朋友分享即可：

When more friends use your referral link to subscribe, you’ll receive special benefits:当更多朋友使用您的推荐链接订阅时，您将获得特别福利：

- 5 referrals for a free 3-month compensation   
- 5 个推荐可获免费 3 个月补偿   
- 10 referrals for a free half-year compensation   
- 10 个推荐可获免费半年补偿   
- 20 referrals for a free full-year compensation   
- 20 个推荐可获免费一年补偿

![](images/4d0b2e865dd06d25924a9c781c4cfb0c38506225c732cdc540c29bced16cd379.jpg)

# Recommend Global Technology Research to your readers 向您的读者推荐 Global Technology Research

GTR