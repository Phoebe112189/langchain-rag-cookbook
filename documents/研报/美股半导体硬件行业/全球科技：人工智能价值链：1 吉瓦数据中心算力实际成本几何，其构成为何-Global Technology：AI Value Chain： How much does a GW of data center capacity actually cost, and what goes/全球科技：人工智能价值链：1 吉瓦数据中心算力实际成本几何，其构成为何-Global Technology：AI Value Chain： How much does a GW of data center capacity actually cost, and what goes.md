# Global Technology

# AI Value Chain: How much does a GW of data center capacity actually cost, and what goes into it?

![](images/9e9a7092afa0098fbbf248c61c8b76a9b402777133446044b376fc26a66edcc9.jpg)

Stacy A. Rasgon, Ph.D.

+1 2135595917

stacy.rasgon@bernsteinsg.com

![](images/b87defda67014d8084609694a4c90d3fb4b50f00601b3433322de06583acf754.jpg)

Daniel Zhu

+19173448309

daniel.zhu@bernsteinsg.com

![](images/7fea041f7ee8fefaeed1a4b1af32bcd6dfed40ffba1c349099dc3fd6a4409af0.jpg)

Alex Wang, CFA

+852 2123 2613

alex.wang@bernsteinsg.com

![](images/60629571bbe5cbcc4022d97a0569e1c5dfbb867224977097783e872a8eb030e3.jpg)

Mark Li

+852 2123 2645

mark.li@bernsteinsg.com

![](images/53a9a1bf9b5ef993d10c58b572a85aad13bd9fe0e0dd3555941be68e510e5fcc.jpg)

David Dai, CFA

+852 2918 5704

david.dai@bernsteinsg.com

![](images/401b6333fbfdcfe1d88a5dc912f24cab3449242bc0786802d255be2fed7cac4a.jpg)

Chad Dillard

+19173448469

chad.dillard@bernsteinsg.com

![](images/13db130523aa4ec798777575caa0fe781817b655b330e979b7c4d6f651c6e835.jpg)

Mark C. Newman

+1 2128457822

mark.newman@bernsteinsg.com

![](images/0fc82b548092e93714a354f1d709021e2b9259e694b7afef66d8db2a5cb9ef25.jpg)

Arpad von Nemes

+19173448461

arpad.vonnemes@bernsteinsg.com

![](images/3848415d7fc7c7557ba36d89998ea0f3b0ac4071d9d8cc6256fbf6f1c8a488b5.jpg)

Alrick Shaw

+19173448454

alrick.shaw@bernsteinsg.com

![](images/8af59b638e83c723d65db99a3e812c56d75c8254ee32faa972ad1fef16b5d857.jpg)

Shirley Yang, CFA

+852 2123 2660

shirley.yang@bernsteinsg.com

![](images/d4d6a0b29be2b0e71231d0707d2bb4c4cfa4ddd059df1184479bcef6fbc53438.jpg)

Ethan Xu

+852 2123 2634

ethan.xu@bernsteinsg.com

![](images/a2524e975796a67c01b7bc4835f3d1127beed13fae3ad80d8aa7089305aba76c.jpg)

Edward Hou, CFA

+852 2123 2623

edward.hou@bernsteinsg.com

![](images/4d569a923b1c5151c38d101b1a251d36af0d7128ad7ea83a36d31f04480e9474.jpg)

Yipin Cai, CFA

+852 2123 2669

yipin.cai@bernsteinsg.com

Based on a series of conversations with industry experts as well as third-party data on physical infrastructure, we construct an estimate of rack-level economics for an GB200/ NVL 72 AI data center. This note includes our analysis and key takeaways.

We estimate that a typical GB200 / NVL72 rack costs  $\sim$ 3.4M per rack. Coupled with  $\sim$ 2.5M in physical infrastructure costs per rack, this points to all-in AI data center capex of  $5.9M per rack or$ 35B per GW. This estimate is notably lower than the $50-60B number given by Nvidia on its Q2 2026 earnings call - we believe Nvidia is looking ahead to future product cycles.

Data center capex is notably dominated by the GPU, which we estimate at  $39\%$  of total costs, and by Nvidia gross profit dollars (29% of total costs). Given Nvidia's  $\sim 70\%$  gross margins, this implies that Nvidia gross profit dollars account for  $\sim 30\%$  of total AI data center spending. Even with lower ASIC margins, AI ASICs would remain the largest cost item by a significant margin: assuming COGS is the same for GPUs vs. ASIC but ASIC margins are  $50\%$  instead of  $70\%$ , this would take down the price of accelerated compute from  $\sim$ 2.3M to  $\sim$ 1.2M, a  $\sim 19\%$  saving on total capex but still  $\sim 28\%$  of ASIC data center capex.

Networking was the other big ticket item at  $\sim 13\%$  of spend, although networking spend was also more dispersed across different types of equipment. Storage was relatively small at  $\sim 1.4\%$  of spend.

How much foundry, HBM & WFE suppliers capture varies significantly between GPU & ASIC. With GB200, foundry gets 2.5-3% of data center capex (US$1.1B/GW) & ~1% more if CPU (US$0.3B/GW) too. HBM gets 3-3.5% (US$1.1B/GW). WFE gets 3-4% (US $1.2B/GW). With ASIC, they get much more, as the same data center capex can buy more chips.

The spending on mechanical & electrical equipment was less concentrated, but major items include diesel & gas generators and turbines (~6% of spend), uninterruptible power supplies (~4%) and transformers (~5%). Thermal management was a relatively small part of spend (~4%) and remained split between air cooling and liquid cooling, although we expect spend to continue to shift towards liquid cooling. We model in-rack power components content will increase to 7-8x in Rubin Ultra in 2027 with 800V HVDC design.

Given the shorter depreciation lifespan of IT Hardware such as servers and networking compared to mechanical & electrical equipment or land & buildings, and given that operating costs are relatively low, the true economic costs are likely even more heavily weighted towards servers and networking compared to what cash capex would imply. Even at an elevated cost of $0.15/kWH, it costs ~$1.3B in electricity to run a GW of data center capacity for a year. Personnel costs are also negligible, with 20 GW data centers reportedly operating with 8-10 people costing $30-80k per year each.

BERNSTEIN TICKER TABLE  

