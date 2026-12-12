# OFC 2026 Outlook: AI Data Center Optical Interconnect Trends from Pluggable Optics and LPO to CPO and MicroLED

Original Article By SemiVision Research [Reading time: 15 mins]

![](images/23d482573d1cb543ea3cb066c5bd4e9d2d0ec5101a696a6a8defae2f27e3c9ed.jpg)

SEMIVISION

MAR 10, 2026 ∙PAID

![](images/4b264fe9c288b78abb0feafe0d505310ca1520a4237854bf44f81c26ad7c2b07.jpg)

13

![](images/ef317027e950c78ac3a07b095b739483adb86041964cbeb53d13b89067ca4e77.jpg)

Share

Why AI is forcing an optical revolution: “Huang’s Law” meets the I/O wall

![](images/0de0bfd764d8624f2442df7b00405d518a3465bb38c3772ac61fe57caf0f80c7.jpg)

As generative AI models scale rapidly, the primary data-center bottleneck is shifting from transistor performance to interconnect bandwidth and latency. Jensen Huang’s widely cited “Huang’s Law” framing argues that compute can compound through process scaling $^ +$ 3D packaging/vertical stacking, but chipto-chip I/O does not scale at the same rate, creating an “I/O wall.”

![](images/59ab1bbea2ad3832953f4576a930c25004337364890dc01c1fba16b0f56b09aa.jpg)

Copper for short-reach, in-rack scale-up links   
Pluggable optical transceivers for rack-to-rack scale-out links

However, at 200 Gb/s per lane, copper’s physics becomes the limiting factor. A Business Wire release notes that traditional passive copper can no longer span beyond a single server rack and sometimes even within a rack at these speeds. This drives a structural transition: optics must move closer to the compute and switching silicon to reduce loss, power, and reach constraints.

# OFC

# The future of opticai networking andcommunications

The Optical Fiber Communication Conference and Exhibition (OFC) 2026 is about to begin, and the global optical communications ecosystem will soon gather to showcase the latest technologies shaping next-generation connectivity. Over the coming days, we will be publishing a series of Optical Connection updates to help readers quickly understand the most important developments—from photonic integration to data-center interconnect architectures.

Technical Conference: 15 - 19 March 2026   
Exhibition: 17 - 19 March 2026   
Los Angeles Convention Center | Los Angeles, California, United States

At OFC 2026, several key themes are especially worth watching:

1.6T and the path toward 3.2T optical modules driven by AI data-center bandwidth demand   
Co-packaged optics (CPO) and new optical I/O architectures for AI clusters   
Silicon photonics heterogeneous integration, including SiPh $^ +$ TFLN / III-V platforms   
Optical interconnect scaling inside AI systems, replacing copper at higher speeds   
The evolution of pluggable optics vs. co-packaged solutions for hyperscale infrastructure

With AI clusters rapidly expanding to multi-hundred-thousand GPU scale, optical interconnects are becoming one of the most critical bottlenecks—and opportunities—in the entire AI infrastructure stack. Over the next week, we’ll highlight the technologies, companies, and breakthroughs that matter most from OFC 2026.

![](images/7f5a61970ce6b7e8ef15735379a761288c8c93a484a39bac2947fcdf9a70fb68.jpg)

# From 19th-Century Glass to 21st-Century AI: The Story of Corning's Enduring Materials Mastery

SEMIVISION · 2月20日

Read full story

![](images/8a2c028d2299ce887a93429088059ad1e4ece039b4dd918a53d3505d87ebdcba.jpg)

# GTC 2026 Outlook: How NVIDIA Is Redefining AI Infrastructure with LPX, CPO, and Rubin

SEMIVISION · 2月28日

Read full story

# Below we will share:

Market status and technology evolution   
From Pluggable optics → LPO → CPO   
Supply chain map: what changes as optics move “inward”?   
Laser Technology and Supply–Demand Bottlenecks   
6 CPO and Optical-Engine Testing: ficonTEC’s Leading Edge   
Short-Reach and Ultra-Short-Reach Optical: VCSEL vs. MicroLED   
Scale-out vs. Scale-up: Who’s building what   
OIO (Optical I/O): package-native optical links to enable disaggregation   
“Quantum interconnect” (e.g., NVQLink): relevance, but still not the same as NVLink replacement   
Conclusion and Outlook

