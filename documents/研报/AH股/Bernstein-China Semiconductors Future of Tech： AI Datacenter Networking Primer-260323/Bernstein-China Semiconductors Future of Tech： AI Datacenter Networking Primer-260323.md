# China Semiconductors

# Future of Tech: Al Datacenter Networking Primer

![](images/58317081dc5f648cd30292a0315e1d09add55a96f83d98477a28b279a142c986.jpg)

Qingyuan Lin, Ph.D.

+852 2123 2654

qingyuan.lin@bernsteinsg.com

![](images/74c72de396ff19a053e0bc701d7723951b881ea67ea8fb3447ad4501863fe3c5.jpg)

Stacy A. Rasgon, Ph.D.

+12135595917

stacy.rasgon@bernsteinsg.com

![](images/160e788f3d7b5fd3b19e09235cea214860d0f2efda26d19fd0b255c35da175ec.jpg)

Francis Ma

+852 2123 2626

francis.ma@bernsteinsg.com

![](images/3780c54ef043ad1eab4ab9501e9d5b487a6418506f6f2a8f4077dec9d2343a78.jpg)

Zheng Cui

+852 2123 2694

zheng.cui@bernsteinsg.com

![](images/938efdd6aafbf64bd0ccd1c285c1fd16e2cdfae1e179795707a1a81d74212f47.jpg)

Arpad von Nemes

+19173448461

arpad.vonnemes@bernsteinsg.com

![](images/701748c7bb233546745d182dfa4defa040bd4ddcaddfebccbe10a4d609cb983e.jpg)

Alrick Shaw

+19173448454

alrick.shaw@bernsteinsg.com

As AI model sizes and computational requirements scale exponentially, single chips are no longer sufficient. Modern AI workloads demand massive clusters of accelerators that must operate as a unified computing fabric, making AI datacenter (AIDC) networking a critical determinant of system level efficiency. As a result, we see AIDC networking evolving into one of the fastest growing domains that could last for multiple years.

Demand for AIDC networking chips is exploding due to the compound bandwidth effect, with a TAM roughly estimated to reach USD $\sim$ 100Bn in 2030 with $\sim$ 30% CAGR. For multi-tier networking structures needed for large scale clusters, adding a single accelerator increases not only point to point bandwidth, but also multiplies traffic across higher tiers of the cluster and needs to add a lot more networking components. When the number of chips exceeds certain threshold, it is also required to add more layers of connections. This compounding behavior means that total network throughput rises exponentially relative to the number of chips deployed. As hypercalers accelerate the build out of $100k+$ GPU clusters, networking components become the second-largest cost, positioning the AIDC networking TAM to grow faster than xPUs.

AIDC networking can be categorized into three major connection types. DC-DC connections focus on wide area bandwidth and reliability across multiple DCs; CPU-centric connections manage data flows between CPU and accelerators/NICs/SSD etc.; and xPU-to-xPU connections (GPU/TPU/NPU) deliver the high bandwidth and low latency pathways needed to form large AI compute clusters. Within xPU-to-xPU, scale-up networks connect multiple chips and share the computing power so they perform logically like one chip (or 'node'), while scale-out networks stitch thousands of 'nodes' across a cluster. These needs have given rise to multiple protocols—NVLink, PCIe, Ethernet, UALink, and China's UB—each tailored to trade-offs in bandwidth, latency, cost etc.

Competition in the scale-up networking domain remains intense and far from settled. Nvidia's NVLink still sets the performance benchmark with tight hardware-software integration and proven performance, but industry players are pushing alternative approaches as it's a closed system. UALink and Ethernet based SUE architectures aim to challenge Nvidia by promoting open ecosystems, reduced vendor lock-in, and lower cost structures. PCIe continues to gain traction with cloud service providers seeking mature, inexpensive solutions for certain workloads. Meanwhile, China may pursue a distinct path: Huawei's proprietary Unified Bus (UB), designed as a unified architecture across multiple network layers, reflecting a strategic emphasis on bigger cluster scale as single chip performance is lagging. The competitive landscape is fluid, and the eventual winners could differ meaningfully by region and workload type.

For networking vendors, the sector offers strong industry beta and structurally attractive margins. The technological and capital barriers in high-performance interconnects are immense, limiting new entrants and result in high margins. Nvidia/ Huawei represent a closed ecosystem that benefits from a fully integrated end-to-end fabric across computing and networking. Broadcom/Marvell stands to gain share from CSP adoption of open ecosystems (such as Ethernet). Montage and other vendors in China are well positioned as domestic ecosystems localize core networking hardware.

# INVESTMENT IMPLICATIONS

We rate Hygon and Cambricon Outperform, with TP at CNY 280 and CNY 2,000, respectively.

NVDA (Outperform, $300 PT): The datacenter opportunity is enormous, and still early, with material upside still possible.

AVGO (OP, $525 PT): A strong 2025 AI trajectory seems set to accelerate into 2026 and beyond, bolstered by software, cash deployment, and superb margins & FCF.

# Table Of Contents

Networking becoming a key pillar in AI infrastructure. 3

Sizing the TAM for AIDC networking chips. 3

The compound bandwidth effect. 6

Architecture of AIDC network. 9

Three connectivity layers in AIDC network. 9

Protocols applicable to each connectivity layer 11

Silicon hardware enabling AIDC network. 13

AIDC networking chips competitive dynamics. 16

Key suppliers for networking chips. 16

Competition within Scale-Up network. 18

Competition within Scale-out network 29

Appendix: MoE LLM architecture increases demand to networking. 30

# DETAILS

# NETWORKING BECOMING A KEY PILLAR IN AI INFRASTRUCTURE

# SIZING THE TAM FOR AIDC NETWORKING CHIPS

In the Gen AI era, networking has transcended its legacy role as a peripheral utility to become one of the core bottlenecks in the AI infrastructure, on par with compute accelerators and memory. As LLMs scale toward trillions of parameters, the industry has hit a "compute wall", where single-chip computing power is no longer the sole determinant of performance. Roadmaps of both GPGPU and AI ASIC vendors reflect this shift: the industry focus is moving from maximizing individual accelerator performance to optimizing the efficiency of a large-scale cluster. In this "AI factory" paradigm, the interconnect functions as the cluster's central nervous system. If the network cannot maintain low-latency, high-bandwidth communication across thousands or even millions of nodes in the cluster, the most expensive xPUs risk remaining underutilized, constrained by data starvation or communication overhead.

Given that many AIDC networking technologies remain early in their deployment cycle and continue to evolve rapidly, forecasting the absolute size of the market carries a relatively wide margin of uncertainty. Nevertheless, several industry estimates provide a useful reference range for the potential scale of this opportunity.

According to the latest 2026 forecast from Dell'Oro Group, a widely cited research firm specializing in networking and data center infrastructure markets, spending on switches deployed in Al data center networks alone is projected to exceed USD 100 billion by 2030. Notably, this represents a significant upward revision from Dell'Oro's prior projections. In its 2025 report, the firm estimated AlDC switch spending would reach USD 48 billion by 2029. The substantial increase in its latest forecast underscores the rapid acceleration in Al infrastructure build-outs and the growing importance of networking within Al clusters.

Another way to frame the opportunity is through a top-down view of server spending. Bernstein's global semi team projects that global AI server spending could reach approximately USD 800 billion by 2030. Based on our estimates, networking components account for roughly $20\%$ of total rack-level CAPEX in NVIDIA GPU-based systems, compared with approximately $37\%$ in ASIC-based racks, reflecting the lower margins typically charged by ASIC vendors vs. by NVIDIA. On a weighted-average basis, we estimate that networking components represent around $25\%$ of the total rack system cost. This implies AI networking spend could reach approximately USD 200 billion by 2030, and we estimate that about half of it is the

networking chip value (roughly USD 100bn, Exhibit 1).

# Within this market:

- At the module level (Exhibit 2), we expect Connectivity/ optics (transceivers, cables/fibers, and retimers) and Switches to represent the two largest segments, each accounting for approximately $35 - 45\%$ of total networking TAM. NIC/DPU take the remaining $\sim 20\%$ .   
- Within switch systems, switch ASIC chips typically represent $\sim 30\%$ of total switch module revenue, reflecting the high value of merchant and proprietary switching silicon.   
- For Connectivity/ optics, two primary tech paths are pluggable optical transceiver and CPO. In pluggable optical transceiver modules, active semiconductor components, including DSPs, laser drivers, and optical engines, represent roughly $40\%$ of total module value. In emerging CPO-based switch architectures, the optical engine and switch ASIC together may represent roughly $30\%$ of the CPO switch module ASP, reflecting both the higher margin captured by switch system vendors (e.g., NVIDIA) and the inclusion of additional non-silicon components in CPO's BOM.   
- Within NIC / DPU module, chips accounts for $90\%+$ of the total value, with only a small portion coming from other module components. Consequently, NIC / DPU silicon expands its weight in the networking chips TAM composition.

Overall, the rapid scaling of AI clusters, combined with increasingly bandwidth-intensive training workloads and evolving network architectures, suggests that AI networking will become one of the fastest-growing segments within the broader AI infrastructure stack. Broadcom (AVGO, not covered) projects that total bandwidth of AI clusters will double every 2 years (Exhibit 3), highlighting the speed of growth.

EXHIBIT 1: We project the global AlDC networking hardware TAM will reach USD $\sim$ 200Bn in 2030, with '25-'30CAGR at $\sim$ 30%. Within the hardware, chips account for roughly half of the value   
![](images/e7c4ba2527006646e1aacb59101a84e347a02b89245f5975a3acfd86c5dc6727.jpg)  
1. Chips include both electronic and photonic dies.   
Source: Bernstein analysis and estimates

EXHIBIT 2: Illustration of how networking hardware are connected and the chips content inside   
![](images/daa1eb2f82733216839b73e69a18351d0049872218ee2d1318914eed0adf665e.jpg)  
Source: Bernstein analysis

EXHIBIT 3: Broadcom projects total bandwidth of AI clusters will double every 2 years   
![](images/6c6f19fcbe94972e1f8b817de9f5c5ae7f7029c1c83c3157d557a548535335e8.jpg)  
Source: Broadcom investor day presentation, Bernstein analysis

# THE COMPOUND BANDWIDTH EFFECT

We expect total bandwidth deployed in AlDC networks to grow faster than accelerator compute capacity, driven by what we describe as a compound bandwidth effect. Each additional accelerator added to a cluster increases not only its direct I/O demand within the first-layer (L1) network, but also generates incremental traffic across higher network layers (L2/ L3) as distributed workloads scale. As clusters expand, communication patterns increasingly involve multi-hop exchanges across the network fabric. As a result, total network bandwidth grows at a super-linear rate relative to the number of accelerators deployed, driving Al networking devices volume to expand faster than accelerator unit volumes.

To illustrate this dynamic, we use the most widely adopted Scale-Out topology in Al clusters, the fat-tree architecture. As the number of accelerators within a cluster increases, network configurations typically evolve from two-layer (Exhibit 4) to three-layer (Exhibit 5) fat-tree topology in order to maintain full bisection bandwidth. Importantly, the three-layer architecture requires a higher switch-to-xPU ratio than a two-layer design. Assuming CSPs deploy 8-port switches in the Scale-Out network, Exhibit 4 shows that the switch-to-xPU ratio in a 2-layer fat-tree is 12:32 (or 0.375). When the network expands to a 3-layer fat-tree architecture, Exhibit 5 shows the ratio increases to 80:128 (or 0.625), a $67\%$ increase compared to 2L, reflecting the greater number of switch devices required to maintain bidirectional All-to-All communication across the cluster.

In fact, researchers have already realized that the maximum number of end nodes (AI accelerators or NIC endpoints) supported by a fat-tree network, as well as the total switch count, is determined by the port density of each switch. If K represents the number of ports per switch:

- A two-layer fat-tree requires $3\mathrm{K} / 2$ switches and supports up to $2(\mathrm{K} / 2)^{2}$ end nodes.   
- A three-layer fat-tree requires $5(\mathrm{K} / 2)^{2}$ switches and supports up to $2(\mathrm{K} / 2)^{3}$ end nodes.

As more layers added, the switch-to-xPU ratio continues to grow, resulting in faster growth in networking than computing.

EXHIBIT 4: 2-layer fat-tree topology network, interconnecting 32 end nodes through 12 switches with 8 ports per switch   
![](images/3c76a3eee4dec4b072e3ee5daaf6e7318b77881c029f37dfab1a69bb893c53b0.jpg)  
Source: Bernstein analysis

EXHIBIT 5: 3-layer fat-tree topology network, interconnecting 128 end nodes through 80 switches with 8 ports per switch   
![](images/941c28aab539e80c66ed33808b64ac18b8def992b1c5a3cdab2b0d5edbe08d92.jpg)  
Source: A. Minakhmetov, C. Ware, L. Iannone. "Hybrid and Optical Packet Switching Supporting Different Service Classes in Data Center Network." International IFIP Conference on Optical Network Design and Modeling (ONDM). Bernstein analysis

