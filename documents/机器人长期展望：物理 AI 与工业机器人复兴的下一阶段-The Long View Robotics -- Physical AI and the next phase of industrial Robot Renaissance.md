# Global Automation

# The Long View: Robotics -- Physical AI and the next phase of industrial Robot Renaissance

![](images/23a5ac8251df355522dfadc622b8b633482bb214f2b92ccfbef6a693fed2298e.jpg)

Jay Huang, Ph.D.

+852 2123 2631

jay.huang@bernsteinsg.com

![](images/bf5a89ffd1fdd48bc2377d296050256505c4de290f0cc88c2944ddeacec96436.jpg)

Weibin Liang, Ph.D.

+852 2123 2666

weibin.liang@bernsteinsg.com

![](images/2a20836ee621e8bed6e4fd8a452d9473440a2163275b6c7f1fbe9622127c2948.jpg)

Dien Wang, Ph.D.

+852 2123 2622

dien.wang@bernsteinsg.com

Robotics is a frontier of physical AI. For industrial robots, there has been a notable inflection in adoption — a renaissance — since around 2020 (Exhibit 4). Most recently, the progression of AI is ushering this Robot Renaissance into a new phase, elevating the industry's CAGR to low-teens and increasing the long-term TAM by many folds.

The original Robot Renaissance was characterized by a shift from pre-programmed, fixed paths to real-time flexible path planning, hence enabling new applications including machine tending, palletizing, and smart welding. The next phase advances from path planning to complex task planning (Exhibit 1), unlocking applications that require "brain" functions, such as long-sequence, high dexterity tasks, handling soft materials, and deep machine/machine or human/machine collaborations. Without these new applications, industrial robot industry growth would likely moderate to single digit. With both phases of the renaissance, we forecast the ten-year CAGR to accelerate to  $12\%$  and sustain well beyond the next decade (Exhibit 2). One way to understand the long-term potential is to see the huge variance of robot penetration across industries and processes (Exhibit 6, Exhibit 7), and that enhanced robot flexibility, through path and task planning, can narrow the penetration gap.

Physical AI is the enabling technology behind the new Robot Renaissance. It is not a new type of "AI robots" but a multi-layer AI ecosystem around the robots (Exhibit 8 to Exhibit 10). It consists of 1) robots and their digital twins; 2) task/path planning software increasingly powered by multimodal AI (the "robotic brain models"); 3) sensors that collect physical data of the robot and its environment; and 4) a digital representation of the environment with the ability to simulate interactions that obey real physics (the "world models"). This is parallel to the humanoid robotics ecosystem we discussed recently (see here).

The following points are critical to assessing the impact of physical AI on industry players, but they are often misunderstood. First, Physical AI expands robot functions but does not disrupt robot makers. The additional "brain models" and "world models" do not replace the high precision motion control algorithm embedded in the robots (Exhibit 8). Second, the "brain" and the "world" are two distinct layers served by different players (Exhibit 9, Exhibit 10). Third, demand for sensors, of both vision and non-vision such as tactile, will greatly increase, to provide increasingly sophisticated input to both robotic task planning and the building of the "world". Fourth, leading robot makers such as FANUC are extending into the "brain" layer, but also actively seek external collaboration there and in the "world" layer. It is in this light we understand its recent announcement of opening to ROS2 and the collaboration with NVIDIA (link).

In industrial robotics, the word "physical" in Physical AI is embodied in physical equipment (robots), physical environment, and physical data. Key beneficiaries of this trend are FANUC, Keyence, and Mech-Mind (not listed).

# DETAILS

The original Robot Renaissance was characterized by a shift from pre-programmed, fixed paths to real-time flexible path planning, hence enabling new applications including machine tending, palletizing, and smart welding. The next phase advances from path planning to complex task planning (Exhibit 1), unlocking applications that require "brain" functions, such as long-sequence, high dexterity tasks, handling soft materials, and deep machine/machine or human/machine collaborations. Without these new applications, industrial robot industry growth would likely moderate to single digit. With both phases of the renaissance, we forecast the ten-year CAGR to accelerate to  $12\%$  and sustain well beyond the next decade (Exhibit 2). One way to understand the long-term potential is to see the huge variance of robot penetration across industries and processes (Exhibit 6, Exhibit 7), and that enhanced robot flexibility, through path and task planning, can narrow the penetration gap.

EXHIBIT 1: The original Robot Renaissance marked a shift from pre-programmed, fixed paths to real-time, flexible path planning, and the next phase progresses from path planning to complex task planning.

![](images/5f20fe15201e74b423dd514175f36c49e0854d3a06999f365ebe023f20ac0243.jpg)