![](images/4a19cbbb60e96935a134727231cd40761377011bbf61a2dddac428b63c6f6118.jpg)

# AI Networking Arms Race Heats Up: 800G Today, 1.6T Tomorrow

SEMIVISION · 3月4日

Read full story

# Market status and technology evolution

# 800G is moving from pilot to mainstream; 1.6T is entering production ramps

Industry tracking indicates strong 800G growth in 2025, and a move toward 1.6T optics beginning in the second half of the year.

On the product side, Accelink has publicly showcased/sampled 1.6T OSFP224 DR8 transceivers aimed at AI data-center demand.

On standards timing, IEEE’s 802.3dj work (covering 200G/lane up to 1.6T) has been reported as tracking toward completion in late 2026—a key catalyst for broader 1.6T volumes.

From Pluggable optics $ \lfloor \mathsf { P O }  \mathsf { C P O }$

![](images/2398c1353988da6b16115f28365ed343e479a60a774e3e2f2256f7963b378c75.jpg)

# 1. Pluggable optics (today’s mainstream)

Pluggable modules integrate DSP for signal conditioning. This provides robust interoperability but comes with higher power and thermal density.

# 2. LPO (Linear Pluggable Optics)

LPO removes the DSP and relies on high-quality SerDes $^ +$ linear drive to cut power and latency. The tradeoff is tighter channel requirements (cleaner board/package, stricter SI budgets), and often a more controlled, homogeneous deployment environment.

# 3. CPO (Co-Packaged Optics)

CPO places the optical engines at/near the switch ASIC package, typically with external lasers feeding light into the co-packaged engines. A widely cited APNIC deep dive reports Broadcom’s claim of roughly ${ \sim } 5 . 5$ W per 800G port for CPO vs ~15 W for equivalent pluggables, implying $\sim 3 \times$ power reduction at the port level.

That said, CPO adoption is gated by operational and reliability realities. Reuters reported Jensen Huang stating that while NVIDIA plans to use optical technology in networking switch chips through 2026, broad adoption (especially closer to GPUs) may take until 2028+ due to reliability/serviceability concerns and copper’s proven robustness in some domains.

# Supply chain map: what changes as optics move “inward”?

Pluggable era supply chain (QSFP/OSFP)

Key building blocks:

Optical engine / PIC (SiPh or InP)   
Lasers (EML/DFB; or CW lasers for SiPh)   
Modulators (MZM, micro-ring, etc.)   
Drivers / TIAs (analog front-end)   
DSP (PAM4, FEC, equalization)   
Packaging $^ +$ test $^ +$ thermal   
Connectors/fiber assemblies

![](images/b1aa2e0fdf9960fea322a5d8a2ac5139f3530cfd11c7377628b0a48ea31978f6.jpg)  
Figure 1: Optical Module Structure

Value capture concentrates in transceiver vendors, optics component suppliers, and DSP/AFE IC vendors.

# LPO era: value shifts toward SerDes, channel engineering, and systems codesign 一手调研

Removing DSP means:

More value sits in switch/accelerator SerDes quality, retimers/redrivers, PCB materials, and connector/channel design.   
System vendors must enforce tighter interoperability envelopes.

# CPO era: packaging, test, lasers, and optical attach become strategic bottlenecks

CPO compresses the boundary between “network silicon” and “optics,” raising new chokepoints:

Advanced packaging $^ +$ co-design (substrates/interposers, thermal architecture)   
Optical attach/assembly (fiber attach, alignment tolerance, yield learning)   
External laser sources and optical power budgeting   
Test at scale (wafer/module/package-level optical test flows)

In parallel, silicon photonics momentum is accelerating across the ecosystem. Reuters, for example, reported STMicroelectronics launching a data-center photonics chip developed with AWS for transceiver use—highlighting how mainstream semiconductor players are moving deeper into the photonics stack.

![](images/64ef4b1c1f82a4e07ba1022cc5e25f5947bbe0bf8b702f11a19710c871c7f496.jpg)

