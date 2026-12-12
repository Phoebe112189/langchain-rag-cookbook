# Tech Bytes | Asia Pacific

# SRAM – A New AI Inference Paradigm

The memory market for AI inference is moving toward a hybrid approach as AI chips become more specialized. While HBM remains dominant, SRAM is carving a niche for workloads where latency matters more than throughput density. We weigh in on implications for the memory market.

What's new? We expect NVIDIA's March 16 GPU Technology Conference (GTC) to introduce an inference chip based on LPU (Language Processing Unit) architecture that uses large amounts of on chip SRAM directly next to the logic die instead of external HBM memory (news). The LPU architecture is purpose-built for the sequential speed of inference; it is not suited for the massive parallel heavy lifting required to build a model from scratch. SRAM architecture was once too costly in terms of throughput per dollar, but is now being deployed to users willing to pay for speed.

Why it matters. Customers building latency-sensitive AI applications are likely to value SRAM/LPU, and in AI inference workflows the implication is not that SRAM replaces DRAM/HBM but that it shifts optimization priorities. SRAM enables deterministic, low-latency decode engines for interactive workloads, such as chatbots, while DRAM/HBM remains essential for capacity-heavy tasks, such as large-model hosting and long-context prefetch. In practice, we think future AI systems are likely to remain hierarchical, combining SRAM for hot-path execution with HBM for scalable memory capacity.

Implications. We view SRAM and HBM as a partnership between speed and capacity, a division of labor in an agentic AI world. The question is not whether SRAM is better than HBM but whether AI applications requiring speed can justify the tradeoffs in cost and flexibility. LPU can bypass current supply chain bottlenecks in HBM and CoWoS packaging, and designs perform well even on older foundry process nodes. It is still early but how the memory pie for inference fragments remains to be seen.

Investors are always looking for things that can go wrong. Samsung Electronics (OW) remains our Top Pick (HBM4 qualification, SRAM, foundry optionality, commodity upcycle) and we stay OW on SK hynix as well. Share prices have corrected $20\%$ WTD vs. KOSPI $-17\%$ and SRAM vs. HBM is becoming an important new debate ahead of NVDA's GTC event. Historically, such corrections have offered a good opportunity to buy, as stock prices often decouple from, and fall below, the upward trajectory of fundamental growth. We still see a lot of room for recovery in terms of EPS growth forecasts, that are not priced-in, and expect a near-term lift to Street estimates to provide that confidence.

MORGAN STANLEY & CO. INTERNATIONAL PLC+

Shawn Kim

Equity Analyst

Shawn.Kim@morganstanley.com

+44 20 7677-1018

MORGAN STANLEY & CO. INTERNATIONAL PLC, SEOUL BRANCH+

Ryan Kim

Equity Analyst

Ryan.G.Kim@morganstanley.com

+822399-4939

MORGAN STANLEY ASIA LIMITED+

Duan Liu

Equity Analyst

Duan.Liu@morganstanley.com

+852 2239-7357

MORGAN STANLEY & CO. INTERNATIONAL PLC+

Cindy Huang

Equity Analyst

Cindy.Huang@morganstanley.com

+44207425-2915

# S. KOREA TECHNOLOGY

Asia Pacific

Industry View

Attractive

Morgan Stanley does and seeks to do business with companies covered in Morgan Stanley Research. As a result, investors should be aware that the firm may have a conflict of interest that could affect the objectivity of Morgan Stanley Research. Investors should consider Morgan Stanley Research as only a single factor in making their investment decision.

For analyst certification and other important disclosures, refer to the Disclosure Section, located at the end of this report.

$+ =$ Analysts employed by non-U.S. affiliates are not registered with FINRA, may not be associated persons of the member and may not be subject to FINRA restrictions on communications with a subject company, public appearances and trading securities held by a research analyst account.

# Inference Paradigm Shift

Specialized architecture in an inference-centric phase of AI computing. General purpose AI compute is shifting to a more specialized and deterministic inference architecture as a way to break the physical limits of real-time reasoning. Simply put, the software analyzes the AI model before execution and plans every data movement to create a deterministic assembly line where execution time has zero variance. The metric that matters for inference is cost per token generated and not cost per chip. As such, an LPU can generate tokens efficiently at $100\%$ of its compute capacity and hence significantly lower energy cost per token vs. low utilization rates of GPUs during inference.

SRAM vs. DRAM. DRAM offers higher capacity and lower cost per bit, while SRAM delivers ultra-low latency and immediate data availability. Choosing between the two depends on the performance requirements, budget and application. System architects usually choose SRAM for speed-critical paths, such as caches, where deterministic low latency is essential. DRAM, on the other hand, remains the backbone of high-capacity external memory, offering scalability that aligns with modern workloads.

- HBM stores data-using capacitor-based cells that require constant refreshing. It is slower but denser and more cost-effective, ideal for main system memory. We estimate current SRAM/HBM pricing premium per GB has fallen to 5x due to much higher DDR5 pricing compared to about 30x historically.   
- SRAM uses flip-flop circuits that retain data without refresh cycles, delivering faster access speeds at a higher cost and lower density. It is commonly used for CPU caches.

What is a LPU (Language Processing Unit)? An inference chip built to run already-trained AI models to run as fast and efficiently as possible. Rather than relying on HBM accessed through complex cache hierarchies, the LPU integrates hundreds of megabytes of on-chip SRAM as primary weight storage. SRAM access runs approximately 20 times faster than HBM, enabling compute units to pull their weight at full speed. This design minimizes data transfer latency, allowing for significantly faster token generation for Large Language Models (LLMs) compared to traditional GPUs. NVIDIA (covered by Joseph Moore) has entered into a non-exclusive licensing agreement with Groq to use its LPU technology for "low-latency decode" in future AI inference systems, often described as a move to use LPUs alongside NVIDIA GPUs for AI factories.

