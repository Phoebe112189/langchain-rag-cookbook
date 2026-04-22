(1) 共封装光学（CPO）——NVIDIA 的下一个大事（2）？ ---  
(1) Co-Packaged Optics (CPO) – The Next Big Thing for NVIDIA (2)?

目 substack.com/home/post/p-186603237

Substack

![](images/7474eaccff7dbe090dc5b985c074a3782faa7b1c2f7d200bdbbfb9e05637d6d9.jpg)

Disclaimer: This newsletter’s content aims to provide readers with the latest technology trends and changes in the industry, and should not be construed as business or financial advice. You should always do your own research before making any investment decisions. Please see the About page for more details.

免责声明：本通讯的内容旨在向读者提供最新的技术趋势和行业变动，不应被视为商业或金融建议。在做出任何投资决策之前，您应始终自行进行研究。更多详情请参见“关于"页面。

I first published an article on NVIDIA Co-Packaged Optics (CPO) about two years ago (Co-Packaged Optics (CPO) – The Next Big Thing for Nvidia (NVDA US)?). Since then, although NVIDIA officially announced its CPO switch product portfolio at last year’s GTC conference in March (NVIDIA Announces Spectrum-X Photonics, Co-Packaged Optics Networking Switches to Scale AI Factories to Millions of GPUs), the market did not see any further major developments from the company in the CPO field over the following one year. It was only recently that investor discussion about NVIDIA using CPO switches in its upcoming Rubin Ultra racks heated up again. Therefore, today I will introduce the so-called NVIDIA’s “Scale-Up CPO” design solution to readers.

大约两年前我第一次发表了一篇关于英伟达（NVIDIA）同封光学（Co-Packaged Optics，CPO）的文章（Co-Packaged Optics (CPO) – The Next Big Thing for Nvidia (NVDA US)?）。此后，尽管英伟达在去年的 GTC 大会（3 月）上正式发布了其 CPO 交换机产品组合（NVIDIA

Announces Spectrum-X Photonics, Co-Packaged Optics Networking Switches to Scale AIFactories to Millions of GPUs），市场在随后一年的时间里并未看到该公司在 CPO 领域有任何进一步的重大进展。直到最近，关于英伟达在其即将推出的 Rubin Ultra 机架中使用 CPO 交换机的投资者讨论才再次升温。因此，今天我将向读者介绍所谓英伟达的“Scale-Up CPO”设计方案。

# Nvidia Co-Packaged Optics-Based Switches:

# Nvidia 基于同封光学的交换机：

As I mentioned in the article on NVIDIA CPO two years ago, NVIDIA’s ultimate vision is to build AI server racks with OIO (Optical Input/Output) all-optical interconnects, that is, to co-package every GPU chip and switch chip within the rack with optical engines, turning them all into optical ports, and then interconnecting them via optical fiber, thereby directly eliminating the intermediate optical–electrical conversion steps (see figure below):

正如我在两年前关于 NVIDIA CPO 的文章中提到的，NVIDIA的终极愿景是构建具有 OIO（光学输入/输出）全光互连的 AI 服务器机架，也就是说，将机架内的每个 GPU 芯片和交换芯片与光学引擎共同封装，使它们全部成为光学端口，然后通过光纤将它们互连，从而直接消除中间的光电转换步骤（见下图）：

![](images/0131ee93fdfe215bfaa06aa8d812e0358beea6d3f582c376862e000817f29688.jpg)  
SYSTEMCONCEPT

![](images/60af89e46aa89e063a78ab3d9aa7f43812f8b41159106c77f4778e161b906cc8.jpg)

Of course, from an actual engineering implementation perspective, it is quite difficult to achieve this OIO rack design in one step. Therefore, NVIDIA has chosen a gradual approach: First, it launched CPO switches for Scale-Out network last year. The second step is to begin adopting CPO switches in the NVSwitch trays of the Scale-Up network. The final step is to adopt CPO packaging on its GPGPU chips, ultimately achieving OIO AI server racks.

当然，从实际工程实现的角度来看，要一步到位实现这种 OIO 机架设计是相当困难的。因此，英伟达选择了渐进式的路径：首先，它在去年为 Scale-Out 网络推出了 CPO 交换机。第二步是在 Scale-Up 网络的 NVSwitch 托盘中开始采用 CPO 交换机。最后一步是在其通用 GPU 芯片上采用 CPO 封装，最终实现 OIO 人工智能服务器机架。

Next I will briefly introduce NVIDIA’s recently proposed CPO solution (see figure below):接下来我将简要介绍英伟达最近提出的 CPO 方案（见下图）：

![](images/0b331cc3922c3b596168ebbfd6d4cc160d4481ea88eae26c1534c1bb6d6d51ca.jpg)  
Rubin Ultra-NVL576 2027

As shown in the figure above, the CPO solution’s Rubin Ultra racks will adopt an NVL72 x 2 configuration. Each individual rack will still retain the existing NVL72 rack design in which compute trays and NVSwitch trays are connected via cable cartridges. Then, the NVSwitch trays of two adjacent cabinets are interconnected via CPO and optical fiber, forming Rubin contains four GPU dies.