Source: "X-VLA: Soft-Prompted Transformer as Scalable Cross-Embodiment Vision-Language-Action Model" by Jinliang Zheng and etc., Bernstein analysis

EXHIBIT 2: With both phases of the renaissance—real-time flexible path planning and complex task planning—we forecast the ten-year CAGR to accelerate to  $12\%$  and to remain strong well beyond the next decade.  
![](images/3f65e985be7815ac9c57e0aeedbfc170b12a432ecb1e59388a799c06b1b1df48.jpg)  
Source: IFR, Bernstein estimates and analysis

EXHIBIT 3: Global industrial robot shipment mix: fixed-path, real time flexible path planning, and complex task planning  
![](images/df7608a407edaf3680de2ad3f6bfab50d67db5f94427269a2ae513d7094053d6.jpg)  
Source: IFR, Bernstein estimates and analysis

EXHIBIT 4: For industrial robots, there has been a notable inflection in adoption since around 2020.  
![](images/6b3202cdfe11287901347f182224bfb4ad80807ede20788427d30a7453401f4f.jpg)  
Source: International Federation of Robotics, Haver, Japan Ministry of Internal Affairs and Communications Labor Force Survey, Bernstein analysis.

EXHIBIT 5: 3D-vision-guided robot is on a steadily rising adoption curve.  
![](images/990fc88f3ec325e20f357177d8d097db4f23a79caa6841ca26161d7c67e1a018.jpg)  
Source: MIR Databank, Bernstein analysis

EXHIBIT 6: Low automation adoption rates in assembly processes indicate significant upside potential.  
![](images/5aca5f370a271610eeea968b7101488d7d64e508de0c162b204dcf1fc7f1ed21.jpg)  
Source: Bernstein estimates and analysis  
Source: Statistics Bureau of Japan, Japan Robot Association, Japan Automobile Manufacturers Association, Bernstein analysis

![](images/9a204aa96a34b2200272ba60e0e72f1bf911f9abdeabf8c448893f30f99fa326.jpg)  
EXHIBIT 7: The upside potential in the broad conventional manufacturing sectors is significant.

Physical AI is the enabling technology behind the new Robot Renaissance. It is not a new type of "AI robots" but a multi-layer AI ecosystem around the robots (Exhibit 8 to Exhibit 10). It consists of:

1. Robots and their digital twins. Industrial robots are the frontier of physical AI, as they are the core components that interact with the physical world. Both the hardware (e.g., servo motors and reducers) and the embedded motion-control, kinematic and dynamic analysis software, constitute the essential components of an industrial robot (see more details in our robot technology primer: Robotics: A technology deep dive).

2. Task/path planning software increasingly powered by multimodal AI (the "robotic brain models") which can perceive and reason about information collected by sensors and plan actions for industrial robots to execute. It complies with the laws of physics (such as gravity and geometric constraints) and is capable of interacting with the physical world around industrial robots, including its surrounding environment and other equipment. In addition to complying with the laws of physics, it also needs to incorporate process-specific know-how—for example, the different levels of tension that must be applied to a cable at various stages of harness installation (Exhibit 15).  
3. Sensors that collect physical data of the robot and its environment, which is critical for task and path planning, and they help construct or update the "world models".  
4. A digital representation of the environment with the ability to simulate interactions that obey real physics (the "world models"), which is used for training multimodal AI, virtual deployment for floor and production-line planning, and predictive maintenance.

This is parallel to the humanoid robotics ecosystem we discussed recently note Humanoid Robotics: Who plays where.

EXHIBIT 8: Software and hardware architecture of a Physical AI system in the manufacturing space.  
![](images/42526bff059e9c1eba8fdf33c89fa6d313ef66e3035e8358e6886ba48f286920.jpg)  
Source: Wiki common, Bernstein analysis

EXHIBIT 9: Industrial robots serve as the core component of Physical AI to interact with the "world" around it.  
![](images/0bbe86ffe6e8b8fd60ece4a5b18202adeceef24da95ae14f9a43120d30b9541b.jpg)  
Source: Bernstein analysis

EXHIBIT 10: Key technologies and their notable suppliers related to Physical AI for industrial robots.  