Beyond switch count, aggregate switch bandwidth within the network also scales faster than the total I/O bandwidth of accelerators themselves. Since network hardware dollar value is largely anchored to switch bandwidth, this structural shift meaningfully expands the direct revenue opportunity for networking vendors. The migration from two-layer to three-layer fat-tree architectures increases the switch-to-xPU bandwidth ratio from roughly 3:1 to 5:1, and increases transceiver-to-xPU bandwidth ratio from 4:1 to 6:1, further amplifying network spending as clusters grow in scale.

Taken together, these dynamics suggest that AI networking hardware TAM is likely to expand at a faster pace than the TAM for AI accelerators over the coming decade.

# EXHIBIT 6: Migration from 2-layer switch architecture to 3-layer, the switch-to-XPU bandwidth ratio increases from 3:1 to 5:1, and the transceiver-to-GPU bandwidth ratio increases from 4:1 to 6:1

![](images/da5b85f5192cbe7e709d8050029dfbe8e0a7ab1bc399617073c954f648bf2c87.jpg)  
2-layer architecture

![](images/f14ec49b56d4caafbf2553666ddb487415649734cdee20a2f1f1cb17d408c83e.jpg)  
3-layer architecture

# Total switches bandwidth:

Assume bandwidth per XPU/NIC is 400G   
In a cluster with 2 XPUs in 2-layer switch architecture, total bandwidth of switches is $400\mathrm{G}^{*}6 = 2400\mathrm{G}$   
In a cluster with 2 XPUs in 3-layer switch architecture, total bandwidth of switches is $400\mathrm{G}^{*}10 = 4000\mathrm{G}$   
Hence, the migration from 2-layer to 3-layer fat-tree architectures increases the switch-to-XPU bandwidth ratio from 3:1 to 5:1

# Total transceivers bandwidth:

- 4 pieces of optic fibers with 8 pluggable modules in a 2-layer architecture   
- 6 pieces of optic fibers with 12 pluggable modules in a 3-layer architecture   
Hence, the migration from 2-layer to 3-layer archit. Increases the Transceiver-to-XPU bandwidth ratio from 4:1 to 6:1

Source: companies reports, Bernstein analysis

# ARCHITECTURE OF AIDC NETWORK

# THREE CONNECTIVITY LAYERS IN AIDC NETWORK

The architecture of an AI datacenter (AIDC) network can be organized into three primary connectivity layers: Datacenter-to-Datacenter connectivity, xPU-to-xPU connectivity, and CPU-centric connectivity. Each layer differs markedly in physical reach, performance requirements, and its functional importance in enabling large-scale AI training clusters.

# At the broadest scope, Datacenter-to-Datacenter (DC-to-DC) connectivity, often referred to as the Frontend network in the industry, or scale-across for AIDC, links multiple campuses or zones through long-haul or metro-scale optics.

DC-to-DC connectivity supports multi-region workload distribution, data replication, and communication with end users. They rely on Coherent DWDM optics and tolerate higher latency, as most traffic consists of inter-region communication rather than latency-sensitive training operations. The distance can be tens to hundreds of kilometers; thus, optical fiber is required, with bandwidth per wavelength ranging from 400G to 800G and scaling to 1.6T.

# The second layer, xPU-to-xPU connectivity is the most strategically important layer in the AI era. This layer connects GPUs, TPUs, NPUs, or other accelerators tightly across multiple physical scopes, within a compute tray, intra rack, or increasingly across adjacent racks. This layer directly determines the efficiency and scale at which AI models can be trained.

As workloads grow more complex and require tighter synchronization across a larger number of accelerators, networking technologies at this layer are evolving rapidly. The industry now categorizes xPU connectivity into three sub-layers, inherited from NVIDIA's terminology of Scale-Up and Scale-Out domains:

- Intra-Tray connectivity connects accelerators directly within a server or multi-accelerator module. It carries the most latency-sensitive and bandwidth-intensive communication in distributed training, such as fine-grained tensor operations. Vendors therefore deploy customized, AI-native protocols—NVIDIA's NVLink, AMD's UALink, and Google's ICI—to deliver multi-terabyte-per-second bidirectional throughput at sub-microsecond latency. Intra-Tray connectivity is the core of the Scale-Up domain, and its efficiency is often the single biggest determinant of overall model-training performance.   
- Tray-to-Tray connectivity links accelerator trays within a rack or, increasingly, across adjacent racks. This layer historically faced physical barriers because copper cables and thermal constraints limited reach to a single server enclosure. However, the adoption of short-reach optics, active electrical cables (AEC), and advances in high-quality direct-attached cable (DAC) materials have allowed this intra-pod network to extend beyond the rack without compromising bandwidth or latency. The ability to stretch Scale-Up connectivity across multiple racks is a major architectural breakthrough, enabling much larger pod sizes and pushing the performance frontier of AIDC designs.   
- Rack-to-Rack connectivity forms the Scale-Out network that links multiple racks or pods into a coherent training cluster. This layer relies almost entirely on optical transceivers operating at 400G, 800G, and soon 1.6T speeds, and employs hierarchical topologies such as 2-layer and 3-layer fat trees. Its primary challenges include congestion control, cost efficiency, and the coordination of up to tens of thousands of accelerators. The performance of this layer directly influences overall training throughput, job completion times, and data-parallel scaling efficiency.

# Lastly, the bottom layer consists of CPU-centric connectivity. This layer coordinates communication between CPUs, accelerators, NICs, SSDs, and other peripherals, widely adopted in both general purpose servers and AI servers.

While it is the shortest-reach layer physically, its role in memory coherence, device enumeration, and CPU-GPU coordination is foundational to the entire system. Peripherals are connected through traces on PCB to CPU in distance of centimeters, with latency extremely low in only nanoseconds.

EXHIBIT 7: The architecture of AIDC network can be organized into three primary connectivity layers: Datacenter-to-Datacenter connectivity, xPU-to-xPU connectivity, and CPU-centric connectivity.   
![](images/da454342f542c8e518ec3ba1b569e69653ef05290353144c2f569d9ec28a3519.jpg)  
Source: company reports, Bernstein analysis

# 1 DC-to-DC connectivity/ Scale Acr

- connect LAN (local area network) of local datacenter to the outside world through WAN (wide area network), including other datacenters, end users, and clients' devices.

# XPU-to-XPU connectivity

# 2 Intra-tray connectivity/ Scale Up:

> Link xPUs within a compute tray, in ultra-high bandwidth

# 3 Tray-to-Tray connectivity/ Scale Up:

$\succ$ Vertically connect xPUs across compute trays within the same rack to form a pod

# 4 Rack-to-Rack connectivity/ Scale Out:

$\succ$ Horizontally connect many racks/ servers together via fat-tree topology, to form a cluster

# CPU-centric connectivity:

- Interconnect between CPUs and peripheral devices, such as xPUs, NICs, and SSD, in a tray

EXHIBIT 8: Aerial view of AlDC networking: "Scale-up" is narrowly defined in this chart; in practice, scale-up connectivity now extends across adjacent racks.   
![](images/e89aea2a69b943df13a82426647bed548957712d36f5af2f9b043b665fc67720.jpg)  
Source: Ciena website, Bernstein analysis

EXHIBIT 9: Connectivity protocol solutions for each layer   

<table><tr><td colspan="2">AIDC connectivity layer</td><td>Global</td><td>China</td></tr><tr><td colspan="2">DC-to-DC (Scale Across)</td><td>Ethernet</td><td>Ethernet</td></tr><tr><td rowspan="3">XPU-to-XPU</td><td>Intra-tray (Scale Up)</td><td rowspan="2">NVLinkSUEUALKPCLeInfinity FabricICI</td><td rowspan="2">Ethernet upgradeUALKPCLeUB</td></tr><tr><td>Tray-to-Tray (Scale Up)</td></tr><tr><td>Rack-to-Rack (Scale Out)</td><td>InfiniBandEthernet</td><td>EthernetUB</td></tr><tr><td colspan="2">CPU-centric</td><td>NVLink C2CPCIe</td><td>PCIeUB</td></tr></table>

Source: Bernstein analysis

# PROTOCOLS APPLICABLE TO EACH CONNECTIVITY LAYER

The landscape of networking protocols in AIDC infrastructure remains far from converged, particularly in the Scale-Up and Scale-Out domains where performance, cost, and vendor strategies diverge significantly. A wide range of technologies, including NVLink, InfiniBand, Ethernet, UALink, PCIe, CXL, and Huawei's UB protocol, exist because each one optimizes a different combination of bandwidth, latency, openness, and cost structure. CSPs selectively adopt these protocols to match their architectural priorities and budget considerations.

NVLink represents the industry gold standard for Scale-Up networking. Designed natively for NVIDIA GPUs, NVLink provides extremely high bandwidth and ultra-low latency, delivering unmatched performance for intra-pod communication. However, NVLink is proprietary and commands a substantial cost premium, which has raised concerns among hypercalers seeking to mitigate vendor dependence.

Ethernet is the dominant protocol for Scale-Out connectivity in general-purpose datacenters and traditional cloud networks, owing to its widespread ecosystem support and relatively low cost. Although Ethernet historically suffered from higher latency and weaker congestion management than InfiniBand, advancements such as RoCEv2 (RDMA over Converged Ethernet), enhanced ECN, and improved queue management have significantly narrowed the performance gap. The industry is also pursuing emerging technologies such as SUE and UALink to extend Ethernet-based fabrics into the Scale-Up domain. Ethernet's flexibility and ubiquity make it the default choice for CSPs aiming to avoid vendor lock-in and leverage existing operational expertise.

PCIe continues to dominate CPU-centric connectivity due to its ultra-low latency and low implementation cost. While its per-lane bandwidth is lower than NVLink, PCIe remains the universal standard for linking CPUs with peripherals. Some CSPs are experimenting with PCIe-based designs for Scale-Up workloads, motivated by the ability to avoid proprietary protocols and reduce total networking hardware cost. The emergence of CXL enhances this ecosystem by providing additional memory pool orchestration capabilities.

Huawei's UB protocol offers a unique, unified interconnect architecture, developed in response to export restrictions limiting Huawei's access to global protocols. UB is designed to provide balanced performance across bandwidth, latency, and scalability, and it can be applied consistently across Scale-Up, Scale-Out, and CPU-centric layers. In China, UB has become a foundational component of Huawei's vertically integrated AI stack, enabling large Ascend-based clusters and reducing reliance

on global standards.

Overall, two industry dynamics stand out. First, NVIDIA's proprietary networking stack directly competes with open standards, forcing hyperscalers to balance performance advantages against supplier concentration risk. Second, China's accelerated development of indigenous protocols and architectures, exemplified by Huawei UB and customized Ethernet variants from internet giants, has created a parallel innovation pathway in AI DC networking.

EXHIBIT 10: Bandwidth, Latency, and scalability are most critical metrics for these connectivity protocols   

<table><tr><td></td><td>PCIe6.0</td><td>NVLink6.0</td><td>InfiniBand XDR</td><td>Ethernet (200G/lanet)</td><td>Scale-up ethernet (SUE)</td><td>UALink1.0</td><td>Unified Bus 1.0</td><td>Unified Bus 2.0</td></tr><tr><td>Bandwidth per lane/ link (one direction)</td><td>8GB/s</td><td>200GB/s per link</td><td>100GB/s per port</td><td>25GB/s per lane</td><td>25GB/s per lane (1.6T)</td><td>25GB/s per lane</td><td>14GB/s</td><td>14GB/s</td></tr><tr><td>Max. Link/ lane per xPU</td><td>X16</td><td>18 links per GPU</td><td>4 ports</td><td>8 ports</td><td>16 instances, 4 lanes per instance</td><td>4 ports, 4 lanes per port</td><td>46 lanes per link, and 1 link per NPU</td><td>46 lanes per link, and 2 links per NPU</td></tr><tr><td>Bandwidth per xPU (full-duplex)</td><td>256GB/s bidirectional</td><td>7200GB/s bidirectional</td><td>800GB/s bidirectional</td><td>400GB/s bidirectional</td><td>3200GB/s bidirectional</td><td>800GB/s bidirectional</td><td>1280GB/s</td><td>2048GB/s</td></tr><tr><td>Latency (end-to-end, one way)</td><td>100-200ns</td><td>&lt;100ns</td><td>500-1000ns</td><td>1000-3000ns (RoCEv2)</td><td>&lt;1000ns</td><td>&lt;500ns</td><td>&lt;1000ns</td><td>&lt;700ns</td></tr><tr><td>Current scalability</td><td>64 xPUs</td><td>72-576 GPUs per pod</td><td>100k+ GPUs</td><td>100k+ xPUs</td><td>1024 xPUs</td><td>1024 xPUs per pod</td><td>384 NPUs</td><td>8192 NPUs</td></tr><tr><td rowspan="2">Signal travel length</td><td>30-40cm with PCIe retimers within the board 3-5m with AEC</td><td>&lt;1m with DAC 3-5m with AEC</td><td>10-30m with DAC Up to 10km with optics</td><td>10-30m with DAC Up to 40km with optics</td><td>10-30m with DAC Up to 40km with optics</td><td>&lt;1m with DAC 3-5m with AEC</td><td>&lt;1m with DAC 3-5m with AEC</td><td>Up to 200m with optics</td></tr><tr><td>Intra-rack</td><td>intra-rack</td><td>Inter-rack</td><td>Intra/ Inter-datacenter</td><td>Intra/ Inter-datacenter</td><td>intra-rack</td><td>intra-rack</td><td>Inter-rack</td></tr><tr><td>Timeline</td><td>1H25</td><td>4Q26 (Vera Rubin)</td><td>2025</td><td>2026</td><td>2026 (Tomahawk Ultra)</td><td>2H26-2H27</td><td>2025</td><td>2027</td></tr><tr><td>Developers &amp; key vendors</td><td>ALAB, AWS</td><td colspan="2">NVIDIA</td><td>Broadcom, Marvell</td><td>Broadcom</td><td>AMD, ALAB, Baba</td><td>Huawei</td><td>Huawei</td></tr><tr><td>Ecosystem support</td><td>Open source</td><td colspan="2">Proprietary Open by NVLink Fusion</td><td>Open source</td><td>Open source</td><td>Open source</td><td>Proprietary</td><td>Proprietary</td></tr><tr><td>Application</td><td>Best for CPU-centric Acceptable for Scale Up (intra-tray)</td><td>Best for Scale Up</td><td>Best for Scale Out</td><td>Best for DC-to-DC &amp; Scale Out Acceptable for Scale Up</td><td>Better for Scale Up</td><td>Better for Scale Up</td><td colspan="2">One unified for all layers</td></tr></table>