LPU architecture. LPU is different to the GPU architecture based on graphics cards, but a deterministic one geared for sequential speed. It moves control from hardware-managed scheduling to a compiler-first approach with the use of on-chip SRAM, offering bandwidth 10x faster than HBM3e by keeping data local to the compute core. HBM is off-chip, creating a "memory wall" bottleneck where processors can remain idle $60 - 70\%$ of the time waiting for data. LPU is limited in capacity and designed for low-batch, high-determinism, "speed of light" inference.

Exhibit 1: SRAM vs. DRAM specs   

<table><tr><td>Category</td><td>SRAM</td><td>DRAM</td></tr><tr><td>Cell Structure</td><td>6-transistor (6T) latch</td><td>1-tristors + 1-capacitor</td></tr><tr><td>Refresh Requirement</td><td>No refresh needed</td><td>Periodic refresh (~32-64 ms)</td></tr><tr><td>Density / Cell Size</td><td>Low density (~0.027 \( \mu m^2 @ 7nm \))</td><td>High density(6-8\(^2\)cell)</td></tr><tr><td>Speed / Latency</td><td>Very fast (sub-ms)</td><td>Slower (50-100 ns)</td></tr><tr><td>Power Consumption</td><td>Higher static, lower dynamic, no refresh</td><td>Low static, refresh power needed</td></tr><tr><td>Cost per Bit</td><td>Higher</td><td>Lower</td></tr><tr><td>Typical Use Cases</td><td>CPU caches (L1-L3), register files</td><td>Main memory (DDR / LPDDR)</td></tr></table>

Source: Morgan Stanley Research

Exhibit 2: Computing memory hierarchy   
![](images/bff67fc3965ee1775748741afade1a2fc2b5bb6e2e84e118a1326c6363d71137.jpg)  
Source: Morgan Stanley Research

How does it work? As LLMs moved from training-dominated workloads to latency-sensitive deployment at scale, the bottleneck increasingly shifted from raw compute to memory bandwidth and scheduling efficiency during token generation. The Language Processing Unit (LPU) model – originally associated with deterministic, compiler-scheduled inference architectures – emphasizes tightly orchestrated execution and heavy use of on-die SRAM to minimize memory latency and eliminate runtime scheduling variability. Rather than replacing GPUs outright, this approach is best understood as a specialization: GPUs (e.g., Blackwell and Rubin) remain highly flexible, throughput-optimized accelerators, while an LPU-style SRAM-centric engine targets predictable, low-latency inference, particularly for the auto-regressive decode phase of large language models.

Exhibit 3: GPU+HBM vs. LPU+SRAM comparison   

<table><tr><td>Dimension</td><td>GPU + HBM</td><td>LPU + SRAM</td></tr><tr><td>Memory capacity</td><td>Very high (80-192 GB per device)</td><td>Much lower (MB-few GB per die)</td></tr><tr><td>Memory bandwidth</td><td>High (2TB/s+ for HBM4)</td><td>Extremely high (80TB/s on current Groq LPUs)</td></tr><tr><td>Flexibility</td><td>High</td><td>Lower</td></tr><tr><td>Max model size per device</td><td>Large</td><td>Constrained</td></tr><tr><td>Max context window</td><td>Large</td><td>SRAM-bound</td></tr></table>

Source: Morgan Stanley Research

What's different? The architectural difference between SRAM and DRAM is fundamental at the circuit level. SRAM offers superior speed, bandwidth, and deterministic access behavior, while DRAM/HBM provides scalable capacity. These physical differences dictate their roles in system architecture: SRAM is used for on-die caches and tightly coupled working memory, whereas DRAM/HBM serves as high-capacity backing storage for model weights and large KV caches.

- A DRAM cell consists of one transistor and one capacitor (1T1C), storing data as electrical charge that must be periodically refreshed. This design enables very high density and relatively low cost per bit, making DRAM - and by extension HBM, which is stacked DRAM - well suited for large-capacity memory systems.   
- In contrast, SRAM uses a six-transistor (6T) bistable latch to store each bit, eliminating the need for refresh and enabling extremely fast, low-latency acce   
- The trade-off, however, is density. SRAM's transistor-heavy structure consumes

significantly more silicon area with multiple transistors per bit cell and leaks more static power, preventing it from achieving DRAM-like density – hence scaling of SRAM is stalling on monolithic dies.

![](images/f09b72604dd5882ac3de79008cb02e04a44d08aa63f5d96f700832a3ce0d17a8.jpg)  
Exhibit 4: DRAM is as much as 6x smaller in comparison to SRAM on a per bit basis   
DRAM Cell

SRAM Cell   
![](images/3942e0dc80d7367e3c61d50177be8c0c6be2ab6dd47b091368863194622ef036.jpg)  
Source: Morgan Stanley Research

LPU ideal workloads: OpenAI-compatible API simplifies migration. SDKs (software development kits) are available for Python, JavaScript, and other languages and streaming support for real-time token delivery.

- Low latency applications: Financial transactions, gaming, transportation, or conversational AI are examples of real-time translation and transcription.   
- Multi-step reasoning: These include agent workflows, chain-of-thought reasoning and complex decision trees.   
- Consistent performance requirements: Service level agreement bound applications; Production services requiring predictable latency; Applications where variance matters as much as average latency.

# Less ideal workloads:

- Training: Groq does not support model training and needs GPU infrastructure for training, using Groq only for inference.   
- Batch processing: High-throughput batch jobs optimize for total processing time rather than per-request latency. GPU clusters often provide better economics for offline batch workloads.   
- Ultra-large models: Models exceeding current LPU capacity constraints (TT+ parameters) may require GPU solutions until Groq scales further.   
- Edge deployment: LPU infrastructure requires data center deployment and edge use cases need on-device solutions.