# GTC 2026 Outlook: How NVIDIA Is Redefining AI Infrastructure with LPX, CPO, and Rubin

SEMIVISION · 2月28日

Read full story

# Laser Technology and Supply–Demand Bottlenecks

# Tight EML supply and the rise of high-power lasers

High-end optical modules (especially 800G/1.6T class) and many near-term CPO roadmaps still rely heavily on electro-absorption modulated lasers (EMLs) because EMLs integrate modulation on the same device, delivering strong reach and signal integrity at very high speeds.

electro-absorption modulator,producing low-chirp,high-fidelity optical signals.Proven in high-volume manufacturing and deployed across hyperscale networks,Lumentum's 100G and path toward 1.6Tperformance.They combine robustoperation over extended temperature transmission for the world'smost demanding optical interconnects.

![](images/2dab3118ab548bcb629cdbee0649a0fd8cbf68d0805655fbad1dbb6bd4edc2c4.jpg)

EML 100G PAM4 CWDM Laser

View Product Details >

![](images/f9271f0415b3cd24d9bdcf22709e8798d2137f7401a2b904cb277165121da231.jpg)

EML 200G PAM4 CWDM Laser

View Product Details >

This shortage is one reason hyperscalers and module makers are accelerating alternative architectures, especially external continuous-wave (CW) lasers + silicon photonics modulators, which broaden the supplier pool compared with EMLs. TrendForce explicitly describes $\mathsf { C W } + \mathsf { S i P h }$ as a major alternative path as the industry works around EML constraints.

![](images/a04cffa8f59f0b488cfc4e24092c378cd1ff0d9622788c2de54d35ebce837e77.jpg)

# 2026 NVIDIA Silicon Photonics 3D Stacking and DWDM Half-Rate Optical Link Technology

SEMIVISION · 2月26日

Read full story →

# Why CPO pushes “high-power CW lasers” into the spotlight

Many CPO concepts use external lasers to feed light into co-packaged optical engines. Because CPO architectures must overcome losses from connectors/splitters/couplers and still maintain link margin, the industry is pushing toward hundreds of milliwatts per laser in relevant bands.

Lumentum demonstrated high-power CW 1310 nm DFB performance, including 580 mW ex-fiber at 50°C in a packaged module, as described in 一手调助 its technical paper.   
Coherent has publicized sampling of >400 mW CW lasers at $5 5 \%$ with low noise characteristics for CPO/silicon photonics, with volume plans tied to its 研报数 manufacturing expansion.

# Capacity expansion: moving InP manufacturing to 6-inch wafers

To relieve constraints and reduce cost, the industry is scaling compoundsemiconductor manufacturing. Coherent announced 6-inch InP wafer fabrication capability, highlighting ${ \sim } 4 \times$ more devices per wafer and $> 6 0 \%$ die cost reduction, and explicitly listed high-speed EMLs, photodetectors, and highpower CW lasers among the product families being qualified on the 6-inch platform.

# Supplement: where the next bottlenecks shift

Even if laser die capacity expands, practical throughput can still be limited by:

post-fab processes (die singulation, burn-in/aging, screening)   
packaging and fiber attach (alignment yield, thermal handling) TrendForce specifically flags that CW production also faces constraints due to equipment lead times and labor-intensive reliability steps (e.g., testing/aging), potentially pushing the CW ecosystem toward its own capacity crunch.

![](images/b14cd219c7ba98a26ac00ce7a77d1dacae78c20a2e459acbacfa8537a46b0bb4.jpg)

# Material-Driven Revolution: Enabling High-Speed Modulation in Silicon Photonics

SEMIVISION · 2025年5月15日

Read full story

# Reliability challenges: lasers and photodiodes are often the weak link

Laser reliability remains one of the most critical risk factors in optical systems— especially when thermal density rises and maintenance windows shrink in AI clusters.

From an OCP Global Summit 2025 recap, germanium-based photodiodes (Ge PDs) are highlighted as among the most failure-prone subcomponents in photonic systems, with high sensitivity to ESD and other practical handling/design pitfalls.

# Why CPO can improve reliability (but also changes the failure model)

CPO can remove some field-replaceable optical parts (pluggables), and it can shift to:

wafer-level testing for integrated photonic components (better screening earlier)   
external laser strategies (depending on architecture) that may simplify certain thermal/aging management

At the same time, CPO introduces new reliability vectors:

package-level thermal-mechanical stress near switch ASICs   
optical attach and connector reliability at higher density   
serviceability tradeoffs (repair model shifts from module swap to system-level maintenance)

Broadcom/Meta testing results have been used publicly to argue that CPO is approaching production readiness at hyperscale, citing one million cumulative 400G-equivalent port device hours without a single link flap, and reporting ${ \sim } 6 5 \%$ optics power reduction versus pluggables in the same context.

# CPO and Optical-Engine Testing: ficonTEC’s Leading Edge

Because co-packaged optics (CPO) places the optical engine in the same package neighborhood as the switch/ASIC, many components become nonfield-replaceable. That makes test, screening, and process control a first-order determinant of yield, reliability, and ultimately cost per delivered Tb/s.

# Why test becomes the bottleneck in CPO

In the pluggable era, a bad module is swapped. In CPO:

A bad optical engine can scrap an expensive assembly (or force rework).   
Defect screening must shift earlier (wafer/die level) and become more comprehensive (electro-optical $^ +$ RF $^ +$ optical alignment in one flow).   
Production needs parallelization (multi-site) to keep test cost from exploding.

![](images/ffc32bab9d2edac374d4fc151eca2fa1b44d8c9a5617c7762addd6df1f0b6534.jpg)

# ficonTEC platforms that directly target these pain points

# 1) DLT-D1 multi-site die-level tester (for double-sided compact 3D CPO optical engines)

According to ficonTEC, DLT-D1 is designed to move CPO optical-engine testing from lab-style setups to high-throughput manufacturing. Core capabilities include:

Test coverage from DC parametric through full data-rate RF testing   
Bottom-side active optical alignment combined with top-side highfrequency electrical probing   
Automated JEDEC tray/magazine handling to fit OSAT / volume production lines   
Optional automated fiber coupling (depending on DUT interface)   
Up to three parallel test heads to reduce cost per tested unit via true concurrency

# 2) Wafer-level electro-optical test cells (double-sided / single-sided) to close the “wafer die” gap

For silicon photonics and CPO, ficonTEC has also introduced a 300 mm doublesided electro-optical wafer tester concept aimed at high-volume wafer probing, with features such as:

Automation hooks for manufacturing throughput (e.g., autoloading and calibration concepts are highlighted in these product descriptions)

# 3) Integration with mainstream ATE: the Teradyne $\pmb { \times }$ ficonTEC signal

A major scaling signal is Teradyne’s announcement of a high-volume, doublesided wafer probe test cell for silicon photonics, partnered with ficonTEC— explicitly framed as driven by CPO demand. This matters because it implies CPO testing is converging toward semiconductor-style ATE ecosystems, not bespoke photonics benches.

# Teradyne Announces Production System for Double-Sided Wafer Probe Test for Silicon Photonics

# What “ficonTEC advantage” really means

ficonTEC - Event Video 2025

![](images/51341de14d712a5695d3dc7fb7f47f7ed0c0ccd9c3e396fa73fbc13638e46a0b.jpg)

SemiVision’s framing—machine vision $^ +$ 6-DOF alignment $^ +$ software/AI optimization—maps to a hard manufacturing truth: in photonics, alignment is yield.

Machine-vision assisted 6-DOF active alignment reduces coupling loss variability, enabling tighter BER margins at the same laser power.   
Earlier end-to-end validation (wafer/die level) prevents expensive packagelevel fallout.   
Multi-site parallelism (DLT-D1) attacks the biggest hidden cost in photonics: test time per good device.

![](images/3d6889644d3cb348394192d47d2579e8eabe6631dfd81e377aaed842479878b7.jpg)

Unlocking Precision at Scale: TSMC’s Vision for AI and HPC Test

SEMIVISION · 2025年7月16日

Read full story

# Short-Reach and Ultra-Short-Reach Optical: VCSEL vs. MicroLED

# VCSEL: mature workhorse for short reach (≤ a few hundred meters)

