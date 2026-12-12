# Tech Bytes | Asia Pacific

# DeepSeek – Doing More With Less

DeepSeek's latest innovation of Engram module reduces HBM constraints and infrastructure costs via decoupling storage from compute. This could address China's AI computing constraints, and demonstrates that the next AI frontier may not be simply bigger models but efficient hybrid architectures.

More mileage out of scarce GPU resources. DeepSeek decoupling "Conditional Memory" from compute (Engram) unlocks a new level of efficiency for Large Language Models. Engram is an approach to help ease memory constraints across AI infrastructure and efficiently "look up" essential information without overloading HBM, thereby freeing capacity for more complex reasoning tasks. Enhancing efficiency with existing GPU and system memory architectures potentially can reduce costly HBM upgrades. This technology may relieve pressure on expensive memory hardware for China where HBM access is constrained.

Implications. Better reasoning performance at lower infrastructure costs implies around 200GB system DRAM at minimum level vs. Vera Rubin system which already has 1.5TB DRAM per CPU, or about  $13\%$  higher use of commodity DRAM per system. Deep Seek's findings further suggest: (1) hybrid architectures outperform pure approaches with optimal models splitting sparse capacity between computation and memory; (2) infrastructure costs may shift from GPU to memory as compute-moderate configurations may offer better performance-per-dollar than pure GPU scaling; (3) reasoning improvements in AI exceed knowledge gains and suggests that memory's value extends beyond computing. Engram static memory off-loads to a scalable lookup system means higher DRAM content at the expense of HBM, in theory.

What's next? DeepSeek's next generation LLM V4 could be a major leap forward when released, particularly in coding and reasoning, utilizing Engram memory architecture. Like its predecessor, this model most likely can run on consumer hardware with consumer-grade hardware (RTX 5090) potentially sufficient. We look for V4 to demonstrate benchmark targets – especially in coding – inference cost comparisons with detailed hardware specifications.

Investment implications. By decoupling memory from compute, China is building LLMs that are not only smarter but structurally more efficient. China's AI market is still a fraction of the US in size, but its spending and adoption momentum suggest the upside may be underestimated – we continue to favor China memory and semicap localization theme via Naura (OW; Rmb514.2), AMEC (OW; Rmb364.32), and JCET (EW; Rmb49.49) covered by Charlie Chan and Daisy Dai.

MORGAN STANLEY & CO. INTERNATIONAL PLC+

Shawn Kim

Equity Analyst

Shawn.Kim@morganstanley.com +44 20 7677-1018

MORGAN STANLEY TAIWAN LIMITED+

Charlie Chan

Equity Analyst

Charlie.Chan@morganstanley.com +886 2 2730-1725

MORGAN STANLEY ASIA LIMITED+

Daisy Dai, CFA

Equity Analyst

Daisy.Dai@morganstanley.com +852 2848-7310

Duan Liu

Equity Analyst

Duan.Liu@morganstanley.com +852 2239-7357

Michelle Kim

Research Associate

Michelle.Kim1@morganstanley.com +852 3963-0183

# S. KOREA TECHNOLOGY

Asia Pacific

Industry View Attractive

Morgan Stanley does and seeks to do business with companies covered in Morgan Stanley Research. As a result, investors should be aware that the firm may have a conflict of interest that could affect the objectivity of Morgan Stanley Research. Investors should consider Morgan Stanley Research as only a single factor in making their investment decision.

For analyst certification and other important disclosures, refer to the Disclosure Section, located at the end of this report.

$+ =$  Analysts employed by non-U.S. affiliates are not registered with FINRA, may not be associated persons of the member and may not be subject to FINRA restrictions on communications with a subject company, public appearances and trading securities held by a research analyst account.

# China AI – Smarter Is Not Necessarily Bigger

The next frontier for AI computing may not be simply bigger models but smarter architectural choices, and hybrid architectures for optimal AI systems. China-based AI company, DeepSeek, is making a case where the next leap in AI capabilities may not come from more GPUs but from learning how to think around constraints. Incorporating innovations on the efficiency front such as the recent DeepSeek 'Conditional Memory' principles into its architectures could result in the next generation of foundation models delivering substantially better reasoning performance at lower infrastructure costs.

China AI - closing the performance gap via efficiency... Over the past two years, China's leading AI models have rapidly closed the performance gap with frontier models like ChatGPT 5.2, despite operating under significantly tighter constraints on advanced compute, hardware access, and training scale. Rather than relying on brute-force parameter growth, these models emphasize efficiency-driven innovations, including sparse Mixture-of-Experts (MoE) architectures, aggressive optimization of training and inference pipelines, long-context attention mechanisms, and targeted data curation for reasoning and coding tasks.

... with DeepSeek's Engram. Modern transformers are not good at remembering and highly inefficient at recalling a simple static fact. For example, simple query such as "London is in England" requires retrieval through expensive computation, consuming multiple layers of attention and feed-forward networks just to reconstruct a static (a fact) pattern. This wastes valuable computing resources or trivial operations that could be handled by a simple lookup. Engram is a solution separating static memory from dynamic reasoning to stop wasting GPU cycles by introducing "Conditional Memory" to work alongside MoE's conditional computation. Instead of keeping everything in memory at once, the AI uses memory only when needed, separating storage from computation to reduce strain on the system.

Investment implications. The next wave of AI advancement may come not from those with the biggest GPU clusters, but from those with the most efficient solutions to fundamental problems. By reallocating part of model growth from expensive neural computation to cheap, scalable embedding memory that can be off-loaded to CPU or system memory (DRAM), this architecture allows the models to extract more capability per unit of GPU FLOPs. Although the paper does not explicitly state so, a 100B Engram (assuming 2bytes per parameter under FP16/BF16) implies around 200GB system DRAM at minimum level vs. Vera Rubin system already has 1.5TB DRAM per CPU.