<table><tr><td>Key component of Physical AI</td><td>Hardware</td><td>Software</td><td>Notable players</td></tr><tr><td>Industrial robot</td><td>✓</td><td>(motion control &amp; kinematic analysis)</td><td>FANUC, ABB Robotics, KUKA, Yaskawa, Inovance, Estun</td></tr><tr><td>Task/path planning</td><td></td><td>(data perception, reasoning, action planning)</td><td>Nvidia (Isaac ROS), ROS 2, FANUC (ROBOGUIDE), ABB Robotics (RobotStudio), Mech-Mind (Mech-Viz), Dora-RS</td></tr><tr><td>Sensing</td><td>(2D&amp;3D camera, laser sensor)</td><td>(detection, identification, location)</td><td>Keyence, Cognex, HikRobot (subsidiary of Hikvision), Mech-Mind, Hesai, RoboSense, ATI, OnRobot, Keli</td></tr><tr><td>&quot;World around robots&quot;</td><td></td><td>(simulation, AI training)</td><td>Nvidia (Omniverse), MuJoCo, Huawei (PanGu), Genesis</td></tr><tr><td>IIoT</td><td></td><td>(operation monitoring and control)</td><td>Siemens (MindSphere), Schneider (AVEVA), Rockwell (FactoryTalk), FANUC (FIELD), Inovance (iFA)</td></tr></table>

Note: We highlight publicly listed companies in bold. Nvidia is covered by Bernstein U.S. Semiconductors team. MuJoCo was acquired by Google (Alphabet) which is covered by Bernstein U.S. Internet team. Schneider is covered by Bernstein European Capital Goods team. KUKA is a subsidiary of Midea covered by China Consumer team. ABB Robotics division is acquired by SoftBank Group. Softbank, Siemens, Rockwell, Robosense, Yaskawa, and Keli are not covered by Bernstein. ATI, OnRobot, Mech-Mind are private.

Source: Bernstein analysis

The following points are critical to assessing the impact of physical AI on industry players, but they are often misunderstood:

1. Physical AI expands robot functions but does not disrupt robot makers. The additional "brain models" and "world models" do not replace the high precision motion control algorithm embedded in the robots (Exhibit 8). In industrial robots, while the "brain models" handle high-level control (path/task planning), the numerical control (NC) algorithms execute the actual motion. Because 6-DoF (degree of freedom) control in 3D space is already well-developed, conventional NC algorithms provide much higher control accuracy than AI-based control methods.  
2. The "brain" and the "world" are two distinct layers served by different players (Exhibit 9, Exhibit 10). The "world models" aim to simulate interactions that obey real physics by using the physical laws learned from real-world data. This approach is more feasible than conventional numerical-based methods for simulating interactions between robots and objects with complex shapes and unknown material properties. Conventional numerical methods require precise modeling of object geometries and material properties, which is impractical or impossible for many applications. For example, during cloth folding, countless contact points can form within wrinkles (Exhibit 11 and Exhibit 12).  
3. Demand for sensors, of both vision and non-vision such as tactile, will greatly increase, to provide increasingly sophisticated input to both robotic task planning and the building of the "world".  
4. Leading robot makers such as FANUC are extending into the "brain" layer, but also actively seek external collaboration there and in the "world" layer. It is in this light we understand its recent announcement of opening to ROS2 and the collaboration with NVIDIA (link).

In industrial robotics, the word "physical" in Physical AI is embodied in physical equipment (robots), physical environment, and physical data. Key beneficiaries of this trend include FANUC, Keyence, and Mech-Mind (not listed, Exhibit 10).

EXHIBIT 11: Using generative AI to predict the states of clothes during the folding process  
![](images/93736918479d339754e28473acc76374f622e1dfdd7c93954edd98df5f6a7c0f.jpg)  
Source: "Diffusion Dynamics Models with Generative State Estimation for Cloth Manipulation" by Tongxuan Tian and etc., Bernstein analysis

# EXHIBIT 12: ... and the predicted results are close to the ground truth.

![](images/2ff52b9c33c9c22fcbe1231f3141adaaabeb7e82961aa869fcf2e63c39adb093.jpg)  
(a) Raw Point Cloud

![](images/b4ab9b0923b541867aaaf4795f3ac8282380876530def3da106d9bab6e3a2078.jpg)

![](images/edc669f50d2e6e09ff9fa00ded5cb5609f28643a6feb8a746d5e7dc5be01ad31.jpg)

![](images/8f181c9c9b43be2756c180cad702c2cd776a8636f0fbf35417b6765478dd20b3.jpg)

![](images/7492a1d79c3b0960dd83bcb011b00d6e5e30ef7a608a8ae27691e04306d0cdc3.jpg)

![](images/526aaa2a8f99656fc26466c1a930cefa6ef420ccf37f0b72bce6e29fd565746a.jpg)

![](images/edac8a9092682a5a14ff985831f4f90e354d7369c9bc05d247774ed5ba4dd89b.jpg)  
(b) Segmented Point Cloud

![](images/fffb1d138a94f33ef23cea8080c77966bf3dcfa126e8be3f9c442d5a4800ae5f.jpg)

![](images/905733e62140eed36bee754fe55683f92d7c868501f82dd45781360131689d44.jpg)

![](images/c22d78f0b07edb3edda4c46f5c31230fa401354251498aa20ed6c5c0fecfde1d.jpg)

