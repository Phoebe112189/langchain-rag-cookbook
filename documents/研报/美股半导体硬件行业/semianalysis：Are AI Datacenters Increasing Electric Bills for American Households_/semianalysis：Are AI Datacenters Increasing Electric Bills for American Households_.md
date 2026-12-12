# Are AI Datacenters Increasing Electric Bills for American Households?

Power prices misconception, PJM's poor market design, Capacity prices 9.3x growth, ERCOT vs PJM grid reliability and expansion

AISHWARYA MAHESH, JEREMIE ELIAHOU ONTIVEROS, AJEY PANDEY, AND 2 OTHERS MAR 03, 2026 · PAID

![](images/c5a67fd0d878968f798a60a55d25495a71735827edec2a17e1b3959fc7b95a9c.jpg)

![](images/7017eb86b4094c2784950d3d6ab02679782c06c6ca13db77827eabbb2b2a0d2f.jpg)

![](images/d9baa24f2847024b42f88400945fa66f1531e9e81ac3818daebced326697a302.jpg)

![](images/4cfc6f5c1fa46be8ce0f0c466fbc0d1eab437b256e1cf7cdd4f69e597c124c10.jpg)

![](images/0a17693e42757f449ce70eb50e9d79564cc2d1fa4549b19d6e29bc4ab7daa51b.jpg)

# Are AI Datacenters Increasing Electric Bills for American Households?

SemiAnalysis x Fluidstack is launching GTC with a 48-hour, full-stack AI infrastructure hackathon on March 15th from Power to Pre�ll, Dirt to Decode. With speakers from OpenAI, GPU MODE, and Thinking Machines, plus compute grants and GPU cluster access, come build with the best: APPLY HERE.

The topic of datacenter load growth and impact on power prices remains broadly misunderstood, akin to the water consumption myth that we debunked recently. It was at the forefront of the 2025 New Jersey elections, a�er a ${ \simeq } 2 0 \%$ jump in residential electricity rates overnight in June 2025. Some even began �nger-pointing at the 300MW Nebius AI Datacenter for Microso� in the state, a laughable claim given ${ > } 8 5 \%$ of its power is self-generated. Are AI datacenters really causing households to pay electricity $20 \%$ more expensive?

This report explores the question by analyzing the two biggest energy markets in the US, which are also the largest AI Datacenter hubs: the PJM interconnection area – the grid operating covering 13 eastern US states (including New Jersey) - and ERCOT, who oversees the electric grid in Texas. In the Lone Star State, prices have been roughly stable for the last three years. On the other hand, the 67 million residents of the PJM area are set to see their bill increase by an average of ${ \sim } 1 5 \%$ in 2026 relative to the “pre-AI-Datacenter” era? Why such a divergence? In short, empirically the fault is government policy, not AI.

![](images/9ce88fc2b94264869dd7fd15d34c204569b8d2caab9cdcea243ed6c5e8f6b605.jpg)

In PJM, we think poor market design is the main culprit. Most of the $1 5 \%$ increase in household electricity bills in PJM is driven by a widely misunderstood and somewhat obscure mechanism: the BRA capacity auction. The 2025/26 auction increased $9 . 3 \mathrm { x }$ over the prior year, as shown below. Worse: this increase is driven by a “simulation” and doesn’t re�ect actual conditions. Is is largely a function of the demand and supply forecast made by a central planner (PJM), which as we’ll explain, has a history of huge miscalculations.

![](images/bc0aa5bd93e0e4feae74a293c6b010dd435ec9c2b98ebf4234250e6f8bdec57a.jpg)  
Source: PJM BRA Report

Many are �nger-pointing at the surge in AI datacenters, and it is understandable. The PJM area is at the forefront of the AI boom, with Google notably training its Gemini model around Columbus Ohio, while Anthropic/Amazon’s “Project Rainier” and Meta’s “Prometheus” in Indiana and Ohio are both in our world’s top 5 largest AI Datacenters. PJM also hosts the world’s largest datacenter hub: Northern Virginia.

Now look at Texas. The state is witnessing an equivalent AI buildout, with OpenAI, Google DeepMind, Anthropic all building massive facilities. Yet power futures in Texas have moved only a few percent in the past year. No 9x spike, no crisis, very di�erent market design.

![](images/e4b5cafe197ae306f8d1cd1c038abd2843e1af9dfb43144143a2717b958100e8.jpg)  
Source: Bloomberg

Let’s dig in. This report focuses on ERCOT and PJM since they’re the two largest

energy markets in the country, and are epicenters of the AI revolution. We’ll dig into their respective market design, explain how they’ve reacted to booming AI Datacenter load growth, and how that will �ow to households.

Then, behind paywall, we discuss the supply chain implications. We believe that market constraints are dramatically shi�ing and many are missing it. This shi� impacts major AI winners such as IPPs (Vistra, Constellation, Talen..), equipment suppliers, datacenter developers like cryptominers.