Exhibit 1: China memory supply chain  
![](images/5cbec30d8f382c56ca5b2935ac9ac71446c658b59196ef257af3ac55a1499b19.jpg)  
Source: Company data, Morgan Stanley Research

How does it work? The unique idea behind Engram is to keep the main LLM on the GPU but off-load a 'library' of the model's stored information into a separate memory via commodity DRAM, which the model can use on a just-in-time basis. Engram minimizes the amount of high-speed memory (HBM) required to more efficient memory usage. The method separates static pattern storage from dynamic computation, enhancing the Transformer backbone without increasing FLOPs or parameter counts. This mechanism allows memory capacity to scale linearly across multiple GPUs while supporting asynchronous pre-fetching during inference.

China AI long-term implications. As a result, several Chinese models now achieve comparable scores to global frontier systems on standardized benchmarks such as MMLU, GPQA, and SWE-Bench-style coding evaluations, often at a fraction of the compute cost. This trajectory suggests that China's AI development is increasingly shaped by a "constraint-induced innovation" dynamic, where limited access to cutting-edge hardware accelerates progress in algorithmic efficiency, system design, and deployment pragmatism. In the long run, this may produce AI ecosystems that are more cost-effective, scalable, and adaptable, with strategic implications for global competition by lowering the marginal cost of high-level intelligence and reducing reliance on unrestricted compute growth.

Exhibit 2: Chinese AI Model performance vs. ChatGPT 5.2  

<table><tr><td>Feature / Model</td><td>DeepSeq-V3.2</td><td>Qwen-3 (Alibaba)</td><td>Doudan-Sned-1.8</td><td>Kimi-K2</td><td>GLM-4.5</td><td>MinMax-M2</td><td>ChatGPT5.2</td></tr><tr><td>Release Date</td><td>Sep-25</td><td>Apr-25</td><td>Dec-25</td><td>Jul-25</td><td>Jul-25</td><td>Oct-25</td><td>Dec-25</td></tr><tr><td>Context Length</td><td>~128K</td><td>128~256K</td><td>256K</td><td>256K</td><td>~130K</td><td>~200K</td><td>~2M+</td></tr><tr><td>Multimodal</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr><tr><td>Open Source</td><td>Yes</td><td>Yes</td><td>No</td><td>Yes</td><td>Yes</td><td>Yes</td><td>No</td></tr><tr><td>MMLU (%)</td><td>~88.5</td><td>~92+</td><td>~92</td><td>~87</td><td>~80-85</td><td>~90+</td><td>~92</td></tr><tr><td>GPQA (%)</td><td>~82</td><td>~87+</td><td>~83</td><td>~85</td><td>~77-80</td><td>~85+</td><td>~89+</td></tr><tr><td>Coding(% SWE-Bench.)</td><td>~72</td><td>~88+</td><td>~72</td><td>~84</td><td>~65-70</td><td>~78-82</td><td>~72</td></tr><tr><td>Key Strength Reasoning + efficiency</td><td>Broad &amp; multimodal</td><td>Deep thinking</td><td>Coding + agents</td><td>Tools &amp; reasoning</td><td>Long contexts + coding</td><td>Broad task coverage</td><td></td></tr></table>

Source: Company data, Morgan Stanley Research

# DeepSeek: A Closer Look at Conditional Memory via Scalable Lookup

# DeepSeek Engram - more efficiency by decoupling memory storage from computation.

DeepSeek released its latest research paper Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models on January 12, 2026. Today's frontier LLMs mostly scale using Mixture-of-Experts (MoE): lots of parameters exist, but only a small subset ("experts") activate per token, keeping compute manageable. This new research introduces conditional memory as a complementary sparsity axis to further enhance the network for complex reasoning without adding extra burden on computation

resources. It introduces a modernized N-gram embedding system called Engram, which takes the recent token context (like 2-3 token suffixes), hashes it, and retrieves a small number of embeddings in O(1) time, then merges that with the model's hidden state via a gating mechanism.

It means scaling model capacity by growing giant embedding tables that are cheap to access per token because you only retrieve a fixed small number of entries, so compute stays flat while parameters grow. According to the paper, this new structure will mean:

- Better accuracy at same compute and same total parameters  
- Optimized compute vs. memory usage through a U-shaped curve allocation law  
- Long-context gets a big boost by letting Engram handle local stereotyped patterns, attention has more "bandwidth" for global context, improving long-context retrieval/reasoning.  
- Offload memory cheaply as Engram's lookup indices depend only on the token sequence (deterministic), so the model can prefetch memory from host (CPU) while the GPU runs earlier layers.

Engram showed stronger benchmark performance when tested on 27bn parameter model and demonstrated improved long-context handling. This has been a weak spot for many large models given that handling long inputs makes AI more useful.

Engram makes better use of GPUs. In effect, it offers a credible path to economically narrow the performance gap with US frontier models without matching them chip-for-chip, reducing dependence on cutting-edge HBM-rich accelerators. Strategically, this suggests China's AI progress may increasingly hinge not on closing the hardware gap directly, but on algorithmic and systems-level innovations that bypass hardware bottlenecks, with DeepSeek emerging as a leading example of how software efficiency can partially offset geopolitical and supply-chain constraints.

![](images/7bf356d3a7c6a98786b3a21e82fa7bfbbe0b9e5931ea467c4b715d65ee6d3173.jpg)  
Exhibit 3: Engram is off-loaded to CPU and host memory (DRAM)  
(a) Engram at training

![](images/94043ec178b79013e7c6089976fe555e9a69821689351f37f5891e98a3d041a1.jpg)  
(b) Engram at inference

Exhibit 4: Embedded Scaling vs. RAG vs. KV Cache  