如上图所示，CPO 方案的 Rubin Ultra 机柜将采用 ${ \mathsf { N V L 7 2 } } \times 2$ 的配置。每个单独机柜仍将保留现有的 NVL72 机柜设计，其中计算托盘与 NVSwitch 托盘通过电缆盒连接。然后，两个相邻机柜的 NVSwitch 托盘通过 CPO 和光纤互连，形成具有 144 块 GPGPU 卡（或 576 个 GPUdie）的 Rubin Ultra 机柜，其中每个 Rubin Ultra GPGPU 包含四个 GPU die。

Based on my supply chain research, the NVSwitch chips in the CPO solution will be a modified version of the Quantum X800 CPO switch chip released by NVIDIA last year. Each NVSwitch chip is co-packaged with 4.5 units of 3.2T optical engines (the reason it is four and a half is that one of the optical engines has its bandwidth shared with an adjacent NVSwitch chip). Each NVSwitch tray contains 6 CPO NVSwitch chips. Every 3 NVSwitch chips are placed on one PCB, and each tray contains 2 PCBs carrying NVSwitch chips, which are stacked on top of each other. From this, we can calculate that a single NVSwitch chip has a switching capacity of $3 . 2 \mathsf { T } \times 4 . 5 = 1 4 . 4 \mathsf { T } .$ , while one NVSwitch tray has a switching capacity of $1 4 . 4 7 \times 6 = 8 6 . 4 7$ . 根据我的供应链调研，CPO 方案中的 NVSwitch 芯片将是 NVIDIA 去年发布的 Quantum X800 CPO 交换芯片的修改版本。每颗 NVSwitch 芯片与 4.5 个 3.2T 光引擎共同封装（之所以是四个 半，是因为其中一个光引擎的带宽与相邻的 NVSwitch 芯片共享）。每个 NVSwitch 托盘包含 6

颗 CPO NVSwitch 芯片。每 3 颗 NVSwitch 芯片放置在一块 PCB 上，每个托盘有 2 块承载NVSwitch 芯片的 PCB，且两块 PCB 叠放在一起。由此我们可以计算出单颗 NVSwitch 芯片的交换能力为 $3 . 2 7 \times 4 . 5 = 1 4 . 4 7$ ，而一个 NVSwitch 托盘的交换能力为 $1 4 . 4 7 \times 6 = 8 6 . 4 7$ 。

We know that the per-GPU card bandwidth of Rubin Ultra GPGPU will be upgraded to 28.8 Tb/s uni-direction, so the total bandwidth of the entire Rubin Ultra racks is 28.8 Tb x 144 = 4147.2T. Based on my supply chain research, the communication between NVSwitch trays is designed with a 2:1 convergence ratio (as the data exchange volume between NVSwitch trays of two adjacent racks is not that large). From this, we can calculate that the entire Rubin Ultra racks require a total of 4147.2T / 2 / 14.4T = 144 CPO NVSwitch chips, 144 / $6 = 2 4$ NVSwitch trays (with 12 rows of NVSwitch trays placed in each rack), and 144 x 4.5 = 648 optical engines (see table below):

我们知道 Rubin Ultra GPGPU 的每张 GPU 卡带宽将升级到 28.8 Tb/s 单向，因此整个 RubinUltra 机架的总带宽为 28.8 Tb × 144 = 4147.2T。根据我的供应链调研，NVSwitch 托盘之间的通信设计为 2:1 的汇聚比（因为相邻两个机架的 NVSwitch 托盘之间的数据交换量并不大）。由此我们可以计算出整个 Rubin Ultra 机架共需 $4 1 4 7 . 2 7 / 2 / 1 4 . 4 7 = 1 4 4$ 个 CPO NVSwitch 芯片，144 / 6 = 24 个 NVSwitch 托盘（每个机架放置 12 行 NVSwitch 托盘），以及 $1 4 4 \times 4 . 5 =$ 648 个光引擎（见下表）：

# Rubin UItra CPO Rack

#of GPUs 144

Rubin Ultra BW 28.8 Tb/s, Uni-Direction

Total Rack BW 4147.2 Tb/s

Converg Ratio 2:1

OE BW 3.2Tb/

# of OEs/ NVSwitch 手和海外梁行

NVSwitch BW 14.4 Tb/s

#of NVSwitche/tray 6

NVSwitches tray BW 86.4 Tb/s

#of OEs/rack 648

# of NVSwitches /rack 144

NVSwitches tray / rack 24

In addition, the backend Scale-Out network of Rubin Ultra racks will also adopt CPO. Specifically, each CX10 NIC in the compute tray is co-packaged with a 3.2T optical engine, and then connect externally via optical fiber to NVIDIA’s Scale-Out CPO switches (such as the

Quantum-X or Spectrum-X series CPO switches). Each compute tray contains 4 CX10 NICs for Scale-Out network (paired with 4 Rubin Ultra GPGPUs), so the entire Rubin Ultra racks have 144 CPO CX10 NICs and 3.2T optical engines co-packaged with them. In summary, in the CPO-version of Rubin Ultra racks, the ratio of optical engines to GPGPUs is (648 OEs for Scale-Up $^ +$ 144 OEs for Scale-Out) / 144 GPUs = 5.5 : 1.

