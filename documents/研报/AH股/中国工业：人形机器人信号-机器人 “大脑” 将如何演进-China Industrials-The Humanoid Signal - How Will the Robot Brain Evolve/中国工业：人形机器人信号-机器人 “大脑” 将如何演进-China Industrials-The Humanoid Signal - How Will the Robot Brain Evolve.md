# China Industrials | Asia Pacific

# The Humanoid Signal - How Will the Robot "Brain" Evolve?

The importance of the robot "brain" will rise in 2026 as model capability becomes the key differentiator. Architectures have yet to converge, while data and compute remain bottlenecks. Development is gradual, so deployment will proceed in steps.

# Key Takeaways

- Currently, the visual-language-action (VLA) approach dominates, with active research into new model architectures to advance the robot brain.   
However, brain capability expansion is constrained by limited data scale and diversity, and insufficient compute, especially for real-time interactions.   
We believe humanoid robotics will become a scale game, where structural advantages may widen the gap between leaders and laggards over time.

In our 2026 outlook, we listed 10 key highlights to monitor. In this series, we will provide further analysis of each.

VLA is currently the mainstream path for humanoid, but the road ahead is not smooth. Most domestic and global players have adopted VLA models and their robots are already capable of performing specific tasks. But we see barriers to broader general-purpose use, including understanding physical properties, handling long-horizon tasks, managing object/environment/task diversity, and reducing latency. That said, we think VLA will remain the main focus for most Chinese companies in the short term, with gradual improvement driven by stronger foundational VL models, the addition of thinking/reasoning modules, or reinforcement learning (RL) to improve outputs. Meanwhile, research institutions and AI labs are focusing more on novel model architectures, such as world models.

Data and compute bottlenecks persist. Multiple parallel paths are emerging to source robot training data, including improving simulation quality to reduce real robot data requirements for pretraining, building data factories to scale real robot datasets, and adopting egocentric video and cross-embediment data to maximize data availability. Compute is also a key hurdle; our checks indicate that even the latest Nvidia chips are insufficient for edge computing. Therefore, model size will likely remain small (~10B) in the near term.

Stepwise progress but fast product iteration: With constraints across model architecture, data, and compute, brain advancement will be gradual rather than driven by exponential breakthroughs. China players are taking a pragmatic approach by deploying robots across a wide range of specific tasks, collecting data to train the brain, and iterating body hardware in parallel to improve robot capabilities. We prefer supply chain component player LeaderDrive (688017.SS).

MORGAN STANLEY ASIA LIMITED+

# Sheng Zhong

Equity Analyst

Sheng.Zhong@morganstanley.com

+852 2239-7821

# Carlos Chai

Research Associate

Carlos.Chai@morganstanley.com

+8523963-3180

# Serena Chen

Research Associate

Serena.Chen@morganstanley.com

+852 2848-7107

# Chelsea Wang

Equity Analyst

Jinlin.Wang@morganstanley.com

+852 2239-1118

# CHINA INDUSTRIALS

Asia Pacific

Industry View

In-Line

# Previous reports:

2026 Outlook - Humanoids: Commercialization (21 Jan 2026)   
The Humanoid Signal - Broad Verification (5 Feb 2026)

Morgan Stanley does and seeks to do business with companies covered in Morgan Stanley Research. As a result, investors should be aware that the firm may have a conflict of interest that could affect the objectivity of Morgan Stanley Research. Investors should consider Morgan Stanley Research as only a single factor in making their investment decision.

# For analyst certification and other important disclosures, refer to the Disclosure Section, located at the end of this report.

$+ =$ Analysts employed by non-U.S. affiliates are not registered with FINRA, may not be associated persons of the member and may not be subject to FINRA restrictions on communications with a subject company, public appearances and trading securities held by a research analyst account.

# Details

# Current Status, Constraints, and Potential Paths

The Visual-Language-Action (VLA) model is the mainstream paradigm, adapting large visual-language (VL) foundation models that map (image/video + instruction) to executable actions. Compared with traditional hierarchical robot models (where vision, language, and action are processed independently) or rule-based models, VLAs can interact more effectively with a changing physical world. Most key humanoid players use the VLA path, including Figure, Physical Intelligence (Pi), Galbot, Galaxea, X Square Robot, LimX, etc.

But what limits real-world adoption? Key challenges include understanding physical properties, handling long-horizon tasks, object/environment/task diversity, and latency. Current VLAs face significant perceptual limitations, struggling with changing environments, variable lighting, and complex backgrounds, and often fail on unseen tasks. Unlike large language/video models, robot models lack sufficient robotics data for training (discussed later). Also, Nvidia's Director of AI, Jim Fan, has expressed skepticism about VLAs. He believes VLAs (based on VLMs) prioritize language/knowledge, and are insufficiently physics-focused, limiting robots' ability to properly understand and interact with the real world.

# What is the industry doing to solve this?

- Further improvement of VLA models (focus of most humanoid integrators). Current VLA variants include modular/layered VLAs, end-to-end VLAs, and Visual-Language-Tactile Action (VLTA) models. We think this will continue to be the direction for most domestic players and prominent foreign players in the near term, with gradual improvements in:

1) Spatial reasoning, driven by stronger base foundation models (such as Alibaba's RynnBrain, UBTECH's Thinker), or addition of thinking/reasoning modules (modular architectures similar to LLM agenetic frameworks);   
2) Output quality, enhanced through reinforcement learning (RL) with real world reward feedback (such as Physical Intelligence's latest $\pi^{*}0.6$ ).

- Novel model architecture (focus of research institutions and AI labs). Some have questioned whether the LLM scaling law applies to VLA models, suggesting that innovation in robot model architecture is instead needed. Nvidia's team launched DreamZero, a World Action Model (WAM) that learns physical dynamics by predicting future world states and actions. It achieved a 2x improvement in generalization to new tasks and environments compared with state-of-the-art VLAs. In China, Robbyant (a subsidiary of Ant Group) released similar work focusing on video-based world models.

Focus on task-specific models for near-term adoption: We think data and computing constraints will limit the emergence of general-purpose robots in the near term.

Consistent with our long-standing view, we expect humanoid industry development to follow a stepwise path: scenario-by-scenario gains. At the brain level, China integrators are more likely to prioritize object and environment generalization capability rather than task

generalization.

Exhibit 1: Key Technology Paths   

<table><tr><td>Model Path</td><td>Description</td><td>Example</td></tr><tr><td>Modular/Layered VLA</td><td>Modular pipeline unifying vision, language &amp; action with separate planner and controller. The robot &quot;thinks&quot; (often in language) to make a plan, then a low-level policy executes it.</td><td>- Figure Helix 02
- Nvidia GR00T N1.6
- LimX COSA
- PsiBot R1
- Galaxea G0</td></tr><tr><td>End-to-End VLA</td><td>A single unified model that takes visual (and possibly language) input and directly outputs robot actions. No explicit intermediate steps – everything is learned jointly.</td><td>- X Square Robot</td></tr><tr><td>VLTA
(Vision-Language-Tactile-Action)</td><td>Combines sight, language understanding, and touch feedback to perform tasks requiring physical contact (e.g. precise manipulation) instead of vision alone.</td><td>- Paxini Omni VTLA</td></tr><tr><td>World Model</td><td>An internal predictive model of the environment&#x27;s dynamics. The robot &quot;imagines&quot; what will happen following a sequence of actions, without actually doing them, by simulating in its neural model.</td><td>- Nvidia DreamZero
- 1X World Model
- Robbyant LingBot VA</td></tr></table>

Source: Morgan Stanley Research

![](images/c084fe52f3475d7010a70119e93587a274027f135536daa655758804a690c4c6.jpg)  
Exhibit 2: Modular/Layered VLA - G0 by Galaxea   
Figure AI

Exhibit 3: End-to-End VLA-WALL-OSS by X Square Robot   
![](images/3309db9df771c8afa09126967ac69701830e53b2bc6668b6e2021ceada6e3217.jpg)  
Source: X Square Robot

Exhibit 4: Visual-Tactile-Language Model - Omni VTLA by Paxini   
![](images/c1c2a78a0cf62b5ad96152a0eda291d925a10d6e39e2d4ec6048a6adcbae8cd1.jpg)  
Source: Paxini

![](images/687ecc924db32854f95336cf8e3ceb6155431061697b91c48a185e5341b251e5.jpg)  
Exhibit 5: Visual-Action - LingBot VA by Robbyant (subsidiary of Ant Group)

![](images/dd3411d8b2e4d462afaaddd58edd702d56b50bbd9687b56dffc9521942176967.jpg)

![](images/2d46782b65635099a70b520e0111f36b741fc2a71d275960fcaf311860ff73fc.jpg)  
Robbyant

更多一手调研纪要和海外投行研报数据加V：shuimu2026更多一手调研纪要和海外投行研报数据加V：shuimu2026

# Key Bottlenecks: Data and Compute

The key bottleneck for VLA models today is data scale and diversity. Achieving humanoid generalization requires enormous amounts of training data. Unlike LLMs, which benefit from internet-scale text, robotics data (vision, state, action, reward/outcome) remains limited for VLA training.

# Challenges with Current Data Collection Methods:

- Teleoperation: Labor-intensive, requires skilled operators and instrumentation (motion capture, VR rigs, sensors) plus expensive humanoid hardware. Corner cases are hard to create/capture. The marginal cost per hour of "good data" is high.   
- Synthetic data: Quantity is huge but the Sim2Real gap persists. Contact physics, sensor noise, and long-tail environmental complexity are hard to model. High-fidelity simulation requires intensive compute.   
- Learning from human videos: Internet video offers unmatched breadth, but it is not naturally aligned with robot control, lacking depth information, force feedback, and with embodiment constraints.

Exhibit 6: The data pyramid: Higher quality data is more scarce   
![](images/029d1e9c823f271de060ec0789600487404b9e0533e79602044a35ce5fbc1e3c.jpg)  
Source: Nvidia, Morgan Stanley Research

# What is the industry doing to solve this?

- Improving simulation data as a first step. While many argue that simulation cannot replace real-world data, it can help reduce the amount of real data needed for pretraining, followed by closing the loop with real-world fine-tuning. We see US players focusing more on this, particularly through Nvidia's Isaac Sim and GROOT Dream. Most Chinese players focus more on the solutions below, though Galbot is a key advocate of the simulation path.   
- "Data factories" to scale teleoperation. With strong government support, China has been establishing many data collection centers, particularly in 2H25, aiming to build a data production pipeline: large humanoid fleets (100+ units) and workers performing standardized tasks, with automated labeling/verification. This is a key focus for domestic players such as UBTECH, Leju, Fourier, etc.   
- High-quality motion capture with egocentric video. Instead of teleoperating expensive humanoids, some use high-fidelity motion-control gloves with egocentric cameras to capture manipulation data. Paxini operates a 12k sqm facility in Tianjin

capable of generating 90k trajectories per day.

- Cross-embodiment data models and emerging industry standards: In the industry's early stage, many believed that data collected on a specific humanoid only applied to that hardware. But the latest Nvidia N1.6 model integrates both simulated and teleoperation data across heterogeneous hardware, including Unitree G1, Fourier GR-1, Galaxea G1, Agibot Genie-1, and YAM arms (Exhibit 8). This data universality could increase the availability of high quality data.

![](images/ad00d624fa4527873ae494e26f793401bb91358d8333e794f339a4f41aea5702.jpg)  
Exhibit 7: Nvidia GR00T N1.5 Data Mixture

![](images/72e393001ffff1e39ba8e542eaea0d7f9289530546a6fbafc5657e2fefffa46c.jpg)  
Exhibit 8: Compared to Nvidia GR00T N1/N1.5, the latest N1.6 model includes more data from heterogenous robots (YAM arms, Genie, Unitree G1)

Compute is less discussed but critical for actual deployment: A key distinction from LLMs is that humanoid robots have to interact with the real world in real time; therefore, minutes of "thinking" time are not acceptable. Cloud computing is also impractical for robots due to latency constraints. This is one reason why robot models are usually under 10B parameters, compared with LLMs that reach tens or even hundreds of billions. Despite Nvidia's latest Thor chip offering 2,070 TFLOPS of performance, quite a few companies have mentioned it's not enough, according to our checks.

Long term game, a potential universal brain. We believe this will be critical for humanoid integrators over time, as model intelligence will become a more important competitive advantage than hardware alone. If a universal robot brain proves viable, the model (brain) landscape is likely to consolidate along two paths, as we discussed: 1) Independent model providers (analogous to Android for robots, led-by leading tech platforms); and 2) full-stack players with sufficiently large fleets to support fast model iteration. We expect more progress in this direction in 2026, led by tech giants, though it will remain at an early stage.