![](images/ec39291af1cc4b65246da4baee120bc48a088df5bc600bd5ff96ea5c822c6588.jpg)

![](images/a7075873b1364ca06683ccf14aeb37681ef0b13405c24c0781fdb03ffb8d0882.jpg)

![](images/73022b5dcea9b04c0d5cd900782efc05fc84b4b6d633d929f53a0e8b002134ba.jpg)  
(c) Estimated State

![](images/c19c802b3f99a0ebe48a3dcf658b32491ef806a9734a87044dd5dcd698752c6f.jpg)

![](images/fdd8a032c367999a3d29689da066c87d0090e8497a4b4424ee58a20c6493041e.jpg)

![](images/9c38be029e9597924a7ed96e81b0851773f66ec918347a1e3f686f3421b40ff3.jpg)

![](images/63c18005a4d2a9d92a83330a1f9c5078784fc3eaae37fb99f3a7a2d425e79203.jpg)

![](images/51a315c71f0cfecb0d1f72430a6c6a853a8629f6df244c6b2adf058482d7bd1a.jpg)

Source: "Diffusion Dynamics Models with Generative State Estimation for Cloth Manipulation" by Tongxuan Tian and etc., Bernstein analysis

EXHIBIT 13: Autonomous movement planning is the key to next generation robotics  
![](images/ee67ac071b91b206fd6b2b4389df8a1ea11ed5be23528597b1c81297744f98d5.jpg)  
Source: FANUC, Bernstein analysis

![](images/a088cd8798cc3c83c8f8535016922fec7049a5fc91ed9f8bb16d6b0a4031e35f.jpg)  
EXHIBIT 14: Using a cobot to operate a machine tool  
7. Pushing the button to start a machine tool

![](images/7a1a2d56cb5c42a3c4e041a0d0da9db1ef1f9818c69ee7221c989644be094d6d.jpg)  
Gripping the handle to open the door of a machine tool

Source:Keyence,Bernstein analysis

EXHIBIT 15: Complex assembly required multi-robot collaboration, precise force control, and reasoning and planning based on perception on the current state of the assembly task.

![](images/582f544f3827de2e251f180330444a6b323beaaa01d0cd81dd901091cf0f9595.jpg)

![](images/adb631a286db9af6fda2d259291f8f77c3502d6ad853d0012c2a9291bbc73b26.jpg)

# Dual-robot arms routing cable with tension control

(left: loosely hold the cable; right: tighten the cable during routing)

Source: FANUC, Bernstein analysis

EXHIBIT 16: Integrating NVIDIA's Isaac Sim platform with FANUC's ROBOGUIDE software enables highly accurate simulations of robot operations in car production lines.

![](images/c555586fd24ca99a3e2e1d9e72850c8b4731e5d34ac97b3d08cefeec05b34d39.jpg)

Source: FANUC, Bernstein analysis

# INVESTMENT IMPLICATIONS

Reiterate Outperform for FANUC, Keyence, Inovance, Cognex, Hikvision, and Harmonic Drive; Market Perform for Estun.

BERNSTEIN TICKER TABLE  

<table><tr><td rowspan="2"></td><td colspan="4">21 Jan 2026</td><td>TTM</td><td colspan="4">Reported EPS</td><td colspan="3">Reported P/E (x)</td></tr><tr><td></td><td colspan="2">Closing</td><td>Rel.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Ticker</td><td>Rating</td><td>Cur</td><td>Price</td><td>Target</td><td>Perf.</td><td>Cur</td><td>2024A</td><td>2025E</td><td>2026E</td><td>2024A</td><td>2025E</td><td>2026E</td></tr><tr><td>002747.CH (Estun)</td><td>M</td><td>CNY</td><td>25.13</td><td>24.00</td><td>(8.7)%</td><td>CNY</td><td>(0.93)</td><td>0.07</td><td>0.19</td><td>(27.0)</td><td>353.0</td><td>129.2</td></tr><tr><td>6954.JP (Fanuc)</td><td>O</td><td>JPY</td><td>6,541.00</td><td>7,000.00</td><td>9.6%</td><td>JPY</td><td>157.31</td><td>179.74</td><td>210.87</td><td>41.6</td><td>36.4</td><td>31.0</td></tr><tr><td>6861.JP (Keyence)</td><td>O</td><td>JPY</td><td>59,520</td><td>81,000</td><td>(42.5)%</td><td>JPY</td><td>1,524.13</td><td>1,643.77</td><td>1,797.56</td><td>39.1</td><td>36.2</td><td>33.1</td></tr><tr><td>CGNX (Cognex)</td><td>O</td><td>USD</td><td>38.92</td><td>49.00</td><td>(18.8)%</td><td>USD</td><td>0.61</td><td>0.71</td><td>1.18</td><td>63.8</td><td>55.0</td><td>33.0</td></tr><tr><td>6324.JP (HDSI)</td><td>O</td><td>JPY</td><td>3,885.00</td><td>5,000.00</td><td>(38.2)%</td><td>JPY</td><td>36.57</td><td>17.59</td><td>62.35</td><td>106.2</td><td>220.8</td><td>62.3</td></tr><tr><td>300124.CH (Inovance)</td><td>O</td><td>CNY</td><td>80.08</td><td>95.00</td><td>(4.6)%</td><td>CNY</td><td>1.60</td><td>2.09</td><td>2.43</td><td>50.0</td><td>38.4</td><td>32.9</td></tr><tr><td>002415.CH (Hikvision)</td><td>O</td><td>CNY</td><td>32.60</td><td>38.00</td><td>(20.0)%</td><td>CNY</td><td>1.30</td><td>1.46</td><td>1.68</td><td>25.1</td><td>22.3</td><td>19.4</td></tr><tr><td>ASIAX</td><td></td><td></td><td>1,703.90</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>JPL</td><td></td><td></td><td>2,319.22</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>SPX</td><td></td><td></td><td>6,875.62</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