What's next? As technology continues to advance in scaling, we think other emerging alternatives such as MRAM, ReRAM, and eDRAM could become viable and further recalibrate the memory landscape while SRAM and DRAM continue to anchor today's high-performance computing systems.

- Embedded memory, like MRAM or ReRAM, can be instantly accessible like SRAM

so that can save power and provide the benefit of speed and use a single transistor (SRAM uses 6 transistors) making them significantly smaller.

- TSMC introduced a 38.1Mb/mm2 SRAM in 2nm-CMOS-nanosheet technology for high-density and energy-efficient compute applications. The design uses a 0.021um2 high-density bitcell, and through DTCO improves the overall SRAM density by 1.1x compared to the previous technology node.

更多一手调研纪要和海外投行研报数据加V：shuimu2026更多一手调研纪要和海外投行研报数据加V：shuimu2026

# Valuation Methodology and Risks

# SK hynix (000660.KS)

Base case, residual income model. We assume a cost of equity of $11.5\%$ (5% risk-free rate, 6.5% risk premium, 1.0 beta) and a terminal growth rate of $3\%$ .

# Risks to Upside

ASP growth re-acceleration   
Preemptive production cuts or disruption   
Sharp demand improvements   
Significant increase in capital returns

# Risks to Downside

End demand turning weaker than expected   
Rising competition for DDR5, causing overspending on the supply side.   
Inventories remaining elevated at cloud and Chinese smartphone customers.

# Samsung Electronics (005930.KS)

Base case, residual income (RI) valuation model, cross-checked against P/BV analysis. At our price target, the 2026e P/B multiple would be $2.7x$ vs. its commodity cycle peak of $2.0x$ . We assume an $11.5\%$ cost of equity, based on a beta of 1.0, and our terminal growth rate assumption is $3\%$ .

# Risks to Upside

New technological developments, especially in memory and foldable displays   
■ Longer-lasting memory up-cycle from Al and hyperscale data center growth

# Risks to Downside

Product and memory cycle, including Apple and new Chinese smartphone competition   
Earnings growth concentration in semiconductors

# Disclosure Section

The information and opinions in Morgan Stanley Research were prepared or are disseminated by Morgan Stanley Asia Limited (which accepts the responsibility for its contents) and/or Morgan Stanley Asia (Singapore) Pte. (Registration number 199206298Z) and/or Morgan Stanley Asia (Singapore) Securities Pte Ltd (Registration number 200008434H), regulated by the Monetary Authority of Singapore (which accepts legal responsibility for its contents and should be contacted with respect to any matters arising from, or in connection with, Morgan Stanley Research), and/or Morgan Stanley Taiwan Limited and/or Morgan Stanley & Co International plc, Seoul Branch, and/or Morgan Stanley Australia Limited (A.B.N. 67 003734576, holder of Australian financial services license No. 233742, which accepts responsibility for its contents), and/or Morgan Stanley Wealth Management Australia Pty Ltd (A.B.N. 19 009 145 555, holder of Australian financial services license No. 240813, which accepts responsibility for its contents), and/or Morgan Stanley India Company Private Limited having Corporate Identification No (CIN) U22990MH1998PTC115305, regulated by the Securities and Exchange Board of India ("SEBI") and holder of licenses as a Research Analyst (SEBI Registration No. INH000001105); Stock Broker (SEBI Stock Broker Registration No. INZ000244438), Merchant Banker (SEBI Registration No. INM000011203), and depository participant with National Securities Depository Limited (SEBI Registration No. IN-DP-NSDL-567-2021) having registered office at Altimus, Level 39 & 40, Pandurang Budhkar Marg, Worli, Mumbai 400018, India; Telephone no. +91-22-61181000; Compliance Officer Details: Mr. Tejarshi Hardas, Tel. No.: +91-22-61181000 or Email: tejarshi.hardas@morganstanley.com; Grievance officer details: Mr. Tejarshi Hardas, Tel. No.: +91-22-61181000 or Email: msic-compliance@morganstanley.com which accepts the responsibility for its contents and should be contacted with respect to any matters arising from, or in connection with, Morgan Stanley Research, and their affiliates (collectively, "Morgan Stanley"). Morgan Stanley India Company Private Limited (MSICPL) may use AI tools in providing research services. All recommendations contained herein are made by the duly qualified research analysts.

For important disclosures, stock price charts and equity rating histories regarding companies that are the subject of this report, please see the Morgan Stanley Research Disclosure Website at www.morganstanley.com/eqr/disclosures/webapp/generalresearch, or contact your investment representative or Morgan Stanley Research at 1585 Broadway, (Attention: Research Management), New York, NY, 10036 USA.

For valuation methodology and risks associated with any recommendation, rating or price target referenced in this research report, please contact the Client Support Team as follows: US/Canada +1800 303-2495; Hong Kong +852 2848-5999; Latin America +1 718 754-5444 (U.S); London +44 (O)20-7425-8169; Singapore +65 6834-6860; Sydney +61 (O)2-9770-1505; Tokyo +81 (O)3-6836-9000. Alternatively you may contact your investment representative or Morgan Stanley Research at 1585 Broadway, (Attention: Research Management), New York, NY 10036 USA.

# Analyst Certification

The following analysts hereby certify that their views about the companies and their securities discussed in this report are accurately expressed and that they have not received and will not receive direct or indirect compensation in exchange for expressing specific recommendations or views in this report: Cindy Huang; Ryan Kim; Shawn Kim; Duan Liu.

# Global Research Conflict Management Policy

Morgan Stanley Research has been published in accordance with our conflict management policy, which is available at www.morganstanley.com/institutional/research/conflictpolicies. A Portuguese version of the policy can be found at www.morganstanley.com.br

# Important Regulatory Disclosures on Subject Companies

As of January 30, 2026, Morgan Stanley beneficially owned $1 \%$ or more of a class of common equity securities of the following companies covered in Morgan Stanley Research: Fadu Inc, Isu Petas. Co. Ltd., L&F Co Ltd, LG Display, SK hynix, Wonik IPS Co Ltd.

