# Global Capital Goods

# Powering AI: Deep diving the 800 VDC shift - quantifying the impact on electricals content and growth

![](images/28bf1ff0a125c2461860c4a3f0b0c3f5f388b3211c368f973d2e6deec90f602b.jpg)

Alasdair Leslie

+442077624952

alasdair.leslie@bernsteinsg.com

![](images/4d68506a83d9ce23a942fbb4bc521bf411d7a207a494f5db90789d275a36262e.jpg)

Om Kela

+442075502192

om.kela@bernsteinsg.com

![](images/5c5f2f65c1243952a5d039872299416b55fda53f188b579574f59654a035c218.jpg)

Chad Dillard

+19173448469

chad.dillard@bernsteinsg.com

![](images/07cf93f15da6b553089d04329d7e715dd01a2de5717f64598533b2a446080585.jpg)

Miguel Marques, CFA

+19173448432

miguel.parques@bernsteinsg.com

![](images/51f20fc1041241e0b685c083ee212a35934a59f155c7c6253cd06284d0baaf52.jpg)

Nicholas Witting

+442077621411

nicholas.witting@bernsteinsg.com

![](images/ea2dfdad2ad526b2110db2039c3a3815fe6f16b13b011b1e7319d552203f6d6b.jpg)

Dan Corcuera-Robbins, ACA

+442077625184

dan.corcuera-robbins@berneinsg.com

# Specialist Sales

![](images/1d4578392dfd21e832c0c57b8e925038028f9d71ef39413fe5744903fdacb889.jpg)

James Brady

+442077625272

james.brady@bernsteinsg.com

![](images/c9240b83f6aa63b44625868de3d09fd3a6c91602290d30164efcfa060749299d.jpg)

Steve Song

+19173448401

steve.song@bernsteinsg.com

The implications of a move to 800 VDC architecture now feature in almost every investor conversation we have on data centers, yet the debate has remained largely high-level and qualitative. This report aims to quantify the 800 VDC shift – when it happens, how much of the market it affects, the scale of product displacement, and the new opportunities it creates. Our bottom-up model, available on request, is designed as a working framework investors can adapt as adoption trends unfold.

When does 800 VDC hit the market? We anchor 800 VDC adoption to i) the release of NVIDIA's most power-hungry platforms and ii) the growth of AI training. With Rubin Ultra and Feynman releasing in 2027 and 2028, and assuming a 6-12 month ramp, we model  $10\%$  of 2027 AI training additions adopt 800 VDC,  $80\%$  in 2028, and  $100\%$  from 2029 onwards. For inference, we lag & discount training adoption, cognizant of the lower rack power density and initial phases of 800 VDC being inefficient vs traditional distribution.

How much of the data center market is impacted? We estimate  $15\%$  of 2030 global data center capacity and  $25\%$  of GW additions to 2030 will feature 800 VDC. This phases through  $5\%$  of total additions in 2027,  $35\%$  in 2028 & 2029, and  $45\%$  in 2030. AI 800 VDC additions are back-end loaded as we likely only see inference adoption in a major way post 2030, by which point inference is also the predominant driver of AI additions.

What content is at risk? We model the three phases of electrical content change. Each phase strips legacy AC equipment (in favor of simplified distribution & DC equipment) and cabling (in favour of busway) from the power train. Phase 1 delivers 800 VDC "sidecar" power racks and claims the role of AC PDUs (-40% by 2030 in our base case). Phase 2 uproots AC distribution further upstream with the UPS (for IT loads, -60%). Phase 3 replaces switchgear (-25%) and transformers (-80%) with solid-state transformers (SST).

Is it all bad news? No. Whilst the market is preoccupied with headwinds, we identify three distinct growth opportunities: 1) New 800 VDC equipment; leveraging power distribution expertise to enter new markets such as sidecars, DC breakers and SSTs. 2) Liquid cooling; scales with power density and 800 VDC. 3) Automation; higher voltages and the need for simultaneous power, thermal, and compute management require smarter automation.

Is it game over for UPS? No. Despite fears, UPS can still grow low double-digit CAGR over the next 5-years. Though UPS for IT loads is partially replaced in the 800 VDC shift (TAM -60% by 2030), UPS for Thermal loads linked to liquid coolant distribution units (CDUs) sees strong growth (~30% p.a.) to 2030. CDUs are traditionally AC technology and require the same power backup, conditioning, and surge protection of the IT load they cool.

We find the net impact on growth to be modestly negative at a  $< 2$ pp p.a. headwind to 2030 (gross:  $-6 \%$ p.a., offset:  $+4 \%$ ). By 2030 the 800 VDC shift delivers a net -  $\$ 0.65$ B/GW reduction in AI TAM, or -  $12 \%$ from an all- in  $\$ 5.5$ B/GW. In our bull case we assume OEMs accrue a higher TAM through value- based pricing over energy savings from more efficient equipment, in line with OEMs suggesting 800 VDC could be TAM positive.

# INVESTMENT IMPLICATIONS

Views on companies and positioning? Nuanced. We positively view liquid cooling exposure and a UPS business to leverage UPS/CDU cross-selling (Schneider, Eaton, Vertiv (NC)). We also favour automation as the AI factory requires greater cross-system coordination (Schneider, Siemens). Strong DC heritage (ABB) and BESS exposure (Schneider, ABB) are also tailwinds. All switchgear and transformer suppliers will have to (in/o)rganically develop their SST capabilities as the SST poses an outer-year existential threat to core switchgear and transformer functions. We would flag Eaton and ABB have made the first moves here with their acquisitions of Resilient Power Systems and DGMatrix, respectively. Given the dearth of data on product-level exposures by OEM, the analysis on companies is largely qualitative, with the focus of this note on quantifying the impact of 800 VDC on growth and TAM for the industry as a whole.

# Table Of Contents

Executive Summary 3

Why are data centers shifting to 800 VDC? 9

How will this transition unfold? 13

How much of new data center capacity will be 800 VDC? 15

How does the electrical content/GW change when going from status quo to 800 VDC? 21

How can the Electricals offset the 800 VDC disruption? 24

How does the growing share of 800 VDC data centers change the total data center TAM?

Which companies are most affected? 41

# DETAILS

# EXECUTIVE SUMMARY

# WHY is there a shift to 800 VDC?

Hyperscalers are moving in lock-step in a race to build and monetise the most advanced "artificial general intelligence" (AGI) platform, and to win this race investments in compute continue to accelerate. Epoch Al estimate that two-thirds of the improvements in language model performance since 2015 have been driven by scaling compute, which itself has been growing by 4.6 p.a. for frontier models (Exhibit 1). So long as model performance continues to improve, hyperscaler data center capacity expansions can continue to rise and any efficiency gains through architectural improvements are reinvested into larger models. Consensus expectations for Hyperscaler and Neocloud capex suggest spending rises significantly in 2026 and continues to scale throughout the second half of the decade (Exhibit 2).

NVIDIA is slated to release new platforms annually to support this build-out, with each design more power-hungry than the last. For context, the industry average power density likely tops out at 50 kW/rack, and the releases of Blackwell and Blackwell Ultra have led to a sizable step-up to 120 kW/rack and 180 kW/rack respectively (Exhibit 3). This has so far been manageable using the status quo distribution of 48 VDC to the rack (Exhibit 4). NVIDIA, with Rubin Ultra and Feynman respectively aims to  $>3x$  and  $>5x$  this peak rack power density. To quote Schneider this becomes "impossible" due to i) power losses with higher current, ii) space and practical limitations, and iii) copper usage (weight & cost implications).

NVIDIA's 800 VDC and Mount Diablo (Meta, Google, Microsoft) aim to solve for this bottleneck and plan to overhaul the design of the data center.

EXHIBIT 1: Frontier AI Models have been becoming increasingly compute-intensive.  
Frontier AI Models Training Compute (1980-2025)  
![](images/cbf3c970bee7e2fc46015657ac724453f5274ccac09d14659844017afbedaf3a.jpg)  
Source: Epoch Al, Bernstein analysis

EXHIBIT 2: Consensus expectations for Hyperscaler and Neocloud capex suggest spending rises significantly in 2026 and continues to scale throughout the second half of the decade.  
![](images/7ee3c3b27991bd841bb46997d531db5a60902f14e8cfd3fd2ebdd7df47925c87.jpg)  
Source:Visible Alpha,Bernstein analysis

NVIDIA Platform Rack Density (kW/rack)  
![](images/aa3999ae04aec2a5fdf22be7ac38220c98ecd31505c09ff072d8378c7c92e2f4.jpg)  
Source: Bernstein US Semiconductors team, Eaton reports, Schneider blog, Bernstein analysis  
The 1 MW AIIT rack is coming, and it needs 800 VDC power - Schneider Electric Blog  
Source: Schneider blog

![](images/450e321843bc260a1211ba4ab93d30861ec4379535d2fe555018e9ebf7f64718.jpg)  
EXHIBIT 3: NVIDIA rack density by platform is growing with each annual release, with Rubin Ultra likely "impossible" to power using conventional distribution.  
EXHIBIT 4: Conventional distribution supplies 48 VDC to the compute/server rack.

![](images/3d0d41d92557835e8ba244cd8fa74e7d62b7fe5f68188d2204aca07e817d8ddf.jpg)

# HOW will the 800 VDC shift unfold?

NVIDIA and Mt Diablo are both aiming to phase any power distribution architectural changes gradually, so we don't expect to jump from conventional distribution to a "DC-native" data center in one fell swoop (Exhibit 5).

Phase 1: Sidecar & Whitespace retrofit. A key stepping stone to deliver 800 VDC to the IT rack is the commercial availability of the sidecar / power rack and DC distribution, announced in Oct '25 en masse by the Electrical Equipment OEMs (see Schneider, Eaton, Vertiv). A sidecar receives facility 400 VAC and steps it up to 800 VDC to power (an / several) IT rack(s) (Exhibit 6), while also consolidating all power conversion, distribution and protection and saving precious IT rack space. This simplifies distribution and removes all AC distribution at the rack level past the sidecar.

Phase 2: Battery storage (BESS/BBU) & Hybrid AC/DC distribution. NVIDIA/Mt Diablo also has their sights set on removing unnecessary AC  $\leftrightarrow$  DC conversions and their associated power losses, planning to partially replace the UPS with battery energy storage systems (BESS) and battery backup units (BBU) (Exhibit 7). Replace the backup power (BBU, BESS), surge protection (eFuse), and power conditioning (solid-state transformer) of a centralised UPS system and one can save on redundant power conversion steps and the associated i) power losses & ii) failure points. Below we also model how higher liquid cooling intensity helps to offset some of this lost addressable opportunity for the UPS.

Phase 3: Solid State Transformers & MV to 800 VDC distribution. The final step to a "DC-native" data center replaces Switchgear and conventional Transformers with a Solid-State Transformer (SST), applying power electronics to both step-down the voltage from grid AC (35 kVAC) to facility 800 VDC, and handling the rapid switching between power sources.

![](images/f7260fa92291b7f141e9b1db1d9fc974d853d1288a7ec533d07ae360fe40af38.jpg)  
EXHIBIT 5: Conventional distribution vs a future "DC-native" data center

Building the 800 VDC Ecosystem for Efficient, Scalable AI Factories | NVIDIA

Technical Blog

Source: NVIDIA technical blog

![](images/27f069a6a1b84e2e48344f36d4a98c90fa858781da08b92faa2118344080a0c6.jpg)  
EXHIBIT 6: The sidecar / disaggregated power rack.

The 1 MW AI IT rack is coming, and it needs 800 VDC power - Schneider Electric

Blog

Source: Schneider blog

# WHEN does the 800 VDC shift take place?

800 VDC distribution may only manifest towards the end of the decade, though in accordance with component lead times, orders for new equipment are typically placed 12-18 months before delivery & installation. In conversation with our Bernstein US Semiconductors team, we expect 800 VDC distribution to be necessary as early as NVIDIA Rubin Ultra deployments reach the market, given the strong step-up in kW/rack of the Rubin Ultra (600 kW/rack) from Blackwell Ultra (180 kW/rack). This is corroborated by Schneider as, in recent blog post (link), they mention the status quo distribution architectures are "difficult at 200 kW per rack and impossible at 400 kW per rack".

In our base case we assume that NVIDIA's Hybrid AC/DC distribution model (Exhibit 7) is mature by 2030, and so most new-build AI training data centers (more on this below) feature BESS (replacing UPS) and Sidecars (replacing AC PDUs & AC distribution). Our base case assumes SSTs may be released but only the most state-of-the-art data centers adopt the nascent technology, given that besides what one may think of the data center space, the electrical space is infamously slow-moving, burgeoning by safety, reliability, and regulatory barriers. We also conduct a "bull/bear" scenario analysis taking different views on the distribution architecture mature by 2030.

# EXHIBIT 7: Datacenter architecture forecasts, with interim phases depicting incremental improvements to distribution.

![](images/f6a72490df005bd7b4b5155c3353e28b2e382192dd13743192b309ddef8e84ca.jpg)  
Phase 1: White Space Retrofit.  
Adds LV rectifiers and DC distribution in the server room while keeping LV MSB, UPS, and PDU, enabling partial 800 VDC deployment. PDU removed.  
Phase 2: Hybrid Power. Integrates battery energy storage (BESS) alongside existing AC gear and DC rectifiers, increasing 800 VDC coverage but retaining key AC equipment. UPS removed.  
Phase 3: MV to 800 VDC. Replaces LV MSB, UPS, and PDU with MV rectifiers or solid-state transformers, simplifying infrastructure and enabling near full 800 VDC distribution. Transformer & switchgear removed.

800 VDC Architecture for Next-Generation AI Infrastructure

Source: NVIDIA Whitepaper

# HOW MUCH of the data center market is affected by 800 VDC?

We forecast total data center capacity growth using simplified assumptions driven by total data center capacity, non-AI capacity, and inferencing capacity growth to avoid the risk of over-engineered precision on the exact phasing of GW additions. With this analysis we aren't necessarily taking a stance on the data center capacity additions and for this we take a fairly consensual view. Our critical contribution to the debate is the mapping of capacity additions to the ramp of NVIDIA's new platforms and to equipment we argue could be at risk, alongside any countervailing offsets.

Our headline assumption is that inference does not immediately require a move to 800 VDC architecture, given that inference seems to top out between  $60\mathrm{kW / rack}$  (Exhibit 22) and  $160\mathrm{kW / rack}$  (Qualcomm - link), well before conventional 48 VDC distribution is challenged. This is corroborated in discussion with the Bernstein US Semiconductors team, indicating inference data centers still aim to maximise "performance-per-watt" within a given footprint, but the performance metric shifts from effectively solely compute to broader metrics including ensuring rapid access to memory and networking capabilities to reduce latency, tempering expectations for the maximum inferencing rack density. We do allow AI Inference to take up 800 VDC once the technology can be shown to be proven in Training data centers, and we assume fewer Inferencing data centers will need/want 800 VDC as the only remaining driver is the efficiency gains.

Embedded in our assumptions is the notion that inferencing has to take share from training on the incremental AI data center additions, especially towards the end of the decade. Inferencing is the only way for hyperscalers to monetise the staggering capex invested in data centers so far; as investors are already prodding at a potential AI bubble, if training still dominates AI capacity additions by 2030, the bubble would surely burst. One could complicate the analysis further assuming some AI training data centers are able to transform into inference data centers (to the extent that capacity is fungible), though we do not model this here.

Net, our implied "800 VDC" GWs are determined by these two factors, and though 800 VDC dominates training new-build data centers by the end of the decade, in the broader context the 800 VDC architecture affects  $25\%$  of total data center additions by 2030 (Exhibit 34).

# How does the growing share of 800 VDC data centers change the total data center TAM?

We find the net impact on growth to be modestly negative at a  $< 2$ pp p.a. headwind to 2030 (gross:  $-6 \%$ p.a., offset:  $+4 \%$ ). By 2030 the 800 VDC shift delivers a net -  $0.65 \mathrm{~B} / \mathrm{GW}$  reduction in TAM, or -  $12 \%$ from an all- in  $\$ 5.5 \mathrm{~B} / \mathrm{GW}$ . In our bull case we assume OEMs accrue a higher TAM through value- based pricing over energy savings from more efficient equipment, in line with

OEMs suggesting 800 VDC could be TAM positive.

In the bull case, with the value-based pricing above, we model an incrementally positive impact on growth. We model the same severity of gross headwinds in the bull case as the base, though allow OEMs to i) capture a higher share of the new equipment markets created, and ii) price up on the value of equipment they replace, extracting some value from the saved energy losses from the new distribution. This results in a +70bps p.a. tailwind to growth or a +$0.3B/GW (+5%) expansion in TAM. We are more cautious in our base case but offer the bull case to complement more positive commentary from the OEMs.

# EXHIBIT 8: In our base case for 800VDC disintermediation, the growth outlook is bifurcated with headwinds in 2028 & 2029 as training revenues are cut while training is the key driver of spend, and a strong catch-up in 2030 as inferencing takes a hold.

