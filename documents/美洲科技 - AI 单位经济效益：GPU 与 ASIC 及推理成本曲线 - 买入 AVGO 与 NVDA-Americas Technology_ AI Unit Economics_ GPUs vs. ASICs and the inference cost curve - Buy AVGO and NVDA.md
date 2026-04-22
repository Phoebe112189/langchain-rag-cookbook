AMERICAS TECHNOLOGY

# AI Unit Economics: GPUs vs. ASICs and the inference cost curve – Buy AVGO and NVDA

In response to investor questions on the GPUs vs. ASIC debate, we have attempted to quantify performance/cost dynamics by building an "inference cost curve" to compare solutions from different chip vendors and their competitiveness over time. We share our thoughts on the ongoing debate around competition between merchant solutions (Nvidia & AMD) and custom ASIC solutions (TPU & Trainium), and lay out four potential future scenarios for the evolution of AI.

Our analysis suggests that Google/Broadcom's TPU is rapidly closing the gap with Nvidia's GPU solutions on compute cost performance, while Trainium and AMD are lagging. Our analysis suggests a  $\sim 70\%$  reduction in cost per token from TPU v6 to TPU v7, on par/slightly better with Nvidia's GB200 NVL72 in terms of absolute cost. However, we believe Nvidia remains ahead on "time to market," and its CUDA software remains a key moat for enterprise customers. In comparison, we estimate Amazon's Trainium and AMD solutions have delivered  $\sim 30\%$  cost reduction and lag Nvidia and Google solutions on absolute cost. In late 2026, we expect AMD's rack level solutions to be more competitive with Nvidia's Rubin and Google's TPU in terms of compute performance. Since AWS re:Invent, our checks suggest that Trainium 3&4 may offer stronger performance that rectifies some of Trainium 2's challenges - and we will continue to monitor developments on this front.

We view advancements in networking, memory and packaging technologies as critical to driving further cost reductions going forward. With compute dies already at reticle limits, we believe continued cost reductions will be driven by advancements in networking, memory and packaging technologies.

Caveat: Our analysis is based on a snapshot in time of today's compute performance and does not fully contemplate software optimization or uptlfs from networking, memory and packaging advancements. Our methodology is focused on accelerator compute performance and does not fully contemplate performance uplift from new networking, memory or packaging.

We continue to prefer Broadcom and Nvidia within the compute ecosystem, as we view them as tied to the most sustainable elements of AI CapEx and as the biggest beneficiaries of advancements in networking technologies. We could be more constructive on AMD if we see on-time OpenAI deployments driving fundamentals in 2H26 and/or see new hyperscaler customer wins.

James Schneider, Ph.D.

+1(212)357-2929

jim.schneider@gs.com

Goldman Sachs & Co. LLC

Eric Sheridan

+1(917)343-8683

eric.sheridan@gs.com

Goldman Sachs & Co. LLC

Gabriela Borges, CFA

+1(212)902-7839

gabriela.borges@gs.com

Goldman Sachs & Co. LLC

Anmol Makkar

+1(212)357-1366

anmol.makkar@gs.com

Goldman Sachs & Co. LLC

Luya You

+1(212)902-5297 | luya.you@gs.com

Goldman Sachs & Co. LLC

Lal Kablan

+1(212)357-8793 | lal.kablam@gs.com

Goldman Sachs & Co. Ltd

# AI Economics Our thoughts on the GPU vs. ASIC debate

Exhibit 1: Inference cost per million tokens ($)  
![](images/4267d6eaebc192c9847e9f4ea1d8a6e408ac08a5f84862202cf0ecc3cadfd980.jpg)  
Source: Company data, Goldman Sachs Global Investment Research

The Bottom Line: We believe Google's TPU has made significant inroads on raw compute performance to compete closely with Nvidia's GPUs for inference applications; AMD and Amazon's Trainium currently lag these market leaders. We believe Nvidia retains its time to market advantage - and this, plus its "CUDA moat" should enable it to maintain leadership in the accelerator market for now given its rapid pace of innovation in the near term. We expect Google/Broadcom TPUs to gain share for Google's internal workloads, and for customers (such as Anthropic) who have the internal software talent to develop on TPU/ASIC platforms. Longer term, we see a growing presence of custom ASICs for internal workloads, and expect hypercalers to selectively adapt their internal offerings for use by external customers. As raw compute performance reaches physical limits (and accelerators are already reticle limited), we expect further performance and cost improvements to be driven by innovation across networking, memory, and packaging. We see Nvidia and Broadcom as best positioned to leverage developments in these areas. Nvidia is significantly outspending competitors on R&D, has a strong positioning in networking with its Mellanox business, and has started to also deliver innovations in memory technology with its context memory storage controller offering. Broadcom also continues to lead the market with its best-in-class processor/accelerator solutions plus its industry-leading ethernet networking and SERDES capabilities.

# The key conclusions from our analysis are as follows:

TPUs (from Google/Broadcom) are rapidly closing the gap with Nvidia's merchant solutions based on raw compute cost performance. Our inference cost

curve analysis shows strong generation-to-generation cost reductions for inference applications using Google/Broadcom TPUs (~70% reduction from TPU v6 to TPU v7), bringing the cost per million tokens on par or below Nvidia's solutions (GB200 NVL72). This is directionally consistent with Google's increased usage of TPUs for their internal workloads (including training its Gemini models), and increasing usage at customers with strong software capabilities, most notably at Anthropic (here) which has placed orders worth $21bn with Broadcom (shipments expected in mid-2026).