Source: companies reports, Bernstein analysis

EXHIBIT 11: Fundamentally, the trade-off between bandwidth and latency determines which connectivity layers align with different connectivity protocols   
![](images/471574c0708d025ab0af0e1344145590a828aca13e8a13bc4af35686c05037ad.jpg)  
+ Other metrics need to consider: physical distance limitations, power and thermal constraint, cost, and topology rigidity

![](images/cc3bbb9a886d74341c40767cfe5805e5deb311da40695cdc09067c8ac51accf2.jpg)  
Source: companies reports, Bernstein analysis and estimates

# SILICON HARDWARE ENABLING AIDC NETWORK

The Al datacenter network relies on a tightly integrated set of hardware modules—switches, network interface cards (NICs) and DPUs, optical transceivers, and retimers/DSPs (Exhibit 2). Each module contains specialized silicon that delivers bandwidth, signal integrity, and computing offload functions essential to cluster-scale AI workloads. Collectively, these components form the physical foundation of both Scale-Up and Scale-Out fabrics. Prior to the memory price surge, networking hardware accounted for roughly $20\%$ of total AIDC capex, a share that is likely to rise as bandwidth intensity accelerates, optical modules transition to higher speed classes, and the networking compound effect.

# Switch:

- The network switch is the central aggregation and forwarding device in an AlDC network, responsible for routing traffic among thousands of GPUs and CPUs across the datacenter. Switches serve different roles depending on the layer of the network. In Scale Out, they form leaf, spine, and (in three-tier topologies) super-spine layers, providing the fabric that interconnects pods at scale. In Scale Up, switches may be used to extend tray-level fabrics across multiple racks.   
- At the core of every switch lies the Switch ASIC, a high-radix packet-processing chip that determines the switch's throughput, power efficiency, and latency performance. A modern switch ASIC integrates tens of billions of transistors and supports aggregate bandwidths of 51.2T to 102.4T, enabling connectivity at 400G, 800G, and 1.6T per port.   
- Mainstream switch ASIC families primarily consists of Ethernet-based switch, since switch was mainly used for Scale Out fabric previously, including Broadcom Tomahawk/Jericho, NVIDIA Spectrum, Cisco Silicon One, and Marvell Teralynx, each optimized for different combinations of radix, buffering, and congestion control. However, as networking fabric becomes more complicated in other layers, switches based on other protocols emerge, such as NVIDIA's Quantum

(InfiniBand based), NV switch (NVLink based), ALAB's PCIe switch (PCIe based), Huawei UB chip, and emerging UALink fabric controller.

# NICs/ DPUs:

- The network interface card (NIC) functions as the endpoint of the network for each server or accelerator node. NICs handle packet transmission, offload network transport functions, and interface with the GPU or CPU through PCIe or proprietary links. Modern NICs embed programmable logic, hardware accelerators for RDMA, and advanced telemetry engines. The Data Processing Unit (DPU) extends the NIC's role by offloading networking, storage, and security workloads from the CPU. A DPU integrates ARM cores, acceleration engines, and a NIC subsystem, enabling up to $30\%$ reduction in CPU network overhead and freeing CPU resources for AI orchestration.   
- Representative products include NVIDIA ConnectX and BlueField, AWS Nitro, Broadcom Singray, Intel IPU, and emerging offerings from AMD.

# Transceivers and embedded silicon:

- Optical transceivers convert electrical signals from switch ASICs and NICs into optical signals that can travel across rack-scale and datacenter-scale distances. The conversion are performed bidirectional, including the electrical-to-optical (E/O) and optical-to-electrical (O/E) conversations. They are indispensable for Scale-Out connectivity and are increasingly used to extend inter-rack Scale-Up fabrics beyond the physical limits of copper cables.   
- Transceivers contain several critical silicon components: 1) DSPs (Digital Signal Processors) handle electrical signals in the conversion process, with functions of PAM4 modulation, equalization, and forward-error correction. 2) Optical engines is responsible for light generation and modulation. 3) Laser drivers and TIAs amplify optical signals.   
- Currently, the industry is migrating toward 800G and 1.6T optics, with shifts in architecture driven by power efficiency and thermal constraints. Accordingly, the optical modules architecture is evolving from traditional pluggable optical modules (the dominant architecture for 400G and early 800G deployments) to LPO (widely adopted in 800G and 1.6T links) and CPO (increasingly relevant in 1.6T and 3.2T). Linear Drive Optics (LPO) reduce DSP power consumption by simplifying the electrical-optical interface, while Co-Packaged Optics (CPO) directly package optical engines together with the switch ASIC and even xPU in the future, reducing electrical power dissipation and enabling higher port density. For more details of the architecture migration, our colleges have published a primer Co-Packaged Optics (CPO) Primer: Inside the War for Datacenter Connectivity.   
- DSP suppliers are highly consolidated, with Marvell and Broadcom leading global shipments. Laser driver & TIA markets are competitively supplied by Semtech, MaxLinear, Macom, and Broadcom, each critical to enabling 100G- and 200G-per-lane signaling. Optical engines rely on a mix of traditional III-V laser vendors (Coherent, Lumentum) and silicon photonics providers (Broadcom, Intel/Ayar Labs), with module assemblers such as InnoLight, Eoptolink, and Accelink integrating these components into complete transceivers.

# Retimers:

- Retimers equalize and regenerate electrical signals, extending reach for PCIe, CXL, and Ethernet copper channels. They are essential in high-speed servers where motherboard traces can exceed signal-integrity limits. As signaling speeds reach 112G and 224G per lane, maintaining signal integrity over electrical traces becomes increasingly challenging. Retimers ensure signal quality across the CPU-centric connectivity and Ethernet-based Scale Out and Scale Up.   
- Broadcom, Astera Labs, Microchip, Marvell, and Montage all have product offerings for PCIe/CXL or Ethernet retimers.

# How these hardware modules work together in the AIDC network

Within the server, CPUs, GPUs, and DPUs connect via PCIe/CXL through short-reach, low-latency electrical links. Retimers extend these electrical paths when high PCIe lane speeds require enhanced signal integrity.

# For Scale Out connections:

- Traffic destined for other accelerators or nodes is handed off to the NIC or DPU, which packages data into network-ready frames, handles congestion control, and executes RDMA or transport-offload functions. The NIC interfaces through electrical lanes to the optical transceiver, which converts the signal into light for rack-to-rack travel.   
- The optical signal travels to the switch, where the switch ASIC processes it at line rate, determines the next hop, and forwards it across the network topology. In multi-tier architectures, packets travel across leaf, spine, or super-spine layers before reaching the destination server.   
- At the receiving node, the process reverses: optics $\rightarrow$ NIC/DPU $\rightarrow$ PCIe/CXL $\rightarrow$ accelerator or CPU.   
- Through this integrated chain, switch ASICs for routing, optical modules for transmission, NICs/DPUs for endpoint processing, and retimers/DSPs for signal integrity, the AIDC network enables synchronized operation of tens of thousands of accelerators.

For Scale-Up connections, accelerator interconnect switch ASICs and copper cables or short-reach optics facilitate the signal travel loop, extending low-latency fabrics across trays or adjacent racks. Here, connectivity bypasses NICs and traditional Ethernet switches, avoiding unnecessary latency. Instead, the connectivity relies on proprietary accelerator interconnect switch ASICs, such as NVLink switch, UALink fabric controller, Huawei UB chip, Google ICI, or PCIe switch for scale up.

# AIDC NETWORKING CHIPS COMPETITIVE DYNAMICS

# KEY SUPPLIERS FOR NETWORKING CHIPS

We favor Ethernet-focused networking vendors, particularly those positioned to benefit from the rapid adoption of Scale-Up. As Al clusters continue to scale, open Ethernet-based fabrics are gaining momentum across both domains, creating opportunities for vendors with strong portfolios in switch silicon, interconnect controllers, and optical connectivity solutions.

# Broadcom (AVGO, covered by Stacy Rason)

Broadcom possesses the most comprehensive portfolio of AIDC networking silicon, spanning Ethernet switch ASICs, merchant silicon platforms, custom ASICs, optical components, and interconnect technologies.

The company dominates the merchant Ethernet switch silicon market through its Tomahawk and Jericho product families, which power a large share of hyperscale data center switches. These platforms are rapidly evolving toward 800G and 1.6T switching, positioning Broadcom as a key supplier for next-generation AI fabrics.

Broadcom is also well positioned to benefit from the CPO trend. By integrating optical engines directly with its switch silicon, Broadcom can bundle switch ASICs, optical engines, and interconnect components into a tightly integrated platform. This strategy strengthens its ecosystem influence and could create a powerful platform-level lock-in effect across AI infrastructure vendors.

In addition, Broadcom's custom ASIC business further expands its presence in AI networking, as these ASIC programs increasingly incorporate high-speed networking and interconnect logic.

# Nvidia (NVDA, covered by Stacy Rason)

NVIDIA currently holds the leading position in AIDC networking, driven by its vertically integrated AI platform strategy.

Through its acquisition of Mellanox, NVIDIA controls the InfiniBand ecosystem, including Quantum-series switches, ConnectX NICs, BlueField DPUs, and LinkX optical interconnects. InfiniBand remains widely deployed in large-scale GPU clusters due to its mature RDMA stack and strong performance in tightly synchronized AI training workloads.

However, as hyperscalers increasingly move toward open networking architectures, NVIDIA is expanding its Ethernet portfolio. Its Spectrum-X Ethernet platform, designed specifically for AI workloads, integrates Spectrum switches, BlueField DPUs, and optimized software stacks to deliver AI-optimized Ethernet fabrics.

Despite potential market share erosion of NVLink and InfiniBand, NVIDIA is likely to maintain a strong position by bundling networking solutions with its highly scarce GPUs, creating a powerful ecosystem lock-in across AI infrastructure deployments.

# Marvell (MRVL, not covered)

Marvell is a leading provider of high-performance networking and storage silicon, with a growing focus on Al DC networking. The company offers a comprehensive portfolio spanning Ethernet switch ASICs, PHYs, SmartNICs, DPUs, and optical interconnects, making it a strong player in both Scale-Out and emerging Scale-Up fabrics.

Marvell's Prestera and Alaska product families power hyperscale Ethernet deployments, while its OCTEON and FastLinQ SmartNICs enable offload and acceleration for AI workloads, including RDMA, congestion management, and network virtualization.

The company has actively embraced CPO and high-speed switch design for AI clusters, positioning it to capture revenue growth as CSPs modernize networks for 800G-1.6T Ethernet. Its strategy emphasizes end-to-end networking solutions, allowing Marvell to integrate silicon, optics, and software for scalable, low-latency AI fabrics.

Marvell's focus on open Ethernet standards and close partnerships with hyperscalers in North America and Asia makes it a key supplier for AI infrastructure.

# Arista Networks (ANET, not covered)

Arista Networks is the leading Ethernet switch vendor for hyperscale cloud data centers and is well positioned to benefit from the shift toward Ethernet-based AI networking.

Arista's switch modules, built on merchant silicon from Broadcom, are widely deployed across hyperscalers and emerging Neocloud AI service providers. More than $65\%$ of Arista's FY25 revenue comes from AI hyperscalers and Neocloud operators, reflecting the company's deep penetration in AI infrastructure deployments.

The company's Extensible Operating System (EOS) provides strong network automation, telemetry, and large-scale fabric management capabilities.

As Ethernet gains share in Scale-Out networks, Arista stands to capture near-term growth through switch deployments. Longer term, the adoption of Ethernet-based Scale-Up fabrics could create an additional growth opportunity after 2027, expanding Arista's TAM beyond Scale-Out.

# Astera Labs (ALAB, not covered)

Astera Labs is a leading supplier of PCIe-based connectivity silicon. The company's portfolio includes PCIe retimers, PCIe switches, and CXL-based connectivity solutions.