<table><tr><td>Dimension</td><td>Embedding Scaling</td><td>RAG</td><td>KV Cache</td></tr><tr><td>Memory type</td><td>Parametric</td><td>Non-parametric</td><td>Ephemeral</td></tr><tr><td>Lifetime</td><td>Persistent</td><td>Persistent</td><td>Per request</td></tr><tr><td>Location</td><td>Model weights</td><td>External store</td><td>GPU / host</td></tr><tr><td>Access</td><td>O(1) lookup</td><td>Search + prompt</td><td>Attention</td></tr><tr><td>Scales with</td><td># embeddings</td><td>Corpus size</td><td>Context length</td></tr><tr><td>Affects FLOPs</td><td>No</td><td>Yes (indirect)</td><td>No (but memory heavy)</td></tr><tr><td>Increases KV Cache</td><td>No</td><td>Yes</td><td>It is KV Cache</td></tr><tr><td>Best for</td><td>Static knowledge</td><td>Fresh / long docs</td><td>Reasoning state</td></tr></table>

Source: Morgan Stanley Research

# Valuation Methodology and Risks

# NAURA Technology Group Co Ltd (002371.SZ)

We use a residual income model to value NAURA. Our base case assumptions are:

WACC of  $10.1\%$  derived from a risk-free rate of  $2.0\%$ , beta of 1.35 and a market risk premium of  $6.0\%$ .  
Intermediate growth rate of  $14\%$ .  
Terminal growth rate of  $5\%$ .

# Risks to Upside

Stronger-than-expected semi capex cycle in China  
Faster-than-expected R&D, leading to substantial market share increases for NAURA  
Tight production capacity in chips, leading to faster capacity expansion by fabs

# Risks to Downside

Slowdown in China's semi capex cycle  
NAURA's market share declines  
■ Weakening demand in automotive, factory automation, IoT, etc, resulting in oversupply of chips

# JCET Group Co Ltd (600584.SS)

Base case, residual income model. We assume a cost of equity of  $8.6\%$  (risk free rate of  $2\%$ , equity risk premium  $5.5\%$  and beta of  $1.2\%$ ), an intermediate growth rate of  $12.5\%$ , and a terminal growth rate of  $4.0\%$ .

# Risks to Upside

Better-than-expected demand for communications, computing, and consumer electronics  
Providing 2.5D/3D advanced packaging sooner than we expect  
Faster-than-expected share gains

# Risks to Downside

- Worse-than-expected demand for communications, computing, and consumer electronics  
Providing 2.5D/3D advanced packaging later than we expect  
Slower-than-expected share gains

# Advanced Micro-Fabrication Equipment Inc (688012.SS)

Base case, residual income model. We assume a  $6.2\%$  cost of equity, a medium-term growth rate of  $14\%$  (was  $12\%$ ) and a terminal growth rate of  $4.0\%$ . We believe these assumptions are justified, given AMEC's structural position in the Chinese semiconductor equipment industry, allowing it to grasp opportunities coming from any fab expansions.

# Risks to Upside

Stronger-than-expected semi market  
Faster-than-expected product development  
Acceleration in China's local demand

# Risks to Downside

Weak semi demand, leading vendors to compete on pricing  
- Slower-than-expected product development  
Deceleration in China's local demand

更多一手调研纪要和海外投行研报数据加V：shuimu2026更多一手调研纪要和海外投行研报数据加V：shuimu2026

# Disclosure Section

The information and opinions in Morgan Stanley Research were prepared or are disseminated by Morgan Stanley Asia Limited (which accepts the responsibility for its contents) and/or Morgan Stanley Asia (Singapore) Pte. (Registration number 199206298Z) and/or Morgan Stanley Asia (Singapore) Securities Pte Ltd (Registration number 200008434H), regulated by the Monetary Authority of Singapore (which accepts legal responsibility for its contents and should be contacted with respect to any matters arising from, or in connection with, Morgan Stanley Research), and/or Morgan Stanley Taiwan Limited and/or Morgan Stanley & Co International plc, Seoul Branch, and/or Morgan Stanley Australia Limited (A.B.N. 67 003734576, holder of Australian financial services license No. 233742, which accepts responsibility for its contents), and/or Morgan Stanley Wealth Management Australia Pty Ltd (A.B.N. 19 009 145 555, holder of Australian financial services license No. 240813, which accepts responsibility for its contents), and/or Morgan Stanley India Company Private Limited having Corporate Identification No (CIN) U22990MH1998PTC115305, regulated by the Securities and Exchange Board of India ("SEBI") and holder of licenses as a Research Analyst (SEBI Registration No. INH000001105); Stock Broker (SEBI Stock Broker Registration No. INZ000244438), Merchant Banker (SEBI Registration No. INM000011203), and depository participant with National Securities Depository Limited (SEBI Registration No. IN-DP-NSDL-567-2021) having registered office at Altimus, Level 39 & 40, Pandurang Budhkar Marg, Worli, Mumbai 400018, India; Telephone no. +91-22-61181000; Compliance Officer Details: Mr. Tejarshi Hardas, Tel. No.: +91-22-61181000 or Email: tejarshi.hardas@morganstanley.com; Grievance officer details: Mr. Tejarshi Hardas, Tel. No.: +91-22-61181000 or Email: msic-compliance@morganstanley.com which accepts the responsibility for its contents and should be contacted with respect to any matters arising from, or in connection with, Morgan Stanley Research, and their affiliates (collectively, "Morgan Stanley"). Morgan Stanley India Company Private Limited (MSICPL) may use AI tools in providing research services. All recommendations contained herein are made by the duly qualified research analysts.

For important disclosures, stock price charts and equity rating histories regarding companies that are the subject of this report, please see the Morgan Stanley Research Disclosure Website at www.morganstanley.com/eqr/disclosures/webapp/generalresearch, or contact your investment representative or Morgan Stanley Research at 1585 Broadway, (Attention: Research Management), New York, NY, 10036 USA.