The key offsets of automation, SSTs, UPS/CDU integration help to reduce the impact on growth CAGR to  $< 1$  pp p.a. (2025-2030).

![](images/a38ff0febd13611534d1cd72875738bcf90b6137f3be28dffd0b4d64c7cb0407.jpg)  
Source: Bernstein analysis and estimates

Which companies are most affected?

The 800 VDC transition promotes a swathe of new equipment to data center distribution in an effort to increase rack power density and energy efficiency.

Liquid cooling | Schneider, Eaton, Vertiv. The companies with a strong liquid cooling platform such as Vertiv, Eaton (with Boyd), and Schneider (with Motivair), stand to benefit from a sustained upswing in liquid cooling growth. Eaton & Schneider benefit uniquely in that they have large UPS businesses to cross-sell with coolant distribution units (CDUs), though worth noting they are also most at risk of disintermediation as and when UPS for IT loads are phased out.

Busway / PDUs | Legrand, Vertiv, Eaton. Legrand benefits from busway exposure, and DC PDUs available to replace AC PDUs. It is possible however, that since PDUs would likely be consolidated into the sidecar, that data center operators & hyperscalers would prefer a single supplier to deliver the sidecar with the understanding that all components would be on a common system and natively integrated. If hyperscalers continue with a "best-in-breed" procurement philosophy selecting preferred suppliers for each component within the sidecar, then Legrand still has a strong position. The monitoring capabilities of intelligent rack PDUs may pass onto busway overhead and their associated tap-off boxes. With a market leading position in busway infrastructure, Legrand is well-positioned to mop up any shortfall in demand for rack-mounted PDUs.

Cabling | Prysmian. The flip-side of a move to busway is a reduction in cabling sold to data centers, directly affecting Prysmian. Prysmian have ambitions to double their direct sales into data centers by 2028, which we don't see as at risk since the 800 VDC transition would only largely affect the final year of their target window, though 2028 onwards we would expect this headwind to intensify.

Automation | Siemens, Schneider, Eaton. We model automation growing at a  $40\%$  CAGR to 2030 with AI data centers scaling and increasing the volume of tags required, while the complexity of the simultaneous power, cooling, and compute systems grows. This reemphasises the requirement for more advanced automation with a higher degree of cross-system coordination, which has a mix effect on the TAM sold into data centers.

Solid-State Transformers | Eaton, Schneider, ABB. In our base case we model Solid-State Transformers replace the lost TAM from switchgear and transformers (as it replaces those functions, and OEMs would likely apply a value-based pricing model). We assume that the traditional Electricals win  $50\%$  of that market, with the remainder is held by power electronics names like Delta and new entrants like Heron Power. In our bull case, we allow for the possibility that the Electricals can also apply value-based pricing on the net present value of energy savings that Solid-State Transformers can provide as part of "DC-native" data center architecture. This allows the OEMs to price up, and in our bull case we also assume the Electricals win a larger share of the new market, as hyperscalers and data center operators prefer suppliers with domain expertise.

We argue Schneider and Eaton are the most affected suppliers, with more touchpoints for the 800 VDC transition for their data center businesses than any other OEM. Vertiv would be a third option, though we understand their UPS business is only a small share of their overall data center portfolio. This is in part a function of the breadth of their portfolios, with other large players such as Siemens (no UPS business), ABB (no automation/cooling exposure), and Legrand (limited greyspace exposure) less entrenched within the data center and so at marginally lower risk of disintermediation.

EXHIBIT 9: A view on the indicative net impact of 800 VDC distribution.

![](images/aa3eb091be0e60fb10a57e089b3bceb55882dddb8e428523a734a165fe9bfcc0.jpg)  
Source: Company reports, Bernstein analysis and estimates

EXHIBIT 10: A summary screen of main products disrupted by 800 VDC disruption, and their key suppliers.  

<table><tr><td colspan="10">800 VDC Distribution - Disruption/Offset Screen</td></tr><tr><td>Product Disrupted</td><td>$B/GW</td><td>Replaced by 2030, base (%)</td><td>Primary function</td><td>Secondary function</td><td>800 VDC changes</td><td>Main players</td><td>Product Offset</td><td>$B/GW by 2030</td><td>(Potential) Key Beneficiaries</td></tr><tr><td>AC PDU &amp; distribution</td><td>0.13</td><td>-40%</td><td>Distributes power from the UPS or main supply to servers and devices.</td><td>(Intelligent PDUs) Monitoring, alerting, data logging, and integration with data center infrastructure management (DCIM) systems.</td><td>Basic PDUs are replaced by Busway &amp; power delivery is simplified. AC distribution replaced by DC breakers, and these components are consolidated in a sidebar.</td><td>legrand Schneider E-T-N</td><td rowspan="2">High-amperage Busway / Busbars (and DC breakers &amp; sidebands)</td><td rowspan="2">0.52</td><td rowspan="2">legrand VERTIV E-T-N</td></tr><tr><td>Cabling</td><td>0.55</td><td>-40%</td><td>Provides pathways for power and data between components.</td><td>-</td><td>Cabling to be replaced by high amperage Busway and Busbars given the transition to much higher power draw leading to bulky and heavy cable impractical for a DC-native data center of the future.</td><td>prysmior Southwire NEXANS</td></tr><tr><td>Air Cooling</td><td>0.65</td><td>-50%</td><td>Cooling critical components to prevent thermal throttling or damage.</td><td>-</td><td>Air cooling is already being replaced by liquid cooling, a shift which will only accelerate as rack densities rise and as liquids are orders of magnitude more effective as coolants than air.</td><td>STULZ Schneider VERTIV</td><td>Liquid Cooling</td><td>0.42</td><td>VERTIV E-T-N Schneider VERTIV</td></tr><tr><td colspan="3">Automation: DCIM software and sensors</td><td>Cross-system coordination to optimise performance, minimise waste, and maximise uptime.</td><td>Detailed monitoring data to guide incremental improvements in power distribution architecture.</td><td>Cross-system coordination now critical (thermal, power, and compute); expect automation intensity of data centers to ramp both in volume (tags) and the relative effort of these tags.</td><td>Schneider SIEMENSE T-N</td><td>Automation: DCIM software and sensors</td><td>0.81</td><td>Schneider SIEMENSE T-N</td></tr><tr><td rowspan="2">Uninterrupted Power Supply</td><td rowspan="2">1.53</td><td rowspan="2">-50%</td><td rowspan="2">Supplies backup power during outages to keep systems running.</td><td rowspan="2">Improves power quality by reducing fluctuations.</td><td rowspan="2">UPS to be replaced/redistributed by Battery Backup Units (BBU) and Battery Energy Storage Systems (BESS) to limit the single centralised point of failure and unnecessary conversions between AC-c&gt;DC voltages.</td><td rowspan="2">Schneider E-T-N VERTIV</td><td>Battery Backup Units (BBU) (and BESS)</td><td>0.25</td><td>Schneider A-B-E-M-Inceas</td></tr><tr><td>UPS &amp; Coolant Distribution Unit cross-selling</td><td>0.21</td><td>VERTIV E-T-N Schneider VERTIV</td></tr><tr><td>Transformer</td><td>0.54</td><td>-80%</td><td>Adjusts incoming power to the correct voltage for data center equipment, by stepping up or down.</td><td>-</td><td rowspan="2">Solid-State Transformer (SST) to replace the conventional transformer and switchgear as a lighter, smaller, and more efficient alternative, able to step down and convert grid AC to 800 VDC, and manage rapid switching between power sources enabled by power electronics.</td><td>E-T-N HITACHI MELDEN ENERGY SIEMENS</td><td rowspan="2">Solid-State Transformer</td><td rowspan="2">0.30</td><td rowspan="2">E-T-N A-DELTA HERON</td></tr><tr><td>Switchgear</td><td>0.65</td><td>-25%</td><td>Directs and controls the flow of electricity within the facility.</td><td>Allows safe shutdown and isolation during maintenance or faults.</td><td>Schneider VERTIV SIEMENS</td></tr></table>

Source: Dell'Oro, Bernstein analysis and estimates

# WHY ARE DATA CENTERS SHIFTING TO 800 VDC?

# What is the 800 VDC Ecosystem (and is it the same as Mt Diablo)?

Solving for the future of megawatt-scale racks. Both Mt Diablo (Meta, Microsoft, Google) and 800 VDC (NVIDIA) are attempting to solve for a higher power density compute rack to support more intensive training and inferencing workloads. Current distribution architecture (48 or 54 V) would require too high of a current to be practical, particularly from an energy efficiency standpoint, as higher current distribution is dramatically more wasteful.

The scarce space within the compute rack. Mt. Diablo and 800 VDC aim to remove power conversions from the IT rack and make the first step with a disaggregated power rack / sidecar, respectively. The Mt Diablo power rack handles the conversion and stepping-up from facility 480 VAC to deliver  $\pm 400$  VDC (or 800 VDC) to a server rack (Exhibit 14). This splits the traditional IT + Power rack and leaves each rack "optimized for its primary function". This in principle is replicated within NVIDIA's roadmap, as both designs aim to retrofit the whitespace while they wait for greyspace distribution to catch up (Exhibit 18).

Unnecessary AC  $\leftrightarrow$  DC conversions. NVIDIA's 800 VDC ultimately replaces the sidecar with facility-level higher voltage distribution, moving 800 VDC further upstream into the greyspace. The end goal of both NVIDIA's 800 VDC and Mt Diablo is a DC-native data center with 800 VDC distribution.

EXHIBIT 11: The Standard Power Architecture for Data Centers is 54V, Increasing Rack Density Beyond 200KW Under This Status Quo Creates Several Problems, But Shifting to an 800V DC Architechture Solves Them  

<table><tr><td>The Problems With Maintaining the Status Quo (54V DC Architecture)</td><td>How Transitioning to 800V DC Architecture Solves These Problems</td></tr><tr><td>Space Constraints Become a Challenge - Greater power density would require more rack space for AC to DC power conversion (via power shelves), thus reducing the space needed to house the compute</td><td>Enables more power per server rack and smaller cables - running at a higher voltage means lower current at the same power.</td></tr><tr><td>Requires A Step-Function Increase in Copper Content &amp; Other Materials - 54 V DC would require 200kg of copper, so that would mean 200K KG of copper for the busbars in a single GW data center, a 45% content increase</td><td>Simplifies a data center&#x27;s power architecture - fewer components and materials means more usable white space to house compute and fewer failure points (less maintenance)</td></tr><tr><td>Power Conversion Less Efficient - Repeated AC-DC conversion is not efficient and there are more failure points</td><td>Increases energy efficiency and reduces heat loss - reduces energy consumption by up to 5% because the electricity goes through fewer conversion steps from the grid to the chip</td></tr></table>

Source: Bernstein analysis

EXHIBIT 12: Detailed Flow Chart: How Electricity Gets from the Grid to the GPU in a 54V Data Center.  
![](images/44c6b4161f52e2126922e307470c4f17a385b77edb17240b47401d4a9a974eb5.jpg)  
Source: Bernstein analysis, BloombergNEF

EXHIBIT 13: "Yesterday" traditional power distribution is associated with a  $10 - 13\%$  energy loss.

Data Center High Voltage DC Distribution, Microsoft  
![](images/8f6aed84bd68e7b729295ac0772fb243a697c750b00a89b78909e0b5ae3ec471.jpg)  
Source: Bernstein analysis, OCP APAC Summit Presentation

EXHIBIT 15: The 800 VDC native data center of "Tomorrow" both enables higher peak IT rack power density and lower energy loss of  $7 - 10\%$ .

Data Center High Voltage DC Distribution, Microsoft  
![](images/60dc0e921f4407553e2052f3563ca6427561e7d1494876beb631a434f79b7dd8.jpg)  
Source: Bernstein analysis, OCP APAC Summit Presentation

EXHIBIT 14: Though the sidecar enables higher peak IT rack power density, it is associated with higher  $12 - 16\%$  energy loss.

Data Center High Voltage DC Distribution, Microsoft  
![](images/fa7d33046dad64766b649257b4ac133f8e51cb069b99c54409f09aa9b1e3958b.jpg)  
Source: Bernstein analysis, OCP APAC Summit Presentation

EXHIBIT 16: Energy losses to get worse before they get better, as the sidecar is less efficient than traditional distribution, while DC native distribution is the most efficient.

![](images/56597a7a134e9b51c191810905388f20400909e0fd81ba6dc19a53f70904ac65.jpg)  
Source: Bernstein analysis, OCP APAC Summit Presentation

EXHIBIT 17: NVIDIA's ambitions for 800 VDC distribution all the way to the board, replacing the intermediate 16:1 step-down to 50V and the 4:1 further step down to 12.5V.

![](images/fa1b44573961c9c155ef927cd2a92d6550f19bccf7d55eccb4798be104573a80.jpg)  
Figure 2. NVIDIA Kyber rack power delivery

The NVIDIA MGX architecture will evolve with the upcoming NVIDIA Kyber rack architecture, which is designed to use this new 800 VDC architecture (see Figure 2). Power is distributed at a high voltage directly to each compute node, where a late-stage, high-ratio 64:1 LLC converter efficiently steps it down to 12 VDC immediately adjacent to the GPU. This single-stage conversion is more efficient and occupies  $26\%$  less area than traditional multi-stage approaches, freeing up valuable real estate near the processor.

Source: NVIDIA company reports

# HOW WILL THIS TRANSITION UNFOLD?

Forecast data center architecture (Exhibit 18), published in a recent NVIDIA Whitepaper, details the gradual phasing out of AC distribution, among other changes, from the distribution of today to the final 800 VDC distribution framework of tomorrow.

# Phase 1: Sidecar & Whitespace retrofit.

In the white space retrofit, we move from PDUs and AC Distribution to a LV Rectifier, stepping up to 800 VDC and DC distribution + energy storage in a dedicated Power Rack. Then the DC is pushed to the Compute Rack, where no further conversions are needed, and the only Power requirements are stepping down from 800 VDC to safe levels for the boards.

# Phase 2: Battery storage (BESS/BBU) & Hybrid AC/DC distribution.

Under the Hybrid Power Distribution model, we remove 2 more conversions (AC→DC, and DC→AC) by replacing the UPS with facility-level Battery Energy Storage Solutions (BESS), and rack-level Battery Backup Units (BBUs) built into the Power Rack.

# Phase 3: Solid State Transformers & MV to 800 VDC distribution.

In the final form of 800 VDC architecture, we replace Switchgear & Transformers with a Solid State Transformer (SST) able to handle stepping-down of grid AC, the conversion of grid AC to 800 VDC, and storage of emergency electricity. The Compute Rack is also expected to be able to handle 64:1 stepping-down of 800 VDC to 12.5VDC, skipping the intermediate 54VDC distribution and releasing more space in the Compute Rack.

Priorities for hyperscalers and NVIDIA in the near term seem to be improving the power density of compute racks, with a move to grey space changes in the more medium term.

NVIDIA's Rubin Ultra is set to release in the second half of 2027, in line with NVIDIA's annual product release cycle, and likely reaches volumes by 2028. This means orders could come in by H2 2026, which has direct near term impact for the European Electricals. This lines up with comments from Vertiv for example, with their 800 VDC portfolio commercially available in the second half of 2026 (link). Heron Power, a Series A Energy Startup and NVIDIA partner, plans for partner installations in early 2027 of Heron Link, a medium-voltage Solid-State Transformer, signing letter-of-intent with Crusoe for the 1.2GW Stagate data center campus in Texas.

We would caution expectations on the commercial availability of SSTs, given it is a highly nascent technology requiring certifications and considerable testing before adoption, though we expect 800 VDC power distribution

equipment to be faster to market given the pre-existing standards approved, which we discuss in more detail below.

# EXHIBIT 18: Datacenter architecture forecasts, with interim phases depicting incremental improvements to distribution.

![](images/298f9352ab33312b96ac20da20ce08a35b4ef1323104e24c20cf7b3101af73a0.jpg)  
Phase 1: White Space Retrofit.  
Adds LV rectifiers and DC distribution in the server room while keeping LV MSB, UPS, and PDU, enabling partial 800 VDC deployment. PDU removed.  
Phase 2: Hybrid Power. Integrates battery energy storage (BESS) alongside existing AC gear and DC rectifiers, increasing 800 VDC coverage but retaining key AC equipment. UPS removed.  
Phase 3: MV to 800 VDC. Replaces LV MSB, UPS, and PDU with MV rectifiers or solid-state transformers, simplifying infrastructure and enabling near full 800 VDC distribution. Transformer & switchgear removed.

800 VDC Architecture for Next-Generation AI Infrastructure

Source: NVIDIA Whitepaper

# Certifications and safety.

800 VDC distribution for data centers opens significant operational and safety risks, highlighted in more detail in Exhibit 19. Examples of these include touch safety and arc flash protection, without which any maintenance would become hazardous and the reliability of the data center would be reduced.