<table><tr><td rowspan="2">Ticker</td><td colspan="5">24 Oct 2025</td><td colspan="2">TTM Rel.</td><td colspan="4">Reported EPS</td><td colspan="3">Adjusted P/E (x)</td></tr><tr><td>Rating</td><td>Cur</td><td>Closing Price</td><td>Price Target</td><td>Perf.</td><td>Cur</td><td>2024A</td><td>2025E</td><td>2026E</td><td>2024A</td><td>2025E</td><td>2026E</td><td></td><td></td></tr><tr><td>NVDA</td><td>O</td><td>USD</td><td>186.26</td><td>225.00</td><td>15.8%</td><td>USD</td><td>2.99</td><td>4.44</td><td>5.84</td><td>62.2</td><td>42.0</td><td>31.9</td><td></td><td></td></tr><tr><td>AVGO</td><td>O</td><td>USD</td><td>354.13</td><td>400.00</td><td>89.8%</td><td>USD</td><td>4.86</td><td>6.73</td><td>9.38</td><td>72.9</td><td>52.6</td><td>37.7</td><td></td><td></td></tr><tr><td>AMD</td><td>M</td><td>USD</td><td>252.92</td><td>200.00</td><td>(7.9)%</td><td>USD</td><td>3.31</td><td>3.92</td><td>5.27</td><td>76.4</td><td>64.5</td><td>48.0</td><td></td><td></td></tr><tr><td>INTC</td><td>M</td><td>USD</td><td>38.28</td><td>35.00</td><td>54.5%</td><td>USD</td><td>(0.13)</td><td>0.34</td><td>0.41</td><td>(289.5)</td><td>111.9</td><td>93.1</td><td></td><td></td></tr><tr><td>QCOM</td><td>O</td><td>USD</td><td>168.94</td><td>185.00</td><td>(16.4)%</td><td>USD</td><td>10.21</td><td>11.88</td><td>11.55</td><td>16.5</td><td>14.2</td><td>14.6</td><td></td><td></td></tr><tr><td>TXN</td><td>M</td><td>USD</td><td>169.13</td><td>160.00</td><td>(35.0)%</td><td>USD</td><td>5.20</td><td>5.44</td><td>5.72</td><td>32.5</td><td>31.1</td><td>29.6</td><td></td><td></td></tr><tr><td>ADI</td><td>M</td><td>USD</td><td>238.01</td><td>240.00</td><td>(13.3)%</td><td>USD</td><td>6.38</td><td>7.75</td><td>8.92</td><td>37.3</td><td>30.7</td><td>26.7</td><td></td><td></td></tr><tr><td>NXPI</td><td>M</td><td>USD</td><td>219.16</td><td>220.00</td><td>(25.2)%</td><td>USD</td><td>13.08</td><td>11.77</td><td>13.00</td><td>16.7</td><td>18.6</td><td>16.9</td><td></td><td></td></tr><tr><td>LRCX</td><td>O</td><td>USD</td><td>151.68</td><td>170.00</td><td>81.2%</td><td>USD</td><td>4.14</td><td>4.88</td><td>5.67</td><td>36.7</td><td>31.3</td><td>26.8</td><td></td><td></td></tr><tr><td>AMAT</td><td>O</td><td>USD</td><td>228.75</td><td>195.00</td><td>7.6%</td><td>USD</td><td>8.85</td><td>9.38</td><td>9.50</td><td>26.4</td><td>24.4</td><td>24.1</td><td></td><td></td></tr><tr><td>DELL</td><td>O</td><td>USD</td><td>158.64</td><td>180.00</td><td>14.7%</td><td>USD</td><td>8.10</td><td>9.55</td><td>11.11</td><td>19.6</td><td>16.6</td><td>14.3</td><td></td><td></td></tr><tr><td>2360.TT (Chroma ATE)</td><td>O</td><td>TWD</td><td>692.00</td><td>570.00</td><td>44.6%</td><td>TWD</td><td>12.41</td><td>19.40</td><td>21.77</td><td>55.8</td><td>35.7</td><td>31.8</td><td></td><td></td></tr><tr><td>2308.TT (Delta)</td><td>O</td><td>TWD</td><td>1,010.00</td><td>1,130.00</td><td>130.2%</td><td>TWD</td><td>13.53</td><td>23.25</td><td>28.73</td><td>74.7</td><td>43.4</td><td>35.2</td><td></td><td></td></tr><tr><td>2382.TT (Quanta)</td><td>U</td><td>TWD</td><td>293.50</td><td>240.00</td><td>(26.3)%</td><td>TWD</td><td>15.40</td><td>17.56</td><td>19.50</td><td>19.1</td><td>16.7</td><td>15.0</td><td></td><td></td></tr><tr><td>3037.TT (Unimicron)</td><td>O</td><td>TWD</td><td>156.00</td><td>170.00</td><td>(27.0)%</td><td>TWD</td><td>3.32</td><td>3.68</td><td>9.59</td><td>46.9</td><td>42.4</td><td>16.3</td><td></td><td></td></tr><tr><td>2330.TT (TSMC)</td><td>O</td><td>TWD</td><td>1,450.00</td><td>1,444.00</td><td>15.2%</td><td>TWD</td><td>45.25</td><td>60.94</td><td>70.54</td><td>8.8</td><td>7.3</td><td>6.0</td><td></td><td></td></tr><tr><td>TSM</td><td>O</td><td>USD</td><td>294.96</td><td>290.00</td><td>32.1%</td><td>USD</td><td>7.04</td><td>9.92</td><td>11.48</td><td>11.7</td><td>9.2</td><td>7.5</td><td></td><td></td></tr><tr><td>2454.TT (MediaTek)</td><td>O</td><td>TWD</td><td>1,295.00</td><td>1,600.00</td><td>(22.5)%</td><td>TWD</td><td>66.94</td><td>66.92</td><td>75.86</td><td>19.3</td><td>19.4</td><td>17.1</td><td></td><td></td></tr><tr><td>005930.KS (SEC)</td><td>O</td><td>KRW</td><td>98,900</td><td>95,000</td><td>55.9%</td><td>KRW</td><td>4,948.97</td><td>4,686.49</td><td>8,080.39</td><td>20.0</td><td>21.1</td><td>12.2</td><td></td><td></td></tr><tr><td>005935.KS (SEC-Pref)</td><td>O</td><td>KRW</td><td>77,900</td><td>80,750</td><td>42.5%</td><td>KRW</td><td>4,948.97</td><td>4,686.49</td><td>8,080.39</td><td>15.7</td><td>16.6</td><td>9.6</td><td></td><td></td></tr><tr><td>SMSN.LI</td><td>O</td><td>USD</td><td>1,726.00</td><td>1,734.00</td><td>46.3%</td><td>USD</td><td>90.66</td><td>83.78</td><td>147.45</td><td>19.0</td><td>20.6</td><td>11.7</td><td></td><td></td></tr><tr><td>000660.KS (SK hynix)</td><td>O</td><td>KRW</td><td>513,000</td><td>400,000</td><td>134.2%</td><td>KRW</td><td>28,300</td><td>50,488</td><td>64,734</td><td>18.1</td><td>10.2</td><td>7.9</td><td></td><td></td></tr><tr><td>MU</td><td>O</td><td>USD</td><td>219.02</td><td>170.00</td><td>88.1%</td><td>USD</td><td>1.26</td><td>8.14</td><td>14.64</td><td>173.4</td><td>26.9</td><td>15.0</td><td></td><td></td></tr><tr><td>ETN</td><td>O</td><td>USD</td><td>376.29</td><td>414.00</td><td>(7.9)%</td><td>USD</td><td>10.80</td><td>12.07</td><td>14.07</td><td>34.8</td><td>31.2</td><td>26.7</td><td></td><td></td></tr><tr><td>HUBB</td><td>O</td><td>USD</td><td>434.39</td><td>511.00</td><td>(20.4)%</td><td>USD</td><td>16.56</td><td>18.13</td><td>20.44</td><td>26.2</td><td>24.0</td><td>21.2</td><td></td><td></td></tr><tr><td>PWR</td><td>M</td><td>USD</td><td>440.93</td><td>410.00</td><td>25.4%</td><td>USD</td><td>8.97</td><td>10.70</td><td>13.58</td><td>49.1</td><td>41.2</td><td>32.5</td><td></td><td></td></tr><tr><td>LGN</td><td>O</td><td>USD</td><td>36.12</td><td>38.00</td><td>NA</td><td>USD</td><td>229.63</td><td>252.28</td><td>278.67</td><td>16.5</td><td>15.1</td><td>13.6</td><td></td><td></td></tr><tr><td>ASML</td><td>M</td><td>USD</td><td>1,033.10</td><td>935.00</td><td>28.4%</td><td>USD</td><td>20.83</td><td>27.00</td><td>28.18</td><td>42.7</td><td>32.9</td><td>31.5</td><td></td><td></td></tr><tr><td>8035.JP (Tokyo Electron)</td><td>O</td><td>JPY</td><td>30,270</td><td>31,100</td><td>6.2%</td><td>JPY</td><td>1,179.08</td><td>1,057.50</td><td>1,262.81</td><td>25.7</td><td>28.6</td><td>24.0</td><td></td><td></td></tr><tr><td>6525.JP (Kokusai)</td><td>O</td><td>JPY</td><td>4,877.00</td><td>5,580.00</td><td>53.7%</td><td>JPY</td><td>153.87</td><td>154.97</td><td>193.39</td><td>31.7</td><td>31.5</td><td>25.2</td><td></td><td></td></tr><tr><td>6146.JP (DISCO)</td><td>O</td><td>JPY</td><td>53,450</td><td>58,500</td><td>17.6%</td><td>JPY</td><td>1,119.74</td><td>1,153.84</td><td>1,389.59</td><td>47.7</td><td>46.3</td><td>38.5</td><td></td><td></td></tr><tr><td>6857.JP (Advantest)</td><td>M</td><td>JPY</td><td>17,080</td><td>9,430.00</td><td>94.2%</td><td>JPY</td><td>218.94</td><td>348.54</td><td>344.78</td><td>78.0</td><td>49.0</td><td>49.5</td><td></td><td></td></tr><tr><td>BESI.NA</td><td>O</td><td>EUR</td><td>147.05</td><td>169.00</td><td>19.6%</td><td>EUR</td><td>2.30</td><td>1.52</td><td>2.76</td><td>63.9</td><td>96.5</td><td>53.2</td><td></td><td></td></tr><tr><td>6920.JP (Lasertec)</td><td>U</td><td>JPY</td><td>21,680</td><td>10,900</td><td>(22.1)%</td><td>JPY</td><td>654.49</td><td>937.82</td><td>754.02</td><td>33.1</td><td>23.1</td><td>28.8</td><td></td><td></td></tr><tr><td>7735.JP (Screen)</td><td>M</td><td>JPY</td><td>13,375</td><td>12,000</td><td>16.1%</td><td>JPY</td><td>1,024.91</td><td>901.02</td><td>983.51</td><td>13.0</td><td>14.8</td><td>13.6</td><td></td><td></td></tr><tr><td>HPE</td><td>M</td><td>USD</td><td>23.50</td><td>24.00</td><td>(4.2)%</td><td>USD</td><td>1.98</td><td>1.88</td><td>2.69</td><td>11.9</td><td>12.5</td><td>8.7</td><td></td><td></td></tr><tr><td>SMCI</td><td>M</td><td>USD</td><td>48.29</td><td>46.00</td><td>(12.4)%</td><td>USD</td><td>2.04</td><td>2.10</td><td>2.85</td><td>23.7</td><td>23.0</td><td>17.0</td><td></td><td></td></tr><tr><td>STX</td><td>O</td><td>USD</td><td>234.12</td><td>275.00</td><td>108.3%</td><td>USD</td><td>8.10</td><td>11.36</td><td>14.47</td><td>28.9</td><td>20.6</td><td>13.2</td><td></td><td></td></tr><tr><td>WDC</td><td>M</td><td>USD</td><td>129.43</td><td>120.00</td><td>141.4%</td><td>USD</td><td>4.96</td><td>6.63</td><td>7.53</td><td>26.1</td><td>19.8</td><td>17.2</td><td></td><td></td></tr><tr><td>SNDK</td><td>O</td><td>USD</td><td>186.16</td><td>120.00</td><td>NA</td><td>USD</td><td>2.32</td><td>6.88</td><td>12.12</td><td>80.4</td><td>27.0</td><td>15.4</td><td></td><td></td></tr><tr><td>SPX</td><td></td><td></td><td>6,791.69</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>ASIAX</td><td></td><td></td><td>1,627.83</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>EM</td><td></td><td></td><td>1,525.86</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>JPL</td><td></td><td></td><td>2,119.17</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

O - Outperform, M - Market-Perform, U - Underperform, NR - Not Rated, CS - Coverage Suspended  
NVDA, AVGO, AMD, INTC, QCOM, ADI, NXPI, LRCX, AMAT, MU, ETN, HUBB, PWR, HPE, SMCI, STX, WDC, SNDK estimate is Adjusted EPS; LGN estimate is EBITDA (M); TXN, 2360.TT, 2308.TT, 2382.TT, 3037.TT, 2454.TT, 005930.KS, 005935.KS, SMSN.LI, 000660.KS, ASML, 8035.JP, 6525.JP, 6146.JP, 6857.JP, BESI.NA, 6920.JP, 7735.JP valuation is Reported P/E (x); 2330.TT, TSM valuation is P/B (x); LGN valuation is EV/EBITDA (x); NVDA, LRCX, DELL SMCI, STX, WDC, SNDK base year is 2025;  
Source: Bloomberg, Bernstein estimates and analysis.

<table><tr><td></td><td></td><td colspan="3">24 Oct 2025</td><td>TTM</td><td colspan="3">Reported EPS</td><td colspan="3">Adjusted P/E (x)</td><td></td></tr><tr><td></td><td></td><td></td><td>Closing</td><td>Price</td><td>Rel.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Ticker</td><td>Rating</td><td>Cur</td><td>Price</td><td>Target</td><td>Perf.</td><td>Cur</td><td>2024A</td><td>2025E</td><td>2026E</td><td>2024A</td><td>2025E</td><td>2026E</td></tr><tr><td>EDM</td><td colspan="11">1,533.36</td><td></td></tr></table>

O - Outperform, M - Market-Perform, U - Underperform, NR - Not Rated, CS - Coverage Suspended  
NVDA, AVGO, AMD, INTC, QCOM, ADI, NXPI, LRCX, AMAT, MU, ETN, HUBB, PWR, HPE, SMCI, STX, WDC, SNDK estimate is Adjusted EPS; LGN estimate is EBITDA (M); TXN, 2360.TT, 2308.TT, 2382.TT, 3037.TT, 2454.TT, 005930.KS, 005935.KS, SMSN.LI, 000660.KS, ASML, 8035.JP, 6525.JP, 6146.JP, 6857.JP, BESI.NA, 6920.JP, 7735.JP valuation is Reported P/E (x); 2330.TT; TSM valuation is P/B (x); LGN valuation is EV/EBITDA (x); NVDA, LRCX, DELL SMCI, STX, WDC, SNDK base year is 2025;  
Source: Bloomberg, Bernstein estimates and analysis.

# INVESTMENT IMPLICATIONS

NVDA (OF, $225): The datacenter opportunity is enormous, and still early, with material upside still possible.

AVGO (OP, $400): A strong 2025 AI trajectory seems set to accelerate into 2026, bolstered by software, cash deployment, and superb margins & FCF

AMD (MP, $200): AI expectations remain high, but a new deal with OpenAI has the prospect to drive further (possibly substantial) growth

INTC (MP, §35): Intel's problems have broken through to the forefront.

QCOM (OP, PT $185): AAPL headwinds are now here but are known, the product portfolio is stronger than ever, option value exists, and the shares are very inexpensive.

TXN (MP, $160): TXN shares feel fully valued in the current environment.