For institutions looking for deeper analysis, subscribe to our Energy Model and Datacenter Industry Model. The latter tracks and forecasts quarter-by-quarter, 2017-2032, over 5,000 individual facilities and their electrical capacity. The Energy Model builds an energy supply & demand analysis on top of it, by tracking and forecasting operations for every single power plant in the US, estimating their true ELCC, analyzing interconnection queue dynamics, and matching against our datacenter demand-side data.

Let’s start with a brief explainer of what “capacity” actually is, how it �ows to your monthly bill, and then dig further into market designs.

This report is a collaboration between SemiAnalysis and Archer Daniels Midland Investor Services (ADMIS), a leading futures brokerage and clearing �rm.

# Capacity: paying for power plants to sit idle $9 5 \%$ of the time

At a high level, a monthly household electric bill is driven by the following charges:

• Energy: In deregulated territories (including PJM’s 13 states, and ERCOT/Texas), this is a function of wholesale prices, i.e. real-time supply and demand for electricity.   
• Capacity: This charge doesn’t exist in ERCOT but matters in PJM. It is a function of supply & demand for capacity, i.e. power that will only turn on a few hours per year, at necessary peak events. In PJM, this charge is de�ned annually via a large auction.   
• Transmission & Distribution (T&D): the charges for the electrical distribution network.

This remains a highly regulated area. T&D providers typically earn a predetermined, regulated Return on Equity. As such, utilization rate of transmission & distribution assets can impact consumer power prices. We will not dive into this in this report – we’ll leave that for a future deep dive.

• Others: taxes, retail adders, ancillary services, etc. We will not dive into this, as it varies based on location.

![](images/3969cda63b174d10275894c525ddd5dc9ca06ee2e9423b631695eca65f74498e.jpg)

![](images/ada5e8148f95c68e019f81316c68245f74e0c7053f16edff332e9aa18ef25880.jpg)  
Source: SemiAnalysis estimates, EIA

The purpose of capacity markets is to ensure households and businesses always have the electricity they need, including on peak summer or winter days. For context, on a single day, the electric load of New York City alone can vary by 2 gigawatts (GW), against a daily peak of 6-8 GW. During a heat wave, this same city can draw 10 GW of electricity as everyone runs their air conditioning at once.

In PJM, to ensure we have capacity when it’s needed, we pay power plant owners to maintain their assets on standby for ${ > } 9 5 \%$ of the year. The price paid is determined by a forward auction, run once per year. That price is then spread across all electricity customers in the region. And that price went up by 9.3x in the 2025/26 delivery period, as detailed below.

ERCOT, on the other hand, is an “energy-only” market, with no separate capacity auction. Real-time pricing signals determine “scarcity” and incentivizes power plants to solve the issue. There are a few technicalities we detail later in the report, but the fundamental di�erence is the absence of a centralized annual capacity auction, instead using real-time market forces.

# PJM: The $\$ 16$ Billion Simulation

The core issue with the capacity market design is that it is directly impacted by the supply & demand forecast of a central planner, PJM. Any forecasting error can lead to billions of dollars of unwarranted spending. In the 2025-26 auction, that spending sums up to $\$ 16$ billion, spread across every single resident and business in the PJM area.

# How the Base Residual Auction Works

PJM pays for system capacity with the aforementioned forward capacity market, called the Base Residual Auction (BRA). This is a yearly auction ran two years ahead of time: for example, PJM’s 2027/28 capacity needs were auctioned at the end of 2025.

Unlike wholesale energy markets that trade in $\$ 100\mathrm { h }$ (i.e. electrons consumed in a given hour), the BRA trades in $\$ 1$ MW-day (i.e. peak power provisioned in a given day). PJM’s demand forecast determines how many megawatts of generators, batteries, and other resources it needs to meet its maximum projected electric load (plus a reserve margin), then runs the auction to discover how much that capacity will cost. Customers ultimately pay for everything on the grid, so when prices in this capacity auction spike, that spike reaches household electric bills.

Until recently, the BRA delivered on its promise. Summer 2025 was brutally hot in PJM, with June 23 and 24 setting records as the 3rd- and 4th-highest peak days in PJM history. The lights did not go out, because there was enough generation capacity to

meet the load.

But that reliability now comes at an extraordinary price. Between June 2024 and May 2025 (the 2024/25 service period), capacity cost $\$ 29$ /MW-day. For the current 2025/26 service period, capacity jumped 9.3x to $\$ 270$ /MW-day, with select locations seeing prices closer to $\$ 450$ /MW-day. The subsequent 2026/27 and 2027/28 auctions continued clearing at record prices. It was widely believed that the price would be even higher, but the federal regulator imposed a price cap of $\$ 329$ /MW-day. The most recent auction, December $1 7 ^ { \mathrm { t h } }$ , 2025, hit the price cap for the second straight year.