Within the last 12 months, Morgan Stanley managed or co-managed a public offering (or 144A offering) of securities of LG Electronics, SK hynix.

Within the last 12 months, Morgan Stanley has received compensation for investment banking services from LG Electronics, Samsung SDI, SK hynix.

In the next 3 months, Morgan Stanley expects to receive or intends to seek compensation for investment banking services from Ecopro BM, HD Hyundai Electric Co Ltd, L&F Co Ltd, LG Display, LG Electronics, Samsung Electronics, Samsung SDI, SK hynix.

Within the last 12 months, Morgan Stanley has provided or is providing investment banking services to, or has an investment banking client relationship with, the following company: Ecopro BM, HD Hyundai Electric Co Ltd, L&F Co Ltd, LG Display, LG Electronics, Samsung Electronics, Samsung SDI, SK hynix.

The equity research analysts or strategists principally responsible for the preparation of Morgan Stanley Research have received compensation based upon various factors, including quality of research, investor client feedback, stock picking, competitive factors, firm revenues and overall investment banking revenues. Equity Research analysts' or strategists' compensation is not linked to investment banking or capital markets transactions performed by Morgan Stanley or the profitability or revenues of particular trading desks.

Morgan Stanley and its affiliates do business that relates to companies/instruments covered in Morgan Stanley Research, including market making, providing liquidity, fund management, commercial banking, extension of credit, investment services and investment banking. Morgan Stanley sells to and buys from customers the securities/instruments of companies covered in Morgan Stanley Research on a principal basis. Morgan Stanley may have a position in the debt of the Company or instruments discussed in this report. Morgan Stanley trades or may trade as principal in the debt securities (or in related derivatives) that are the subject of the debt research report.

Certain disclosures listed above are also for compliance with applicable regulations in non-US jurisdictions.

# STOCK RATINGS