此外，Rubin Ultra 机架的后端扩展（Scale-Out）网络也将采用 CPO。具体来说，每个计算托盘中的 CX10 网卡与一个 3.2T 光学引擎共同封装，然后通过光纤外部连接到 NVIDIA 的扩展CPO 交换机（例如 Quantum-X 或 Spectrum-X 系列 CPO 交换机）。每个计算托盘包含 4 块用于扩展网络的 CX10 网卡（与 4 块 Rubin Ultra GPGPU 配对），因此整个 Rubin Ultra 机架共有 144 块 CPO CX10 网卡及与之共同封装的 3.2T 光学引擎。总之，在 CPO 版本的 RubinUltra 机架中，光学引擎与 GPGPU 的比率为（用于 Scale-Up 的 648 个 OE $^ +$ 用于 Scale-Out的 144 个 OE）/ 144 块 $\mathsf { G P U } = 5 . 5 : 1$ 。

At this point, some readers may ask: Didn’t the author introduce a Rubin Ultra rack architecture using an orthogonal backplane connection in my last year’s article (NVIDIA (NVDA US) GB300, Vera Rubin & Beyond – An Update on Future PCB/CCL and Power Design Change) ? (see figure below) Why has it now become a CPO version? In fact, it needs to be explained that both the orthogonal backplane solution (with issues like low backplane manufacturing yield and high overall assembly difficulty) and the CPO solution (with lower assembly difficulty, but low CPO production yield) are alternative solutions for the 2027 Rubin Ultra rack. The final choice will depend on supply chain readiness and production yield levels at that time. In today’s article, I just simply focus on introducing the CPO version of the solution.

此时，读者中可能有人会问：作者在去年的文章（NVIDIA (NVDA US) GB300, Vera Rubin &Beyond – An Update on Future PCB/CCL and Power Design Change）中不是介绍过一种使用正交背板连接的 Rubin Ultra 机架架构吗？（见下图）为什么现在变成了 CPO 版本？事实上，需要解释的是，正交背板解决方案（存在背板制造良率低、整体装配难度高等问题）和 CPO 解决方案（装配难度较低，但 CPO 产量良率低）都是 2027 年 Rubin Ultra 机架的可选方案。最终选择将取决于当时供应链的就绪情况和生产良率水平。在今天的文章中，我只是单纯聚焦于介绍该方案的 CPO 版本。

![](images/10dfdbc3149f684c633ffdf727fd64e52c3cb207f4b2f4e705b53efc2c6c3f0a.jpg)

Last but not least, regarding with suppliers for the CPO solution, most of them are largely similar to those introduced in my article two years ago (Co-Packaged Optics (CPO) – The Next Big Thing for Nvidia (NVDA US)?), so I will not repeat here. In the following paragraphs, I will introduce additional four CPO beneficiary plays that have not been covered before.

最后但并非最不重要的是，关于 CPO 解决方案的供应商，大多数与我两年前文章中介绍的（Co-Packaged Optics (CPO) – The Next Big Thing for Nvidia (NVDA US)?）大体相同，因此我在此不再重复。接下来的段落中，我将介绍此前未涵盖的另外四个受益于 CPO 的标的。

Substack now supports friends referral programme. If you enjoy my newsletter, it would mean the world to me if you could invite friends to subscribe and read with us. When you use the “Share” button or the “Refer a friend” link below, you’ll get credit for any new subscribers.

Simply send the link in a text, email, or share it on social media with friends:

Substack 现在支持朋友推荐计划 如果你喜欢我的简报 若你能邀请朋友订阅并与我们一起阅读，对我意义重大。当你使用下面的分享"按钮或“推荐朋友"链接时，任何新的订阅者都会记在你的名下。只需通过短信电子邮件发送该链接，或在社交媒体上与朋友分享即可：

When more friends use your referral link to subscribe, you’ll receive special benefits:

当更多朋友使用您的推荐链接订阅时，您将获得特别福利：

- 5 referrals for a free 3-month compensation   
- 5 个推荐可获免费 3 个月补偿   
- 10 referrals for a free half-year compensation   
- 10 个推荐可获免费半年补偿   
- 20 referrals for a free full-year compensation   
- 20 个推荐可获免费一年补偿

The first company introduced today that benefits from NVIDIA’s CPO Rubin Ultra racks is Taiwan-based LOTES (3533 TT). shu

今天介绍的第一家受益于 NVIDIA 的 CPO Rubin Ultra 机架的是总部位于台湾的 LOTES（3533TT）。

Compared with pluggable optical modules, one of the most criticized drawbacks of CPO is the serviceability challenge: if an optical module connected to a switch fails, the user can easily unplug it and replace it with a new one, whereas the optical engines inside a CPO switch are theoretically packaged together with the switch chip. As a result, if one optical engine fails, the entire expensive switch chip would have to be scrapped.