![](images/0223fad0ea96ee272a29ec481a96cbc792ba294c93bd316b8efc46fe86224bd6.jpg)  
Source: PJM BRA Report

PJM blamed “runaway” power costs on both extreme weather and hyperscaler datacenter & AI power demand, and that narrative trickled into mainstream news. But that explanation obscures PJM’s own responsibility, because capacity prices are set more than a year ahead of time, based on a simulated model designed by PJM.

# The Simulation Under the Hood

Capacity prices are based on an arti�cial supply-demand curve known internally as the Variable Resource Requirement (VRR) curve. The VRR curve is built on PJM’s internal forecast model, not on what the market thinks will happen. The projected increase in datacenter load shi�ed the clearing price on this curve, driving up prices independent of any public bid process.

# Example Supply-Demand ("vRR") Curve

![](images/5ab8af62fefc83491e1db39359b1cf67ab5583f1aa2c9a887eb50bedbc3f5a49.jpg)

However, the VRR curve is constructed from a web of assumptions, many of which depend on non-public models and proprietary data. Even modest changes in forecasted load can trigger large swings in clearing prices. The capacity market’s extreme sensitivity to forecast inputs means that getting the datacenter load number wrong by even a few gigawatts produces a catastrophic result: changing the curve’s shape near the clearing point, and ramping prices.

# Datacenters blamed as the culprit for surging capacity prices

PJM’s Internal Market Monitor (IMM) -- an independent monitoring entity required by the Federal Energy Regulatory Commission (FERC) -- ran alternate simulations of the 2025/26 market, o�ering rare visibility into PJM’s otherwise-opaque methodology. According to the market monitor, datacenters should be blamed:

• Removing all datacenters from the forecast reduced PJM peak load by 7,927 MW, resulting in a $\$ 9.33$ billion reduction of total capacity payments -- a $6 4 \%$ reduction versus the actual price.   
• Keeping only already-energized datacenters reduced peak load by 4,654 MW, resulting in a $\$ 7.74$ billion reduction -- a $5 3 \%$ cut from the actual price. For the 2026/27 auction parameters with an unrestricted VRR curve, the IMM estimated ~11,993 MW of combined datacenter load.

According to the IMM’s analysis, incremental datacenter load growth alone explains roughly a doubling in capacity costs versus a hypothetical grid without that load. The IMM attributes ~7.9 GW of additional datacenter demand in 2025/26 and ~12 GW in 2026/27. No other factor came close.

But all of these simulations obscure a deeper issue: the main auction that drives electric rates is also based on a simulation. The VRR curve is an arti�cial supplydemand curve based on a forecast that PJM made for themselves. If that forecast is inaccurate, those inaccuracies skew the entire capacity market.

And we believe the forecast is inaccurate. Our methodology tracks precise construction timelines of every single datacenter in the PJM area and shows PJM’s forecast is likely too optimistic. This is not due to a lack of demand, rather it’s due to datacenter construction delays (as highlighted in our Industrials Model), to GPU production and assembly delays (as explained in our Accelerator Model), and other supply chain issues. New hardware platforms are o�en buggy at �rst and longer-thanusual to turn on at full capacity.

![](images/0ddfb8c8e08b05e6ba5d4fe7cddb61f19a95477beed805e773bf92731f2b4e6a.jpg)

![](images/ce550c6015f7a38649e660999d0d55225a5caaedf14e14fa5d5dd31534541d52.jpg)  
Source: SemiAnalysis Datacenter Model, PJM

We show below a great example of this. PJM’s own data shows an inability to forecast even one year out. In 2024, the datacenter load forecast was cut by 800MW versus the 2023 load forecast. In 2025, it happened again: the datacenter load forecast was cut by 1.1GW versus what had been forecasted just a year ago, in 2024 !

Table 3 Large load adjustments for 2022 through 2026 as reported in the recent load forecast reports   

<table><tr><td rowspan="2">Report</td><td colspan="5">Large Load (MW)</td></tr><tr><td>2022</td><td>2023</td><td>2024</td><td>2025</td><td>2026</td></tr><tr><td>2022 Load Forecast (Adjustments)</td><td>897</td><td>1,643</td><td>2,344</td><td>3,061</td><td>3,885</td></tr><tr><td>2023 Load Forecast (Adjustments Above Embedded)</td><td></td><td>2,231</td><td>3,393</td><td>4,654</td><td>6,594</td></tr><tr><td>2024 Load Forecast (Adjustments Above Embedded)</td><td></td><td></td><td>2,664</td><td>4,673</td><td>7,557</td></tr><tr><td>2025 Load Forecast (Adjustments Above Embedded)</td><td></td><td></td><td></td><td>3,591</td><td>8,453</td></tr></table>

Source: PJM, Monitoring Analytics