Astera's Scorpio X-series PCIe switch is currently the only commercially available PCIe switch designed specifically to enable Scale-Up connectivity in AI clusters. This product has strengthened Astera's strategic relationship with AWS.

Looking ahead, Astera is developing UALink switches to support next-generation accelerator interconnect standards. These products could become a key revenue driver as Scale-Up architectures evolve beyond proprietary interconnects.

# Huawei (private)

Huawei is a major driver of AI DC networking innovation in China, supported by its vertically integrated infrastructure stack.

The company has developed a proprietary networking architecture based on its UB protocol and custom topology designs, which aim to deliver higher cluster efficiency and improved cost performance.

Huawei's AI networking portfolio includes Ascend AI accelerators, high-performance switches, optical interconnect technologies, and integrated cluster solutions. By tightly integrating compute, networking, and system software, Huawei seeks to optimize large-scale AI training efficiency while reducing total system cost.

This vertically integrated approach has enabled Huawei to deploy large domestic AI clusters despite restrictions on access to certain Western technologies.

# Montage Technology (688008.CH, 6809.HK, not covered)

Montage is expanding from its traditional position as a memory interface chip vendor into the AI networking fabless.

The company has already become the second-largest supplier of PCIe retimers globally. It is currently developing PCIe switches, with commercial deployment expected in the near term. These products will enable the company to move further up the Al connectivity stack and compete in emerging Scale-Up networking architectures.

Looking ahead, Montage plans to broaden its portfolio into Ethernet and optical connectivity silicon, with Ethernet retimers among the first products under development. As the only pure-play Chinese fabless focused on AI networking, Montage represents a strategically important player in China's effort to localize AI infrastructure supply chains.

EXHIBIT 12: Product portfolio of leading suppliers across categories of AI DC networking hardware   

<table><tr><td>Company</td><td>Switch</td><td>Optical Transceiver</td><td>NIC/DPU</td><td>Retimer</td></tr><tr><td>Broadcom</td><td>Ethernet SW: Tomahawk 6/Ultra SUE SW: SUE-T PCIe SW: PEX890xx/ 901xx</td><td>Sian3/2M DSP for pluggable 200G/400G VCSEL, EML, and CWL lasers CPO w/ SW and xPU</td><td>NetXtreme SmartNIC/DPU BCM Ethernet NIC</td><td>PCIe: BCM for PCIe5.0, PCIe6.0 under development Ethernet: 800G</td></tr><tr><td>NVIDIA</td><td>NVLink switch 5.0/6.0 InfiniBand SW: Quantum-3/4 Ethernet SW: Spectrum-X</td><td>LinkX transceivers up to 400G CPO solutions w/ SW and GPU</td><td>BlueField-3 DPU ConnectX NIC</td><td>Arcus-E PCIe Gen5/6</td></tr><tr><td>Marvell</td><td>Ethernet: Prestera, Teralynx UALink SW PCIe/CXL SW: acquired from Xconn</td><td>Orion/Aquila/Ara DSP COLORZ pluggable modules CPO/LPO solutions</td><td>DPU: OCTEON 10, Fusion NIC: Alaska PHY</td><td>PCIe: Alaska P Ethernet: Alaska A</td></tr><tr><td>Astera Labs</td><td>PCIe SW for CPU-centric: P series PCIe SW for Scale Up: X series UALink SW</td><td>-</td><td>-</td><td>PCIe: Aries for PCIe Gen5/6 CXL: Leo</td></tr><tr><td>Arista Networks</td><td>Ethernet: 7000/7200/7500</td><td>-</td><td>-</td><td>-</td></tr><tr><td>Montage</td><td>PCIe SW: coming to market soon</td><td>-</td><td>-</td><td>PCIe Retimers (Gen4/5/6) Ethernet retimers under R&amp;D</td></tr><tr><td>Huawei</td><td>Ethernet: CloudEngine UB-Mesh PCIe SW</td><td>400/800G pluggable Modules CPO integrated SW and 1.6T silicon photonics</td><td>Hi1822 NIC Ascend DPU</td><td>-</td></tr></table>

Source: company websites, Bernstein analysis

# COMPETITION WITHIN SCALE-UP NETWORK

EXHIBIT 13: Different CSPs have chosen divergent Scale-Up solutions. We expect five distinct camps to continue exploring their own tech roadmaps in the future   
![](images/37dd16cbe86eae77411831b1f7c382dfd5150520e5543b678d727da91aafa95d.jpg)  
Source: company reports, Bernstein analysis

Scale-Up connectivity is still in the early stages of industry adoption; meanwhile, its application boundaries are expanding rapidly. As a result, the protocol landscape for Scale-Up networking remains highly competitive and far from settled. NVIDIA's NVLink continues to set the performance benchmark, supported by its deep hardware-software integration and strong ecosystem adoption. However, hyperscalers and other semi vendors are developing alternative approaches, to reduce dependency on NVIDIA and pursue more open, cost-efficient architectures. In particular, UALink and Ethernet-based scale-up Ethernet (SUE) have emerged as two major contenders seeking to challenge NVLink's dominance. Differences in accelerator market landscape, export-control constraints, and ecosystem maturity across the US and China lead to divergent competitive dynamics in Scale-Up protocol.

# U.S. Market: NVLink remains the gold standard, but alternatives gain momentum

In the US, NVLink is likely to remain the performance benchmark for Scale-Up networking over the next several years. Its superior bandwidth and latency characteristics illustrated in Exhibit 11 give it's measurable performance advantage. Importantly, NVLink's integration with CUDA and NCCL software provides a level of ecosystem stickiness unmatched by competitors. However, CSPs are actively exploring alternative interconnect protocols for their custom AI clusters. These initiatives are aimed at supporting custom AI ASICs, avoiding full dependency on NVIDIA's vertically integrated platform, and influencing future industry standards. These alternative protocols can be deployed either within custom ASIC-based clusters or in custom rack architectures that incorporate NVIDIA HGX platforms.

# NVIDIA: expanding NVLink's reach and ecosystem lock-in

NVIDIA continues to expand the reach of NVLink, positioning it not only as a GPU interconnect but as a broader system-level connectivity platform.

- NVLink-C2C (Chip-to-Chip): This technology extends NVLink beyond GPU-GPU connectivity to CPU-GPU interconnects, enabling NVIDIA's Grace CPU to connect directly with Hopper or Blackwell GPUs through NVLink rather than traditional PCIe. NVIDIA has also expanded NVLink-C2C support to Intel x86 CPUs, further broadening its networking ecosystem compatibility beyond its own CPU roadmap.   
- NVLink Fusion: NVLink Fusion opens parts of the NVLink ecosystem to third-party CPU and accelerator vendors, effectively transforming NVLink into a semi-proprietary interconnect standard.

While NVLink C2C and NVLink Fusion are primarily targeted at CPU-centric connectivity, they ultimately strengthen NVLink's position in Scale-Up by increasing customer switching costs and discouraging architectural alternatives. Through these initiatives, NVIDIA is effectively using interconnect technology as an ecosystem control point, extending its influence beyond GPUs into system architecture.

# AMD: customizing Infinity Fabric and establishing the UALink ecosystem

- AMD's scale-up connectivity strategy centers on Infinity Fabric, its proprietary interconnect technology for current MI series accelerators. AMD has taken steps toward greater ecosystem openness by open-sourcing Infinity Fabric technology to develop the next-generation open standard, UALink. UALink adopts Ethernet PHY for the physical layer, but defines a new protocol layer optimized for xPU-to-xPU communication. This design aims to combine Ethernet's ecosystem advantages with the performance characteristics required for AI scale-up workloads.   
- The UALink consortium includes a broad group of industry participants, including AMD, ALAB, AWS, Google, Meta, Microsoft, Marvell, and others. Switch silicon development for UALink is underway at ALAB, Marvell, and Upscale AI, with initial commercial deployment around 2027.

# Google: custom ICI interconnect

- Google currently relies on its proprietary Inter-Chip Interconnect (ICI) protocol to connect TPU accelerators within a node and across TPU pods. ICI has been optimized specifically for TPU workloads and tightly integrated with Google's internal AI infrastructure stack.   
- Looking forward, Google may adopt Broadcom's SUE (Scale-Up Ethernet) solution once the technology matures. Such a transition would provide better interoperability with Google's Ethernet-heavy datacenter backbone.

# AWS: from PCIe-based Scale-Up architecture to UALink-based

- AWS represents a unique case among U.S. hyperscalers, as it currently relies on PCIe as the primary scale-up interconnect within its custom accelerator platforms.   
- AWS's Trainium 2.5-based Teton PDS and Trainium 3-based Teton MAX racks utilize PCIe switch fabrics, with key hardware components supplied by C. This architecture makes AWS the only major hyperscaler currently using PCIe as the main scale-up interconnect in AI clusters.   
- However, AWS plans to transition toward UALink in future generations of its accelerator platforms. Both Trainium 3 and Trainium 4-based rack architectures are expected to adopt UALink once the ecosystem matures, enabling higher bandwidth and improved scaling efficiency. Astera Labs is still expected to be the primary UALink hardware supplier.

# Broadcom, Meta, and OpenAI: Promoting Scale-Up Ethernet (SUE)

- Broadcom is the ecosystem leader behind Scale-Up Ethernet (SUE), an interconnect framework that builds upon standard Ethernet while adding specialized capabilities tailored for AI workloads.   
- SUE enhances Ethernet with features such as optimized congestion control, improved collective communication support, and enhanced latency characteristics for accelerator fabrics.

- Based on current disclosures, Meta and OpenAI are both expected to adopt SUE as a key scale-up connectivity protocol for their internally developed AI accelerators. This approach allows hyperscalers to leverage Ethernet's massive ecosystem while reducing reliance on proprietary GPU interconnect technologies.

![](images/764c043fb0c493732b87202b3c0a1922be69e673f5d9389b7030a6655c6ce85d.jpg)  
EXHIBIT 14: NVIDIA GB200/300 NVL72 expands NVLink in Scale Up domain, theoretically up to 8 adjacent racks

![](images/171ab88799b48a55c82ae86e729cf42ab35fa3c1d6cbcfcaf4e8c1ddd9d3646e.jpg)

![](images/3b3fec7599201dd8b17f0f3f0c361f52c6677862b5c87d8fab933307a194d70e.jpg)  
Source: NVIDIA tech blog, Bernstein analysis

EXHIBIT 15: Tech giants represented by AMD form alliance to launch UALink standard for Scale Up   
![](images/40315d41501c924b4375ac84f3c00e2f963f40af478c04e78913d80bc3964079.jpg)  
Source: UALink Consortium website, Bernstein analysis

EXHIBIT 16: AWS next-gen server racks based-on Trainium 3 use PCIe switches provided by Astera Labs and Broadcom for Scale Up   
![](images/b8163e30fef88e627a8f4d0986a084173cbc49b20b3465b8ab5980ba46de1c70.jpg)  
Source: SemiAnalysis, Bernstein research

# EXHIBIT 17: SUE overcomes the latency limitations of traditional Ethernet, making the standard Ethernet switches with SUE features better suited for AI Scale-Up

![](images/e5b1e0edc0aae4628dc817a86e067ddb8d3c81d3fc42d0fa3364d17cea03df3f.jpg)  
Scale-Up Ethernet (SUE): End-to-end ultra-low latency $< 400$ ns

# Tomahawk Ultra: Ultra-low Latency, High-performance and Reliable Ethernet

Source: Broadcom website, Bernstein analysis

# China Market: CSP-driven protocol Innovation

The competitive landscape in China's scale-up networking market is structurally different from that of the United States. Unlike the U.S. market, where NVIDIA dominates the GPU ecosystem, China lacks a single dominant GPGPU vendor capable of establishing a universal interconnect standard. In addition, technologies such as NVLink Fusion face restrictions in large-scale AI cluster deployments in China. As a result, Chinese CSPs have taken a more proactive role in defining their own scale-up connectivity standards.

In this environment, CSPs rather than chip vendors are emerging as the primary architects of scale-up networking protocols.

# Huawei: unique Unified Bus (UB) Architecture spanning all connectivity layers

- Huawei has advanced one of the most comprehensive approaches to AI interconnect architecture through its Unified Bus (UB) protocol. UB is designed as a unified connectivity framework spanning multiple layers of AI infrastructure, including Scale-Up, Scale-Out, and CPU-centric system communication. Rather than treating these domains as separate networking layers, Huawei aims to standardize the communication fabric across the entire AI data center stack, enabling a consistent protocol architecture from the chip level to the cluster level.   
- A key architectural feature of UB is its fully peer-to-peer (P2P) system design, in which CPUs, NPUs, and memory resources are treated as equal participants within the interconnect fabric rather than following the traditional master-slave hierarchy typically centered on CPUs. Under this model, compute and memory resources can be independently pooled and dynamically allocated, enabling a more flexible infrastructure architecture. By dismantling conventional siloed system designs, UB allows compute, memory, and networking resources to be combined into a logically unified resource pool, improving system utilization and scalability in large AI clusters.   
- UB also introduces a shared disaggregated memory architecture, in which CPU-attached DRAM can be accessed by NPUs across the network fabric with relatively uniform bandwidth and latency characteristics. This effectively flattens the traditional memory hierarchy and enables accelerators to access a larger shared memory pool without relying on CPU-mediated data transfers. As a result, the architecture allows direct NPU-to-NPU and NPU-to-memory communication, significantly reducing CPU-related latency.