For valuation methodology and risks associated with any recommendation, rating or price target referenced in this research report, please contact the Client Support Team as follows: US/Canada +1800 303-2495; Hong Kong +852 2848-5999; Latin America +1 718 754-5444 (U.S); London +44 (O)20-7425-8169; Singapore +65 6834-6860; Sydney +61 (O)2-9770-1505; Tokyo +81 (O)3-6836-9000. Alternatively you may contact your investment representative or Morgan Stanley Research at 1585 Broadway, (Attention: Research Management), New York, NY 10036 USA.

# Analyst Certification

The following analysts hereby certify that their views about the companies and their securities discussed in this report are accurately expressed and that they have not received and will not receive direct or indirect compensation in exchange for expressing specific recommendations or views in this report: Charlie Chan; Daisy Dai, CFA; Shawn Kim; Duan Liu.

# Global Research Conflict Management Policy

Morgan Stanley Research has been published in accordance with our conflict management policy, which is available at www.morganstanley.com/institutional/research/conflictpolicies. A Portuguese version of the policy can be found at www.morganstanley.com.br

# Important Regulatory Disclosures on Subject Companies

As of December 31, 2025, Morgan Stanley beneficially owned  $1 \%$  or more of a class of common equity securities of the following companies covered in Morgan Stanley Research: Advanced Micro.

Within the last 12 months, Morgan Stanley managed or co-managed a public offering (or 144A offering) of securities of LG Electronics, SK hynix.

Within the last 12 months, Morgan Stanley has received compensation for investment banking services from LG Electronics, Samsung SDI, SK hynix.

In the next 3 months, Morgan Stanley expects to receive or intends to seek compensation for investment banking services from Ecopro BM, HDHyundai Electric Co Ltd, L&FCo Ltd, LG Display, LG Electronics, Samsung Electronics, Samsung SDI, SK hynix.

Within the last 12 months, Morgan Stanley has provided or is providing investment banking services to, or has an investment banking client relationship with, the following company: Ecopro BM, HD Hyundai Electric Co Ltd, L&F Co Ltd, LG Display, LG Electronics, Samsung Electronics, Samsung SDI, SK hynix.

The equity research analysts or strategists principally responsible for the preparation of Morgan Stanley Research have received compensation based upon various factors, including quality of research, investor client feedback, stock picking, competitive factors, firm revenues and overall investment banking revenues. Equity Research analysts' or strategists' compensation is not linked to investment banking or capital markets transactions performed by Morgan Stanley or the profitability or revenues of particular trading desks.

Morgan Stanley and its affiliates do business that relates to companies/instruments covered in Morgan Stanley Research, including market making, providing liquidity, fund management, commercial banking, extension of credit, investment services and investment banking. Morgan Stanley sells to and buys from customers the securities/instruments of companies covered in Morgan Stanley Research on a principal basis. Morgan Stanley may have a position in the debt of the Company or instruments discussed in this report. Morgan Stanley trades or may trade as principal in the debt securities (or in related derivatives) that are the subject of the debt research report.

Certain disclosures listed above are also for compliance with applicable regulations in non-US jurisdictions.

# STOCK RATINGS

Morgan Stanley uses a relative rating system using terms such as Overweight, Equal-weight, Not-Rated or Underweight (see definitions below). Morgan Stanley does not assign ratings of Buy, Hold or Sell to the stocks we cover. Overweight, Equal-weight, Not-Rated and Underweight are not the equivalent of buy, hold and sell. Investors should carefully read the definitions of all ratings used in Morgan Stanley Research. In addition, since Morgan Stanley Research contains more complete information concerning the analyst's views, investors should carefully read Morgan Stanley Research, in its entirety, and not infer the contents from the rating alone. In any case, ratings (or research) should not be used or relied upon as investment advice. An investor's decision to buy or sell a stock should depend on individual circumstances (such as the investor's existing holdings) and other considerations.

# Global Stock Ratings Distribution

(as of December 31, 2025)

The Stock Ratings described below apply to Morgan Stanley's Fundamental Equity Research and do not apply to Debt Research produced by the Firm.

For disclosure purposes only (in accordance with FINRA requirements), we include the category headings of Buy, Hold, and Sell alongside our ratings of Overweight, Equal-weight, Not-Rated and Underweight. Morgan Stanley does not assign ratings of Buy, Hold or Sell to the stocks we cover. Overweight, Equal-weight, Not-Rated and Underweight are not the equivalent of buy, hold, and sell but represent recommended relative weightings (see definitions below). To satisfy regulatory requirements, we correspond Overweight, our most positive stock rating, with a buy recommendation; we correspond Equal-weight and Not-Rated to hold and Underweight to sell recommendations, respectively.

<table><tr><td></td><td colspan="2">Coverage Universe</td><td colspan="3">Investment Banking Clients (IBC)</td><td colspan="2">Other Material Investment ServicesClients (MISC)</td></tr><tr><td>Stock RatingCategory</td><td>Count</td><td>% of Total</td><td>Count</td><td>% of Total IBC</td><td>% of RatingCategory</td><td>Count</td><td>% of Total OtherMISC</td></tr><tr><td>Overweight/Buy</td><td>1519</td><td>41%</td><td>415</td><td>48%</td><td>27%</td><td>674</td><td>42%</td></tr><tr><td>Equal-weight/Hold</td><td>1583</td><td>43%</td><td>362</td><td>42%</td><td>23%</td><td>720</td><td>45%</td></tr><tr><td>Not-Rated/Hold</td><td>4</td><td>0%</td><td>1</td><td>0%</td><td>25%</td><td>1</td><td>0%</td></tr><tr><td>Underweight/Sell</td><td>564</td><td>15%</td><td>87</td><td>10%</td><td>15%</td><td>216</td><td>13%</td></tr><tr><td>Total</td><td>3,670</td><td></td><td>865</td><td></td><td></td><td>1611</td><td></td></tr></table>

Data include common stock and ADRs currently assigned ratings. Investment Banking Clients are companies from whom Morgan Stanley received investment banking compensation in the last 12 months. Due to rounding off of decimals, the percentages provided in the  $\%$  of total" column may not add up to exactly 100 percent.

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

Advanced Micro-Fabrication Equipment Inc (688012.SS) - As of 01/21/26 GMT in CNY Industry : Greater China Technology Semiconductors  
![](images/f1bf79e5fcadce258b5c3cd84797dacd850f05b1c12665a17b5d206b0fe409ae.jpg)  
Stock Rating History: 1/1/21: U/I; 8/26/21: E/I; 10/12/21: E/C; 1/25/22: O/C; 10/4/22: O/A; 10/18/22: E/A; 2/22/23: U/I; 7/7/23: U/A; 11/6/23: O/A; 7/21/24: O/I; 7/14/25: O/A  
Price Target History: 7/20/20 : 188; 1/12/21 : 135; 6/11/21 : 116; 8/26/21 : 180; 8/12/22 : 175; 10/18/22 : 90; 2/22/23 : 85; 4/4/23 : 95; 11/6/23 : 200; 12/11/23 : 240; 8/30/24 : 210; 9/23/24 : 168; 10/30/24 : 192; 11/7/24 : 240; 12/5/24 : 260; 4/18/25 : 250; 5/27/25 : 228; 7/7/25 : 238; 8/31/25 : 250; 10/16/25 : 328; 11/3/25 : 320

Source: Morgan Stanley Research Date Format: MM/DD/YY Price Target No Price Target Assigned (NA)

Stock Price (Not Covered by Current Analyst) - Stock Price (Covered by Current Analyst)

Stock and Industry Ratings (abbreviations below) appear as  $\spadesuit$  Stock Rating/Industry View

Stock Ratings: Overweight (O) Equal-weight (E) Underweight (U) Not-Rated (NR) No Rating Available (NA)

Industry View: Attractive (A) In-line (I) Cautious (C) No Rating (NR)

Effective January 13, 2014, the stocks covered by Morgan Stanley Asia Pacific will be rated relative to the analyst's industry (or industry team's) coverage.