# Forward Energy Prices Tell a Different Story

The energy market in PJM remains closer to a real market, with supply and demand balances that return a moving price per MWh of electricity. These prices spike during heat waves, fall during mild weather, and use distributed market actors to track gas prices, transmission congestion, and renewable output -- like a market should.

PJM Western Hub forward prices -- the most liquid benchmark for energy traders’ view of the future -- have increased $12 - 2 0 \%$ in the 2028 and 2030 windows, with the 2026 window jumping somewhat higher. These are meaningful increases, but nothing resembling the 9.3x explosion in the capacity market. PJM’s simulation-heavy capacity construct is producing a price shock that the forward energy market does not validate. Traders, using real money and real risk, are not pricing in the same panic that PJM’s simulated VRR curve produced.

![](images/8ac17da4b18314999b46880ef199f7f1f4f10a22c926bc017719b4a47d746e7f.jpg)

# PJM’s supply-side forecast is also simulated

PJM’s forecast and methodology are also impacting the supply side of the forecast. A year before the AI Datacenter boom, issues had already begun to rise. As shown below, total o�ered capacity has been reduced by ${ \sim } 3 5 G W$ in just four years. Where did that supply go?

![](images/c9a7367872e02e000b4d167a3f9bd3d4054ceb9098e25ac85363b9e24761792e.jpg)  
Source: PJM

As shown below, while coal retirements were the biggest drivers, PJM also introduced major methodology changes that caused close to 20GW of supply to disappear. A methodology change on how PJM accounts for natural gas power plants made 14GW disappear overnight.

![](images/2998e301404a7539a1b45363a1f77aeaa1c57d36f84837c7dd346b0068381bae.jpg)  
Source: PJM

# How Capacity Prices Hit Household Bills

The 2026/27 Base Residual Auction (BRA) clearing price of $\$ 329/8W$ -day represents a tangible cost increase for every load in PJM. These costs are ultimately recovered through retail rates, appearing as higher capacity charges for utilities, suppliers, and large customers. In total, the auction translates to approximately $\$ 16$ billion in total capacity payments, or roughly $\$ 120,000$ per MW.

To estimate the impact on retail bills, we need the following datapoints:

· Average power consumption per household: in PJM, that’s 880 kWh per month.   
· “Load factor”, i.e. average usage to peak usage. Empirical data shows $40 \%$ as a common value.   
· Capacity prices: at $\$ 329$ /MW-day, we can divide this by the number of hours per day, and apply the 0.4 load factor, to get $\$ 34$ MWh (or 3.4c/kWh).

Multiplying 3.4 by the monthly consumption (880 kWh) gets us a $\$ 29.9$ monthly payment. Given the auction has already been cleared, we have near-certainty that households will pay $\$ 25-30$ more per month than two years ago!

![](images/33869d17a6f218aceb047e9bc25dc98a57340a8eb25a5c1496fea876499feba7.jpg)  
Source: SemiAnalysis Energy Model, PJM, Monitoring Analytics

Let’s now turn our attention to Texas, to see how power prices have responded to the massive AI Datacenter surge.

# ERCOT: Same Load Growth, No Price Shock

The Electric Reliability Council of Texas (ERCOT) is a much simpler market to understand. It runs a uni�ed market mechanism balancing supply and demand based on real-time prices. ERCOT does not have two separate markets, and does not make forecasts that impacts directly market needs.

# Scarcity Pricing Instead of a Capacity Auction

Instead of a capacity market driven by a once-a-year auction, ERCOT uses a real-time scarcity price adder based on an Operating Reserve Demand Curve (ORDC). When the balance between electric supply and demand gets too tight -- when everyone’s air conditioner runs at the same time -- the real-time energy price spikes, from normal prices of $\$ 10-50/\mathrm { M W h }$ to a cap of $\$ 5,000/0$ , with additional adders in transmissionconstrained areas.

![](images/e0f8249865915f83c347e08d81632c56ac788d558ef0f8edf2adeb0d4e6808f1.jpg)

![](images/eb0654b072ec3e4e246d2f5c814c99e7c3e14c55ddcd3cb4afeda431f588f9f9.jpg)

This scarcity-price structure allows capacity resources that run fewer than 100 hours per year (gas peaker plants, batteries, etc) to pay for themselves, because that handful of run-hours can still be worth millions of dollars in annual revenue to a 50 MW power plant or battery system.

Said di�erently: in PJM, the central operator has the responsibility to analyze the system, determine capacity needs, and guarantees payment to power plant owners to provide capacity. In ERCOT, there’s no guarantee and it falls on the asset owners to make analysis and use their judgement on whether the market has enough capacity or not. Real-time pricing signals are a proof of market constraints.

# ERCOT’s Demand Forecast: Extraordinary -- and Largely Ignored

