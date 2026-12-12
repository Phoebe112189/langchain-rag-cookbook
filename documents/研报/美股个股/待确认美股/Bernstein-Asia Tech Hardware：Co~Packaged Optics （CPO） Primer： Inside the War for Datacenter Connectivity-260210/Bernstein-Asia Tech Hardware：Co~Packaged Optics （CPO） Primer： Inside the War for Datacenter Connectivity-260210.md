# Asia Tech Hardware

# Co-Packaged Optics (CPO) Primer: Inside the War for Datacenter Connectivity

![](images/b7657bc3ef969ce690254b988bc9d67adfa7893a8f9dcb9f8216a646f174aabd.jpg)

Alex Wang, CFA

+852 2123 2613

alex.wang@bernsteinsg.com

![](images/bf648ea978e5f154e5ac31e4704f578be2493070b4d0076a07f660aea852557f.jpg)

Mark Li

+852 2123 2645

mark.li@bernsteinsg.com

![](images/e9ab983c02f49559dd4c230c2257ec4a90f29ecb6691f5eda08fca1bb0c3d32f.jpg)

Stacy A. Rasgon, Ph.D.

+12135595917

stacy.rasgon@bernsteinsg.com

![](images/58aaea7a0a2c34462287b5f54b65c6739fef0cd8becea445d16efaea1a1ed1c5.jpg)

Shirley Yang, CFA

+852 2123 2660

shirley.yang@bernsteinsg.com

![](images/0c7edbb1c7f1ddf63d1d6cbe54fa6a61bfa9ff4ac8e6a3c432fbb0eef6009c12.jpg)

Ethan Xu

+852 2123 2634

ethan.xu@bernsteinsg.com

![](images/e55c6705dabed5da014405ea0db17e5db52bceb1e13526c1ae3b9bacf5449814.jpg)

Edward Hou, CFA

+852 2123 2623

edward.hou@bernsteinsg.com

![](images/598e5b4f99755bf14a8fb39fb6c8cc78aae73dabba37b49261c5517e2e8ba016.jpg)

Yipin Cai, CFA

+852 2123 2669

yipin.cai@bernsteinsg.com

![](images/0f090036a3750cbebe97ed580d7600009e2844b3d93de24520037dc2e5f8d426.jpg)

Alrick Shaw

+19173448454

alrick.shaw@bernsteinsg.com

![](images/996024df95a7452251c5c1cd0bdbb99cfa74e37dc6fdd33ad73a9670b7741200.jpg)

Arpad von Nemes

+19173448461

arpad.vonnemes@bernsteinsg.com

The CPO story is gaining steam, helped by the Nvidia CPO event and Lumentum's comments about CPO orders last week. This note dives into the technology roadmap, adoption timeline and beneficiaries of CPO.

Why CPO matters? By integrating optical engines with XPUs or switch chips, CPO offers superior power efficiency, signal integrity, and network resiliency compared to pluggable optical transceivers. Nvidia targets 3.5x more power efficiency and 10x better network resiliency comparing to pluggable solutions, with initial deployment guided late this year with three partners. Broadcom is already on its third-generation CPO switch, and Lumentum has confirmed several hundred million dollars of CPO product orders for shipment in 2027.

CPO adoption faces meaningful obstacles including manufacturing yield, test complexity, fiber coupling, and CSP concerns about serviceability and vendor concentration. Nvidia and Broadcom will use TSMC's COUPE technology to bond electronic and photonic dies, with fiber array units (FAU) and micro optics precisely aligned on top. Compared to pluggable optical transceivers, this improves performance, power efficiency, density and reliability, but failures can require swapping an entire switch & increase downtime and operational impact. The CPO market will also be far more concentrated than today's pluggable optics ecosystem, which reduces CSP bargaining power.

Mass adoption of CPO will take time, starting from scale-out. Nvidia's "CPO" is closer to NPO with detachable optical engines for easier maintenance. Interim solutions like LPO and NPO reduces power consumption by two thirds vs. traditional pluggables, providing a bridge while CPO matures. We see CPO/NPO starting to ship in small volume in 2027 for scale-out. However, we are more conservative on its adoption in scale-up, as the industry needs more time to test CPO reliability under real-world conditions before integrating it into high-value XPUs. That said, we expect to hear more progress of CPO tech and customers adoption plan in the next 12-month.

Semi suppliers and optical component / equipment providers will benefit from CPO adoption. As CPO depends heavily on semiconductor processes, the supply chain is led by Nvidia (OP), Broadcom (OP), TSMC (OP) and OSATs. Component and photonic equipment makers such as Lumentum, FOCI, Chroma ATE (OP), as well as ABF substrate suppliers stand to gain as adoption scales. For TSMC, we believe the direct revenue contribution of CPO is small but model CPO to strengthen its front-end wafer & CoWoS business. Socket suppliers like Lotes should benefit from NPO.

We expect CSPs to favor pluggable optical transceivers over CPO in the next two-three years. While investors worry about the long term role of pluggable vendors, new technologies in the AI datacenter (e.g. HVDC power, PCB backplane, CoWoP, micro-channel lid, etc.) have consistently taken time to mature. This is because reliability and supply-chain robustness matter as much as the theoretical benefits of new designs. For scale-up solution, copper will remain the mainstream over the next two years, and CPC (Co-packaged copper) is likely to extend its lifecycle, benefiting players like Luxshare (OP).

BERNSTEIN TICKER TABLE   

<table><tr><td></td><td></td><td colspan="3">10 Feb</td><td>TTM</td><td colspan="4">Reported EPS</td><td colspan="3">Reported P/E (x)</td></tr><tr><td></td><td></td><td colspan="3">2026</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td colspan="2">Closing Price</td><td>Rel. Target</td><td>Perf.</td><td>Cur</td><td>2024A</td><td>2025E</td><td>2026E</td><td>2024A</td><td>2025E</td><td>2026E</td></tr><tr><td>Ticker</td><td>Rating</td><td>Cur</td><td>TWD</td><td>1,040.00</td><td>970.00</td><td>158.4%</td><td>TWD</td><td>12.41</td><td>26.90</td><td>25.33</td><td>83.8</td><td>38.7</td></tr><tr><td>2360.TT (Chroma ATE)</td><td>O</td><td>TWD</td><td>2,325.00</td><td>2,600.00</td><td>(50.5)%</td><td>TWD</td><td>192.41</td><td>154.39</td><td>178.50</td><td>12.1</td><td>15.1</td><td>13.0</td></tr><tr><td>3008.TT (Largan)</td><td>M</td><td>TWD</td><td>51.69</td><td>74.00</td><td>(15.0)%</td><td>CNY</td><td>2.35</td><td>2.98</td><td>3.74</td><td>22.0</td><td>17.3</td><td>13.8</td></tr><tr><td>002475.CH (Luxshare)</td><td>O</td><td>CNY</td><td>371.50</td><td>270.00</td><td>167.0%</td><td>TWD</td><td>3.32</td><td>3.66</td><td>9.98</td><td>111.7</td><td>101.5</td><td>37.2</td></tr><tr><td>3037.TT (Unimicron)</td><td>O</td><td>TWD</td><td>190.04</td><td>275.00</td><td>26.7%</td><td>USD</td><td>1.30</td><td>2.99</td><td>4.66</td><td>146.6</td><td>63.5</td><td>40.8</td></tr><tr><td>NVDA (NVIDIA)</td><td>O</td><td>USD</td><td>343.94</td><td>475.00</td><td>30.8%</td><td>USD</td><td>4.86</td><td>6.82</td><td>9.94</td><td>70.8</td><td>50.4</td><td>34.6</td></tr><tr><td>AVGO (Broadcom)</td><td>O</td><td>USD</td><td>355.41</td><td>330.00</td><td>55.3%</td><td>USD</td><td>7.04</td><td>10.40</td><td>12.68</td><td>14.1</td><td>10.8</td><td>8.7</td></tr><tr><td>TSM (TSMC)</td><td>O</td><td>USD</td><td>1,880.00</td><td>1,800.00</td><td>34.0%</td><td>TWD</td><td>45.25</td><td>64.98</td><td>79.24</td><td>11.4</td><td>9.2</td><td>7.3</td></tr><tr><td>2330.TT (TSMC)</td><td>O</td><td>TWD</td><td>1,758.96</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>ASIAX</td><td></td><td></td><td>6,964.82</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>SPX</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

O - Outperform, M - Market-Perform, U - Underperform, NR - Not Rated, CS - Coverage Suspended   
NVDA, AVGO estimate is Adjusted EPS; NVDA, AVGO valuation is Adjusted P/E (x); TSM, 2330.TT valuation is P/B (x); 002475.CH base year is 2025;   
Source: Bloomberg, Bernstein estimates and analysis.

# INVESTMENT IMPLICATIONS

AVGO (Outperform, 475): A strong 2025 AI trajectory seems set to accelerate into 2026, bolstered by software, cash deployment, and superb margins & FCF.