Certifications would be otherwise time-consuming to obtain, however since 800 V & ±400 V is an established voltage rating for EV charging, the standards are already in place (Exhibit 20). This accelerates the potential time to market by lessening a key hurdle of regulatory approval. In the same vein, existing use cases for 1.5 kV or ±750 V distribution establish IEC/UL standards and enable a potential future move to 1,500 VDC distribution for even higher rack density distribution, while still within the confines of Low Voltage distribution (0 V - 1.5 kV). This was hinted at in a recent NVIDIA whitepaper.

Safety remains a key "bottleneck", though, for the Electricals, it represents an expansion in TAM. A higher requirement on safety enables the power distribution OEMs to cross-sell their protection equipment and incrementally more expensive connectors for example, a point raised in the recent Bernstein US Machinery channel check call with Rosendin, a Large US Electrical Contractor.

EXHIBIT 19: The 800 VDC architecture bears significant operational and safety risks.  
Safety Aspects of HVDC Systems  
EXHIBIT 20: 800 VDC is higher voltage for Data centers but industry standard for EV charging infrastructure.  
![](images/771591fd3cd829d95b8ea9a25bc13023e87ffb953b83905a0fda80f97b527ab7.jpg)  
Source: Molex, OCP APAC Summit 2025 presentation

DC Distribution Voltage Trends  
FROM IDEAS TO IMPACT  
![](images/174eced9c22aa1a3078fd0aa8de0d4d4b53158fba02a261f3c35efbe587a317f.jpg)  
Source: Delta, OCP APAC Summit 2025 presentation

![](images/e74b2987a4dc1a7928915b213bd04ea7c77492f1c37458995a74d4b53dd9ac22.jpg)  
OCP 2025 ADAC 2025

# HOW MANY OF NEW DATA CENTER CAPACITY WILL BE 800 VDC?

How should we approach the market impact on the Electrical Equipment manufacturers from 800 VDC?

To map the impact to the market, we model data center capacity out of 2030, with AI data centers growing at  $40\%$  CAGR and non-AI data centers to grow at a  $5\%$  CAGR, which delivers a  $17.5\%$  CAGR for total data center capacity. We use a starting point of total AI data center capacity of 10GW, which accounts for  $15\%$  of total data center capacity in 2024, aligning ourselves with work by Epoch Ch Al and EPRI in their white paper on AI power demand (link).

In our model, inferencing starts out as  $30\%$  of AI data center capacity in 2024/2025, and scales to  $\sim 50\%$  by 2030; this has the implication that training additions grow out to 2027 but decelerate out to 2030. This is intuitive as investors are already raising concerns on the sustainability and ROI of massive data center capex, which would only intensity if the revenue-generating inferencing doesn't scale up fast enough. We would also note that until 2030, cloud-based inference deployments of ChatGPT / Gemini AI likely dominate inferencing, while a distributed inference model embedded within Enterprise & Colocation data centers may ramp up post 2030 and not require the high power density of cloud-based inference, dampening the share of inference GW additions which require 800 VDC.

With the help of our US Semiconductors team, we map the phasing of NVIDIA's annual product cycle and anticipated rack density to market shares of the racks on each platform, and the resulting blended average rack density for each year (Exhibit 31).

800 VDC is only necessary for Rubin Ultra (600kW/rack) and Feynman (1MW/rack), since Blackwell and Rubin installations are below the 400kW/rack threshold for traditional distribution to become "impossible". Similarly, for inference, we assume that since even agentic AI is unlikely to require  $>400\mathrm{kW}$ /rack densities (Exhibit 22). This implies that inferencing workloads will not immediately require 800 VDC distribution, and penetration of 800 VDC within inferencing will likely be a function of efficiency gains (Exhibit 16), rather than power density requirements.

Key differences in challenges of inference vs training. Since compute is no longer the primary bottleneck (Exhibit 21), power-hungry NVIDIA Rubin Ultra & Feynman chips are likely not as urgently demanded. The outsized focus on efficiency & latency is a critical point of difference, since 800 VDC promises more efficient DC distribution by Phase 3 which is likely a tailwind to 800 VDC adoption for inference. We would highlight however, that the Phase 1 whitespace retrofit with a sidecar is actually less efficient than traditional distribution (Exhibit 13 & Exhibit 14), and so we wouldn't expect inference data centers to adopt 800 VDC until the technology is truly mature  $(2030+)$ . Finally, security & compliance with local regulations remains a key driver, highlighted in a Bernstein Real Estate expert call with Equinix EMEA President. As location becomes more dear for inference data centers, you could expect the power prices they face to likely be higher on average, underscoring the benefits of more efficient distribution. Net, this means 800 VDC will be i) relevant for inference but only due to efficiency benefits, and ii) only once we reach Phase 3 "DC-native" data center where energy efficiency gains are well established (Exhibit 15).

Tracking the GWs of data centers we expect to be associated with the 800 VDC architecture. We apply the rack share of Rubin Ultra & Feynman platforms to the training GW additions from Exhibit 26. We can see that the step change in 800 VDC

penetration is likely to occur in 2028/2029, as Rubin Ultra reaches volumes, furthered by the release of Feynman (Exhibit 33). We model 800 VDC will affect  $\sim 5\%$  of total GW additions in 2027,  $\sim 35\%$  in 2028 and 2029, and  $\sim 45\%$  in 2029 and 2030. Net, 800 VDC accounts for  $25\%$  of total incremental additions over the next 5 years, and this is back-end loaded.

EXHIBIT 21: Of the various challenges of inference vs training, we view the resource, optimisation, and security differences as critical.  

<table><tr><td>Category</td><td>Training</td><td>Inference</td></tr><tr><td>Operational complexity</td><td>• Planned, fixed-duration runs with predictable resource needs.
• Scaling needs are clear in advance.</td><td>• Continuous or bursty workloads for real-time inference.
• Autoscaling and traffic management and routing are essential to handle dynamic demand.</td></tr><tr><td>Latency and throughput</td><td>• Optimized for throughput.
• Latency is secondary</td><td>• Latency-sensitive and concurrency-heavy.
• Must deliver low time-to-first-token while supporting many simultaneous sessions.</td></tr><tr><td>Resource management</td><td>• Primarily compute-bound.
• Large models stay loaded throughout the training.
• Checkpoint writing must be handled efficiently.
• Node failure management for long-running training workloads.</td><td>• Often memory-bound because of model size and per-request state.
• Requires memory-efficient serving techniques to prevent compute underutilization.
• Checkpoint loading must be efficient to enable fast scaling with dynamic demand.</td></tr><tr><td>Optimization strategies</td><td>• Focus on maximizing accelerator utilization and fast convergence.
• Optimizing data pipelines, using mixed precision.
• Adaptive hyperparameters.</td><td>• Focus on minimizing per-request latency.
• High efficiency and cost-per-request.
• Leverage hardware accelerator architecture-aware optimizations, model compression, and caching to serve responses faster.</td></tr><tr><td>Security and compliance</td><td>• Controlled, internal environments with limited external exposure.</td><td>• Public or customer-facing endpoints.
• Often requires tenant isolation and API key management.
• Traffic encryption and compliance enforcement.</td></tr><tr><td>Cost control</td><td>• Predictable, capped costs tied to the length of the training run and the provisioned hardware resources.</td><td>• Variable, usage-driven costs.
• Risk of over-provisioning or idle spend because of request spikes.
• Scaling must be carefully tuned to match demand patterns.</td></tr></table>

Challenges of inference compared to training - AWS Prescriptive Guidance

Source: AWS

![](images/7fb26600eec9a1d21db131e0e9523d50338bc366b403669e30d95ed9dd6aaae3.jpg)  
EXHIBIT 22: Schneider's white paper on inferencing workloads put an approximate upper limit on infrerencing kW/rack at  $60+$ , well below the  $\sim1,000\mathrm{kW}/\mathrm{rack}$  of NVIDIA Feynman.

Generative AI Inferencing Ramp-up: A CIOs Guide to Physical Infrastructure Considerations | Schneider Electric

Source: Schneider reports.

EXHIBIT 23: Data Center Capacity by purpose (2024-2030E).  

<table><tr><td>Capacity, GW</td><td>2024</td><td>2025E</td><td>2026E</td><td>2027E</td><td>2028E</td><td>2029E</td><td>2030E</td></tr><tr><td>AI Training capacity</td><td>7</td><td>13</td><td>21</td><td>29</td><td>37</td><td>44</td><td>49</td></tr><tr><td>as a % of AI</td><td>70%</td><td>70%</td><td>70%</td><td>68%</td><td>64%</td><td>58%</td><td>49%</td></tr><tr><td>AI Inferencing capacity</td><td>3</td><td>6</td><td>9</td><td>14</td><td>21</td><td>33</td><td>51</td></tr><tr><td>as a % of AI</td><td>30%</td><td>30%</td><td>30%</td><td>32%</td><td>36%</td><td>42%</td><td>51%</td></tr><tr><td>AI Total capacity</td><td>10</td><td>19</td><td>30</td><td>43</td><td>58</td><td>77</td><td>100</td></tr><tr><td>as a % of Total capacity</td><td>15%</td><td>24%</td><td>32%</td><td>39%</td><td>46%</td><td>52%</td><td>57%</td></tr><tr><td>Non-AI capacity</td><td>57</td><td>60</td><td>62</td><td>66</td><td>69</td><td>72</td><td>76</td></tr><tr><td>as a % of Total capacity</td><td>85%</td><td>76%</td><td>68%</td><td>61%</td><td>54%</td><td>48%</td><td>43%</td></tr><tr><td>Total data center capacity</td><td>67</td><td>78</td><td>92</td><td>108</td><td>127</td><td>149</td><td>175</td></tr></table>

For more see: Epoch Al and EPRI; collaborative white paper on power demand from Al (link).  
Source: EPRI White Paper, Bernstein analysis and estimates

EXHIBIT 24: Data Center Additions by purpose (2025E-2030E).  

<table><tr><td>Additions, GW</td><td>2025E</td><td>2026E</td><td>2027E</td><td>2028E</td><td>2029E</td><td>2030E</td></tr><tr><td>AI Training additions</td><td>6</td><td>8</td><td>8</td><td>8</td><td>7</td><td>5</td></tr><tr><td>as a % of Total additions</td><td>53%</td><td>56%</td><td>51%</td><td>43%</td><td>32%</td><td>18%</td></tr><tr><td>AI Inferencing additions</td><td>3</td><td>3</td><td>5</td><td>7</td><td>12</td><td>18</td></tr><tr><td>as a % of Total additions</td><td>23%</td><td>23%</td><td>30%</td><td>39%</td><td>52%</td><td>69%</td></tr><tr><td>AI Total additions</td><td>9</td><td>11</td><td>13</td><td>16</td><td>19</td><td>23</td></tr><tr><td>as a % of Total additions</td><td>76%</td><td>78%</td><td>81%</td><td>83%</td><td>85%</td><td>86%</td></tr><tr><td>Non-AI additions</td><td>3</td><td>3</td><td>3</td><td>3</td><td>3</td><td>4</td></tr><tr><td>as a % of Total additions</td><td>24%</td><td>22%</td><td>19%</td><td>17%</td><td>15%</td><td>14%</td></tr><tr><td>Total additions</td><td>12</td><td>14</td><td>16</td><td>19</td><td>22</td><td>26</td></tr></table>

Source: Bernstein analysis and estimates

EXHIBIT 25: Our assumptions driving estimates for the Data Center Market.  

<table><tr><td colspan="3">Data Center Market Outlook</td></tr><tr><td>Assumption</td><td>Value</td><td>Notes/Comments</td></tr><tr><td>CAGRs</td><td></td><td></td></tr><tr><td>Total data center capacity 25-30 CAGR:</td><td>17.5%</td><td>Midpoint of 15-20% cited across various sources</td></tr><tr><td>Non-AI capacity 25-30 CAGR:</td><td>5.0%</td><td>Steady-state growth in Non-AI capacity to 2030</td></tr><tr><td>AI capacity 25-30 CAGR:</td><td>39.5%</td><td>Implies AI workloads represent ~90% of data center capacity growth</td></tr><tr><td>AI Inferencing capacity 25-30 CAGR:</td><td>55.0%</td><td>Expect inferencing to outpace training growth and dominate the allocation of AI workload capacity by 2030 (~60%)</td></tr><tr><td>AI Training capacity 25-30 CAGR:</td><td>30.0%</td><td>Implies considerable growth still to come from AI training, though this decelerates over the period</td></tr><tr><td>Share of GWs</td><td></td><td></td></tr><tr><td>Total AI capacity (GWs, 2024):</td><td>10.0</td><td rowspan="2">EPRI: AI workloads made up 15% of electricity consumed by data centers globally in 2024</td></tr><tr><td>2024 AI capacity % of total data center capacity:</td><td>15.0%</td></tr><tr><td>AI Inferencing 2024/2025 share of total AI capacity:</td><td>30.0%</td><td>Assumes inferencing is allocated a significant minority of the share of AI capacity, which becomes a significant majority by 2030</td></tr><tr><td colspan="3">Caveats include that AI capacity is fungible; old Training capacity could be used for Inferencing which for simplicity we do not model here.</td></tr><tr><td>Electricals addressable market</td><td></td><td></td></tr><tr><td>AI (Inferencing &amp; Training), $B/GW</td><td>5.5</td><td>Bernstein Global Technology analysis and estimates</td></tr><tr><td>Non-AI, $B/GW</td><td>4.0</td><td>Comments from industry &amp; conversations with mgmt that power management was 40% of Capex which historically was ~$10B/GW</td></tr></table>

Source: EPRI, Epoch Al, Bernstein analysis and estimates

EXHIBIT 26: A snapshot of expectations for data center capacity growth by purpose driving our forecasts.  
![](images/4c8a7376b1f46735118cf45a56e51f1efd56a5f1d793d75b2dbba18706058847.jpg)  
Source: EPRI White Paper, Bernstein analysis and estimates

![](images/4ad560dcb2301701e63eaec09059cad425ec50b4dc1fb3ae2a6edc018375e056.jpg)  
Both AI and non-Al workloads will be key drivers of global data center capacity demand growth through 2030.  
Estimated global data center capacity demand, 'continued momentum' scenario, gigawatts  
Note: Figures may not sum to totals, because of rounding.  
Source: Gartner reports; IDC reports; Nvidia capital markets reports; McKinsey Data Center Demand Model

EXHIBIT 27: McKinsey model 2025-2030 GW additions globally of 124 GW, of which 112 GW or over  $90\%$  is AI.  
EXHIBIT 28: Bain are more muted, forecasting 2024-2030 GW additions of 96 GW of which 70 GW or  $72\%$  are AI.  
![](images/5fc93557bf9fd4ea4a4f688b4f9bc59f506398c05a9cedc320871570a4030ab8.jpg)  
Source: Bain Data Center Model 2025

Source: McKinsey Data Center Demand Model

EXHIBIT 29: Current AI GW additions are driven by training, though we expect this to reverse by 2030.  
![](images/12418b8108ae1a3f6157d2270edb323b42f5c1beee6dc9a380c436a90257a2ad.jpg)  
Source: EPRI White Paper, Bernstein analysis and estimates

# EXHIBIT 30: A summary of our assumptions on the phasing of NVIDIA platforms underpinning expectations for peak AI training rack density.

Discussing with the Bernstein US Semiconductors team we mdoel Rubin, Rubin Ultra, and Feynman are released annually on from 2026 and each take a year to reach volumes.

<table><tr><td>Rack Density</td><td>kW/rack</td><td>2024</td><td>2025</td><td>2026</td><td>2027</td><td>2028</td><td>2029</td><td>2030</td></tr><tr><td colspan="9">AI Training</td></tr><tr><td>Others*</td><td>50</td><td>100%</td><td>20%</td><td>10%</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td></tr><tr><td>Blackwell</td><td>120</td><td>0%</td><td>50%</td><td>20%</td><td>5%</td><td>0%</td><td>0%</td><td>0%</td></tr><tr><td>Blackwell Ultra</td><td>180</td><td>0%</td><td>30%</td><td>60%</td><td>15%</td><td>0%</td><td>0%</td><td>0%</td></tr><tr><td>Rubin</td><td>200</td><td>0%</td><td>0%</td><td>10%</td><td>70%</td><td>20%</td><td>0%</td><td>0%</td></tr><tr><td>Rubin Ultra</td><td>600</td><td>0%</td><td>0%</td><td>0%</td><td>10%</td><td>70%</td><td>30%</td><td>10%</td></tr><tr><td>Feynman</td><td>1000</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td><td>10%</td><td>70%</td><td>90%</td></tr><tr><td colspan="2">AI Training kW/rack</td><td>50</td><td>124</td><td>157</td><td>233</td><td>560</td><td>880</td><td>960</td></tr></table>

Source: Eaton reports, NVIDIA, Bernstein US Semiconductors team, Bernstein analysis and estimates.