Effective January 13, 2014, the industry view benchmarks for Morgan Stanley Asia Pacific are as follows: relevant MSCI country index or MSCI sub-regional index or MSCI AC Asia Pacific ex Japan Index.

JCET Group Co Ltd (600584.SS) - As of 01/21/26 GMT in CNY Industry : Greater China Technology Semiconductors  
![](images/0bfc6c1fca1c09631929909f545a4722bb33f206919a8996219675a079de1a15.jpg)  
Stock Rating History: 1/1/21 : E/I; 10/12/21 : U/C; 10/4/22 : U/A; 2/22/23 : U/I; 7/7/23 : E/A; 7/21/24 : E/I; 9/25/24 : U/I; 7/14/25 : U/A; 1/16/26 : E/A  
Price Target History: 10/26/20 : 36; 1/12/21 : 40; 10/12/21 : 30; 1/24/22 : 25; 7/20/22 : 21; 7/7/23 : 30.8; 1/30/24 : 25.8; 8/26/24 : 28; 9/25/24 : 22.7; 4/21/25 : 23.5; 1/16/26 : 48.5

Source: Morgan Stanley Research Date Format: MM/DD/YY Price Target No Price Target Assigned (NA)

Stock Price (Not Covered by Current Analyst) Stock Price (Covered by Current Analyst)

Stock and Industry Ratings (abbreviations below) appear as  $\spadesuit$  Stock Rating/Industry View

Stock Ratings: Overweight (O) Equal-weight (E) Underweight (U) Not-Rated (NR) No Rating Available (NA)

Industry View: Attractive (A) In-line (I) Cautious (C) No Rating (NR)

Effective January 13, 2014, the stocks covered by Morgan Stanley Asia Pacific will be rated relative to the analyst's industry (or industry team's) coverage.

Effective January 13, 2014, the industry view benchmarks for Morgan Stanley Asia Pacific are as follows: relevant MSCI country index or MSCI sub-regional index or MSCI AC Asia Pacific ex Japan Index.

NAURA Technology Group Co Ltd (002371.SZ) - As of 01/21/26 GMT in CNY  
Industry : Greater China Technology Semiconductors  
![](images/a7d6f6666594c41654149b7cdd24e32946cbff90d07847a3ac0a349b0cebcc67.jpg)  
Stock Rating History: 1/1/21 : /I; 10/12/21 : /C; 12/21/21 : U/C; 6/1/22 : NA/C; 10/4/22 : NA/A; 11/23/22 : E/A; 2/22/23 : E/I;  
7/7/23:E/A;11/6/23:0/A;7/21/24:0/I;7/14/25:0/A  
Price Target History: 12/21/21 : 196.74; 6/1/22 : NA; 11/23/22 : 200; 2/22/23 : 177.78; 11/6/23 : 237.04; 12/11/23 : 244.44;  
6/13/24:311.11;9/23/24:296.3;10/30/24:333.33;11/7/24:377.78;12/5/24:381.48;5/21/25:385.19;7/7/25:408;  
9/1/25:450;10/16/25:480

Source: Morgan Stanley Research Date Format: MM/DD/YY Price Target No Price Target Assigned (NA)

Stock Price (Not Covered by Current Analyst) - Stock Price (Covered by Current Analyst)

Stock and Industry Ratings (abbreviations below) appear as  $\clubsuit$  Stock Rating/Industry View

Stock Ratings: Overweight (O) Equal-weight (E) Underweight (U) Not-Rated (NR) No Rating Available (NA)

Industry View: Attractive (A) In-line (I) Cautious (C) No Rating (NR)

Effective January 13, 2014, the stocks covered by Morgan Stanley Asia Pacific will be rated relative to the analyst's industry (or industry team's) coverage.