- Cost reductions are less steep for AMD and Amazon, although we expect AMD's MI455X rack and Trainium 3/4 to potentially be more competitive with Nvidia and Google. Based on our analysis - which is primarily driven by raw compute performance - we believe that AMD and Amazon currently lag behind Nvidia and Google TPUs in terms of both generation-to-generation cost reductions and absolute inference cost. Although these solutions can be further optimized for certain workloads, we view the threat to Nvidia from current AMD and Amazon solutions as relatively low at this stage. On this front, we believe AMD's rack-level solutions could be more cost competitive, with AMD claiming that its rack-level solution will be on par with Nvidia's VR200 for training and inference. Since AWS re:Invent, our checks suggest that Trainium 3&4 may offer stronger performance that rectifies some of Trainium 2's challenges - and we will continue to monitor developments on this front.  
■ Networking, memory and packaging technologies are the new bottlenecks to AI compute - and are increasingly important to drive cost reduction. As compute dies are already pushing reticle limits, we expect advancements in compute-adjacent technologies - namely networking, memory and advanced packaging - to be increasingly critical to deliver performance and lower cost. We have seen many examples of this innovation in adjacent technologies such as (1) introduction of scale-up and scale-across ethernet to increase the system bandwidth and connect more GPUs to act as a single unit; (2) continued integration of High-Bandwidth Memory (HBM) and NAND flash solutions to increase both training and inference performance - as per Nvidia's recent announcement of its context memory storage controller; (3) TSMC's latest Chip-on-Wafer-on-Substrate (CoWoS) technology to integrate two GPU dies in a single package (Nvidia's Blackwell and four GPU dies as is expected for Nvidia's Rubin-Ultra in 2027); (4) increasing densification of rack-level solutions (multiple GPUs acting together with Nvidia, and similar solutions from AMD and ASICs); (5) introduction of co-packaged optics (CPO).  
We expect Nvidia to remain ahead of competitive solutions in the near term as the industry continues to move at a rapid pace. As AI workloads and models continue to move at a rapid pace with more than a few vectors of growth still ahead of us (physical AI being the next industry demand driver in our view), we expect Nvidia to sustain its lead in the accelerator market driven by a combination of innovation across the full datacenter stack (hardware plus software). Although our cost analysis suggests that Google/Broadcom's TPU v7 is on par with GB200 NVL72 on a cost-per-token basis, we note that Nvidia's time to market remains fastest with

an annual product launch cadence - and further performance improvements are expected with GB300 NVL72 (already shipping) and VR200 NVL144 (on track for 2H26 shipments). We believe this edge should help Nvidia to maintain its lead at many key customers, including hyperscalers outside of Google - where ASIC development efforts have progressed more slowly.

Exhibit 2: Nvidia is expected to spend more on OpEx in 2026/27 than its competitors combined  
![](images/1f51aead2063e223d59caaff7b5b09de63d2fb9af4ec0d993c2b933944096ba9.jpg)  
Source: Company data, Goldman Sachs Global Investment Research

Exhibit 3: Despite a much larger base and leadership position in accelerators, Nvidia is growing its OpEx at a much faster pace than its competitors  
![](images/b530a731bbaaa4e0a364b8594a8a400f1de22611203fb70545f6d4b183398eee.jpg)  
Source: Company data, Goldman Sachs Global Investment Research

# We believe structural questions on the sustainability of Nvidia's competitive moat continue to weigh on the stock's multiple. We believe dramatic cost

reduction for inference applications is imperative for broader adoption and long-term profitability of the AI ecosystem. Given ASICs (especially TPUs) are already achieving significant cost reductions and converging toward parity with Nvidia solutions, Nvidia's gross margins remain well ahead of competitors, and hyperscaler CapEx remains elevated with core LLM profitability still elusive, Nvidia's stock multiple is under pressure. For context, NVDA has traded at a  $25\%$  discount to median AI-chip peers over the past two years vs. a  $20\%$  premium over a five-year lookback. For Nvidia's stock to narrow that discount range or trade at a premium again, we believe we would have to see some combination of (1) LLM performance benchmarks of models trained on Blackwell which show a compelling performance step-up (as early as March 2026); (2) meaningfully lower cost per token for Nvidia vs. competing solutions; (3) monetization of AI in enterprise use cases.

Exhibit 4: Nvidia currently trades at a  $\sim 25\%$  discount to median AI chip designer stock, vs 5 year median of  $+20\%$  premium on NTM P/E basis  
AI chip designers include AVGO, AMD and MRVL  
![](images/5925d3be12f823471f80d000c794aeb2004ca893cce6060e7b9690d0676f58fc.jpg)  
Source:FactSet

We are closely watching the AI software development from hyperscalers and AMD. Even as competitors continue to enhance their hardware stacks to drive hardware performance, we believe CUDA and a rich developer ecosystem is a key factor for Nvidia's maintain its competitive edge - as the ability to move workloads to competing solutions remains relatively limited - especially among enterprise customers.  
In the long run, we see GPU vs. ASIC debate developing along one of four potential scenarios. However, we see ASICs benefiting in all these scenarios to varying degrees.

Scenario #1: Limited traction in enterprise and consumer AI. If mass adoption of AI remains limited to a handful of use cases (coding, back-office process automation, etc.), we could see moderating CapEx levels across the industry. Although this would be a broadly negative outcome for both GPU and ASIC solutions, the lack of application evolution would mean faster ASIC adoption in our view.  
Scenario #2: Continuing scaling of consumer AI, but limited traction for enterprise AI. In this scenario, we believe the most important thing from Nvidia's perspective would be its continued dominance in the training market, as workloads could become more static and concentrated among hyperscaler use cases - which we expect would drive more ASIC adoption.  
- Scenario #3: Continuing scaling of consumer AI, and moderate traction for enterprise AI. Similar to scenario #1, the most important thing for Nvidia would be its continued dominance in the training market. However, we would expect Nvidia to benefit from more incremental revenue opportunities (at very strong market share) for enterprise customers.

Scenario #4: Strong scaling of both consumer and enterprise across an increasing set of use cases. In this most bullish scenario, we would expect LLM providers and startups to eventually become profitable while training intensity remains high given the expansion of use cases across multimedia models, physical AI, and other applications. We believe this is most beneficial scenario for Nvidia given its dominance in the training market – and this would further bolster its “time-to-market” and CUDA moat. We also expect ASICs to also benefit as an increasing number of workloads achieve scale, but these would likely gain market share at a slower rate.

# Stock Implications and Estimate Changes

Nvidia (Buy): We expect Nvidia to maintain its competitive lead in the accelerator market in the medium term, as AI models and software continues to evolve at a rapid pace. We expect near-term strength in Nvidia's fundamentals driven by continued demand among hypercalers and non-traditional customers to drive upside to Street estimates. With the stock trading at a discount to peers and our NTM EPS estimate  $18\%$  above VA consensus, we see a positive risk/reward skew and expect the stock to outperform our broader Digital semis complex over the next 12 months. We see hyperscaler earnings in late January and potential Blackwell-trained model releases from xAI and/or OpenAI as near-term catalysts for the stock.

# Price target methodology and risks