与可插拔光模块相比，CPO 最受批评的缺点之一是可维护性问题：如果连接到交换机的光模块发生故障，用户可以轻松将其拔出并用新的替换，而 CPO 交换机内部的光引擎理论上是与交换机芯片一起封装的。因此，如果一个光引擎发生故障，整个昂贵的交换机芯片都必须报废。

To address this issue, NVIDIA has cleverly adopted a detachable design in its Quantum X800 CPO switch: Each switch chip uses a chiplet architecture composed of 6 small chips (codename: Bantha), and each small chip is further composed of 3 optical engines (codename: Sagitta). As shown in the figure below, the central green area is surrounded by 6 gray Bantha chips (two on the top, two on the bottom, and one each on the left and right). From each

Bantha chip extend 3 bundles of optical fibers, which are connected to 3 Sagitta optical engines (see figure below):

为了解决这个问题，NVIDIA在其 Quantum X800 CPO 交换机中巧妙地采用了可拆卸设计：每个交换机芯片采用由 6 个小芯片（代号：Bantha）组成的 chiplet 架构，每个小芯片又由 3 个光引擎（代号：Sagitta）组成。如下面的图所示，中间的绿色区域被 6 个灰色的 Bantha 芯片包围（顶部两个、底部两个，左右各一个）。从每个 Bantha 芯片伸出 3 捆光纤，连接到 3 个Sagitta 光引擎（见下图）：

![](images/f22810423b65ac9dd8a6441c59393f13230071914779818f61d84054abd2717f.jpg)

Readers may have already noticed that the shapes of these 6 Bantha chips in the figure above look somewhat unusual. This is because they are designed to be detachable, with a socket installed at the bottom of each chip, so that the chip can be removed and replaced when a failure occurs (see figure below):

读者可能已经注意到，上图中这 6 个 Bantha 芯片的形状看起来有些不寻常。这是因为它们被设计为可拆卸的，每个芯片底部都安装了一个插座，以便在发生故障时可以拆下并更换该芯片（见下图）： 手调研纪

![](images/b37592688e1daec0d0663f6ca8866de7ce97b7eefc18464d5bd0c2202ac2f07d.jpg)

Similarly, based on my supply chain research, in the future CPO-version of Rubin Ultra racks, the CPO NVSwitch chips will also adopt a detachable design. A socket will be installed under each optical engine, allowing it to be quickly removed and replaced when a failure occurs (similar to the concept of pluggable optical modules), and LOTES is the exclusive supplier of this socket. The price of this socket is currently unknown. Nevetheless, If we assume its ASP is between $\$ 5$ and $\$ 10$ , and Rubin Ultra production volumes in 2027/2028 are 2 million / 6 million units respectively, then based on the previously calculated $5 . 5 : 1$ ratio of optical engines to GPGPUs, it is not difficult to estimate that in 2027, CPO-version Rubin Ultra racks could bring LOTES an additional $\$ 7.5$ (the midpoint of the assumed ASP range) $\times 2 \times 5 . 5 = \$ 82 .5$ million in revenue, and in 2028, $\$ 7.5\times6\times 5.5=$ million in additional revenue, accounting for $8 \%$ and 25% of LOTES’ total revenue last year, respectively.

同样地，根据我的供应链调研，未来 CPO 版本的 Rubin Ultra 机架中，CPO NVSwitch 芯片也将采用可拆卸设计。每个光引擎下方会安装一个插座，当发生故障时可快速拆卸更换（类似于可插拔光模块的概念），该插座由 LOTES 独家供应。该插座的价格目前未知。不过，如果我们假设其平均销售价格在 5 到 10 美元之间，且 Rubin Ultra 在 2027/2028 年的产量分别为 200 万 /600 万 台，那么基于此前计算出的光引擎与通用 GPU 之间 5.5:1 的比例，便不难估算出：在2027 年，CPO 版本的 Rubin Ultra 机架可能为 LOTES 带来额外的 7.5 美元（假设价格区间的中点） $\times 2 \times 5 . 5 = 8 2 5 0$ 万美元的营收；在 2028 年，则为 7.5 美元 $\times 6 \times 5 . 5 = 2 . 4 7 5$ 亿美元的额外营收，分别占 LOTES 去年总营收的 $8 \%$ 和 $2 5 \%$ 。

The second company introduced today that benefits from NVIDIA’s CPO Rubin Ultra racks is Teradyne (TER US) of the United States. Many investors are likely already aware that Teradyne’s tester has been qualified for NVIDIA Rubin GPGPUs, but what is less well known is that Teradyne has also passed validation for NVIDIA’s CPO tester.

今天介绍的第二家从英伟达的 CPO Rubin Ultra 机架中受益的公司是美国的 Teradyne（TERUS）。许多投资者可能已经知道 Teradyne 的测试仪已通过英伟达 Rubin GPGPU 的认证，但鲜为人知的是，Teradyne 同样也通过了英伟达的 CPO 测试仪的验证。