Effective January 13, 2014, the industry view benchmarks for Morgan Stanley Asia Pacific are as follows: relevant MSCI country index or MSCI sub-regional index or MSCI AC Asia Pacific ex Japan Index.

# Important Disclosures for Morgan Stanley Smith Barney LLC Customers

Important disclosures regarding any material conflict of interest that can reasonably be expected to have influenced Morgan Stanley Smith Barney LLC's choice of a third-party research provider or the subject company of a third-party research report, are available on the Morgan Stanley Wealth Management disclosure website at www.morganstanley.com/online/researchdisclosures.

For Morgan Stanley specific disclosures, you may refer to https://www.morganstanley.com/eqr/disclosures/webapp/generalresearch.

Each Morgan Stanley research report is reviewed and approved on behalf of Morgan Stanley Smith Barney LLC. This review and approval is conducted by the same person who reviews the research report on behalf of Morgan Stanley. This could create a conflict of interest.

# Other Important Disclosures

m  t   t  i  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t 0

Morgan Stanley is not acting as a municipal advisor and the opinions or views contained herein are not intended to be, and do not constitute, advice within the meaning of Section 975 of the Dodd-Frank Wall Street Reform and Consumer Protection Act.

m your sales representative or go to Matrix at http://www.morganstanley.com/matrix.

Morgan Stanley Research is provided to our clients through our proprietary research portal on Matrix and also distributed electronically by Morgan Stanley to clients. Certain, but not all, Morgan Stanley Research products are also made available to clients through third-party vendors or redistributed to clients through alternate electronic means as a convenience. For access to all available Morgan Stanley Research, please contact your sales representative or go to Matrix at http://www.morganstanley.com/matrix.

Any access and/or use of Morgan Stanley Research is subject to Morgan Stanley's Terms of Use (http://www.morganstanley.com/terms.html). By accessing and/or using Morgan Stanley Research, you are indicating that you have read and agree to be bound by our Terms of Use (http://www.morganstanley.com/terms.html). In addition you consent to Morgan Stanley processing your personal data and using cookies in accordance with our Privacy Policy and our Global Cookies Policy (http://www.morganstanley.com/privacy_pledge.html), including for the purposes of setting your preferences and to collect readership data so that we can deliver better and more personalized service and products to you. To find out more information about how Morgan Stanley processes personal data, how we use cookies and how to reject cookies see our Privacy Policy and our Global Cookies Policy (http://www.morganstanley.com/privacy_pledge.html). Please use the provided link to review the Terms and Conditions and Most Important Terms and Conditions for Morgan Stanley India Company Private Limited (https://www.morganstanley.com/assets/pdfs/about-us-global-offices/india/Terms_and_conditions.pdf) and the following link to review the audit report (https://www.morganstanley.com/assets/pdfs/about-us-global-offices/india/Research_Audit_Report.pdf).

If you do not agree to our Terms of Use and/or if you do not wish to provide your consent to Morgan Stanley processing your personal data or using cookies please do not access our research.

Morgan Stanley Research does not provide individually tailored investment advice. Morgan Stanley Research has been prepared without regard to the circumstances and objectives of those who receive it. Morgan Stanley recommends that investors independently evaluate particular investments and strategies, and encourages investors to seek the advice of a financial adviser. The appropriateness of an investment or strategy will depend on an investor's circumstances and objectives. The securities, instruments, or strategies discussed in Morgan Stanley Research may not be suitable for all investors, and certain investors may not be eligible to purchase or participate in some or all of them. Morgan Stanley Research is not an offer to buy or sell or the solicitation of an offer to buy or sell any security/instrument or to participate in any particular trading strategy. The value of and income from your investments may vary because of changes in interest rates, foreign exchange rates, default rates, prepayment rates, securities/instruments prices, market indexes, operational or financial conditions of companies or other factors. There may be time limitations on the exercise of options or other rights in securities/instruments transactions. Past performance is not necessarily a guide to future performance. Estimates of future performance are based on assumptions that may not be realized. If provided, and unless otherwise stated, the closing price on the cover page is that of the primary exchange for the subject company's securities/instruments.

The fixed income research analysts, strategists or economists principally responsible for the preparation of Morgan Stanley Research have received compensation based upon various factors, including quality, accuracy and value of research, firm profitability or revenues (which include fixed income trading and capital markets profitability or revenues), client feedback and competitive factors. Fixed Income Research analysts', strategists' or economists' compensation is not linked to investment banking or capital markets transactions performed by Morgan Stanley or the profitability or revenues of particular trading desks.

The "Important Regulatory Disclosures on Subject Companies" section in Morgan Stanley Research lists all companies mentioned where Morgan Stanley owns  $1 \%$  or more of a class of common equity securities of the companies. For all other companies mentioned in Morgan Stanley Research, Morgan Stanley may have an investment of less than  $1 \%$  in securities/instruments or derivatives of securities/instruments of companies and may trade them in ways different from those discussed in Morgan Stanley Research. Employees of Morgan Stanley not involved in the preparation of Morgan Stanley Research may have investments in securities/instruments or derivatives of securities/instruments of companies mentioned and may trade them in ways different from those discussed in Morgan Stanley Research. Derivatives may be issued by Morgan Stanley or associated persons.

With the exception of information regarding Morgan Stanley, Morgan Stanley Research is based on public information. Morgan Stanley makes every effort to use reliable, comprehensive information, but we make no representation that it is accurate or complete. We have no obligation to tell you when opinions or information in Morgan Stanley Research change apart from when we intend to discontinue equity research coverage of a subject company. Facts and views presented in Morgan Stanley Research have not been reviewed by, and may not reflect information known to, professionals in other Morgan Stanley business areas, including investment banking personnel.

Morgan Stanley Research personnel may participate in company events such as site visits and are generally prohibited from accepting payment by the company of associated expenses unless pre-approved by authorized members of Research management.