EXHIBIT 31: We anticipate considerable steps up in the blended average rack density due to the ramp to volume for Rubin Ultra in 2028 and Feynman in 2029.  
![](images/851db863b63d72608207462eb05c44f5e0d76d5973d3839c162d3e131e984aa3.jpg)  
Source: NVIDIA company reports, Bernstein analysis and estimates

EXHIBIT 32: Summary of modelling and assumptions underlying phasing of 800 VDC capacity and additions.  

<table><tr><td colspan="2">800 VDC GWs</td><td>2025</td><td>2026</td><td>2027</td><td>2028</td><td>2029</td><td>2030</td><td>Total</td></tr><tr><td colspan="2">ADDITIONS</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Training 800 VDC additions</td><td>GW</td><td>0</td><td>0</td><td>1</td><td>7</td><td>7</td><td>8</td><td>19</td></tr><tr><td>800 VDC % of Training additions</td><td></td><td>0%</td><td>0%</td><td>10%</td><td>80%</td><td>100%</td><td>100%</td><td>46%</td></tr><tr><td>Inferencing 800 VDC additions</td><td>GW</td><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td><td>7</td><td>8</td></tr><tr><td>800 VDC % of Inference additions</td><td></td><td>0%</td><td>0%</td><td>0%</td><td>0%</td><td>5%</td><td>40%</td><td>16%</td></tr><tr><td>Training -&gt; Inference lag</td><td>yrs</td><td>2</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Training -&gt; Inference discount</td><td>%</td><td>50%</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Total AI 800 VDC additions</td><td>GW</td><td>0</td><td>0</td><td>1</td><td>7</td><td>8</td><td>12</td><td>27</td></tr><tr><td>as a % of AI additions</td><td></td><td>0%</td><td>0%</td><td>6%</td><td>42%</td><td>42%</td><td>52%</td><td>30%</td></tr><tr><td>as a % of Total additions</td><td></td><td>0%</td><td>0%</td><td>5%</td><td>35%</td><td>35%</td><td>45%</td><td>25%</td></tr><tr><td colspan="2">CAPACITY</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Training 800 VDC capacity</td><td>GW</td><td>0</td><td>0</td><td>1</td><td>7</td><td>15</td><td>19</td><td></td></tr><tr><td>Inferencing 800 VDC capacity</td><td>GW</td><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td><td>8</td><td></td></tr><tr><td>800 VDC capacity</td><td>GW</td><td>0</td><td>0</td><td>1</td><td>7</td><td>15</td><td>27</td><td></td></tr><tr><td>800 VDC % of AI capacity</td><td></td><td>0%</td><td>0%</td><td>2%</td><td>13%</td><td>20%</td><td>27%</td><td></td></tr><tr><td>800 VDC % of Total capacity</td><td></td><td>0%</td><td>0%</td><td>1%</td><td>6%</td><td>10%</td><td>15%</td><td></td></tr></table>

Source: Bernstein analysis and estimates

EXHIBIT 33: We expect 800 VDC distribution to dominate training GW additions from 2028, as Rubin Ultra reaches volumes and Feynman begins ramping.  
![](images/a79cd50d499bef0681d6bf5e1a0b46f6f344340806f4507d208a0ee277d9054d.jpg)  
Source: Bernstein analysis and estimates

EXHIBIT 34: We expect 800 VDC to represent  $\sim 20\%$  of total data center capacity by 2030.  
![](images/d4e5cb82f61753409a2424941e1c04983c7640884e07e372aae31e8c708e0108.jpg)  
Source: Bernstein analysis and estimates

# HOW DOES THE ELECTRICAL CONTENT/GW CHANGE WHEN GOING FROM STATUS QUO TO 800 VDC?

Displaced electrical equipment. The 800 VDC architecture is expected to replace several families of electrical equipment responsible for stepping-up and stepping-down voltages, converting from AC ↔ DC, and backup power supply. An important step in understanding the revenue displaced by the move to 800 VDC distribution is picking out the equipment most at risk of substitution.

Looking ahead to the final form of 800 VDC distribution, the stepping-down of grid AC to 800 VDC is done by the Solid-State Transformer, which also handles the conversion from AC to DC and contains backup power functionality with an embedded Battery Backup-Unit (BBU). The distribution is done entirely using direct current and at  $800\mathrm{V}$  all the way to the board level where it is finally stepped down directly to 12V. This replaces UPS, Basic PDUs, and low-voltage switchgear, alongside PSUs within the IT rack.

In Exhibit 35, Bloom outlines assumptions on the percentage impact on the equipment replaced by 800 VDC, which are likely overly bearish given their positioning as fuel cell suppliers. Bloom expect diesel generation and UPS to be most affected, followed by transformers. We treat this case as the upper bound on the displacement of electrical equipment, featuring as our bear case.

![](images/5b17b4c21de36f1d245e71dd023603bfce7834aaf30cbb19b2779e1380b10160.jpg)  
EXHIBIT 35: Bloom Energy identifies several electrical equipment families which they expect the all-DC design to replace/remove.

![](images/9054f971e0b318bf0c36019c75eac6d34ea130a1fe4f2de1acf3d452f5b9f438.jpg)  
Source: Bloom Energy, OCP Global Summit 2025 presentation

We outline three cases in a bull/bear analysis to set out our assumptions on the equipment displaced due to the 800 VDC architecture. We use NVIDIA's data center architecture expectations as an indication of which equipment could get replaced and when (Exhibit 18).

Bear case, disruption to legacy equipment is high, underpinned by a rapid transition to a "DC-native" data center, and the Electricals don't win much share of the new components (SSTs, BBUs) as in this scenario data center operators & hyperscalers prefer the "best-in-breed" products designed by semi names.

The mature DC-native data center would imply new training data centers in 2030 would look quite similar to Exhibit 35. This is contingent on the rapid adoption and standardisation of 800 VDC components and the widespread diffusion of currently nascent technology such as Solid-State Transformers (SSTs). This is not entirely unrealistic given that many of the certifications for 800 VDC enabled equipment exist already in the EV market for example, and that the SST roadmap offered by several key players, if credible, would suggest first deployments as early as 2027.

Base case, moderating disruption to legacy equipment from the estimates suggested by Bloom. Of the subsequent new markets created by the transition we assume the Electricals can address  $50\%$ , with a strong increase in DCIM software & sensors within automation.

Bull case, the disruptions are assumed the same as the Base case, though we assume the hyperscalers prefer to work with established power distribution players into data centers, i.e. the Electricals. This results in  $85\%$  of the new markets by revenue

addressable by the Electricals, and we also assume the most intense move to more automation.

Our base and bull cases imply that the Hybrid AC/DC distribution in Exhibit 18 becomes the norm by 2030, and there is some optionality for an all-DC design in the state-of-the-art, highest power-density data centers, but these would not be mature by 2030. The main impact of this is that the replacement of the facility-level transformers and MV switchgear we expected by 2030 may be delayed to 2035. In this scenario, we still assume UPS are replaced by Battery Backup Units (BBU) and Battery Energy Storage Systems (BESS). This case aligns more with our recent conversations with management and IR at ABB, Legrand, and Schneider, as they commented that SSTs are most likely  $5+$  years away.

EXHIBIT 36: We anchor i) our scenarios to a 2030 new-build data center and ii) our most aggressive 800 VDC disruption case on the estimates provided by Bloom, with the base and bull cases moderating the share of the affected equipment removed by 800 VDC distribution.

We phase this removal over the years 2027 to 2030 according to which phase of data center architecture the associated changes happen.

<table><tr><td></td><td colspan="2">Bear: High Disruption</td><td colspan="2">Base: Mod. Disruption</td><td colspan="2">Bull: Strong offsets</td></tr><tr><td>AI Value Chain</td><td>$B/GW</td><td>2030</td><td>2030</td><td>2030</td><td>2030</td><td>2030</td></tr><tr><td>Datacenter Capex Total</td><td>35.8</td><td>% removed</td><td>$B/GW</td><td>% removed</td><td>$B/GW</td><td>% removed</td></tr><tr><td>Power Distribution</td><td>2.31</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>3P transformer-based PDU</td><td>0.11</td><td>-50%</td><td>-0.06</td><td>-40%</td><td>-0.05</td><td>-40%</td></tr><tr><td>Busway</td><td>0.30</td><td>93%</td><td>0.28</td><td>74%</td><td>0.22</td><td>74%</td></tr><tr><td>Remote power panel (RPP)</td><td>0.02</td><td>-50%</td><td>-0.01</td><td>-40%</td><td>-0.01</td><td>-40%</td></tr><tr><td>Power Distribution Nodes</td><td>0.10</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Static transfer switch</td><td>0.04</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Cabling</td><td>0.55</td><td>-50%</td><td>-0.28</td><td>-40%</td><td>-0.22</td><td>-40%</td></tr><tr><td>LV/MV Switchgear</td><td>0.65</td><td>-65%</td><td>-0.42</td><td>-25%</td><td>-0.16</td><td>-25%</td></tr><tr><td>Transformer</td><td>0.54</td><td>-90%</td><td>-0.49</td><td>-80%</td><td>-0.44</td><td>-80%</td></tr><tr><td>Solid-State Transformer</td><td>100%</td><td>SST:LFT cost ($)</td><td>0.14</td><td></td><td>0.30</td><td>0.51</td></tr><tr><td>Electricals&#x27; share</td><td></td><td></td><td>15%</td><td></td><td>50%</td><td>85%</td></tr><tr><td>Backup Power</td><td>1.61</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Battery backup unit (BBU)</td><td>0.08</td><td>62%</td><td>0.05</td><td>205%</td><td>0.17</td><td>349%</td></tr><tr><td>Electricals&#x27; share</td><td></td><td></td><td>15%</td><td></td><td>50%</td><td>85%</td></tr><tr><td>UPS 3p</td><td>0.44</td><td>0%</td><td>0.00</td><td>0%</td><td>0.00</td><td>0%</td></tr><tr><td>UPS 1p (IT load)</td><td>0.96</td><td>-100%</td><td>-0.96</td><td>-90%</td><td>-0.86</td><td>-90%</td></tr><tr><td>UPS (IT load)</td><td>1.40</td><td>-68%</td><td>-0.96</td><td>-62%</td><td>-0.86</td><td>-62%</td></tr><tr><td>UPS 1p (Thermal load)</td><td>1x</td><td>0.13</td><td>74%</td><td>0.10</td><td>62%</td><td>94%</td></tr><tr><td>UPS Hardware</td><td>1.53</td><td>-61%</td><td>-0.86</td><td>-56%</td><td>-0.78</td><td>-53%</td></tr><tr><td>Thermal Management</td><td>1.25</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Air cooling</td><td>0.65</td><td>-62%</td><td>-0.40</td><td>-52%</td><td>-0.34</td><td>-52%</td></tr><tr><td>Liquid cooling</td><td>0.26</td><td>74%</td><td>0.19</td><td>62%</td><td>0.16</td><td>94%</td></tr><tr><td>of which CDUs</td><td>50%</td><td>0.13</td><td></td><td></td><td></td><td></td></tr><tr><td>Supporting infrastructure</td><td>0.34</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Automation</td><td>0.33</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>DCIM software &amp; sensors</td><td>0.33</td><td>50%</td><td>0.16</td><td>150%</td><td>0.49</td><td>300%</td></tr><tr><td>Electricals</td><td>5.50</td><td>Gross</td><td>-2.61</td><td>Gross</td><td>-2.07</td><td>Gross</td></tr><tr><td>as a % of datacenter capex</td><td>15%</td><td>% of TAM</td><td>-47%</td><td>% of TAM</td><td>-38%</td><td>% of TAM</td></tr><tr><td></td><td></td><td>Offset</td><td>0.92</td><td>Offset</td><td>1.42</td><td>Offset</td></tr><tr><td></td><td></td><td>% of TAM</td><td>17%</td><td>% of TAM</td><td>26%</td><td>% of TAM</td></tr><tr><td></td><td></td><td>Net</td><td>-1.70</td><td>Net</td><td>-0.65</td><td>Net</td></tr><tr><td></td><td></td><td>% of TAM</td><td>-31%</td><td>% of TAM</td><td>-12%</td><td>% of TAM</td></tr></table>

For more info, see Bernstein Global Technology - Al Value Chain: How much does a GW of data center capacity actually cost, and what goes into it?

Source: Bloom Energy, Omdia, Bernstein Global Technology and Bernstein Global Capital Goods analysis and estimates.

EXHIBIT 37: The largest headwinds by 2030 are UPS for IT loads, Transformers, and Air cooling while the strongest offsets are DCIM software & sensors, Solid-State Transformers, and Busway.  
Headwinds & offsets to TAM, $B/GW, by 2030, base case  
![](images/202c00020f47f4a0addb34210c6aac62408c1264b5de9a477fd64a7fcbee992c.jpg)  
Source: Bernstein analysis and estimates.

EXHIBIT 38: Announced addressable market figures (\$B/GW) by OEM shows a general trend of sizable increases from traditional to AI data centers.  
![](images/a9a6603ffd13a6f40421471a59fd231cbc3a88b464c723b3d25bfc1d5c1befa2.jpg)  
Source: Company reports, Bernstein analysis

# HOW CAN THE ELECTRICALS OFFSET THE 800 VDC DISRUPTION?

# 1: NEW 800 VDC EQUIPMENT

# Sidecars & DC distribution

A key stepping stone to deliver 800 VDC to the IT rack is the commercial availability of the sidecar / power rack and DC distribution, announced in Oct '25 en masse by the Electrical Equipment OEMs (see Schneider, Eaton, Vertiv) around the recent OCP Global Summit (13- 16 Oct '25). A sidecar receives facility 400 VAC and steps it up to 800 VDC to power (an / several) IT rack(s) (Exhibit 6). This sidecar also consolidates all power conversion, power distribution, and overcurrent protection into a "disaggregated power rack", moving AC/DC rectifiers, HVDC busbars, and energy storage out of the IT/compute rack to free space for computing and networking. We discuss this in more detail below, but ultimately this puts AC PDUs & AC distribution in the penalty box, since voltage from the sidecar onwards will be solely DC (Exhibit 6).

We do not model the sidecar explicitly to prevent double counting, as it is effectively a consolidation of equipment we already model such as BBUs, busway/busbars. Additionally, implicit in the  $-50\%$  reduction in PDUs is the gross reduction in AC PDUs, a

subsequent simplification in power distribution, and the net (partial) offset from DC PDUs which are still relevant.

EXHIBIT 39: Under the Mount Diablo architecture, the traditional IT + Power rack splits into a dedicated disaggregate power rack and an optimised server rack for space & performance.  
![](images/dd4fb5964e60676e9cbf72f103962f2ca107db02002698ac1198119a95da6c4e.jpg)  
Mt Diablo - Disaggregated Power Fueling the Next Wave of AI Platforms  
Source: Azure Infrastructure blog

EXHIBIT 40: The NVIDIA sidecar similarly removes power conversion and distribution from the IT rack.  
EXHIBIT 41: NVIDIA maps the changes in components as the data center phases to "DC-native" with DC busway, tapboxes, and high-amperage busbars key new components.  
![](images/7c911304033957f95219a3df229c7bde7235e0f76914a41518404ea2c192e3c2.jpg)  
Source: NVIDIA whitepaper

# Transition to Datacenter

Phase 1 - High Power Cable Rack bringup, fewer dependencies

New Components:

1500A Busbar

1500A Connector

1500A Cable

Phase 2- Mini DC Busway DC distribution bringup  
Minimum configuration I power rack and I  
compute rack  
New Components:  
DC Busway  
Tapbox  
Contactors/protection

Phase #3 - Real DC Distribution  
DC datacenter implementation  
1.2.3.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.1.  
海  
Phase #2 scaled out  
Variable ratio of compute to power or  
energy storage racks  
$\therefore \overrightarrow{PB} \cdot  \overrightarrow{CA} = 0$

Datacenter

Source

9  
DC   
Rectifier  
Racks etc.

![](images/1754f22047511bff6a02e856fb0a0ec3e20bcb4658649681ef0afd32d157773c.jpg)

![](images/c4f7ae73d2173c92c31c253e825e6c6b9427cfa74ccb7318c617e6ad736c0eaa.jpg)

![](images/8a1f440aa99532a1a2382dced06146b4e20d13db0c29ba8345c78cfee4b6d082.jpg)

![](images/5cbb66103d8fdc007467a398fe580c00e9d28d4dee8bddb13f037bf95a0511d1.jpg)

Compute Rack

Power Rack

Compute Rack

Source: NVIDIA OCP Global Summit presentation

EXHIBIT 42: ABB provide a cross section of a tap-off unit, with a clear role for protection and power monitoring to drive automation.  
![](images/32682a14fedae0558599d592a004f91291e3462db4d3e132f5b9e5fbd6546183.jpg)  
Source:ABB reports