This di�erence is particularly interesting as ERCOT also provides demand forecasts. And the outlook is staggering. The 2025 Long-Term Load Forecast, released April 2025, identi�ed datacenters as the single largest driver of incremental peak growth. Based partly on attestation from Texas transmission service providers, ERCOT projected 77.9 GW of potential datacenter load by 2030 -- more than double the 29.6 GW in the prior year’s outlook, an unprecedented one-year revision.

![](images/012d3457363b82d1ca60711090362d1f164619b124d051ce7672fce1326f8df9.jpg)  
Source: ERCOT

Taken at face value, that forecast implies a structural demand shock on the order of an entire new ERCOT system layered on top of today’s load curve. In reality, no one believed in these numbers, and the market largely ignored them.

Even ERCOT recognized that their forecast was not realized and changed course. In the May 2025 Capacity, Demand and Reserves report, they applied a deliberate haircut: generic requests were discounted to $4 9 . 8 \%$ , o�cer-attested requests to $5 5 . 4 \%$ , and all

in-service dates pushed back by 180 days. ERCOT’s internal grid analysts e�ectively said they would not plan for $100 \%$ of what developers claim until shovels actually move.

![](images/85bc28a3b6da2c0c1570b3ab108655fad42a2e44335646fdaa59ae3d6ff15a83.jpg)  
Source: ERCOT

But the di�erence here is that ERCOT’s load forecasts and interconnection queue constraints do not directly drive electricity prices. PJM’s forecasts drive a simulated supply-demand curve, which in turn directly determines the bounds of what system capacity can cost. ERCOT uses its demand forecasts to guide system planning, transmission expansion, and resource adequacy studies -- not as a direct pricing input. ERCOT’s approach embeds skepticism that �lters speculative demand before it can in�uence market outcomes.

# More Datacenter Load, Less Scarcity

The physical system con�rms ERCOT’s approach is working. The grid has already experienced record-breaking peaks of over 90 GW in summer 2024 and a spring record of 78.4 GW in May 2025. Hyperscaler demand growth in Texas is already enormous, and there have been no brownouts since.

The prices that energy traders see have not gone to the moon either. Forward prices -- particularly 2026, 2028, and 2030 contracts -- have increased $1 1 - 1 7 \%$ in the past year, a notable increase and roughly similar to that of PJM, but no 9x surge in capacity prices.

![](images/fad04417a700b903cf3b80fb878df5d11befeff9992bf9fb429901e3b00f24fb.jpg)

The 2024 Biennial ORDC Report explains that more online reserves were available than in prior cycles, allowing for steady, calm growth. Solar, wind, batteries, and fossil fuel peakers all came online in su�cient volume to cushion the system. The measurable e�ect was that the number of hours with scarcity pricing and the total spend on scarcity pricing fell relative to previous years. Energy is now less scarce in ERCOT territory despite the increase in electric demand. It takes more incremental gigawatts of demand to push the system into true scarcity conditions than it did even two years ago. In their public messaging, ERCOT’s concerns about datacenter growth leave out resource scarcity worries.

![](images/2c8d6a906df56c71b24580742ad0e0e8f89b160ff8b2e77096a79ce01b19d910.jpg)

Source: ERCOT, SemiAnalysis annotation

The forward wholesale price curve tells us that traders believe ERCOT can absorb the growth. They are betting on supply expansion, improved reserves, and SB 6

curtailment authority to mitigate scarcity in the long term. That skepticism mirrors ERCOT’s own haircutting of developer submissions. The system operator discounts the raw datacenter claims in its forecast; the market discounts them in its forward prices.

ERCOT also moves much faster: one of its key advantages over PJM is that it only covers one state and is not subject to FERC jurisdiction. On the other hand, PJM has to deal with FERC and with 13 states.

# Winter Storm Fern: Paying for Reliability vs. Delivering It

Winter Storm Fern (January 24-27, 2026) was the �rst real-world stress test of PJM’s record-high 2025/26 capacity prices and of ERCOT’s market discipline under operational pressure.

ERCOT: No Crisis

ERCOT’s grid held through the January freeze. The Weather Watch issued by the grid operator remained precautionary. Demand ran below forecasts, no emergency procedures were triggered, and the system maintained adequate reserves. Beyond the standard poles-and-wires outages common to winter storms, the Texas grid faced no problems.

This was the proof that Texas had learned its lesson from the disastrous Winter Storm Uri. The post-Uri reforms -- mandatory winterization of gas production and generation facilities, improved coordination between gas and electric systems, and strengthened operational protocols -- proved e�ective under real conditions

Real-time prices in ERCOT peaked around $300/MWh.

# PJM: $270/MW-Day Bought a 21 GW Failure

PJM’s grid fared dramatically worse. Despite capacity markets having already priced in datacenter load risk through record-high clearing prices, the grid lost approximately 21 GW of generation capacity -- $1 5 \%$ of the �eet that cleared in the auction -- to frozen equipment and fuel delivery failures.