850 nm VCSEL $^ +$ multimode fiber remains a dominant solution for short-reach datacom interconnects because it is:

Mature manufacturing ecosystem

Power efficient at practical link budgets

Broadcom’s own component portfolio highlights 850 nm VCSELs explicitly positioned for high-performance short-reach data networks, underscoring how established this path is.

Reality check on “moat”: the module/system differentiation often sits in SerDes quality, packaging, and thermal/SI engineering more than in the emitter itself. VCSEL remains technologically mature—but it’s also why its cost curve is relatively well-known and harder to disrupt without a step-function alternative.

MicroLED: a credible new contender to “replace lasers” in ultrashort reach

MicroLED (μLED) links: superior power x density   
![](images/c1c172ef6fbacd72002e466476bfa2d565dcef357c854e6c27e0ddeeeb4aba2c.jpg)  
· Key figure of merit (FOM): Energy effciency (pJ/bit) x BW density (Gb/s/mm)

MicroLED interconnects are compelling because LEDs do not require laser threshold current and can scale bandwidth through massively parallel channels, potentially reducing energy/bit at the system level.

![](images/5784ba95c7842de75ca79402acfcdeb3143cd751fb1eeb76cef5563f06d79b01.jpg)

# Foxconn Research Institute：SiliconPhotonic Viewpoint_Optical Interconnection by MicroLED(C2C)

SEMIVISION · 2025年5月4日

Read full story

# Microsoft MOSAIC (Wide-and-Slow, microLED arrays)

Microsoft’s MOSAIC paper explains the “wide-and-slow” idea: use hundreds of low-speed channels instead of a few ultra-high-speed lanes. It gives a concrete sizing example: assuming 2 Gb/s per microLED channel, an $8 0 0 ~ \mathsf { G b } / s$ link can be built with a $2 0 \times 2 0$ microLED array that fits in $< 1 \ \mathsf { m m } \times \mathrm { ~ 1 ~ }$ mm die area. The paper also reports up to $68 \%$ power reduction and $\sim 1 0 \times$ reach vs copper in its architecture framing.

![](images/28ff7e782c04e6b242ea557d2c5b56b0489badd4351b4344efce9e500399b592.jpg)

![](images/3e778ea3e3a10953bdadcad9ce625c856104cc1b2fd40675cd1a6485d25bedca.jpg)  
Figure3:MosAIC's high-level WaS architecture and key components.

![](images/0ab02ccf466875239f86b9be8b26885b270755beda0fcf238c69bc65be4481c8.jpg)  
Figure5:MosAIC can seamlessly replace existing optical and coppercableswithoutanyhardwarechanges. 扫要和海

# Avicena LightBundle: microLED $^ +$ PD arrays hybrid-bonded to CMOS

Avicena positions LightBundle as a microLED-based interconnect platform with:

>1 Tb/s per mm “shoreline” I/O density   
>10 m reach   
<1 pJ/bit interconnect energy efficiency (platform claim)

On ecosystem scale-up, Optica reports Avicena working with TSMC to optimize silicon photodetector (PD) arrays for LightBundle microLED interconnects aimed at AI scale-up networks.

# Supercomputing demo signal (reliability $^ +$ no-FEC angle)

Avicena (and independent trade coverage) reports that at SC25 its LightBundle links operated at 4 Gb/s per lane, closing at raw BER $1 \times 1 0 ^ { - 1 2 }$ with $\sim 8 0$ fJ/bit per LED, and notably without forward error correction (FEC)—a meaningful proof point for ultra-low-power, low-latency operation in controlled short-reach scenarios.

# MicroLED vs. VCSEL: what’s the real inflection?

VCSEL wins today on maturity, volume manufacturing, and known reliability.   
MicroLED wins on the potential to push energy/bit lower via (1) no threshold current behavior and (2) parallelism—especially when paired with CMOS-compatible PD arrays and advanced bonding.

The key risk: microLED interconnect success is less about the LED itself and more about array uniformity, bonding yield, receiver sensitivity, packaging/coupling, and test at scale—which loops back to the earlier point: optical test/assembly tooling becomes strategic as soon as optics move onpackage/on-board.