Morgan Stanley uses a relative rating system using terms such as Overweight, Equal-weight, Not-Rated or Underweight (see definitions below). Morgan Stanley does not assign ratings of Buy, Hold or Sell to the stocks we cover. Overweight, Equal-weight, Not-Rated and Underweight are not the equivalent of buy, hold and sell. Investors should carefully read the definitions of all ratings used in Morgan Stanley Research. In addition, since Morgan Stanley Research contains more complete information concerning the analyst's views, investors should carefully read Morgan Stanley Research, in its entirety, and not infer the contents from the rating alone. In any case, ratings (or research) should not be used or relied upon as investment advice. An investor's decision to buy or sell a stock should depend on individual circumstances (such as the investor's existing holdings) and other considerations.

# Global Stock Ratings Distribution

(as of February 28, 2026)

The Stock Ratings described below apply to Morgan Stanley's Fundamental Equity Research and do not apply to Debt Research produced by the Firm.

For disclosure purposes only (in accordance with FINRA requirements), we include the category headings of Buy, Hold, and Sell alongside our ratings of Overweight, Equal-weight, Not-Rated and Underweight. Morgan Stanley does not assign ratings of Buy, Hold or Sell to the stocks we cover. Overweight, Equal-weight, Not-Rated and Underweight are not the equivalent of buy, hold, and sell but represent recommended relative weightings (see definitions below). To satisfy regulatory requirements, we correspond Overweight, our most positive stock rating, with a buy recommendation; we correspond Equal-weight and Not-Rated to hold and Underweight to sell recommendations, respectively.

<table><tr><td></td><td colspan="2">Coverage Universe</td><td colspan="3">Investment Banking Clients (IBC)</td><td colspan="2">Other Material Investment ServicesClients (MISC)</td></tr><tr><td>Stock RatingCategory</td><td>Count</td><td>% of Total</td><td>Count</td><td>% of Total IBC</td><td>% of RatingCategory</td><td>Count</td><td>% of Total OtherMISC</td></tr><tr><td>Overweight/Buy</td><td>1528</td><td>41%</td><td>444</td><td>49%</td><td>29%</td><td>690</td><td>42%</td></tr><tr><td>Equal-weight/Hold</td><td>1590</td><td>43%</td><td>374</td><td>41%</td><td>24%</td><td>725</td><td>44%</td></tr><tr><td>Not-Rated/Hold</td><td>4</td><td>0%</td><td>1</td><td>0%</td><td>25%</td><td>1</td><td>0%</td></tr><tr><td>Underweight/Sell</td><td>588</td><td>16%</td><td>87</td><td>10%</td><td>15%</td><td>220</td><td>13%</td></tr><tr><td>Total</td><td>3,710</td><td></td><td>906</td><td></td><td></td><td>1636</td><td></td></tr></table>

Data include common stock and ADRs currently assigned ratings. Investment Banking Clients are companies from whom Morgan Stanley received investment banking compensation in the last 12 months. Due to rounding off of decimals, the percentages provided in the $\%$ of total" column may not add up to exactly 100 percent.

# AnalystStockRatings

Overweight (O). The stock's total return is expected to exceed the average total return of the analyst's industry (or industry team's) coverage universe, on a risk-adjusted basis, over the next 12-18 months.

Equal-weight (E). The stock's total return is expected to be in line with the average total return of the analyst's industry (or industry team's) coverage universe, on a risk-adjusted basis, over the next 12-18 months.

Not-Rated (NR). Currently the analyst does not have adequate conviction about the stock's total return relative to the average total return of the analyst's industry (or industry team's) coverage universe, on a risk-adjusted basis, over the next 12-18 months.

Underweight (U). The stock's total return is expected to be below the average total return of the analyst's industry (or industry team's) coverage universe, on a risk-adjusted basis, over the next 12-18 months.

Unless otherwise specified, the time frame for price targets included in Morgan Stanley Research is 12 to 18 months.

# Analyst Industry Views

Attractive (A): The analyst expects the performance of his or her industry coverage universe over the next 12-18 months to be attractive vs. the relevant broad market benchmark, as indicated below.

In-Line (I): The analyst expects the performance of his or her industry coverage universe over the next 12-18 months to be in line with the relevant broad market benchmark, as indicated below. Cautious (C): The analyst views the performance of his or her industry coverage universe over the next 12-18 months with caution vs. the relevant broad market benchmark, as indicated below. Benchmarks for each region are as follows: North America - S&P 500; Latin America - relevant MSCI country index or MSCI Latin America Index; Europe - MSCI Europe; Japan - TOPIX; Asia - relevant MSCI country index or MSCI sub-regional index or MSCI AC Asia Pacific ex Japan Index.

Stock Price, Price Target and Rating History (See Rating Definitions)

Samsung Electronics (005930.KS) - As of 03/04/26 GMT in KRW Industry : S. Korea Technology   
![](images/9c61ccd86d9787c4d997df6ba16f9f717259a7e5a51ae22213e9d7eff454fcb1.jpg)  
Stock Rating History: 3/1/21 : 0/A; 7/19/21 : 0/I; 8/12/21 : 0/C; 10/4/22 : 0/A; 7/21/24 : 0/I; 9/15/24 : 0/C; 6/13/25 : 0/I; 9/21/25 : 0/A   
Price Target History: 2/25/21: 115000; 5/18/21: 93000; 6/8/21: 98000; 8/12/21: 89000; 9/15/21: 95000; 12/3/21: 97000;   
3/18/22:95000;4/28/22:85000;6/10/22:80000;7/5/22:75000;7/22/22:70000;9/17/22:68000;3/21/23:70000;   
5/30/23:90000;7/7/23:95000;3/22/24:97000;4/16/24:101000;6/6/24:105000;9/15/24:76000;12/18/24:65000;   
3/19/25:70000;8/1/25:86000;9/21/25:97000;10/8/25:111000;10/23/25:120000;10/30/25:139000;11/5/25:144000;   
1/8/26:170000;1/30/26:210000;2/24/26:248000

Source: Morgan Stanley Research Date Format: MM/DD/YY Price Target No Price Target Assigned (NA)

Stock Price (Not Covered by Current Analyst) Stock Price (Covered by Current Analyst)

Stock and Industry Ratings (abbreviations below) appear as $\spadesuit$ Stock Rating/Industry View

Stock Ratings: Overweight (O) Equal-weight (E) Underweight (U) Not-Rated (NR) No Rating Available (NA)

Industry View: Attractive (A) InLine (I) Cautious (C) No Rating (NR)

Effective January 13, 2014, the stock covered by Morgan Stanley Asia Pacific will be rated relative to the analysts' industry (or industry team's) coverage.

Effective January 13, 2014, the industry view benchmarks for Morgan Stanley Asia Pacific are as follows: Relevant MSCI country index or MSCI subregional index or MSCI AC Asia Pacific ex Japan Index.

SK hynix (000660.KS) - As of 03/04/26 GMT in KRW Industry : S. Korea Technology

![](images/06c5820171fc01ab9b85a6048ed1816d4d32d33f562fb684c835e57d3565f7e7.jpg)  
Stock Rating History: 3/1/21: 0/A; 7/19/21: 0/I; 8/12/21: U/C; 12/3/21: E/C; 2/11/22: 0/C; 7/22/22: E/C; 10/4/22: 0/A;   
7/21/24:0/I;9/15/24:U/C;3/19/25:E/C;6/13/25:E/I;9/21/25:0/A   
Price Target History: 2/25/21 : 174000; 5/18/21 : 146000; 6/8/21 : 156000; 8/12/21 : 80000; 9/15/21 : 88000; 12/3/21 : 110000;   
12/23/21:125000;1/24/22:130000;1/28/22:136000;2/11/22:155000;3/18/22:150000;4/27/22:130000;6/10/22:120000;   
7/5/22:110000;7/22/22:105000;10/4/22:130000;12/7/22:120000;3/21/23:110000;5/30/23:140000;7/7/23:170000;   
9/21/23:210000;3/22/24:230000;4/16/24:270000;6/6/24:300000;7/25/24:260000;9/15/24:120000;10/24/24:130000;   
12/18/24 : 135000 ; 1/20/25 : 150000 ; 3/19/25 : 230000 ; 4/7/25 : 210000 ; 6/13/25 : 250000 ; 7/24/25 : 260000 ; 9/21/25 : 410000 ;   
10/8/25:480000;10/23/25:570000;10/29/25:630000;11/5/25:730000;1/2/26:840000;1/30/26:110000

Source: Morgan Stanley Research Date Format: Mnyy Price Target No Price Target Assigned (NA)

Stock Price (Not Covered by Current Analyst) Stock Price (Covered by Current Analyst)

Stock and Industry Ratings (abbreviations below) appear as $\spadesuit$ Stock Rating/Industry View

Stock Ratings: Overweight (O) Equal-Weight (E) Underweight (U) Not-Rated (NR) No Rating Available (NA)

Industry View: Attractive (A) In-line (I) Cautious (C) No Rating (NR)

Effective January 13, 2014, the stocks covered by Morgan Stanley Asia Pacific will be rated relative to the analysts' industry (or industry team's) coverage.

Effective January 10, 2014, the industry view benchmarks for Morgan Stanley Asia Pacific are as follows: relevant MSCI country index or MSCI sub-regional index or MSCI AC Asia Pacific ex Japan Index.

# Important Disclosures for Morgan Stanley Smith Barney LLC Customers

Important disclosures regarding any material conflict of interest that can reasonably be expected to have influenced Morgan Stanley Smith Barney LLC's choice of a third-party research provider or the subject company of a third-party research report, are available on the Morgan Stanley Wealth Management disclosure website at www.morganstanley.com/online/researchdisclosures.

For Morgan Stanley specific disclosures, you may refer to https://www.morganstanley.com/eqr/disclosures/webapp/generalresearch.

Each Morgan Stanley research report is reviewed and approved on behalf of Morgan Stanley Smith Barney LLC. This review and approval is conducted by the same person who reviews the research report on behalf of Morgan Stanley. This could create a conflict of interest.

# Other Important Disclosures

m  t   t basis (weekly/monthly/quarterly/annual) and will ordinarily be updated with that frequency, unless the Research Analyst and Research Management determine that a different publication schedule is appropriate based on current conditions.

Morgan Stanley is not acting as a municipal advisor and the opinions or views contained herein are not intended to be, and do not constitute, advice within the meaning of Section 975 of the Dodd-Frank Wall Street Reform and Consumer Protection Act.

m your sales representative or go to Matrix at http://www.morganstanley.com/matrix.

Morgan Stanley Research is provided to our clients through our proprietary research portal on Matrix and also distributed electronically by Morgan Stanley to clients. Certain, but not all, Morgan Stanley Research products are also made available to clients through third-party vendors or redistributed to clients through alternate electronic means as a convenience. For access to all available Morgan Stanley Research, please contact your sales representative or go to Matrix at http://www.morganstanley.com/matrix.

Any access and/or use of Morgan Stanley Research is subject to Morgan Stanley's Terms of Use (http://www.morganstanley.com/terms.html). By accessing and/or using Morgan Stanley Research, you are indicating that you have read and agree to be bound by our Terms of Use (http://www.morganstanley.com/terms.html). In addition, you consent to Morgan Stanley processing your personal data and using cookies in accordance with our Privacy Policy and our Global Cookies Policy (http://www.morganstanley.com/privacy_pledge.html), including for the purposes of setting your preferences and to collect readership data so that we can deliver better and more personalized service and products to you. To find out more information about how Morgan Stanley processes personal data, how we use cookies and how to reject cookies see our Privacy Policy and our Global Cookies Policy (http://www.morganstanley.com/privacy_pledge.html). Please use the provided link to review the Terms and Conditions and Most Important Terms and Conditions for Morgan Stanley India Company Private Limited (https://www.morganstanley.com/assets/pdfs/about-us-global-offices/India/Terms_and_conditions.pdf) and the following link to review the audit report (https://www.morganstanley.com/assets/pdfs/about-us-global-offices/India/

# Research_Audit_Report.pdf).

If you do not agree to our Terms of Use and/or if you do not wish to provide your consent to Morgan Stanley processing your personal data or using cookies please do not access our research. Morgan Stanley Research does not provide individually tailored investment advice. Morgan Stanley Research has been prepared without regard to the circumstances and objectives of those who receive it. Morgan Stanley recommends that investors independently evaluate particular investments and strategies, and encourages investors to seek the advice of a financial adviser. The appropriateness of an investment or strategy will depend on an investor's circumstances and objectives. The securities, instruments, or strategies discussed in Morgan Stanley Research may not be suitable for all investors, and certain investors may not be eligible to purchase or participate in some or all of them. Morgan Stanley Research is not an offer to buy or sell or the solicitation of an offer to buy or sell any security/instrument or to participate in any particular trading strategy. The value of and income from your investments may vary because of changes in interest rates, foreign exchange rates, default rates, prepayment rates, securities/instruments prices, market indexes, operational or financial conditions of companies or other factors. There may be time limitations on the exercise of options or other rights in securities/instruments transactions. Past performance is not necessarily a guide to future performance. Estimates of future performance are based on assumptions that may not be realized. If provided, and unless otherwise stated, the closing price on the cover page is that of the primary exchange for the subject company's securities/instruments.

The fixed income research analysts, strategists or economists principally responsible for the preparation of Morgan Stanley Research have received compensation based upon various factors, including quality, accuracy and value of research, firm profitability or revenues (which include fixed income trading and capital markets profitability or revenues), client feedback and competitive factors. Fixed Income Research analysts', strategists' or economists' compensation is not linked to investment banking or capital markets transactions performed by Morgan Stanley or the profitability or revenues of particular trading desks.

The "Important Regulatory Disclosures on Subject Companies" section in Morgan Stanley Research lists all companies mentioned where Morgan Stanley owns $1 \%$ or more of a class of common equity securities of the companies. For all other companies mentioned in Morgan Stanley Research, Morgan Stanley may have an investment of less than $1 \%$ in securities/instruments or derivatives of securities/instruments of companies and may trade them in ways different from those discussed in Morgan Stanley Research. Employees of Morgan Stanley not involved in the preparation of Morgan Stanley Research may have investments in securities/instruments or derivatives of securities/instruments of companies mentioned and may trade them in ways different from those discussed in Morgan Stanley Research. Derivatives may be issued by Morgan Stanley or associated persons.

With the exception of information regarding Morgan Stanley, Morgan Stanley Research is based on public information. Morgan Stanley makes every effort to use reliable, comprehensive information, but we make no representation that it is accurate or complete. We have no obligation to tell you when opinions or information in Morgan Stanley Research change apart from when we intend to discontinue equity research coverage of a subject company. Facts and views presented in Morgan Stanley Research have not been reviewed by, and may not reflect information known to, professionals in other Morgan Stanley business areas, including investment banking personnel.

Morgan Stanley Research personnel may participate in company events such as site visits and are generally prohibited from accepting payment by the company of associated expenses unless pre-approved by authorized members of Research management.

Morgan Stanley may make investment decisions that are inconsistent with the recommendations or views in this report.

To our readers based in Taiwan or trading in Taiwan securities/instruments: Information on securities/instruments that trade in Taiwan is distributed by Morgan Stanley Taiwan Limited ("MSTL"). Such information is for your reference only. The reader should independently evaluate the investment risks and is solely responsible for their investment decisions. Morgan Stanley Research may not be distributed to the public media or quoted or used by the public media without the express written consent of Morgan Stanley. Any non-customer reader within the scope of Article 7-1 of the Taiwan Stock Exchange Recommendation Regulations accessing and/or receiving Morgan Stanley Research is not permitted to provide Morgan Stanley Research to any third party (including but not limited to related parties, affiliated companies and any other third parties) or engage in any activities regarding Morgan Stanley Research which may create or give the appearance of creating a conflict of interest. Information on securities/instruments that do not trade in Taiwan is for informational purposes only and is not to be construed as a recommendation or a solicitation to trade in such securities/instruments. MSTL may not execute transactions for clients in these securities/instruments.

Certain information in Morgan Stanley Research was sourced by employees of the Shanghai Representative Office of Morgan Stanley Asia Limited for the use of Morgan Stanley Asia Limited. Morgan Stanley is not incorporated under PRC law and the research in relation to this report is conducted outside the PRC. Morgan Stanley Research does not constitute an offer to sell or the solicitation of an offer to buy any securities in the PRC. PRC investors shall have the relevant qualifications to invest in such securities and shall be responsible for obtaining all relevant approvals, licenses, verifications and/or registrations from the relevant governmental authorities themselves. Neither this report nor any part of it is intended as, or shall constitute, provision of any consultancy or advisory service of securities investment as defined under PRC law. Such information is provided for your reference only.

Morgan Stanley Research is disseminated in Brazil by Morgan Stanley C.T.V.M. S.A. located at Av. Brigadeiro Faria Lima, 3600, 6th floor, São Paulo - SP, Brazil; and is regulated by the Comissao de Valores Mobiliarios; in Mexico by Morgan Stanley Mexico, Casa de Bolsa, S.A. de C.V which is regulated by Comision Nacional Bancaria y de Valores. Paseo de los Tamarindo 90, Torre 1, Col. Bosques de Las Lomas Floor 29, 05120 Mexico City; in Japan by Morgan Stanley MUFG Securities Co., Ltd. and, for Commodities related research reports only, Morgan Stanley Capital Group Japan Co., Ltd; in Hong Kong by Morgan Stanley Asia Limited (which accepts responsibility for its contents) and by Morgan Stanley Bank Asia Limited; in Singapore by Morgan Stanley Asia (Singapore) Pte. (Registration number 199206298Z) and/or Morgan Stanley Asia (Singapore) Securities Pte Ltd (Registration number 200008434H), regulated by the Monetary Authority of Singapore (which accepts legal responsibility for its contents and should be contacted with respect to any matters arising from, or in connection with, Morgan Stanley Research) and by Morgan Stanley Bank Asia Limited, Singapore Branch (Registration number T14FC0118); in Australia to "wholesale clients" within the meaning of the Australian Corporations Act by Morgan Stanley Australia Limited A.B.N. 67 003 734 576, holder of Australian financial services license No. 233742, which accepts responsibility for its contents; in Australia to "wholesale clients" and "retail clients" within the meaning of the Australian Corporations Act by Morgan Stanley Wealth Management Australia Pty Ltd (A.B.N. 19 009 145 555, holder of Australian financial services license No. 240813, which accepts responsibility for its contents; in Korea by Morgan Stanley & Co International plc, Seoul Branch; in India by Morgan Stanley India Company Private Limited having Corporate Identification No (CIN) U22990MH1998PTC115305, regulated by the Securities and Exchange Board of India ("SEBI") and holder of licenses as a Research Analyst (SEBI Registration No. INHOOOO01105); Stock Broker (SEBI Stock Broker Registration No. INZOOO244438), Merchant Banker (SEBI Registration No. INMOOOO11203), and depository participant with National Securities Depository Limited (SEBI Registration No. IN-DP-NSDL-567-2021) having registered office at Altimus, Level 39 & 40, Pandurang Budhkar Marg, Worli, Mumbai 400018, India; Telephone no. +91-22-6181000; Compliance Officer Details: Mr. Tejarshi Hardas, Tel. No.: +91-22-6181000 or Email: msic-compliance@morganstanley.com. Morgan Stanley India Company Private Limited (MSICPL) may use AI tools in providing research services. All recommendations contained herein are made by the duly qualified research analysts; in Canada by Morgan Stanley Canada Limited; in Germany and the European Economic Area where required by Morgan Stanley Europe S.E., authorised and regulated by Bundesanstalt fuer Finanzdienstleistungsaufsicht (BaFin) under the reference number 149169; in the US by Morgan Stanley & Co. LLC, which accepts responsibility for its contents. Morgan Stanley & Co. International plc, authorized by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the Prudential Regulation Authority, disseminates in the UK research that it has prepared, and research which has been prepared by any of its affiliates, only to persons who (i) are investment professionals falling within Article 19(5) of the Financial Services and Markets Act 2000 (Financial Promotion) Order 2005 (as amended, the "Order"); (ii) are persons who are high net worth entities falling within Article 49(2)(a) to (d) of the Order; or (iii) are persons to whom an invitation or inducement to engage in investment activity (within the meaning of section 21of the Financial Services and Markets Act 2000, as amended) may otherwise lawfully be communicated or caused to be communicated. RMB Morgan Stanley Proprietary Limited is a member

of the JSE Limited and A2X (Pty) Ltd. RMB Morgan Stanley Proprietary Limited is a joint venture owned equally by Morgan Stanley International Holdings Inc. and RMB Investment Advisory (Proprietary) Limited, which is wholly owned by FirstRand Limited. The information in Morgan Stanley Research is being disseminated by Morgan Stanley Saudi Arabia, regulated by the Capital Market Authority in the Kingdom of Saudi Arabia, and is directed at Sophisticated investors only.

The information in Morgan Stanley Research is being communicated by Morgan Stanley & Co. International plc (DIFC Branch), regulated by the Dubai Financial Services Authority (the DFSA) or by Morgan Stanley & Co. International plc (ADGM Branch), regulated by the Financial Services Regulatory Authority Abu Dhabi (the FSRA), and is directed at Professional Clients only, as defined by the DFSA or the FSRA, respectively. The financial products or financial services to which this research relates will only be made available to a customer who we are satisfied meets the regulatory criteria of a Professional Client. A distribution of the different MS Research ratings or recommendations, in percentage terms for Investments in each sector covered, is available upon request from your sales representative.

The information in Morgan Stanley Research is being communicated by Morgan Stanley & Co. International plc (QFC Branch), regulated by the Qatar Financial Centre Regulatory Authority (the QFCRA), and is directed at business customers and market counterparties only and is not intended for Retail Customers as defined by the QFCRA.

As required by the Capital Markets Board of Turkey, investment information, comments and recommendations stated here, are not within the scope of investment advisory activity. Investment advisory service is provided exclusively to persons based on their risk and income preferences by the authorized firms. Comments and recommendations stated here are general in nature. These opinions may not fit to your financial status, risk and return preferences. For this reason, to make an investment decision by relying solely to this information stated here may not bring about outcomes that fit your expectations.

The following companies do business in countries which are generally subject to comprehensive sanctions programs administered or enforced by the U.S. Department of the Treasury's Office of Foreign Assets Control ("OFAC") and by other countries and multi-national bodies: Samsung Electronics.

The trademarks and service marks contained in Morgan Stanley Research are the property of their respective owners. Third-party data providers make no warranties or representations relating to the accuracy, completeness, or timeliness of the data they provide and shall not have liability for any damages relating to such data. The Global Industry Classification Standard (GICS) was developed by and is the exclusive property of MSCI and S&P.

Morgan Stanley Research, or any portion thereof may not be reprinted, sold or redistributed without the written consent of Morgan Stanley.

Indicators and trackers referenced in Morgan Stanley Research may not be used as, or treated as, a benchmark under Regulation EU 2016/1011, or any other similar framework.

The issuers and/or fixed income products recommended or discussed in certain fixed income research reports may not be continuously followed. Accordingly, investors should regard those fixed income research reports as providing stand-alone analysis and should not expect continuing analysis or additional reports relating to such issuers and/or individual fixed income products. Morgan Stanley may hold, from time to time, material financial and commercial interests regarding the company subject to the Research report.

Registration granted by SEBl and certification from the National Institute of Securities Markets (NISM) in no way guarantee performance of the intermediary or provide any assurance of returns to investors. Investment in securities market are subject to market risks. Read all the related documents carefully before investing.

INDUSTRY COVERAGE: S. Korea Technology   

<table><tr><td>COMPANY (TICKER)</td><td>RATING (AS OF)</td><td>PRICE* (03/04/2026)</td></tr><tr><td>Ryan Kim</td><td></td><td></td></tr><tr><td>Ecopro BM (247540.KQ)</td><td>U (03/20/2023)</td><td>W165,600</td></tr><tr><td>Fadu Inc (440110.KQ)</td><td>O (09/21/2025)</td><td>W54,500</td></tr><tr><td>Hanmi Semiconductor Co. Ltd. (042700.KS)</td><td>O (08/16/2024)</td><td>W259,000</td></tr><tr><td>HD Hyundai Electric Co Ltd (267260.KS)</td><td>O (03/25/2025)</td><td>W871,000</td></tr><tr><td>Isu Petasys Co. Ltd. (007660.KS)</td><td>O (02/03/2025)</td><td>W98,800</td></tr><tr><td>L&amp;F Co Ltd (066970.KS)</td><td>E (04/03/2025)</td><td>W93,200</td></tr><tr><td>Leeno Industrial Inc. (058470.KQ)</td><td>O (04/03/2025)</td><td>W100,900</td></tr><tr><td>Lotte Energy Materials Corp (020150.KS)</td><td>U (04/03/2025)</td><td>W33,250</td></tr><tr><td>LS Electric (010120.KS)</td><td>O (01/22/2026)</td><td>W626,000</td></tr><tr><td>POSCO FUTURE M (003670.KS)</td><td>U (04/03/2025)</td><td>W185,200</td></tr><tr><td>SK IE Technology (361610.KS)</td><td>U (04/03/2025)</td><td>W20,500</td></tr><tr><td>Wonik IPS Co Ltd (240810.KQ)</td><td>O (08/08/2025)</td><td>W107,500</td></tr><tr><td>Shawn Kim</td><td></td><td></td></tr><tr><td>LG Display (034220.KS)</td><td>E (06/11/2025)</td><td>W11,000</td></tr><tr><td>LG Electronics (066570.KS)</td><td>E (04/07/2025)</td><td>W109,000</td></tr><tr><td>LG Innotek (011070.KS)</td><td>E (03/12/2025)</td><td>W246,000</td></tr><tr><td>Samsung Electro-Mechanics (009150.KS)</td><td>O (07/31/2025)</td><td>W362,500</td></tr><tr><td>Samsung Electronics (005935.KS)</td><td>O (11/18/2019)</td><td>W114,800</td></tr><tr><td>Samsung Electronics (005930.KS)</td><td>O (11/18/2019)</td><td>W172,200</td></tr><tr><td>Samsung SDI (006400.KS)</td><td>E (12/18/2024)</td><td>W351,000</td></tr><tr><td>Seoul Semiconductor (046890.KQ)</td><td>U (04/04/2018)</td><td>W8,400</td></tr><tr><td>SK hynix (000660.KS)</td><td>O (09/21/2025)</td><td>W849,000</td></tr></table>

Stock Ratings are subject to change. Please see latest research for each company.   
* Historical prices are not split adjusted.

© 2026 Morgan Stanley

更多一手调研纪要和海外投行研报数据加V：shuimu2026 更多一手调研纪要和海外投行研报数据加V：shuimu2026