Based on my supply chain research, last year there were a total of five equipment vendors / two solution providers qualifying NVIDIA’s CPO test platform:

根据我的供应链调研，去年共有五家设备供应商 / 两家解决方案提供商在为 NVIDIA 的 CPO 测试平台进行资格认证：

· Advantest’s V93000 tester $^ +$ Tokyo Electron / FormFactor prober   
· Advantest 的 V93000 测试仪 + Tokyo Electron / FormFactor 探针台  
· Teradyne’s Ultra FLEX Plus tester $^ +$ FiconTEC prober

· Teradyne 的 Ultra FLEX Plus 测试仪 $^ +$ FiconTEC 探针台

In the end, only Teradyne’s Ultra FLEX Plus tester $^ +$ FiconTEC prober solution passed qualification, while Advantest’s solution failed.

最终，只有 Teradyne 的 Ultra FLEX Plus 测试仪 $^ +$ FiconTEC 探针台解决方案通过了资格认证，而 Advantest 的解决方案未通过。

In March 2025, Teradyne jointly announced with FiconTEC the release of an optoelectronic integrated double-sided wafer testing system (Teradyne Announces Production System for Double-Sided Wafer Probe Test for Silicon Photonics), which adopts a combination of Teradyne’s tester and FiconTEC’s prober. FiconTEC provides the mechanical testing interface, while the actual test software runs on Teradyne’s tester.

2025 年 3 月，泰瑞达（Teradyne）与 FiconTEC 联合发布了一款光电集成双面晶圆测试系统（Teradyne Announces Production System for Double-Sided Wafer Probe Test for SiliconPhotonics），该系统采用了泰瑞达的测试仪与 FiconTEC 的探针台相结合的方案。FiconTEC 提供机械测试接口，而实际的测试软件在泰瑞达的测试仪上运行。

Previously, there were industry rumors that, because FiconTEC was acquired by a Chinese company, TSMC intended to remove FiconTEC from its supplier list. In reality, this is not the case. FiconTEC’s prober does indeed have irreplaceable advantages, and by introducing Teradyne and assigning the most critical test algorithms to Teradyne’s tester, TSMC avoids the risk of secret leakage.

此前业界有传闻称，由于 FiconTEC 被一家中国公司收购，台积电打算将 FiconTEC 从其供应商名单中剔除。实际上并非如此。FiconTEC 的探针台确实具有不可替代的优势，通过引入Teradyne 并将最关键的测试算法交给 Teradyne 的测试设备，台积电避免了机密泄露的风险。

Specifically, a key feature of NVIDIA’s CPO optical engines is that their EIC (Electrical IC) and PIC (Photonic IC) adopt a heterogeneous architecture, meaning that the EIC and PIC are stacked vertically, with the electrical interface on top and the optical interface at the bottom. The advantage of this architecture is that the overall optical engine can be made smaller (i.e.

occupying less area) and more highly integrated, but it brings significant challenges to optical engine testing equipment.

具体来说，英伟达 CPO 光学引擎的一个关键特征是其 EIC（电气芯片）和 PIC（光子芯片）采用异质架构，这意味着 EIC 和 PIC 垂直堆叠，电气接口位于上方，光学接口位于下方。该架构的优点是可以使整体光学引擎更小（即占用更少面积）并且高度集成，但这也给光学引擎的测试设备带来了重大挑战。

FiconTEC can provide the only double-sided wafer testing solution currently available on the market. Its equipment can perform testing simultaneously on both sides of the wafer: the tester first uses a high-precision probe station to connect to the bumps on the top side of the wafer for electrical testing, while simultaneously using fiber probes to physically align with the optical ports on the bottom side of the wafer, thereby enabling optical testing. In order for the bottom fiber probes to access the chip’s optical ports, the carrier supporting the wafer must be hollowed out, but the chip itself must be tested at specific temperatures. Traditional temperature control plates are solid and provide uniform heat conduction. Through precise design, FiconTEC achieves stable high- and low-temperature control even on a hollowed carrier, ensuring that the chip meets performance requirements under simulated real operating conditions.

FiconTEC 能提供目前市场上唯一的双面晶圆测试解决方案。其设备可以对晶圆的两面同时进行测试：测试器首先使用高精度探针台连接晶圆顶面的凸点进行电气测试，同时使用光纤探针与晶圆底面的光口进行物理对准，从而实现光学测试。为了让底部光纤探针接触芯片的光口，支撑晶圆的载架必须中空，但芯片本身又需要在特定温度下进行测试。传统的温控板是实心的并提供均匀的热传导。通过精密设计，FiconTEC 即使在中空载架上也能实现稳定的高低温控制，确保芯片在模拟实际工作条件下达到性能要求。

In addition, the technical advantages of FiconTEC’s CPO prober are also reflected in the following aspects:

此外，FiconTEC 的 CPO 探针台在技术上的优势还体现在以下方面： • High-precision alignment: FiconTEC’s tester uses its proprietary nano-scale motion control algorithms to achieve step precision of 5 nanometers along the X, Y, and Z axes, thereby identifying the optimal coupling point between the fiber and the chip’s optical port.