NVDA (Outperform, $275): The datacenter opportunity is enormous, and still early, with material upside still possible.

TSMC (Outperform, NT$1,800.00): Strong Al outlook should sustain TSMC's earnings CAGR at ~30% for 2 years. High quality and undemanding valuation limits downside.

Chroma (Outperform, NT$970.00): We expect Chroma's CPO FAU assembly equipment to be a new revenue stream in 2027.

Largan (Market-Perform, NT$2,600.00): Largan could also benefit from CPO adoption depends on thier product maturity. It is conducting dedicated in-house optic R&D targeting CPO application, but underscored that mass production feasibility remains uncertain given the technological complexity.

Luxshare (Outperform, CNY74.00): Luxshare is a new supplier for GB300 copper connectivity, and is promoting its CPC technology.

Unimicron (Outperform, NT$270.00): As a ABF substrate company, Unimicron should also benefit from the CPO, which leverages advanced packaging and requires increasing area of substrate size.

# Table Of Contents

CPO: The Next Breakthrough in AI Connectivity? 3

Why do we need CPO? 4

CPO in scale out and scale up. 5

Inside NVIDIA and Broadcom's race for the CPO era. 6

Manufacturing steps of CPO. 8

Why mass adoption of CPO will take time. 11

Bridging the gap: designing for the Pre-CPO transition. 14

Who will benefit in CPO supply chain? 16

What about copper connectivity in Al datacenter? 19

# DETAILS

# CPO: THE NEXT BREAKTHROUGH IN AI CONNECTIVITY?

# Copper and optics are the mainstream connection solutions in AIDC

In recent years, AI advancement has closely followed the scaling law: increasing compute power, training data, and model parameters generally leads to better performance. Consequently, AI infrastructure has expanded rapidly through two distinct models - scale-up and scale-out. Scale-up refers to adding resources within a single system, such as installing more AI accelerators within a rack or node to boost performance. Scale-out, by contrast, expands capacity by connecting more racks to form larger clusters.

This exponential growth in computing power has driven unprecedented demand for interconnect bandwidth. Scale-up architectures, in particular, require much higher bandwidth than scale-out systems because large-language-model (LLM) training depends on parallel computing methods like tensor and expert parallelism — both of which involve intensive data exchange within tightly coupled scale-up pods.

Currently, copper and optics represent the two primary connection methods in AI data centers. Copper interconnects are primarily utilized for intra-rack connectivity in scale-up scenarios. On the other hand, Optical links deliver high bandwidth (≥224Gbps) and long reach (≥10m) with low attenuation and terabit scalability. Therefore, it serves as the mainstream solution for inter-rack links in scale-out architectures. (Exhibit 1). Taking Nvidia's GB300 for example, while the communication between Superchip (GPU + CPU) and switch chip is through copper links, the Connect-X NIC sits on compute tray is linked to 800Gb/s optical transceivers, which converts electrical to optical signals and connect to either Quantum-X InfiniBand or Spectrum-X Ethernet for scale-out connectivity.

Over the past two decades, switch capacity has grown $40\%$ /year with no sign of deceleration amid the rapid evolution of AI accelerators and the surge in data movement. Simulator / Des SERIALizer (SerDes) drives short-reach electrical traces or cables into an optical module, which then converts electrical signals to optical signals for longer-distance links. SerDes per-lane I/O bandwidth has been increased much more slowly than overall switch throughput, forcing vendors to add more lanes per switch. As a result, the number of optical links and modules grows even faster than switch shipments themselves. Annual shipments of 800G modules hit 10 million within five years, marking a new record, compared to a decade for 100G modules. With 1.6T transceivers now in mass production, Coherent (COHR, not covered) and LightCounting expect it will take only 4 years to reach 10M units sales, creating meaningful revenue upside for optical component suppliers by 2026. (Exhibit 2 - Exhibit 3)

Driven by surging shipment volume and ASP tailwind thanks to the migration to high-speed modules, optical transceiver market is experiencing rapid growth. Lightcounting estimates the sales of optical transceivers and related products will exceed $23bn in 2025, up 50% from 2024. Currently, the scale-out network market is primarily dominated by two competing technologies: InfiniBand (known for superior performance and led by NVIDIA's Mellanox) and Ethernet (offering an open ecosystem and

significant cost advantages, led by Broadcom). Lightcounting estimated Ethernet optical transceivers made up c.74% of the total in 2025, reaching US$17bn and up 60% yoy. Additionally, Lightcounting forecasts that Ethernet optical transceiver market will grow at a 59% CAGR in 2024-2026, then decelerate to 15% in 2026-2030. (Exhibit 4)

EXHIBIT 1: Copper interconnects are primarily utilized for intra-rack connectivity in scale-up scenarios, while optics represents the mainstream solution for inter-rack links in scale-out architectures   
![](images/266b843d1c1fb7985b558e1e40f020a9e907d1bae13228e5b2cdeb141afec37f.jpg)  
Source: Corning and Bernstein analysis

EXHIBIT 2: SerDes I/O was increasing at a lower pace than switch throughput due to technological constraints, necessitating additional lanes per switch   
![](images/9d3e185533aff4b4d876b682c47f5edff9856e43e7edb9a705d40029da04c1a9.jpg)  
Source:Nubis

EXHIBIT 3: Optical interconnects product mix will shift towards higher rates   
![](images/e6266b4e7d2339a5f1648a606233872071a63ad44e37558ca6ac8485baebd3ff.jpg)  
Forecast from Coherent and Lightcounting; SAM refers to Coherent's Service Addressable Market   
Source: Coherent, Lightcounting, Bernstein analysis

EXHIBIT 4: Ethernet optical transceiver market is projected to grow at $59\%$ CAGR in 2024-2026, then decelerate to $15\%$ in 2026-2030   
![](images/4178399ee6ac1389444301faa3757a4e97cfa5beb1ee009e4c31f40e0158d086.jpg)  
Source: Lightcounting and Bernstein analysis

# WHY DO WE NEED CPO?

For pluggable optical transceivers, the transceiver cage mounted on the front panel of a switch or compute tray is typically positioned 15-30cm away from XPUs or Switch chips. Therefore, a Digital Signal Processor (DSP) is needed to recover and

condition the signal. However, this performance comes at the cost of higher power usage. Nvidia estimate that a 1.6 Tbps module may consume c.30 watts, with the DSP accounting for more than half of that. $^{1}$ Traditional pluggable solutions rely on labor-intensive assembly and expensive components such as DSPs, retimers, and EML lasers, which drives up BOM costs and constrains scalability.

Additionally, optical modules typically have a hard failure rate of $\sim 100$ FIT (failure in time), which equates to about 9 failure/year per 10K optical modules. Soft failures caused by dust contamination or connector and interface sensitivity will create further uptime and reliability issues that require manual intervention. These limitations in traditional pluggable optics are pushing the industry's shift toward next-generation connectivity solutions for AI datacenters.

To boost power and thermal efficiency, the industry is moving toward Co-packaged Optics (CPO) solutions. Under this new packaging techniques, optical engines are integrated alongside chips on the same substrate, which enhances signal integrity and thereby eliminates DSPs, enabling data transmission via lower-power SerDes instead. Nvidia claims that its CPO-based switches deliver 3.5x more power efficiency, 63x greater signal integrity, 10x better network resiliency at scale and 1.3x faster deployment, compared to traditional optical transceivers (Link). Broadcom reports that its CPO switch delivers $40\%$ lower optics cost per bit (Link), likely helped by reduced component count, the replacement of costly EML lasers with CW lasers, and a more streamlined semiconductor-based design and manufacturing process. Meta's testing results of Broadcom's Bailly CPO switch suggests $500\mathrm{W}+$ power saving in a 51.2T switch system.

EXHIBIT 5: Traditional switch with pluggable optical transceivers   
![](images/4ef1809fe114cc74c7af339f8abf9e32e8b0bde5c555566db36780391c5302a6.jpg)  
Source:Broadcom

EXHIBIT 6: CPO switch   
![](images/ecd5e942d40d719e6d07b6b5de052e7e9146eb593c63cf6d440e407b92ca63df.jpg)  
Source:Broadcom

# CPO IN SCALE OUT AND SCALE UP

Based on industry roadmap, CPO adoption will start in scale-out (switch), and move to scale-up connectivity (XPU) over the long term.

CPO adoption in scale-out network will start in late this year, but long-term TAM will hinge on its energy and cost advantages, system reliability, and how quickly pluggable optics continue to improve. According to the IEA, scale-out networking accounts for only about $5\%$ of total cluster power, while servers consume roughly $75\%$ . This means that even large power-efficiency gains from CPO switches would translate into only modest reductions in total datacenter power use.

Operational reliability is another concern for CSPs. Today, datacenter operators can hot-swap failed pluggable transceivers without affecting other ports. In contrast, a highly integrated CPO package—where silicon chips and optical engine are packaged together—cannot be separated & hence serviced as easily, raising maintenance and downtime risks.