We are Buy rated on NVDA. Our 12-month price target of  $250 is based on a 30X P/E multiple applied to our normalized EPS estimate of$ 8.25. Key downside risks include: (1) slowdown in AI infrastructure spending, (2) share erosion due to increased competitive intensity, (3) margin erosion due to increased competition; (4) supply constraints.

Broadcom (Buy, on the CL): As noted above, TPUs have narrowed the gap with Nvidia's GB200 solutions on a cost per token basis, and we expect increasing use of TPUs at Google and increased efforts to broader their usage at external customers. We see Broadcom as a key beneficiary of this trend, coupled with its industry leading ethernet networking capabilities. Following our recent Asia trip (here), we believe the market is underestimating the level of upside to AI Networking for Broadcom and expect positive revisions to Street estimates over the next few quarters. We raise our estimates in this note and given our updated FY26 EPS estimate stand  $6\%$  above VA consensus, we view the recent weakness in the stock as a strong buying opportunity.

Exhibit 5:AVGO-New vs.Old estimates  

<table><tr><td rowspan="2">Financials ($mn, except EPS)</td><td colspan="3">FY2026E</td><td colspan="3">FY2027E</td><td colspan="3">FY2028E</td></tr><tr><td>GS</td><td>Old</td><td>Δ</td><td>GS</td><td>Old</td><td>Δ</td><td>GS</td><td>Old</td><td>Δ</td></tr><tr><td>AI Semis</td><td>52,095</td><td>50,407</td><td>3.3%</td><td>84,048</td><td>81,456</td><td>3.2%</td><td>101,342</td><td>99,572</td><td>1.8%</td></tr><tr><td>Non-AI Semis</td><td>17,247</td><td>17,247</td><td>0.0%</td><td>17,979</td><td>17,979</td><td>0.0%</td><td>18,706</td><td>18,706</td><td>0.0%</td></tr><tr><td>Infrastructure Software</td><td>29,866</td><td>29,866</td><td>0.0%</td><td>31,603</td><td>31,603</td><td>0.0%</td><td>33,204</td><td>33,204</td><td>0.0%</td></tr><tr><td>Total Revenue</td><td>99,208</td><td>97,521</td><td>1.7%</td><td>133,629</td><td>130,863</td><td>2.1%</td><td>153,252</td><td>151,041</td><td>1.5%</td></tr><tr><td>YoY</td><td>55.3%</td><td>52.6%</td><td>+264 bps</td><td>34.7%</td><td>34.4%</td><td>+33 bps</td><td>14.7%</td><td>15.6%</td><td>-92 bps</td></tr><tr><td>Gross Margin (excl. SBC)</td><td>74.2%</td><td>74.1%</td><td>+10 bps</td><td>72.6%</td><td>72.5%</td><td>+16 bps</td><td>72.6%</td><td>72.5%</td><td>+9 bps</td></tr><tr><td>Operating Income (excl. SBC)</td><td>65,154</td><td>63,804</td><td>2.1%</td><td>88,363</td><td>86,246</td><td>2.5%</td><td>102,411</td><td>100,996</td><td>1.4%</td></tr><tr><td>EPS (excl. SBC)</td><td>$10.87</td><td>$10.65</td><td>2.0%</td><td>$15.00</td><td>$14.65</td><td>2.4%</td><td>$17.55</td><td>$17.23</td><td>1.9%</td></tr></table>

Source: Company data, Goldman Sachs Global Investment Research

# Price target methodology and risks

Our 12-month target price of  $450 is based on 38X our normalized EPS estimate of$ 12.00. Key downside risks include: (1) slowdown in AI infrastructure spending, (2) share loss in custom compute franchise, (3) persistent inventory digestion in non-AI; (4) increased competition in VMware.

AMD (Neutral): Our analysis suggests strong generation-to-generation performance improvement with AMD's Helios rack (slated for launch in 2H26), but we await more datapoints on any potential new customer wins, as well as the timing and level of ramp in the OpenAI opportunity. We believe our estimates and the stock are already pricing in on-time deployments from OpenAI, and hence we view current risk/reward as relatively balanced at current levels. We could be more constructive on AMD if we see on time OpenAI deployments driving fundamentals in 2H26 and/or see new hyperscaler customer wins.

# Price target methodology and risks

We are Neutral rated on AMD. Our 12-month target price of  $210 is based on a 30X P/E multiple applied to our normalized EPS estimate of$ 7.00. Key upside risks include: (1) increased traction for AMD GPUs; (2) better-than-expected share trends for x86 architecture in servers; (3) Stronger OpEx leverage. Key downside risks include: (1) lower-than-expected traction for AMD GPUs; (2) lower-than-expected traction in Server CPUs.

Marvell (Neutral): In addition to the lower magnitude of cost reductions for Amazon's Trainium platofrm (which is Marvell's main driver of custom compute revenue), based on our analysis, we believe visibility into the shape of ramp of new custom XPU and XPU attach programs in CY27 remains limited based on currently available datapoints. We could be more constructive on the stock if we see evidence of significant improvements in Amazon's Trainium 3/4 programs.

# Price target methodology and risks

We are Neutral rated on Marvell. Our 12-month target price of  $90 reflects a 27X P/E multiple applied to our normalized EPS of$ 3.40. Key upside risks: (1) stronger-than-expected ramp in custom compute; (2) stronger-than-expected recovery in traditional businesses. Key downside risks: (1) slowdown in overall AI spending; (2) share loss in custom compute.

# Analysis: Our detailed views on the inference cost curve

Bottom line: We have developed an inference cost curve (Exhibit 1) which shows generation-to-generation reduction in inference cost of  $\sim 70\%$  for both Nvidia's GPUs and Google/Broadcom's TPUs. For Amazon's Trainium platform, this reduction is closer to  $\sim 30\%$  per our analysis. For AMD GPUs, it is  $\sim 30\%$  for current solutions (i.e., MI325X to MI355X) - although we expect a significant drop in inference cost ( $\sim 70\%$ ) with the company's Helios rack based on MI455X. We expect these annual reductions to continue in a similar direction driven by innovation across the broad hardware stack by Nvidia, and with TPUs moving to rack-level solutions and offering greater raw compute performance, increased networking efficiency, and relatively lower ASPs.

# Methodology and key assumptions