• 高精度对准：FiconTEC 的测试仪采用其专有的纳米级运动控制算法，在 X、Y、Z 三轴上实现 5 纳米的步进精度，从而识别光纤与芯片光口之间的最佳耦合点。 • High repeatability assurance: The challenge of optical testing lies not only in alignment, but also in ensuring repeatability for every alignment. If the coupling point shifts with each test, the resulting yield data will be distorted.

• 高可重复性保障：光学测试的挑战不仅在于对准，还在于确保每次对准的可重复性。如果每次 测试耦合点都会发生偏移，得到的良率数据将被扭曲。 • PWB technology: Leveraging its unique PWB (Photonic Wafer Board) probe technology, FiconTEC’s tester can not only perform grating coupling perpendicular to the chip surface, but also perform extremely difficult wafer edge coupling tests.

• PWB 技术：借助其独特的 PWB（光子晶圆板）探针技术，FiconTEC 的测试仪不仅可以对芯 片表面垂直进行光栅耦合，还可以执行极其困难的晶圆边缘耦合测试。 • Laser trimming and in-line cleaning technology: If minor deviations in the internal optical structures of a chip are detected during testing, FiconTEC’s tester can use its integrated laser trimming system to

physically correct the internal structures, repairing chips that would otherwise be defective and improving production yield; At the same time, because optical chips are extremely sensitive to dust, FiconTEC’s tester also integrates an in-line dust removal system that cleans microscopic particles before probing, preventing misjudgments caused by contamination.

• 激光微调与在线清洁技术：如果在测试过程中检测到芯片内部光学结构存在细微偏差，

FiconTEC 的测试设备可以利用其集成的激光微调系统对内部结构进行物理修正，修复原本会被判定为不良的芯片，从而提高生产良率；同时，由于光学芯片对灰尘极为敏感，FiconTEC 的测试设备还集成了在线除尘系统，在探针接触前清除微观颗粒，防止因污染导致的判断错误。

# FiconTEC Double-Sided Electro-Optic Wafer Tester:

# FiconTEC 双面电光晶圆测试机：

# WLT-D2 double-sided electro-optical wafer tester - ficonTEC

# WLT-D2 双面电光晶圆测试机 - ficonTEC

Based on my supply chain research, the ASP of a combined Teradyne tester $^ +$ FiconTEC prober system is currently around ${ \sim } \$ 5$ million (with the tester and prober each accounting for roughly half of the value). Teradyne is responsible for integrating FiconTEC’s prober before delivering the system to TSMC. One CPO tester can test approximately 50,000 optical engines per year. If we assume Rubin Ultra production volumes of 2 million / 6 million units in 2027/2028 respectively, then based on the previously calculated $5 . 5 : 1$ ratio of optical engines to GPGPUs, it is not difficult to estimate that in 2027, CPO Rubin Ultra racks could bring Teradyne an additional $\$ 5$ million $_ { \textsf { X 2 } }$ million $\times 5 . 5 / 5 0 \mathsf { k } = \$ 1. 1$ billion in revenue, and in 2028, $\$ 4$ million (assuming meaningful ASP decline with scale) $\mathsf { x }$ (6 million – 2 million) $\times 5 . 5 / 5 0 \mathrm { k } =$ $\$ 1.8$ billion in additional revenue, accounting for $3 5 \%$ and $57 \%$ of Teradyne’s total revenue last year, respectively.

根据我的供应链研究，Teradyne 与 FiconTEC 组合的测试机 $^ +$ 探针台系统的平均销售价格目前约为 500 万美元（测试机和探针台各自大致占总价值的一半）。Teradyne 负责在将系统交付给台积电之前集成 FiconTEC 的探针台。一个 CPO 测试机每年大约可以测试 50,000 个光引擎。

如果我们假设 Rubin Ultra 在 2027/2028 年的产量分别为 200 万 / 600 万 台，那么基于此前计算的光引擎与 GPGPU 的 5.5:1 比例，便不难估算出：在 2027 年，CPO Rubin Ultra 机架可能为Teradyne 带来额外 500 万美元 $\times 2 0 0$ 万 $\times 5 . 5 \times 5 0 k = 1 1$ 亿美元的收入；在 2028 年，假设规模化导致平均销售价格显著下降至 400 万美元，则为 400 万美元 x (600 万 − 200 万) $\times 5 . 5 / 5 0 \mathrm { k } =$ 18 亿美元的额外收入，分别占 Teradyne 去年总收入的 $3 5 \%$ 和 $57 \%$ 。

On top of this, another little-known fact is that Teradyne is also the exclusive tester supplier for Tesla’s AI5 and AI6 chips. Previously, Tesla had been using Advantest testers. AI5 and AI6 are designed by Taiwan-based GUC and South Korea’s Samsung, and both GUC and Samsung use Teradyne testers. As I mentioned in the last year’s article (Marvell (MRVL US) vs.

Broadcom (AVGO US) vs. Alchip (3661 TT) vs. GUC (3443 TT) – A Brief Update on ASIC

Plays), the production volumes of these two upcoming Tesla AI chips will be very large (as they will be used for both autonomous driving and humanoid robots), potentially becoming another growth engine for Teradyne in 2027-2028.