O - Outperform, M - Market-Perform, U - Underperform, NR - Not Rated, CS - Coverage Suspended  
6954.JP base year is 2025;  
Source: Bloomberg, Bernstein estimates and analysis.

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
- Neutral (N): Stock will perform in line with the market index to within  $+/-10$  pp  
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

Certain affiliates of Bernstein act as market maker or liquidity provider in the equities securities of: Cognex Corp.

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

To our readers in Canada: If this publication pertains to a Canadian domiciled company, it is being distributed in Canada by Sanford C. Bernstein (Canada) Limited, which is licensed and regulated by the Canadian Investment Regulatory Organization. If the publication pertains to a non-Canadian domiciled company, it is being distributed by Bernstein Institutional Services LLC, which

is licensed and regulated by both the SEC and FINRA, into Canada under the International Dealers Exemption.

This document may not be passed onto any person in Canada unless that person qualifies as "permitted client" as defined in Section 1.1 of NI 31-103.

To our readers in Brazil: This report has been prepared by Bernstein Institutional Services LLC, and Banco BTG Pactual S.A. ("BTG") is responsible for the distribution of this report in Brazil.

To readers in the United Kingdom: This publication has been issued or approved for issue in the United Kingdom by Bernstein Autonomous LLP, authorised and regulated by the Financial Conduct Authority and located at 60 London Wall, London EC2M 5SH, +44 (0)20-7170-5000. Registered in England & Wales No OC343985.

This document is for distribution only to persons who (i) have professional experience in matters relating to investments falling within Article 19(5) of the Financial Services and Markets Act 2000 (Financial Promotion) Order 2005 (as amended, the "Financial Promotion Order"), (ii) are persons falling within Article 49(2)(a) to (d) ("high net worth companies, unincorporated associations, etc.") of the Financial Promotion Order, (iii) are outside the United Kingdom, or (iv) are persons to whom an invitation or inducement to engage in investment activity (within the meaning of section 21 of the FSMA) in connection with the issue or sale of any securities may otherwise lawfully be communicated or caused to be communicated (all such persons together being referred to as "relevant persons"). This document is directed only at relevant persons and must not be acted on or relied on by persons who are not relevant persons. Any investment or investment activity to which this document relates is available only to relevant persons and will be engaged in only with relevant persons.

To our readers in the member states of the EEA: This publication is being distributed by BSG France SA, which is authorised and regulated by the Autorité de Contrôle Prudentiel et de Résolution (ACPR) and Autorité des Marchés Financiers (AMF).