EXHIBIT 43: Advanced Energy and Rittal forecast potential HVDC busway and busbars to be commercially ready by 2027/2028, ready for the ramp of Rubin Ultra (and Feynman).  
Current Hyperscale HVDC Power Trend  
![](images/253dd9976196895ab68b8d77b821947f5c869ee5377cb9f43b623a875a4ce79d.jpg)  
Source: Advanced Energy and Rittal OCP Global Summit presentation

# Battery Energy Storage Systems (BESS) & Battery Backup Units (BBU)

Isolating the backup power function of UPS, we make assumptions around the penetration rate for BBU, UPS and BESS backup power, and the backup hours demanded for each. This allows us to model a status quo situation where UPS and BBU keep their relative shares, and BESS penetration scales up uniformly to support the intermittency introduced by a higher renewables share of generation.

In our base case, we assume UPS for IT load backup phases out and all the shortfall in short term battery backup demand is made up by the BBU. This drives the increased penetration rate of BBU which we use to scale the  $\$ 10$ /GW addressable for BBU's currently at  $<$ 0.1B/GW to  $\$ 0.5$ /B/GW by 2030. Of this growth, we assume in our base case only  $50\%$  is addressable by the Electricals, with the residual piece falling to battery and semiconductor OEMs. One caveat would be that it's possible our model simplifies some of the UPS backup power demand falling to BESS, which we don't model here and where there is likely even more incremental upside given pre-existing BESS solutions offered by Schneider, ABB etc. We see potential for traditional Electrical OEMs to sell BESS solutions into the data center and only procuring the battery from suppliers, as the energy management functionality of a BESS would also benefit from native integration with DCIM software and other connected electrical products.

EXHIBIT 44: A summary of power and backup configurations of data centers. NVIDIA target data center server backup to be taken up by local, distributed battery backup units.  
![](images/c8a4069c99ea3ae5036ad666b2e469c7dcbd5d4a085a9de7a429856b771f1098.jpg)  
Source: Panasonic Energy, Synergy Research, Bernstein analysis, Bernstein Global Energy Storage team, NVIDIA

EXHIBIT 45: The move from UPS to a distributed energy storage system design ...  
![](images/9446dd1c26c0c4d17fecd44fc14f665ab6f017b37fe946b085a3099133fd3c44.jpg)  
Source: NVIDIA technical blog

![](images/44ec627b64eb999b3eff8dbaa4c458180a4f16d252e7499de606822344ca29c0.jpg)  
EXHIBIT 46: ... leaves semi names e.g. ROHM in a position to gain market share & expand TAM.

ROHM's 800VDC Architecture Solutions for AI Servers

Source: ROHM whitepaper

EXHIBIT 47: We make some assumptions around baseline penetration of UPS/BBU/BESS on data center backup power penetration. We slot in our estimates for UPS penetration and allocate the shortfall in short-duration backup power to BBUs.  

<table><tr><td colspan="2">Data Center BESS demand</td><td>2024</td><td>2025</td><td>2026</td><td>2027</td><td>2028</td><td>2029</td><td>2030</td></tr><tr><td>Data center power consumption</td><td>TWh</td><td>584</td><td>687</td><td>807</td><td>948</td><td>1114</td><td>1309</td><td>1538</td></tr><tr><td>Data center power capacity</td><td>GW</td><td>67</td><td>78</td><td>92</td><td>108</td><td>127</td><td>149</td><td>175</td></tr><tr><td>Data center power additions</td><td>GW</td><td>10</td><td>12</td><td>14</td><td>16</td><td>19</td><td>22</td><td>26</td></tr><tr><td>Reference (Panasonic Energy)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Demand</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>UPS 1p (IT load)</td><td>GWh</td><td>10.0</td><td></td><td></td><td></td><td></td><td></td><td>20.0</td></tr><tr><td>BBU</td><td>GWh</td><td>1.5</td><td></td><td></td><td></td><td></td><td></td><td>2.4</td></tr><tr><td>Short-duration</td><td>GWh</td><td>11.5</td><td></td><td></td><td></td><td></td><td></td><td>22.4</td></tr><tr><td>BESS</td><td>GWh</td><td>10.0</td><td></td><td></td><td></td><td></td><td></td><td>247.0</td></tr><tr><td>Backup hours</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>UPS (IT load)</td><td>Hrs</td><td>1.0</td><td>1.0</td><td>1.0</td><td>1.0</td><td>1.0</td><td>1.0</td><td>1.0</td></tr><tr><td>BBU</td><td>Hrs</td><td>1.0</td><td>1.0</td><td>1.0</td><td>1.0</td><td>1.0</td><td>1.0</td><td>1.0</td></tr><tr><td>BESS</td><td>Hrs</td><td>10.0</td><td>10.0</td><td>10.0</td><td>10.0</td><td>10.0</td><td>10.0</td><td>10.0</td></tr><tr><td>Status Quo</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Penetration</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>UPS (IT load)</td><td>%</td><td>100%</td><td>100%</td><td>100%</td><td>100%</td><td>100%</td><td>100%</td><td>100%</td></tr><tr><td>BBU</td><td>%</td><td>15%</td><td>15%</td><td>15%</td><td>15%</td><td>15%</td><td>15%</td><td>15%</td></tr><tr><td>BESS</td><td>%</td><td>10%</td><td>25%</td><td>40%</td><td>55%</td><td>70%</td><td>85%</td><td>100%</td></tr><tr><td>Demand</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>UPS (IT load)</td><td>GWh</td><td>10.0</td><td>11.7</td><td>13.7</td><td>16.1</td><td>18.9</td><td>22.2</td><td>26.1</td></tr><tr><td>BBU</td><td>GWh</td><td>1.5</td><td>1.8</td><td>2.1</td><td>2.4</td><td>2.8</td><td>3.3</td><td>3.8</td></tr><tr><td>Short-duration</td><td>GWh</td><td>11.5</td><td>13.4</td><td>15.8</td><td>18.5</td><td>21.8</td><td>25.6</td><td>30.0</td></tr><tr><td>BESS</td><td>GWh</td><td>10.0</td><td>29.2</td><td>54.8</td><td>88.6</td><td>132.5</td><td>189.0</td><td>261.3</td></tr><tr><td colspan="2">800 VDC和海外投行研报数据加权</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Penetration</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>UPS (IT load)</td><td>%</td><td>100%</td><td>100%</td><td>100%</td><td>100%</td><td>78%</td><td>51%</td><td>38%</td></tr><tr><td>BBU</td><td>%</td><td>15%</td><td>15%</td><td>15%</td><td>15%</td><td>37%</td><td>64%</td><td>77%</td></tr><tr><td>BESS</td><td>%</td><td>10%</td><td>25%</td><td>40%</td><td>55%</td><td>70%</td><td>85%</td><td>100%</td></tr><tr><td>Demand</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>UPS (IT load)</td><td>GWh</td><td>10.0</td><td>11.7</td><td>13.7</td><td>16.1</td><td>14.9</td><td>11.3</td><td>10.1</td></tr><tr><td>BBU</td><td>GWh</td><td>1.5</td><td>1.8</td><td>2.1</td><td>2.4</td><td>6.9</td><td>14.3</td><td>20.0</td></tr><tr><td>Short-duration</td><td>GWh</td><td>11.5</td><td>13.4</td><td>15.8</td><td>18.5</td><td>21.8</td><td>25.6</td><td>30.0</td></tr><tr><td>BESS</td><td>GWh</td><td>10.0</td><td>29.2</td><td>54.8</td><td>88.6</td><td>132.5</td><td>189.0</td><td>261.3</td></tr><tr><td>Cost</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>UPS (IT load)</td><td>$B/GW</td><td>1.40</td><td>1.40</td><td>1.40</td><td>1.40</td><td>1.10</td><td>0.71</td><td>0.54</td></tr><tr><td>Battery backup unit (BBU)</td><td>$B/GW</td><td>0.08</td><td>0.08</td><td>0.08</td><td>0.08</td><td>0.20</td><td>0.35</td><td>0.42</td></tr></table>

Source: Panasonic Energy, Bernstein analysis and estimates, Bernstein Global Energy Storage team

# Solid-State Transformers (SST) & Solid-State Circuit Breakers (SSCB)

The final step to a “DC-native” data center replaces Switchgear and conventional Transformers with a Solid-State Transformer (SST), applying power electronics to both step-down the voltage from grid AC (35 kVAC) to facility 800 VDC, and handling the rapid switching between power sources. Each of these stages is a potential battleground for the Electricals to gain/lose share among themselves and to “outsiders” to the space like Delta, Heron Power (SST) and Bloom Energy (Fuel Cells).

In our base (and bear) cases, we assume Solid-State Transformers are only as expensive as conventional transformers. This may be underestimating the potential increase in TAM and cost owing to a higher semiconductor content in

SSTs, which we factor in our bull case, assume SSTs are  $50\%$  more expensive than their legacy counterparts.

# EXHIBIT 48: Infineon expects the Solid-State Transformer will replace some/all of small power transformers expecting a market size of  $>1bn$  by 2030.

Solid-State-Transformers: new application for semiconductors with significant additional market potential

![](images/dbdf4231383aff95c03d2887cdadb8fca2be5b6d8610edee0b492fcd2ec9e06d.jpg)

![](images/57ac40ff867f1b83168d974e58e1e609952907e7ab16c745ecd58477847f6488.jpg)  
Conventional Transformer

![](images/2d23d29d7fc95b6471b52d5b1c1b65ea31c6477f47ebe5c233a7e904142545ab.jpg)  
Conventional transformer market >USD 15bn

![](images/5a1913ee3e02820159fb1fb2de1e5315f47ea19df60d07ed4f798867296e2c6f.jpg)  
Infineon expects that SST will replace a portion of the market, specifically small power transformer with an expected market of >USD 1bn in 2030

![](images/5956fd530311f5eec3763963648a7d589195939a0447b5d7280589ab287154f1.jpg)

![](images/31f5c480e6c8861426b560ed150e67250ab1963734c5477392193aec407c8b4d.jpg)  
Solid-State-Transformer (SST)

![](images/b64af7ddae0638f1c8a27e9edb8f4f65402034f289b1f494b75cb86e28a9d134.jpg)  
Early involvement with leading electronics companies and hyperscales on architecture & design in Europe, Americas and Asia, e.g:  
Copyright © Infinexon Technologies AG 2025. All rights reserved.

solaredge

![](images/0aa524cc3db9272cd80bb6d2d4c5ccc12de59097f2cb18554045140deb2473bb.jpg)

# EXHIBIT 49: The Heron Link w/ SuperBBU integrates the Heron SST and a BBU to step up (or down) grid AC to 800 VDC and protect against bursts of power draw driven by AI.

![](images/0b5bf3c7f2071baf2090aa8ae900d0a0cfc2e2e57109d9f0bb49228e1d29396b.jpg)  
On Prem Power System with Heron

![](images/4034a56aac27e8578130768ec68b68a06aa35d259048f77ba2ce1798296d94f5.jpg)  
© 2025. Heron Power Electronics Company.

Powering AI – from the panel to the token

Source: Infineon presentation

Heron Link: Unlocking Efficient Power Conversion for Gigascale AI | Heron Power

Source: Heron Power whitepaper

# EXHIBIT 50: Eaton in Aug '25 acquired Resilient Power Systems to enter the solid-state transformer space, which is intuitive given their overindexation to conventional transformer businesses.

Eaton completes acquisition of Resilient Power Systems Inc., strengthening power distribution offerings

- Transaction accelerates commercialization of solid-state transformer technology for future global applications in data centers and energy storage  
Reflects Eaton's commitment to delivering innovative solutions to the world's energy needs

DUBLIN - Intelligent power management company Eaton (NYSE:ETN) today announced it has completed the acquisition of Resilient Power Systems Inc., a leading developer and manufacturer of innovative energy solutions, including solid-state transformer-based technology.

"Resilient's innovative technology, offering high density electrical power in a smaller footprint than comparable solutions, will support our customers' need to lower costs, improve power reliability and increase efficiency," said Heath Monesmith, president and chief operating officer, Electrical Sector. "As we accelerate our strategy by investing for growth in new, innovative solutions, we welcome the Resilient team to Eaton and are excited for the opportunity to scale this next-generation medium voltage solid-state transformer technology for growing global markets like data center and energy storage."

# EXHIBIT 51: Infineon expects solid-state circuit breakers to take share from the circuit breaker market, representing an $800m market by 2030.

Solid-State Circuit Breakers: increased safety, energy efficiency and reliability in power distribution

![](images/ddc787a44fc85415a00efea05471289b2974562509195b8d1555a80a02632750.jpg)

![](images/cc5fc22fcd4078fd1e4316bbb124f58ca08f1d60ca1e27c3c51a03e35cbddb4e.jpg)  
Analog circuit breaker  
Traditional electromechanical analogies are not suitable for the current environment against overloads and short circuits.  
Industrial electromechanical circuit breakers

![](images/f93f5737cdf31fbe6cf1d6ec0a7a692fe4bde58f7001cd3219d8c8264f73c91b.jpg)  
Enables smart energy management - Ultra-fast overload and short time interruption. Integrated monitoring Remote control

![](images/9414f7b0b87d884e8462b97c400049ef9b0eab9e79706f38f9f5b9a5d728923c.jpg)  
Digital solid-state circuit breaker

![](images/c8eb03ad8aa2e66a0cbbf7a1a22306e5aaf0cd07e70e283833d305a26c13954d.jpg)

![](images/f81b1bfddf2224538dd4ff0ff27232513b7476860c4a7a13ee28189d96ed503d.jpg)  
Copyright © Infineon Technologies AG 2025. All rights reserved

![](images/dc5ff2e4b2b6cf915791a60406b617d5d7f31aa17c9c1c7dd8543fe0740e8e63.jpg)  
SIEMENS

![](images/e89febdb3aad92ed6cc3bc1cd3dcbce0fddf7517e332af3340206df6200a5cae.jpg)

Powering Al - from the panel to the token

Source: Infineon presentation

Source: Company reports

# EXHIBIT 52: ABB invests in DG Matrix in Mar '25 to enter the solid-state transformer space.

# ABB invests in DG Matrix to advance AI data center power optimization

Group press release | Zurich, Switzerland | 2025-03-11

Collaboration with DG Matrix will develop solid-state transformer solutions  
- Platform can replace 10-20 electrical devices with a single, energy-efficient system  
- Technology to accelerate optimization of AI data centers, renewable microgrids and industrial electrification

ABB has acquired a minority stake in North Carolina company DG Matrix to support the commercialization of solid-state power electronics for generative AI data centers and renewable microgrids. The company's Power Router platform replaces conventional systems with an all-in-one solution that is up to five times smaller and has best-in-class energy efficiency of 98 percent. Financial details of the investment were not disclosed.

Source: Company reports

# #3: ALL-IN LIQUID COOLING OPPORTUNITY

# Liquid Cooling

Liquid cooling growth is driven by market capacity additions and the increased mix towards liquid cooling driven by higher rack densities leaving air and even hybrid cooling mechanisms unsuitable (Exhibit 53). Liquid cooling is preferred to air cooling at higher rack densities as liquids are typically much more effective at removing excess heat. We assume liquid cooling represents a  $48\%$  CAPEX reduction vs air cooling (Exhibit 54) and that coolant distribution units (CDUs) are approximately  $50\%$  of the liquid cooling TAM, with the residual being chillers etc. Net, this leads to the blended average liquid cooling TAM growing  $30\%$  by 2030 to  $\$0.4$ B/GW.

The second-order opportunity is that CDUs need AC UPS backup power and protection to prevent outages which could throttle compute performance or even in some cases lead to permanent heat damage. We assume each CDU requires a single-phase UPS. The Green Grid TCO calculator quotes CDU costs at  $30,000, while Schneider's 3-phase UPS TCO quotes costs at$ 120,000. We assume other, single-phase UPS also cost $30,000, which implies 3-phase UPS are 4x more expensive and seems reasonable given the much higher degree of complexity associated with a 3-phase UPS. Net, this implies a 1:1 ratio on single-phase UPS TAM improvements as CDUs scale (Exhibit 57). Liquid cooling drives CDU growth which in turn drives UPS growth helping to offset some of the lost TAM replaced by BBU/BESS for IT load (Exhibit 65).

![](images/f00d92fad3e5f01b27a986172a7b86b23ceb9a725ed4968ec228c6396521be99.jpg)  
EXHIBIT 53: Air cooling is likely already unsuitable for Rubin (200kW/rack) and even liquid cooling will require an overhaul to handle Rubin Ultra (600kW/rack) and Feynman (1MW/rack).

Liquid and Immersion Cooling Options for Data Centers

Source: Vertiv reports

# liquidstack

# CDU-1MW Coolant Distribution Unit

Universal direct-to-chip liquid cooling solution delivering 1,350kW

# Powerful, efficient, and equipped

Liquidstack's universal Coolant Distribution Unit (CDU-1MW) can be configured for virtually any direct-to-chip (DTC) solution, and is powerful, compact, efficient, and easy to manage. Designed for the latest AI chips and servers, it offers powerful coolant flow distribution in the smallest form factor, optimized energy efficiency through advanced water circuit design, and modern control and logic to meet resiliency and management needs. The CDU-1MW delivers 1,350kW of cooling capacity, right-sized for DLC data halls.