![](images/aef24145da39a6c7e551587dd3b0315174ad516e764a7026d2adb4e6adb6c2bb.jpg)

# Breaking the AI Interconnect Wall: Strategic Insights from the TSMC $\pmb { \times }$ Avicena Optical Alliance

SEMIVISION · 2025年6月15日

Read full story

In September 2025, Credo Technology Group acquired Hyperlume. Hyperlume’s micro-LED optical interconnect technology will be integrated with Credo’s endto-end system-level connectivity solutions, enabling Credo to accelerate its expansion into high-speed interconnect technologies for next-generation AI data infrastructure.

Following the integration of the two product portfolios, Credo’s customers will also gain access to new options for scaling AI networking solutions. This move indicates that Credo has strategically positioned itself to capture opportunities in the emerging micro-LED optical communication market, which could further expand the company’s business scale and diversify its future profit growth drivers.

![](images/0fece1b35dbb81cf35ef86a6b0658e392f7150654b847bd75d2a31342e96ba21.jpg)

# Scale-out vs. Scale-up: Who’s building what

In the scale-out networking market (rack-to-rack / fabric Ethernet), the leading switch ecosystem players include NVIDIA, Broadcom, Marvell, and Cisco—each pushing 51.2T → 102.4T class switch silicon and systems as AI clusters expand. For example, Cisco has publicly announced its Silicon One G300 (102.4 Tbps) positioned for AI backend networks.

![](images/cdb25c84d5d913a22df4963dca04bb2435978cca972d7be09864396784f9f6df.jpg)

In the scale-up domain (GPU-to-GPU / node-local high-bandwidth纪要 关注公众号：水木纪要 interconnect), the industry is actively exploring OIO/CPO-style optical links to reduce NVLink-class copper’s power and reach constraints. Companies frequently cited in this direction include Ayar Labs, Marvell, Lightmatter, and Intel, with optical I/O and co-packaged approaches intended to bring optics closer to compute and/or into the package. (Ayar Labs’ OIO positioning is explicitly framed as “in-package optical I/O” vs. CPO trade-offs and roadmap.)

# Forward Trends: LPO / CPO / OIO Roadmaps — and “Quantum Interconnect”

LPO: still a large market through this decade

![](images/0e9d6b921ba217f61d5fdcda397bcda349d2c854f8144b03c0c4e353c9b024a2.jpg)  
Traditional Solution(with DSP)   
LPO Solution(without DSP)

![](images/8deea43b6907e96c2832333224ca08a067792f56338459911e0c43b26680f0d3.jpg)

Linear Pluggable Optics (LPO) reduces power and latency by removing the DSP and relying on high-quality SerDes $^ +$ channel engineering. Practically, LPO tends to scale with the switch/ASIC SerDes generation (e.g., 200G/lane-class electrical I/O enabling 1.6T-class optics), and many deployments will continue to favor pluggables (DSP or linear) for serviceability and operational simplicity.

As switch silicon moves into 102.4T and beyond, the pluggable ecosystem remains the default adoption path because it preserves the field-replaceable module model; this matters a lot for hyperscalers optimizing MTTR and supplychain flexibility. (Switch silicon and optics roadmaps are converging around 51.2T/102.4T and 1.6T-class links.)

![](images/b102b1b006f02eccbce99187620b895cc59c589bf6792b9a283ced96024a3705.jpg)

# Accelink: Key Technologies for Energy-Efficient Pluggable Optics in AI/ML Applications

SEMIVISION · 2025年5月24日

Read full story

# CPO: timing depends on test time, KGD, and operational model

CPO mass production schedules are heavily constrained by test throughput and Known Good Die (KGD) availability, because optical engines near/inside the package are not treated as “easy swap” components. Broadcom’s widely cited power claim illustrates why the industry keeps pushing: roughly ${ \sim } 5 . 5$ W per 800G port for CPO versus ~15 W for equivalent pluggables— $\sim 3 \times$ lower at the port level.