To our readers in Hong Kong: This publication is being distributed in Hong Kong by Sanford C. Bernstein (Hong Kong) Limited,盛博香港有限公司, which is licensed and regulated by the Hong Kong Securities and Futures Commission (Central Entity No. AXC846) to carry out Type 4 (Advising on Securities) regulated activities and subject to the licensing conditions mentioned in the SFC Public Register (https://www.sfc.hk/publicregWeb/corp/AXC846/details)). This publication is solely for professional investors, as defined in the Securities and Futures Ordinance (Cap. 571). The purpose of this report is solely to provide an analysis of the issuers referred to in this report and is not intended for any purpose contrary to the laws of Hong Kong.

To our readers in Singapore: This publication is being distributed in Singapore by Sanford C. Bernstein (Singapore) Private Limited, only to accredited investors or institutional investors, as defined in the Securities and Futures Act 2001 of Singapore ("SFA"). Recipients in Singapore should contact Sanford C. Bernstein (Singapore) Private Limited in respect of matters arising from, or in connection with, this publication. Sanford C. Bernstein (Singapore) Private Limited is regulated by the Monetary Authority of Singapore and licensed under the SFA as a capital markets services licence holder for dealing in capital markets products that are securities and collective investment schemes and an exempt financial adviser for advising on, issuing and promulgating analyses and reports on securities. Sanford C. Bernstein (Singapore) Private Limited is registered in Singapore with Company Registration No. 20213710W and located at One Raffles Quay, #27-11 South Tower, Singapore 048583, +65-6230-4612.

To our readers in the People's Republic of China: The securities referred to in this document are not being offered or sold and may not be offered or sold, directly or indirectly, in the People's Republic of China (for such purposes, not including the Hong Kong and Macau Special Administrative Regions or Taiwan, the "PRC") in contravention of any applicable laws of the PRC.

This document does not constitute an offer to sell or the solicitation of an offer to buy any securities in the PRC to any person to whom it is unlawful to make the offer or solicitation in the PRC.

We do not represent that this document may be lawfully distributed, or that any securities may be lawfully offered, in compliance with any applicable registration or other requirements in the PRC, or pursuant to an exemption available thereunder, or assume any responsibility for facilitating any such distribution or offering. In particular, no action has been taken by us which would permit a public offering of any securities or distribution of this document in the PRC. Accordingly, the securities are not being offered or sold within the PRC by means of this document or any other document. Neither this document nor any advertisement or other offering material may be distributed or published in the PRC, except under circumstances that will result in compliance with any applicable laws and regulations.

To our readers in Japan: This publication is being distributed in Japan by Sanford C. Bernstein Japan KK (サングフOrd・C・バーニスタイN株式会社), which is registered in Japan as a Financial Instruments Business Operator with the Kanto Local Finance Bureau (registration number: The Director-General of Kanto Local Finance Bureau (FIBO) No.3387) and regulated by the Financial Services Agency. It is also a member of Japan Investment Advisers Association. This publication is solely for qualified institutional investors in Japan only, as defined in Article 2, paragraph (3), items (i) of the Financial Instruments and Exchange Act.

For the institutional client readers in Japan who have been granted access to the Bernstein website by Daiwa Securities Group Inc. ("Daiwa"), your access to this document should not be construed as meaning that Bernstein is providing you with investment advice for any purposes. Whilst Bernstein has prepared this document, your relationship is, and will remain with, Daiwa, and Bernstein has neither any contractual relationship with you nor any obligations towards you.

To our readers in Australia: Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司 is responsible for distributing research in Australia. It is regulated by the Securities and Exchange Commission under U.S. laws, by the Financial Conduct Authority under U.K. laws, which differs from Australian laws. Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司 is exempt from the requirement to hold an Australian financial services license under the Corporations Act 2001 in respect of the provision of the following financial services to wholesale clients:

- providing financial product advice;  
- dealing in a financial product;  
- making a market for a financial product; and  
- providing a custodial or depository service.

To our readers in India: This publication is being distributed in India by Sanford C. Bernstein (India) Private Limited (SCB India) which is licensed and regulated by Securities and Exchange Board of India ("SEBI") as a research analyst entity under the SEBI (Research Analyst) Regulations, 2014, having registration no. INH000006378 and as a stock broker having registration no. INZ000213537. SCB India is currently engaged in the business of providing research and stock broking services. Please refer to www.bernsteinresearch.in for more information.

SCB India is a Private limited company incorporated under the Companies Act, 2013, on April 12, 2017 bearing corporate identification number U65999MH2017FTC293762, and registered office at Level 3A, 4th Floor, First International Financial Centre, Plot Nos C-54 and C-55, G Block, Near CBI Office, Bandra Kurla Complex, Bandra (East), Mumbai 400098, Maharashtra, India (Phone No: +91-22-68421401).  
For details of Associates (i.e., affiliates/group companies) of SCB India, kindly email MUM-BERNSTEIN-InCompliance@berneinsq.com.  
SCB India does not have any disciplinary history as on the date of this report.  
Except as noted above, SCB India and/or its Associates (i.e., affiliates/ group companies), the Research Analysts authoring this report, and their relatives

- do not have any financial interest in the subject company  
- do not have actual/beneficial ownership of one percent or more in securities of the subject company;  
- is not engaged in any investment banking activities for Indian companies, as such;  
have not managed or co-managed a public offering in the past twelve months for any Indian companies;  
have not received any compensation for investment banking services or merchant banking services from the subject company in the past 12 months;  
have not received compensation for brokerage services from the subject company in the past twelve months;  
have not received any compensation or other benefits from the subject company or third party related to the specific recommendations or views in this report; and  
- do not currently, but may in the future, act as a market maker in the financial instruments of the companies covered in the report.  
- do not have any conflict of interest in the subject company as of the date of this report.

Except as noted above, the subject company has not been a client of SCB India during twelve months preceding the date of distribution of this research report. Neither SCB India nor its Associates (i.e., affiliates/group companies) have received

compensation for products or services other than investment banking, merchant banking or brokerage services from the subject company in the past twelve months.

- The principal research analyst(s) who prepared this report, members of the analysts' team, and members of their households are not an officer, director, employee or advisory board member of the companies covered in the report.  
- Our Compliance officer / Grievance officer is Ms. Rupal Talati, who can be reached at +91-22-68421451, or MUMBERNSTEIN-InCompliance@bernsteinsq.com / Scbin-investorgrievance@bernsteinsq.com  
The Research investor charter and Terms & Conditions of SCB India are available on its website and may be accessed at Sanford C. Bernstein (India) Private Limited (https://bernsteinresearch.in/) for your reference.  
Disclaimer: Registration granted by SEBI, and certification from NISM, is in no way a guarantee of performance of the intermediary or provide any assurance of returns to investors. Investments in securities market are subject to market risks. Read all the related documents carefully before investing.

To our readers in Switzerland: This document is provided in Switzerland by or through Bernstein Autonomous LLP, and is provided only to qualified investors as defined in article 10 of the Swiss Collective Investment Scheme Act ("CISA") and related provisions of the Collective Investment Scheme Ordinance and in strict compliance with applicable Swiss law and regulations. The products mentioned in this document may not be suitable for all types of investors. This document is based on the Directives on the Independence of Financial Research issued by the Swiss Bankers Association (SBA) in January 2008.

To our readers in the Middle East: Bernstein Autonomous LLP, DIFC branch has its principal office at Gate Village 06, DIFC, Dubai, UAE. Bernstein Autonomous LLP, DIFC branch is regulated by the Dubai Financial Services Authority (DFSA) with the registration number F008549 and is provisioned for Arranging Deals in Investments and Advising on Financial Products. All communications and services are directed at Professional Clients and Market Counterparties only (as defined in the DFSA rulebook). Persons other than Professional Clients and Market Counterparties, such as Retail Clients, are not the intended recipients of our communications or services.

# LEGAL

All research publications are disseminated to our clients through posting on the firm's password protected websites, bernsteinresearch.com and autonomous.com. Certain, but not all, research publications are also made available to clients through third-party vendors or redistributed to clients through alternate electronic means as a convenience.

This publication has been published and distributed in accordance with the Firm's policy for management of conflicts of interest in investment research, a copy of which is available from Bernstein Institutional Services LLC, Director of Compliance, 245 Park Avenue, New York, NY 10167. Additional disclosures and information regarding Bernstein's business are available on our website www.bernsteinresearch.com.

The securities described herein may not be eligible for sale in all jurisdictions or to certain categories of investors where that permission profile is not consistent with the licenses held by the entities noted herein. This document is for distribution only as may be permitted by law. This publication is not directed to, or intended for distribution to or use by, any person or entity who is a citizen or resident of, or located in any locality, state, country or other jurisdiction where such distribution, publication, availability or use would be contrary to law or regulation or which would subject any of the entities referenced herein or any of their subsidiaries or affiliates to any registration or licensing requirement within such jurisdiction. This publication is based upon public sources we believe to be reliable, but no representation is made by us that the publication is accurate or complete. We do not undertake to advise you of any change in the reported information or in the opinions herein. This publication was prepared and issued by entity referred to herein for distribution to eligible counterparties or professional clients. This publication is not an offer to buy or sell any security, and it does not constitute investment, legal or tax advice. The investments referred to herein may not be suitable for you. Investors must make their own investment decisions in consultation with their professional advisors in light of their specific circumstances. The value of investments may fluctuate, and investments that are denominated in foreign currencies may fluctuate in value as a result of exposure to exchange rate movements. Information about past performance of an investment is not necessarily a guide to, indicator of, or assurance of, future performance.

This report is directed to and intended only for our clients who are "eligible counterparties", "professional clients", "institutional investors" and/or "professional investors" as defined by the aforementioned regulators, and must not be redistributed to retail clients as defined by the aforementioned regulators. Retail clients who receive this report should note that the services of the entities noted herein are not available to them and should not rely on the material herein to make an investment decision. The result of such act will not hold the entities noted herein liable for any loss thus incurred as the entities noted herein are not registered/ authorised/ licensed to deal with retail clients and will not enter into any contractual agreement/arrangement with retail clients. This report is provided subject to the terms and conditions of any agreement that the clients may have entered into with the entities

noted herein. All research reports are disseminated on a simultaneous basis to eligible clients through electronic publication to our client portal.

The information in this report was prepared by Bernstein solely for the internal business use of our clients. Clients may store, display, analyze, reformat and print the information in this report for this limited use only. Clients may not copy, alter, create derivative works, resell, reverse engineer, commercially exploit, share or distribute any part of the information contained herein for any purpose without Bernstein's express written consent. These restrictions include extracting data or using the content to develop indices or other products. Further, you may not use this report, or any portion of this report, to train or finetune any third-party machine learning or artificial intelligence system, or as a prompt or input into any such system. You also may not, without Bernstein's express written consent, do any of the foregoing in connection with your own internal machine learning or artificial intelligence system.

Bernstein may use artificial intelligence tools in the preparation of its materials. Any such materials are reviewed by Bernstein's research analysts prior to publication.

This report has been prepared for information purposes only and is based on current public information that we consider reliable, but the entities noted herein do not warrant or represent (express or implied) as to the sources of information or data contained herein are accurate, complete, not misleading or as to its fitness for the purpose intended even though the entities noted herein rely on reputable or trustworthy data providers, it should not be relied upon as such. Opinions expressed are the author(s)' current opinions as of the date appearing on the material only and we do not undertake to advise you of any change in the reported information or in the opinions herein.

This publication was prepared and issued by the entity referred to herein for distribution to eligible counterparties or professional clients. The information in this report is intended for general circulation and does not constitute an offer to buy or sell any security, investment, legal or tax advice nor a personal recommendation, as defined by any of the aforementioned regulators. It does not take into account the particular investment objectives, financial situations, or needs of individual investors. The report has not been reviewed by any of the aforementioned regulators and does not represent any official recommendation from the aforementioned regulators. The investments referred to herein may not be suitable for you. Investors must make their own investment decisions in consultation with advice sought from a financial adviser regarding the suitability of the investment product, taking into account the specific investment objectives, financial situation or particular needs of any recipient of the recommendation, before the recipient makes a commitment to purchase the investment product.

The analysis contained herein is based on numerous assumptions. Different assumptions could result in materially different results. The information in this report does not constitute, or form part of, any offer to sell or issue, or any offer to purchase or subscribe for shares, or to induce engage in any other investment activity. The value of any securities or financial instruments mentioned in this report may fluctuate subject to market conditions. Information about past performance of an investment is not necessarily a guide to, indicative of, or assurance of future performance. Estimates of future performance mentioned by the research analyst in this report are based on assumptions that may not be realized due to unforeseen factors like market volatility/fluctuation. In relation to securities or financial instruments denominated in a foreign currency other than the clients' home currency, movements in exchange rates will have an effect on the value, either favorable or unfavorable. Before acting on any recommendations in this report, recipients should consider the appropriateness of investing in the subject securities or financial instruments mentioned in this report and, if necessary, seek for independent professional advice.

The securities described herein may not be eligible for sale in all jurisdictions or to certain categories of investors where that permission profile is not consistent with the licenses held by the entities noted herein. This document is for distribution only as may be permitted by law. It is not directed to, or intended for distribution to or use by, any person or entity who is a citizen or resident of or located in any locality, state, country or other jurisdiction where such distribution, publication, availability or use would be contrary to law or regulation or would subject the entities noted herein to any regulation or licensing requirement within such jurisdiction.

Source: Bloomberg Index Services Limited. BLOOMBERG® is a trademark and service mark of Bloomberg Finance L.P. and its affiliates (collectively "Bloomberg"). Bloomberg or Bloomberg's licensors own all proprietary rights in the Bloomberg Indices. Neither Bloomberg nor Bloomberg's licensors approves or endorses this material, or guarantees the accuracy or completeness of any information herein, or makes any warranty, express or implied, as to the results to be obtained therefrom and, to the maximum extent allowed by law, neither shall have any liability or responsibility for injury or damages arising in connection therewith.

No part of this material may be reproduced, distributed or transmitted or otherwise made available without prior consent of the entities noted herein. Copyright Bernstein Institutional Services LLC Bernstein Autonomous LLP, BSG France S.A., Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司，Sanford C. Bernstein (Canada) Limited, Sanford C. Bernstein (India) Private Limited (SEBI registration no. INH000006378), Sanford C. Bernstein (Singapore) Private Limited and Sanford C. Bernstein Japan KK（サングフアド・C・バーニスロー株式会社). All rights reserved. The trademarks and service marks contained herein are the property of their respective owners. Any unauthorized use or disclosure is strictly prohibited. The entities noted herein may pursue legal action if the unauthorized use results in any defamation and/or reputational risk to the entities noted herein and

research published under the Bernstein and Autonomous brands.