![](images/cd59c132b33067bef1d256f434baaf53c04e4a59c41c2f941650e0a8cb8e289b.jpg)  
EXHIBIT 54: CDU with  $48\%$  CAPEX reduction vs Air cooling.

The CDU's compact form factor and high entering water temperatures make it perfect for new retrofit data centers. The reduction of energy and water use leads to significant TCO savings.

# Intelligent design and operation

Designed specifically for direct-to-chip applications

Elevated operating water temperatures

Narrow approach temperatures  
Higher differential pressure operation

36% reduction

In energy used for cooling

48% CAPEX reduction

versus air-cooling

Coolant Distribution Unit Data Sheet - LiquidStack

Source: Liquid Stack reports

EXHIBIT 55: We model liquid cooling can 2x in revenue (\$B) by 2028.  
![](images/6df335aa4b5c7fdc11419d3c4f94b1cf6f3e05447fc850837dad874683d99d92.jpg)  
Source: Bernstein analysis and estimates

EXHIBIT 56: Liquid cooling can outgrow Al additions (GWs) by 7pp p.a., driven by the share gain vs air cooling and subsequent TAM expansion.  
![](images/397df8cf2236dacbff1ce1c436603fcbb737db75faeb7040187da3b6ea9e2415.jpg)  
Source: Bernstein analysis and estimates

# Uninterruptible Power Supply (UPS) Implications

We differentiate the UPS TAM by 3-phase UPS (UPS 3p), single-phase UPS for IT loads (UPS 1p), and single-phase UPS for Thermal loads i.e. for the CDU (UPS 1p (Thermal load)). We assume 3-phase UPS remains relevant for 800 VDC data centers with higher power density requiring careful conditioning of incoming grid power. We model the other, single-phase UPS to be replaced by BBU/BESS, though we assume this only occurs for 800 VDC Training workloads. On the other hand, as we model the liquid cooling transition to affect both 800 VDC AI Training data centers & AI Inference data centers, the associated UPS/ CDU offset leading to higher single-phase UPS for Thermal loads is applied for both Training & Inference.

EXHIBIT 57: We model liquid cooling to win back  $\sim 50\%$  of air cooling's lost TAM, and contribute to offset some of the decline in the UPS addressable market via CDU/UPS integration.

<table><tr><td colspan="2">Liquid Cooling &amp; UPS/CDU integration</td><td>2025</td><td>2026</td><td>2027</td><td>2028</td><td>2029</td><td>2030</td><td>CAGR</td><td>Assumptions</td></tr><tr><td colspan="2">Base: Mod. Disruption</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan="2">Air cooling</td><td>% removed</td><td>0%</td><td>0%</td><td>-10%</td><td>-31%</td><td>-47%</td><td>-52%</td><td>Assumes Air cooling removed in Phase 1</td><td rowspan="2"></td></tr><tr><td>$B/GW</td><td>0.65</td><td>0.65</td><td>0.65</td><td>0.58</td><td>0.45</td><td>0.35</td><td>0.31</td></tr><tr><td>Liquid cooling</td><td>$B/GW</td><td>0.26</td><td>0.26</td><td>0.26</td><td>0.29</td><td>0.36</td><td>0.41</td><td>0.42</td><td>10% Liquid Cooling CAPEX cost vs Air Cooling</td></tr><tr><td rowspan="3">Coolant Distribution Units</td><td rowspan="3">$B/GW</td><td rowspan="3">0.13</td><td rowspan="3">0.13</td><td rowspan="3">0.13</td><td rowspan="3">0.15</td><td rowspan="3">0.18</td><td rowspan="3">0.20</td><td rowspan="3">0.21</td><td>10% CDU share of Liquid Cooling</td></tr><tr><td>UPS 1p avg. cost per unit</td></tr><tr><td>CDU avg. cost per unit</td></tr><tr><td>UPS Hardware</td><td>$B/GW</td><td>1.53</td><td>1.53</td><td>1.53</td><td>1.54</td><td>1.28</td><td>0.91</td><td>0.75</td><td>-13%</td></tr><tr><td>UPS 1p (Thermal load)</td><td>$B/GW</td><td>0.13</td><td>0.13</td><td>0.13</td><td>0.15</td><td>0.18</td><td>0.20</td><td>0.21</td><td rowspan="3">10% UPS required per CDU</td></tr><tr><td colspan="2">as a % of total UPS Hardware</td><td>9%</td><td>9%</td><td>9%</td><td>9%</td><td>14%</td><td>22%</td><td>28%</td></tr><tr><td>UPS 1p (IT load)</td><td>% removed</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td><td>-32%</td><td>-72%</td><td>-90%</td></tr><tr><td>UPS 1p (IT load)</td><td>$B/GW</td><td>0.96</td><td>0.96</td><td>0.96</td><td>0.96</td><td>0.65</td><td>0.27</td><td>0.10</td><td rowspan="3">-37%</td></tr><tr><td colspan="2">as a % of total UPS Hardware</td><td>63%</td><td>63%</td><td>63%</td><td>62%</td><td>51%</td><td>29%</td><td>13%</td></tr><tr><td>UPS 3p</td><td>% removed</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td></tr><tr><td>UPS 3p</td><td>$B/GW</td><td>0.44</td><td>0.44</td><td>0.44</td><td>0.44</td><td>0.44</td><td>0.44</td><td>0.44</td><td rowspan="7">0%</td></tr><tr><td colspan="2">as a % of total UPS Hardware</td><td>29%</td><td>29%</td><td>29%</td><td>29%</td><td>35%</td><td>48%</td><td>59%</td></tr><tr><td>AI Training additions</td><td>GWs</td><td>6.2</td><td>7.6</td><td>8.2</td><td>8.2</td><td>7.2</td><td>4.6</td><td rowspan="2">-6%</td></tr><tr><td colspan="2">800 VDC % of Training additions</td><td>0%</td><td>0%</td><td>10%</td><td>80%</td><td>100%</td><td>100%</td></tr><tr><td>AI Inferencing additions</td><td>GWs</td><td>2.7</td><td>3.1</td><td>4.8</td><td>7.5</td><td>11.6</td><td>17.9</td><td rowspan="2">47%</td></tr><tr><td colspan="2">800 VDC % of Inference additions</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td><td>5%</td><td>40%</td></tr><tr><td>AI Total additions</td><td>GWs</td><td>8.8</td><td>10.7</td><td>13.0</td><td>15.6</td><td>18.8</td><td>22.5</td><td>21%</td></tr><tr><td colspan="2">UPS AI Revenue</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td rowspan="4"></td></tr><tr><td>UPS 1p (IT load)</td><td>$B</td><td>8.44</td><td>10.25</td><td>12.40</td><td>12.98</td><td>12.59</td><td>11.40</td><td>6%</td></tr><tr><td>UPS 3p</td><td>$B</td><td>3.91</td><td>4.75</td><td>5.75</td><td>6.93</td><td>8.32</td><td>9.97</td><td>21%</td></tr><tr><td>UPS (IT load)</td><td>$B</td><td>12.35</td><td>15.00</td><td>18.15</td><td>19.90</td><td>20.91</td><td>21.37</td><td>12%</td></tr><tr><td>UPS 1p (Thermal load)</td><td>$B</td><td>1.15</td><td>1.40</td><td>1.71</td><td>2.36</td><td>3.02</td><td>3.89</td><td>28%</td><td rowspan="2">+180bps</td></tr><tr><td>UPS Hardware</td><td>$B</td><td>13.50</td><td>16.40</td><td>19.85</td><td>22.26</td><td>23.93</td><td>25.26</td><td>13%</td></tr></table>

Source: Bernstein analysis and estimates

EXHIBIT 58: With liquid cooling still broadly AC technology and mission-critical requiring backup power and protection, the UPS still has a role to play in a "DC-native" data center.

![](images/7b8250c9aa0f539f0b9e2fe9b88a049ca06c772c82773a5bc468edb3d6dc06cf.jpg)

EXHIBIT 59: Eaton's ~50% improvement in (midpoint) TAM $/MW driven partially by UPS for cooling.

![](images/7685961da4866274766debab237d2438c02db0e875200fccf311dbe8975b66df.jpg)

![](images/990099cb1b88cec400be1e9d29b8be7cebcc5c96aed458f48c08f77f7ebf4bb3.jpg)

Source: Eaton reports

Powering AI - from the panel to the token

Source: Infineon presentation

EXHIBIT 60: The ABB HiPerGuard MV UPS can be placed indoor or outdoor, and is a crucial step in simplifying power distribution architecture.

# ABB

![](images/7c9124fc724ec9d752b6039be5749988500e548b19d14c484b3320267c6147bd.jpg)

# HiPerGuard

Case Studies - HiPerGuard (UPS Systems) | HiPerGuard | ABB

Source: ABB case study

EXHIBIT 61: MV UPS can be moved upstream of the data center, consistent with 800 VDC to the rack.

# Operating cost-effectiveness

Because the power protection is at the MV level, facility build and operation costs are reduced as currents and electrical losses are lower at this higher voltage and cables can be thinner.

An MV UPS can be placed on less expensive real estate – for example, in an electrical room or substation – distant from the loads. Furthermore, because MV requires less infrastructure, reliability is inherently improved.

Case Studies - HiPerGuard (UPS Systems) | HiPerGuard | ABB

Source: ABB case study

# EXHIBIT 62: Recent partnership with Applied Digital shows role for MV UPS in AI Factories with higher power density.

"What we are building with ABB is going to completely change the way our industry designs large-scale data centers. By leveraging ABB's cutting-edge technology and global reach, we are able to redefine the electrical infrastructure landscape and meet the growing demands to support large scale AI Factories," said Todd Gale, Chief Development Officer, from Applied Digital.

Massimiliano Cifalitti, Smart Power President, ABB Electrification, said: "Partnerships like this are accelerating the timeline for AI-ready data centers with more competitive, resilient power infrastructures. ABB's technology is designed for peak performance with dedicated capacity across our global production network and industry-leading innovation. ABB teams are ready to deliver at scale and at speed."

ABB's early investment in next-generation medium voltage UPS technology is paying off. Early adopters of ABB's HiPerGuard solution include large-scale data centers and research facilities in North America and Europe that want more energy efficiency and higher power density. With AI's power densities driving an overhaul of power architectures, ABB's medium voltage UPS solution is unlocking a more efficient future for data centers.

ABB and Applied Digital accelerate AI-ready data centers | News center

Source:ABB reports

EXHIBIT 63: Summary of UPS decomposition into 3-phase and single-phase.

<table><tr><td colspan="5">Large vs Medium vs Other UPS</td></tr><tr><td rowspan="3"></td><td colspan="2">DC sales</td><td colspan="2">UPS exposure</td></tr><tr><td rowspan="2">Total</td><td>3 phase HV</td><td>3 phase MV</td><td>other</td></tr><tr><td>UPS</td><td>UPS</td><td>UPS</td></tr><tr><td>Schneider</td><td>8667</td><td>6%</td><td>15%</td><td>79%</td></tr><tr><td>Legrand</td><td>1871</td><td>0%</td><td>0%</td><td>100%</td></tr><tr><td>ABB</td><td>1971</td><td>8%</td><td>8%</td><td>84%</td></tr><tr><td>Vertiv</td><td>8012</td><td>7%</td><td>44%</td><td>49%</td></tr><tr><td>Eaton</td><td>4229</td><td>3%</td><td>18%</td><td>78%</td></tr><tr><td>Total</td><td>24750</td><td>weighted avg.</td><td>6%</td><td>23%</td></tr><tr><td></td><td></td><td>3 phase HV</td><td>3 phase MV</td><td></td></tr><tr><td></td><td>$B/GW</td><td>UPS</td><td>UPS</td><td>other UPS</td></tr><tr><td>UPS Hardware</td><td>1.53</td><td>0.09</td><td>0.35</td><td>1.09</td></tr><tr><td>UPS 1p (Thermal load)</td><td>0.13</td><td>0.00</td><td>0.00</td><td>0.13</td></tr><tr><td>UPS (IT load)</td><td>1.40</td><td>0.09</td><td>0.35</td><td>0.96</td></tr><tr><td></td><td>$B/GW</td><td>UPS 3p</td><td>UPS 1p (IT load)</td><td></td></tr><tr><td>UPS Hardware</td><td>1.53</td><td>0.44</td><td>1.09</td><td></td></tr><tr><td>as a % of total</td><td></td><td>29%</td><td>71%</td><td></td></tr><tr><td>UPS 1p (Thermal load)</td><td>0.13</td><td>0.00</td><td>0.13</td><td></td></tr><tr><td>as a % of total</td><td></td><td>0%</td><td>100%</td><td></td></tr><tr><td>UPS (IT load)</td><td>1.40</td><td>0.44</td><td>0.96</td><td></td></tr><tr><td>as a % of total</td><td></td><td>32%</td><td>68%</td><td></td></tr></table>

Source: Dell'Oro Data, Company reports, Bloomberg Intelligence, Bernstein analysis and estimates

EXHIBIT 64: We model the moderation and decline in UPS for IT load revenues (\$B) can be partially offset by the requirements of liquid cooling and UPS for Thermal loads.  
![](images/d683ec936b0c02b6efc024eedb97957d6007b03c7d1c5b7b97fde9ef86f62840.jpg)  
Source: Bernstein analysis and estimates

EXHIBIT 65: Viewed on the basis of TAM (\$B/GW) and CAGR over the 2025-30 period, it's clear UPS will underperform the category, but it will not necessarily turn 'ex-growth'.  
![](images/85ecd1ac3ea53e71c5c15d90472287daaf690ff6c68b794f5f70cfc864f8fdbf.jpg)  
Source: Bernstein analysis and estimates

# #3: OPTIMISATION VIA AUTOMATION

As AI data centers scale and cross-system coordination becomes a prerequisite (thermal, power, and compute), we also expect the automation intensity of data centers to ramp up exponentially. This will likely occur both in the number of tags (an automation term, effectively digital markers representing things like temperature, pressure etc), and the relative 'effort' of these tags, moving away from purely monitoring to more advanced automation workflows, offering a significant opportunity for automation players Siemens, Schneider, and Eaton.

EXHIBIT 66: A summary on our illustrative modelling of the ramping up of 'Al Factory' automation intensity.

EXHIBIT 67: The volume of tags in an 'Al Factory' Data Center is likely double the historical baseline, and a mix shift towards more intense applications leads to a weighted 'Effort' measure of over  $3\mathrm{x}$  the historical automation intensity.  
![](images/1db012ca9e3b2d807339046d6e0edc6f508871af300aa2acd317fa4f5c95ac07.jpg)  
Source: Bernstein analysis and estimates

Summary of 'Effort' units from Historic to 'Al Factory' data centers (Illustrative)  
![](images/284307e81375e62aa78364ec4885a95b9a356b84f50a14d03c0556633918b6ea.jpg)  
Source: Bernstein analysis and estimates

EXHIBIT 68: By volume, monitoring tags dominate, especially in a historic data center but weighted by relative effort, the advanced and control shares are much more significant...

Volume/Effort share in a historic data center (Illustrative)  
![](images/10841e728b0a495f8b211123f674ef6fd33d4520f135e8145da1e944e8bddfa8.jpg)  
Source: Bernstein analysis and estimates  
Source: Bernstein analysis and estimates

EXHIBIT 69: ... this mix will skew even further towards greater control and cross-system coordination as AI factories scale.

![](images/d7a03ae7c045b8bfdb042ed76b9c22bc48b7bebb89b271967c65f79115e61eda.jpg)  
Volume/Effort share in an 'Al Factory' data center (Illustrative)

EXHIBIT 70: Data centers have seen a progressively increasing automation intensity, increasingly applying industrial-grade infrastructure as data centers become more advanced (liquid cooling, cross-system coordination).

![](images/29bfb55b412f36413d6d35cbd6ea352aac0a22af2bfd5ff329a591b4bd625f3f.jpg)  
Source: Rockwell Automation reports, Bernstein analysis and estimates

EXHIBIT 71: In the same vein, we see the number of tags associated with data centers growing exponentially, both as data centers scale and become more operationally complex.  
![](images/1fe7dd905eeded0c62cefecef0ae11c1ad58bf3aaff64a6405df746b52642875.jpg)  
Source: Rockwell Automation reports, Bernstein analysis and estimates

# HOW DOES THE GROWING SHARE OF 800 VDC DATA CENTERS CHANGE THE TOTAL DATA CENTER TAM?

EXHIBIT 72: The impact on blended average  $\$ \text{B/GW}$ for the Electricals peaks in 2029.

Data center additions and blended average  $\$ 8$ /GW (2025E-2030E): Base case  
![](images/2c2717711b779a80ea76275423ae63bbf492f7a0a631b83cdee94eaa281f6e98.jpg)  
Source: Bernstein analysis and estimates