Near term, optics are expected to remain pluggable-dominant in many注公众号：水木纪要 deployments because they are operationally mature and easier to service.   
As 51.2T / 102.4T switch capacity and 200G/lane SerDes become pervasive, CPO becomes more attractive to solve board-level electrical reach/power density issues—especially at 800G/1.6T per port.   
A practical adoption pattern is: CPO appears first in switch systems (where the form factor and cooling can be designed around it), then expands as test ecosystems and reliability data mature.

# OIO (Optical I/O): package-native optical links to enable disaggregation

Ayar Labs positions OIO as an “in-package” optical I/O strategy that can bring optical links to the chiplet shoreline, aiming for reach-independent bandwidth scaling without the same electrical distance penalties.

![](images/2389bc45852ad232d79e1974b7bc0fb64f1f5d4d7e1c6625df369d753585ed4d.jpg)

Key published specs (Ayar Labs):

TeraPHY optical I/O chiplet supports a UCIe standard package electrical interface   
Publicly described as reaching 8 Tbps bandwidth (generation described in Ayar Labs’ materials)   
Uses WDM with 16-wavelength architecture (Ayar Labs describes 16 WDM transceiver slices per optical port; their announcements reference a 16- wavelength light source)

# Ayar Labs Closes $500M Series E, Accelerates Volume Production of Co‑Packaged Optics

![](images/0e52dc26c895aaa3b7c2ae5be70f4b8e13d45247e5572753fa39a2a6d496257b.jpg)

In practice, OIO adoption hinges on: thermal robustness near hot compute, stable wavelength control (esp. micro-ring approaches), packaging integration with UCIe ecosystems, and—again—high-throughput test.

![](images/6a7772ec3d0d7025b7ee8c1ef9f651035171eaa7dd3d8f4cf82eaa4730357b10.jpg)

# Lightmatter Taiwan Tech Day in 20 Minutes: A Photonic Leap into the Future of AI

SEMIVISION · 1月29日

Read full story

# “Quantum interconnect” (e.g., NVQLink): relevance, but still not the same as NVLink replacement

![](images/f3f652ab192d7be459241c401b33ce86d0b961983724cf015095586aefaebb6d.jpg)

Today, NVLink remains a copper-based GPU interconnect in mainstream deployments. Looking forward, NVIDIA has introduced NVQLink as an interconnect intended to tightly couple quantum processors (QPUs) with classical accelerated systems (GPUs/CPUs) for hybrid quantum-classical workflows.

# NVQLink Quick Specs

<table><tr><td>Real-Time Host</td><td>Built on NVIDIA GB200 Grace Blackwell Superchips</td></tr><tr><td>FP32 Compute</td><td>160 TFLOPS per GB200</td></tr><tr><td>FP4 Tensor Core1</td><td>40,000 TFLOPS per GB200</td></tr><tr><td>GPU-QPU Throughput</td><td>Up to 400 gigabits per second (Gb/s), configurable</td></tr><tr><td>GPU-QPU Latency</td><td>&lt;4.0 microseconds round trip, FPGA-GPU-FPGA</td></tr></table>

# Important clarification:

NVQLink is best understood as a quantum–classical system interface, not a near-term drop-in replacement for GPU-to-GPU NVLink inside AI training fabrics.   
Quantum advantage is algorithm- and error-correction-dependent, and commercial impact depends on sustained improvements in fidelity and scalable architectures. For instance, IonQ has reported $9 9 . 9 9 \%$ two-qubit gate fidelity as a milestone toward fault tolerance.

![](images/262f2bf442460c780d526146211997a80d08e07483a1beb65504e061f74c51a2.jpg)

![](images/c61be4f123767312d32c30ef9bbfa5e7d82e2389035bf430cd054cf0225aa02c.jpg)

ctmputing atom

![](images/3736782ac334eeabd74ed8f699fc62aca04be9b8aa9ad9d90252d62391ae1644.jpg)

![](images/9bd41d2554a6bd425e393d5e3dd31a6ee6f14b08a924a5343040de90992d72ea.jpg)

![](images/e2b21387ab60741626a4b0a7260343125e99c8bbe2629e0ad282bcb57cf786dc.jpg)

QIONQ

![](images/4397b0fd0165c30fb86a293523d432edd45c28670621b53496826a17984504c0.jpg)

![](images/9679e710e425f9b1fce96ed351b1e5807e415c5c42b75f68d4320767cca7b4e9.jpg)