ADI (MP, $240): Pull-forward concerns exist amid strength, and shares are expensive.

NXPI (MP, §220): The pace of recovery remains open for debate given tariff uncertainty (where auto maybe more adversely affected).

AMAT (OP, $195): We maintain a positive view on secular WFE growth and see a number of drivers for AMAT including SAM growth, an increasing services narrative, and capital return.

LRCX (OP, $170): The company is benefiting from key inflections (GAA, packaging, HBM, NAND upgrades) and CY26 commentary seems supportive

DELL (Outperform,  $\$ 180.00$ ): The company continues to have large upside opportunities in AI servers and in storage, and is very inexpensive relative to its growth profile

SNDK (Outperform, $120.00): After its spin-out from WDC SNDK remains significantly undervalued and underappreciated as a leader in NAND, one of the core building blocks of the Intelligence Revolution.

STX (Outperform, $275.00): Cyclical and structural tailwinds are aligning for STX, amid cyclical strength in HDDs and with STX's technology leadership in HAMR beginning to pay dividends.

WDC (Market Perform, $120.00): While WDC is inexpensive both in absolute terms and relative to STX, and will benefit from cyclical strength in HDDs, it will face both market share and margin pressure as it attempts to catch up in HAMR.

SMCI (Market-Perform, $46.00): While Super Micro has been one of the stand-out growth stories in the story, its growth is decelerating sharply, guidance looks aggressive, and the business is more expensive than it looks given cash conversion challenges.

HPE (Market-Perform, $24.00): HPE's transformational Juniper acquisition closed on July 2nd following a settlement with the DOJ, but we still struggle to underwrite the deal logic.

Samsung Electronics: We rate Samsung Electronics Outperform with price target of KRW95,000.

SK hynix : We rate SK hynix Outperform with price target of KRW400,000.

Micron: We rate Micron Outperform with price target of US$170.00.

TSMC: We rate TSMC Outperform with price target of NT$1,444.00.

MediaTek: We rate MediaTek Outperform with price target of NT$1,600.00.

We rate Tokyo Electron (PT=¥31,100), Kokusai (PT=¥5,580.00), DISCO (PT=¥58,500), Besi (PT= EUR169.00)

Outperform; ASML (PT= EUR935.00), Advantest (PT=¥9,430.00), Screen (PT=¥12,000) Market-Perform, and Lasertec (PT=¥10,900) Underperform.

# DETAILS

Based on a series of conversations with industry experts, supply chain checks, and third party data on out-of-rack costs of land and physical infrastructure, we construct an estimate breaking down rack-level economics for an GB200/NVL72 AI data center. This note includes our analysis and key takeaways.

We estimate that a typical GB200 / NVL72 rack costs  $\sim$ 3.4M per rack. Coupled with  $\sim$ 2.5M in physical infrastructure costs per rack, this points to all-in Al data center capex of  $5.9M per rack or$ 35B per GW.

• $3.4M per rack for GB200 / NVL 72. Based on commentary from industry experts, we estimate the cost of a GB200 / NVL72 rack at $2.9-$3.5M, and arrive at ~$3.4M for a "typical" rack (Exhibit 1).  
-  $35B per GW in total capex. We estimate 132 kW in rack power consumption and 169 kW in total power consumption per rack (i.e. the rack is 78% of data center power). This points to 5.9k racks per GW, in turn implying$ 20B in rack cost per GW. Industry contacts further pointed us to ~$15B in out-of-rack physical infrastructure costs (translating to $2.5M per rack), for an all-in data center capex of $5.9M per rack or $35B per GW (Exhibit 2).  
- What about Nvidia's comments? Is that just "Jensen optimism"? While the per GW opportunity for semis in general and Nvidia specifically is clearly huge, this estimate is notably lower than the  $50 - 60\mathrm{B / GW}$  number given by Nvidia on its Q2 2026 earnings call, and more consistent with comments from Broadcom and AMD of  $\sim$ 15-20B in addressable opportunity per GW. Our industry contacts were explicit in calling out that they believed Nvidia's number was too high, but we suspect Nvidia is looking ahead to future GPU cycles when per rack and per GW costs will be higher.

Data center capex is notably dominated by the GPU, which we estimate at  $39\%$  of total costs, and by Nvidia gross profit dollars (29% of total costs).

- Nvidia gross profit dollars are the single largest line item in the AI data center BOM. Given Nvidia's  $\sim 70\%$  gross margins, this implies that Nvidia gross profit dollars account for  $\sim 29\%$  of total AI data center spending (Exhibit 3), almost as much as the entirety of the mechanical and electrical equipment ( $\sim 33\%$ ). Despite capturing a relatively small share of GPU economics, the sheer size of GPU spend means that HBM, GPU silicon and other GPU costs remain relatively sizable line items in the overall BOM.  
- Even at lower ASIC margins, AI ASICs remain the largest cost item. Assuming COGS is the same for GPUs vs. ASIC but ASIC margins are  $50\%$  instead of  $70\%$ , this would take down the price of accelerated compute from  $\sim$ 2.3M to  $\sim$ 1.2M, an  $\sim 19\%$  saving on total capex and still  $\sim 24\%$  of ASIC data center capex.  
- Are CPUs still relevant? More or less... While at face value CPUs actually remain a fairly significant cost item (at  $3\%$  of total capex, its largely in line with components like switches which are more often argued to be AI winners). That said, given that CPUs are a small share of spend relative to GPUs and CPUs and GPUs are often bundled as superchips, CPUs are often seen as an add-on in the broader bundle.

Networking was the other big ticket item at  $\sim 13\%$  of spend, although networking spend was also more dispersed across different types of equipment. Switches are the largest piece of networking equipment ( $\sim 3\%$  total spend), but other scale-up networking such as copper cabling ( $\sim 2\%$ ) and backplane connectors like those supplied by Amphenol ( $\sim 2\%$ ) as well as the scale-out networking infrastructure (e.g. network accelerators) were also significant.

- Switches were  $\sim 3\%$  of spending, with relatively high margins for both networking vendors and switch silicon designers. While switches were not a massive cost item (likely  $40 - 50\%$  of scale-up networking, which in turn is  $10 - 15\%$  of rack costs), it was still fairly significant at  $\sim 3\%$  of total spend. We also note that given networking vendors like Arista earn relatively high margins  $(60\% +)$  on the switch hardware, and switch silicon designers are also earning relatively high margins on the silicon (which is the biggest component of COGS), switching is potentially more significant as a share of the profit pool than it is as a share of end-user spend.  
- DPUs (3%), copper cabling (2%), backplane connectors (2%), NICS (2%) and transceivers (1%) were all also significant portions of spend. Moreover, many of these categories have potential shifts in per-rack content, especially as co-packaged optics gains adoption.

Storage was a fairly small share of spend at  $\sim 1.4\%$ . One of our industry contacts observed that a typical rack had  $\sim 2$  PB of storage - at  $0.01/GB$  for hard disk drives, this would point even lower at  $\sim$ 20k per rack, or  $\sim 0.6\%$  of rack cost. Notably, this recontextualizes why data center operators may prioritize other factors such as power efficiency over storage price per GB.

- 2PB of storage translates to  $\sim 0.6\%$  of rack costs. One of our industry contacts observed that a typical rack had  $\sim 2$  PB of storage - at  $0.01 / GB$  for hard disk drives, this translates to  $\sim$ 20k per rack, or  $\sim 0.6\%$  of rack cost - which is actually lower than the industry experts feedback, potentially because some storage is on higher-cost NAND.  
- Have we been thinking about the QLC debate the wrong way? Does the HDD vs. NAND cost difference even matter? This also recontextualizes the widely-debated Meta white paper in which Meta argued for more widespread use of QLC NAND flash in the data center instead of HDDs. Even with a significantly higher per GB cost (we estimate TLC SSD at  $0.066$  and QLC is typically  $\sim 40\%$  cheaper, so perhaps  $\$0.04$ ), the incremental cost (perhaps  $\$60$ k per rack) is not very relevant compared to overall costs, and perhaps justifiable given that (as Meta argued), QLC SSD is more power efficient than either HDD and TLC SSD, which may be more important than the incremental cost savings in a power constrained environment.  
- What about the indirect spend? That said, we observe that while direct AI data center spending on storage is relatively small, storage may also experience indirect benefits from AI. For instance, Dell and others have argued that enterprise AI adoption will require modernization of storage footprints, which in turn could drive a stronger refresh cycle in enterprise storage.  
- Further reading. For Toni Saconaghi's view on why storage is a relatively small part of spend, see: Dell, HPE: Dimensioning the Al storage opportunity — Bonanza or wishful thinking?. For Mark Newman's primer on the HDD industry following his recent initiation on IT Hardware, see: Global Hard Disk Drives: It's HAMR time! A primer on the HDD industry and why STX is poised to reap outsized rewards

How much foundries, HBM & semicap and other upstream suppliers capture varies significantly between GPU & ASIC.

- We estimate with GB200 the foundry opportunity at  $\sim 2.5 - 3\%$  for GPU, and networking and the HBM memory opportunity at  $3 - 3.5\%$ , and WFE at  $3 - 4\%$ . For the data centers deployed with GB200 NVL72, we estimate foundries get  $2.5 - 3\%$  of the data center capex through GPU, networking chips, etc. &  $\sim 1\%$  more if CPU is also fabbed by foundries. Memory suppliers get  $3 - 3.5\%$  through HBM (regular DRAM is not included). WFE (wafer fab equipment) suppliers get  $3 - 4\%$ . This is equivalent to foundries getting US $1.1B/GW, and another US$ 0.3B/GW when CPU is also made by foundries. Memory companies will have US$1.1B/GW through HBM & WFE suppliers will enjoy US$1.2G/GW (Exhibit 4).  
- Lower price/margins and thus higher volumes implies that ASICs offer more favorable economics to foundries and other upstream suppliers. However, if a data center is deployed with servers based on ASIC, low margins demanded by ASIC vendors implies more servers & hence more chips can be bought with the same amount of data center capex. Using the example above where ASIC vendors demand  $50\%$  gross margin vs.  $70\%$  enjoyed by NVIDIA, the data center capex can be lowered by  $\sim 16\%$ , or equivalently  $19\%$  more racks/servers/chips can be purchased if the capex amount is unchanged. For the same reason, if ASIC is provided by Asian suppliers such as MediaTek or Alchip (3661 TT, not covered) who ask for gross margin below  $50\%$ , or GPU is from less demanding suppliers (AMD, & even Intel?), upstream suppliers like foundry, memory & WFE suppliers will get even more. The percentage numbers (as % of the data center capex) above hence should be scaled accordingly based on the savings from adopting these suppliers.  
- Power efficiency adds complexity. The per-GW revenue estimates above however won't change if we simplistically assume GPU & ASIC differ in margins of suppliers but are equal in power efficiency. The reality is certainly more complex, and GPU & ASIC likely may optimize power efficiency for different use cases.  
- This is a snapshot in time... but how might it evolve? We also suspect the estimate here is subject to technology evolution and may change over time, as shown in the trend from A100 to B300 in Exhibit 5 for example. Our exercise here is based on a data center with GB200 NVL72, and should be adjusted to predict the future. We hence plan to address this, together with the changes from GPU to ASIC, in future research.  
- What about Lam's comment that it had an  $8B opportunity per$ 100B in data center investment. Some may find 3-4% above of data center capex going to WFE low, as Lam just guided US $8B in WFE spending per US$ 100B data center investment. We attribute the difference to that Lam's guidance likely assumes data center deployed with a mix of chips from