On cost, while CPO-based switches may offer lower BOM through simplified design and cheaper components, they also shift more value upstream to semiconductor suppliers, creating a more consolidated supply chain. The profitability requirement of semiconductor suppliers and transceiver companies are also very different. As a result, early-stage CPO ASPs are likely to exceed those of conventional pluggable solutions. Meanwhile, pluggable optics continue to advance, with 3.2T-class modules expected to arrive in the near future. (Exhibit 8)

For scale-up, copper interconnects are expected to reach performance limits earlier than pluggable optical transceivers, rendering scale-up a more addressable market for CPO. Limited transmit range, bandwidth upgrade impediments of copper links hinder the further expansion of Al clusters, which we will further elaborate in the below section. In contrast, CPO could mitigate these bottlenecks by extending connectivity ranges and offering more bandwidth, thereby enabling

the realization of super-large-scale clusters comprising over 1,000 XPUs.

EXHIBIT 7: Broadcom's roadmap indicates that copper still consumes less power vs. traditional CPO till now, while CPO may exhibit better power-efficiency vs. copper and optical solutions in 2028-29.   
![](images/cdbd39adb51ac1ae063c77274399628d149e784c3c2535ed3e868bf38faea6d0.jpg)  
Source: Broadcom

EXHIBIT 8: Network only makes up a small portion of total power consumption of hyperscale data centers   
2024: Share of electricity consumption by equipment type for hyerscale data center   
![](images/b0d547d86eb1aebc4e78dc46cb883956c8e09c5c6fce98276c58ec5220071064.jpg)  
Server   
Storage   
Network   
Cooling   
Other infrastructure

Source: IEA and Bernstein analysis

# INSIDE NVIDIA AND BROADCAST'S RACE FOR THE CPO ERA

Nvidia and Broadcom are the forerunners in CPO industry. At GTC 2025, Nvidia exhibited three distinct CPO-based switches, including Quantum X800-Q3450 (Exhibit 9 - Exhibit 10), Spectrum 6810 and Spectrum 6800. In addition, Broadcom, as one of the first companies to offer CPO-enabled system, has unveiled its first-generation CPO switch Humboldt in 2022, second-generation product Bailly in 2024, and expects its next-generation offering Davison to reach commercial readiness in 2027. Broadcom shipped its early CPO systems to Tencent in small volume, while its latest products have undergone testing at Meta.

We summarized the key metrics of Nvidia and Broadcom's CPO-based switches in Exhibit 11.1) NVIDIA's CPO switch features a detachable optical engine, so technically it's closer to NPO than to a true CPO. This approach improves serviceability by allowing easier repairs in the case of malfunction. In contrast, Broadcom's Bailey integrates its optical engine directly onto the substrate,

making it non-detachable. 2) It's also noteworthy that Broadcom's Humbolt and Bailey (launched in 2022-24) are based on Fan-Out Wafer-Level Packaging (FOWLP) from SPL, while the company will migrate to TSMC's CPO platform for future generations.

EXHIBIT 9: NVIDIA Quantum-X800 InfiniBand CPO switch   
![](images/75d059369260afb2d929d86f4758e69f1228cd0aaff41db64013e581e4b7aa27.jpg)  
Source: Nvidia

EXHIBIT 10: The NVIDIA Quantum-X800 InfiniBand CPO switch comprises six optical sub-assemblies, with each sub-assembly housing three optical engines   
![](images/4c1cf7ce03553a6eb904e5b6e66d6ed187af49814e203d29e5ecf29e0ab25226.jpg)  
Source: Nvidia

EXHIBIT 11: Nvidia vs. Broadcom: CPO switch key metrics comparison   

<table><tr><td rowspan="2"></td><td colspan="3">Nvidia</td><td colspan="3">Broadcom</td></tr><tr><td>Quantum X800-Q3450</td><td>Spectrum 6810</td><td>Spectrum 6800</td><td>TH4-Humboldt DR</td><td>TH5-Bailly FR4</td><td>TH6 Davisson</td></tr><tr><td>Pilot Production date</td><td>2H 2025</td><td>2H 2026</td><td>2H 2026</td><td>2022</td><td>2024</td><td>2026</td></tr><tr><td>Networking standard</td><td>InfiniBand</td><td>Ethernet</td><td>Ethernet</td><td>Ethernet</td><td>Ethernet</td><td>Ethernet</td></tr><tr><td>Switch ASIC</td><td>Quantum-3</td><td>Spectrum-6</td><td>Spectrum-6</td><td>Tomahawk 4</td><td>Tomahawk 5</td><td>Tomahawk 6</td></tr><tr><td>Throughput per package</td><td>28.8Tps</td><td>102.4 Tps</td><td>102.4 Tps</td><td>25.6 Tbps</td><td>51.2 Tbps</td><td>102.4 Tbps</td></tr><tr><td>Number of switch package</td><td>4</td><td>1</td><td>4</td><td>1</td><td>1</td><td>1</td></tr><tr><td>Switch Aggregate Bandwidth</td><td>115.2 Tbps</td><td>102.4 Tbps</td><td>409.6 Tbps</td><td>25.6 Tbps</td><td>51.2 Tbps</td><td>102.4 Tbps</td></tr><tr><td>SerDes speed (Gb/s unidi)</td><td>200G</td><td>200G</td><td>200G</td><td>100G</td><td>100G</td><td>200G</td></tr><tr><td>Optical connectivity</td><td>DR optics</td><td>DR optics</td><td>DR optics</td><td>DR optics</td><td>FR optics</td><td>DR4 optics</td></tr></table>

Source: Nvidia, Broadcom and Bernstein analysis

# MANUFACTURING STEPS OF CPO

# Using TSMC's CPO technology as an example

There are many approaches to manufacture CPO, and we summarize TSMC's approach below as with the adoption of NVIDIA, Broadcom, etc. it is likely to be the mainstream one for many years to come.

Exhibit 12 shows the overall advanced packaging platform that TSMC offers to AI and high performance compute (HPC) applications & TSMC's CPO technology is part of it. At the heart of TSMC's CPO technology, COUPE (COmpact Universal Photonic Engine) is what TSMC has to manufacture optical engine (OE). Optical engine is where optical & electrical signals convert into each other. TSMC will first produce EIC (electronic IC) on a wafer (6nm process now) and PIC (photonic IC) on another one (65nm SOI process now). The EIC waer will be cut into dies & tested. Then a known good die (KGD) of EIC will be flipped, and then face-to-face bonded to the PIC waer using bumpless hybrid bonding (marketed as "S0|C-X" by TSMC). The PIC waer then will be cut into dies too, so that each PIC die will have connections with an EIC die on the top (Exhibit 13). The connections between them allow electrical and optical signals to couple & convert into each other, and the use of hybrid bonding shortens the connection distance. Additionally TSMC will put silicon-based micro lenses on the top of the optical engine & metal reflector at the bottom (Exhibit 14). They together with the short distance enabled by hybrid bonding all help increase the conversion efficiency of the optical engine.

After the optical engine is completed, a fiber array units (FAU, Exhibit 19), holding many optical fibers together, will be attached to the top of the optical engine, so that the light beams from the fibers after a mirror will be reflected & shed on the micro lenses precisely (Exhibit 15).

Though the output of the COUPE process above in theory can be adopted also in DSP pluggable and other configurations (Exhibit 16), CPO, enabled by TSMC's CoWoS, is clearly the primary target, so that the optical engine & switch chips/XPUs are co-packaged to become "CPO" (co-packaged optics). TSMC further breaks down the integration of COUPE with CoWoS into 2 phases. The first phase is to package the optical engine on the substrate of the CoWoS structure. This mostly likely will be outsourced to ASE (3711 TT, not covered) as TSMC has been outsourcing most of the "oS" part of the CoWoS production to ASE, and we expect the practice to continue. In the second phase, the optical engine will be attached on interposer. In this phase, it will be mostly TSMC handling the attachment as the current practice is TSMC handling all of the "CoW" part of CoWoS internally.

The roadmaps (Exhibit 17, Exhibit 18) presented by TSMC in Aug, 2025 showed that its CPO will be first adopted by switch chips with optical engine on substrate, and then by XPU with OE on interposer. Another roadmap (Exhibit 16) presented in Sep, 2025 further revealed the possibility of having CPC (connection through copper cable) before CPO is adopted by switch chips.

Competitively though Intel also has silicon photonic and CPO technologies (webpage). GlobalFoundries also offered CPO services to Ayar Labs before but has lost that to TSMC in the third-generation of Ayar Labs' product. ASE also packaged Broadcom's earlier CPO products too. However, considering the need to integrate with other advanced packaging technologies (e.g. CoWoS) & advanced front-end node (e.g. 6nm for EIC as above) and the scale & economy jointly established by TSMC & NVIDIA, we believe TSMC's CPO offering is more competitive and will solidify TSMC's position as the default manufacturing for AI processors and networking chips.

EXHIBIT 12: TSMC's advanced packaging technologies offered for HPC/Al applications, with COUPE being part of it and shown on the right.