Scale advantage and data flywheel: We think humanoid robotics will become a scale game, with the gap between leaders and laggards widening over the medium term. Firms with larger deployed fleets can gather disproportionately more real-world data, enabling better policy training and performance improvements, forming a positive flywheel. Also, increasing adoption of simulation for pre-training/world models will require greater compute resources, further widening the gap. Companies with massive compute and large

fleets will have structural advantages, while smaller players may need to tap open-source ecosystems or form strategic alliances to keep pace.

更多一手调研纪要和海外投行研报数据加V：shuimu2026更多一手调研纪要和海外投行研报数据加V：shuimu2026

# Brain Players Overview

Exhibit 9: China "Brain" Players (including integrators with key progress in brains)   
![](images/39263bf3fe6c98bec3276f5e766cfc7e83c8f42f886b1b44cd31ca676832e890.jpg)  
Source: Morgan Stanley Research

# Valuation Methodology and Risks

# Leader Harmonious Drive Systems (688017.SS)

Base case. We use DCF for Leaderdrive, by discounting 2025-50e cash flow at a WACC of $11\%$ and terminal growth rate of $4\%$ , to derive per share value of Rmb269.

# Risks to Upside

- Faster-than-expected growth in industrial robot demand (especially cobot)   
- Faster humanoid robot adoption and successfully penetrating the humanoid integrators' supply chain   
- Margin expansion via higher capacity utilization and more favorable product mix

# Risks to Downside

Lower-than-expected manufacturing capex in China   
- Slower-than-expected humanoid development   
Harmonic redcuer is no longer a mainstream solution

更多一手调研纪要和海外投行研报数据加V：shuimu2026更多一手调研纪要和海外投行研报数据加V：shuimu2026

# Disclosure Section

The information and opinions in Morgan Stanley Research were prepared or are disseminated by Morgan Stanley Asia Limited (which accepts the responsibility for its contents) and/or Morgan Stanley Asia (Singapore) Pte. (Registration number 199206298Z) and/or Morgan Stanley Asia (Singapore) Securities Pte Ltd (Registration number 200008434H), regulated by the Monetary Authority of Singapore (which accepts legal responsibility for its contents and should be contacted with respect to any matters arising from, or in connection with, Morgan Stanley Research), and/or Morgan Stanley Taiwan Limited and/or Morgan Stanley & Co International plc, Seoul Branch, and/or Morgan Stanley Australia Limited (A.B.N. 67 003734576, holder of Australian financial services license No. 233742, which accepts responsibility for its contents), and/or Morgan Stanley Wealth Management Australia Pty Ltd (A.B.N. 19 009 145 555, holder of Australian financial services license No. 240813, which accepts responsibility for its contents), and/or Morgan Stanley India Company Private Limited having Corporate Identification No (CIN) U22990MH1998PTC115305, regulated by the Securities and Exchange Board of India ("SEBI") and holder of licenses as a Research Analyst (SEBI Registration No. INH000001105); Stock Broker (SEBI Stock Broker Registration No. INZ000244438), Merchant Banker (SEBI Registration No. INM000011203), and depository participant with National Securities Depository Limited (SEBI Registration No. IN-DP-NSDL-567-2021) having registered office at Altimus, Level 39 & 40, Pandurang Budhkar Marg, Worli, Mumbai 400018, India; Telephone no. +91-22-61181000; Compliance Officer Details: Mr. Tejarshi Hardas, Tel. No.: +91-22-61181000 or Email: tejarshi.hardas@morganstanley.com; Grievance officer details: Mr. Tejarshi Hardas, Tel. No.: +91-22-61181000 or Email: msic-compliance@morganstanley.com which accepts the responsibility for its contents and should be contacted with respect to any matters arising from, or in connection with, Morgan Stanley Research, and their affiliates (collectively, "Morgan Stanley"). Morgan Stanley India Company Private Limited (MSICPL) may use AI tools in providing research services. All recommendations contained herein are made by the duly qualified research analysts.

For important disclosures, stock price charts and equity rating histories regarding companies that are the subject of this report, please see the Morgan Stanley Research Disclosure Website at www.morganstanley.com/eqr/disclosures/webapp/generalresearch, or contact your investment representative or Morgan Stanley Research at 1585 Broadway, (Attention: Research Management), New York, NY, 10036 USA.

For valuation methodology and risks associated with any recommendation, rating or price target referenced in this research report, please contact the Client Support Team as follows: US/Canada +1800 303-2495; Hong Kong +852 2848-5999; Latin America +1 718 754-5444 (U.S); London +44 (O)20-7425-8169; Singapore +65 6834-6860; Sydney +61 (O)2-9770-1505; Tokyo +81 (O)3-6836-9000. Alternatively you may contact your investment representative or Morgan Stanley Research at 1585 Broadway, (Attention: Research Management), New York, NY 10036 USA.

# Analyst Certification

The following analysts hereby certify that their views about the companies and their securities discussed in this report are accurately expressed and that they have not received and will not receive direct or indirect compensation in exchange for expressing specific recommendations or views in this report: Chelsea Wang, Sheng Zhong.

# Global Research Conflict Management Policy