Morgan Stanley may make investment decisions that are inconsistent with the recommendations or views in this report.

To our readers based in Taiwan or trading in Taiwan securities/instruments information on securities/instruments that trade in Taiwan is distributed by Morgan Stanley Taiwan Limited (MSTL). Such information is for your reference only. The reader should independently evaluate the investment risks and is solely responsible for their investment decisions. Morgan Stanley Research may not be distributed to the public media or quoted or used by the public media without the express written consent of Morgan Stanley. Any non-customer review within the scope of Article 7-1 of the Taiwan Stock Exchange Recommendation Regulations accessing and/or receiving Morgan Stanley Research is not permitted to provide Morgan Stanley Research to any third party (including but not limited to related parties, affiliated companies and any other third parties) or engage in any activities regarding Morgan Stanley Research which may create or give the appearance of creating a conflict of interest. Information on securities/instruments that do not trade in Taiwan is for informational purposes only and is not to be construed as a recommendation or a solicitation to trade in such securities/instruments. MSTL may not execute transactions for clients in these securities/instruments.

Crt   t  r   t  st  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  d   e   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   d   f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f     f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f       f         o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o    o

Morgan Stanley Research is disseminated in Brazil by Morgan Stanley C.T.V.M. S.A. located at Av. Brigadeiro Faria Lima, 3600, 6th floor, São Paulo - SP, Brazil; and is regulated by the Comissao de Valores Mobiliarios; in Mexico by Morgan Stanley Mexico, Casa de Bolsa, S.A. de C.V which is regulated by Comision Nacional Bancaria y de Valores. Paseo de los Tamarindo 90, Torre 1, Col. Bosques de Las Lomas Floor 29, 05120 Mexico City; in Japan by Morgan Stanley MUFG Securities Co., Ltd. and, for Commodities related research reports only, Morgan Stanley Capital Group Japan Co., Ltd; in Hong Kong by Morgan Stanley Asia Limited (which accepts responsibility for its contents) and by Morgan Stanley Bank Asia Limited; in Singapore by Morgan Stanley Asia (Singapore) Pte. (Registration number 199206298Z) and/or Morgan Stanley Asia (Singapore) Securities Pte Ltd (Registration number 200008434H), regulated by the Monetary Authority of Singapore (which accepts legal responsibility for its contents and should be contacted with respect to any matters arising from, or in connection with, Morgan Stanley Research) and by Morgan Stanley Bank Asia Limited, Singapore Branch (Registration number T14FC0118); in Australia to "wholesale clients" within the meaning of the Australian Corporations Act by Morgan Stanley Australia Limited A.B.N. 67 003 734 576, holder of Australian financial services license No. 233742, which accepts responsibility for its contents; in Australia to "wholesale clients" and "retail clients" within the meaning of the Australian Corporations Act by Morgan Stanley Wealth Management Australia Pty Ltd (A.B.N. 19 009 145 555, holder of Australian financial services license No. 240813, which accepts responsibility for its contents; in Korea by Morgan Stanley & Co International plc, Seoul Branch; in India by Morgan Stanley India Company Private Limited having Corporate Identification No (CIN) U22990MH1998PTC115305, regulated by the Securities and Exchange Board of India ("SEBI") and holder of licenses as a Research Analyst (SEBI Registration No. INH000001105); Stock Broker (SEBI Stock Broker Registration No. INZ000244438), Merchant Banker (SEBI Registration No. INMOO0011203), and depository participant with National Securities Depository Limited (SEBI Registration No. IN-DP-NSDL-567-2021) having registered office at Altimus, Level 39 & 40, Pandurang Budhkar Marg, Worli, Mumbai 400018, India; Telephone no. +91-22-6181000; Compliance Officer Details: Mr. Tejarshi Hardas, Tel. No.: +91-22-6181000 or Email: tejarshi.hardas@morganstanley.com; Grievance officer details: Mr. Tejarshi Hardas, Tel. No.: +91-22-6181000 or Email: msic-compliance@morganstanley.com. Morgan Stanley India Company Private Limited (MSICPL) may use AI tools in providing research services. All recommendations contained herein are made by the duly qualified research analysts; in Canada by Morgan Stanley Canada Limited; in Germany and the European Economic Area where required by Morgan Stanley Europe S.E., authorised and regulated by Bundesanstalt fuer Finanzdienstleistungsaufsicht (BaFin) under the reference number 149169; in the US by Morgan Stanley & Co. LLC, which accepts responsibility for its contents. Morgan Stanley & Co. International plc, authorized by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the Prudential Regulation Authority, disseminates in the UK research that it has prepared, and research which has been prepared by any of its affiliates, only to persons who (i) are investment professionals falling within Article 19(5) of the Financial Services and Markets Act 2000 (Financial Promotion) Order 2005 (as amended, the "Order"); (ii) are persons who are high net worth entities falling within Article 49(2)(a) to (d) of the Order; or (iii) are persons to whom an invitation or inducement to engage in investment activity (within the meaning of section 21of the Financial Services and Markets Act 2000, as amended) may otherwise lawfully be communicated or caused to be communicated. RMB Morgan Stanley Propietary Limited is a member of the JSE Limited and A2X (Pty) Ltd. RMB Morgan Stanley Propietary Limited is a joint venture owned equally by Morgan Stanley International Holdings Inc. and RMB Investment Advisory (Propietary) Limited, which is wholly owned by FirstRand Limited. The information in Morgan Stanley Research is being disseminated by Morgan Stanley Saudi Arabia, regulated by the Capital

Market Authority in the Kingdom of Saudi Arabia, and is directed at Sophisticated investors only.

The information in Morgan Stanley Research is being communicated by Morgan Stanley & Co. International plc (DIFC Branch), regulated by the Dubai Financial Services Authority (the DFSA) or by Morgan Stanley & Co. International plc (ADGM Branch), regulated by the Financial Services Regulatory Authority Abu Dhabi (the FSRA), and is directed at Professional Clients only, as defined by the DFSA or the FSRA, respectively. The financial products or financial services to which this research relates will only be made available to a customer who we are satisfied meets the regulatory criteria of a Professional Client. A distribution of the different MS Research ratings or recommendations, in percentage terms for Investments in each sector covered, is available upon request from your sales representative.

The information in Morgan Stanley Research is being communicated by Morgan Stanley & Co. International plc (QFC Branch), regulated by the Qatar Financial Centre Regulatory Authority (the QFCRA), and is directed at business customers and market counterparties only and is not intended for Retail Customers as defined by the QFCRA.

As required by the Capital Markets Board of Turkey, investment information, comments and recommendations stated here, are not within the scope of investment advisory activity. Investment advisory service is provided exclusively to persons based on their risk and income preferences by the authorized firms. Comments and recommendations stated here are general in nature. These opinions may not fit to your financial status, risk and return preferences. For this reason, to make an investment decision by relying solely to this information stated here may not bring about outcomes that fit your expectations.

The following companies do business in countries which are generally subject to comprehensive sanctions programs administered or enforced by the U.S. Department of the Treasury's Office of Foreign Assets Control ("OFAC") and by other countries and multi-national bodies: Samsung Electronics.

The trademarks and service marks contained in Morgan Stanley Research are the property of their respective owners. Third-party data providers make no warranties or representations relating to the accuracy, completeness, or timeliness of the data they provide and shall not have liability for any damages relating to such data. The Global Industry Classification Standard (GICS) was developed by and is the exclusive property of MSCI and S&P.

Morgan Stanley Research, or any portion thereof may not be reprinted, sold or redistributed without the written consent of Morgan Stanley.

Indicators and trackers referenced in Morgan Stanley Research may not be used as, or treated as, a benchmark under Regulation EU 2016/1011, or any other similar framework.

The issuers and/or fixed income products recommended or discussed in certain fixed income research reports may not be continuously followed. Accordingly, investors should regard those fixed income research reports as providing stand-alone analysis and should not expect continuing analysis or additional reports relating to such issuers and/or individual fixed income products.

Morgan Stanley may hold, from time to time, material financial and commercial interests regarding the company subject to the Research report.

Registration granted by SEBl and certification from the National Institute of Securities Markets (NISM) in no way guarantee performance of the intermediary or provide any assurance of returns to investors. Investment in securities market are subject to market risks. Read all the related documents carefully before investing.

INDUSTRY COVERAGE: S. Korea Technology  

<table><tr><td>COMPANY (TICKER)</td><td>RATING (AS OF)</td><td>PRICE* (01/21/2026)</td></tr><tr><td>Ryan Kim</td><td></td><td></td></tr><tr><td>Ecopro BM (247540.KQ)</td><td>U (03/20/2023)</td><td>W160,100</td></tr><tr><td>Fadu Inc (440110.KQ)</td><td>O (09/21/2025)</td><td>W21,250</td></tr><tr><td>Hanmi Semiconductor Co. Ltd. (042700.KS)</td><td>O (08/16/2024)</td><td>W172,200</td></tr><tr><td>HD Hyundai Electric Co Ltd (267260.KS)</td><td>O (03/25/2025)</td><td>W894,000</td></tr><tr><td>Isu Petasys Co. Ltd. (007660.KS)</td><td>O (02/03/2025)</td><td>W107,000</td></tr><tr><td>L&amp;F Co Ltd (066970.KS)</td><td>E (04/03/2025)</td><td>W111,600</td></tr><tr><td>Leeno Industrial Inc. (058470.KQ)</td><td>O (04/03/2025)</td><td>W64,700</td></tr><tr><td>Lotte Energy Materials Corp (020150.KS)</td><td>U (04/03/2025)</td><td>W33,450</td></tr><tr><td>LS Electric (010120.KS)</td><td>E (03/25/2025)</td><td>W506,000</td></tr><tr><td>POSCO FUTURE M (003670.KS)</td><td>U (04/03/2025)</td><td>W200,500</td></tr><tr><td>SK IE Technology (361610.KS)</td><td>U (04/03/2025)</td><td>W24,150</td></tr><tr><td>Wonik IPS Co Ltd (240810.KQ)</td><td>O (08/08/2025)</td><td>W77,200</td></tr><tr><td>Shawn Kim</td><td></td><td></td></tr><tr><td>LG Display (034220.KS)</td><td>E (06/11/2025)</td><td>W12,190</td></tr><tr><td>LG Electronics (066570.KS)</td><td>E (04/07/2025)</td><td>W109,300</td></tr><tr><td>LG Innotek (011070.KS)</td><td>E (03/12/2025)</td><td>W279,000</td></tr><tr><td>Samsung Electro-Mechanics (009150.KS)</td><td>O (07/31/2025)</td><td>W280,000</td></tr><tr><td>Samsung Electronics (005935.KS)</td><td>O (11/18/2019)</td><td>W110,400</td></tr><tr><td>Samsung Electronics (005930.KS)</td><td>O (11/18/2019)</td><td>W149,500</td></tr><tr><td>Samsung SDI (006400.KS)</td><td>E (12/18/2024)</td><td>W324,000</td></tr><tr><td>Seoul Semiconductor (046890.KQ)</td><td>U (04/04/2018)</td><td>W5,870</td></tr><tr><td>SK hynix (000660.KS)</td><td>O (09/21/2025)</td><td>W740,000</td></tr></table>

Stock Ratings are subject to change. Please see latest research for each company.  
* Historical prices are not split adjusted.

© 2026 Morgan Stanley

更多一手调研纪要和海外投行研报数据加V：shuimu2026 更多一手调研纪要和海外投行研报数据加V：shuimu2026