CapEx costs: We begin our analysis with Nvidia's commentary of 1GW of AI Datacenter CapEx costing about ~$55bn, of which we assume Nvidia's share is ~$30bn, with remaining $25bn in land, shell and other fixed costs. We then assume a full GB200 NVL72 rack ASP of $3mn (here), equating to 10,000 racks in a 1GW Datacenter. We assume rack utilization of 70% (consistent with our industry discussions) and 720 PFLOPs of throughput (here), thereby calculating total annual floating point operations. For the purpose of our analysis, we assume inferencing based on a model with an active parameter count of 2 trillion. We then calculate total annual tokens processed [Tokens = FLOP/Active Parameters/2]. We also assume a depreciation period of four years for Nvidia's hardware and 20 years for land and shell - thereby arriving at an average annualized CapEx cost.

OpEx cost: For power, we assume 132kW per rack of peak TDP for GB200 NVL72 (here), and gross it down by  $30\%$  to be more comparable to real-world usage scenarios. We assume energy cost of  $\$0.1368$ per kWh, and gross up the calculated power cost by 1.4 to adjust for Power Usage Effectiveness (PUE). We also assume other overhead costs as a percentage of power cost. We note that minor changes to our assumption in “other overhead cost” do not change our calculations in any meaningful way.

We replicate this methodology across different SKUs from Nvidia (i.e., VR200 NVL72), AMD (i.e., MI325X, MI355X and MI455X), Google TPUs (v6 and v7) and Amazon Trainium (2 and 3). We use our own ASP assumptions for A100, H100, MI325X and MI355X. We use our own ASP assumptions and maximum TDP assumptions for TPU v6, TPU v7, Trainium2, Trainium3 and MI455X. As a result, we get the inference cost curve in Exhibit 1.

Exhibit 6: Inference cost per million tokens on Nvidia GB200 NVL72  

<table><tr><td>Total rack hours supported annually</td><td>87,600,000</td></tr><tr><td>Rack utilization (%)</td><td>70%</td></tr><tr><td>Effective rack hours</td><td>61,320,000</td></tr><tr><td>Effective rack seconds</td><td>220,752,000,000</td></tr><tr><td>GB200 NVL72 Throughput (FLOPs)</td><td>720,000,000,000,000</td></tr><tr><td>Total Annual Floating Point Operations</td><td>158,941,440,000,000,000,000,000,000</td></tr><tr><td>Active Parameters</td><td>2,000,000,000,000</td></tr><tr><td>Total annual tokens</td><td>39,735,360,000,000,000</td></tr><tr><td>Total cost</td><td></td></tr><tr><td>CapEx cost</td><td>$8,750,000,000</td></tr><tr><td>OpEx cost</td><td></td></tr><tr><td>Power</td><td>$1,550,208,845</td></tr><tr><td>Other</td><td>$465,062,653</td></tr><tr><td>Total</td><td>$10,765,271,498</td></tr><tr><td>Cost per mn tokens</td><td>$0.27</td></tr></table>

Source: Company data, Goldman Sachs Global Investment Research

更多一手调研纪要和海外投行研报数据加V：shuimu2026更多一手调研纪要和海外投行研报数据加V：shuimu2026

# Disclosure Appendix

# Reg AC

We, James Schneider, Ph.D., Eric Sheridan, Gabriela Borges, CFA, Anmol Makkar, Luya You and Lal Kablan, hereby certify that all of the views expressed in this report accurately reflect our personal views about the subject company or companies and its or their securities. We also certify that no part of our compensation was, is or will be, directly or indirectly, related to the specific recommendations or views expressed in this report.

Unless otherwise stated, the individuals listed on the cover page of this report are analysts in Goldman Sachs' Global Investment Research division.

# GS Factor Profile

The Goldman Sachs Factor Profile provides investment context for a stock by comparing key attributes to the market (i.e. our universe of rated stocks) and its sector peers. The four key attributes depicted are: Growth, Financial Returns, Multiple (e.g. valuation) and Integrated (a composite of Growth, Financial Returns and Multiple). Growth, Financial Returns and Multiple are calculated by using normalized ranks for specific metrics for each stock. The normalized ranks for the metrics are then averaged and converted into percentiles for the relevant attribute. The precise calculation of each metric may vary depending on the fiscal year, industry and region, but the standard approach is as follows:

Growth is based on a stock's forward-looking sales growth, EBITDA growth and EPS growth (for financial stocks, only EPS and sales growth), with a higher percentile indicating a higher growth company. Financial Returns is based on a stock's forward-looking ROE, ROCE and CROCI (for financial stocks, only ROE), with a higher percentile indicating a company with higher financial returns. Multiple is based on a stock's forward-looking P/E, P/B, price/dividend (P/D), EV/EBITDA, EV/FCF and EV/Debt Adjusted Cash Flow (DACF) (for financial stocks, only P/E, P/B and P/D), with a higher percentile indicating a stock trading at a higher multiple. The Integrated percentile is calculated as the average of the Growth percentile, Financial Returns percentile and (100% - Multiple percentile).

Financial Returns and Multiple use the Goldman Sachs analyst forecasts at the fiscal year-end at least three quarters in the future. Growth uses inputs for the fiscal year at least seven quarters in the future compared with the year at least three quarters in the future (on a per-share basis for all metrics).

For a more detailed description of how we calculate the GS Factor Profile, please contact your GS representative.

# M&A Rank

Across our global coverage, we examine stocks using an M&A framework, considering both qualitative factors and quantitative factors (which may vary across sectors and regions) to incorporate the potential that certain companies could be acquired. We then assign a M&A rank as a means of scoring companies under our rated coverage from 1 to 3, with 1 representing high  $(30\% -50\%)$  probability of the company becoming an acquisition target, 2 representing medium  $(15\% -30\%)$  probability and 3 representing low  $(0\% -15\%)$  probability. For companies ranked 1 or 2, in line with our standard departmental guidelines we incorporate an M&A component into our target price. M&A rank of 3 is considered immaterial and therefore does not factor into our price target, and may or may not be discussed in research.

# Quantum

Quantum is Goldman Sachs' proprietary database providing access to detailed financial statement histories, forecasts and ratios. It can be used for in-depth analysis of a single company, or to make comparisons between companies in different sectors and markets.

# Disclosures

# Rating and pricing information

Advanced Micro Devices Inc. (Neutral, $220.97), Broadcom Inc. (Buy, $354.61) and Nvidia Corp. (Buy, $185.81)