The Department of Energy was forced to issue emergency orders under Section 202(c) of the Federal Power Act, authorizing grid operators to bypass environmental limits and access roughly 35 GW of backup generation capacity at datacenters and industrial sites nationwide -- capacity that would have been ineligible for the BRA.

Real-time electricity prices re�ected the operational stress. PJM averaged $\$ 700$ /MWh system-wide, with Virginia’s datacenter-heavy Dominion zone spiking to $\$ 1,800/\mathrm { M W h }$ .

That also demonstrates another failure of PJM’s capacity market. In PJM, plants get paid no matter what, even if they fail when needed. In ERCOT, power plants only generate signi�cant revenue during tight reserve margins when they actually generate and deliver to the grid — so they have a strong reason to keep equipment working in cold weather.

# What the Storm Revealed

The storm exposed the fundamental disconnect in PJM’s capacity market. High capacity prices had been driven by forecasts of datacenter load growth -- a risk that did materialize. But the actual operational failures came from inadequate winterization and fuel infrastructure vulnerabilities that the capacity market had not incentivized addressing. PJM’s 9.3x capacity price increase was supposed to buy reliability. It did not.

ERCOT had not priced speculative datacenter growth into elevated capacity charges, yet its mandatory operational reforms delivered grid stability when tested. Lower cost, better outcome.

The 35 GW of datacenter backup generation identi�ed by DOE during the storm also demonstrated something important: datacenters can function as grid resources when properly integrated. While ERCOT managed the storm without requiring activation of these backup resources, their availability represented a signi�cant reliability bu�er that neither market had systematically priced into forward planning. This is an untapped asset class that both regulators and investors should be watching.

# What Comes Next

# The Political Fallout Is Already Here

PJM’s simulation-driven pricing has made the capacity market a political target. A�er the 2025/26 auction spike, Pennsylvania Governor Josh Shapiro �led a FERC complaint alleging the BRA rules were unjust. A FERC-approved settlement imposed a tighter price cap — a temporary collar for the 2026/27 and 2027/28 delivery years. This is why the 2027/28 auction cleared at nearly the same price as the prior year.

But the cap didn’t �x the underlying mechanism. The VRR curve, the demand forecast methodology, all remain unchanged. The bandaid also created a new problem: a reserve margin below PJM’s own reliability targets. The grid still performs and maintains a reserve margin, but the margin is shrinking, and the capacity market’s ability to attract new generation investment is now compromised by regulatory uncertainty over future price caps.

Attempts have been made to change the PJM’s structures, but regulations and considerations are �erce. PJM’s attempt to introduce Non-Capacity-Backed Load (NCBL) rules — essentially a mechanism to curtail large loads that haven’t secured their own capacity — was uniformly condemned by stakeholders and withdrawn. FERC’s Advance Notice of Proposed Rulemaking (ANOPR) on large loads and datacenters signals increased federal scrutiny, but all in all, any rulemaking from FERC will take years and face legal challenges.

# The Regulatory Asymmetry

ERCOT can move faster because its regulatory structure is simpler. ERCOT’s service territory is entirely within Texas, so the Texas legislature and Public Utility Commission regulate it directly. SB 6 was passed, signed, and operational within a single legislative session. PJM’s service territory spans 13 states and the District of Columbia, and its regulatory authority comes from FERC. Replicating anything like SB 6’s curtailment authority would require FERC approval and potentially federal legislation, taking years instead of months.

This structural asymmetry is durable and investable. ERCOT will continue to be able to adapt its market rules and operational requirements faster than PJM can reform its capacity construct. For hyperscalers making 10-year site-selection decisions, this regulatory agility matters as much as the current price di�erential.

# Winners & losers and the shifting market bottlenecks

This takes us to the next section: winners and losers. A key issue in PJM’s forecast is their inability to see the big picture. Below, we discuss the shi�ing constraints, what it means for equipment vendors of onsite gas solutions like GEV, CAT and Bloom Energy, equipment suppliers like Vertiv, IPPs like Vistra and Talen, and datacenter developers & cryptominers.

Paid subscribers can scroll down below the disclaimers to access the rest of the report.

# Disclaimers

# SemiAnalysis Disclaimer

Analyst Certi�cations and Independence of Research.

Each of the analysts whose names appear in this report hereby certify that all the views expressed in this Report accurately re�ect our personal views about any and all of the subject securities or issuers and that no part of our compensation was, is, or will be, directly or indirectly, related to the speci�c recommendations or views of in this Report.

SemiAnalysis LLC (the “Company”) is an independent equity research provider. The Company is not a member of the FINRA or the SIPC and is not a registered broker dealer or investment adviser. SemiAnalysis has no other regulated or unregulated business activities which con�ict with its provision of independent research.

# Limitation of Research and Information.