# EXHIBIT 73: In our base case for 800VDC disintermediation, the growth outlook is bifurcated with headwinds in 2028 & 2029 as training revenues are cut while training is the key driver of spend, and a strong catch-up in 2030 as inferencing takes a hold.

The key offsets of automation, SSTs, UPS/CDU integration help to reduce the impact on growth CAGR to  $< 1$  pp p.a. (2025-2030).

Data center revenues and growth in the base case vs status quo (2025E-2030E)  
![](images/1dc5c7385c06ea3daff03e1c251d8d3b68f5015d8f0db9e26aea2700c159b06d.jpg)  
Source: Bernstein analysis and estimates

EXHIBIT 74: The absolute, gross displacement to traditional data center equipment (\$bn) in all cases peaks in 2029 as both i) training GW additions still drives the market and ii) Rubin Ultra and Feynman reach volumes.  
![](images/7f16b40e1df75a912c97278cbf3d18d302c6e17f6d7d9593fcbfe2e5fb735dad.jpg)  
Source: Bernstein analysis and estimates

# WHICH COMPANIES ARE MOST AFFECTED?

EXHIBIT 75: A summary screen of main products disrupted by 800 VDC disruption, and their key suppliers.

<table><tr><td colspan="9">800 VDC Distribution - Disruption/Offset Screen</td><td></td></tr><tr><td>Product Disrupted</td><td>$B/GW</td><td>Replaced by 2030, base (%)</td><td>Primary function</td><td>Secondary function</td><td>800 VDC changes</td><td>Main players</td><td>Product Offset</td><td>$B/GW by 2030</td><td>(Potential) Key Beneficiaries</td></tr><tr><td>AC PDU &amp; distribution</td><td>0.13</td><td>-40%</td><td>Distributes power from the UPS or main supply to servers and devices.</td><td>(Intelligent PDUs) Monitoring, alerting, data logging, and integration with data center infrastructure management (DCIM) systems.</td><td>Basic PDUs are replaced by Busway &amp; power delivery is simplified. AC distribution replaced by DC breakers, and these components are consolidated in a sidecar.</td><td>legrand Schneider E-T-N</td><td rowspan="2">High-amperage Busway / Busbars (and DC breakers &amp; sidecars)</td><td rowspan="2">0.52</td><td rowspan="2">legrand VERTIV E-T-N Schneider E-T-N</td></tr><tr><td>Cabling</td><td>0.55</td><td>-40%</td><td>Provides pathways for power and data between components.</td><td>-</td><td>Cabling to be replaced by high amperage Busway and Busbars given the transition to much higher power draw leading to bulky and heavy cable impractical for a DC-native data center of the future.</td><td>prysmior Nexans</td></tr><tr><td>Air Cooling</td><td>0.65</td><td>-52%</td><td>Cooling critical components to prevent thermal throttling or damage.</td><td>-</td><td>Air cooling is already being replaced by liquid cooling, a shift which will only accelerate as rack densities rise and as liquids are orders of magnitude more effective as coolants than air.</td><td>STULZ Schneider VERTIV</td><td>Liquid Cooling</td><td>0.42</td><td>VERTIV E-T-N Schneider E-T-N</td></tr><tr><td colspan="3">Automation: DCIM software and sensors</td><td>Cross-system coordination to optimise performance, minimise waste, and maximise uptime.</td><td>Detailed monitoring data to guide incremental improvements in power distribution architecture.</td><td>Cross-system coordination now critical (thermal, power, and compute), expect automation intensity of data centers to ramp both in volume (tags) and the relative &#x27;effort&#x27; of these tags.</td><td>Schneider SIEMENS T-N</td><td>Automation: DCIM software and sensors</td><td>0.81</td><td>Schneider SIEMENS E-T-N</td></tr><tr><td>Uninterrupted Power Supply</td><td>1.53</td><td>-60%</td><td>Supplies backup power during outages to keep systems running.</td><td>Improves power quality by reducing fluctuations.</td><td>UPS to be replaced/redistributed by Battery Backup Units (BBU) and Battery Energy Storage Sytems (BESS) to limit the single centralised point of failure and unnecessary conversions between AC-&gt;DC voltages.</td><td>Schneider E-T-N</td><td>Battery Backup Units (BBU) (and BESS)</td><td>0.25</td><td>Schneider ABB INFINEAN</td></tr><tr><td rowspan="2">Switchgear</td><td>0.54</td><td>-80%</td><td>Adjusts incoming power to the correct voltage for data center equipment, by stepping up or down.</td><td>-</td><td rowspan="2">Solid-State Transformer (SST) to replace the conventional transformer and switchgear as a lighter, smaller, and more efficient alternative, able to step down and convert grid AC to 800 VDC, and manage rapid switching between power sources enabled by power electronics.</td><td>E-T-N HITACHI MACHIN Energy</td><td rowspan="2">Solid-State Transformer</td><td rowspan="2">0.30</td><td rowspan="2">E-T-N ABB HERON</td></tr><tr><td>0.65</td><td>-25%</td><td>Directs and controls the flow of electricity within the facility.</td><td>Allows safe shutdown and isolation during maintenance or faults.</td><td>Schneider SIEMENS VERTIV</td></tr></table>

The first point to note is that the final impact to the Electricals cannot be expected to be the revenue shortfall from the contraction in demand for UPS, PDU and AC Distribution equipment as the Electricals will inevitably be producing the equipment which replaces the above. This is best evidenced by the demonstrations of the side power racks by Schneider, Eaton, and Vertiv, among others at the OCP Global Summit 2025.

The caveat to this is that the traditional players dominating in the data center space: Schneider, Eaton, and Vertiv, all with a LV skew, have now been open to more competition. In two NVIDIA Technical Blogs less than 5 months apart, the NVIDIA's list of data center power systems partners has more than doubled and now includes ABB, GE Vernova, Hitachi Energy, Mitsubishi Electric, Siemens, and Heron Power; traditionally medium/high voltage players (Exhibit 80, Exhibit 81).

They key conclusion therefore is that to a varying degree we expect traditional AC electrical equipment into data centers to be replaced, and those electrics skewed more towards these legacy equipment categories can expect the greatest growth headwind. This is likely abatable through the electrics' own innovation to supply the replacement products, but what is fairly uncontroversial is that the playground of potential competitors is expanding dramatically, and it may not be as easy to reclaim all the lost growth for all the electrics.

EXHIBIT 76: A view on the indicative net impact of 800 VDC distribution.

![](images/1c5fe424504f88b9af69ac63e4c824fa728b8a49c216d7aee8ad289db4d48d7e.jpg)

![](images/cf9dbd337b2c6bd4a9a42111ea81aa3e22b9ea9dc1413f5a47b389e43174e3a2.jpg)

Source: Company reports, Bernstein analysis and estimates

EXHIBIT 77: Data center product portfolios and sales exposure.  

<table><tr><td rowspan="3">Vertiv</td><td colspan="2">Rack</td><td>Cooling</td><td colspan="3">Data hall</td><td colspan="2">Electrical room</td><td colspan="3">Electrical yard</td><td>Substation</td><td rowspan="2">Data CenterProforma Latest Exposure</td></tr><tr><td>Server</td><td>Rack</td><td>Cooling</td><td>Power cables</td><td>Busway</td><td>PDU / RPP</td><td>UPS</td><td>LV switch- boards</td><td>MV/LV trans- formers</td><td>MV switch- boards</td><td>Generators</td><td>HV power</td></tr><tr><td></td><td></td><td>1</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>80%</td></tr><tr><td>Nvent</td><td></td><td></td><td>1</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>20%</td></tr><tr><td>Eaton</td><td></td><td></td><td>1</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>31%</td></tr><tr><td>Legrand</td><td></td><td></td><td>1</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>25%</td></tr><tr><td>Schneider</td><td></td><td></td><td>1</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>20%</td></tr><tr><td colspan="2">Siemens Energy</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>8%</td></tr><tr><td>ABB</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>7%</td></tr><tr><td>Prysmian</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>6%</td></tr><tr><td>Siemens AG</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>6%</td></tr><tr><td>Nexans</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>2%</td></tr><tr><td>Rexel</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>2%</td></tr></table>

Source: Company reports, BloombergNEF, Bernstein analysis and estimates

# EXHIBIT 78: Most of the Electricals' exposure to UPS is to the smaller UPS 1p.

Note: Dell'Oro data does not yet include switchgear.

Data center sales exposure by product (FY24)  
![](images/997e0614016bbfa31c18bfd476e91f55a632e2e5190f0655c3e1295c1b7c4a2e.jpg)  
Software & services  
IT racks  
Cabinet PDU and Busway  
Rack level PDU  
Liquid Cooling  
other thermal  
3 phase HV UPS  
3 phase MV UPS  
other UPS

# EXHIBIT 79: Data center revenues by region show Vertiv & Eaton overexposed to NA vs Schneider.

Data center revenue by region (FY24)  
![](images/74a4d77fff7d579658b22565f940134cc1c3272df28e168322e9040f1bf3589c.jpg)  
Source: Dell'Oro, Bloomberg, Bernstein analysis

Source: Dell'Oro, Bloomberg, Bernstein analysis

# EXHIBIT 80: NVIDIA's Data Center Power Systems suppliers used to be limited to Eaton, Schneider, and Vertiv...

- Silicon providers: Analog Devices, Infineon, Innoscience, MPS, Navitas, OnSemi, Renesas, ROHM, STMicroelectronics, Texas Instruments  
- Power system components: Delta, Flex Power, Lead Wealth, LiteOn, Megmeet  
Data center power systems: Eaton, Schneider Electric, Vertiv

NVIDIA 800 VDC Architecture Will Power the Next Generation of AI Factories | NVIDIA Technical Blog

Source: NVIDIA Technical Blog (May 20, 2025)

# EXHIBIT 81: ...and this list of partners has broadened significantly since then, now including players with historically higher exposures to higher voltages.

- Silicon providers: AOS, Analog Devices, Efficient Power Conversion, Infineon Technologies, Innoscience, MPS, Navitas, onsemi, Power Integrations, Renesas, Richttek, ROHM, STMicroelectronics, Texas Instruments.  
- Power system components: Bizlink, Delta, Flex, Lead Wealth, LITEON, Megmeet.  
- Data center power systems: ABB, Eaton, GE Vernova, Heron Power, Hitachi Energy, Mitsubishi Electric, Schneider Electric, Siemens, Vertiv.

Building the 800 VDC Ecosystem for Efficient, Scalable AI Factories | NVIDIA Technical Blog

Source: NVIDIA Technical Blog (Oct 13, 2025)

BERNSTEIN TICKER TABLE  

<table><tr><td rowspan="2"></td><td colspan="5">27 Jan 2026</td><td>TTM</td><td colspan="4">Adjusted EPS</td><td colspan="3">Adjusted P/E (x)</td></tr><tr><td></td><td colspan="2">Closing</td><td>Price</td><td>Rel.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Ticker</td><td>Rating</td><td>Cur</td><td>Price</td><td>Target</td><td>Perf.</td><td>Cur</td><td>2024A</td><td>2025E</td><td>2026E</td><td>2024A</td><td>2025E</td><td>2026E</td><td></td></tr><tr><td>ABBN.SW (ABB)</td><td>M</td><td>CHF</td><td>61.46</td><td>60.00</td><td>(11.1)%</td><td>USD</td><td>2.26</td><td>2.54</td><td>2.82</td><td>35.6</td><td>31.7</td><td>28.5</td><td></td></tr><tr><td>LR.FP (Legrand)</td><td>O</td><td>EUR</td><td>131.60</td><td>150.00</td><td>5.8%</td><td>EUR</td><td>4.83</td><td>5.29</td><td>6.00</td><td>27.3</td><td>24.9</td><td>21.9</td><td></td></tr><tr><td>SU.FP (Schneider)</td><td>O</td><td>EUR</td><td>234.95</td><td>285.00</td><td>(35.5)%</td><td>EUR</td><td>8.35</td><td>8.64</td><td>10.29</td><td>28.1</td><td>27.2</td><td>22.8</td><td></td></tr><tr><td>NEX.FP (Nexans)</td><td>M</td><td>EUR</td><td>129.70</td><td>130.00</td><td>4.9%</td><td>EUR</td><td>6.33</td><td>8.09</td><td>8.79</td><td>20.5</td><td>16.0</td><td>14.7</td><td></td></tr><tr><td>PRY.IM (Prysmian)</td><td>O</td><td>EUR</td><td>99.48</td><td>100.00</td><td>19.4%</td><td>EUR</td><td>2.52</td><td>4.51</td><td>4.50</td><td>39.5</td><td>22.0</td><td>22.1</td><td></td></tr><tr><td>SIE.GR (Siemens)</td><td>O</td><td>EUR</td><td>254.40</td><td>290.00</td><td>(7.1)%</td><td>EUR</td><td>10.52</td><td>12.23</td><td>10.54</td><td>24.2</td><td>20.8</td><td>24.1</td><td></td></tr><tr><td>ETN (Eaton)</td><td>O</td><td>USD</td><td>332.28</td><td>395.00</td><td>(9.4)%</td><td>USD</td><td>10.80</td><td>12.07</td><td>13.50</td><td>30.8</td><td>27.5</td><td>24.6</td><td></td></tr><tr><td>HUBB (Hubbell)</td><td>O</td><td>USD</td><td>486.82</td><td>530.00</td><td>1.4%</td><td>USD</td><td>16.56</td><td>18.15</td><td>20.02</td><td>29.4</td><td>26.8</td><td>24.3</td><td></td></tr><tr><td>EDM</td><td></td><td></td><td>1,678.25</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>SPX</td><td></td><td></td><td>6,978.60</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

O - Outperform, M - Market-Perform, U - Underperform, NR - Not Rated, CS - Coverage Suspended  
SIE.GR estimate is Reported EPS; SIE.GR valuation is Reported P/E (x);  
Source: Bloomberg, Bernstein estimates and analysis.

DISCLOSURE APPENDIX

# I. REQUIRED DISCLOSURES

References to "Bernstein" or the "Firm" in these disclosures relate to the following entities: Bernstein Institutional Services LLC (April 1, 2024 onwards), Sanford C. Bernstein & Co., LLC (pre April 1, 2024), Bernstein Autonomous LLP, BSG France S.A. (April 1, 2024 onwards), Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司, Sanford C. Bernstein (Canada) Limited, Sanford C. Bernstein (India) Private Limited (SEBI registration no. INH000006378), Sanford C. Bernstein (Singapore) Private Limited and Sanford C. Bernstein Japan KK (サイ�フロー・C・バーニスロー株式会社).

Bernstein is part of a joint venture between Société Générale (SG) and AllianceBernstein, L.P. (AB). Unless specifically noted otherwise, for purposes of these disclosures, references to Bernstein's "affiliates" relate to both SG and AB and their respective affiliates.

# VALUATION METHODOLOGY

This research publication covers six or more companies. For valuation methodology and other company disclosures: Please visit: https://bernstein-autonomous.bluematrix.com/sellside/Disclosures.action. Or, you can also write to the Director of Compliance, Bernstein Institutional Services LLC, 245 Park Avenue, New York, NY 10167.

# RISKS

This research publication covers six or more companies. For risks and other company disclosures: Please visit: https://bernstein-autonomous.bluematrix.com/sellside/Disclosures.action. Or, you can also write to the Director of Compliance, Bernstein Institutional Services LLC, 245 Park Avenue, New York, NY 10167.

# RATINGS DEFINITIONS, BENCHMARKS AND DISTRIBUTION

# EQUITY RATINGS DEFINITIONS

# Bernstein brand

The Bernstein brand rates stocks based on forecasts of relative performance for the next 12 months versus the S&P 500 for stocks listed on the U.S. and Canadian exchanges, versus the Bloomberg Europe Developed Markets Large and Mid Cap Price Return Index (EDM) for stocks listed on the European exchanges and emerging markets exchanges outside of the Asia Pacific region, versus the Bloomberg Japan Large and Mid Cap Price Return Index USD (JP L) for stocks listed on the Japanese exchanges, and versus the Bloomberg Asia ex-Japan Large and Mid Cap Price Return Index (ASIAX) for stocks listed on the Asian (ex-Japan) exchanges -unless otherwise specified.

The Bernstein brand has three categories of ratings:

- Outperform: Stock will outpace the market index by more than 15 pp  
Market-Perform: Stock will perform in line with the market index to within  $+/-15$  pp  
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
Neutral (N): Stock will perform in line with the market index to within  $+/-10$  pp  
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

# PRICE CHARTS/ RATINGS AND PRICE TARGET HISTORY

This research publication covers six or more companies. For price chart and other company disclosures, please visit https://bernstein-autonomous.bluematrix.com/sellside/Disclosures.action or you can write to the Director of Compliance, Bernstein Institutional Services LLC, 245 Park Avenue, New York, NY 10167.

# CONFLICTS OF INTEREST