除此之外，另一个鲜为人知的事实是，泰瑞达（Teradyne）也是特斯拉 AI5 和 AI6 芯片的独家测试设备供应商。此前，特斯拉一直在使用安立（Advantest）的测试设备。AI5 和 AI6 由台湾的日月光旗下的 GUC 和韩国的三星设计，GUC 和三星都使用泰瑞达的测试设备。正如我在去

年的文章（Marvell (MRVL US) vs. Broadcom (AVGO US) vs. Alchip (3661 TT) vs. GUC (3443TT) – A Brief Update on ASIC Plays）中提到的，这两款即将推出的特斯拉 AI 芯片的生产量将非常大（因为它们将用于自动驾驶和类人机器人），有可能在 2027–2028 年成为泰瑞达的另一个增长引擎。

Finally, I will introduce two relatively niche Japanese CPO plays to readers: Mipox (5381 JP) and Seikoh Giken (6834 JP).

最后，我将向读者介绍两家相对小众的日本 CPO 相关公司：Mipox（5381 JP）和 Seikoh手调Giken（6834 JP）。

The figure below shows the entire production process of FAUs (Fiber Array Units) used in CPO optical engines:

下图展示了用于 CPO 光学引擎的 FAU（光纤阵列单元）的整个生产工艺流程：

![](images/7ab458b6dbfd0fcc9ecf44ee573b325aff959d84a04fa070d8e104813b85d0dd.jpg)

We can see that, at the very top of the figure above there is a gray box named “MT Ferrule”, and on the right side of the figure there is a red box named “surfacing polishing”. The two Japanese companies, Mipox and Seikoh Giken, provide materials and equipment related to MT ferrule polishing respectively.

我们可以看到，在上图最顶部有一个名为“MT Ferrule”的灰色方框，在图的右侧有一个名为“surfacing polishing”的红色方框。两家日本公司 Mipox 和 Seikoh Giken 分别提供与 MTferrule 抛光相关的材料和设备。

MT (Mechanical Transfer) ferrules are ferrules (i.e. terminations) used in multi-core fiber connectors. As a key component of MPO/MTP fiber connectors, they use precision guide pins for alignment, enabling simultaneous alignment of multiple fibers (typically 12, 24, or more), thereby achieving high-density, low-loss fiber connections in data center applications.

MT（Mechanical Transfer）套筒是用于多芯光纤连接器的套筒（即端接件）。作为 MPO/MTP光纤连接器的关键组件，它们使用精密导向销进行对准，能够同时对准多根光纤（通常为 12、24 或更多），从而在数据中心应用中实现高密度、低损耗的光纤连接。

The fibers connected to the FAUs on CPO optical engines are all MPO fibers with MT ferrules. Before these MPO fibers are put into actual use, in order to ensure lossless transmission of high-speed signals, they must undergo 3–4 rounds of ferrule polishing processes to ensure that the surface of the fiber end-face connection (i.e., the MT ferrule) is extremely flat, thereby

minimizing signal loss (see figure below):

连接到 CPO 光引擎上 FAU 的光纤全部为带 MT 套筒的 MPO 光纤。在这些 MPO 光纤投入实际使用之前，为了确保高速信号的无损传输，必须经过 3–4 轮套筒抛光工序，以确保光纤端面连接处（即 MT 套筒）的表面极其平整，从而将信号损耗降到最低（见下图）：

# Multi-core type

# Example of an optical fiber polishing process

Composed of12to24optical fibercables.Expensiveandprovideshigh levels ofaddedvalue.2026

Limited toshort distance communicatignu+Enables large capacity communicationandjssedindatacenters,etc.

![](images/fad92c532c3bb33804503143dc6a2faabdae8c27718c31b0961f4aa8020a538d.jpg)

![](images/a3dcbac190d1035129a0c5901cc4ff836d0227951a1218211b3a120d3a23bfe0.jpg)

STEP1

Resin removal

Product used: Polishing film

![](images/173c25820291f503b4d1bf8db80905f6cd789fe2764fd097a5633d9da19248d1.jpg)

![](images/9a0d712b947f20d7463838c2482c549379e410171ce3afb8e2b00ddeba6ecaf1.jpg)

![](images/b24409e618c88792922c0a15b97961bcf14360e64c48fc5102ef28b19481402f.jpg)

STEP2

Flat polishing

Product used: Polishing film

![](images/d265d3c0b2ba7341666c482539141ab4dc16f19e7e3993e45ea4cc6432cb76c2.jpg)

Ejection polishing

Productused:Flocking polishing film

![](images/ba2d05577c18af343d969a3f053f68407f0d935b0766918ddd7c3021632b71ff.jpg)

STEP4

Finish polishing

Product used: Flocking polishing film