This Report has been prepared for distribution to only quali�ed institutional or professional clients of SemiAnalysis LLC. The contents of this Report represent the views, opinions, and analyses of its authors. The information contained herein does not constitute �nancial, legal, tax or any other advice. All third-party data presented herein were obtained from publicly available sources which are believed to be reliable; however, the Company makes no warranty, express or implied, concerning the accuracy or completeness of such information. In no event shall the Company be responsible or liable for the correctness of, or update to, any such material or for any damage or lost opportunities resulting from use of this data.

Nothing contained in this Report or any distribution by the Company should be construed as any o�er to sell, or any solicitation of an o�er to buy, any security or investment. Any research or other material received should not be construed as individualized investment advice. Investment decisions should be made as part of an overall portfolio strategy and you should consult with a professional �nancial advisor, legal and tax advisor prior to making any investment decision.

SemiAnalysis LLC shall not be liable for any direct or indirect, incidental or consequential loss or damage (including loss of pro�ts, revenue or goodwill) arising from any investment decisions based on information or research obtained from SemiAnalysis LLC.

# Reproduction and Distribution Strictly Prohibited.

No user of this Report may reproduce, modify, copy, distribute, sell, resell, transmit, transfer, license, assign or publish the Report itself or any information contained therein. Notwithstanding the foregoing, clients with access to working models are permitted to alter or modify the information contained therein, provided that it is solely for such client’s own use. This Report is not intended to be available or distributed for any purpose that would be deemed unlawful or otherwise prohibited by any local, state, national or international laws or regulations or would otherwise subject the Company to registration or regulation of any kind within such jurisdiction.

Copyrights, Trademarks, Intellectual Property.

SemiAnalysis LLC, and any logos or marks included in this Report are proprietary materials. The use of such terms and logos and marks without the express written consent of SemiAnalysis LLC is strictly prohibited. The copyright in the pages or in the screens of the Report, and in the information and material therein, is proprietary material owned by SemiAnalysis LLC unless otherwise indicated. The unauthorized use of any material on this Report may violate numerous statutes, regulations and laws, including, but not limited to, copyright, trademark, trade secret or patent laws.

# ADMIS Disclaimer

The data, comments and/or opinions contained herein are provided solely for informational purposes by ADM Investor Services, Inc. (”ADMIS”) and in no way should be construed to be data, comments or opinions of the Archer Daniels Midland Company. This report includes information from sources believed to be reliable and accurate as of the date of this publication, but no independent veri�cation has been made and we do not guarantee its accuracy or completeness. Opinions expressed are subject to change without notice. This report should not be construed as a request to engage in any transaction involving the purchase or sale of a futures contract and/or commodity option thereon. The risk of loss in trading futures contracts or commodity options can be substantial, and investors should carefully consider the inherent risks of such an investment in light of their �nancial condition. Any reproduction or retransmission of this report without the express written consent of ADMIS is strictly prohibited. Again, the data, comments and/or opinions contained herein are provided by ADMIS and NOT the Archer Daniels Midland Company. Copyright (c) ADM Investor Services, Inc.

# Sources & References:

1. Semianalysis Datacenter Industry Model   
2. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auctioninfo/2025-2026/2025-2026-base-residual-auction-report.pdf   
3. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auctioninfo/2026-2027/2026-2027-bra-report.pdf   
4. https://insidelines.pjm.com/maintaining-grid-reliability-through-highest-peaks-ina-decade/   
5. https://www.monitoringanalytics.com/reports/reports/2025/ IMM_Analysis_of_the_20252026_RPM_Base_Residual_Auction_Part_G_20250603_Rev ised.pdf   
6. https://www.pa.gov/governor/newsroom/2025-press-releases/gov-shapiro-s-legalaction-again-averts-historic-price-spike-acr   
7. https://www.ercot.com/�les/docs/2025/04/29/Long-term-Load-Forecast-RPG.pdf   
8. https://www.ercot.com/�les/docs/2025/05/15/ CapacityDemandandReservesReport_May2025.pdf

9. https://www.ercot.com/�les/docs/2025/06/17/ERCOT-Monthly-Operational-Overview-May-2025.pdf   
10. https://www.ercot.com/�les/docs/2024/10/31/2024-biennial-ercot-report-on-theordc-20241031.pdf   
11. https://www.bakerbotts.com/thought-leadership/publications/2025/july/texassenate-bill-6-understanding-the-impacts-to-large-loads-and-co-located-generation   
12. https://www.spglobal.com/commodity-insights/en/news-research/latest-news/ electric-power/042325-outlook-2025-texas-summer-power-prices-may-top-2024-levelson-weather-strong-gas   
13. https://www.rtoinsider.com/121911-pjm-capacity-auction-clears-max-price-fallsshort-reliability-requirement/   
14. https://elibrary.ferc.gov/eLibrary/docinfo?accession_number=20241230-5225   
15. https://www.reuters.com/business/energy/power-prices-surge-winter-storm-spikesdemand-us-data-center-alley-2026-01-25/   
16. https://www.usnews.com/news/top-news/articles/2026-01-25/power-prices-surge-aswinter-storm-spikes-demand-in-us-data-center-alley   
17. https://www.ercot.com/�les/docs/2026/01/28/ERCOT-Post-Event-Report-Winter-Storm-Fern.pdf   
18. https://www.utilitydive.com/news/doe-issues-emergency-orders-for-texas-newengland-and-pjm-markets-Fern-reliability/810464/   
19. https://www.publicpower.org/periodical/article/department-energy-asks-gridoperators-be-prepared-make-backup-generation-resources-available-needed