![](images/4cc4c8da38012500eed0b19b307a74eb34f810c9ab4c11d1b13ae5e3f4956974.jpg)  
Source: TSMC

EXHIBIT 13: In COUPE, TSMC creates an optical engine (OE) by bonding EIC (electronic IC) & PIC (photonic IC) together through die-to-wafer face-to-face hybrid bonding.

# COUPE: CCompact Universal Photonic Engine

- Based on TSMC-SolC® stacking technology to integrate advanced logic (EIC) on PIC to form an optical engine   
- Small footprint, high power efficiency, and excellent performance in electrical and optical.

![](images/6f7b28c2267d2dffb186bfe48b032eda8ba9281b228bc369225c778fa1d2ae1b.jpg)

![](images/55f9bc7cb8538717d72509e1819e71d20c9a18ec28f74eb8823d8e6684d921ef.jpg)

![](images/ad33f2d66ce6310365cc054747343c98e7fa83713415c726c0dc08284f769df4.jpg)  
Source: TSMC

# EXHIBIT 14: In COUPE, TSMC puts silicon-based micro lenses on the top of the optical engine & metal reflector at the bottom to increase conversion efficiency.

# COUPE Structural Features

- Si lens is processed on a silicon carrier, and the metal reflectors are designed directly underneath the grating couplers (GC)   
- ARC layers are designed in the optical path for optimum optical performance.

![](images/b8301b82704fb0131d82e1a3450ceece5f21b4b05bd26c957c85a58c8db5fe97.jpg)

![](images/421136adf87ef1cb5771735957cfb2cd93629c40db59a2c869417fbce518f104.jpg)  
EXHIBIT 15: By aligning FAU precisely with the micro lens on the top of COUPE structure, optical signals transmitted by fibers can be coupled into PIC and then EIC.

![](images/86b61ffd55953e296ae6a96368d70f7ad083cc7dbdc274f29ce8a8337600d501.jpg)  
Source: TSMC

Source: TSMC

EXHIBIT 16: TSMC roadmap shown in Sep, 2025 revealed the possibility of CPC (connection through copper cable) as an intermediate step before CPO adoption by switch chips.

![](images/1d534998041142a508bfabeae1c8c336c0e6a3ee3f22cb56488cbb52729580da.jpg)

Source: TSMC

EXHIBIT 17: Roadmap given by TSMC in Aug, 2025 showed CPO will be first adopted by switch chip with optical engine (OE) on substrate, and alter by XPU with OE on interpsoer.

# Co-Packaged Optics Revamps Data Transmission

- Optical Engine (OE) based on COUPE enables high-bandwidth interconnect   
- Packaging migration from Cu Wire to CPO offers more than 10X power benefit

![](images/6cc3d2e07a1af9615c0ca15739a593af970f02ebbea2c01d61ff1674e0efbf43.jpg)  
Source: TSMC

Source: TSMC

EXHIBIT 18: TSMC also plans to support higher transmission speeds & higher number of fibers in the future.

# SiPh Roadmap: Bandwidth Growth

- Bandwidth doubling every generation to accelerate AI computing.   
- Advancements for OE, CPO and Fiber/FAU are key to support the roadmap.

![](images/90eb7bc67f78793010c8068360c3ddbde5801c4e26b0f392fa5a69382c9c424d.jpg)  
Source: TSMC

# WHY MASS ADOPTION OF CPO WILL TAKE TIME

When will we hit the bottleneck in current architecture?

The large-scale adoption of CPO remains uncertain and will likely occur only when existing interconnect technologies close to their performance limits. For pluggable optical transceivers, 1.6T are in mass production this year, and the industry expects 3.2T

modules to enter volume production in 2028. Certainly there are challenges for the shifts as it requires 2x jump in per-lane rate, channel count, power density, and packaging complexity at the physical limits of today's electronics, optics, and cooling.

For copper links in Al data centers, industry roadmaps increasingly treat 448G electrical lanes as the practical upper speed node, especially for short-reach, in-rack connections, with meaningful volume expected only after the late-2020s as ecosystems mature. This "ceiling" is driven by the trade-off between data rate and channel reach: as bandwidth increases, the effective distance over which copper can maintain signal integrity declines exponentially.

# Challenges of CPO adoption

The adoption of CPO remains encumbered by a number of challenges at the current stage, including technological impediments and customer adoption propensity, etc.

From a technical perspective, major hurdles include: 1) sophisticated packaging and manufacturing workflows, coupled with yield issues and testing difficulties; 2) photonic device manufacturing difficulties, including efficient waveguide-to-fiber coupling and wavelength stability under thermal fluctuations; 3) thermal management challenges arising from compact packaging and elevated power density; 4) the lack of industry-wide standardization frameworks.

Challenges in FAU: Fiber array units (FAU, Exhibit 19) holds optical fibers at a precisely defined pitch to enable efficient coupling with optical waveguides on PICs, making it one of the key CPO components. FAU manufacturing requires extremely tight control over fiber spacing to achieve low insertion loss and high packing density, demanding micron-level alignment accuracy. However, FAU assembly still relies heavily on skilled manual labor, which limits yield and scalability.

After FAU is ready, it has to be connected to an optical engine, so that lights transmitted by fibers can be coupled & converted into electrical signals. There are multiple coupling approaches; Exhibit 20 & Exhibit 21 summarizes two of them, edge coupling (EC) and grating coupling (GC, sometimes called surface or vertical coupling). Each has trade-offs in efficiency, alignment tolerance, and manufacturability. EC supports a wider range of optical wavelengths & has lower coupling loss than GC but its main drawbacks are 1) tighter alignment requirement & hence complex manufacturing and mechanical & thermal reliability challenges, & 2) lower fiber density (single row of fibers vs. multiple rows in GC). Broadcom's earlier CPO products adopted EC as the company prioritizes performance over other considerations, but we believe NVIDIA favors GC. TSMC's CPO in theory supports both GC & EC but we believe TSMC prefers GC too and will offer GC first. With that, we believe Broadcom likely will adopt GC too in its newer CPO products.

![](images/a6da080cb8f8b85f433fee80f185102f308b9ca2d859e46b1902a1a32ecd1d0b.jpg)  
EXHIBIT 19: Structure of fiber array units

![](images/066caf0ffdb78a8b359650b30192e611d99675713cf19f810db59bdd3216c5ca.jpg)  
EXHIBIT 20: Edge coupling (EC) and grating coupling (GC) are two common approaches to couple lights from fibers into optical engine.

![](images/93a54f507b9db1e8215c3c9f0d1a506077c899c3689935b519d61e2d73a7a251.jpg)  
Source: KTH Royal Institute of Technology

Source: GLsun Science and Tech Group

EXHIBIT 21: Both of two mainstream coupling methods face multiple unresolved technical challenges   

<table><tr><td></td><td>Edge coupling</td><td>Grating coupling</td></tr><tr><td>Fiber density</td><td>Only allow one row of fibers, limited density</td><td>Allow multiple row of fibers, more compact</td></tr><tr><td>Manufacturing difficulty</td><td>Complex, require additional cleaving and polishing process to create the coupling facet</td><td>Simple, and compatible with wafer-level testing</td></tr><tr><td>Coupling loss</td><td>Low</td><td>Relatively high</td></tr><tr><td>Operating bandwidth</td><td>Broad</td><td>Relatively narrow</td></tr><tr><td>Polarization sensitivity</td><td>Low</td><td>Relatively high</td></tr><tr><td>Representive players</td><td>GlobalFoundries; Broadcom (earlier CPO products)</td><td>Nvidia, TSMC</td></tr></table>

Source: Ansys, Tsinghua University and Bernstein analysis

# We believe that CPO shipment in 2027 will be in small volume for scale-out only, and the deployment in scale-up remains uncertain

Despite above challenges, CPO developers are positive about the mass adoption. 1) Nvidia's roadmap outlines shipments of its Quantum-X InfiniBand CPO switch in 2H25 and deliveries of its Spectrum-X Ethernet CPO switches in 2H26. In its recent CPO webinar, Nvidia further noted that deployments will begin in 2026, with CoreWeave, Lambda, and the Texas Advanced Computing Center among the first adopters. 2) Broadcom has announced the shipment of Tomahawk 6 switch series in June 2025, with Alpha Networks reported to deliver 1.6T liquid-cooled switch equipped with the Broadcom TH6 chip in Oct 2025.

Supply chain companies, however, express mixed views. 1) Laser developer Lumentum (Lite US, not covered) confirmed receiving several hundred million dollars of additional laser orders for CPO scale out applications, with shipments scheduled for 2027. Management expects its first scale-up CPO shipments by late 2027. 2) FAU (fiber array unit) provider FOCI (3363 TT, not covered) indicated that mass shipments of CPO switches may begin in 2027-28 (Link). 3) Innolight (optical transceiver provider, 300308 CH, not covered) stated that none of their CSP customers plan to deploy CPO switches for scale out network in large scale in 2026-27.

