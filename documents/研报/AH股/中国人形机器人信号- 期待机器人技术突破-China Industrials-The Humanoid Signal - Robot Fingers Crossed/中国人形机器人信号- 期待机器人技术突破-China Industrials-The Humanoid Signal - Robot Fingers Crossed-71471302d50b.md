# The Humanoid Signal - Robot Fingers Crossed

Hand dexterity is critical to humanoids' broad-based capability. We lay out the key technology paths and hardware and software barriers. We expect dexterous hands to perform reliably in some specialized tasks in 2026.

# Key Takeaways

■ Manipulation will ultimately determine the pace of humanoid adoption.   
Near term, grippers and task-specific end effectors will be a more pragmatic path for basic tasks, with better functionality and efficiency.   
We expect dexterous hands to achieve an adoption breakthrough in 2026, with massive industry efforts on dataset, software and hardware iterations.   
Tactile sensors are key for robots to interpret force dynamics, interacting with the physical world.

In our 2026 outlook, we listed 10 key highlights to watch for. In this series, we will provide further analysis on one of those highlights in particular.

Manipulation is the key gating factor for mass adoption. Locomotion has advanced meaningfully, enabling human-like movements. However, mass adoption ultimately depends on whether humans can reliably manipulate the physical world and execute repeatable tasks at scale. Multi-finger, dexterous hands are critical for interacting seamlessly with tools, objects, and user interfaces originally designed for humans.

Hardware hurdles persist; data bottlenecks remain; multiple technology paths likely in parallel. The industry today broadly adopts three architectures - tendon-driven, linkage, and direct-drive - each with trade-offs in precision, strength, and lifespan, in our view. With distinct requirements across use cases, we believe these solutions are likely to coexist in the near term. We anticipate enhancements in hand dexterity in the upcoming Tesla Optimus Gen 3 unveiling, accelerating broader industry progress too.

# In 2026, we expect dexterous hands will improve to reliably perform specialized tasks in constrained industrial and service settings, gradually ramping up

penetration. We see incremental capital, engineering attention, and ecosystem development shifting toward dexterous hands. Currently, major independent dexterous hands companies are Linkerbot, Inspire Robot, and OY Motion, in terms of 2025 units, and more humanoid integrators are also developing dexterous hands internally. The supply chain components and tactile sensors will benefit.

MORGAN STANLEY ASIA LIMITED+

# Sheng Zhong

Equity Analyst

Sheng.Zhong@morganstanley.com

+852 2239-7821

# Carlos Chai

Research Associate

Carlos.Chai@morganstanley.com

+8523963-3180

# Chelsea Wang

Equity Analyst

Jinlin.Wang@morganstanley.com

+852 2239-1118

# CHINA INDUSTRIALS

Asia Pacific

In-Line

Industry View

# For previous reports:

2026 Outlook - Humanoids: Commercialization (21 Jan 2026)   
The Humanoid Signal - Broad Verification (5 Feb 2026)   
- The Humanoid Signal - How Will the Robot "Brain" Evolve? (26 Feb 2026)

Morgan Stanley does and seeks to do business with companies covered in Morgan Stanley Research. As a result, investors should be aware that the firm may have a conflict of interest that could affect the objectivity of Morgan Stanley Research. Investors should consider Morgan Stanley Research as only a single factor in making their investment decision.

# For analyst certification and other important disclosures, refer to the Disclosure Section, located at the end of this report.

$+ =$ Analysts employed by non-U.S. affiliates are not registered with FINRA, may not be associated persons of the member and may not be subject to FINRA restrictions on communications with a subject company, public appearances and trading securities held by a research analyst account.

# Details