# Company-specific disclosures

The following disclosures relate to relationships between The Goldman Sachs Group, Inc. (with its affiliates, "Goldman Sachs") and companies referred to in this research.

Goldman Sachs has received compensation for investment banking services in the past 12 months: OpenAI, Inc.

Goldman Sachs expects to receive or intends to seek compensation for investment banking services in the next 3 months: OpenAI, Inc.

Goldman Sachs had an investment banking services client relationship during the past 12 months with: OpenAI, Inc.

Goldman Sachs had a non-securities services client relationship during the past 12 months with: OpenAI, Inc.

The rating(s) for Advanced Micro Devices Inc., Broadcom Inc., Marvell Technology Inc. and Nvidia Corp. is/are relative to the other companies in its/their coverage universe: ARM Holdings, Accenture Plc, Advanced Micro Devices Inc., American Tower Corp., Amkor Technology Inc., Analog Devices Inc., Applied Materials Inc., Broadcom Inc., Cadence Design Systems Inc., Camtek, Cognizant Technology Solutions, Crown Castle Inc., EPAM Systems Inc., Entegris Inc., GlobalFoundries Inc., Globant SA, IHS Holding, International Business Machines Corp., KLA Corp., Lam Research Corp., MKS Instruments Inc., Marvell Technology Inc., Microchip Technology Inc., Micron Technology Inc., NXP Semiconductors NV, Nvidia Corp., ON Semiconductor Corp., Qnity, SBA Communications Corp., SanDisk Corp., Seagate Technology, SiTime Corp., Synopsys Inc., TaskUs Inc., Teradyne Inc., Texas Instruments Inc., Western Digital Corp.

# Company-specific regulatory disclosures

The following disclosures relate to relationships between The Goldman Sachs Group, Inc. (with its affiliates, "Goldman Sachs") and companies covered by Goldman Sachs Global Investment Research and referred to in this research.