We believe CSPs will continue favoring pluggable optical transceivers over CPO in the next two-three years because 1) In CPO architectures, photonic components are embedded inside the switch. Any failure typically requires replacing the entire switch or returning it for factory repair—resulting in longer downtime and significantly higher operational impact. In contrast, pluggable modules can be swapped on-site by standard IT staff with minimal service disruption. While the recent test results from Meta indicate Bailly CPO annual link failure rate (ALFR) is $5x$ better than the pluggable solutions, the testing period is still limited and is in lab environment. 2) compared to optical transceiver market, we expect CPO market to be highly concentrated, which diminishes CSPs' bargaining power.

We believe that CPO shipment in 2027 will be in small volume for scale-out, primarily aimed at gathering market feedback and verifying supply chain readiness. The deployment in scale-up remains uncertain, as the industry needs more time to test CPO reliability under real-world conditions before integrating it into high-value XPUs. Lightcounting projects the large-scale shipment of CPOs to commence in 2028 (Exhibit 22).

EXHIBIT 22: Lightcounting projects the large-scale shipment of CPOs to commence in 2028   
Sales of 100G and higher speed Ethernet transceivers, cables and CPO   
![](images/10e801bfff4ce57286db4da5f30c825212cf8dc3c0d8f8cac7c3146f6de0a9bf.jpg)  
Source: Lightcounting and Bernstein analysis

# BRIDGING THE GAP: DESIGNING FOR THE PRE-CPO TRANSITION

As CPO is unlikely to see mass adoption in the near term, switch and optics vendors are rolling out transitional solutions, with Linear Pluggable Optics (LPO) and Near-Package Optics (NPO) emerging as the most practical.

LPO is an evolution of traditional pluggable modules that removes DSPs and relies mainly on linear components, such as transimpedance amplifiers (TIAs) and drivers to handle signal loss. This reduces power, latency, and BOM cost while reusing the existing pluggable ecosystem, so 800G LPO is already in commercial production. However, because the optics still sit at the faceplate, farther from the XPU/ASIC than NPO or CPO, electrical traces are longer, which increases loss and link power.

NPO is architecturally closer to CPO: the optical engine is mounted on a separate substrate/PCB and plugs into a socket near the ASIC, making it detachable for easier maintenance. NVIDIA's current "CPO"-branded solutions effectively follow this NPO model, since their optical engines are removable rather than permanently co-packaged.

Where does traditional optical transceiver companies fit in different products? Traditional optical-transceiver companies fit naturally into LPO, as it builds on the same module form factors, optics, and supply chain. Vendors such as Innolight (300308 CH) and Eoptolink (300502 CH, both not covered) have already shipped 800G LPO products. By contrast, their NPO offerings remain in development, because NPO demands semiconductor-class packaging and close integration with ASICs, which differ significantly from conventional pluggable-module assembly. Innolight has been involved in NPO R&D (focus on packaging) and aims to finalize product design this year. For CPO, they are in still in early stage for development (e.g. ELS and FAU related products)

EXHIBIT 23: The difference in designs of DSP Pluggable, LPO, NPO and CPO   
DSP Pluggable   
![](images/93f66c378a62ffc435f2319f6b68d0102685600d4b7e5ee13a57d43553fc23b0.jpg)  
# = Interface Losses

LPO/LRO Pluggable  
![](images/b9f98741f74760924cae362940b92c82d0833242014d9685699ee6571083b8f7.jpg)  
DRV = Linear Driver TIA = Linear TIA = Interface Losses

NPO   
![](images/418d5479e1dcd0ef56b92908ea8fac50c99bf571e737fb2210a486abc695e34c.jpg)  
OE = Optical Engine PLS = Pluggable Laser Source $\mathbf{\Phi}^{\#} =$ Interface Losses

CPO   
![](images/bc021553356da353e48200b6feb80f4fcdc043b40f0ade33ec33d8a141eb0152.jpg)  
OE = Optical Engine PLS = Pluggable Laser Source $\#$ = Interface Losses   
Source: Broadcom and Bernstein analysis

EXHIBIT 24: Comparison of DSP Pluggable, LPO, NPO and CPO   

<table><tr><td></td><td>DSP Pluggable</td><td>LPO</td><td>NPO</td><td>CPO</td></tr><tr><td>Design</td><td>ASIC
PCB</td><td>ASIC
PCB</td><td>ASIC
PCB</td><td>ASIC
PCB</td></tr><tr><td>Serviceability</td><td>Hot swappable</td><td>Hot swappable</td><td>Packaged but detachable</td><td>Packaged</td></tr><tr><td>Optical module location</td><td>Attached to Switch PCB</td><td>Attached to Switch PCB</td><td>Switch PCB</td><td>Substrate</td></tr><tr><td>Signal processing</td><td>DSP</td><td colspan="3">TIA and drivers, instead of TIA and drivers, instead of TIA and drivers, instead of DSP</td></tr><tr><td>Laser type</td><td>Internal</td><td>Internal</td><td>Mostly external</td><td>Mostly external</td></tr><tr><td>SiPh integration</td><td>Not necessarily SiPh</td><td>Not necessarily SiPh</td><td>SiPh integration</td><td>SiPh integration</td></tr><tr><td>Energy efficiency</td><td>c. 20-22 pJ/bit</td><td>c. 16-18 pJ/bit</td><td>c. 7-8 pJ/bit</td><td>c. 5 pJ/bit</td></tr><tr><td>Reliability</td><td>Low</td><td>Low</td><td>High</td><td>The highest</td></tr></table>

Source: Broadcom, Bernstein analysis and estimates

EXHIBIT 25: 1.6T LPO / NPO achieves lower power consumption than retimed optics and offers longer reach than copper-based solutions   
![](images/ae2cbc5270b37c79f5207eb2257e6c63b8205733d6f55525186ead422fe15d51.jpg)  
Source: Nubis communication and Bernstein analysis

EXHIBIT 26: Lightcounting projects more LPO shipment than CPO by 2030   
![](images/8acd037736ee50398762bfb95703910b10b42c22ec184971c48da1a44ecf99af.jpg)  
Source: Lightcounting and Bernstein analysis

# WHO WILL BENEFIT IN CPO SUPPLY CHAIN?

The CPO supply is highly complicated, consisting dozens of sub-sectors. Relative to the supply chains for traditional switches and pluggable optical transceivers, the CPO ecosystem features two pivotal shifts: 1) It transitions from the traditional manual assembly model to semiconductor manufacturing processes, with semiconductor foundries (e.g. TSMC, Tower) and OSAT players (e.g. ASE/SPIL, Amkor) replacing legacy transceiver assemblers (e.g., Innolight, Eoptolink) as the dominant players in the sector;

2) It incorporates several new components and equipments, such as FAUs and FAU alignment tools. (Exhibit 27)

# EXHIBIT 27: Overview of the CPO supply chain

![](images/e6019ea34b5817e174248ed157c0e6599194e85f712feb6ea6f47a16daaa9fbe.jpg)  
Chroma, Broadcom, TSMC, Nvidia, Intel, MediaTek, Amazon, Google, Microsoft, Alibaba, and Tencent are covered; other companies are not covered. Source: Nvidia, FOCI, and Bernstein analysis

TSMC (OP): Though TSMC is leading many companies to jointly turn CPO from concept to commercialization, we believe for TSMC the direct revenue contribution from CPO will be limited in the near future. CPO however will be a complementary technology that strengths TSMC's position in front-end wafer & advanced packaging service and our model also reflects that accordingly.

Chroma ATE (OP): Chroma ATE offers a growing portfolio of CPO-adjacent photonics test systems, including CPO assembly & sorting equipment, high-density PIC and laser-diode burn-in and reliability testers that target SiPh/PIC manufacturing. These systems combine automation, precise temperature control, and multi-channel optical/electrical measurement, and build on Chroma's long experience testing laser diodes and active optical components, which should translate well as CPO production scales. (Exhibit 29)

All Ring (6187 TT, not covered): The company has been a key beneficiary of TSMC's CoWoS supply chain over the past few years. It has dedicated c. $10\%$ of its workforce to the automated fiber coupling equipment area. The company expects its coupling equipment revenue to pick up starting in late-2026 to 2027, making it a potential competitor to Chroma. With multiple FAUs per switch and a low UPH, All Ring expects a strong demand for this equipment once CPO adoption starts.

Lumentum (Lite US, not covered): Lumentum is a key supplier of EML lasers for 800G and 1.6T optical transceivers, and a pioneer in CW lasers for CPO, closely aligned with Nvidia's roadmap (e.g., Spectrum-X). While CPO will replace EMLs with fewer CW lasers, the higher-value of CW lasers could keep total optical content per accelerator similar, according to management. More importantly, Lumentum's market share is likely higher in CPO-class CW/ELS than in the EML market, and moving from standalone laser chips to full ELS modules could meaningfully expand its addressable market. In its latest earnings call, management said it has secured several hundred million dollars of additional CPO laser orders, with shipments beginning in 2027, and they expect their first large-scale CPO "scale-up" shipments by late 2027. (Exhibit 28)