Morgan Stanley Research has been published in accordance with our conflict management policy, which is available at www.morganstanley.com/institutional/research/conflictpolicies. A Portuguese version of the policy can be found at www.morganstanley.com.br

# Important Regulatory Disclosures on Subject Companies

As of January 30, 2026, Morgan Stanley beneficially owned $1 \%$ or more of a class of common equity securities of the following companies covered in Morgan Stanley Research: Beijing Geekplus Technology Co., Ltd., Estun Automation Co Ltd, Shenzhen SC New Energy Technology Corp, WeiChai Power, Zongtion Heavy Industry.

Within the last 12 months, Morgan Stanley managed or co-managed a public offering (or 144A offering) of securities of Beijing Geekplus Technology Co., Ltd., Zoomlion Heavy Industry.

Within the Last 12 months, Morgan Stanley has received compensation for investment banking services from Zoomlion Heavy Industry.

In the next 3 months, Morgan Stanley expects to receive or intends to seek compensation for investment banking services from Beijing Geekplus Technology Co., Ltd., China State Construction Engineering, Sany Heavy Industry Co., Ltd., Shenzhen Inovance Technology, Zhejiang Hangke Technology, Zoomlion Heavy Industry.

Within the last 12 months, Morgan Stanley has received compensation for products and services other than investment banking services from China State Construction Engineering, CRRC Corp Ltd, Haitian International Holdings Limited, Sinotruk (Hong Kong) Limited.

Within the last 12 months, Morgan Stanley has provided or is providing investment banking services to, or has an investment banking client relationship with, the following company: Beijing Geekplus Technology Co., Ltd., China State Construction Engineering, Sany Heavy Industry Co., Ltd., Shenzhen Inovance Technology, Zhejiang Hangke Technology, Zoomlion Heavy Industry. Within the last 12 months, Morgan Stanley has either provided or is providing non-investment banking, securities-related services to and/or in the past has entered into an agreement to provide services or has a client relationship with the following company: Beijing Geekplus Technology Co., Ltd., China State Construction Engineering, CRRC Corp Ltd, Haitian International Holdings Limited, Sinotruk (Hong Kong) Limited.

An employee, director or consultant of Morgan Stanley is a director of Beijing Geekplus Technology Co., Ltd. This person is not a research analyst or a member of a research analyst's household. The equity research analysts or strategists principally responsible for the preparation of Morgan Stanley Research have received compensation based upon various factors, including quality of research, investor client feedback, stock picking, competitive factors, firm revenues and overall investment banking revenues. Equity Research analysts' or strategists' compensation is not linked to investment banking or capital markets transactions performed by Morgan Stanley or the profitability or revenues of particular trading desks.

Morgan Stanley and its affiliates do business that relates to companies/instruments covered in Morgan Stanley Research, including market making, providing liquidity, fund management, commercial banking, extension of credit, investment services and investment banking. Morgan Stanley sells to and buys from customers the securities/instruments of companies covered in Morgan Stanley Research on a principal basis. Morgan Stanley may have a position in the debt of the Company or instruments discussed in this report. Morgan Stanley trades or may trade as principal in the debt securities (or in related derivatives) that are the subject of the debt research report.

Certain disclosures listed above are also for compliance with applicable regulations in non-US jurisdictions.

# STOCK RATINGS