Since mid-2025, our Datacenter Industry Model has shown a huge �ip in market constraints. While energy used to be the core bottleneck, we are now seeing more “serious” datacenter supply in 2027 than actual demand for AI and non-AI compute.

![](images/023ec12d36320bf06817c8a801aed9ce69c62272a4e3b0d4c96e0ca7fbc16a99.jpg)  
Source: SemiAnalysis Datacenter Industry Model

The rise of onsite gas has dramatically alleviated the energy constraints. Over a month ago, we explained that the market is already seeing 12 di�erent equipment manufacturers with >400MW orders. Our updated count now shows 15 and we are at

many Gigawatts or plans. Find out who and how much on what sites in our model. Diesel generator manufacturers are now all-in on onsite gas, as they understand their core market is seeing its “attach rate” (average MW of diesel backup per MW of Datacenter Capacity) go down very fast. That adds over 10GW of manufacturing capacity to the overall onsite gas market.

#

Of the 8787 MW that have received Approval to Energize, ERCOT has observed a nonsimultaneous monthly peak consumption of 3349 MW in January 2026 which is a slight decrease since December2025.

-This is calculated as the sum of the maximum value for each individual load per month   
-This value represents how much approved load ERcOT believes is now operational

![](images/88a03a1751f1570c9d6588d822a07ab74952816dffe28377165680e838dcc2a9.jpg)

PUBLIC

![](images/4c171ab58dc3bb818f6bc91ccf3f4a7f879f8ecda94725643f99805309c71fc0.jpg)

Source: ERCOT

The constraint is also shi�ing from energy to construction. Data from ERCOT shows that “approved to energize” campuses are not even using their full draw – typically because their substation is built and grid-connected, but the building or the racks are not �nalized yet. Calling out datacenter delays is one of our new favorite activities in the Datacenter Model, we’ve been very successful so far (most notably calling out Microso� delays �rst, Coreweave before Q3 earnings, Oracle, and Nebius too, and we have already identi�ed many other facilities that will be subject to delays that aren’t yet appreciated by the market.

All of this means that many utility forecasts in 2027 and beyond are overstated. Even if utilities claim their forecasts are backed by ESAs and LOAs and backed by “�nancial commitments”, they don’t understand that these commitments are irrelevant to hyperscalers. Even at $\$ 100 k/\mathrm { M W }$ (high end of these commitments), it’s over $1 0 0 \mathrm { x }$ lower to building a datacenter shell and $3 0 0 \mathrm { x }$ lower than building an Nvidia cluster.

As our recent institutional-only article “Nvidia as the Central Bank of AI” called out, hyperscalers are using power to squeeze out other players from the market and force adoption of their custom chips. This is causing large-scale double-ordering on the grid side and leading many utilities to overstate their forecasts.

Lastly, in 2027, we see the overall constraint shi�ing from power to silicon. The industry cannot procure enough memory and logic and more shortages are ahead.

As such, we think energy constraints are now alleviating, which means downside risk for IPPs, overexposed to core grid constraints.

![](images/214f03da703db0bb1fe2d64ab2e78543caff43eac17338dd4b2712beef497107.jpg)  
Source: SemiAnalysis Memory Model

For cryptominers and datacenter developers, this means more competition. Grid power remains premium, but the delivery timeline is o�en unreliable. For example, any MW promised in PJM in 2027/28 faces signi�cant uncertainty. Certainty on the timeline is crucial and that makes onsite generation the preferred option. In fact, we see behind the meter reaching $5 5 0 \%$ of new datacenter MWs in 2028 in the US. However, truly secured grid power is premium and very likely to be sold. The best-case scenario is a substation already built and energized, making existing Bitcoin mining assets attractive.

![](images/bb842c2d50150662e978a9ca88d7a2b148f8f1f80ff52c9a9d1f67a496cb6871.jpg)

84 Likes · 11 Restacks

Previous

# Discussion about this post

Comments Restacks

![](images/f6952b9717b30e1f2dad58b9e29a1b7b55b315c65a4f985e01cded4cb8430df2.jpg)

Write a comment...