KEYSIGHT

![](images/d08c1eabcdd38c604f8305ceca1ab156d33c533e24da4f5162cd541c1371b446.jpg)

![](images/0308e4e9284f075b5c1394c8b70e832740861397c66982caea401805a1434d85.jpg)

![](images/eff76f74b94a70f99946fbd22ea5a6aa1aee0f39e8006fad626add48c0b6f12f.jpg)

PASQAL

![](images/bc423420501715964d3f7430847e2bb29e022aba8f44b09289eca5fbba7562db.jpg)

QBLOX

![](images/21d5f93366629856fcad0ecde84519fd424b486117c32ed9212018d409100350.jpg)

![](images/35678dde8f96f2de8f71fdce141f596eef58a0d89420c3ce40d0ac1efed26f85.jpg)

QUANDELA

![](images/d714920de20af3b816e1a221e35d0dd885e10d0f9011a2ab8e79377c0b012b55.jpg)

OUANTINUUN

![](images/ff4b8af59bbbfe44688ee7bd389422a02e59f1aadf21ff8e2e9d2050e97b236a.jpg)

QM QUANTUM MACHINES

![](images/e4a3d08a997882a25eb402d04d13ab38a68ac4e471b2c38b6e61af041c24b216.jpg)

![](images/f3d04f7d3c10c22d4c8ad07de586a9957b97dd3bf2d4def640bdf8a5aeaa6792.jpg)

BERKELEYLAE QubiC

![](images/c2a3625616003d62aaa350675ed433a21aecdb350b11423eb4ee8a22bff16644.jpg)

Computing Inc

![](images/bd2cb79ab5886b9289efaef04471acb1a9e4ccd1603fd7371e04589159aa89bd.jpg)

![](images/e338f5992c72b05b78b3792b81f845e08c069085f164fce79c3d1cd106fc3b1b.jpg)

![](images/d89e3b60ee25a6ade7b5f87baa49f1cf7cba1e880d5c5cd086a6f2040cd80138.jpg)

# Conclusion and Outlook

AI-era interconnect demand is accelerating optical evolution across the stack:

Pluggable optics remain the mainstream delivery vehicle through 400G/800G (and well into 1.6T) because of serviceability and ecosystem maturity.   
LPO is a pragmatic “power-down” path for pluggables when deployments can control channel conditions and interoperability.   
CPO becomes increasingly compelling as switch bandwidth scales $( 5 1 . 2 7 $ 102.4T) and electrical reach/power density becomes untenable—yet CPO’s ramp depends on test throughput, KGD, and operational acceptance.   
OIO pushes optics deeper into the package/chiplet era and ties naturally to UCIe and future disaggregated architectures; the technology promise is strong, but integration/test maturity will determine timing.   
As 200G/lane becomes normal, copper’s limits will force continued “optical encroachment” into shorter reaches—making external-laser $^ +$ CPO/OIOstyle architectures a durable long-term direction for hyperscale AI systems.

![](images/85fab47b8515ef8156441918234c00020b2c95932160f35dc293e853e60aff52.jpg)  
SEMIVISION $@ \textcircled{2}$ is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.

![](images/652bffc53f77712cb3667346c54bbd50418e9f83c156897514acf2cfd584db09.jpg)

# 2026 NVIDIA: 6 Chips for the Next Generation of AI Data Centers

SEMIVISION · 2月26日

Read full story

![](images/b7d977d01a3c229243e0a8f805b82baed29e3b72bc832b2c9fcb5bebd062d346.jpg)

# Recommend SEMIVISION $@ \textcircled { \bullet }$ to your readers

SemiVision is a semiconductor industry research institution committed to transforming analysis into vision through comprehensive insights into the semiconductor ecosystem.

Recommend

![](images/6513789dd32e24c0bbcde6219f5f1e85eda0bc73c80ae68bb6fdb62c0fb06364.jpg)

13 Likes ∙ 6 Restacks

Previous

Next

$\circledcirc$ 2026 TSPA Semiconductor $\cdot$ Privacy $\cdot$ ∙Terms $\cdot$ Collection notice Substack is the home for great culture