Goldman Sachs has received compensation for investment banking services in the past 12 months: Advanced Micro Devices Inc. (\(231.83), Marvell Technology Inc. (\)80.46) and Nvidia Corp. (\(186.23)

Goldman Sachs expects to receive or intends to seek compensation for investment banking services in the next 3 months: Advanced Micro Devices Inc. ( $231.83), Broadcom Inc. ($ 351.71), Marvell Technology Inc. ( $80.46) and Nvidia Corp. ($ 186.23)

Goldman Sachs has received compensation for non-investment banking services during the past 12 months: Advanced Micro Devices Inc. ( $231.83) and Nvidia Corp. ($ 186.23)

Goldman Sachs had an investment banking services client relationship during the past 12 months with: Advanced Micro Devices Inc. (\$231.83),

Broadcom Inc. ($351.71), Marvell Technology Inc. ($80.46) and Nvidia Corp. ($186.23)

Goldman Sachs had a non-investment banking securities-related services client relationship during the past 12 months with: Advanced Micro Devices Inc. (\(231.83), Broadcom Inc. (\)351.71) and Nvidia Corp. (\(186.23)

Goldman Sachs had a non-securities services client relationship during the past 12 months with: Advanced Micro Devices Inc. ( $231.83), Broadcom Inc. ($ 351.71), Marvell Technology Inc. ( $80.46) and Nvidia Corp. ($ 186.23)

Goldman Sachs has managed or co-managed a public or Rule 144A offering in the past 12 months: Advanced Micro Devices Inc. (\$231.83)

Goldman Sachs makes a market in the securities or derivatives thereof: Advanced Micro Devices Inc. ( $231.83), Broadcom Inc. ($ 351.71), Marvell Technology Inc. ( $80.46) and Nvidia Corp. ($ 186.23)

# Distribution of ratings/investment banking relationships

Goldman Sachs Investment Research global Equity coverage universe

<table><tr><td></td><td colspan="3">Rating Distribution</td></tr><tr><td></td><td>Buy</td><td>Hold</td><td>Sell</td></tr><tr><td>Global</td><td>50%</td><td>34%</td><td>16%</td></tr></table>

<table><tr><td colspan="3">Investment Banking Relationships</td></tr><tr><td>Buy</td><td>Hold</td><td>Sell</td></tr><tr><td>65%</td><td>61%</td><td>46%</td></tr></table>

As of January 1, 2026, Goldman Sachs Global Investment Research had investment ratings on 3,055 equity securities. Goldman Sachs assigns stocks as Buys and Sells on various regional Investment Lists; stocks not so assigned are deemed Neutral. Such assignments equate to Buy, Hold and Sell for the purposes of the above disclosure required by the FINRA Rules. See 'Ratings, Coverage universe and related definitions' below. The Investment Banking Relationships chart reflects the percentage of subject companies within each rating category for whom Goldman Sachs has provided investment banking services within the previous twelve months.

Price target and rating history chart(s)  
![](images/49e7c77a4d7da3a256d56877afb53267bb91a8b1ef94092218cfb23210a7207e.jpg)  
Source: Goldman Sachs Investment Research for Ratings and price targets, FactSet closing prices as of 12/31/2025.  
$\spadesuit$  Jan 9, 2025 to N from B Valing Covered by James Schmieder, PH.D. Price target as of Jul 10, 2025  
调研纪 Price target 1  
V Price target at removal not covered by current analyst

![](images/92502ebb69b1fa4e2e131162e39d2564ab344849eca9e6cae000967ed40dfdd5.jpg)  
Source: Goldman Sachs Investment Research for rales and price targets; FactSet closing prices as of 12/31/2025.  
Rating Covered by James Schneider, Ph.D.  
Price target as of Jul 10, 2025  
毛调价 Price target at removal Not covered by current analyst  
S&P 500

![](images/c87dca39c87e0ab6e631c1d75d97042191ccd345aba718fe377eca3bbcc42118.jpg)  
The price targets shown should be considered in the context of all prior published Goldman Sachs research, which may or may not have included price targets, as well as developments relating to the company, its industry and financial markets.  
$\spadesuit$  Jan 1, 2023 N Rating Covered by James Schneider, Ph.D.  
Price target as of Jul 10, 2025  
* Price target at removal Not covered by current analyst  
S&P 500  
The price targets shown should be considered in the context of all prior published Goldman Sachs research, which may or may not have included price targets, as well as developments relating to the company, its industry and financial markets.

![](images/6e1b50124ac8695b22502925c24785731313e18aafed29de5e7388be9bd79ece.jpg)  
The price targets shown should be considered in the context of all prior published Goldman Sachs research, which may or may not have included price targets, as well as developments relating to the company, its industry and financial markets.  
Rating Covered by James Schneider, Ph.D.  
Price target as of Jul 10, 2025  
Price target at removal Not covered by current analysis  
- Fine target at removal Not covered by current analysis. S&P 500  
The price targets shown should be considered in the context of all prior published Goldman Sachs research, which may or may not have included price targets, as well as developments relating to the company, its industry and financial markets.

# Regulatory disclosures

# Disclosures required by United States laws and regulations

See company-specific regulatory disclosures above for any of the following disclosures required as to companies referred to in this report: manager or co-manager in a pending transaction;  $1 \%$  or other ownership; compensation for certain services; types of client relationships; managed/co-managed public offerings in prior periods; directorships; for equity securities, market making and/or specialist role. Goldman Sachs trades or may trade as a principal in debt securities (or in related derivatives) of issuers discussed in this report.

The following are additional required disclosures: Ownership and material conflicts of interest: Goldman Sachs policy prohibits its analysts, professionals reporting to analysts and members of their households from owning securities of any company in the analyst's area of coverage. Analyst compensation: Analysts are paid in part based on the profitability of Goldman Sachs, which includes investment banking revenues. Analyst as officer or director: Goldman Sachs policy generally prohibits its analysts, persons reporting to analysts or members of their households from serving as an officer, director or advisor of any company in the analyst's area of coverage. Non-U.S. Analysts: Non-U.S. analysts may not be associated persons of Goldman Sachs & Co. LLC and therefore may not be subject to FINRA Rule 2241 or FINRA Rule 2242 restrictions on communications with a subject company, public appearances and trading in securities covered by the analysts.

Distribution of ratings: See the distribution of ratings disclosure above. Price chart: See the price chart, with changes of ratings and price targets in prior periods, above, or, if electronic format or if with respect to multiple companies which are the subject of this report, on the Goldman Sachs website at https://www.gs.com/research/hedge.html.

# Additional disclosures required under the laws and regulations of jurisdictions other than the United States

The following disclosures are those required by the jurisdiction indicated, except to the extent already made above pursuant to United States laws and regulations. Australia: Goldman Sachs Australia Pty Ltd and its affiliates are not authorised deposit-taking institutions (as that term is defined in the Banking Act 1959 (Cth)) in Australia and do not provide banking services, nor carry on a banking business, in Australia. This research, and any access to it, is intended only for "wholesale clients" within the meaning of the Australian Corporations Act, unless otherwise agreed by Goldman Sachs. In producing research reports, members of Global Investment Research of Goldman Sachs Australia may attend site visits and other meetings hosted by the companies and other entities which are the subject of its research reports. In some instances the costs of such site visits or meetings may be met in part or in whole by the issuers concerned if Goldman Sachs Australia considers it is appropriate and reasonable in the specific circumstances relating to the site visit or meeting. To the extent that the contents of this document contains any financial product advice, it is general advice only and has been prepared by Goldman Sachs without taking into account a client's objectives, financial situation or needs. A client should, before acting on any such advice, consider the appropriateness of the advice having regard to the client's own objectives, financial situation and needs. A copy of certain Goldman Sachs Australia and New Zealand disclosure of interests and a copy of Goldman Sachs' Australian Sell-Side Research Independence Policy Statement are available at: https://www.goldmansachs.com/disclosures/australia-new-zealand/index.html. Brazil: Disclosure information in relation to CVM Resolution n. 20 is available at https://www.gs.com/worldwide/brazil/area/gir/index.html. Where applicable, the Brazil-registered analyst primarily responsible for the content of this research report, as defined in Article 20 of CVM Resolution n. 20, is the first author named at the beginning of this report, unless indicated otherwise at the end of the text. Canada: This information is being provided to you for information purposes only and is not, and under no circumstances should be construed as, an advertisement, offering or solicitation by Goldman Sachs & Co. LLC for purchasers of securities in Canada to trade in any Canadian security. Goldman Sachs & Co. LLC is not registered as a dealer in any jurisdiction in Canada under applicable Canadian securities laws and generally is not permitted to trade in Canadian securities and may be prohibited from selling certain securities and products in certain jurisdictions in Canada. If you wish to trade in any Canadian securities or other products in Canada please contact Goldman Sachs Canada Inc., an affiliate of The Goldman Sachs Group Inc., or another registered Canadian dealer. Hong Kong: Further information on the securities of covered companies referred to in this research may be obtained on request from Goldman Sachs (Asia) L.L.C. India: Further information on the subject company or companies referred to in this research may be obtained from Goldman Sachs (India) Securities Private Limited, Research Analyst - SEBI Registration Number INH000001493, 10th Floor, Ascent-Worli, Sudam Kalu Ahire Marg, Worli, Mumbai-400 025, India, Corporate Identity Number U74140MH2006FTC160634, Phone +91 22 6616 9000, Fax +91 22 6616 9001. Goldman Sachs may beneficially own 1% or more of the securities (as such term is defined in clause 2) (h) the Indian Securities Contracts (Regulation) Act, 1956) of the subject company or companies referred to in this research report. Investment in securities market are subject to market risks. Read all the related documents carefully before investing. Registration granted by SEBI and certification from NISM in no way guarantee performance of the intermediary or provide any assurance of returns to investors. Goldman Sachs (India) Securities Private Limited compliance officer and investor grievance contact details can be found at: https://www.goldmansachs.com/worldwide/india/documents/Grievance-Redressal-and-Escalation-Matrix.pdf, and a copy of the annual audit compliance report can be found at this link: https://publishing.gs.com/content/site/india-annual-compliance-report.html. Japan: See below. Korea: This research, and any access to it, is intended only for "professional investors" within the meaning of the Financial Services and Capital Markets Act, unless otherwise agreed by Goldman Sachs. Further information on the subject company or companies referred to in this research may be obtained from Goldman Sachs (Asia) L.L.C., Seoul Branch. New Zealand: Goldman Sachs New Zealand Limited and its affiliates are neither "registered banks" nor "deposit takers" (as defined in the Reserve Bank of New Zealand Act 1989) in New Zealand. This research, and any access to it, is intended for "wholesale clients" (as defined in the Financial Advisers Act 2008) unless otherwise agreed by Goldman Sachs. A copy of certain Goldman Sachs Australia and New Zealand disclosure of interests is available at: https://www.goldmansachs.com/disclosures/australia-new-zealand/index.html. Russia: Research reports distributed in the Russian Federation are not advertising as defined in the Russian legislation, but are information and analysis not having product promotion as their main purpose and do not provide appraisal within the meaning of the Russian legislation on appraisal activity. Research reports do not constitute a personalized investment recommendation as defined in Russian laws and regulations, are not addressed to a specific client, and are prepared without analyzing the financial circumstances, investment profiles or risk profiles of clients. Goldman Sachs assumes no responsibility for any investment decisions that may be taken by a client or any other person based on this research report. Singapore: Goldman Sachs (Singapore) Pte. (Company Number: 198602165W), which is regulated by the Monetary Authority of Singapore, accepts legal responsibility for this research, and should be contacted with respect to any matters arising from, or in connection with, this research. Taiwan: This material is for reference only and must not be reprinted without permission. Investors should carefully consider their own investment risk. Investment results are the responsibility of the individual investor. United Kingdom: Persons who would be categorized as retail clients in the United Kingdom, as such term is defined in the rules of the Financial Conduct Authority, should read this research in conjunction with prior Goldman Sachs research on the covered companies referred to herein and should refer to the risk warnings that have been sent to them by Goldman Sachs International. A copy of these risks warnings, and a glossary of certain financial terms used in this report, are available from Goldman Sachs International on request.

European Union and United Kingdom: Disclosure information in relation to Article 6 (2) of the European Commission Delegated Regulation (EU) (2016/958) supplementing Regulation (EU) No 596/2014 of the European Parliament and of the Council (including as that Delegated Regulation is implemented into United Kingdom domestic law and regulation following the United Kingdom's departure from the European Union and the European Economic Area) with regard to regulatory technical standards for the technical arrangements for objective presentation of investment recommendations or other information recommending or suggesting an investment strategy and for disclosure of particular interests or indications of conflicts of interest is available at https://www.gs.com/disclosures/europeanpolicy.html which states the European Policy for Managing Conflicts of Interest in Connection with Investment Research.

Japan: Goldman Sachs Japan Co., Ltd. is a Financial Instrument Dealer registered with the Kanto Financial Bureau under registration number Kinsho 69, and a member of Japan Securities Dealers Association, Financial Futures Association of Japan Type II Financial Instruments Firms Association, The Investment Trusts Association, Japan, and Japan Investment Advisers Association. Sales and purchase of equities are subject to commission pre-determined with clients plus consumption tax. See company-specific disclosures as to any applicable disclosures required by Japanese stock exchanges, the Japanese Securities Dealers Association or the Japanese Securities Finance Company.

# Ratings, coverage universe and related definitions

Buy (B), Neutral (N), Sell (S) Analysts recommend stocks as Buys or Sells for inclusion on various regional Investment Lists. Being assigned a Buy or Sell on an Investment List is determined by a stock's total return potential relative to its coverage universe. Any stock not assigned as a Buy or a Sell on an Investment List with an active rating (i.e., a stock that is not Rating Suspended, Not Rated, Early-Stage Biotech, Coverage Suspended or Not Covered), is

deemed Neutral. Each region manages Regional Conviction Lists, which are selected from Buy rated stocks on the respective region's Investment Lists and represent investment recommendations focused on the size of the total return potential and/or the likelihood of the realization of the return across their respective areas of coverage. The addition or removal of stocks from such Conviction Lists are managed by the Investment Review Committee or other designated committee in each respective region and do not represent a change in the analysts' investment rating for such stocks.

Total return potential represents the upside or downside differential between the current share price and the price target, including all paid or anticipated dividends, expected during the time horizon associated with the price target. Price targets are required for all covered stocks. The total return potential, price target and associated time horizon are stated in each report adding or reiterating an Investment List membership.

Coverage Universe: A list of all stocks in each coverage universe is available by primary analyst, stock and coverage universe at https://www.gs.com/research/hedge.html.

Not Rated (NR). The investment rating, target price and earnings estimates (where relevant) are removed pursuant to Goldman Sachs policy when Goldman Sachs is acting in an advisory capacity in a merger or in a strategic transaction involving this company, when there are legal, regulatory or policy constraints due to Goldman Sachs' involvement in a transaction, and in certain other circumstances. Early-Stage Biotech (ES). An investment rating and a target price are not assigned pursuant to Goldman Sachs policy when this company neither has a drug, treatment or medical device that has passed a Phase II clinical trial nor a license to distribute a post-Phase II drug, treatment or medical device. Rating Suspended (RS). Goldman Sachs Research has suspended the investment rating and price target for this stock, because there is not a sufficient fundamental basis for determining an investment rating or target price. The previous investment rating and target price, if any, are no longer in effect for this stock and should not be relied upon. Coverage Suspended (CS). Goldman Sachs has suspended coverage of this company. Not Covered (NC). Goldman Sachs does not cover this company.

# Global product; distributing entities

Goldman Sachs Global Investment Research produces and distributes research products for clients of Goldman Sachs on a global basis. Analysts based in Goldman Sachs offices around the world produce research on industries and companies, and research on macroeconomics, currencies, commodities and portfolio strategy. This research is disseminated in Australia by Goldman Sachs Australia Pty Ltd (ABN 21 006 797 897); in Brazil by Goldman Sachs do Brasil Corretora de Titulos e Valores Mobiliários S.A.; Public Communication Channel Goldman Sachs Brazil: 0800 727 5764 and / or contagogoldmanbrasil@gs.com. Available Weekdays (except holidays), from 9am to 6pm. Canal de Comunicação com o Páquico Goldman Sachs Brasil: 0800 727 5764 e/ou contagogoldmanbrasil@gs.com. Horário deestrumento:segunda-Feira à sexta-figre (excefo feriados), das 9h as 18h; in Canada by Goldman Sachs & Co. LLC; in Hong Kong by Goldman Sachs (Asia) L.L.C.; in India by Goldman Sachs (India) Securities Private Ltd.; in Japan by Goldman Sachs Japan Co., Ltd.; in the Republic of Korea by Goldman Sachs (Asia) L.L.C., Seoul Branch; in New Zealand by Goldman Sachs New Zealand Limited; in Russia by OOO Goldman Sachs; in Singapore by Goldman Sachs (Singapore) Pte. (Company Number: 198602165W); and in the United States of America by Goldman Sachs & Co. LLC. Goldman Sachs International has approved this research in connection with its distribution in the United Kingdom.

Goldman Sachs International ("GSI"), authorised by the Prudential Regulation Authority ("PRA") and regulated by the Financial Conduct Authority ("FCA") and the PRA, has approved this research in connection with its distribution in the United Kingdom.

European Economic Area: Goldman Sachs Bank Europe SE ("GSBE") is a credit institution incorporated in Germany and, within the Single Supervisory Mechanism, subject to direct prudential supervision by the European Central Bank and in other respects supervised by German Federal Financial Supervisory Authority (Bundesanstalt für Finanzdienstleistungsaufsicht, BaFin) and Deutsche Bundesbank and disseminates research within the European Economic Area.

# General disclosures

This research is for our clients only. Other than disclosures relating to Goldman Sachs, this research is based on current public information that we consider reliable, but we do not represent it is accurate or complete, and it should not be relied on as such. The information, opinions, estimates and forecasts contained herein are as of the date hereof and are subject to change without prior notification. We seek to update our research as appropriate, but various regulations may prevent us from doing so. Other than certain industry reports published on a periodic basis, the large majority of reports are published at irregular intervals as appropriate in the analyst's judgment.

Goldman Sachs conducts a global full-service, integrated investment banking, investment management, and brokerage business. We have investment banking and other business relationships with a substantial percentage of the companies covered by Global Investment Research. Goldman Sachs & Co. LLC, the United States broker dealer, is a member of SIPC (https://www.sipc.org).

Our salespeople, traders, and other professionals may provide oral or written market commentary or trading strategies to our clients and principal trading desks that reflect opinions that are contrary to the opinions expressed in this research. Our asset management area, principal trading desks and investing businesses may make investment decisions that are inconsistent with the recommendations or views expressed in this research.

The analysts named in this report may have from time to time discussed with our clients, including Goldman Sachs salespersons and traders, or may discuss in this report, trading strategies that reference catalysts or events that may have a near-term impact on the market price of the equity securities discussed in this report, which impact may be directionally counter to the analyst's published price target expectations for such stocks. Any such trading strategies are distinct from and do not affect the analyst's fundamental equity rating for such stocks, which rating reflects a stock's return potential relative to its coverage universe as described herein.

We and our affi, officers, directors, and employees will from time to time have long or short positions in act as principal in, and buy or sell, the securities or derivatives, if any, referred to in this research, unless otherwise prohibited by regulation or Goldman Sachs policy.

The views attributed to third party presenters at Goldman Sachs arranged conferences, including individuals from other parts of Goldman Sachs, do not necessarily reflect those of Global Investment Research and are not an official view of Goldman Sachs.

Any third party referenced herein, including any salespeople, traders and other professionals or members of their household, may have positions in the products mentioned that are inconsistent with the views expressed by analysts named in this report.

This research is not an offer to sell or the solicitation of an offer to buy any security in any jurisdiction where such an offer or solicitation would be illegal. It does not constitute a personal recommendation or take into account the particular investment objectives, financial situations, or needs of individual clients. Clients should consider whether any advice or recommendation in this research is suitable for their particular circumstances and, if appropriate, seek professional advice, including tax advice. The price and value of investments referred to in this research and the income from them may fluctuate. Past performance is not a guide to future performance, future returns are not guaranteed, and a loss of original capital may occur. Fluctuations in exchange rates could have adverse effects on the value or price of, or income derived from, certain investments.

Certain transactions, including those involving futures, options, and other derivatives, give rise to substantial risk and are not suitable for all investors. Investors should review current options and futures disclosure documents which are available from Goldman Sachs sales representatives or at https://www.theoCC.com/about/publications/character-risks.jsp and https://www.goldmansachs.com/disclosures/cfct_fcm_disclosures. Transaction

costs may be significant in option strategies calling for multiple purchase and sales of options such as spreads. Supporting documentation will be supplied upon request.

Differing Levels of Service provided by Global Investment Research: The level and types of services provided to you by Goldman Sachs Global Investment Research may vary as compared to that provided to internal and other external clients of GS, depending on various factors including your individual preferences as to the frequency and manner of receiving communication, your risk profile and investment focus and perspective (e.g., marketwide, sector specific, long term, short term), the size and scope of your overall client relationship with GS, and legal and regulatory constraints. As an example, certain clients may request to receive notifications when research on specific securities is published, and certain clients may request that specific data underlying analysts' fundamental analysis available on our internal client websites be delivered to them electronically through data feeds or otherwise. No change to an analyst's fundamental research views (e.g., ratings, price targets, or material changes to earnings estimates for equity securities), will be communicated to any client prior to inclusion of such information in a research report broadly disseminated through electronic publication to our internal client websites or through other means, as necessary, to all clients who are entitled to receive such reports.

All research reports are disseminated and available to all clients simultaneously through electronic publication to our internal client websites. Not all research content is redistributed to our clients or available to third-party aggregators, nor is Goldman Sachs responsible for the redistribution of our research by third party aggregators. For research, models or other data related to one or more securities, markets or asset classes (including related services) that may be available to you, please contact your GS representative or go to https://research.gs.com.

Disclosure information is also available at https://www.gs.com/research/hedge.html or from Research Compliance, 200 West Street, New York, NY 10282.

# © 2026 Goldman Sachs.

You are permitted to store, display, analyze, modify, reformat, and print the information made available to you via this service only for your own use. You may not resell or reverse engineer this information to calculate or develop any index for disclosure and/or marketing or create any other derivative works or commercial product(s), data or offering(s) without the express written consent of Goldman Sachs. You are not permitted to publish, transmit, or otherwise reproduce this information, in whole or in part, in any format to any third party without the express written consent of Goldman Sachs. This foregoing restriction includes, without limitation, using, extracting, downloading or retrieving this information, in whole or in part, to train or finetune a machine learning or artificial intelligence system, or to provide or reproduce this information, in whole or in part, as a prompt or input to any such system.

更多一手调研纪要和海外投行研报数据加V：shuimu2026更多一手调研纪要和海外投行研报数据加V：shuimu2026