Mipox (5381 JP) is the world’s largest manufacturer of high-speed optical fiber ferrule polishing films, with approximately ${\sim } 6 0 \%$ global market share; Seikoh Giken (6834 JP) is the world’s largest manufacturer of optical fiber ferrule polishing machines (as well as post-polishing endface inspection machines), with both types of equipment accounting for approximately ${ \sim } 6 0 \%$ of global market share as well.

Mipox（5381 JP）是全球最大的高速光纤插芯抛光膜制造商，约占全球市场份额的 ${ \sim } 6 0 \%$ ；精工技研（6834 JP）是全球最大的光纤插芯抛光机制造商（以及抛光后端面检测机），这两类设备的全球市场份额也均约为 ${ \sim } 6 0 \%$ 。

Although Seikoh Giken does not disclose quarterly new order data, it does disclose new order amounts semi-annually based on its fiscal year. With the explosive growth in the number of optical fibers used in global data centers (typically, the number of fiber ferrules is about 3x the number of optical modules), we can see that new orders for Seikoh Giken’s optical fiber ferrule polishing machines and end-face inspection machines have maintained a rapid upward trend over the past three years (see figure below):

虽然精工技研（Seikoh Giken）不披露季度新订单数据，但会按其财政年度每半年披露一次新订单金额。随着全球数据中心所用光纤数量的爆炸性增长（通常光纤插芯数量约为光模块数量的 3倍），我们可以看到精工技研的光纤插芯抛光机和端面检测机的新订单在过去三年里保持了快速上升的态势（见下图）：

![](images/974c95df6c103afdf7edcd7958e9ac4ca51f8949e136409651739f0f71c6b0f2.jpg)

Similarly, although Mipox’s fiber ferrule polishing films are consumables and do not have disclosed order data, from the company’s disclosed quarterly sales breakdown we can see that revenue from its Optical Fiber Products (i.e., optical fiber ferrule polishing films) has also maintained a steady upward trend over the past three years (see figure below):

同样，尽管美波（Mipox）的光纤套筒抛光膜属于消耗品且没有公开的订单数据，但从公司披露的季度销售构成可以看出，其光学光纤产品（即光纤套筒抛光膜）的收入在过去三年也保持了稳定的上升趋势（见下图）：

![](images/23e83fda6c7fc9348d9e44b45e89392f1bfa82cb09e98aac659118be11a5e2fa.jpg)  
High-techproducts(million yen)

Although Mipox’s share price has long been dragged down by its other Coating & Slitting Services segment, fortunately the performance of this business has bottomed in recent quarters and should no longer have an incrementally negative impact on the company’s overall financial performance going forward (see figure below): 尽管米泊克斯（Mipox）的股价长期受到其另一业务— 涂覆与分切服务（Coating & Slitting Services）板块的拖累，但幸运的是，该业务在最近几个季度已触底，今后不应再对公司整体财 务表现产生额外的负面影响（见下图）

![](images/ee5b7dde0a4add29d936d2a6eb0491b4381eaa80429fc03f419e9b666b3db035.jpg)  
Sales& operating income margin(millonyen,%)

To date, NVIDIA AI servers’ in-rack Scale-Up network has all used high-speed copper cables. Going forward, as NVIDIA’s CPO-version Rubin Ultra racks adopt optical fiber connections in the Scale-Up network, this creates a new incremental market for suppliers of high-speed fiber ferrules as well as its related equipment (polishing machines and end-face inspection machines) and materials (polishing films).

迄今为止，NVIDIA人工智能服务器机柜内的 Scale-Up 网络均使用高速铜缆。未来，随着NVIDIA 的 CPO 版本 Rubin Ultra 机架在 Scale-Up 网络中采用光纤连接，这将为高速光纤套管及其相关设备（抛光机、端面检测机）和材料（抛光膜）供应商创造新的增量市场。

Substack now supports friends referral programme. If you enjoy my newsletter, it would mean the world to me if you could invite friends to subscribe and read with us. When you use the “Share” button or the “Refer a friend” link below, you’ll get credit for any new subscribers.

Simply send the link in a text, email, or share it on social media with friends:

Substack 现已支持好友推荐计划 如果您喜欢我的通讯 若能邀请朋友订阅并与我们一同阅读，对我意义重大。使用下方的“分享"按钮或“推荐朋友"链接时，任何新增订阅者都会计入您的推荐。只需将链接通过短信、电子邮件发送或在社交媒体上与朋友分享：

When more friends use your referral link to subscribe, you’ll receive special benefits:

当更多朋友使用您的推荐链接订阅时，您将获得特别福利：

- 5 referrals for a free 3-month compensation   
- 5 个推荐可获免费 3 个月补偿   
- 10 referrals for a free half-year compensation   
- 10 个推荐可获免费 半年补偿  
- 20 referrals for a free full-year compensation   
- 20 个推荐可获免费一年补偿

![](images/bbba789d94c2581abcc24df21668e5248747e50f07fbb16489c3e557b544b1c7.jpg)

# Recommend Global Technology Research to your readers 向您的读者推荐 Global Technology Research

GTR