Morgan Stanley uses a relative rating system using terms such as Overweight, Equal-weight, Not-Rated or Underweight (see definitions below). Morgan Stanley does not assign ratings of Buy, Hold or Sell to the stocks we cover. Overweight, Equal-weight, Not-Rated and Underweight are not the equivalent of buy, hold and sell. Investors should carefully read the definitions of all ratings used in Morgan Stanley Research. In addition, since Morgan Stanley Research contains more complete information concerning the analyst's views, investors should carefully read Morgan Stanley Research, in its entirety, and not infer the contents from the rating alone. In any case, ratings (or research) should not be used or relied upon as investment advice. An investor's decision to buy or sell a stock should depend on individual circumstances (such as the investor's existing holdings) and other considerations.

# Global Stock Ratings Distribution

(as of January 31, 2026)

The Stock Ratings described below apply to Morgan Stanley's Fundamental Equity Research and do not apply to Debt Research produced by the Firm.

For disclosure purposes only (in accordance with FINRA requirements), we include the category headings of Buy, Hold, and Sell alongside our ratings of Overweight, Equal-weight, Not-Rated and Underweight. Morgan Stanley does not assign ratings of Buy, Hold or Sell to the stocks we cover. Overweight, Equal-weight, Not-Rated and Underweight are not the equivalent of buy, hold, and sell but represent recommended relative weightings (see definitions below). To satisfy regulatory requirements, we correspond Overweight, our most positive stock rating, with a buy recommendation; we correspond Equal-weight and Not-Rated to hold and Underweight to sell recommendations, respectively.

<table><tr><td></td><td colspan="2">Coverage Universe</td><td colspan="3">Investment Banking Clients (IBC)</td><td colspan="2">Other Material Investment Services Clients (MISC)</td></tr><tr><td>Stock Rating Category</td><td>Count</td><td>% of Total</td><td>Count</td><td>% of Total IBC</td><td>% of Rating Category</td><td>Count</td><td>% of Total Other MISC</td></tr><tr><td>Overweight/Buy</td><td>1520</td><td>41%</td><td>425</td><td>48%</td><td>28%</td><td>685</td><td>42%</td></tr><tr><td>Equal-weight/Hold</td><td>1579</td><td>43%</td><td>375</td><td>42%</td><td>24%</td><td>713</td><td>44%</td></tr><tr><td>Not-Rated/Hold</td><td>4</td><td>0%</td><td>1</td><td>0%</td><td>25%</td><td>1</td><td>0%</td></tr><tr><td>Underweight/Sell</td><td>592</td><td>16%</td><td>89</td><td>10%</td><td>15%</td><td>232</td><td>14%</td></tr><tr><td>Total</td><td>3,695</td><td></td><td>890</td><td></td><td></td><td>1631</td><td></td></tr></table>

Data include common stock and ADRs currently assigned ratings. Investment Banking Clients are companies from whom Morgan Stanley received investment banking compensation in the last 12 months. Due to rounding off of decimals, the percentages provided in the $\%$ of total column may not add up to exactly 100 percent.

# AnalystStockRatings

Overweight (O). The stock's total return is expected to exceed the average total return of the analyst's industry (or industry team's) coverage universe, on a risk-adjusted basis, over the next 12-18 months.

Equal-weight (E). The stock's total return is expected to be in line with the average total return of the analyst's industry (or industry team's) coverage universe, on a risk-adjusted basis, over the next 12-18 months.

Not-Rated (NR). Currently the analyst does not have adequate conviction about the stock's total return relative to the average total return of the analyst's industry (or industry team's) coverage universe, on a risk-adjusted basis, over the next 12-18 months.

Underweight (U). The stock's total return is expected to be below the average total return of the analyst's industry (or industry team's) coverage universe on a risk-adjusted basis, over the next 12-18 months.

Unless otherwise specified, the time frame for price targets included in Morgan Stanley Research is 12 to 18 months.

# Analyst Industry Views

Attractive (A): The analyst expects the performance of his or her industry coverage universe over the next 12-18 months to be attractive vs. the relevant broad market benchmark, as indicated below.

InLine (I): The analyst expects the performance of his or her industry coverage universe over the next 12-18 months to be in line with the relevant broad market benchmark, as indicated below. Cautious (C): The analyst views the performance of his or her industry coverage universe over the next 12-18 months with caution vs. the relevant broad market benchmark, as indicated below. Benchmarks for each region are as follows: North America - S&P 500; Latin America - relevant MSCI country index or MSCI Latin America Index; Europe - MSCI Europe; Japan - TOPIX; Asia - relevant MSCI country index or MSCI sub-regional index or MSCI AC Asia Pacific ex Japan Index.

# Stock Price, Price Target and Rating History (See Rating Definitions)

Leader Harmonious Drive Systems (688017.SS) - As of 02/26/26 GMT in CNY Industry : China Industrials   
![](images/61d8ebd4deb33cac25033649ed1f05f9634a465b566497333c5442dc48b30d8c.jpg)  
Stock Rating History: 2/1/21: 0/I; 6/30/22: E/I; 2/4/23: E/A; 5/23/23: U/A; 1/8/25: U/I; 5/19/25: E/I; 1/22/26: 0/I   
Price Target History: 2/1/21 : 121.51; 3/8/21 : 86.95; 4/28/21 : 99.33; 8/20/21 : 112.09; 1/10/22 : 142.29; 6/30/22 : 95.71;   
8/15/22 : 140; 10/31/22 : 107; 12/13/22 : 91; 5/23/23 : 74; 9/11/23 : 66; 10/11/23 : 50; 9/16/24 : 30; 1/8/25 : 77; 3/12/25 : 138;   
9/8/25:153;1/22/26:269

Source: Morgan Stanley Research Date Format: MM/DD/YY Price Target No Price Target Assigned (NA)

Stock Price (Not Covered by Current Analyst) - Stock Price (Covered by Current Analyst)

Stock and Industry Ratings (abbreviations below) appear as $\spadesuit$ Stock Rating/Industry View

Stock Ratings: Overweight (O) Equal-weight (E) Underweight (U) Not-Rated (NR) No Rating Available (NA)

Industry View: Attractive (A) In-line (I) Cautious No Rating (NR)

Effective January 13, 2014, the stocks covered by Morgan Stanley Asia Pacific will be rated relative to the analyst's industry (or industry team's) coverage.

Effective January 13, 2014, the industry benchmarks for Morgan Stanley Asia Pacific are as follows: relevant MSCI country index or MSCI sub-regional index or MSCI AC Asia Pacific ex Japan Index.

# Important Disclosures for Morgan Stanley Smith Barney LLC Customers

For Morgan Stanley specific disclosures, you may refer to https://www.morganstanley.com/eqr/disclosures/webapp/generalresearch.

Each Morgan Stanley research report is reviewed and approved on behalf of Morgan Stanley Smith Barney LLC. This review and approval is conducted by the same person who reviews the research report on behalf of Morgan Stanley. This could create a conflict of interest.

# Other Important Disclosures

As of February 24, 2026, Morgan Stanley beneficially owned a net long position exceeding $0.5\%$ of the total issued share capital of the following companies covered in Morgan Stanley Research: Wuxi Lead Intelligent.

m  t   i  s  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t 0

Morgan Stanley is not acting as a municipal advisor and the opinions or views contained herein are not intended to be, and do not constitute, advice within the meaning of Section 975 of the Dodd-Frank Wall Street Reform and Consumer Protection Act.

m your sales representative or go to Matrix at http://www.morganstanley.com/matrix.

Morgan Stanley Research is provided to our clients through our proprietary research portal on Matrix and also distributed electronically by Morgan Stanley to clients. Certain, but not all, Morgan Stanley Research products are also made available to clients through third-party vendors or redistributed to clients through alternate electronic means as a convenience. For access to all available Morgan Stanley Research, please contact your sales representative or go to Matrix at http://www.morganstanley.com/matrix.

Any access and/or use of Morgan Stanley Research is subject to Morgan Stanley's Terms of Use (http://www.morganstanley.com/terms.html). By accessing and/or using Morgan Stanley Research, you are indicating that you have read and agree to be bound by our Terms of Use (http://www.morganstanley.com/terms.html). In addition you consent to Morgan Stanley processing your personal data and using cookies in accordance with our Privacy Policy and our Global Cookies Policy (http://www.morganstanley.com/privacy_pledge.html), including for the purposes of setting your preferences and to collect readership data so that we can deliver better and more personalized service and products to you. To find out more information about how Morgan Stanley processes personal data, how we use cookies and how to reject cookies see our Privacy Policy and our Global Cookies Policy (http://www.morganstanley.com/privacy_pledge.html). Please use the provided link to review the Terms and Conditions and Most Important Terms and Conditions for Morgan Stanley India Company Private Limited (https://www.morganstanley.com/assets/pdfs/about-us-global-offices/india/Terms_and_conditions.pdf) and the following link to review the audit report (https://www.morganstanley.com/assets/pdfs/about-us-global-offices/india/Research_Audit_Report.pdf).

If you do not agree to our Terms of Use and/or if you do not wish to provide your consent to Morgan Stanley processing your personal data or using cookies please do not access our research. Morgan Stanley Research does not provide individually tailored investment advice. Morgan Stanley Research has been prepared without regard to the circumstances and objectives of those who receive it. Morgan Stanley recommends that investors independently evaluate particular investments and strategies, and encourages investors to seek the advice of a financial adviser. The appropriateness of an investment or strategy will depend on an investor's circumstances and objectives. The securities, instruments, or strategies discussed in Morgan Stanley Research may not be suitable for all investors, and certain investors may not be eligible to purchase or participate in some or all of them. Morgan Stanley Research is not an offer to buy or sell or the solicitation of an offer to buy or sell any security/instrument or to participate in any particular trading strategy. The value of and income from your investments may vary because of changes in interest rates, foreign exchange rates, default rates, prepayment rates, securities/instruments prices, market indexes, operational or financial conditions of companies or other factors. There may be time limitations on the exercise of options or other rights in securities/instruments transactions. Past performance is not necessarily a guide to future performance. Estimates of future performance are based on assumptions that may not be realized. If provided, and unless otherwise stated, the closing price on the cover page is that of the primary exchange for the subject company's securities/instruments.

The fixed income research analysts, strategists or economists principally responsible for the preparation of Morgan Stanley Research have received compensation based upon various factors, including quality, accuracy and value of research, firm profitability or revenues (which include fixed income trading and capital markets profitability or revenues), client feedback and competitive factors. Fixed Income Research analysts', strategists' or economists' compensation is not linked to investment banking or capital markets transactions performed by Morgan Stanley or the profitability or revenues of particular trading desks.

The "Important Regulatory Disclosures on Subject Companies" section in Morgan Stanley Research lists all companies mentioned where Morgan Stanley owns $1 \%$ or more of a class of common equity securities of the companies. For all other companies mentioned in Morgan Stanley Research, Morgan Stanley may have an investment of less than $1 \%$ in securities/instruments or derivatives of securities/instruments of companies and may trade them in ways different from those discussed in Morgan Stanley Research. Employees of Morgan Stanley not involved in the preparation of Morgan Stanley Research may have investments in securities/instruments or derivatives of securities/instruments of companies mentioned and may trade them in ways different from those discussed in Morgan Stanley Research. Derivatives may be issued by Morgan Stanley or associated persons.

With the exception of information regarding Morgan Stanley, Morgan Stanley Research is based on public information. Morgan Stanley makes every effort to use reliable, comprehensive information, but we make no representation that it is accurate or complete. We have no obligation to tell you when opinions or information in Morgan Stanley Research change apart from when we intend to discontinue equity research coverage of a subject company. Facts and views presented in Morgan Stanley Research have not been reviewed by, and may not reflect information known to, professionals in other Morgan Stanley business areas, including investment banking personnel.

Morgan Stanley Research personnel may participate in company events such as site visits and are generally prohibited from accepting payment by the company of associated expenses unless pre-approved by authorized members of Research management.

Morgan Stanley may make investment decisions that are inconsistent with the recommendations or views in this report.

To our readers based in Taiwan or trading in Taiwan securities/instruments: Information on securities/instruments that trade in Taiwan is distributed by Morgan Stanley Taiwan Limited ("MSTL"). Such information is for your reference only. The reader should independently evaluate the investment risks and is solely responsible for their investment decisions. Morgan Stanley Research may not be distributed to the public media or quoted or used by the public media without the express written consent of Morgan Stanley. Any non-customer reader within the scope of Article 7-1 of the Taiwan Stock Exchange Recommendation Regulations accessing and/or receiving Morgan Stanley Research is not permitted to provide Morgan Stanley Research to any third party (including but not limited to related parties, affiliated companies and any other third parties) or engage in any activities regarding Morgan Stanley Research which may create or give the appearance of creating a conflict of interest. Information on securities/instruments that do not trade in Taiwan is for informational purposes only and is not to be construed as a recommendation or a solicitation to trade in such securities/instruments. MSTL may not execute transactions for clients in these securities/instruments.

Certain information in Morgan Stanley Research was sourced by employees of the Shanghai Representative Office of Morgan Stanley Asia Limited for the use of Morgan Stanley Asia Limited. Morgan Stanley is not incorporated under PRC law and the research in relation to this report is conducted outside the PRC. Morgan Stanley Research does not constitute an offer to sell or the solicitation of an offer to buy any securities in the PRC. PRC investors shall have the relevant qualifications to invest in such securities and shall be responsible for obtaining all relevant approvals, licenses, verifications and/or registrations from the relevant governmental authorities themselves. Neither this report nor any part of it is intended as, or shall constitute, provision of any consultancy or advisory service of securities investment as defined under PRC law. Such information is provided for your reference only.

Morgan Stanley Research is disseminated in Brazil by Morgan Stanley C.T.V.M. S.A. located at Av. Brigadeiro Faria Lima, 3600, 6th floor, São Paulo - SP, Brazil; and is regulated by the Comissao de Valores Mobiliarios; in Mexico by Morgan Stanley Mexico, Casa de Bolsa, S.A. de C.V which is regulated by Comision Nacional Bancaria y de Valores. Paseo de los Tamarindos 90, Torre 1, Col. Bosques de las Lomas Floor 29, 05120 Mexico City; in Japan by Morgan Stanley MUFG Securities Co., Ltd. and, for Commodities related research reports only, Morgan Stanley Capital Group Japan Co., Ltd; in Hong Kong by Morgan Stanley Asia Limited (which accepts responsibility for its contents) and by Morgan Stanley Bank Asia Limited; in Singapore by Morgan Stanley Asia (Singapore) Pte. (Registration number 199206298Z) and/or Morgan Stanley Asia (Singapore) Securities Pte Ltd (Registration number 200008434H), regulated by the Monetary Authority of Singapore (which accepts legal responsibility for its contents and should be contacted with respect to any matters arising from, or in connection with, Morgan Stanley Research) and by Morgan Stanley Bank Asia Limited, Singapore Branch (Registration number T14FC0118); in Australia to "wholesale clients" within the meaning of the Australian Corporations Act by Morgan Stanley Australia Limited A.B.N. 67 003 734 576, holder of Australian financial services license No. 233742, which accepts responsibility for its contents; in Australia to "wholesale clients" and "retail clients" within the meaning of the Australian Corporations Act by Morgan Stanley Wealth Management Australia Pty Ltd (A.B.N. 19 009 145 555, holder of Australian financial services license No. 240813, which accepts responsibility for its contents; in Korea by Morgan Stanley & Co International plc, Seoul Branch; in India by Morgan Stanley India Company Private Limited having Corporate Identification No (CIN) U22990MH1998PTC115305, regulated by the Securities and Exchange Board of India ("SEBI") and holder of licenses as a Research Analyst (SEBI Registration No. INH000001105); Stock Broker (SEBI Stock Broker Registration No. INZ000244+438), Merchant Banker (SEBI Registration No. INMOO0011203), and depository participant with National Securities Depository Limited (SEBI Registration No. IN-DP-NSDL-567-2021) having registered office at Altimus, Level 39 & 40, Pandurang Budhkar Marg, Worli, Mumbai 400018, India; Telephone no. +91-22-6181000; Compliance Officer Details: Mr. Tejarshi Hardas, Tel. No.: +91-22-6181000 or Email: msic-compliance@morganstanley.com. Morgan Stanley India Company Private Limited (MSICPL) may use AI tools in providing research services. All recommendations contained herein are made by the duly qualified research analysts; in Canada by Morgan Stanley Canada Limited; in Germany and the European Economic Area where required by Morgan Stanley Europe S.E., authorised and regulated by Bundesanstalt fuer Finanzdienstleistungsaufsicht (BaFin) under the reference number 149169; in the US by Morgan Stanley & Co. LLC, which accepts responsibility for its contents. Morgan Stanley & Co. International plc, authorized by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the Prudential Regulation Authority, disseminates in the UK research that it has prepared, and research which has been prepared by any of its affiliates, only to persons who (i) are investment professionals falling within Article 19(S) of the Financial Services and Markets Act 2000 (Financial Promotion) Order 2005 (as amended, the "Order"); (ii) are persons who are high net worth entities falling within Article 49(Z)(a) to (d) of the Order; or (iii) are persons to whom an invitation or inducement to engage in investment activity (within the meaning of section 21of the Financial Services and Markets Act 2000, as amended) may otherwise lawfully be communicated or caused to be communicated. RMB Morgan Stanley Proprietary Limited is a member of the JSE Limited and A2X (Pty) Ltd. RMB Morgan Stanley Proprietary Limited is a joint venture owned equally by Morgan Stanley International Holdings Inc. and RMB Investment Advisory

(Proprietary) Limited, which is wholly owned by FirstRand Limited. The information in Morgan Stanley Research is being disseminated by Morgan Stanley Saudi Arabia, regulated by the Capital Market Authority in the Kingdom of Saudi Arabia, and is directed at Sophisticated investors only.

Morgan Stanley Hong Kong Securities Limited is the liquidity provider/market maker for securities of China State Construction Engineering, WeiChai Power, Zoomlion Heavy Industry listed on the Stock Exchange of Hong Kong Limited. An updated list can be found on HKEx website: http://www.hkex.com.hk.

The information in Morgan Stanley Research is being communicated by Morgan Stanley & Co. International plc (DIFC Branch), regulated by the Dubai Financial Services Authority (the DFSA) or by Morgan Stanley & Co. International plc (ADGM Branch), regulated by the Financial Services Regulatory Authority Abu Dhabi (the FSRA), and is directed at Professional Clients only, as defined by the DFSA or the FSRA, respectively. The financial products or financial services to which this research relates will only be made available to a customer who we are satisfied meets the regulatory criteria of a Professional Client. A distribution of the different MS Research ratings or recommendations, in percentage terms for Investments in each sector covered, is available upon request from your sales representative.

The information in Morgan Stanley Research is being communicated by Morgan Stanley & Co. International plc (QFC Branch), regulated by the Qatar Financial Centre Regulatory Authority (the QFCRA), and is directed at business customers and market counterparties only and is not intended for Retail Customers as defined by the QFCRA.

As required by the Capital Markets Board of Turkey, investment information, comments and recommendations stated here, are not within the scope of investment advisory activity. Investment advisory service is provided exclusively to persons based on their risk and income preferences by the authorized firms. Comments and recommendations stated here are general in nature. These opinions may not fit to your financial status, risk and return preferences. For this reason, to make an investment decision by relying solely to this information stated here may not bring about outcomes that fit your expectations.

The trademarks and service marks contained in Morgan Stanley Research are the property of their respective owners. Third-party data providers make no warranties or representations relating to the accuracy, completeness, or timeliness of the data they provide and shall not have liability for any damages relating to such data. The Global Industry Classification Standard (GICS) was developed by and is the exclusive property of MSCI and S&P.

Morgan Stanley Research, or any portion thereof may not be reprinted, sold or redistributed without the written consent of Morgan Stanley.

Indicators and trackers referenced in Morgan Stanley Research may not be used as, or treated as, a benchmark under Regulation EU 2016/1011, or any other similar framework.

The issuers and/or fixed income products recommended or discussed in certain fixed income research reports may not be continuously followed. Accordingly, investors should regard those fixed income research reports as providing stand-alone analysis and should not expect continuing analysis or additional reports relating to such issuers and/or individual fixed income products. Morgan Stanley may hold, from time to time, material financial and commercial interests regarding the company subject to the Research report.

Registration granted by SEBl and certification from the National Institute of Securities Markets (NISM) in no way guarantee performance of the intermediary or provide any assurance of returns to investors. Investment in securities market are subject to market risks. Read all the related documents carefully before investing.

INDUSTRY COVERAGE: China Industrials   

<table><tr><td>COMPANY (TICKER)</td><td>RATING (AS OF)</td><td>PRICE* (02/25/2026)</td></tr><tr><td>Chelsea Wang</td><td></td><td></td></tr><tr><td>China Railway Group (601390.SS)</td><td>E (05/12/2022)</td><td>Rmb6.19</td></tr><tr><td>China Railway Group (0390.HK)</td><td>E (08/11/2025)</td><td>HK$5.17</td></tr><tr><td>China State Construction Engineering (601668.SS)</td><td>U (08/11/2025)</td><td>Rmb5.03</td></tr><tr><td>Han's Laser (002008.SZ)</td><td>O (10/02/2025)</td><td>Rmb63.38</td></tr><tr><td>Hefei Meyer Optoelectronic Technology (002690.SZ)</td><td>E (09/08/2025)</td><td>Rmb20.15</td></tr><tr><td>iRay Technology Company Limited (688301.SS)</td><td>E (01/16/2025)</td><td>Rmb119.91</td></tr><tr><td>Neway Valve (Suzhou) Co., Ltd (603699.SS)</td><td>O (09/12/2025)</td><td>Rmb55.71</td></tr><tr><td>Shanghai BOCHU Electronic Technology (688188.SS)</td><td>O (08/22/2024)</td><td>Rmb150.66</td></tr><tr><td>Shenzhen Envicool Technology Co Ltd (002837.SZ)</td><td>O (08/19/2024)</td><td>Rmb109.72</td></tr><tr><td>Sheng Zhong</td><td></td><td></td></tr><tr><td>Beijing Geekplus Technology Co., Ltd. (2590.HK)</td><td>O (08/07/2025)</td><td>HK$24.52</td></tr><tr><td>Centre Testing International Group (300012.SZ)</td><td>E (11/18/2024)</td><td>Rmb15.91</td></tr><tr><td>CRRC Corp Ltd (1766.HK)</td><td>U (01/22/2026)</td><td>HK$5.82</td></tr><tr><td>CRRC Corp Ltd (601766.SS)</td><td>U (01/22/2026)</td><td>Rmb6.40</td></tr><tr><td>DR Laser (300776.SZ)</td><td>E (12/17/2021)</td><td>Rmb85.68</td></tr><tr><td>Estun Automation Co Ltd (002747.SZ)</td><td>U (06/30/2022)</td><td>Rmb24.22</td></tr><tr><td>Haitian International Holdings Limited (1882.HK)</td><td>E (09/08/2025)</td><td>HK$25.70</td></tr><tr><td>Hongfa Technology Co Ltd (600885.SS)</td><td>O (05/23/2023)</td><td>Rmb30.77</td></tr><tr><td>Jiangsu Guomao Reducer Co Ltd (603915.SS)</td><td>U (01/08/2025)</td><td>Rmb17.28</td></tr><tr><td>Jiangsu Hengli Hydraulic Co.Ltd (601100.SS)</td><td>O (05/23/2023)</td><td>Rmb115.16</td></tr><tr><td>Jingsheng Mechanical &amp; Electrical Co (300316.SZ)</td><td>U (01/08/2025)</td><td>Rmb53.70</td></tr><tr><td>Leader Harmonious Drive Systems (688017.SS)</td><td>O (01/22/2026)</td><td>Rmb236.60</td></tr><tr><td>Sany Heavy Industry Co., Ltd. (600031.SS)</td><td>O (01/08/2025)</td><td>Rmb23.98</td></tr><tr><td>Shenzhen Inovance Technology (300124.SZ)</td><td>O (05/19/2025)</td><td>Rmb74.20</td></tr><tr><td>Shenzhen SC New Energy Technology Corp (300724.SZ)</td><td>U (09/08/2025)</td><td>Rmb123.60</td></tr><tr><td>Sinotruk (Hong Kong) Limited (3808.HK)</td><td>E (05/19/2025)</td><td>HK$42.52</td></tr><tr><td>Suzhou Maxwell Technologies Co Ltd (300751.SZ)</td><td>U (09/15/2023)</td><td>Rmb274.90</td></tr><tr><td>Times Electric (3898.HK)</td><td>E (01/22/2026)</td><td>HK$44.50</td></tr><tr><td>WeiChai Power (2338.HK)</td><td>E (09/08/2025)</td><td>HK$33.38</td></tr><tr><td>WeiChai Power (000338.SZ)</td><td>E (09/08/2025)</td><td>Rmb28.52</td></tr><tr><td>Wuxi Autowell Technology Co Ltd (688516.SS)</td><td>U (09/08/2025)</td><td>Rmb96.49</td></tr><tr><td>Wuxi Lead Intelligent (300450.SZ)</td><td>O (09/08/2025)</td><td>Rmb55.45</td></tr><tr><td>Zhejiang Dingli Machinery Co Ltd. (603338.SS)</td><td>O (11/05/2025)</td><td>Rmb61.11</td></tr><tr><td>Zhejiang Hangke Technology (688006.SS)</td><td>O (09/08/2025)</td><td>Rmb30.63</td></tr><tr><td>Zhejiang Shuanghuan Driveline Co. Ltd. (002472.SZ)</td><td>O (08/25/2023)</td><td>Rmb42.46</td></tr><tr><td>Zoomlion Heavy Industry (1157.HK)</td><td>O (09/08/2025)</td><td>HK$10.25</td></tr><tr><td>Zoomlion Heavy Industry (000157.SZ)</td><td>O (09/08/2025)</td><td>Rmb9.91</td></tr></table>

Stock Ratings are subject to change. Please see latest research for each company.   
* Historical prices are not split adjusted.

© 2026 Morgan Stanley

更多一手调研纪要和海外投行研报数据加V：shuimu2026更多一手调研纪要和海外投行研报数据加V：shuimu2026