Bernstein Autonomous LLP or BSG France SA, beneficially, has either a net long or short position of  $0.5\%$  or more of the total issued share capital of a class of common equity securities of the following MiFID eligible securities: Nexans, Prysman SpA and Eaton Corp PLC.

AB and/or its affiliates beneficially own  $1 \%$  or more of a class of common equity securities of the following company: Prysmian SpA.

Bernstein and/or affiliates have received compensation for investment banking services in the past twelve months from Legrand SA, Schneider Electric SA and Siemens AG.

Bernstein and/or affiliates have received compensation for non-investment banking securities-related products or services in the previous twelve months from the following clients: ABB Ltd, Legrand SA, Schneider Electric SA, Nexans, Siemens AG, Siemens Energy AG and Rexel.

An affiliate of Bernstein has received compensation for non-investment banking securities-related products or services in the previous twelve months from the following clients: Prysmian SpA and Siemens AG.

Bernstein and/or affiliates expect to receive or intend to seek compensation for investment banking services in the next three months from Schneider Electric SA and Rexel.

Certain affiliates of Bernstein act as market maker or liquidity provider in the equities securities of: ABB Ltd, Legrand SA, Schneider Electric SA, Nexans, Prysmian SpA, Siemens AG, Eaton Corp PLC, Hubbell Incorporated, Siemens Energy AG and Rexel.

Affiliates of Bernstein managed or co-managed in the past twelve months a public offering of securities of Legrand SA and Schneider Electric SA.

Bernstein and/or affiliates had an investment banking client relationship during the past twelve months with Legrand SA, Schneider Electric SA and Siemens AG.

Certain affiliates of Bernstein act as market maker or liquidity provider in the debt securities of: Schneider Electric SA, Nexans, Siemens AG and Rexel.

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

- Bernstein produces a number of different types of research products including, among others, fundamental analysis and quantitative analysis under both the "Autonomous" and "Bernstein" brands. Recommendations contained within one type of research product may differ from recommendations contained within other types of research products, whether as a result of

differing time horizons, methodologies or otherwise. Furthermore, views or recommendations within a research product issued under one brand may differ from views or recommendations under the same type of research product issued under the other brand. The Research Ratings System for the two brands and other information related to those Rating Systems are included in the previous section.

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

To our readers in Hong Kong: This publication is being distributed in Hong Kong by Sanford C. Bernstein (Hong Kong) Limited.盛博香港有限公司, which is licensed and regulated by the Hong Kong Securities and Futures Commission (Central Entity No. AXC846) to carry out Type 4 (Advising on Securities) regulated activities and subject to the licensing conditions mentioned in the SFC Public Register (https://www.sfc.hk/publicregWeb/corp/AXC846/details)). This publication is solely for professional investors, as defined in the Securities and Futures Ordinance (Cap. 571). The purpose of this report is solely to provide an analysis

of the issuers referred to in this report and is not intended for any purpose contrary to the laws of Hong Kong.

To our readers in Singapore: This publication is being distributed in Singapore by Sanford C. Bernstein (Singapore) Private Limited, only to accredited investors or institutional investors, as defined in the Securities and Futures Act 2001 of Singapore ("SFA"). Recipients in Singapore should contact Sanford C. Bernstein (Singapore) Private Limited in respect of matters arising from, or in connection with, this publication. Sanford C. Bernstein (Singapore) Private Limited is regulated by the Monetary Authority of Singapore and licensed under the SFA as a capital markets services licence holder for dealing in capital markets products that are securities and collective investment schemes and an exempt financial adviser for advising on, issuing and promulgating analyses and reports on securities. Sanford C. Bernstein (Singapore) Private Limited is registered in Singapore with Company Registration No. 20213710W and located at One Raffles Quay, #27-11 South Tower, Singapore 048583, +65-6230-4612.

To our readers in the People's Republic of China: The securities referred to in this document are not being offered or sold and may not be offered or sold, directly or indirectly, in the People's Republic of China (for such purposes, not including the Hong Kong and Macau Special Administrative Regions or Taiwan, the "PRC") in contravention of any applicable laws of the PRC.

This document does not constitute an offer to sell or the solicitation of an offer to buy any securities in the PRC to any person to whom it is unlawful to make the offer or solicitation in the PRC.

We do not represent that this document may be lawfully distributed, or that any securities may be lawfully offered, in compliance with any applicable registration or other requirements in the PRC, or pursuant to an exemption available thereunder, or assume any responsibility for facilitating any such distribution or offering. In particular, no action has been taken by us which would permit a public offering of any securities or distribution of this document in the PRC. Accordingly, the securities are not being offered or sold within the PRC by means of this document or any other document. Neither this document nor any advertisement or other offering material may be distributed or published in the PRC, except under circumstances that will result in compliance with any applicable laws and regulations.

To our readers in Japan: This publication is being distributed in Japan by Sanford C. Bernstein Japan KK (scaffold・C・バーニスロー株式会社), which is registered in Japan as a Financial Instruments Business Operator with the Kanto Local Finance Bureau (registration number: The Director General of Kanto Local Finance Bureau (FIBO) No.3387) and regulated by the Financial Services Agency. It is also a member of Japan Investment Advisers Association. This publication is solely for qualified institutional investors in Japan only, as defined in Article 2, paragraph (3), items (i) of the Financial Instruments and Exchange Act.

For the institutional client readers in Japan who have been granted access to the Bernstein website by Daiwa Securities Group Inc. ("Daiwa"), your access to this document should not be construed as meaning that Bernstein is providing you with investment advice for any purposes. Whilst Bernstein has prepared this document, your relationship is, and will remain with, Daiwa, and Bernstein has neither any contractual relationship with you nor any obligations towards you.

To our readers in Australia: Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司 is responsible for distributing research in Australia. It is regulated by the Securities and Exchange Commission under U.S. laws, by the Financial Conduct Authority under U.K. laws, which differs from Australian laws. Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司 is exempt from the requirement to hold an Australian financial services license under the Corporations Act 2001 in respect of the provision of the following financial services to wholesale clients:

- providing financial product advice;  
- dealing in a financial product;  
- making a market for a financial product; and  
- providing a custodial or depository service.

To our readers in India: This publication is being distributed in India by Sanford C. Bernstein (India) Private Limited (SCB India) which is licensed and regulated by Securities and Exchange Board of India ("SEBI") as a research analyst entity under the SEBI (Research Analyst) Regulations, 2014, having registration no. INH000006378 and as a stock broker having registration no. INZ000213537. SCB India is currently engaged in the business of providing research and stock broking services. Please refer to www.bernsteinresearch.in for more information.

- SCB India is a Private limited company incorporated under the Companies Act, 2013, on April 12, 2017 bearing corporate identification number U65999MH2017FTC293762, and registered office at Level 3A, 4th Floor, First International Financial Centre, Plot Nos C-54 and C-55, G Block, Near CBI Office, Bandra Kurla Complex, Bandra (East), Mumbai 400098, Maharashtra, India (Phone No: +91-22-68421401).

- For details of Associates (i.e., affiliates/group companies) of SCB India, kindly email MUM-BERNSTEIN-InCompliance@bernsteinsq.com.  
SCB India does not have any disciplinary history as on the date of this report.  
- Except as noted above, SCB India and/or its Associates (i.e., affiliates/group companies), the Research Analysts authoring this report, and their relatives

- do not have any financial interest in the subject company  
- do not have actual/beneficial ownership of one percent or more in securities of the subject company;  
- is not engaged in any investment banking activities for Indian companies, as such;  
have not managed or co-managed a public offering in the past twelve months for any Indian companies;  
have not received any compensation for investment banking services or merchant banking services from the subject company in the past 12 months;  
have not received compensation for brokerage services from the subject company in the past twelve months;  
have not received any compensation or other benefits from the subject company or third party related to the specific recommendations or views in this report; and  
do not currently, but may in the future, act as a market maker in the financial instruments of the companies covered in the report.  
- do not have any conflict of interest in the subject company as of the date of this report.

Except as noted above, the subject company has not been a client of SCB India during twelve months preceding the date of distribution of this research report. Neither SCB India nor its Associates (i.e., affiliates/group companies) have received compensation for products or services other than investment banking, merchant banking or brokerage services from the subject company in the past twelve months.  
- The principal research analyst(s) who prepared this report, members of the analysts' team, and members of their households are not an officer, director, employee or advisory board member of the companies covered in the report.  
- Our Compliance officer / Grievance officer is Ms. Rupal Talati, who can be reached at +91-22-68421451, or MUMBERNSTEIN-InCompliance@bernsteinsg.com / Scbin-investorgrievance@bernsteinsg.com  
- The Research investor charter and Terms & Conditions of SCB India are available on its website and may be accessed at Sanford C. Bernstein (India) Private Limited (https://bernsteinresearch.in/) for your reference.  
Disclaimer: Registration granted by SEBI, and certification from NISM, is in no way a guarantee of performance of the intermediary or provide any assurance of returns to investors. Investments in securities market are subject to market risks. Read all the related documents carefully before investing.

To our readers in Switzerland: This document is provided in Switzerland by or through Bernstein Autonomous LLP, and is provided only to qualified investors as defined in article 10 of the Swiss Collective Investment Scheme Act ("CISA") and related provisions of the Collective Investment Scheme Ordinance and in strict compliance with applicable Swiss law and regulations. The products mentioned in this document may not be suitable for all types of investors. This document is based on the Directives on the Independence of Financial Research issued by the Swiss Bankers Association (SBA) in January 2008.

To our readers in the Middle East: Bernstein Autonomous LLP, DIFC branch has its principal office at Gate Village 06, DIFC, Dubai, UAE. Bernstein Autonomous LLP, DIFC branch is regulated by the Dubai Financial Services Authority (DFSA) with the registration number F008549 and is provisioned for Arranging Deals in Investments and Advising on Financial Products. All communications and services are directed at Professional Clients and Market Counterparties only (as defined in the DFSA rulebook). Persons other than Professional Clients and Market Counterparties, such as Retail Clients, are not the intended recipients of our communications or services.

# LEGAL

All research publications are disseminated to our clients through posting on the firm's password protected websites, bernsteinresearch.com and autonomous.com. Certain, but not all, research publications are also made available to clients through third-party vendors or redistributed to clients through alternate electronic means as a convenience.

This publication has been published and distributed in accordance with the Firm's policy for management of conflicts of interest in investment research, a copy of which is available from Bernstein Institutional Services LLC, Director of Compliance, 245 Park Avenue, New York, NY 10167. Additional disclosures and information regarding Bernstein's business are available on our website www.bernsteinresearch.com.

The securities described herein may not be eligible for sale in all jurisdictions or to certain categories of investors where that permission profile is not consistent with the licenses held by the entities noted herein. This document is for distribution only as may be permitted by law. This publication is not directed to, or intended for distribution to or use by, any person or entity who is a citizen or resident of, or located in any locality, state, country or other jurisdiction where such distribution, publication, availability or use would be contrary to law or regulation or which would subject any of the entities referenced herein or any of their subsidiaries or affiliates to any registration or licensing requirement within such jurisdiction. This publication is based upon public sources we believe to be reliable, but no representation is made by us that the publication is accurate or complete. We do not undertake to advise you of any change in the reported information or in the opinions herein. This publication was prepared and issued by entity referred to herein for distribution to eligible counterparties or professional clients. This publication is not an offer to buy or sell any security, and it does not constitute investment, legal or tax advice. The investments referred to herein may not be suitable for you. Investors must make their own investment decisions in consultation with their professional advisors in light of their specific circumstances. The value of investments may fluctuate, and investments that are denominated in foreign currencies may fluctuate in value as a result of exposure to exchange rate movements. Information about past performance of an investment is not necessarily a guide to, indicator of, or assurance of, future performance.

This report is directed to and intended only for our clients who are "eligible counterparties", "professional clients", "institutional investors" and/or "professional investors" as defined by the aforementioned regulators, and must not be redistributed to retail clients as defined by the aforementioned regulators. Retail clients who receive this report should note that the services of the entities noted herein are not available to them and should not rely on the material herein to make an investment decision. The result of such act will not hold the entities noted herein liable for any loss thus incurred as the entities noted herein are not registered/ authorised/ licensed to deal with retail clients and will not enter into any contractual agreement/arrangement with retail clients. This report is provided subject to the terms and conditions of any agreement that the clients may have entered into with the entities noted herein. All research reports are disseminated on a simultaneous basis to eligible clients through electronic publication to our client portal.

The information in this report was prepared by Bernstein solely for the internal business use of our clients. Clients may store, display, analyze, reformat and print the information in this report for this limited use only. Clients may not copy, alter, create derivative works, resell, reverse engineer, commercially exploit, share or distribute any part of the information contained herein for any purpose without Bernstein's express written consent. These restrictions include extracting data or using the content to develop indices or other products. Further, you may not use this report, or any portion of this report, to train or finetune any third-party machine learning or artificial intelligence system, or as a prompt or input into any such system. You also may not, without Bernstein's express written consent, do any of the foregoing in connection with your own internal machine learning or artificial intelligence system.

Bernstein may use artificial intelligence tools in the preparation of its materials. Any such materials are reviewed by Bernstein's research analysts prior to publication.

This report has been prepared for information purposes only and is based on current public information that we consider reliable, but the entities noted herein do not warrant or represent (express or implied) as to the sources of information or data contained herein are accurate, complete, not misleading or as to its fitness for the purpose intended even though the entities noted herein rely on reputable or trustworthy data providers, it should not be relied upon as such. Opinions expressed are the author(s)' current opinions as of the date appearing on the material only and we do not undertake to advise you of any change in the reported information or in the opinions herein.

This publication was prepared and issued by the entity referred to herein for distribution to eligible counterparties or professional clients. The information in this report is intended for general circulation and does not constitute an offer to buy or sell any security, investment, legal or tax advice nor a personal recommendation, as defined by any of the aforementioned regulators. It does not take into account the particular investment objectives, financial situations, or needs of individual investors. The report has not been reviewed by any of the aforementioned regulators and does not represent any official recommendation from the aforementioned regulators. The investments referred to herein may not be suitable for you. Investors must make their own investment decisions in consultation with advice sought from a financial adviser regarding the suitability of the investment product, taking into account the specific investment objectives, financial situation or particular needs of any recipient of the recommendation, before the recipient

makes a commitment to purchase the investment product.

The analysis contained herein is based on numerous assumptions. Different assumptions could result in materially different results. The information in this report does not constitute, or form part of, any offer to sell or issue, or any offer to purchase or subscribe for shares, or to induce engage in any other investment activity. The value of any securities or financial instruments mentioned in this report may fluctuate subject to market conditions. Information about past performance of an investment is not necessarily a guide to, indicative of, or assurance of future performance. Estimates of future performance mentioned by the research analyst in this report are based on assumptions that may not be realized due to unforeseen factors like market volatility/fluctuation. In relation to securities or financial instruments denominated in a foreign currency other than the clients' home currency, movements in exchange rates will have an effect on the value, either favorable or unfavorable. Before acting on any recommendations in this report, recipients should consider the appropriateness of investing in the subject securities or financial instruments mentioned in this report and, if necessary, seek for independent professional advice.

The securities described herein may not be eligible for sale in all jurisdictions or to certain categories of investors where that permission profile is not consistent with the licenses held by the entities noted herein. This document is for distribution only as may be permitted by law. It is not directed to, or intended for distribution to or use by, any person or entity who is a citizen or resident of or located in any locality, state, country or other jurisdiction where such distribution, publication, availability or use would be contrary to law or regulation or would subject the entities noted herein to any regulation or licensing requirement within such jurisdiction.

Source: Bloomberg Index Services Limited. BLOOMBERG® is a trademark and service mark of Bloomberg Finance L.P. and its affiliates (collectively "Bloomberg"). Bloomberg or Bloomberg's licensors own all proprietary rights in the Bloomberg Indices. Neither Bloomberg nor Bloomberg's licensors approves or endorses this material, or guarantees the accuracy or completeness of any information herein, or makes any warranty, express or implied, as to the results to be obtained therefrom and, to the maximum extent allowed by law, neither shall have any liability or responsibility for injury or damages arising in connection therewith.

No part of this material may be reproduced, distributed or transmitted or otherwise made available without prior consent of the entities noted herein. Copyright Bernstein Institutional Services LLC Bernstein Autonomous LLP, BSG France S.A., Sanford C. Bernstein (Hong Kong) Limited 盛博香港有限公司, Sanford C. Bernstein (Canada) Limited, Sanford C. Bernstein (India) Private Limited (SEBI registration no. INH000006378). Sanford C. Bernstein (Singapore) Private Limited and Sanford C. Bernstein Japan KK (サング�・C・バーニス・株式会社). All rights reserved. The trademarks and service marks contained herein are the property of their respective owners. Any unauthorized use or disclosure is strictly prohibited. The entities noted herein may pursue legal action if the unauthorized use results in any defamation and/or reputational risk to the entities noted herein and research published under the Bernstein and Autonomous brands.