FOCI (3363 TT): providing FAU through its partnership with TSMC, with large-scale shipment to commence in 2027-28.

The company has been focusing on optical components such as Fiber patch cords and fiber couplers for years, and successfully break into the TSMC supply chain to supply FAU. The company has built 1.6T LPO production line and is under product qualification. FOCI is building a mass production line for CPO, and expects product verification in 3Q26.

In addition to the above companies, companies including Fabrinet (FN US), Corning (GLW US) and TFC (300394 CH, all not covered) also play a critical role in Nvidia's CPO supply chain. ABF substrate companies such as Unimicron should also benefit from the CPO, which leverages advanced packaging and requires increasing area of substrate size. Unimicron (OP) aims to increase substrate package size from today's 90x90mm to 120*120mm body size in two years (AI PCB primer (part 1) & part(2)).

For companies that have strong optical know-how, including Himax (HIMX US, not covered) and Largan (MP), could also benefit from CPO adoption depends on their product maturity. Largan confirmed it is conducting dedicated in-house optic R&D targeting CPO application, but underscored that mass production feasibility remains uncertain given the technological complexity. For Nvidia's upcoming NPO switch, socket suppliers such as Lotes (3533 TT, not covered) could play a role. Lotes has been developing sockets for NVIDIA's compute trays, though that program has seen delays. The collaboration could naturally extend into future CPO front.

# EXHIBIT 28: Lumentum's external light source (ELS) for CPO

# Pluggable, Ultra-High-Power External Light Source CPO Solution

![](images/b33a4c3389d3439652dbacdef1ea9087f0370625beba84add1e71e153911f0b8.jpg)  
UHP InP LASER

![](images/6233049e12cd4964dd2674c6307ae2589a5277750086e0bb4cb76230afb0a312.jpg)  
ELS PLUGGABLE FORM FACTOR

Source:Lumentum

EXHIBIT 29: Chroma's CPO FAU assembly equipment will be a new revenue stream in 2027   
![](images/a3b474b0214264c0dfbe6b6c01eb48cef9d81424df9209e049fe8718da148d1e.jpg)  
Source: Chroma ATE

# WHAT ABOUT COPPER CONNECTIVITY IN AI DATACENTER?

Optical vs. copper connectivity in datacenter: Copper interconnection has always been valued for its low power, strong cost-effectiveness, and high reliability. As bandwidth has scaled, however, the practical reach of copper has shrunk, eroding its share in high-speed datacenter links over the past decades (Exhibit 30). At 224Gbps bandwidth, passive DACs are typically limited to about $2\mathrm{m}$ , while active electrical cables (AECs) can extend copper reach to roughly $7\mathrm{m}$ , keeping copper mainly in very short-reach and in-rack applications. In contrast, optical links provide extended reach ( $\geq 10\mathrm{m}$ ) with low signal attenuation and terabit-scale scalability, making optics the de-facto choice for DCI, intra-datacenter, and rack-to-rack connectivity.

Co-packaged Copper (CPC) technology is likely to extend copper's lifecycle in AlDC. As bandwidth continues to rise and CPO gains attention as a scale-up solution, there has been recurring debate over whether copper will be phased out. Compared to traditional copper solutions, CPC integrates high-speed copper cable connectors directly into ASIC/Switch packages and bypass the PCB traces. It avoids much of the board-level loss and makes even 448 Gbps-class copper links technically feasible. Compared with CPO, CPC preserves compatibility with existing copper/connector ecosystems. It offers a meaningful cost advantage, and faces fewer integration risks, potentially giving copper a longer runway in next-generation AI infrastructure (Exhibit 31).

Luxshare (OP) is a new supplier for GB300 copper connectivity, competing with Amphenol (APH US, not covered). And is likely involved in Vera Rubin platform China Next Winners: Tech Hardware - Luxshare's AI play and China's dominance in optical transceiver & HDI.

EXHIBIT 30: Optics vs. copper connectivity application trend   
![](images/e4bca8b6fc0796a5ab3f974b31c286e57faac9c1b183c24f24d3a34e9d68b1dc.jpg)  
Source: Yole, Bernstein analysis

EXHIBIT 31: Lightcounting projects that copper cables will maintain around half of the 1.6T market share in 2029   
Shipment of 1.6T cables and 1.6T 50m CPO ports in 2029   
![](images/9778944d773c41c545af69519f1a2f5cceb837bb565872b833cb1e005b261ef5.jpg)  
- DACs - ACCs - AECs - AOCs - CPO ports   
Source: Lightcounting and Bernstein analysis

EXHIBIT 32: We project Luxshare's communication business to grow at c.50% CAGR in 2025-27, with improved GM of ~20%   
Luxshare Communication Business   
![](images/f1772c432baf7ac07cc90af184e89c4323e44e8be2064ea74478432976925c6b.jpg)  
Source: Company disclosure, Bernstein estimates and analysis

# I. REQUIRED DISCLOSURES

References to "Bernstein" or the "Firm" in these disclosures relate to the following entities: Bernstein Institutional Services LLC (April 1, 2024 onwards), Sanford C. Bernstein & Co., LLC (pre April 1, 2024), Bernstein Autonomous LLP, BSG France S.A. (April 1, 2024 onwards), Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司, Sanford C. Bernstein (Canada) Limited, Sanford C. Bernstein (India) Private Limited (SEBI registration no. INH000006378), Sanford C. Bernstein (Singapore) Private Limited and Sanford C. Bernstein Japan KK (サイ�フロー・C・バーニスロー株式会社).

Bernstein is part of a joint venture between Société Générale (SG) and AllianceBernstein, L.P. (AB). Unless specifically noted otherwise, for purposes of these disclosures, references to Bernstein's "affiliates" relate to both SG and AB and their respective affiliates.

# VALUATION METHODOLOGY

This research publication covers six or more companies. For valuation methodology and other company disclosures:

Please visit: https://bernstein-autonomous.bluematrix.com/sellside/Disclosures.action.

Or, you can also write to the Director of Compliance, Bernstein Institutional Services LLC, 245 Park Avenue, New York, NY 10167.

# RISKS

This research publication covers six or more companies. For risks and other company disclosures:

Please visit: https://bernstein-autonomous.bluematrix.com/sellside/Disclosures.action.

Or, you can also write to the Director of Compliance, Bernstein Institutional Services LLC, 245 Park Avenue, New York, NY 10167.

# RATINGS DEFINITIONS, BENCHMARKS AND DISTRIBUTION

# EQUITY RATINGS DEFINITIONS

# Bernstein brand

The Bernstein brand rates stocks based on forecasts of relative performance for the next 12 months versus the S&P 500 for stocks listed on the U.S. and Canadian exchanges, versus the Bloomberg Europe Developed Markets Large and Mid Cap Price Return Index EUR (EDME) for stocks listed on the European exchanges and emerging markets exchanges outside of the Asia Pacific region, versus the Bloomberg Japan Large and Mid Cap Price Return Index USD (JPL) for stocks listed on the Japanese exchanges, and versus the Bloomberg Asia ex-Japan Large and Mid Cap Price Return Index (ASIAX) for stocks listed on the Asian (ex-Japan) exchanges -unless otherwise specified.

The Bernstein brand has three categories of ratings:

- Outperform: Stock will outpace the market index by more than 15 pp

Market-Perform: Stock will perform in line with the market index to within $+/-15$ pp

- Underperform: Stock will trail the performance of the market index by more than 15 pp

Coverage Suspended: Coverage of a company under the Bernstein research brand has been suspended. Ratings and price targets are suspended temporarily, are no longer current, and should therefore not be relied upon.

Not Rated: A rating assigned when the stock cannot be accurately valued, or the performance of the company accurately predicted, at the present time. The covering analyst may continue to publish research reports on the company to update investors on events and developments.

Not Covered (NC) denotes companies that are not under coverage.

Bernstein brand stock ratings are based on a 12-month time horizon.

# Autonomous brand - common stocks

The Autonomous brand rates common stocks as indicated below. As our benchmarks we use the Bloomberg Europe 500 Banks And Financial Services Index (BEBANKS) and Bloomberg Europe Dev Mkt Financials Large and Mid Cap Price Ret Index EUR (EDMFI) index for developed European banks and Payments, the Bloomberg Europe 500 Insurance Index (BEINSUR) for European

insurers, the S&P 500 and S&P Financials for US banks and Payments coverage, S5LIFE for US Insurance, the S&P Insurance Select Industry (SPSIINS) for US Non-Life Insurers coverage, and the Bloomberg Emerging Markets Financials Large, Mid and Small Cap Price Return Index (EMLSF) for emerging market banks and insurers and Payments. Ratings are stated relative to the sector (not the market).

The Autonomous brand has three categories of common stock ratings:

- Outperform (OP): Stock will outpace the relevant index by more than 10 pp   
- Neutral (N): Stock will perform in line with the market index to within $+/-10$ pp   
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

Prior to April 1, 2024, Sanford C. Bernstein & Co., LLC. issued the ratings and price target information in the graph(s) below for the following companies: NVIDIA Corp and Broadcom Inc.

# PRICE CHARTS/ RATINGS AND PRICE TARGET HISTORY

This research publication covers six or more companies. For price chart and other company disclosures, please visit https://bernstein-autonomous.bluematrix.com/sellside/Disclosures.action or you can write to the Director of Compliance, Bernstein Institutional Services LLC, 245 Park Avenue, New York, NY 10167.

# CONFLICTS OF INTEREST

All statements in this report attributable to Gartner represent Bernstein's interpretation of data, research opinion or viewpoints published as part of a syndicated subscription service by Gartner, Inc., and have not been reviewed by Gartner. Each Gartner publication speaks as of its original publication date (and not as of the date of this report). The opinions expressed in Gartner publications are not representations of fact, and are subject to change without notice.

Stacy A. Rason maintains long positions in various crypto currencies.

Bernstein Autonomous LLP or BSG France SA, beneficially, has either a net long or short position of $0.5\%$ or more of the total issued share capital of a class of common equity securities of the following MiFID eligible securities: Broadcom Inc.

Bernstein has received compensation for non-investment banking securities-related products or services in the previous twelve months from the following clients: NVIDIA Corp.

Certain affiliates of Bernstein act as market maker or liquidity provider in the equities securities of: NVIDIA Corp and Broadcom Inc.

Certain affiliates of Bernstein act as market maker or liquidity provider in the debt securities of: Broadcom Inc.

# OTHER MATTERS

The legal entity(ies) employing the analyst(s) listed in this report, and their location, can be determined by the country code of their phone number, as follows:

+1 Bernstein Institutional Services LLC; New York, New York, USA   
+44 Bernstein Autonomous LLP; London UK   
+33 BSG France S.A.; Paris, France   
+34 BSG France S.A.; Madrid, Spain   
+41 Bernstein Autonomous LLP; Geneva, Switzerland   
+49 BSG France S.A.; Frankfurt, Germany   
+91 Sanford C. Bernstein (India) Private Limited; Mumbai, India   
+852 Sanford C. Bernstein (Hong Kong) Limited 盛博香港有限公司; Hong Kong, China   
+65 Sanford C. Bernstein (Singapore) Private Limited; Singapore   
+81 Sanford C. Bernstein Japan KK; Tokyo, Japan

Where this report has been prepared by research analyst(s) employed by a non-US affiliate, such analyst(s), is/are (unless otherwise expressly noted below) not registered as associated persons of Bernstein Institutional Services LLC or any other SEC-registered broker-dealer and are not licensed or qualified as research analysts with FINRA. Accordingly, such analyst(s) may not be subject to FINRA's restrictions regarding (among other things) communications by research analysts with a subject company, interactions between research analysts and investment banking personnel, participation by research analysts in solicitation and marketing activities relating to investment banking transactions, public appearances by research analysts, and trading securities held by a research analyst account.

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