NVIDIA, AMD and ASIC suppliers. Lam's guidance may also embed some future changes that our analysis based on GB200 NVL72 doesn't capture. We also observe that Lam's guidance is about right if you assume that WFE spend is  $20\%$  of GPU spend (given GPUs are  $40\%$  of total spend). While the  $20\%$  number appears about right for many of the ASIC suppliers (Exhibit 5, again), it is high for Nvidia given Nvidia's higher capital efficiency (and conversely, ASICs are typically lower than  $40\%$  of total spend)

The spending on mechanical & electrical equipment was less concentrated, but major items include diesel & gas generators and turbines ( $\sim 6\%$  of spend), uninterruptible power supplies ( $\sim 4\%$ ) and transformers ( $\sim 5\%$ ). Thermal management was a relatively small part of spend ( $\sim 4\%$ ) and remained split between air cooling and liquid cooling, although we expect spend to continue to shift towards liquid cooling (Exhibit 2, again).

- Standby diesel and natural gas generators and turbines used for redundancy were the single largest piece of mechanical & electrical equipment at  $\sim 6\%$  of spend. These products include generators produced by Caterpillar (covered by Chad Dillard), MTU (owned by Rolls Royce, which is covered by Adrien Rabier), Konler (not covered by Bernstein), and now Generac (not covered by Bernstein), who entered the market in April and started international deliveries in 2H25. While utility-scale power generation is out of scope of the analysis (since it does not sit within the data center and is instead reflected in power costs), they are increasingly in-focus for the debate - more on this later.  
- Power distribution was collectively  $\sim 10\%$  of spend across a number of verticals and vendors. Power distribution equipment makers include Eaton (covered by Chad Dillard), Schneider Electric (covered by Alasdair Leslie), Vertiv (uncovered), ABB (covered by Alasdair Leslie), nVent (uncovered), and Legrand (covered by Alasdair Leslie) to name a few. A greater repository of power distribution players can be found here: Grid investment - who to play? A compendium of the 20 key electrical players. Increased electrical content is a key catalyst for players in this space. Eaton generates  $\sim 20\%$  of revenues from data centers and distributed IT. In a traditional data center, Eaton can generate  $1.2-$ 1.5M per MW in potential sales, representing 6-10% of total compute and infrastructure capex. In an AI data center, this opportunity can expand by 50% to  $\$1.2-$ 2.9M in potential sales, up to 8% of total compute and infrastructure capex. For this reason, Eaton is currently investing  $1.5B$  to add capacity in 3-phase UPS, low- and medium-voltage assembly, switchboards and panelboards to satisfy incremental data center demand. It has also prioritized investing in modular construction via M&A (Fibrebond). Electrical component maker Hubbell has also entered the market through its acquisition of PCX.  
- Thermal management was relatively smaller at  $4\%$ . Thermal management appeared to be a relatively small part of spend ( $\sim 4\%$ ) and remained split between air and liquid cooling. That said, we expect spend to continue to shift towards liquid cooling. Moreover, players in the space like Vertiv (not covered by Bernstein) appeared more bullish on the opportunity than our analysis would suggest, with Vertiv citing a $2.5-3M per MW opportunity for traditional compute applications that rises by  $\sim 20\%$  to $3-3.5M per MW for high-density compute applications.

# Given the shorter depreciation lifespan of IT Hardware such as servers and networking compared to mechanical & electrical equipment or land & buildings, and given that operating costs are relatively low, the true economic costs are likely even more heavily weighted towards servers and networking compared to what cash capex would imply.

Even at an elevated cost of $0.15/kWH, it costs ~$1.3B in electricity to run a GW of data center capacity for a year. Personnel costs are also negligible, with 20 GW data centers reportedly operating with 8-10 people costing $30-80k per year each. By contrast, even on a 6 year depreciation cycle, which we see as generous<sup>1</sup>, compute + networking costs ~$3.4B in annual depreciation. Given the relatively high cost of capex relative to ongoing operating costs, and the fact that hardware has a shorter depreciation lifespan than physical infrastructure (Exhibit 6), the true TCO economics may actually be even more heavily weighted towards servers and networking compared to what cash capex would imply.

Looking forward, incremental economics are likely to accrue to companies that pose bottlenecks or which have potential for content increases. Beyond our present day snapshot of data center economies, we observe that companies which serve as a bottleneck are likely to capture an increasing share of economic value, as undersupply drives increased pricing and margins. Content increases also serve as an opportunity for companies to capture disproportionate economics. Lastly, we suspect that companies that do not serve as bottlenecks but which hold crucial technology or capabilities can manage supply in response to demand.

- Utility-scale power is increasingly a bottleneck to the space. Industry participants increasingly cite the availability of powered land with commitments from grid utilities as a bottleneck to the continued build out. Utility-scale combined cycle gas turbine OEMs include GE Vernova (not covered), Mitsubishi Heavy (not covered), and Siemens Energy, who collectively own  $70 - 80\%$  of global production capacity and are expected to grow capacity from  $\sim 40$  GWs in '25 to  $\sim 70$  GWs by '27 to satisfy increased demand, particularly from data centers. For context, in its latest earnings call, Siemens Energy mentioned having 14 GWs of new orders YTD,  $60\%$  of which are coming solely from data centers.  
- Hyperscalars are looking for ways to circumvent this bottleneck. Due to ongoing capacity constraints, hyperscalers are increasingly seeking alternatives via smaller industrial gas turbines from players like Caterpillar (covered by Chad Dillard), who owns Solar Turbines, the world's largest manufacturer of industrial gas turbines. Caterpillar's power generation capabilities also extend into standby diesel and natural gas generators used for redundancy. Other players include Cummins (covered by Chad Dillard), MTU (owned by Rolls Royce; covered by Adrien Rabier), Kohler (uncovered), and now Generac (uncovered) who entered the market in April and started international deliveries in 2H25. Alternative energy sources such as SMRs are also being widely explored as potential alternatives.  
- Could vendors with crucial capabilities and market cap take advantage? Possibly... We observe that industry participants generally seem confident in 1-2 year demand visibility, likely because the pace of the AI build out is being dictated by power constraints and so AI labs are matching their build outs to the pace at which power becomes availability. While on the surface this would lend increased bargaining power to the power ecosystem, we wonder if vendors who own critical technologies, capabilities or market power can take advantage by then matching the pace of supply additions to the growth in demand. In doing so, vendors like TSMC or the memory vendors may be able to maintain a favorable demand-supply balance, helping to manage cyclicality in historically cyclical industries.  
- There is a significant opportunity for content increases in in-rack power. We model in-rack power content for Vera Rubin (VR200) will be 2-3x that of the GB200, and will increase to 7-8x in Rubin Ultra in 2027. Near term, the power content increase in GB300 vs. GB200 is limited due to similar PSU and BBU spec, while a higher adoption rate of BBU could increase the power TAM by mid-teens to US\(46K (Exhibit 7). While the power design of VR200 is not finalized yet, we expect power content to at least double to US\)80-120K with higher power rate per rack and higher requirements for power stability (Exhibit 8), increasing the demand for BBU and super capacitors. The deployment of first-generation of 800V HVDC (high voltage direct current) is likely to start in 2H26. Applying that to Bernstein volume estimates for Nvidia chips, we model power component TAM to increase by c. \(70\%\) next year and \(30\%\) in 2027 (Exhibit 9). More details can be found in Delta Electronics: sizing the upside from power rack; PT raised to NT\)1130.

For reference: Exhibit 10 includes a map of Al server supply chain. Exhibit 11 includes companies in the Al server hardware supply chain. Detailed discussions of competition landscape in each sub-segment can be found in the following notes: server ODM/OEMs, power components, liquid cooling, copper connectors and optical transceivers

EXHIBIT1: GB200/NVL72 Rack Capex Breakdown  