- Through this combination of protocol unification, resource pooling, and hierarchical simplification, the UB architecture aims to address key bottlenecks in large-scale AI systems, particularly those related to bandwidth constraints, latency overhead, and inefficient resource utilization. Huawei is positioning UB as a foundational interconnect technology for next-generation AI data centers built around heterogeneous computing resources.

# Tencent: Ethernet-based Scale-Up with migration from copper-based to all-optical interconnect

Tencent has adopted an Ethernet-based approach to scale-up connectivity and is pursuing a technology roadmap that gradually transitions from copper-based interconnects toward an all-optical architecture. This strategy allows Tencent to leverage the maturity and ecosystem advantages of Ethernet while incrementally enhancing bandwidth, transmission distance, and cluster scalability.

- The 1st-gen ETH-X: Released as a prototype in Apr 2025, the initial ETH-X architecture enables high-density intra-rack connectivity. 64 GPUs within a single rack are interconnected using Ethernet with RoCEv2 capabilities, supported by Broadcom Tomahawk 5 (51.2 Tbps) switching silicon and networking hardware modules provided by Ruijie Networks. The system relies on a copper backplane, using AEC or DAC for short-distance intra-rack links. ETH-X also introduces several architectural enhancements to improve accelerator communication efficiency. These include Direct Access, which allows a GPU core to directly read or write remote HBM memory, and Direct Copy, which enables bulk HBM-to-HBM data transfers through a dedicated copy engine. In addition, Tencent has implemented several deep optimizations on top of standard Ethernet protocols, including Link Layer Retry (LLR) for reliable lossless transmission, Credit-Based Flow Control (CBFC) for congestion management, and Protocol Header Reduction (PRI) to compress packet headers. Together, these enhancements increase effective transmission efficiency by more than $30\%$ compared with conventional Ethernet implementations.   
- The 2nd-gen ETH-X Ultra: still under development, ETH-X Ultra architecture will migrate from copper interconnects to an all-optical networking design. While still based on Ethernet, ETH-X Ultra is expected to leverage LPO or CPO to significantly extend transmission distances, from less than 3 meters in copper-based systems to potentially more than 10 kilometers using optical links. This shift would enable accelerators located in different racks or even separate data center rooms to operate as part of a tightly coupled compute domain. Under this architecture, the Scale-Up network could expand from a single-rack system to a multi-rack configuration of up to eight racks, or roughly 512 GPUs, functioning as a single logical supernode.   
- Tencent's long-term vision includes the fusion of Scale-up and Scale-out networks into a single, unified Ethernet fabric. This will be supported by the GNAI (General Network AI) unified programming interface, which aims to decouple the underlying hardware from the AI applications, allowing developers to treat the entire data center as a single heterogeneous compute entity.

# ByteDance: Ethernet-based Scale Up

ByteDance has adopted an Ethernet-based scale-up interconnect in its Dayu AI rack architecture, reflecting the company's strategy of leveraging open networking ecosystems while developing customized protocol optimizations for accelerator workloads. At the core of this architecture is EthLink, a proprietary protocol developed by ByteDance on top of the Ethernet physical layer.

- EthLink introduces several enhancements over conventional Ethernet. It supports dual communication semantics, combining load/store memory operations for low-latency small-data access with RDMA-style message passing for high-bandwidth bulk transfers. ByteDance also optimizes the protocol stack using an Optimized EthLink Forwarding Header (OEFH), a compact 6-byte header that replaces the standard Ethernet, IP, and UDP headers, improving payload efficiency for the small, latency-sensitive transactions common in AI workloads. In addition, EthLink implements lossless transmission mechanisms, including Link Layer Retry (LLR) and Credit-Based Flow Control (CBFC), ensuring reliable data delivery within the accelerator fabric.   
- Through these optimizations, a single EthLink scale-up domain can support up to 1,024 GPU nodes, enabling large accelerator clusters to operate as tightly coupled compute systems.

Alibaba: UALink for Scale Up in its x-Dragon super cluster.

Alibaba's AI infrastructure roadmap has evolved through several stages as the scale of its training clusters has expanded.

- Earlier generations of Alibaba's X-Dragon architecture relied on PCIe-based connectivity within small nodes consisting of 8 GPUs.   
- As cluster sizes increase to rack-level, Alibaba transitioned toward Ethernet-based scale-up networking, using RoCEv2 and SUE to enable xPU-to-xPU intra-rack communication up to 64 GPUs. In this configuration, Broadcom or NVIDIA Ethernet switches are used, enabling significantly higher aggregate bandwidth compared with PCIe-based architectures.   
- Looking ahead, Alibaba plans to adopt the UALink for next-generation AI Scale-Up domain. In the upcoming Panjiu AL128 AI supernode architecture, Alibaba is expected to deploy UALink 1.0 as the primary scale-up interconnect. The architecture is intended to support unified memory access across accelerators, allowing compute nodes to share memory resources more efficiently and improving the performance of distributed training workloads. UALink is designed to deliver Pb/s-scale aggregate bandwidth and nanosecond-level latency. In addition, the UALink switching architecture is expected to support cluster expansion up to approximately 1,024 nodes, allowing Alibaba to build large-scale AI supernodes with significantly higher communication efficiency than traditional PCIe or Ethernet-only architectures.

EXHIBIT 18: Huawei utilizes 2-layer UB switches to build Scale-Up domain with 384 NPUs in a Supernode   
![](images/c10bc2e4d61c9100c08768f814b8f9e5d89b91d13eb3604947f99c28834c0df0.jpg)  
Source: Pengfei Zuo, Huimin Lin, Junbo Deng, et al. Serving Large Language Models on Huawei CloudMatrix384. arXiv preprint arXiv:2506.12708, 2025. Bernstein analysis

# EXHIBIT 19: Tencent enhances Ethernet to create the ETH-X protocol for scale-up, enabling connectivity of up to 512 accelerators across 8 racks

![](images/5f382faf4bd979cb3930bf39e13b920c5012bbe87f3b887c8eca30e758fa0719.jpg)  
Architecture of ETH-X rack

![](images/915e9aa48bf746d8a7a399d82d3d618a22489ed3a8aaa9dbecf0fc07c78fe48c.jpg)  
B2B connection and Scale up connection of Tencent ETH-X

Configuration of ETH-X architecture   

<table><tr><td colspan="2">Pod configuration</td></tr><tr><td># of racks per super pod</td><td>16-160 racks (1k-10k GPUs)</td></tr><tr><td># of computing tray per rack</td><td>16 trays (64 GPUs)</td></tr><tr><td># of xPUx per computing tray</td><td>4 GPUs + 1 CPUs</td></tr><tr><td># of switch tray per rack</td><td>8 or 12 trays</td></tr><tr><td># of switches per SW tray</td><td>2 units of switches @25.6T bandwidth; 1 unit of switch @51.2T bandwidth</td></tr><tr><td colspan="2">Scale out</td></tr><tr><td>Scale out protocol</td><td>Ethernet in RoCEv2</td></tr><tr><td>Connectivity hardware</td><td>1 piece of RoCEv2 NIC per compute tray; 800G leaf switch (Arista 7800R4); 800G spine switch (Broadcom Tomahawk5)</td></tr><tr><td colspan="2">Scale up</td></tr><tr><td>Scale up protocol</td><td>ETH-X developed by Tencent, optimized on top of Ethernet</td></tr><tr><td>Ratio of scale up switch to GPU</td><td>1:5.33-8 (in condition of Broadcom Tomahawk 5 @51.2T, 1 piece per tray)</td></tr><tr><td colspan="2">CPU-centric connectivity</td></tr><tr><td>Ratio of PCIe switch to GPU</td><td>1:4 (1 unit of Broadcom PCIe 5.0 SW per compute tray)</td></tr><tr><td>Ratio of PCIe retimer to GPU</td><td>NA</td></tr></table>

Source: ODCC white paper, Bernstein analysis

# EXHIBIT 20: Optimizing Ethernet, ByteDance launches Ethlink for Scale Up, connecting up to 1024 XPUs

![](images/114b7f36257181797ca9a87857db207f079b76488227bb2ca98c4c128ce12efb.jpg)  
Scale up network of Bytedance Dayu computing node

![](images/45c3d1fd869dbc48321f2eed0b6bf864aadeb26e5ecae1f5806371169c236eb5.jpg)  
Ethlink topology architecture

<table><tr><td colspan="2">Pod configuration</td></tr><tr><td># of pods per cluster</td><td>Up to 24 pods maximum (12,288 GPUs)</td></tr><tr><td># of servers per pod</td><td>64 servers (512 GPUs)</td></tr><tr><td># of GPUx per server</td><td>8 GPUs</td></tr><tr><td># of CPUx per server</td><td>2 CPUs</td></tr><tr><td># of NIC per server</td><td>8 NICs (in 200G)</td></tr><tr><td colspan="2">Scale up</td></tr><tr><td>Scale up protocol</td><td>ETHLink developed by Bytedance, optimized on top of Ethernet</td></tr><tr><td>Ratio of scale up switch to GPU</td><td>1:36 (three-layer CLOS: 8 units of Broadcom Tomahawk 4/5 ethernet switches for ToR and 6 units for other layers per pod)</td></tr><tr><td colspan="2">CPU-centric connectivity</td></tr><tr><td>Ratio of PCIe switch to GPU</td><td>1:2 (4 pieces of Broadcom PEX89104 PCIe5.0 switch per server)</td></tr><tr><td>Ratio of PCIe retimer to GPU</td><td>NA</td></tr></table>

+ Reasons why Bytedance opts for ethernet-based scale up protocol: 1) Ethernet bandwidth doubles every ~18 months, staying 2-3 generations ahead of PCIe; 2) as an open system, Ethernet enables cost-effective large-scale deployment

Source: Ziheng Jiang, et al. MegaScale: Scaling Large Language Model Training to More Than 10,000 GPUs [C]// NSDI '24. ByteDance GPU Scale-up Interconnect Technology White Paper. Bernstein analysis

# EXHIBIT 21: Ali's ALink refines UALink, powering Scale-Up connectivity of 128 XPUs in 1 rack or even up to 512 XPUs across 4 racks

ALink switch trays for scale up are configured via orthogonal midplane-less

![](images/339780229a92443364ecb8059d03b6cf850ae8b1cf849c1f547d09d83cb2cc43.jpg)

2 PCIe switches for B2B connection in each GPU compute tray

![](images/2ae065530023f270472bd490a22057eb55da2a48b1ee96d540f94a82cc5f0565.jpg)

Configuration of Panjiu AL128/UPN512 architecture

<table><tr><td colspan="2">Pod configuration</td></tr><tr><td># of racks per super pod</td><td>Up to 128 racks (15k xPUs)</td></tr><tr><td># of racks per ultra network</td><td>4 racks (512 xPUs) under UPN512</td></tr><tr><td># of computing tray per rack</td><td>32 Xpu trays (128 xPUs) + 16 CPU trays (32 CPUs)</td></tr><tr><td># of xPUx per computing tray</td><td>4 xPUs; 2 CPUs</td></tr><tr><td># of switch tray per rack</td><td>16 trays</td></tr><tr><td># of switches per SW tray</td><td>1-2 units of Alink switches</td></tr><tr><td colspan="2">Scale out</td></tr><tr><td>Scale out protocol</td><td>Ethernet w/ RoCEv2 &amp; eRDMA</td></tr><tr><td>Connectivity hardware</td><td>Two-layer CLOS: leaf switch + spine switch</td></tr><tr><td colspan="2">Scale up</td></tr><tr><td>Scale up protocol</td><td>In-house ALink, based on UALink</td></tr><tr><td>Ratio of scale up switch to GPU</td><td>1:4-8 (1-2 Alink SWs per switch tray; connect with GPU via copper cables)</td></tr><tr><td colspan="2">Board-to-Board connection (B2B)</td></tr><tr><td>Ratio of PCIe switch to GPU</td><td>1:2 (2 units per GPU tray)</td></tr><tr><td>Ratio of PCIe retimer to GPU</td><td>NA</td></tr></table>

Source: Ali Cloud tech form, Bernstein analysis

# COMPETITION WITHIN SCALE-OUT NETWORK

Compared with Scale-Up networks, Scale-Out networking is more mature, and the protocol competition is therefore less complex. Today, CSPs typically choose between NVIDIA's proprietary InfiniBand and open-standard Ethernet for their Scale-Out fabrics. The main exception is Huawei's UB architecture, developed largely because Huawei faces restrictions in accessing parts of the Ethernet ecosystem.

Ethernet is increasingly challenging InfiniBand's historically dominant position in AI Scale-Out networking. As Ethernet evolves to address its traditional performance limitations, we expect Ethernet's share of Scale-Out fabrics to rise to 40-50% over the next three to five years. Modern Ethernet architectures aim to close the performance gap with InfiniBand by achieving three key capabilities: ultra-low latency, lossless data transport, and advanced congestion management:

- RDMA integration to reduce latency: Traditional Ethernet relies on the host CPU and operating system kernel to manage data transmission, which introduces latency and processing overhead. Modern AI clusters instead use RoCE v2 (RDMA over Converged Ethernet) to enable Remote Direct Memory Access (RDMA) over Ethernet. RDMA allows data to move directly between GPU memories without CPU or OS involvement, significantly reducing network overhead and enabling microsecond-level latency comparable to IB.   
- Lossless transport through Flow Control and Buffering: Standard Ethernet is inherently lossy, meaning packets may be dropped during congestion. Al training workloads are highly sensitive to packet loss, making lossless networking critical. Modern Ethernet fabrics therefore use several mechanisms to minimize packet drops. Priority-based Flow Control (PFC) and Explicit Congestion Notification (ECN) work together to regulate traffic and signal congestion to end hosts, forming the basis of DCQCN congestion management. Virtual Output Queuing (VOQ) eliminates Head-of-Line Blocking (HOLB) by assigning dedicated queues to each output port, preventing congestion on one path from affecting others. Deep switch buffering, used in platforms such as Broadcom's Jericho series, helps absorb temporary traffic bursts and reduces packet loss during congestion events.   
- Advanced traffic management to handle elephant flows: Al training generates a small number of extremely large data transfers known as "elephant flows." Modern Ethernet fabrics manage these flows through: 1) Packet spraying: which distributes packets across multiple network paths. 2) Adaptive routing, which dynamically selects paths based on network conditions. 3) Flexible packet ordering, supported by SmartNICs and DPUs that reorder packets arriving out of sequence.

Meanwhile, Ethernet fabrics offer greater theoretical scalability, supporting networks of up to $\sim 1$ million GPUs, compared with 48k GPUs restriction for InfiniBand fabrics. Ethernet also provides a lower cost per unit of bandwidth, with InfiniBand typically carrying $1 - 1.5\times$ higher ASPs. As a result, many CSPs are shifting toward modernized Ethernet for Scale-Out connectivity, although InfiniBand remains common in clusters built around NVIDIA's vertically integrated stack. NVIDIA itself now supports both approaches with Spectrum-X Ethernet and Quantum-X InfiniBand platforms.

Meta deploys both Ethernet and InfiniBand in its Scale-Out networks. Historically reliant on InfiniBand due to limited internal networking expertise, Meta is now expanding Ethernet deployments using RoCE v2, including validation on clusters of roughly 24k GPUs.

Microsoft remains the largest InfiniBand adopter, with most OpenAI training clusters using InfiniBand fabrics. However, clusters built around Microsoft's in-house AI ASICs are expected to use Ethernet.

AWS has pursued the most aggressive in-house networking development strategy, designing its own NICs and switches manufactured by ODM partners. Ethernet switches paired with K2v6 NICs support the Scale-Out networking of Trainium-based clusters.

Google uses a unique architecture combining optical circuit switches (OCS) in the leaf-spine layer with Ethernet switches at the top-of-rack (ToR). While this enables dynamic optical topology reconfiguration, the complexity and capital required make widespread adoption by other CSPs unlikely.

EXHIBIT 22: We expect Ethernet and alternative interconnect protocols to steadily gain share at the expense of InfiniBand in scale-out deployments   
![](images/564565a3084f906d2b2c30a141016de0a79c5168ca171b866112ec929b711c8d.jpg)  
Source: Bernstein analysis and estimates

# APPENDIX: MOE LLM ARCHITECTURE INCREASES DEMAND TO NETWORKING

The rise of MoE (mixture-of-experts) architectures, popularized by DeepSeek, has intensified the reliance to on superior networking. MoE models introduce structural sparsity that requires frequent All-to-All communication across the entire fabric. Consequently, we project a structural shift in the Al infrastructure chain skewing toward network vendors. Hardware performance in this MoE era is no longer defined primarily by the compute power of a single chip, but by the efficiency of the entire cluster. Al infrastructure is therefore evolving from "compute-centric" silos to "network-centric" supernodes, where memory and compute resources are pooled globally.

EXHIBIT 23: In the MoE model, multiple sets of engaged experts can trigger unpredictable traffic spikes and require All-to-All dynamic routing. Hence, networking becomes more critical for MoE.

![](images/736f97e09efb6b2c959e3b39c753b0934544b2a44743a5d301b4136f0bbb171f.jpg)  
Source: company reports, Bernstein analysis

BERNSTEIN TICKER TABLE   

<table><tr><td></td><td></td><td></td><td colspan="3">20 Mar 2026</td><td>TTM</td><td colspan="4">Reported EPS</td><td colspan="3">Reported P/E (x)</td></tr><tr><td>Ticker</td><td>Rating</td><td>Cur</td><td>Closing Price</td><td>Price Target</td><td>Rel. Perf.</td><td>Cur</td><td>2024A</td><td>2025E</td><td>2026E</td><td>2024A</td><td>2025E</td><td>2026E</td><td></td></tr><tr><td>688041.CH (Hygon)</td><td>O</td><td>CNY</td><td>216.42</td><td>280.00</td><td>21.7%</td><td>CNY</td><td>0.83</td><td>1.35</td><td>2.42</td><td>260.7</td><td>160.4</td><td>89.5</td><td></td></tr><tr><td>688256.CH (Cambricon)</td><td>O</td><td>CNY</td><td>1,025.00</td><td>2,000.00</td><td>22.8%</td><td>CNY</td><td>(1.09)</td><td>5.38</td><td>11.26</td><td>(940.4)</td><td>190.4</td><td>91.0</td><td></td></tr><tr><td>NVDA (NVIDIA)</td><td>O</td><td>USD</td><td>172.70</td><td>300.00</td><td>30.8%</td><td>USD</td><td>4.77</td><td>8.88</td><td>11.94</td><td>36.2</td><td>19.4</td><td>14.5</td><td></td></tr><tr><td>AVGO (Broadcom)</td><td>O</td><td>USD</td><td>310.51</td><td>525.00</td><td>48.1%</td><td>USD</td><td>6.82</td><td>11.38</td><td>17.73</td><td>45.5</td><td>27.3</td><td>17.5</td><td></td></tr><tr><td>ASIAX</td><td></td><td></td><td>1,692.77</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>SPX</td><td></td><td></td><td>6,506.48</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

O - Outperform, M - Market-Perform, U - Underperform, NR - Not Rated, CS - Coverage Suspended   
NVDA, AVGO estimate is Adjusted EPS; NVDA, AVGO valuation is Adjusted P/E (x); NVDA base year is 2026; AVGO base year is 2025;   
Source: Bloomberg, Bernstein estimates and analysis.

# I. REQUIRED DISCLOSURES

References to "Bernstein" or the "Firm" in these disclosures relate to the following entities: Bernstein Institutional Services LLC (April 1, 2024 onwards), Sanford C. Bernstein & Co., LLC (pre April 1, 2024), Bernstein Autonomous LLP, BSG France S.A. (April 1, 2024 onwards), Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司, Sanford C. Bernstein (Canada) Limited, Sanford C. Bernstein (India) Private Limited (SEBI registration no. INH000006378), Sanford C. Bernstein (Singapore) Private Limited, Sanford C. Bernstein Japan KK（サング�・C・バーニスロー株式会社）and analysts employed by Société Générale Africa Technologies & Services to produce Bernstein research under a Global Services Agreement in place between Bernstein and Société Générale.

Bernstein is part of a joint venture between Société Générale (SG) and AllianceBernstein, L.P. (AB). Unless specifically noted otherwise, for purposes of these disclosures, references to Bernstein's "affiliates" relate to both SG and AB and their respective affiliates.

# VALUATION METHODOLOGY

# Hygon Information Technology Co Ltd

We value Hygon (PT of CNY 280) at 80x Price to EPS (P/E) multiple at 2027 EPS of 3.48 RMB.

# Cambricon Technologies Corp Ltd

For Cambricon (PT of CNY 2,000), we apply a 90x Price to EPS (P/E) multiple at 2027 EPS of 21.80 RMB.

# NVIDIA Corp

We apply a ~25x multiple to our FY28 (CY27) non-GAAP EPS estimate of $11.94 and set our price target at $300.

# Broadcom Inc

For AVGO, we apply a ~30x multiple to our FY2027 pro-forma EPS estimate ($17.73) equating to a $525 price target.

# RISKS

# Hygon Information Technology Co Ltd

Downside risks:

- Failure to develop future generation of server CPU products or keep up with the technology iteration with Intel/AMD.   
- Supply chain risks associated with AMD technology authorization and advanced node foundry capacity due to Hygon being added to the US BIS' Entity List.   
- The risks associated with slowing down of China's Xinchuang server deployment in coming years, due to a weaker than expected China macroeconomics.   
- Given Hygon is on the Entity List, the US and its Western allies may continue to impose increasingly stringent sanctions on the company.

# Cambricon Technologies Corp Ltd

Downside risks:

- Failure to commercialize next-gen AI chips or secure sufficient domestic advanced node production capacity may lead to severe de-rating;   
- Cambricon may lose market share due to increased competition from other emerging Al chip suppliers in the domestic market;

- Given Cambricon is on the Entity List, the US and its Western allies may continue to impose increasingly stringent sanctions on the company.

# NVIDIA Corp