To our readers in Hong Kong: This publication is being distributed in Hong Kong by Sanford C. Bernstein (Hong Kong) Limited.盛博香港有限公司, which is licensed and regulated by the Hong Kong Securities and Futures Commission (Central Entity No. AXC846) to carry out Type 4 (Advising on Securities) regulated activities and subject to the licensing conditions mentioned in the SFC Public Register (https://www.sfc.hk/publicregWeb/corp/AXC846/details)). This publication is solely for professional investors, as defined in the Securities and Futures Ordinance (Cap. 571). The purpose of this report is solely to provide an analysis of the issuers referred to in this report and is not intended for any purpose contrary to the laws of Hong Kong.

To our readers in Singapore: This publication is being distributed in Singapore by Sanford C. Bernstein (Singapore) Private Limited, only to accredited investors or institutional investors, as defined in the Securities and Futures Act 2001 of Singapore ("SFA"). Recipients in Singapore should contact Sanford C. Bernstein (Singapore) Private Limited in respect of matters arising from, or in connection with, this publication. Sanford C. Bernstein (Singapore) Private Limited is regulated by the Monetary Authority of Singapore and licensed under the SFA as a capital markets services licence holder for dealing in capital markets products that are securities and collective investment schemes and an exempt financial adviser for advising on, issuing and promulgating analyses and reports on securities. Sanford C. Bernstein (Singapore) Private Limited is registered in Singapore with Company Registration No. 20213710W and located at One Raffles Quay, #27-11 South Tower, Singapore 048583, +65-6230-4612.

To our readers in the People's Republic of China: The securities referred to in this document are not being offered or sold and may not be offered or sold, directly or indirectly, in the People's Republic of China (for such purposes, not including the Hong Kong and Macau Special Administrative Regions or Taiwan, the "PRC") in contravention of any applicable laws of the PRC.

This document does not constitute an offer to sell or the solicitation of an offer to buy any securities in the PRC to any person to whom it is unlawful to make the offer or solicitation in the PRC.

We do not represent that this document may be lawfully distributed, or that any securities may be lawfully offered, in compliance with any applicable registration or other requirements in the PRC, or pursuant to an exemption available thereunder, or assume any responsibility for facilitating any such distribution or offering. In particular, no action has been taken by us which would permit a public offering of any securities or distribution of this document in the PRC. Accordingly, the securities are not being offered or sold within the PRC by means of this document or any other document. Neither this document nor any advertisement or other offering material may be distributed or published in the PRC, except under circumstances that will result in compliance with any applicable laws and regulations.

To our readers in Japan: This publication is being distributed in Japan by Sanford C. Bernstein Japan KK (scaffold・C・バーニスロー株式会社), which is registered in Japan as a Financial Instruments Business Operator with the Kanto Local Finance Bureau (registration number: The Director-General of Kanto Local Finance Bureau (FIBO) No.3387) and regulated by the Financial Services Agency. It is also a member of Japan Investment Advisers Association. This publication is solely for qualified institutional investors in Japan only, as defined in Article 2, paragraph (3), items (i) of the Financial Instruments and Exchange Act.

For the institutional client readers in Japan who have been granted access to the Bernstein website by Daiwa Securities Group Inc. ("Daiwa"), your access to this document should not be construed as meaning that Bernstein is providing you with investment advice for any purposes. Whilst Bernstein has prepared this document, your relationship is, and will remain with, Daiwa, and Bernstein has neither any contractual relationship with you nor any obligations towards you.

To our readers in Australia: Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司 is responsible for distributing research in Australia. It is regulated by the Securities and Exchange Commission under U.S. laws, by the Financial Conduct Authority under U.K. laws, which differs from Australian laws. Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司 is exempt from the requirement to hold an Australian financial services license under the Corporations Act 2001 in respect of the provision of the following financial services to wholesale clients:

- providing financial product advice;   
- dealing in a financial product;   
- making a market for a financial product; and   
- providing a custodial or depository service.

To our readers in India: This publication is being distributed in India by Sanford C. Bernstein (India) Private Limited (SCB India) which is licensed and regulated by Securities and Exchange Board of India ("SEBI") as a research analyst entity under the SEBI (Research Analyst) Regulations, 2014, having registration no. INH000006378 and as a stock broker having registration no. INZ000213537. SCB India is currently engaged in the business of providing research and stock broking services. Please refer to www.bernsteinresearch.in for more information.

- SCB India is a Private limited company incorporated under the Companies Act, 2013, on April 12, 2017 bearing corporate identification number U65999MH2017FTC293762, and registered office at Level 3A, 4th Floor, First International Financial Centre, Plot Nos C-54 and C-55, G Block, Near CBI Office, Bandra Kurla Complex, Bandra (East), Mumbai 400098, Maharashtra, India (Phone No: +91-22-68421401).   
- For details of Associates (i.e., affiliates/group companies) of SCB India, kindly email MUM-BERNSTEIN-InCompliance@bernsteesq.com.   
SCB India does not have any disciplinary history as on the date of this report.   
Except as noted above, SCB India and/or its Associates (i.e., affiliates/group companies), the Research Analysts authoring this report, and their relatives

- do not have any financial interest in the subject company   
- do not have actual/beneficial ownership of one percent or more in securities of the subject company;

- is not engaged in any investment banking activities for Indian companies, as such;   
have not managed or co-managed a public offering in the past twelve months for any Indian companies;   
- have not received any compensation for investment banking services or merchant banking services from the subject company in the past 12 months;   
have not received compensation for brokerage services from the subject company in the past twelve months;   
have not received any compensation or other benefits from the subject company or third party related to the specific recommendations or views in this report; and   
- do not currently, but may in the future, act as a market maker in the financial instruments of the companies covered in the report.   
- do not have any conflict of interest in the subject company as of the date of this report.

- Except as noted above, the subject company has not been a client of SCB India during twelve months preceding the date of distribution of this research report. Neither SCB India nor its Associates (i.e., affiliates/group companies) have received compensation for products or services other than investment banking, merchant banking or brokerage services from the subject company in the past twelve months.   
- The principal research analyst(s) who prepared this report, members of the analysts' team, and members of their households are not an officer, director, employee or advisory board member of the companies covered in the report.   
- Our Compliance officer / Grievance officer is Ms. Rupal Talati, who can be reached at +91-22-68421451, or MUMBERNSTEIN-InCompliance@berneinsg.com / Scbin-investorgrievance@berneinsg.com   
The Research investor charter and Terms & Conditions of SCB India are available on its website and may be accessed at Sanford C. Bernstein (India) Private Limited (https://bernsteinresearch.in/) for your reference.   
Disclaimer: Registration granted by SEBI, and certification from NISM, is in no way a guarantee of performance of the intermediary or provide any assurance of returns to investors. Investments in securities market are subject to market risks. Read all the related documents carefully before investing.

To our readers in Switzerland: This document is provided in Switzerland by or through Bernstein Autonomous LLP, and is provided only to qualified investors as defined in article 10 of the Swiss Collective Investment Scheme Act ("CISA") and related provisions of the Collective Investment Scheme Ordinance and in strict compliance with applicable Swiss law and regulations. The products mentioned in this document may not be suitable for all types of investors. This document is based on the Directives on the Independence of Financial Research issued by the Swiss Bankers Association (SBA) in January 2008.

To our readers in the Middle East: Bernstein Autonomous LLP, DIFC branch has its principal office at Gate Village 06, DIFC, Dubai, UAE. Bernstein Autonomous LLP, DIFC branch is regulated by the Dubai Financial Services Authority (DFSA) with the registration number CL10040 and is provisioned for Arranging Deals in Investments and Advising on Financial Products. All communications and services are directed at Professional Clients and Market Counterparties only (as defined in the DFSA rulebook). Persons other than Professional Clients and Market Counterparties, such as Retail Clients, are not the intended recipients of our communications or services.

# LEGAL

All research publications are disseminated to our clients through posting on the firm's password protected websites, bernsteinresearch.com and autonomous.com. Certain, but not all, research publications are also made available to clients through third-party vendors or redistributed to clients through alternate electronic means as a convenience.

This publication has been published and distributed in accordance with the Firm's policy for management of conflicts of interest in investment research, a copy of which is available from Bernstein Institutional Services LLC, Director of Compliance, 245 Park Avenue, New York, NY 10167. Additional disclosures and information regarding Bernstein's business are available on our website www.bernsteinresearch.com.

The securities described herein may not be eligible for sale in all jurisdictions or to certain categories of investors where that permission profile is not consistent with the licenses held by the entities noted herein. This document is for distribution only as may be permitted by law. This publication is not directed to, or intended for distribution to or use by, any person or entity who is a citizen or resident of, or located in any locality, state, country or other jurisdiction where such distribution, publication, availability or use would be contrary to law or regulation or which would subject any of the entities referenced herein or any of their subsidiaries or affiliates to any registration or licensing requirement within such jurisdiction. This publication is based upon public sources we believe to be reliable, but no representation is made by us that the publication is accurate or complete. We do not undertake to advise you of any change in the reported information or in the opinions herein. This publication was prepared and issued by entity referred to herein for distribution to eligible counterparties or professional clients. This publication is not an offer to buy or sell any security, and it does not constitute investment, legal or tax advice. The investments referred to herein may not be suitable for you. Investors must make their own investment decisions in consultation with their professional advisors in light of their specific circumstances. The value of investments may fluctuate, and investments that are denominated in foreign currencies may fluctuate in value as a result of exposure to exchange rate movements. Information about past performance of an investment is not necessarily a guide to, indicator of, or assurance of, future performance.

This report is directed to and intended only for our clients who are "eligible counterparties", "professional clients", "institutional investors" and/or "professional investors" as defined by the aforementioned regulators, and must not be redistributed to retail clients as defined by the aforementioned regulators. Retail clients who receive this report should note that the services of the entities noted herein are not available to them and should not rely on the material herein to make an investment decision. The result of such act will not hold the entities noted herein liable for any loss thus incurred as the entities noted herein are not registered/ authorised/ licensed to deal with retail clients and will not enter into any contractual agreement/arrangement with retail clients. This report is provided subject to the terms and conditions of any agreement that the clients may have entered into with the entities noted herein. All research reports are disseminated on a simultaneous basis to eligible clients through electronic publication to our client portal.

The information in this report was prepared by Bernstein solely for the internal business use of our clients. Clients may store, display, analyze, reformat and print the information in this report for this limited use only. Clients may not copy, alter, create derivative works, resell, reverse engineer, commercially exploit, share or distribute any part of the information contained herein for any purpose without Bernstein's express written consent. These restrictions include extracting data or using the content to develop indices or other products. Further, you may not use this report, or any portion of this report, to train or finetune any third-party machine learning or artificial intelligence system, or as a prompt or input into any such system. You also may not, without Bernstein's express written consent, do any of the foregoing in connection with your own internal machine learning or artificial intelligence system.

Bernstein may use artificial intelligence tools in the preparation of its materials. Any such materials are reviewed by Bernstein's research analysts prior to publication.

This report has been prepared for information purposes only and is based on current public information that we consider reliable, but the entities noted herein do not warrant or represent (express or implied) as to the sources of information or data contained herein are accurate, complete, not misleading or as to its fitness for the purpose intended even though the entities noted herein rely on reputable or trustworthy data providers, it should not be relied upon as such. Opinions expressed are the author(s)' current opinions as of the date appearing on the material only and we do not undertake to advise you of any change in the reported information or in the opinions herein.

This publication was prepared and issued by the entity referred to herein for distribution to eligible counterparties or professional clients. The information in this report is intended for general circulation and does not constitute an offer to buy or sell any security, investment, legal or tax advice nor a personal recommendation, as defined by any of the aforementioned regulators. It does not take into account the particular investment objectives, financial situations, or needs of individual investors. The report has not been reviewed by any of the aforementioned regulators and does not represent any official recommendation from the aforementioned regulators. The investments referred to herein may not be suitable for you. Investors must make their own investment decisions in consultation with advice sought from a financial adviser regarding the suitability of the investment product, taking into account the specific investment objectives, financial situation or particular needs of any recipient of the recommendation, before the recipient makes a commitment to purchase the investment product.

The analysis contained herein is based on numerous assumptions. Different assumptions could result in materially different results. The information in this report does not constitute, or form part of, any offer to sell or issue, or any offer to purchase or subscribe for shares, or to induce engage in any other investment activity. The value of any securities or financial instruments mentioned in this report may fluctuate subject to market conditions. Information about past performance of an investment is not necessarily a guide to, indicative of, or assurance of future performance. Estimates of future performance mentioned by the research analyst in this report are based on assumptions that may not be realized due to unforeseen factors like market volatility/fluctuation. In relation to securities or financial instruments denominated in a foreign currency other than the clients' home currency, movements in exchange rates will have an effect on the value, either favorable or unfavorable. Before acting on any recommendations in this report, recipients should consider the appropriateness of investing in the subject securities or financial

instruments mentioned in this report and, if necessary, seek for independent professional advice.

The securities described herein may not be eligible for sale in all jurisdictions or to certain categories of investors where that permission profile is not consistent with the licenses held by the entities noted herein. This document is for distribution only as may be permitted by law. It is not directed to, or intended for distribution to or use by, any person or entity who is a citizen or resident of or located in any locality, state, country or other jurisdiction where such distribution, publication, availability or use would be contrary to law or regulation or would subject the entities noted herein to any regulation or licensing requirement within such jurisdiction.

Source: Bloomberg Index Services Limited. BLOOMBERG® is a trademark and service mark of Bloomberg Finance L.P. and its affiliates (collectively "Bloomberg"). Bloomberg or Bloomberg's licensors own all proprietary rights in the Bloomberg Indices. Neither Bloomberg nor Bloomberg's licensors approves or endorses this material, or guarantees the accuracy or completeness of any information herein, or makes any warranty, express or implied, as to the results to be obtained therefrom and, to the maximum extent allowed by law, neither shall have any liability or responsibility for injury or damages arising in connection therewith.

No part of this material may be reproduced, distributed or transmitted or otherwise made available without prior consent of the entities noted herein. Copyright Bernstein Institutional Services LLC Bernstein Autonomous LLP, BSG France S.A., Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司，Sanford C. Bernstein (Canada) Limited, Sanford C. Bernstein (India) Private Limited (SEBI registration no. INH000006378), Sanford C. Bernstein (Singapore) Private Limited and Sanford C. Bernstein Japan KK（サングフア・C・バーニスロー株式会社). All rights reserved. The trademarks and service marks contained herein are the property of their respective owners. Any unauthorized use or disclosure is strictly prohibited. The entities noted herein may pursue legal action if the unauthorized use results in any defamation and/or reputational risk to the entities noted herein and research published under the Bernstein and Autonomous brands.