<table><tr><td>GB200 / NVL 72 BOM</td><td>$K</td><td>$B/GW</td><td colspan="2">As % of fully loaded capex</td></tr><tr><td>CPU Silicon</td><td></td><td>85</td><td>0.5</td><td>1.4%</td></tr><tr><td>CPU Designer Gross Profit</td><td></td><td>85</td><td>0.5</td><td>1.4%</td></tr><tr><td>CPU</td><td></td><td>171</td><td>1.0</td><td>2.9%</td></tr><tr><td>HBM</td><td></td><td>192</td><td>1.1</td><td>3.2%</td></tr><tr><td>GPU Silicon ex. HBM</td><td></td><td>159</td><td>0.9</td><td>2.7%</td></tr><tr><td>GPU Designer Gross Profit</td><td></td><td>1,728</td><td>10.2</td><td>29.1%</td></tr><tr><td>Other GPU Costs (GPU Package Substrate, PCB, He</td><td></td><td>225</td><td>1.3</td><td>3.8%</td></tr><tr><td>GPU</td><td></td><td>2,304</td><td>13.7</td><td>38.8%</td></tr><tr><td>Computing</td><td></td><td>2,475</td><td>14.7</td><td>41.6%</td></tr><tr><td>Switch Silicon</td><td></td><td>13</td><td>0.1</td><td>0.2%</td></tr><tr><td>Switch Designer Gross Profit</td><td></td><td>53</td><td>0.3</td><td>0.9%</td></tr><tr><td>Networking Vendor Gross Profit</td><td></td><td>118</td><td>0.7</td><td>2.0%</td></tr><tr><td>Switches</td><td></td><td>184</td><td>1.1</td><td>3.1%</td></tr><tr><td>Copper Cabling</td><td></td><td>123</td><td>0.7</td><td>2.1%</td></tr><tr><td>Backplane Connectors</td><td></td><td>102</td><td>0.6</td><td>1.7%</td></tr><tr><td>Other scale-up networking</td><td></td><td>225</td><td>1.3</td><td>3.8%</td></tr><tr><td>Tranceivers</td><td></td><td>51</td><td>0.3</td><td>0.9%</td></tr><tr><td>NICS</td><td></td><td>102</td><td>0.6</td><td>1.7%</td></tr><tr><td>DPUs / Network Acceleration</td><td></td><td>188</td><td>1.1</td><td>3.2%</td></tr><tr><td>Scale-out networking</td><td></td><td>341</td><td>2.0</td><td>5.7%</td></tr><tr><td>Networking</td><td></td><td>751</td><td>4.5</td><td>12.6%</td></tr><tr><td>Power Delivery / Tray Chassis</td><td></td><td>34</td><td>0.2</td><td>0.6%</td></tr><tr><td>Power Distribution Nodes</td><td></td><td>17</td><td>0.1</td><td>0.3%</td></tr><tr><td>Intelligent Rack PDU</td><td></td><td></td><td>-</td><td></td></tr><tr><td>Non-intelligent Rack PDU</td><td></td><td></td><td>-</td><td></td></tr><tr><td>Open Compute Power Distribution</td><td></td><td></td><td>-</td><td></td></tr><tr><td>Rack PDU Accessories</td><td></td><td></td><td>-</td><td></td></tr><tr><td>Rack transfer switch</td><td></td><td></td><td>-</td><td></td></tr><tr><td>Rack Power</td><td></td><td>51</td><td>0.3</td><td>0.9%</td></tr><tr><td>Liquid cooling</td><td></td><td>51</td><td>0.3</td><td>0.9%</td></tr><tr><td>Storage &amp; Others</td><td></td><td>85</td><td>0.5</td><td>1.4%</td></tr><tr><td>Rack Total</td><td></td><td>3,413</td><td>20.2</td><td>57.4%</td></tr></table>

Assuming  $70\%$  gross margins for GPUs,  $50\%$  for CPUs,  $64\%$  for networking,  $80\%$  for switch silicon, and  $70\%$  for HBM Source: Expert Conversations, Company Disclosures, Literature Search, Bernstein estimates and analysis

EXHIBIT 2: Datacenter Infrastructure Capex Breakdown  

<table><tr><td>GB200 / NVL 72 BOM</td><td>$K</td><td>$B/GW</td><td colspan="2">As % of fully loaded capex</td></tr><tr><td>Rack Total</td><td>3,413</td><td>20.2</td><td></td><td>57.4%</td></tr><tr><td>3P transformer-based PDU</td><td>19</td><td>0.1</td><td></td><td>0.3%</td></tr><tr><td>Busway</td><td>50</td><td>0.3</td><td></td><td>0.8%</td></tr><tr><td>Remote power panel</td><td>3</td><td>0.0</td><td></td><td>0.0%</td></tr><tr><td>Static transfer switch</td><td>7</td><td>0.0</td><td></td><td>0.1%</td></tr><tr><td>Cabling</td><td>93</td><td>0.5</td><td></td><td>1.6%</td></tr><tr><td>LV/MV Switchgear</td><td>110</td><td>0.7</td><td></td><td>1.9%</td></tr><tr><td>Transformer</td><td>306</td><td>1.8</td><td></td><td>5.1%</td></tr><tr><td>Power Distribution</td><td>587</td><td>3.5</td><td></td><td>9.9%</td></tr><tr><td>Battery backup unit (BBU)</td><td>14</td><td>0.1</td><td></td><td>0.2%</td></tr><tr><td>UPS Hardware</td><td>258</td><td>1.5</td><td></td><td>4.3%</td></tr><tr><td>Backup Power</td><td>272</td><td>1.6</td><td></td><td>4.6%</td></tr><tr><td>Air cooling</td><td>110</td><td>0.7</td><td></td><td>1.9%</td></tr><tr><td>Liquid cooling</td><td>44</td><td>0.3</td><td></td><td>0.7%</td></tr><tr><td>Supporting infrastructure</td><td>57</td><td>0.3</td><td></td><td>1.0%</td></tr><tr><td>Thermal management</td><td>211</td><td>1.3</td><td></td><td>3.6%</td></tr><tr><td>Diesel and gas generators &amp; turbines</td><td>365</td><td>2.2</td><td></td><td>6.1%</td></tr><tr><td>Up Front DCIM software and sensor costs</td><td>55</td><td>0.3</td><td></td><td>0.9%</td></tr><tr><td>Physical Security</td><td>31</td><td>0.2</td><td></td><td>0.5%</td></tr><tr><td>Fire protection and suppression</td><td>18</td><td>0.1</td><td></td><td>0.3%</td></tr><tr><td>KVM Switch</td><td>15</td><td>0.1</td><td></td><td>0.2%</td></tr><tr><td>Ceiling and floor</td><td>11</td><td>0.1</td><td></td><td>0.2%</td></tr><tr><td>Lighting</td><td>10</td><td>0.1</td><td></td><td>0.2%</td></tr><tr><td>Other (e.g. pipe work, pumps, robots)</td><td>319</td><td>1.9</td><td></td><td>5.4%</td></tr><tr><td>Other Physical Infrastructure</td><td>824</td><td>4.9</td><td></td><td>13.9%</td></tr><tr><td>Mechanical and Electrical Total</td><td>1,894</td><td>11.2</td><td></td><td>31.9%</td></tr><tr><td>Land &amp; Building</td><td>636</td><td>3.8</td><td></td><td>10.7%</td></tr><tr><td>Datacenter Capex Total</td><td>5,943</td><td>35.2</td><td></td><td>100.0%</td></tr><tr><td>Data Center Power to Support a Rack (kW)</td><td>169</td><td></td><td></td><td></td></tr><tr><td>Rack Power (kW)</td><td>132</td><td></td><td></td><td></td></tr><tr><td>Power Requirement Beyond Rack</td><td>78%</td><td></td><td></td><td></td></tr><tr><td>Racks per GW</td><td>5,929</td><td></td><td></td><td></td></tr><tr><td>Rack Cost per GW ($B)</td><td>20</td><td></td><td></td><td></td></tr><tr><td>Total Cost per GW ($B)</td><td>35</td><td></td><td></td><td></td></tr></table>

Source: Omdia, Expert Conversations, Company Disclosures, Literature Search, Bernstein estimates and analysis

EXHIBIT 3: GBL / NVL 72 Capex is dominated by the GPU and to a lesser extent networking  
![](images/66642021de1eb3b07f995c2d88ad2455ce28f609e817f979bc6eb50c1aca1122.jpg)  
Source: Omdia, Expert Conversations, Company Disclosures, Literature Search, Bernstein estimates and analysis

EXHIBIT 4: How much foundries, HBM & other upstream suppliers capture varies significantly between GPU & ASIC. Estimated Value Share in Data Center Capex  

<table><tr><td rowspan="2">Respective Value Share</td><td colspan="2">Foundry</td><td rowspan="2">Memory (HBM only)</td><td rowspan="2">WFE</td></tr><tr><td>XPU, Networking Chips etc.</td><td>CPU</td></tr><tr><td colspan="5">Using GB200 with 70% Gross Margin as an Example</td></tr><tr><td>As % of Data Center Capex</td><td>2.5-3%</td><td>~1%</td><td>3-3.5%</td><td>3-4%</td></tr><tr><td>US$B/GW</td><td>1.1</td><td>0.3</td><td>1.1</td><td>1.2</td></tr><tr><td colspan="5">Using AI ASIC with 50% Gross Margin as an Example</td></tr><tr><td>As % of Data Center Capex</td><td>3-4%</td><td>~1.2%</td><td>3.5-4.5%</td><td>3.5-5%</td></tr><tr><td>US$B/GW</td><td>1.1</td><td>0.3</td><td>海外1.1</td><td>1.2</td></tr></table>

Source: Bernstein estimates and analysis

EXHIBIT 5: We suspect the WFE required to generate XPU value may change over time.  
![](images/400400b8e05060d0e9741ab92368a5e6bf7f60a72db2f15f0f4557f759bfc2d2.jpg)  
Source: Bernstein estimates and analysis

EXHIBIT 6: Hyperscalar Disclosures on Depreciation Lifespans for Relevant Categories  

<table><tr><td>Category</td><td>Company</td><td>Label</td><td>Disclosure</td></tr><tr><td rowspan="7">IT Hardware</td><td>GOOGL</td><td>Servers &amp; Network Equipment</td><td>Six Years</td></tr><tr><td>AMZN</td><td>Servers and Networking Equipment</td><td>Five Years</td></tr><tr><td>META</td><td>Servers and network assets</td><td>Four to Five years (Effective J</td></tr><tr><td>MSFT</td><td>Computer Equipment</td><td>Two to Six Years</td></tr><tr><td>ORCL</td><td>Computer, network, machinery and equipn 1-6 years</td><td></td></tr><tr><td>NBIS</td><td>Server and network equipment</td><td>4.0 years</td></tr><tr><td>CRWV</td><td>Technology Equipement</td><td>6 years</td></tr><tr><td rowspan="7">Mechanical &amp; Electrical</td><td>GOOGL</td><td rowspan="2" colspan="2">shuimuz2020 数据加V:</td></tr><tr><td>AMZN</td></tr><tr><td>META</td><td>Equipment and other</td><td>One to 25 years</td></tr><tr><td>MSFT</td><td>Furniture and equipment</td><td>One to 10 years</td></tr><tr><td>ORCL</td><td></td><td></td></tr><tr><td>NBIS</td><td>Infrastructure systems and equipment</td><td>3.0-10.0 years</td></tr><tr><td>CRWV</td><td>Data center equipment</td><td>8-12 years</td></tr><tr><td rowspan="7">Land &amp; Building</td><td>GOOGL</td><td>Data Center and Office Buildings</td><td>7 to 40 years</td></tr><tr><td>AMZN</td><td></td><td></td></tr><tr><td>META</td><td>Buildings</td><td>25 to 30 years</td></tr><tr><td>MSFT</td><td>Buildings and Improvements</td><td>Five to 15 years</td></tr><tr><td>ORCL</td><td>Buildings and Improvements</td><td>1-40 years</td></tr><tr><td>NBIS</td><td>Buildings</td><td>20.0 years</td></tr><tr><td>CRWV</td><td></td><td></td></tr></table>

Source: Company Filings, Bernstein analysis

![](images/da74d9936553745d58f5494a9e810158432dd2f2aa598e90c92f32f6a8098753.jpg)  
EXHIBIT 7: We expect VR Ultra's power content to grow by 7.6x vs. GB200

BBU's content factored in adoption rate Source: Bernstein estimates and analysis

EXHIBIT 8: Power component per rack in Nvidia's AI server  
Power content in Nvidia AI server racks  

<table><tr><td></td><td>GB200 NV72</td><td>GB300 NV72</td><td>VR200 power shelf</td><td>VR200 Power rack</td><td>VR Ultra</td></tr><tr><td>GPU TDP (kw)</td><td>1.2</td><td>1.4</td><td>2</td><td>2</td><td>3.6</td></tr><tr><td># GPU</td><td>72</td><td>72</td><td>72</td><td>72</td><td>144</td></tr><tr><td>GPU TDP per rack (kw)</td><td>86</td><td>101</td><td>144</td><td>144</td><td>518</td></tr><tr><td>Other chips &amp; components TDP per rack (CPUs, Networkin</td><td>44</td><td>44</td><td>56</td><td>76</td><td>82</td></tr><tr><td>Server power consumption excl. redundancy (kw)</td><td>130</td><td>145</td><td>200</td><td>220</td><td>600</td></tr><tr><td>Design power capacity per rack</td><td>198</td><td>198</td><td>288</td><td>330</td><td>900</td></tr><tr><td></td><td>1.5</td><td>1.4</td><td>1.4</td><td>1.5</td><td>1.5</td></tr><tr><td>PSU</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Power spec</td><td>6*33kw</td><td>6*33kw or 4*72kw</td><td>4*72kw?</td><td>10*33kw?</td><td>5*180kw?</td></tr><tr><td>PSU ASP per kw (US$)</td><td>130</td><td>130</td><td>130</td><td>130</td><td>130</td></tr><tr><td>PSU kw/unit</td><td>5.5</td><td>5.5</td><td>12.0</td><td>5.5</td><td>30.0</td></tr><tr><td>PSU ASP per unit (US$)</td><td>715</td><td>715</td><td>1,560</td><td>715</td><td>3,900</td></tr><tr><td>Total PSU content per rack (US$K)</td><td>26</td><td>26</td><td>37</td><td>43</td><td>117</td></tr><tr><td>BBU</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>BBU ASP per kw (US$)</td><td>105</td><td>105</td><td>105</td><td>105</td><td>105</td></tr><tr><td>BBU spec per unit (kw)</td><td>5.5</td><td>5.5</td><td>12.0</td><td>5.5</td><td>30.0</td></tr><tr><td>BBU ASP per unit (US$)</td><td>578</td><td>578</td><td>1,260</td><td>578</td><td>3,150</td></tr><tr><td>Total BBU content per rack (US$K)</td><td>21</td><td>21</td><td>30</td><td>35</td><td>95</td></tr><tr><td>Adoption rate</td><td>30%</td><td>50%</td><td>70%</td><td>100%</td><td>100%</td></tr><tr><td>BBU content * adoption rate (US$K)</td><td>6</td><td>10</td><td>21</td><td>35</td><td>95</td></tr><tr><td>Others</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Other power/mechanical component cost (US$K)</td><td>8</td><td>10</td><td>20</td><td>42</td><td>91</td></tr><tr><td>% other power component</td><td>20%</td><td>22%</td><td>25%</td><td>35%</td><td>30%</td></tr><tr><td>Total power component per rack (US$K)</td><td>40</td><td>46</td><td>78</td><td>119</td><td>302</td></tr><tr><td>vs. GB200</td><td></td><td>1.16x</td><td>2.0x</td><td>3.0x</td><td>7.6x</td></tr></table>

Source: Delta, Bernstein estimates and analysis

EXHIBIT 9: Nvidia's AI server power component TAM  

<table><tr><td colspan="2">Power component TAM for Nvidia racks</td><td>2025E</td><td>2026E</td><td>2027E</td></tr><tr><td>Nvidia chip shipment (K)</td><td></td><td>6,629</td><td>8,087</td><td>5,829</td></tr><tr><td>B200</td><td></td><td>4,349</td><td>2,507</td><td>80</td></tr><tr><td>B300</td><td></td><td>2,280</td><td>3,455</td><td>968</td></tr><tr><td>R200</td><td></td><td></td><td>2,124</td><td>3,181</td></tr><tr><td>R300</td><td></td><td></td><td></td><td>1,600</td></tr><tr><td colspan="5"># chips per rack</td></tr><tr><td>B200/B300/R200</td><td></td><td>72</td><td>72</td><td>72</td></tr><tr><td>R300</td><td></td><td></td><td></td><td>144</td></tr><tr><td>Nvidia GPU rack shipment (K)</td><td></td><td>91</td><td>110</td><td>69</td></tr><tr><td>GB200 rack</td><td></td><td>60</td><td>34</td><td>1</td></tr><tr><td>GB300 rack</td><td></td><td>31</td><td>47</td><td>13</td></tr><tr><td>VR200 rack</td><td></td><td></td><td>29</td><td>44</td></tr><tr><td>VR Ultra rack</td><td></td><td></td><td></td><td>11</td></tr><tr><td colspan="5">Total power component content per rack (US$M)</td></tr><tr><td>GB200/B200A rack</td><td>40</td><td></td><td></td><td></td></tr><tr><td>GB300 rack</td><td>46</td><td></td><td></td><td></td></tr><tr><td>VR200 rack</td><td>99</td><td></td><td></td><td></td></tr><tr><td>VR Ultra rack</td><td>302</td><td></td><td></td><td></td></tr><tr><td>Blended power component content in each rack shipped</td><td></td><td>42</td><td>58</td><td>120</td></tr><tr><td>yoy%</td><td></td><td></td><td>38%</td><td>107%</td></tr><tr><td colspan="5">Power component TAM (US$M)</td></tr><tr><td>GB200 rack</td><td></td><td>2,398</td><td>1,359</td><td>40</td></tr><tr><td>GB300 rack</td><td></td><td>1,436</td><td>2,177</td><td>602</td></tr><tr><td>VR200 rack</td><td></td><td></td><td>2,863</td><td>4,344</td></tr><tr><td>VR Ultra rack</td><td></td><td></td><td></td><td>3,324</td></tr><tr><td>Total power component TAM (US$M)</td><td></td><td>3,834</td><td>6,399</td><td>8,310</td></tr><tr><td>yoy%</td><td></td><td></td><td>67%</td><td>30%</td></tr></table>

Source: Bernstein estimates and analysis

EXHIBIT 10: AI Server Supply Chain  
![](images/00b8d06bb37978423cf99fe09bcb6c6ea74d3addb0e555971547dc7ffb3f8e56.jpg)  
Note: Bernstein covers Quanta, Delta Electronics, Unimicron, Chroma ATE, TSMC, Samsung, SK hynix, Micron, NVIDIA, AMD, Broadcom, DISCO, Ibiden, BE Semi, but not the rest.  
Source: Nvidia, SK hynix, Bernstein analysis

EXHIBIT 11: Summary of AI supply chain companies  

<table><tr><td rowspan="2">Position in Supply Chain</td><td rowspan="2">Ticker</td><td rowspan="2">Company</td><td rowspan="2">Mkt Cap (US$M)</td><td rowspan="2">Forward P/E</td><td colspan="2">Revenue (US$M)</td><td colspan="2">GPM %</td><td>EPS</td></tr><tr><td>2024</td><td>24-26 CAGR</td><td>2024</td><td>2026E</td><td>24-26 CAGR</td></tr><tr><td rowspan="3">OEM</td><td>DELL US Equity</td><td>DOLL</td><td>104,265</td><td>14.2x</td><td>95,567</td><td>11%</td><td>22.8%</td><td>20.2%</td><td>18%</td></tr><tr><td>SMCI US Equity</td><td>SuperMicro</td><td>28,478</td><td>16.8x</td><td>21,972</td><td>36%</td><td>11.2%</td><td>10.7%</td><td>29%</td></tr><tr><td>HPE US Equity</td><td>HPE</td><td>30,598</td><td>9.7x</td><td>30,127</td><td>16%</td><td>32.8%</td><td>33.1%</td><td>10%</td></tr><tr><td colspan="10">研纪要和海外投行研数据加V:</td></tr><tr><td rowspan="5">ODM</td><td>2317 TT Equity</td><td>Hon Hai</td><td>FOXCONN 湾海科技集团</td><td>110,160</td><td>14.9x</td><td>213,554</td><td>22%</td><td>6.3%</td><td>5.9%</td></tr><tr><td>601138 CH Equity</td><td>FI</td><td>FOXconn INDUSTRIAL ENTERPRISE</td><td>178,397</td><td>29.9x</td><td>84,606</td><td>45%</td><td>7.3%</td><td>6.5%</td></tr><tr><td>2382 TT Equity</td><td>Quanta</td><td>Quanta Computer</td><td>36,377</td><td>14.2x</td><td>43,920</td><td>45%</td><td>7.9%</td><td>6.0%</td></tr><tr><td>6669 TT Equity</td><td>Wiwynn</td><td>Wiwynn*</td><td>24,575</td><td>15.6x</td><td>11,224</td><td>76%</td><td>10.4%</td><td>7.5%</td></tr><tr><td>3231 TT Equity</td><td>Wistron</td><td>Wistron*</td><td>14,680</td><td>13.0x</td><td>32,665</td><td>59%</td><td>8.0%</td><td>5.7%</td></tr><tr><td rowspan="2">Copper connectivity</td><td>APH US Equity</td><td>Amphenol</td><td>Amphenol</td><td>165,203</td><td>35.6x</td><td>15,223</td><td>31%</td><td>33.8%</td><td>37.4%</td></tr><tr><td>002475 CH Equity</td><td>Luxshare</td><td>LUXSHAREICT</td><td>61,481</td><td>23.0x</td><td>37,334</td><td>21%</td><td>10.4%</td><td>11.6%</td></tr><tr><td rowspan="4">Optical transceiver</td><td>300308 CH Equity</td><td>Innolight</td><td>INNO LIGHT</td><td>68,773</td><td>37.7x</td><td>3,314</td><td>51%</td><td>33.8%</td><td>38.6%</td></tr><tr><td>300502 CH EQUITY</td><td>Eoptolink</td><td>eoptolink*</td><td>48,528</td><td>29.6x</td><td>1,201</td><td>100%</td><td>44.7%</td><td>46.8%</td></tr><tr><td>300394 CH Equity</td><td>TFC Opitcal</td><td>ERC天孚通信</td><td>18,248</td><td>45.5x</td><td>452</td><td>56%</td><td>57.2%</td><td>52.8%</td></tr><tr><td>COHR US Equity</td><td>Coherent</td><td>C@HERENT</td><td>19,071</td><td>24.5x</td><td>5,810</td><td>10%</td><td>37.9%</td><td>39.9%</td></tr><tr><td rowspan="5">Power / thermal component</td><td>2308 TT Equity</td><td>Delta</td><td>DELTA</td><td>86,190</td><td>35.1x</td><td>13,111</td><td>25%</td><td>32.4%</td><td>35.6%</td></tr><tr><td>VRT US Equity</td><td>Vertiv</td><td>VERTIV</td><td>70,044</td><td>37.5x</td><td>8,012</td><td>23%</td><td>36.6%</td><td>37.4%</td></tr><tr><td>FLEX US Equity</td><td>Flex</td><td>flex</td><td>23,980</td><td>19.9x</td><td>25,813</td><td>4%</td><td>8.4%</td><td>9.3%</td></tr><tr><td>3017 TT Equity</td><td>AVC</td><td>AVC*</td><td>14,838</td><td>20.8x</td><td>2,234</td><td>54%</td><td>23.5%</td><td>26.7%</td></tr><tr><td>2301 TT EQUITY</td><td>Lite-On</td><td>LITEON*</td><td>12,624</td><td>22.1x</td><td>4,269</td><td>20%</td><td>22%</td><td>23%</td></tr></table>

Source: Bernstein covers Dell, SuperMicro, HPE, Quanta, Luxshare, Delta, but not the rest

# I. REQUIRED DISCLOSURES

References to "Bernstein" or the "Firm" in these disclosures relate to the following entities: Bernstein Institutional Services LLC (April 1, 2024 onwards), Sanford C. Bernstein & Co., LLC (pre April 1, 2024), Bernstein Autonomous LLP, BSG France S.A. (April 1, 2024 onwards), Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司, Sanford C. Bernstein (Canada) Limited, Sanford C. Bernstein (India) Private Limited (SEBI registration no. INH000006378), Sanford C. Bernstein (Singapore) Private Limited and Sanford C. Bernstein Japan KK (サイ�フロー・C・バーニング株式会社).

On April 1, 2024, Societe Generale (SG) and AllianceBernstein, L.P. (AB) completed a transaction that created a new joint venture in which their respective cash equities and research businesses operate in a new business combination. Although their respective ownership percentages in the joint venture differ between North America and the rest of the world, the creation, production and publication of research is handled collaboratively on a global basis across the two research brands, "Bernstein" and "Autonomous". Unless specifically noted otherwise, for purposes of these disclosures, references to Bernstein's "affiliates" relate to both SG and AB and their respective affiliates.

# VALUATION METHODOLOGY

This research publication covers six or more companies. For valuation methodology and other company disclosures: Please visit: https://bernstein-autonomous.bluematrix.com/sellside/Disclosures.action.

Or, you can also write to the Director of Compliance, Bernstein Institutional Services LLC, 245 Park Avenue, New York, NY 10167.

# RISKS

This research publication covers six or more companies. For risks and other company disclosures:

Please visit: https://berstein-autonomous.bluematrix.com/sellside/Disclosures.action.

Or, you can also write to the Director of Compliance, Bernstein Institutional Services LLC, 245 Park Avenue, New York, NY 10167.

# RATINGS DEFINITIONS, BENCHMARKS AND DISTRIBUTION

# EQUITY RATINGS DEFINITIONS

# Bernstein brand

The Bernstein brand rates stocks based on forecasts of relative performance for the next 12 months versus the S&P 500 for stocks listed on the U.S. and Canadian exchanges, versus the Bloomberg Europe Developed Markets Large and Mid Cap Price Return Index (EDM) for stocks listed on the European exchanges and emerging markets exchanges outside of the Asia Pacific region, versus the Bloomberg Japan Large and Mid Cap Price Return Index USD (JP) for stocks listed on the Japanese exchanges, and versus the Bloomberg Asia ex-Japan Large and Mid Cap Price Return Index (ASIAX) for stocks listed on the Asian (ex-Japan) exchanges -unless otherwise specified.

The Bernstein brand has three categories of ratings:

- Outperform: Stock will outpace the market index by more than 15 pp  
Market-Perform: Stock will perform in line with the market index to within  $+/-15$  pp  
- Underperform: Stock will trail the performance of the market index by more than 15 pp

Coverage Suspended: Coverage of a company under the Bernstein research brand has been suspended. Ratings and price targets are suspended temporarily, are no longer current, and should therefore not be relied upon.

Not Rated: A rating assigned when the stock cannot be accurately valued, or the performance of the company accurately predicted, at the present time. The covering analyst may continue to publish research reports on the company to update investors on events and developments.

Not Covered (NC) denotes companies that are not under coverage.

Bernstein brand stock ratings are based on a 12-month time horizon.

# Autonomous brand - common stocks

The Autonomous brand rates common stocks as indicated below. As our benchmarks we use the Bloomberg Europe 500 Banks And Financial Services Index (BEBANKS) and Bloomberg Europe Dev Mkt Financials Large and Mid Cap Price Ret Index EUR (EDMFI) index for developed European banks and Payments, the Bloomberg Europe 500 Insurance Index (BEINSUR) for European insurers, the S&P 500 and S&P Financials for US banks and Payments coverage, S5LIFE for US Insurance, the S&P Insurance Select Industry (SPSIINS) for US Non-Life Insurers coverage, and the Bloomberg Emerging Markets Financials Large, Mid and Small Cap Price Return Index (EMLSF) for emerging market banks and insurers and Payments. Ratings are stated relative to the sector (not the market).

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

<table><tr><td>Rating</td><td>Market Abuse Regulation (MAR) and FINRA Rule 2241 classification</td><td>Count</td><td>Percent</td><td>Count*</td><td>Percent*</td></tr><tr><td>Outperform</td><td>BUY</td><td>620</td><td>51.07%</td><td>112</td><td>18.06%</td></tr><tr><td>Market-Perform (Bernstein Brand)</td><td rowspan="2">HOLD</td><td rowspan="2">420</td><td rowspan="2">34.60%</td><td rowspan="2">81</td><td rowspan="2">19.29%</td></tr><tr><td>Neutral (Autonomous Brand)</td></tr><tr><td>Underperform</td><td>SELL</td><td>174</td><td>14.33%</td><td>19</td><td>10.92%</td></tr></table>

* These figures represent the number and percentage of companies in each category to whom Bernstein and Autonomous provided investment banking services.  
As of September 30, 2025. All figures are updated quarterly.

Prior to April 1, 2024, Sanford C. Bernstein & Co., LLC. issued the ratings and price target information in the graph(s) below for the following companies: NVIDIA Corp, Broadcom Inc, Advanced Micro Devices Inc, Intel Corp, Qualcomm Inc, Texas Instruments Inc, Analog Devices Inc, NXP Semiconductors NV, Lam Research Corp, Applied Materials Inc, Dell Technologies Inc, Quanta Services Inc and Hewlett Packard Enterprise Co.

# PRICE CHARTS/ RATINGS AND PRICE TARGET HISTORY

This research publication covers six or more companies. For price chart and other company disclosures, please visit https://bernstein-autonomous.bluematrix.com/sellside/Disclosures.action or you can write to the Director of Compliance, Bernstein Institutional Services LLC, 245 Park Avenue, New York, NY 10167.

# CONFLICTS OF INTEREST

All statements in this report attributable to Gartner represent Bernstein's interpretation of data, research opinion or viewpoints published as part of a syndicated subscription service by Gartner, Inc., and have not been reviewed by Gartner. Each Gartner publication speaks as of its original publication date (and not as of the date of this report). The opinions expressed in Gartner publications are not representations of fact, and are subject to change without notice.

Stacy A. Rason maintains long positions in various crypto currencies.

Ernestin Autonomous LLP or BSG France SA, beneficially, has either a net long or short position of  $0.5\%$  or more of the total issued share capital of a class of common equity securities of the following MiFID eligible securities: Broadcom Inc, Qualcomm Inc, Texas Instruments Inc, NXP Semiconductors NV, Applied Materials Inc, Eaton Corp PLC, Legence Corp., Western Digital Corp and SanDisk Corp.

AB and/or its affiliates beneficially own  $1 \%$  or more of a class of common equity securities of the following companies: Texas Instruments Inc, Applied Materials Inc and Legence Corp..

SG and/or its affiliates beneficially own  $1\%$  or more of a class of common equity securities of the following company: Kokusai Electric Corp.

Bernstein and/or affiliates have received compensation for investment banking services in the past twelve months from Hewlett Packard Enterprise Co.

Bernstein and/or affiliates have received compensation for non-investment banking securities-related products or services in the previous twelve months from the following clients: Intel Corp, Dell Technologies Inc, Samsung Electronics Co Ltd, SK Hynix Inc, Screen Holdings Co Ltd and Hewlett Packard Enterprise Co.

Bernstein has received compensation for non-investment banking securities-related products or services in the previous twelve months from the following clients: NXP Semiconductors NV and Samsung Electronics Co Ltd.

An affiliate of Bernstein has received compensation for non-investment banking securities-related products or services in the previous twelve months from the following clients: Western Digital Corp.

Certain affiliates of Bernstein act as market maker or liquidity provider in the equities securities of: NVIDIA Corp, Broadcom Inc, Advanced Micro Devices Inc, Intel Corp, Qualcomm Inc, Texas Instruments Inc, Analog Devices Inc, NXP Semiconductors NV, Lam Research Corp, Applied Materials Inc, Dell Technologies Inc, Micron Technology Inc, Eaton Corp PLC, Hubbell Incorporated, Quanta Services Inc, BE Semiconductor Industries NV and Hewlett Packard Enterprise Co.

Certain affiliates of Bernstein act as market maker or liquidity provider in the debt securities of: Broadcom Inc, Intel Corp, Dell Technologies Inc, SK Hynix Inc, Screen Holdings Co Ltd and Hewlett Packard Enterprise Co.

Associates of Bernstein managed or co-managed in the past twelve months a public offering of securities of Hewlett Packard Enterprise Co.

Bernstein and/or affiliates had an investment banking client relationship during the past twelve months with Hewlett Packard Enterprise Co.

# OTHER MATTERS

The legal entity(ies) employing the analyst(s) listed in this report, and their location, can be determined by the country code of their phone number, as follows:

+1 Bernstein Institutional Services LLC; New York, New York, USA  
+44 Bernstein Autonomous LLP; London UK  
+33 BSG France S.A.; Paris, France  
+34 BSG France S.A.; Madrid, Spain  
+41 Bernstein Autonomous LLP; Geneva, Switzerland  
+49 BSG France S.A.; Frankfurt, Germany  
+91 Sanford C. Bernstein (India) Private Limited; Mumbai, India  
+852 Sanford C Bernstein (Hong Kong) Limited 盛博香港有限公司; Hong Kong, China  
+65 Sanford C. Bernstein (Singapore) Private Limited; Singapore  
+81 Sanford C. Bernstein Japan KK; Tokyo, Japan

Where this report has been prepared by research analyst(s) employed by a non-US affiliate, such analyst(s), is/are (unless otherwise expressly noted below) not registered as associated persons of Bernstein Institutional Services LLC or any other SEC-registered broker-dealer and are not licensed or qualified as research analysts with FINRA. Accordingly, such analyst(s) may not be subject to FINRA's restrictions regarding (among other things) communications by research analysts with a subject company, interactions between research analysts and investment banking personnel, participation by research analysts in solicitation and marketing activities relating to investment banking transactions, public appearances by research analysts, and trading securities

I held by a research analyst account.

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

To our readers in the member states of the EEA: This publication is being distributed by BSG France SA, which is authorised and regulated by the Autorite de Contrôle Prudentiel et de Résolution (ACPR) and Autorite des Marchés Financiers (AMF).

To our readers in Hong Kong: This publication is being distributed in Hong Kong by Sanford C. Bernstein (Hong Kong) Limited,盛博香港有限公司, which is licensed and regulated by the Hong Kong Securities and Futures Commission (Central Entity No. AXC846) to carry out Type 4 (Advising on Securities) regulated activities and subject to the licensing conditions mentioned in the SFC Public Register (https://www.sfc.hk/publicregWeb/corp/AXC846/details)). This publication is solely for professional investors, as defined in the Securities and Futures Ordinance (Cap. 571).

To our readers in Singapore: This publication is being distributed in Singapore by Sanford C. Bernstein (Singapore) Private Limited, only to accredited investors or institutional investors, as defined in the Securities and Futures Act 2001 of Singapore ("SFA"). Recipients in Singapore should contact Sanford C. Bernstein (Singapore) Private Limited in respect of matters arising from, or in connection with, this publication. Sanford C. Bernstein (Singapore) Private Limited is regulated by the Monetary Authority of Singapore and licensed under the SFA as a capital markets services licence holder for dealing in capital markets products that are securities and collective investment schemes and an exempt financial adviser for advising on, issuing and promulgating analyses and reports on securities. Sanford C. Bernstein (Singapore) Private Limited is registered in Singapore with Company Registration No. 20213710W and located at One Raffles Quay, #27-11 South Tower, Singapore 048583, +65-6230-4612.

To our readers in the People's Republic of China: The securities referred to in this document are not being offered or sold and may not be offered or sold, directly or indirectly, in the People's Republic of China (for such purposes, not including the Hong Kong and Macau Special Administrative Regions or Taiwan, the "PRC") in contravention of any applicable laws of the PRC.

This document does not constitute an offer to sell or the solicitation of an offer to buy any securities in the PRC to any person to whom it is unlawful to make the offer or solicitation in the PRC.

We do not represent that this document may be lawfully distributed, or that any securities may be lawfully offered, in compliance with any applicable registration or other requirements in the PRC, or pursuant to an exemption available thereunder, or assume any responsibility for facilitating any such distribution or offering. In particular, no action has been taken by us which would permit a public offering of any securities or distribution of this document in the PRC. Accordingly, the securities are not being offered or sold within the PRC by means of this document or any other document. Neither this document nor any advertisement or other offering material may be distributed or published in the PRC, except under circumstances that will result in compliance with any applicable laws and regulations.

To our readers in Japan: This publication is being distributed in Japan by Sanford C. Bernstein Japan KK (sufo- C·panstien株式会社), which is registered in Japan as a Financial Instruments Business Operator with the Kanto Local Finance Bureau (registration number: The Director-General of Kanto Local Finance Bureau (FIBO) No.3387) and regulated by the Financial Services Agency. It is also a member of Japan Investment Advisers Association. This publication is solely for qualified institutional investors in Japan only, as defined in Article 2, paragraph (3), items (i) of the Financial Instruments and Exchange Act.

For the institutional client readers in Japan who have been granted access to the Bernstein website by Daiwa Securities Group Inc. ("Daiwa"), your access to this document should not be construed as meaning that Bernstein is providing you with investment advice for any purposes. Whilst Bernstein has prepared this document, your relationship is, and will remain with, Daiwa, and Bernstein has neither any contractual relationship with you nor any obligations towards you.

To our readers in Australia: Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司 is responsible for distributing research in Australia. It is regulated by the Securities and Exchange Commission under U.S. laws, by the Financial Conduct Authority under U.K. laws, which differs from Australian laws. Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司 is exempt from the requirement to hold an Australian financial services license under the Corporations Act 2001 in respect of the provision of the

following financial services to wholesale clients:

- providing financial product advice;  
- dealing in a financial product;  
- making a market for a financial product; and  
- providing a custodial or depository service.

To our readers in India: This publication is being distributed in India by Sanford C. Bernstein (India) Private Limited (SCB India) which is licensed and regulated by Securities and Exchange Board of India ("SEBI") as a research analyst entity under the SEBI (Research Analyst) Regulations, 2014, having registration no. INH000006378 and as a stock broker having registration no. INZ000213537. SCB India is currently engaged in the business of providing research and stock broking services. Please refer to www.bernsteinresearch.in for more information.

- SCB India is a Private limited company incorporated under the Companies Act, 2013, on April 12, 2017 bearing corporate identification number U65999MH2017FTC293762, and registered office at Level 3A, 4th Floor, First International Financial Centre, Plot Nos C-54 and C-55, G Block, Near CBI Office, Bandra Kurla Complex, Bandra (East), Mumbai 400098, Maharashtra, India (Phone No: +91-22-68421401).  
- For details of Associates (i.e., affiliates/group companies) of SCB India, kindly email MUM-BERNSTEIN-InCompliance@berneinsq.com.  
SCB India does not have any disciplinary history as on the date of this report.  
Except as noted above, SCB India and/or its Associates (i.e., affiliates/group companies), the Research Analysts authoring this report, and their relatives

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
The investor charter of SCB India is available on its website and may be accessed at Sanford C. Bernstein (India) Private Limited (berneinresearch.in)  
Disclaimer: Registration granted by SEBI, and certification from NISM, is in no way a guarantee of performance of the intermediary or provide any assurance of returns to investors. Investments in securities market are subject to market risks. Read all the related documents carefully before investing.

To our readers in Switzerland: This document is provided in Switzerland by or through Bernstein Autonomous LLP, and is provided only to qualified investors as defined in article 10 of the Swiss Collective Investment Scheme Act ("CISA") and related provisions of the Collective Investment Scheme Ordinance and in strict compliance with applicable Swiss law and regulations. The products mentioned in this document may not be suitable for all types of investors. This document is based on the Directives on the Independence of Financial Research issued by the Swiss Bankers Association (SBA) in January 2008.

To our readers in the Middle East: Bernstein Autonomous LLP, DIFC branch has its principal office at Gate Village 06, DIFC, Dubai, UAE. Bernstein Autonomous LLP, DIFC branch is regulated by the Dubai Financial Services Authority (DFSA) with the registration number F008549 and is provisioned for Arranging Deals in Investments and Advising on Financial Products. All communications and services are directed at Professional Clients and Market Counterparties only (as defined in the DFSA rulebook). Persons other than Professional Clients and Market Counterparties, such as Retail Clients, are not the intended recipients of our communications or services.

# LEGAL

All research publications are disseminated to our clients through posting on the firm's password protected websites, bernsteinresearch.com and autonomous.com. Certain, but not all, research publications are also made available to clients through third-party vendors or redistributed to clients through alternate electronic means as a convenience.

This publication has been published and distributed in accordance with the Firm's policy for management of conflicts of interest in investment research, a copy of which is available from Bernstein Institutional Services LLC, Director of Compliance, 245 Park Avenue, New York, NY 10167. Additional disclosures and information regarding Bernstein's business are available on our website www.bernsteinresearch.com.

The securities described herein may not be eligible for sale in all jurisdictions or to certain categories of investors where that permission profile is not consistent with the licenses held by the entities noted herein. This document is for distribution only as may be permitted by law. This publication is not directed to, or intended for distribution to or use by, any person or entity who is a citizen or resident of, or located in any locality, state, country or other jurisdiction where such distribution, publication, availability or use would be contrary to law or regulation or which would subject any of the entities referenced herein or any of their subsidiaries or affiliates to any registration or licensing requirement within such jurisdiction. This publication is based upon public sources we believe to be reliable, but no representation is made by us that the publication is accurate or complete. We do not undertake to advise you of any change in the reported information or in the opinions herein. This publication was prepared and issued by entity referred to herein for distribution to eligible counterparties or professional clients. This publication is not an offer to buy or sell any security, and it does not constitute investment, legal or tax advice. The investments referred to herein may not be suitable for you. Investors must make their own investment decisions in consultation with their professional advisors in light of their specific circumstances. The value of investments may fluctuate, and investments that are denominated in foreign currencies may fluctuate in value as a result of exposure to exchange rate movements. Information about past performance of an investment is not necessarily a guide to, indicator or assurance of, future performance.

This report is directed to and intended only for our clients who are "eligible counterparties", "professional clients", "institutional investors" and/or "professional investors" as defined by the aforementioned regulators, and must not be redistributed to retail clients as defined by the aforementioned regulators. Retail clients who receive this report should note that the services of the entities noted herein are not available to them and should not rely on the material herein to make an investment decision. The result of such act will not hold the entities noted herein liable for any loss thus incurred as the entities noted herein are not registered/ authorised/ licensed to deal with retail clients and will not enter into any contractual agreement/arrangement with retail clients. This report is provided subject to the terms and conditions of any agreement that the clients may have entered into with the entities noted herein. All research reports are disseminated on a simultaneous basis to eligible clients through electronic publication to our client portal. The information is private and confidential and for the use of the clients only.

This report has been prepared for information purposes only and is based on current public information that we consider reliable, but the entities noted herein do not warrant or represent (express or implied) as to the sources of information or data contained herein are accurate, complete, not misleading or as to its fitness for the purpose intended even though the entities noted herein

reely on reputable or trustworthy data providers, it should not be relied upon as such. Opinions expressed are the author(s)' current opinions as of the date appearing on the material only and we do not undertake to advise you of any change in the reported information or in the opinions herein.

This publication was prepared and issued by the entity referred to herein for distribution to eligible counterparties or professional clients. The information in this report is intended for general circulation and does not constitute an offer to buy or sell any security, investment, legal or tax advice nor a personal recommendation, as defined by any of the aforementioned regulators. It does not take into account the particular investment objectives, financial situations, or needs of individual investors. The report has not been reviewed by any of the aforementioned regulators and does not represent any official recommendation from the aforementioned regulators. The investments referred to herein may not be suitable for you. Investors must make their own investment decisions in consultation with advice sought from a financial adviser regarding the suitability of the investment product, taking into account the specific investment objectives, financial situation or particular needs of any recipient of the recommendation, before the recipient makes a commitment to purchase the investment product.

The analysis contained herein is based on numerous assumptions. Different assumptions could result in materially different results. The information in this report does not constitute, or form part of, any offer to sell or issue, or any offer to purchase or subscribe for shares, or to induce engage in any other investment activity. The value of any securities or financial instruments mentioned in this report may fluctuate subject to market conditions. Information about past performance of an investment is not necessarily a guide to, indicative of, or assurance of future performance. Estimates of future performance mentioned by the research analyst in this report are based on assumptions that may not be realized due to unforeseen factors like market volatility/fluctuation. In relation to securities or financial instruments denominated in a foreign currency other than the clients' home currency, movements in exchange rates will have an effect on the value, either favorable or unfavorable. Before acting on any recommendations in this report, recipients should consider the appropriateness of investing in the subject securities or financial instruments mentioned in this report and, if necessary, seek for independent professional advice.

The securities described herein may not be eligible for sale in all jurisdictions or to certain categories of investors where that permission profile is not consistent with the licenses held by the entities noted herein. This document is for distribution only as may be permitted by law. It is not directed to, or intended for distribution to or use by, any person or entity who is a citizen or resident of or located in any locality, state, country or other jurisdiction where such distribution, publication, availability or use would be contrary to law or regulation or would subject the entities noted herein to any regulation or licensing requirement within such jurisdiction.

Source: Bloomberg Index Services Limited. BLOOMBERG® is a trademark and service mark of Bloomberg Finance L.P. and its affiliates (collectively "Bloomberg"). Bloomberg or Bloomberg's licensors own all proprietary rights in the Bloomberg Indices. Neither Bloomberg nor Bloomberg's licensors approves or endorses this material, or guarantees the accuracy or completeness of any information herein, or makes any warranty, express or implied, as to the results to be obtained therefrom and, to the maximum extent allowed by law, neither shall have any liability or responsibility for injury or damages arising in connection therewith.

No part of this material may be reproduced, distributed or transmitted or otherwise made available without prior consent of the entities noted herein. Copyright Bernstein Institutional Services LLC Bernstein Autonomous LLP, BSG France S.A., Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司，Sanford C. Bernstein (Canada) Limited, Sanford C. Bernstein (India) Private Limited (SEBI registration no. INH000006378), Sanford C. Bernstein (Singapore) Private Limited and Sanford C. Bernstein Japan KK（サングフアーニ・C・バーニ斯ロー株式会社). All rights reserved. The trademarks and service marks contained herein are the property of their respective owners. Any unauthorized use or disclosure is strictly prohibited. The entities noted herein may pursue legal action if the unauthorized use results in any defamation and/or reputational risk to the entities noted herein and research published under the Bernstein and Autonomous brands.