Hardware bottleneck persist, not a prefect solution yet. Dexterous hands are considered mechanically difficult due to packed size. The hand must fit motors, transmission components (gearboxes / screws / tendons), sensors, and wiring into a palm-sized volume, while meeting high requirements on power density, precision, durability, and thermal management. There are currently three main types of dexterous hand mechanisms – tendon-driven, linkage, and direct-drive (see details in Exhibit 1) – each with trade-offs and not yet delivering an optimal balance. For example, tendon-driven (used on Tesla Optimus' latest dexterous hands) can offer high DoF, good precision, and a relatively lightweight structure. The downside is that tendons can be prone to wear and stretching, resulting in a shorter lifespan.

On the software side, dexterous manipulation typically requires multimodal sensing and real-time control across $10+$ degrees of freedom. As stated in our previous note, data availability is a core constraint for robotics algorithms, and the challenge is amplified for hands. High-fidelity hand datasets with rich DoF labels (human hands with 27 DoF) are expensive to collect and remain scarce. We also observe that, relative to broader body-level foundation model efforts, there has been less study focus on dexterous hand models/software.

Tactile sensing is the enabler for manipulation quality and robustness. Tactile sensors allow embodied systems to interpret force dynamics, which is essential for stable grasping, slip detection, and safe interaction with objects. However, the industry has not yet converged on a single technology path, and three key approaches are actively competing:

- Piezoresistive sensors: positioned as cost-effective with strong manufacturing ability.   
- Capacitive sensors: often cited for data consistency and stability.   
- Hall-effect sensors: typically associated with high force sensitivity, high-frequency response, and durability.

Exhibit 1: 3 key dexterous hands mechanisms   

<table><tr><td colspan="2">Mechanism</td><td>Pros</td><td>Cons</td><td>Suitable Tasks</td></tr><tr><td>Tendon-driven</td><td>Tendons driven by motors (often placed in the forearm or palm), transmitting force to the finger joints</td><td>- High DoF and dexterity - Lightweight fingers</td><td>- Low payload capacity - Low lifespan of the cable</td><td>- High-precision manipulation</td></tr><tr><td>Linkage</td><td>Rely on rigid links to transmit motion from motors to the finger joints</td><td>- High strength and durability - Lower costs</td><td>- Less flexible finger motion - less flexibility</td><td>- Industrial applications - Cost-sensitive deployments</td></tr><tr><td>Direct-drive</td><td>Placing a compact actuator at each joint</td><td>- Precise, independent control of every joint - Fast, responsive motion</td><td>- Increased weight and heat - Higher cost</td><td>- Industrial applications - Data collection</td></tr></table>

Source: Morgan Stanley Research

Exhibit 2: Dexterous hand tech routes by representative companies.   

<table><tr><td colspan="2"></td><td>Tendon-driven</td><td>Linkage</td><td>Direct-drive</td></tr><tr><td rowspan="5">Hand Specialist</td><td>BrainCo</td><td></td><td>v</td><td></td></tr><tr><td>DexRobot</td><td>v</td><td></td><td></td></tr><tr><td>Inspire robot</td><td></td><td>v</td><td></td></tr><tr><td>Linkerbot</td><td>v</td><td>v</td><td>v</td></tr><tr><td>OY Motion</td><td></td><td>v</td><td></td></tr><tr><td rowspan="7">Integrator Self-developing</td><td>Fourier</td><td></td><td>v</td><td></td></tr><tr><td>MagicBot</td><td></td><td>v</td><td></td></tr><tr><td>Robotera</td><td></td><td></td><td>v</td></tr><tr><td>Tesla</td><td>v</td><td></td><td></td></tr><tr><td>UBTECH</td><td></td><td>v</td><td></td></tr><tr><td>Unitree</td><td></td><td></td><td>v</td></tr><tr><td>X Square RoboI</td><td>v</td><td></td><td></td></tr><tr><td rowspan="4">Component Suppliers</td><td>Hechuan</td><td>v</td><td></td><td></td></tr><tr><td>Leadshine</td><td>v</td><td></td><td></td></tr><tr><td>Paxini</td><td></td><td></td><td></td></tr><tr><td>Zhaowei</td><td></td><td></td><td>v</td></tr></table>

Source: Company website, Morgan Stanley Research

# In near term, grippers and task-specific end effectors remain the pragmatic path...

While dexterous hands are the ideal solution for interacting with "human-designed" environments, we think functionality, robustness, and efficiency are still limiting factors in the near term. As a result, two-finger grippers and specialized tools (like suction cup end effectors) are likely to remain the mainstream choice for basic, high-repeatability tasks such as box handling and pick-and-pack.

# ...But we expect, in 2026, dexterous hands will improve to reliably perform specialized tasks in constrained industrial and service settings, gradually ramping up penetration.

As the industry recognizes manipulation as the key barrier, we expect incremental capital, engineering attention, and ecosystem development to shift toward dexterous hands.

- Increasing focus on dexterous hands, not only hand specialist but also humanoid integrators and component suppliers: As discussed and shown in Exhibit 2, more players are developing dexterous hands, and we expect more to come. For example, Xiaomi hired Lu Zeyu, a former member of Tesla's Optimus dexterous hand team, to lead its dexterous hand development.   
- Increasing capital focus: Dexterous hand accounted for $7\%$ of total financing activities in 2025. We observed an accelerated trend of financing activities for dexterous hands in 2H25, and financing reached near Rmb4bn in just January and February 2026, a clear sign of incremental capital focus in this field.   
- A higher bar set by Tesla: We anticipate that enhancements in hand dexterity in the upcoming Tesla Optimus Gen 3 launch could help accelerate broader industry

progress by setting a higher reference bar.

- Gradual software improvement attributed to more high quality manipulation data: Compared to traditional teleops data collection, we see the industry using high-fidelity motion-control gloves with egocentric cameras to capture manipulation data (see our "brain" note). Also, Nvidia launched EgoScale, a human-to-dexterous-manipulation transfer framework, adding human egocentric as a large useful source for dexterous hand training.   
- That said, we expect the multiple hardware technology path will continue in parallel. As discussed, the mechanical characteristics of each solution are different with distinct pros and cons, and suitable for different use cases. In the near term, we think linkage could see more adoption for some basic pick-and-place tasks (as constrained by brain compatibilities).

Exhibit 3: Dexterous hands accounted for $7\%$ of financing activities in 2025...   
![](images/369c84bffc594217a6c0f40ab8612f2d20ab4522d00d7a821e00db253967c3be.jpg)  
Source: Company announcement, Morgan Stanley Research. Note: might not be inclusive.

Exhibit 5: ...and more high-value financing since 2026   

<table><tr><td>Date</td><td>Company</td><td>Amount (Rmb&#x27;mn)</td></tr><tr><td>6-Jan</td><td>Brainco</td><td>2,000</td></tr><tr><td>12-Feb</td><td>Linkerbot</td><td>1,500</td></tr><tr><td>24-Feb</td><td>Inspire Robots</td><td>hundreds million</td></tr></table>

Source: Company announcement, Morgan Stanley Research

Exhibit 4: ...with an accelerated trend in 2H25...   
![](images/f4bfa2c15ecbffb30d2fb3b040c84fd811da8cbffef49af60ed9c16417bfe38b.jpg)  
Source: Company announcement, Morgan Stanley Research. Note: might not be inclusive.

Exhibit 6: Key dexterous hands company shipment   

<table><tr><td></td><td>2025 Revenue/Shipment</td><td>2026 Target</td></tr><tr><td>ZHAOWEI(003021.SZ)</td><td>Humanoid-related revenue:Rmb20-30mn</td><td>Rmb100mn</td></tr><tr><td>灵巧手LINKERBOT (Private)</td><td>5-10k hands</td><td>50-100k hands</td></tr><tr><td>因时机器人INDERSE-ADVERT (Private)</td><td>~10k hands</td><td>-</td></tr><tr><td>OYMotion (Private)</td><td>5-6k hands</td><td>-</td></tr><tr><td>PaXini(Private)</td><td>Orders (including other products):over Rmb500mn</td><td>-</td></tr></table>

Source: News/company announcement, Morgan Stanley Research. Note: based on latest information available, may not reflect actual shipment.

This report references U.S. Executive Order 14105 and/or entities that may be in scope of such order. U.S. persons may be prohibited from engaging in certain transactions or otherwise require certain other transactions be notified to the U.S. Department of Treasury. Readers are solely responsible for ensuring that their investment or trade activities are carried out in compliance with applicable laws.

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

(as of February 28, 2026)

The Stock Ratings described below apply to Morgan Stanley's Fundamental Equity Research and do not apply to Debt Research produced by the Firm.

For disclosure purposes only (in accordance with FINRA requirements), we include the category headings of Buy, Hold, and Sell alongside our ratings of Overweight, Equal-weight, Not-Rated and Underweight. Morgan Stanley does not assign ratings of Buy, Hold or Sell to the stocks we cover. Overweight, Equal-weight, Not-Rated and Underweight are not the equivalent of buy, hold, and sell but represent recommended relative weightings (see definitions below). To satisfy regulatory requirements, we correspond Overweight, our most positive stock rating, with a buy recommendation; we correspond Equal-weight and Not-Rated to hold and Underweight to sell recommendations, respectively.

<table><tr><td></td><td colspan="2">Coverage Universe</td><td colspan="3">Investment Banking Clients (IBC)</td><td colspan="2">Other Material Investment Services Clients (MISC)</td></tr><tr><td>Stock Rating Category</td><td>Count</td><td>% of Total</td><td>Count</td><td>% of Total IBC</td><td>% of Rating Category</td><td>Count</td><td>% of Total Other MISC</td></tr><tr><td>Overweight/Buy</td><td>1528</td><td>41%</td><td>444</td><td>49%</td><td>29%</td><td>690</td><td>42%</td></tr><tr><td>Equal-weight/Hold</td><td>1590</td><td>43%</td><td>374</td><td>41%</td><td>24%</td><td>725</td><td>44%</td></tr><tr><td>Not-Rated/Hold</td><td>4</td><td>0%</td><td>1</td><td>0%</td><td>25%</td><td>1</td><td>0%</td></tr><tr><td>Underweight/Sell</td><td>588</td><td>16%</td><td>87</td><td>10%</td><td>15%</td><td>220</td><td>13%</td></tr><tr><td>Total</td><td>3,710</td><td></td><td>906</td><td></td><td></td><td>1636</td><td></td></tr></table>

Data include common stock and ADRs currently assigned ratings. Investment Banking Clients are companies from whom Morgan Stanley received investment banking compensation in the last 12 months. Due to rounding off of decimals, the percentages provided in the $\%$ of total column may not add up to exactly 100 percent.

# AnalystStockRatings

Overweight (O). The stock's total return is expected to exceed the average total return of the analyst's industry (or industry team's) coverage universe, on a risk-adjusted basis, over the next 12-18 months.

Equal-weight (E). The stock's total return is expected to be in line with the average for a return of the analyst's industry (or industry team's) coverage universe, on a risk-adjusted basis, over the next 12-18 months.

Not-Rated (NR). Currently the analyst does not have adequate conviction about the stock's total return relative to the average total return of the analyst's industry (or industry team's) coverage universe, on a risk-adjusted basis, over the next 12-18 months.

Underweight (U). The stock's total return is expected to be below the average total return of the analyst's industry (or industry team's) coverage universe on a risk-adjusted basis, over the next 12-18 months.

Unless otherwise specified, the time frame for price targets included in Morgan Stanley Research is 12 to 18 months.

# Analyst Industry Views

Attractive (A): The analyst expects the performance of his or her industry coverage universe over the next 12-18 months to be attractive vs. the relevant broad market benchmark, as indicated below.

InLine (I): The analyst expects the performance of his or her industry coverage universe over the next 12-18 months to be in line with the relevant broad market benchmark, as indicated below. Cautious (C): The analyst views the performance of his or her industry coverage universe over the next 12-18 months with caution vs. the relevant broad market benchmark, as indicated below. Benchmarks for each region are as follows: North America - S&P 500; Latin America - relevant MSCI country index or MSCI Latin America Index; Europe - MSCI Europe; Japan - TOPIX; Asia - relevant MSCI country index or MSCI sub-regional index or MSCI AC Asia Pacific ex Japan Index.

# Important Disclosures for Morgan Stanley Smith Barney LLC Customers

For Morgan Stanley specific disclosures, you may refer to https://www.morganstanley.com/eqr/disclosures/webapp/generalresearch.

Each Morgan Stanley research report is reviewed and approved on behalf of Morgan Stanley Smith Barney LLC. This review and approval is conducted by the same person who reviews the research report on behalf of Morgan Stanley. This could create a conflict of interest.

# Other Important Disclosures

m  t   t  s  i  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t 0

Morgan Stanley is not acting as a municipal advisor and the opinions or views contained herein are not intended to be, and do not constitute, advice within the meaning of Section 975 of the Dodd-Frank Wall Street Reform and Consumer Protection Act.

m your sales representative or go to Matrix at http://www.morganstanley.com/matrix.

Morgan Stanley Research is provided to our clients through our proprietary research portal on Matrix and also distributed electronically by Morgan Stanley to clients. Certain, but not all, Morgan Stanley Research products are also made available to clients through third-party vendors or redistributed to clients through alternate electronic means as a convenience. For access to all available Morgan Stanley Research, please contact your sales representative or go to Matrix at http://www.morganstanley.com/matrix.

Any access and/or use of Morgan Stanley Research is subject to Morgan Stanley's Terms of Use (http://www.morganstanley.com/terms.html). By accessing and/or using Morgan Stanley Research, you are indicating that you have read and agree to be bound by our Terms of Use (http://www.morganstanley.com/terms.html). In addition, you consent to Morgan Stanley processing

your personal data and using cookies in accordance with our Privacy Policy and our Global Cookies Policy (http://www.morganstanley.com/privacy_pledge.html), including for the purposes of setting your preferences and to collect readership data so that we can deliver better and more personalized service and products to you. To find out more information about how Morgan Stanley processes personal data, how we use cookies and how to reject cookies see our Privacy Policy and our Global Cookies Policy (http://www.morganstanley.com/privacy_pledge.html). Please use the provided link to review the Terms and Conditions and Most Important Terms and Conditions for Morgan Stanley India Company Private Limited (https://www.morganstanley.com/assets/pdfs/about-us-global-offices/india/Terms_and_conditions.pdf) and the following link to review the audit report (https://www.morganstanley.com/assets/pdfs/about-us-global-offices/india/Research_Audit_Report.pdf).

If you do not agree to our Terms of Use and/or if you do not wish to provide your consent to Morgan Stanley processing your personal data or using cookies please do not access our research. Morgan Stanley Research does not provide individually tailored investment advice. Morgan Stanley Research has been prepared without regard to the circumstances and objectives of those who receive it. Morgan Stanley recommends that investors independently evaluate particular investments and strategies, and encourages investors to seek the advice of a financial adviser. The appropriateness of an investment or strategy will depend on an investor's circumstances and objectives. The securities, instruments, or strategies discussed in Morgan Stanley Research may not be suitable for all investors, and certain investors may not be eligible to purchase or participate in some or all of them. Morgan Stanley Research is not an offer to buy or sell or the solicitation of an offer to buy or sell any security/instrument or to participate in any particular trading strategy. The value of and income from your investments may vary because of changes in interest rates, foreign exchange rates, default rates, prepayment rates, securities/instruments prices, market indexes, operational or financial conditions of companies or other factors. There may be time limitations on the exercise of options or other rights in securities/instruments transactions. Past performance is not necessarily a guide to future performance. Estimates of future performance are based on assumptions that may not be realized. If provided, and unless otherwise stated, the closing price on the cover page is that of the primary exchange for the subject company's securities/instruments.

The fixed income research analysts, strategists or economists principally responsible for the preparation of Morgan Stanley Research have received compensation based upon various factors, including quality, accuracy and value of research, firm profitability or revenues (which include fixed income trading and capital markets profitability or revenues), client feedback and competitive factors. Fixed Income Research analysts, strategists' or economists' compensation is not linked to investment banking or capital markets transactions performed by Morgan Stanley or the profitability or revenues of particular trading desks.

The "Important Regulatory Disclosures on Subject Companies" section in Morgan Stanley Research lists all companies mentioned where Morgan Stanley owns $1 \%$ or more of a class of common equity securities of the companies. For all other companies mentioned in Morgan Stanley Research, Morgan Stanley may have an investment of less than $1 \%$ in securities/instruments or derivatives of securities/instruments of companies and may trade them in ways different from those discussed in Morgan Stanley Research. Employees of Morgan Stanley not involved in the preparation of Morgan Stanley Research may have investments in securities/instruments or derivatives of securities/instruments of companies mentioned and may trade them in ways different from those discussed in Morgan Stanley Research. Derivatives may be issued by Morgan Stanley or associated persons.

With the exception of information regarding Morgan Stanley, Morgan Stanley Research is based on public information. Morgan Stanley makes every effort to use reliable, comprehensive information, but we make no representation that it is accurate or complete. We have no obligation to tell you when opinions or information in Morgan Stanley Research change apart from when we intend to discontinue equity research coverage of a subject company. Facts and views presented in Morgan Stanley Research have not been reviewed by, and may not reflect information known to, professionals in other Morgan Stanley business areas, including investment banking personnel.

Morgan Stanley Research personnel may participate in company events such as site visits and are generally prohibited from accepting payment by the company of associated expenses unless pre-approved by authorized members of Research management.

Morgan Stanley may make investment decisions that are inconsistent with the recommendations or views in this report.

To our readers based in Taiwan or trading in Taiwan securities/instruments: Information on securities/instruments that trade in Taiwan is distributed by Morgan Stanley Taiwan Limited ("MSTL"). Such information is for your reference only. The reader should independently evaluate the investment risks and is solely responsible for their investment decisions. Morgan Stanley Research may not be distributed to the public media or quoted or used by the public media without the express written consent of Morgan Stanley. Any non-customer reader within the scope of Article 7-1 of the Taiwan Stock Exchange Recommendation Regulations accessing and/or receiving Morgan Stanley Research is not permitted to provide Morgan Stanley Research to any third party (including but not limited to related parties, affiliated companies and any other third parties) or engage in any activities regarding Morgan Stanley Research which may create or give the appearance of creating a conflict of interest. Information on securities/instruments that do not trade in Taiwan is for informational purposes only and is not to be construed as a recommendation or a solicitation to trade in such securities/instruments. MSTL may not execute transactions for clients in these securities/instruments.

Certain information in Morgan Stanley Research was sourced by employees of the Shanghai Representative Office of Morgan Stanley Asia Limited for the use of Morgan Stanley Asia Limited. Morgan Stanley is not incorporated under PRC law and the research in relation to this report is conducted outside the PRC. Morgan Stanley Research does not constitute an offer to sell or the solicitation of an offer to buy any securities in the PRC. PRC investors shall have the relevant qualifications to invest in such securities and shall be responsible for obtaining all relevant approvals, licenses, verifications and/or registrations from the relevant governmental authorities themselves. Neither this report nor any part of it is intended as, or shall constitute, provision of any consultancy or advisory service of securities investment as defined under PRC law. Such information is provided for your reference only.

Morgan Stanley Research is disseminated in Brazil by Morgan Stanley C.T.V.M. S.A. located at Av. Brigadeiro Faria Lima, 3600, 6th floor, São Paulo - SP, Brazil; and is regulated by the Comissao de Valores Mobiliarios; in Mexico by Morgan Stanley Mexico, Casa de Bolsa, S.A. de C.V which is regulated by Comision Nacional Bancaria y de Valores. Paseo de los Tamarindos 90, Torre 1, Col. Bosques de Las Lomas Floor 29, 05120 Mexico City; in Japan by Morgan Stanley MUFG Securities Co., Ltd. and, for Commodities related research reports only, Morgan Stanley Capital Group Japan Co., Ltd; in Hong Kong by Morgan Stanley Asia Limited (which accepts responsibility for its contents) and by Morgan Stanley Bank Asia Limited; in Singapore by Morgan Stanley Asia (Singapore) Pte. (Registration number 199206298Z) and/or Morgan Stanley Asia (Singapore) Securities Pte Ltd (Registration number 200008434H), regulated by the Monetary Authority of Singapore (which accepts legal responsibility for its contents and should be contacted with respect to any matters arising from, or in connection with, Morgan Stanley Research) and by Morgan Stanley Bank Asia Limited, Singapore Branch (Registration number T14FC018); in Australia to "wholesale clients" within the meaning of the Australian Corporations Act by Morgan Stanley Australia Limited A.B.N. 67 003 734 576, holder of Australian financial services license No. 233742, which accepts responsibility for its contents; in Australia to "wholesale clients" and "retail clients" within the meaning of the Australian Corporations Act by Morgan Stanley Wealth Management Australia Pty Ltd (A.B.N. 19 009 145 555, holder of Australian financial services license No. 240813, which accepts responsibility for its contents; in Korea by Morgan Stanley & Co International plc, Seoul Branch; in India by Morgan Stanley India Company Private Limited having Corporate Identification No (CIN) U22990MH1998PTC15305, regulated by the Securities and Exchange Board of India ("SEBI") and holder of licenses as a Research Analyst (SEBI Registration No. INH000001105); Stock Broker (SEBI Stock Broker Registration No. INZ000244438), Merchant Banker (SEBI Registration No. INM000011203), and depository participant with National Securities Depository Limited (SEBI Registration No. IN-DP-NSDL-567-2021) having registered office at Altimus, Level 39 & 40, Pandurang Budhkar Marg, Worli, Mumbai 400018, India; Telephone no. +91-22-61181000; Compliance Officer Details: Mr. Tejarshi Hardas, Tel. No.: +91-22-61181000 or Email: tejarshi.hardas@morganstanley.com; Grievance officer details: Mr. Tejarshi Hardas, Tel. No.: +91-22-61181000 or Email: msic-compliance@morganstanley.com. Morgan Stanley India Company Private Limited (MSICPL) may use AI tools in providing research services. All recommendations contained herein are made by the duly qualified research analysts; in Canada by Morgan Stanley Canada Limited; in Germany and the European Economic Area where required by Morgan Stanley Europe S.E., authorised and regulated by Bundesanstalt fuer Finanzdienstleistungsaufsicht (BaFin) under the reference number 149169; in the US by Morgan Stanley

& Co. LLC, which accepts responsibility for its contents. Morgan Stanley & Co. International plc, authorized by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the Prudential Regulation Authority, disseminates in the UK research that it has prepared, and research which has been prepared by any of its affiliates, only to persons who (i) are investment professionals falling within Article 19(5) of the Financial Services and Markets Act 2000 (Financial Promotion) Order 2005 (as amended, the "Order"); (ii) are persons who are high net worth entities falling within Article 49(2)(a) to (d) of the Order; or (iii) are persons to whom an invitation or inducement to engage in investment activity (within the meaning of section 21of the Financial Services and Markets Act 2000, as amended) may otherwise lawfully be communicated or caused to be communicated. RMB Morgan Stanley Proprietary Limited is a member of the JSE Limited and A2X (Pty) Ltd. RMB Morgan Stanley Proprietary Limited is a joint venture owned equally by Morgan Stanley International Holdings Inc. and RMB Investment Advisory (Proprietary) Limited, which is wholly owned by FirstRand Limited. The information in Morgan Stanley Research is being disseminated by Morgan Stanley Saudi Arabia, regulated by the Capital Market Authority in the Kingdom of Saudi Arabia, and is directed at Sophisticated investors only.

Morgan Stanley Hong Kong Securities Limited is the liquidity provider/market maker for securities of China State Construction Engineering, WeiChai Power, Zoomlion Heavy Industry listed on the Stock Exchange of Hong Kong Limited. An updated list can be found on HKEx website: http://www.hkex.com.hk.

The information in Morgan Stanley Research is being communicated by Morgan Stanley & Co. International plc (DIFC Branch), regulated by the Dubai Financial Services Authority (the DFSA) or by Morgan Stanley & Co. International plc (ADGM Branch), regulated by the Financial Services Regulatory Authority Abu Dhabi (the FSRA), and is directed at Professional Clients only, as defined by the DFSA or the FSRA, respectively. The financial products or financial services to which this research relates will only be made available to a customer who we are satisfied meets the regulatory criteria of a Professional Client. A distribution of the different MS Research ratings or recommendations, in percentage terms for Investments in each sector covered, is available upon request from your sales representative.

The information in Morgan Stanley Research is being communicated by Morgan Stanley & Co. International plc (QFC Branch), regulated by the Qatar Financial Centre Regulatory Authority (the QFCRA), and is directed at business customers and market counterparties only and is not intended for Retail Customers as defined by the QFCRA.

As required by the Capital Markets Board of Turkey, investment information, comments and recommendations stated here, are not within the scope of investment advisory activity. Investment advisory service is provided exclusively to persons based on their risk and income preferences by the authorized firms. Comments and recommendations stated here are general in nature. These opinions may not fit to your financial status, risk and return preferences. For this reason, to make an investment decision by relying solely to this information stated here may not bring about outcomes that fit your expectations.

The trademarks and service marks contained in Morgan Stanley Research are the property of their respective owners. Third-party data providers make no warranties or representations relating to the accuracy, completeness, or timeliness of the data they provide and shall not have liability for any damages relating to such data. The Global Industry Classification Standard (GICS) was developed by and is the exclusive property of MSCI and S&P.

Morgan Stanley Research, or any portion thereof may not be reprinted, sold or distributed without the written consent of Morgan Stanley.

Indicators and trackers referenced in Morgan Stanley Research may not be used as, or treated as, a benchmark under Regulation EU 2016/1011, or any other similar framework. The issuers and/or fixed income products recommended or discussed in certain fixed income research reports may not be continuously followed. Accordingly, investors should regard those fixed income research reports as providing standards analysis and should not expect continuing analysis or additional reports relating to such issuers and/or individual fixed income products. Morgan Stanley may hold, from time to time, material financial and commercial interests regarding the company subject to the Research report.

Registration granted by SEBl and certification from the National Institute of Securities Markets (NISM) in no way guarantee performance of the intermediary or provide any assurance of returns to investors. Investment in securities market are subject to market risks. Read all the related documents carefully before investing.

INDUSTRY COVERAGE: China Industrials   

<table><tr><td>COMPANY (TICKER)</td><td>RATING (AS OF)</td><td>PRICE* (03/05/2026)</td></tr><tr><td>Chelsea Wang</td><td></td><td></td></tr><tr><td>China Railway Group (601390.SS)</td><td>E (05/12/2022)</td><td>Rmb5.93</td></tr><tr><td>China Railway Group (0390.HK)</td><td>E (08/11/2025)</td><td>HK$4.81</td></tr><tr><td>China State Construction Engineering (601668.SS)</td><td>U (08/11/2025)</td><td>Rmb5.00</td></tr><tr><td>Han's Laser (002008.SZ)</td><td>O (10/02/2025)</td><td>Rmb71.48</td></tr><tr><td>Hefei Meyer Optoelectronic Technology (002690.SZ)</td><td>E (09/08/2025)</td><td>Rmb18.93</td></tr><tr><td>iRay Technology Company Limited (688301.SS)</td><td>E (01/16/2025)</td><td>Rmb125.20</td></tr><tr><td>Neway Valve (Suzhou) Co., Ltd (603699.SS)</td><td>O (09/12/2025)</td><td>Rmb55.47</td></tr><tr><td>Shanghai BOCHU Electronic Technology (688188.SS)</td><td>O (08/22/2024)</td><td>Rmb147.18</td></tr><tr><td>Shenzhen Envicool Technology Co Ltd (002837.SZ)</td><td>O (08/19/2024)</td><td>Rmb102.10</td></tr><tr><td>Sheng Zhong</td><td></td><td></td></tr><tr><td>Beijing Geekplus Technology Co., Ltd. (2590.HK)</td><td>O (08/07/2025)</td><td>HK$20.70</td></tr><tr><td>Centre Testing International Group (300012.SZ)</td><td>E (11/18/2024)</td><td>Rmb15.60</td></tr><tr><td>CRRC Corp Ltd (1766.HK)</td><td>U (01/22/2026)</td><td>HK$5.81</td></tr><tr><td>CRRC Corp Ltd (601766.SS)</td><td>U (01/22/2026)</td><td>Rmb6.25</td></tr><tr><td>DR Laser (300776.SZ)</td><td>E (12/17/2021)</td><td>Rmb90.34</td></tr><tr><td>Estun Automation Co Ltd (002747.SZ)</td><td>U (06/30/2022)</td><td>Rmb21.99</td></tr><tr><td>Haitian International Holdings Limited (1882.HK)</td><td>E (09/08/2025)</td><td>HK$23.26</td></tr><tr><td>Hongfa Technology Co Ltd (600885.SS)</td><td>O (05/23/2023)</td><td>Rmb31.68</td></tr><tr><td>Jiangsu Guomao Reducer Co Ltd (603915.SS)</td><td>U (01/08/2025)</td><td>Rmb15.79</td></tr><tr><td>Jiangsu Hengli Hydraulic Co.Ltd (601100.SS)</td><td>O (05/23/2023)</td><td>Rmb106.40</td></tr><tr><td>Jingsheng Mechanical &amp; Electrical Co (300316.SZ)</td><td>U (01/08/2025)</td><td>Rmb48.01</td></tr><tr><td>Leader Harmonious Drive Systems (688017.SS)</td><td>O (01/22/2026)</td><td>Rmb212.99</td></tr><tr><td>Sany Heavy Industry Co., Ltd. (600031.SS)</td><td>O (01/08/2025)</td><td>Rmb22.08</td></tr><tr><td>Shenzhen Inovance Technology (300124.SZ)</td><td>O (05/19/2025)</td><td>Rmb70.39</td></tr><tr><td>Shenzhen SC New Energy Technology Corp (300724.SZ)</td><td>U (09/08/2025)</td><td>Rmb114.22</td></tr><tr><td>Sinotruk (Hong Kong) Limited (3808.HK)</td><td>E (05/19/2025)</td><td>HK$38.06</td></tr><tr><td>Suzhou Maxwell Technologies Co Ltd (300751.SZ)</td><td>U (09/15/2023)</td><td>Rmb265.00</td></tr><tr><td>Times Electric (3898.HK)</td><td>E (01/22/2026)</td><td>HK$41.10</td></tr><tr><td>WeiChai Power (2338.HK)</td><td>E (09/08/2025)</td><td>HK$31.74</td></tr><tr><td>WeiChai Power (000338.SZ)</td><td>E (09/08/2025)</td><td>Rmb27.91</td></tr><tr><td>Wuxi Autowell Technology Co Ltd (688516.SS)</td><td>U (09/08/2025)</td><td>Rmb80.64</td></tr><tr><td>Wuxi Lead Intelligent (300450.SZ)</td><td>O (09/08/2025)</td><td>Rmb50.50</td></tr><tr><td>Zhejiang Dingli Machinery Co Ltd. (603338.SS)</td><td>O (11/05/2025)</td><td>Rmb53.99</td></tr><tr><td>Zhejiang Hangke Technology (688006.SS)</td><td>O (09/08/2025)</td><td>Rmb26.93</td></tr><tr><td>Zhejiang Shuanghuan Driveline Co. Ltd. (002472.SZ)</td><td>O (08/25/2023)</td><td>Rmb38.50</td></tr><tr><td>Zoomlion Heavy Industry (1157.HK)</td><td>O (09/08/2025)</td><td>HK$9.75</td></tr><tr><td>Zoomlion Heavy Industry (000157.SZ)</td><td>O (09/08/2025)</td><td>Rmb9.72</td></tr></table>

Stock Ratings are subject to change. Please see latest research for each company.   
* Historical prices are not split adjusted.

© 2026 Morgan Stanley