Downside risks to our price target include potential for lumpiness in near-term business trends, slower than expected revenue growth in key end markets (impacting the stock's multiple and reducing opex leverage), risk of competitors pressuring share or pricing, customers migrating to internal silicon, and/or regulatory risks around technology exports.

# Broadcom Inc

Downside risks to our price target on AVGO include unexpected AI weakness or air pocket, share and/or socket losses at key customers, failure to execute on targeted merger synergies, lack of cash return, and unexpected changes to top management.

# RATINGS DEFINITIONS, BENCHMARKS AND DISTRIBUTION

# EQUITY RATINGS DEFINITIONS

# Bernstein brand

The Bernstein brand rates stocks based on forecasts of relative performance for the next 12 months versus the S&P 500 for stocks listed on the U.S. and Canadian exchanges, versus the Bloomberg Europe Developed Markets Large and Mid Cap Price Return Index EUR (EDME) for stocks listed on the European exchanges and emerging markets exchanges outside of the Asia Pacific region, versus the Bloomberg Japan Large and Mid Cap Price Return Index USD (JPL) for stocks listed on the Japanese exchanges, and versus the Bloomberg Asia ex-Japan Large and Mid Cap Price Return Index (ASIAX) for stocks listed on the Asian (ex-Japan) exchanges -unless otherwise specified.

The Bernstein brand has three categories of ratings:

- Outperform: Stock will outpace the market index by more than 15 pp   
- Market-Perform: Stock will perform in line with the market index to within $+/-15$ pp   
- Underperform: Stock will trail the performance of the market index by more than 15 pp

Coverage Suspended: Coverage of a company under the Bernstein research brand has been suspended. Ratings and price targets are suspended temporarily, are no longer current, and should therefore not be relied upon.

Not Rated: A rating assigned when the stock cannot be accurately valued, or the performance of the company accurately predicted, at the present time. The covering analyst may continue to publish research reports on the company to update investors on events and developments.

Not Covered (NC) denotes companies that are not under coverage.

Bernstein brand stock ratings are based on a 12-month time horizon.

# Autonomous brand - common stocks

The Autonomous brand rates common stocks as indicated below. As our benchmarks we use the Bloomberg Europe 500 Banks And Financial Services Index (BEBANKS) and Bloomberg Europe Dev Mkt Financials Large and Mid Cap Price Ret Index EUR (EDMFI) index for developed European banks and Payments, the Bloomberg Europe 500 Insurance Index (BEINSUR) for European insurers, the S&P 500 and S&P Financials for US banks and Payments coverage, S5LIFE for US Insurance, the S&P Insurance Select Industry (SPSIINS) for US Non-Life Insurers coverage, and the Bloomberg Emerging Markets Financials Large, Mid and Small Cap Price Return Index (EMLSF) for emerging market banks and insurers and Payments. Ratings are stated relative to the sector (not the market).

The Autonomous brand has three categories of common stock ratings:

- Outperform (OP): Stock will outpace the relevant index by more than 10 pp   
Neutral (N): Stock will perform in line with the market index to within $+/-10$ pp

- Underperform (UP): Stock will trail the performance of the relevant index by more than 10 pp

Coverage Suspended: Coverage of a company under the Autonomous research brand has been suspended. Ratings and price targets are suspended temporarily, are no longer current, and should therefore not be relied upon.

Not Rated: A rating assigned when the stock cannot be accurately valued, or the performance of the company accurately predicted, at the present time. The covering analyst may continue to publish research reports on the company to update investors on events and developments.

Those denoted as 'Feature' (e.g., Feature Outperform FOP, Feature Under Outperform FUP) are our core ideas.

Not Covered (NC) denotes companies that are not under coverage.

Autonomous brand common stock ratings are based on a 12-month time horizon.

# Autonomous brand - preferred stocks

The Autonomous brand has three categories of preferred stock ratings:

- Outperform (OP): The total return of the preferred instrument is expected to outperform preferred securities of other issuers operating in similar sectors or rating categories over the next six months.   
- Neutral (N): The total return of the preferred instrument is expected to perform in line with preferred securities of other issuers operating in similar sectors or rating categories over the next six months.   
- Underperform (UP): The total return of the preferred instrument is expected to underperform preferred securities of other issuers operating in similar sectors or rating categories over the next six months.

Autonomous preferred stock ratings are based on a 6-month time horizon.

# AUTONOMOUS CREDIT RESEARCH

Where this report contains investment recommendations for credit instruments, as defined in article 3(1)(35) of the Market Abuse Regulation, the information below is presented to comply with its disclosure requirements.

The report may also include reference(s) to published opinions by other Autonomous or Bernstein analysts covering the equity securities of the issuer(s) referenced herein. Please note an investment recommendation for credit instruments published by the author(s) of this report may differ from the published view of the analyst covering equity securities for the issuer(s) contained in this report and vice versa.

# CREDIT RATINGS DEFINITIONS

The Autonomous brand has three categories of credit ratings:

- Credit Outperform (C-OP): The total return of the Reference Credit Instrument is expected to outperform the credit spread of bonds of other issuers operating in similar sectors or rating categories over the next six months.   
- Credit Neutral (C-N): The total return of the Reference Credit Instrument is expected to perform in line with the credit spread of bonds of other issuers operating in similar sectors or rating categories over the next six months.   
- Credit Underperform (C-UP): The total return of the Reference Credit Instrument is expected to underperform the credit spread of bonds of other issuers operating in similar sectors or rating categories over the next six months.

Autonomous credit ratings are based on a 6-month time horizon.

A list of all investment recommendations produced by the author(s) of this report alongside credit ratings history are available upon request.

It is at the sole discretion of the Firm as to when to initiate, update and cease research coverage. The Firm has established, maintains and relies on information barriers to control the flow of information contained in one or more areas (i.e. the private side) within the Firm, and into other areas, units, groups or affiliates (i.e. public side) of the Firm

DISTRIBUTION OF EQUITY RATINGS/INVESTMENT BANKING SERVICES   

<table><tr><td>Equity Rating</td><td>Market Abuse Regulation (MAR) and FINRA Rating Category</td><td>Global Rating Distribution</td><td>Investment Banking Relationships*</td></tr><tr><td>Outperform</td><td>BUY</td><td>51.4%</td><td>16.8%</td></tr><tr><td>Market-Perform (Bernstein Brand) Neutral (Autonomous Brand)</td><td>HOLD</td><td>34.7%</td><td>18.7%</td></tr><tr><td>Underperform</td><td>SELL</td><td>13.9%</td><td>13.4%</td></tr></table>

* These figures represent the percentage of companies within each equity rating category for which affiliates of Bernstein have provided investment banking services within the previous 12 months.  
As of December 31, 2025. All figures are updated quarterly.

# PRICE CHARTS / RATINGS AND PRICE TARGET HISTORY

Prior to April 1, 2024, Sanford C. Bernstein & Co., LLC. issued the ratings and price target information in the graph(s) below for the following companies: NVIDIA Corp and Broadcom Inc.

![](images/92e10a126db53964f96e8954d4398ddab01a8aa27ba692d2256f96a485f806e5.jpg)  
Hygon Information Technology Co Ltd (688041.CH) Rating History for Bernstein as of 03/20/2026

![](images/205bd2eacd70becaa5696fc6f2d2822d4e97ba19f454792211ccf3ed877d4728.jpg)  
Cambricon Technologies Corp Ltd (688256.CH) Rating History for Bernstein as of 03/20/2026

![](images/f49c8ad4243e23820fd8781d2fa6ac2e9175bca577cd0bc24187bd4bf27a1e5b.jpg)  
NVIDIA Corp (NVDA) Rating History for Bernstein as of 03/20/2026

![](images/b6c5ad912d5887c556c4e42e35d700f24b3e6b608a5f05f31a54021810a4c0d2.jpg)

![](images/45bbb80d45444c5a35d8aeada5553b4e6057a4f637b37a654e27828441e8e082.jpg)  
Broadcom Inc (AVGO) Rating History for Bernstein as of 03/20/2026

![](images/78033c76276c719beda0ea4bccb7ee41c0fd8ca2bb2bbc58c9012b03b6fdb3cc.jpg)

All price target and closing price data in the chart(s) above are denominated in the currency noted in the Ticker Table of this report.

# CONFLICTS OF INTEREST

All statements in this report attributable to Gartner represent Bernstein's interpretation of data, research opinion or viewpoints published as part of a syndicated subscription service by Gartner, Inc., and have not been reviewed by Gartner. Each Gartner publication speaks as of its original publication date (and not as of the date of this report). The opinions expressed in Gartner publications are not representations of fact, and are subject to change without notice.

Stacy A. Rasgon maintains long positions in various crypto currencies.

Bernstein Autonomous LLP or BSG France SA, beneficially, has either a net long or short position of $0.5\%$ or more of the total issued share capital of a class of common equity securities of the following MiFID eligible securities: Broadcom Inc.

Bernstein has received compensation for non-investment banking securities-related products or services in the previous twelve months from the following clients: NVIDIA Corp.

Certain affiliates of Bernstein act as market maker or liquidity provider in the equities securities of: NVIDIA Corp and Broadcom Inc.

Certain affiliates of Bernstein act as market maker or liquidity provider in the debt securities of: Broadcom Inc.

# OTHER MATTERS

The legal entity(ies) employing the analyst(s) listed in this report, and their location, can be determined by the country code of their phone number, as follows:

+1 Bernstein Institutional Services LLC; New York, New York, USA

+44 Bernstein Autonomous LLP; London UK

+212 Société Générale Africa Technologies & Services; Casablanca, Morocco

+33 BSG France S.A.; Paris, France

+34 BSG France S.A.; Madrid, Spain

+41 Bernstein Autonomous LLP; Geneva, Switzerland

+49 BSG France S.A.; Frankfurt, Germany

+91 Sanford C. Bernstein (India) Private Limited; Mumbai, India

+852 Sanford C. Bernstein (Hong Kong) Limited 盛博香港有限公司; Hong Kong, China

+65 Sanford C. Bernstein (Singapore) Private Limited; Singapore

+81 Sanford C. Bernstein Japan KK; Tokyo, Japan

Where this report has been prepared by research analyst(s) employed by a non-US affiliate, such analyst(s), is/are (unless otherwise expressly noted below) not registered as associated persons of Bernstein Institutional Services LLC or any other SEC-registered broker-dealer and are not licensed or qualified as research analysts with FINRA. Accordingly, such analyst(s) may not be subject to FINRA's restrictions regarding (among other things) communications by research analysts with a subject company, interactions between research analysts and investment banking personnel, participation by research analysts in solicitation and marketing activities relating to investment banking transactions, public appearances by research analysts, and trading securities held by a research analyst account.

Where this report has been prepared by research analyst(s) employed by Société Générale Africa Technologies & Services (part of the Société Générale group of companies), it has been prepared on behalf of a Bernstein company under a Global Services Agreement in place between Bernstein and Société Générale.

# CERTIFICATION

Each research analyst listed in this report, who is primarily responsible for the preparation of the content of this report, certifies that all of the views expressed in this publication accurately reflect that analyst's personal views about any and all of the subject securities or issuers and that no part of that analyst's compensation was, is, or will be, directly or indirectly, related to the specific recommendations or views in this publication.

# II. ADDITIONAL GLOBAL CONFLICT DISCLOSURES

It is at the sole discretion of the Firm as to when to initiate, update and cease research coverage. The Firm has established, maintains and relies on information barriers to control the flow of information contained in one or more areas (i.e., the private side) within the Firm, and into other areas, units, groups or affiliates (i.e., public side) of the Firm.

# III. OTHER IMPORTANT INFORMATION AND DISCLOSURES

Separate branding is maintained for "Bernstein" and "Autonomous" research products.

- Bernstein produces a number of different types of research products including, among others, fundamental analysis and quantitative analysis under both the "Autonomous" and "Bernstein" brands. Recommendations contained within one type of research product may differ from recommendations contained within other types of research products, whether as a result of differing time horizons, methodologies or otherwise. Furthermore, views or recommendations within a research product issued under one brand may differ from views or recommendations under the same type of research product issued under the other brand. The Research Ratings System for the two brands and other information related to those Rating Systems are included in the previous section.

- Autonomous operates as a separate business unit within the following entities: Bernstein Institutional Services LLC, Bernstein Autonomous LLP, Sanford C. Bernstein (Hong Kong) Limited, and Sanford C. Bernstein (India) Private Limited. For information relating to "Autonomous" branded products (including certain Sales materials) please visit: www.autonomous.com. For information relating to Bernstein branded products please visit: www.bernsteinresearch.com.

Analysts are compensated based on aggregate contributions to the research franchise as measured by account penetration, productivity and proactivity of investment ideas. No analysts are compensated based on performance in, or contributions to, generating investment banking revenues.

This report has been produced by an independent analyst as defined in Article 3 (1)(34)(i) of EU 596/2014 Market Abuse Regulation ("MAR") and the same article of MAR as it forms part of United Kingdom domestic law by virtue of the European Union (Withdrawal) Act 2018.

To our readers in the United States: Bernstein Institutional Services LLC, a broker-dealer registered with the U.S. Securities and Exchange Commission ("SEC") and a member of the U.S. Financial Industry Regulatory Authority, Inc. ("FINRA") is distributing this publication in the United States and accepts responsibility for its contents. Where this material contains an analysis of debt product(s), such material is intended only for institutional investors and is not subject to the US independence and disclosure standards applicable to debt research prepared for retail investors.

Bernstein Institutional Services LLC may act as principal for its own account or as agent for another person (including an affiliate) in sales or purchases of any security which is a subject of this report. This report does not purport to meet the objectives or needs of any specific individuals, entities or accounts.

To our readers in Canada: If this publication pertains to a Canadian domiciled company, it is being distributed in Canada by Sanford C. Bernstein (Canada) Limited, which is licensed and regulated by the Canadian Investment Regulatory Organization. If the publication pertains to a non-Canadian domiciled company, it is being distributed by Bernstein Institutional Services LLC, which is licensed and regulated by both the SEC and FINRA, into Canada under the International Dealers Exemption.

This document may not be passed onto any person in Canada unless that person qualifies as "permitted client" as defined in Section 1.1 of NI 31-103.

To our readers in Brazil: This report has been prepared by Bernstein Institutional Services LLC, and Banco BTG Pactual S.A. ("BTG") is responsible for the distribution of this report in Brazil.

To readers in the United Kingdom: This publication has been issued or approved for issue in the United Kingdom by Bernstein Autonomous LLP, authorised and regulated by the Financial Conduct Authority and located at 60 London Wall, London EC2M 5SH, +44 (0)20-7170-5000. Registered in England & Wales No OC343985.

This document is for distribution only to persons who (i) have professional experience in matters relating to investments falling within Article 19(5) of the Financial Services and Markets Act 2000 (Financial Promotion) Order 2005 (as amended, the "Financial Promotion Order"), (ii) are persons falling within Article 49(2)(a) to (d) ("high net worth companies, unincorporated associations, etc.") of the Financial Promotion Order, (iii) are outside the United Kingdom, or (iv) are persons to whom an invitation or inducement to engage in investment activity (within the meaning of section 21 of the FSMA) in connection with the issue or sale of any securities may otherwise lawfully be communicated or caused to be communicated (all such persons together being referred to as "relevant persons"). This document is directed only at relevant persons and must not be acted on or relied on by persons who are not relevant persons. Any investment or investment activity to which this document relates is available only to relevant persons and will be engaged in only with relevant persons.

To our readers in the member states of the EEA: This publication is being distributed by BSG France SA, which is authorised and regulated by the Autorité de Contrôle Prudentiel et de Résolution (ACPR) and Autorité des Marchés Financiers (AMF).

To our readers in Hong Kong: This publication is being distributed in Hong Kong by Sanford C. Bernstein (Hong Kong) Limited,盛博香港有限公司, which is licensed and regulated by the Hong Kong Securities and Futures Commission (Central Entity No. AXC846) to carry out Type 4 (Advising on Securities) regulated activities and subject to the licensing conditions mentioned in the SFC Public Register (https://www.sfc.hk/publicregWeb/corp/AXC846/details)). This publication is solely for professional investors, as defined in the Securities and Futures Ordinance (Cap. 571). The purpose of this report is solely to provide an analysis of the issuers referred to in this report and is not intended for any purpose contrary to the laws of Hong Kong.

To our readers in Singapore: This publication is being distributed in Singapore by Sanford C. Bernstein (Singapore) Private Limited, only to accredited investors or institutional investors, as defined in the Securities and Futures Act 2001 of Singapore ("SFA"). Recipients in Singapore should contact Sanford C. Bernstein (Singapore) Private Limited in respect of matters arising from, or in connection with, this publication. Sanford C. Bernstein (Singapore) Private Limited is regulated by the Monetary Authority of Singapore and licensed under the SFA as a capital markets services licence holder for dealing in capital markets products that are

securities and collective investment schemes and an exempt financial adviser for advising on, issuing and promulgating analyses and reports on securities. Sanford C. Bernstein (Singapore) Private Limited is registered in Singapore with Company Registration No. 20213710W and located at One Raffles Quay, #27-11 South Tower, Singapore 048583, +65-6230-4612.

To our readers in the People's Republic of China: The securities referred to in this document are not being offered or sold and may not be offered or sold, directly or indirectly, in the People's Republic of China (for such purposes, not including the Hong Kong and Macau Special Administrative Regions or Taiwan, the "PRC") in contravention of any applicable laws of the PRC.

This document does not constitute an offer to sell or the solicitation of an offer to buy any securities in the PRC to any person to whom it is unlawful to make the offer or solicitation in the PRC.

We do not represent that this document may be lawfully distributed, or that any securities may be lawfully offered, in compliance with any applicable registration or other requirements in the PRC, or pursuant to an exemption available thereunder, or assume any responsibility for facilitating any such distribution or offering. In particular, no action has been taken by us which would permit a public offering of any securities or distribution of this document in the PRC. Accordingly, the securities are not being offered or sold within the PRC by means of this document or any other document. Neither this document nor any advertisement or other offering material may be distributed or published in the PRC, except under circumstances that will result in compliance with any applicable laws and regulations.

To our readers in Japan: This publication is being distributed in Japan by Sanford C. Bernstein Japan KK (サングフアーニ・C・バーニスタイnton株式会社), which is registered in Japan as a Financial Instruments Business Operator with the Kanto Local Finance Bureau (registration number: The Director-General of Kanto Local Finance Bureau (FIBO) No.3387) and regulated by the Financial Services Agency. It is also a member of Japan Investment Advisers Association. This publication is solely for qualified institutional investors in Japan only, as defined in Article 2, paragraph (3), items (i) of the Financial Instruments and Exchange Act.

For the institutional client readers in Japan who have been granted access to the Bernstein website by Daiwa Securities Group Inc. ("Daiwa"), your access to this document should not be construed as meaning that Bernstein is providing you with investment advice for any purposes. Whilst Bernstein has prepared this document, your relationship is, and will remain with, Daiwa, and Bernstein has neither any contractual relationship with you nor any obligations towards you.

To our readers in Australia: Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司 is responsible for distributing research in Australia. It is regulated by the Securities and Exchange Commission under U.S. laws, by the Financial Conduct Authority under U.K. laws, which differs from Australian laws. Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司 is exempt from the requirement to hold an Australian financial services license under the Corporations Act 2001 in respect of the provision of the following financial services to wholesale clients:

- providing financial product advice;   
- dealing in a financial product;   
- making a market for a financial product; and   
- providing a custodial or depository service.

To our readers in India: This publication is being distributed in India by Sanford C. Bernstein (India) Private Limited (SCB India) which is licensed and regulated by Securities and Exchange Board of India ("SEBI") as a research analyst entity under the SEBI (Research Analyst) Regulations, 2014, having registration no. INH000006378 and as a stock broker having registration no. INZ000213537. SCB India is currently engaged in the business of providing research and stock broking services. Please refer to www.berneinresearch.in for more information.

- SCB India is a Private limited company incorporated under the Companies Act, 2013, on April 12, 2017 bearing corporate identification number U65999MH2017FTC293762, and registered office at Level 3A, 4th Floor, First International Financial Centre, Plot Nos C-54 and C-55, G Block, Near CBI Office, Bandra Kurla Complex, Bandra (East), Mumbai 400098, Maharashtra, India (Phone No: +91-22-68421401).   
- For details of Associates (i.e., affiliates/group companies) of SCB India, kindly email MUM-BERNSTEIN-InCompliance@bernsteesq.com.   
SCB India does not have any disciplinary history as on the date of this report.   
Except as noted above, SCB India and/or its Associates (i.e., affiliates/group companies), the Research Analysts authoring this report, and their relatives

- do not have any financial interest in the subject company   
- do not have actual/beneficial ownership of one percent or more in securities of the subject company;   
- is not engaged in any investment banking activities for Indian companies, as such;   
have not managed or co-managed a public offering in the past twelve months for any Indian companies;   
have not received any compensation for investment banking services or merchant banking services from the subject company in the past 12 months;   
have not received compensation for brokerage services from the subject company in the past twelve months;   
have not received any compensation or other benefits from the subject company or third party related to the specific recommendations or views in this report; and   
- do not currently, but may in the future, act as a market maker in the financial instruments of the companies covered in the report.   
- do not have any conflict of interest in the subject company as of the date of this report.

- Except as noted above, the subject company has not been a client of SCB India during twelve months preceding the date of distribution of this research report. Neither SCB India nor its Associates (i.e., affiliates/group companies) have received compensation for products or services other than investment banking, merchant banking or brokerage services from the subject company in the past twelve months.   
- The principal research analyst(s) who prepared this report, members of the analysts' team, and members of their households are not an officer, director, employee or advisory board member of the companies covered in the report.   
- Our Compliance officer / Grievance officer is Ms. Rupal Talati, who can be reached at +91-22-68421451, or MUMBERNSTEIN-InCompliance@berneinsg.com / Scbin-investorgrievance@berneinsg.com   
The Research investor charter and Terms & Conditions of SCB India are available on its website and may be accessed at Sanford C. Bernstein (India) Private Limited (https://bernsteinresearch.in/) for your reference.   
- Disclaimer: Registration granted by SEBI, and certification from NISM, is in no way a guarantee of performance of the intermediary or provide any assurance of returns to investors. Investments in securities market are subject to market risks. Read all the related documents carefully before investing.

To our readers in Switzerland: This document is provided in Switzerland by or through Bernstein Autonomous LLP, and is provided only to qualified investors as defined in article 10 of the Swiss Collective Investment Scheme Act ("CISA") and related provisions of the Collective Investment Scheme Ordinance and in strict compliance with applicable Swiss law and regulations. The products mentioned in this document may not be suitable for all types of investors. This document is based on the Directives on the Independence of Financial Research issued by the Swiss Bankers Association (SBA) in January 2008.

To our readers in the Middle East: Bernstein Autonomous LLP, DIFC branch has its principal office at Gate Village 06, DIFC, Dubai, UAE. Bernstein Autonomous LLP, DIFC branch is regulated by the Dubai Financial Services Authority (DFSA) with the registration number CL10040 and is provisioned for Arranging Deals in Investments and Advising on Financial Products. All communications and services are directed at Professional Clients and Market Counterparties only (as defined in the DFSA rulebook). Persons other than Professional Clients and Market Counterparties, such as Retail Clients, are not the intended recipients of our communications or services.

# LEGAL

All research publications are disseminated to our clients through posting on the firm's password protected websites, bernsteinresearch.com and autonomous.com. Certain, but not all, research publications are also made available to clients through third-party vendors or redistributed to clients through alternate electronic means as a convenience.

This publication has been published and distributed in accordance with the Firm's policy for management of conflicts of interest in investment research, a copy of which is available from Bernstein Institutional Services LLC, Director of Compliance, 245 Park

Avenue, New York, NY 10167. Additional disclosures and information regarding Bernstein's business are available on our website www.bernsteinresearch.com.

The securities described herein may not be eligible for sale in all jurisdictions or to certain categories of investors where that permission profile is not consistent with the licenses held by the entities noted herein. This document is for distribution only as may be permitted by law. This publication is not directed to, or intended for distribution to or use by, any person or entity who is a citizen or resident of, or located in any locality, state, country or other jurisdiction where such distribution, publication, availability or use would be contrary to law or regulation or which would subject any of the entities referenced herein or any of their subsidiaries or affiliates to any registration or licensing requirement within such jurisdiction. This publication is based upon public sources we believe to be reliable, but no representation is made by us that the publication is accurate or complete. We do not undertake to advise you of any change in the reported information or in the opinions herein. This publication was prepared and issued by entity referred to herein for distribution to eligible counterparties or professional clients. This publication is not an offer to buy or sell any security, and it does not constitute investment, legal or tax advice. The investments referred to herein may not be suitable for you. Investors must make their own investment decisions in consultation with their professional advisors in light of their specific circumstances. The value of investments may fluctuate, and investments that are denominated in foreign currencies may fluctuate in value as a result of exposure to exchange rate movements. Information about past performance of an investment is not necessarily a guide to, indicator of, or assurance of, future performance.

This report is directed to and intended only for our clients who are "eligible counterparties", "professional clients", "institutional investors" and/or "professional investors" as defined by the aforementioned regulators, and must not be redistributed to retail clients as defined by the aforementioned regulators. Retail clients who receive this report should note that the services of the entities noted herein are not available to them and should not rely on the material herein to make an investment decision. The result of such act will not hold the entities noted herein liable for any loss thus incurred as the entities noted herein are not registered/ authorised/ licensed to deal with retail clients and will not enter into any contractual agreement/arrangement with retail clients. This report is provided subject to the terms and conditions of any agreement that the clients may have entered into with the entities noted herein. All research reports are disseminated on a simultaneous basis to eligible clients through electronic publication to our client portal.

The information in this report was prepared by Bernstein solely for the internal business use of our clients. Clients may store, display, analyze, reformat and print the information in this report for this limited use only. Clients may not copy, alter, create derivative works, resell, reverse engineer, commercially exploit, share or distribute any part of the information contained herein for any purpose without Bernstein's express written consent. These restrictions include extracting data or using the content to develop indices or other products. Further, you may not use this report, or any portion of this report, to train or finetune any third-party machine learning or artificial intelligence system, or as a prompt or input into any such system. You also may not, without Bernstein's express written consent, do any of the foregoing in connection with your own internal machine learning or artificial intelligence system.

Bernstein may use artificial intelligence tools in the preparation of its materials. Any such materials are reviewed by Bernstein's research analysts prior to publication.

This report has been prepared for information purposes only and is based on current public information that we consider reliable, but the entities noted herein do not warrant or represent (express or implied) as to the sources of information or data contained herein are accurate, complete, not misleading or as to its fitness for the purpose intended even though the entities noted herein rely on reputable or trustworthy data providers, it should not be relied upon as such. Opinions expressed are the author(s)' current opinions as of the date appearing on the material only and we do not undertake to advise you of any change in the reported information or in the opinions herein.

This publication was prepared and issued by the entity referred to herein for distribution to eligible counterparties or professional clients. The information in this report is intended for general circulation and does not constitute an offer to buy or sell any security, investment, legal or tax advice nor a personal recommendation, as defined by any of the aforementioned regulators. It does not take into account the particular investment objectives, financial situations, or needs of individual investors. The report has not been reviewed by any of the aforementioned regulators and does not represent any official recommendation from the aforementioned regulators. The investments referred to herein may not be suitable for you. Investors must make their own investment decisions in consultation with advice sought from a financial adviser regarding the suitability of the investment product, taking into account the specific investment objectives, financial situation or particular needs of any recipient of the recommendation, before the recipient makes a commitment to purchase the investment product.

The analysis contained herein is based on numerous assumptions. Different assumptions could result in materially different results. The information in this report does not constitute, or form part of, any offer to sell or issue, or any offer to purchase or subscribe for shares, or to induce engage in any other investment activity. The value of any securities or financial instruments mentioned in this report may fluctuate subject to market conditions. Information about past performance of an investment is not necessarily a guide to, indicative of, or assurance of future performance. Estimates of future performance mentioned by the research analyst in this report are based on assumptions that may not be realized due to unforeseen factors like market

volatility/fluctuation. In relation to securities or financial instruments denominated in a foreign currency other than the clients' home currency, movements in exchange rates will have an effect on the value, either favorable or unfavorable. Before acting on any recommendations in this report, recipients should consider the appropriateness of investing in the subject securities or financial instruments mentioned in this report and, if necessary, seek for independent professional advice.

The securities described herein may not be eligible for sale in all jurisdictions or to certain categories of investors where that permission profile is not consistent with the licenses held by the entities noted herein. This document is for distribution only as may be permitted by law. It is not directed to, or intended for distribution to or use by, any person or entity who is a citizen or resident of or located in any locality, state, country or other jurisdiction where such distribution, publication, availability or use would be contrary to law or regulation or would subject the entities noted herein to any regulation or licensing requirement within such jurisdiction.

Source: Bloomberg Index Services Limited. BLOOMBERG® is a trademark and service mark of Bloomberg Finance L.P. and its affiliates (collectively "Bloomberg"). Bloomberg or Bloomberg's licensors own all proprietary rights in the Bloomberg Indices. Neither Bloomberg nor Bloomberg's licensors approves or endorses this material, or guarantees the accuracy or completeness of any information herein, or makes any warranty, express or implied, as to the results to be obtained therefrom and, to the maximum extent allowed by law, neither shall have any liability or responsibility for injury or damages arising in connection therewith.

No part of this material may be reproduced, distributed or transmitted or otherwise made available without prior consent of the entities noted herein. Copyright Bernstein Institutional Services LLC Bernstein Autonomous LLP, BSG France S.A., Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司，Sanford C. Bernstein (Canada) Limited, Sanford C. Bernstein (India) Private Limited (SEBI registration no. INH000006378), Sanford C. Bernstein (Singapore) Private Limited and Sanford C. Bernstein Japan KK（サングフア・C・バーニスロー株式会社). All rights reserved. The trademarks and service marks contained herein are the property of their respective owners. Any unauthorized use or disclosure is strictly prohibited. The entities noted herein may pursue legal action if the unauthorized use results in any defamation and/or reputational risk to the entities noted herein and research published under the Bernstein and Autonomous brands.