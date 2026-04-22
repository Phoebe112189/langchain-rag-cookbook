# China Internet

# China Internet: The strategic implications of AI model architecture

![](images/c9ec4fd194de50d1e444f0d3586fcea375fef482e1d86952dc0b02a7982c2dee.jpg)

Robin Zhu

+852 2123 2659

robin.zhu@bernsteinsg.com

![](images/45205cdaeacb8077ae1ac49a7faf35e1b3adeee0e9f034f92a4e8c09358efb67.jpg)

Charles Gou

+852 2123 2618

charles.gou@bernsteinsg.com

![](images/f5574928a81b56a6262dc9dca229082e8adc0c25f05fab565b9dc2659a1d7ab9.jpg)

Min-Joo Kang

+852 2123 2644

minjoo.kang@bernsteinsg.com

Strategic choices drive AI model architecture. AI development and costs continue to dominate investor discussions across our China Internet coverage. This note is intended as a low-jargon discussion on the model design choices of China's top AI labs, and what they reveal about strategic positioning and go-to-market.

A brief primer on AI model architectures, KV cache use, RL. Global AI model developers have increasingly adopted MoE architectures in recent years, where only small sections of parameters in a large model are activated per token - depending on specialisation on different vertical domains, languages, or skill sets. The key values (KV) cache meanwhile represents a key feature of AI models which supports reduced memory usage and faster inference. Reinforcement learning serves as a key input into inference performance, and the types of responses considered preferable.

Choices along the cost vs. performance spectrum. Across the top Chinese AI labs, Minimax stands out for offering a smaller model optimised for low active parameter scale per token, reinforcement learning frameworks that prioritise agentic tool use, while the company's pricing strategy incentivises high KV cache usage. Zhipu's GLM5 model is larger and benchmarks better on general reasoning, coding capabilities, and hallucination control... but comes with higher token costs. Owen's strategy has been to offer a broad range of models aimed at maximising capture of AI compute demand.

Thoughts on the adoption curve. Year to date, the M2.5 model's optimisation for low cost agentic use has made it one of the most popular models used to support OpenClaw. Z.ai's focus on leading edge reasoning capabilities and reliability aligns well with the company's more academic background, and focus on enterprise use cases where reliability is key. Thinking from the perspective of early adopter cohorts and growth S-curves, heavy use among power users and enterprises strikes us as less vulnerable to a "trough of disillusionment" moment than viral consumer OpenClaw adoption.

Competition, and model commoditisation. Over long time horizons, our bias is that market positions built around general reasoning strength and reliability, and specialist task completion will prove more durable, while the "low-cost agentic back-end" corner of the market becomes more crowded with competition from both Chinese devs (including the independent AI labs but also the Internet platforms seeking to develop consumer use cases), and flash-style models from the global leaders. Minimax's pivot to leading edge reasoning capabilities for M3 struck us as notable... and necessary.

Is $20 - 30\%$ training cost growth going to be enough? Alibaba, Tencent, and Baidu all announced price hikes in their respective AI cloud units, while Al server rental quotes from independent compute suppliers have pointed in the same direction. Alibaba management hinted that ongoing market tightness could support further price hikes this year. In contrast, we expect the Al labs to be price takers to a large extent... and expect higher compute costs to influence inference margins and training cost growth.

BERNSTEIN TICKER TABLE   

<table><tr><td></td><td></td><td colspan="2">26 Mar</td><td colspan="2">TTM</td><td colspan="4">Adjusted EPS</td><td colspan="3">Adjusted P/E (x)</td></tr><tr><td></td><td></td><td colspan="2">2026</td><td colspan="2"></td><td colspan="4"></td><td colspan="3"></td></tr><tr><td></td><td></td><td colspan="2">Closing</td><td colspan="2">Rel.</td><td colspan="4"></td><td colspan="3"></td></tr><tr><td>Ticker</td><td>Rating</td><td>Cur</td><td>Price</td><td>Target</td><td>Perf.</td><td>Cur</td><td>2025A</td><td>2026E</td><td>2027E</td><td>2025A</td><td>2026E</td><td>2027E</td></tr><tr><td>700.HK (Tencent)</td><td>O</td><td>HKD</td><td>495.60</td><td>790.00</td><td>(27.4)%</td><td>CNY</td><td>28.09</td><td>30.62</td><td>35.07</td><td>15.6</td><td>14.3</td><td>12.5</td></tr><tr><td>BABA (Alibaba)</td><td>O</td><td>USD</td><td>125.41</td><td>180.00</td><td>(16.3)%</td><td>CNY</td><td>65.41</td><td>30.96</td><td>51.16</td><td>13.3</td><td>28.0</td><td>16.9</td></tr><tr><td>9988.HK (Alibaba)</td><td>O</td><td>HKD</td><td>123.00</td><td>176.00</td><td>(29.4)%</td><td>HKD</td><td>8.40</td><td>4.18</td><td>6.90</td><td>12.9</td><td>26.0</td><td>15.7</td></tr><tr><td>ASIAX</td><td></td><td></td><td>1,652.45</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>SPX</td><td></td><td></td><td>6,368.85</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

O - Outperform, M - Market-Perform, U - Underperform, NR - Not Rated, CS - Coverage Suspended   
Source: Bloomberg, Bernstein estimates and analysis.

# INVESTMENT IMPLICATIONS

AI development and costs continue to dominate investor discussions across our China Internet coverage. In this note we've outlined some observations about differences in AI model architecture choices across the leading Chinese AI labs, and what these choices say about developer market positioning and competitive strategy. While Minimax's recent (M2+) model releases have been optimised for low-cost agentic tool use, Zai's GLM5 model was much more focused on general reasoning capabilities, and hallucination control. Alibaba's strategy for its Qwen family of models meanwhile has been to offer a broad range of models across model sizes and modalities... to capture as broad of a range of compute use cases as possible, for the purposes of driving demand for MaaS and broader compute demand.

Over long time horizons, we expect leading edge general reasoning and specialised task completion capabilities to represent more defensive competitive positions than a low-cost, "good enough" agentic AI backbone... unless the latter is embedded within a large consumer-facing ecosystem. For the latter, our bias remains that most consumers care more about "getting stuff done" efficiently and cheaply than necessarily differentiating between underlying reasoning capabilities.

To date, the top Chinese AI labs have done a good job keeping pace with the global SOTA, albeit with help from development techniques like distillation. As agentic workflows become more complex, and task completion horizons lengthen, the possibility that the latter becomes less effective will be important to monitor. Nearer-term, we'd expect the rising cost of compute (e.g. see Alicloud and Tencent price hikes) to support hyperscaler growth - but serve as a source of training and inference cost pressure for AI labs like Minimax and Z.ai. The 25-30% training cost growth that investors seem to contemplate for these stocks strikes us as being too low in an environment of rising compute costs.

# VALUATION COMPS TABLE

EXHIBIT 1: Asian Internet valuation comparison   

<table><tr><td rowspan="2"></td><td rowspan="2">Rating</td><td rowspan="2">Price target</td><td rowspan="2">Last price</td><td rowspan="2">Cmcy</td><td rowspan="2">Market cap (US$mn)</td><td colspan="3">PE</td><td colspan="3">EV/sales</td></tr><tr><td>2025E</td><td>2026E</td><td>2027E</td><td>2025E</td><td>2026E</td><td>2027E</td></tr><tr><td colspan="12">China Internet coverage</td></tr><tr><td>Tencent</td><td>O</td><td>790</td><td>492.80</td><td>HKD</td><td>574,188</td><td>16.2x</td><td>14.2x</td><td>12.4x</td><td>5.6x</td><td>4.8x</td><td>4.2x</td></tr><tr><td>PDD</td><td>M</td><td>132</td><td>100.62</td><td>USD</td><td>142,845</td><td>10.0x</td><td>8.7x</td><td>7.9x</td><td>1.5x</td><td>1.1x</td><td>0.7x</td></tr><tr><td>Meituan</td><td>M</td><td>85</td><td>90.10</td><td>HKD</td><td>71,044</td><td>n.a.</td><td>n.a.</td><td>25.8x</td><td>1.1x</td><td>1.1x</td><td>0.9x</td></tr><tr><td>NetEase</td><td>O</td><td>150</td><td>109.94</td><td>USD</td><td>69,614</td><td>13.6x</td><td>12.2x</td><td>11.1x</td><td>3.2x</td><td>2.9x</td><td>2.7x</td></tr><tr><td>Boss Zhipin</td><td>M</td><td>16.5</td><td>13.55</td><td>USD</td><td>6,532</td><td>12.4x</td><td>10.9x</td><td>9.0x</td><td>3.1x</td><td>2.5x</td><td>1.8x</td></tr><tr><td>JD</td><td>O</td><td>34</td><td>29.18</td><td>USD</td><td>42,407</td><td>11.6x</td><td>10.8x</td><td>7.7x</td><td>0.2x</td><td>0.2x</td><td>0.2x</td></tr><tr><td>Alibaba</td><td>O</td><td>180</td><td>125.41</td><td>USD</td><td>299,405</td><td>13.4x</td><td>27.2x</td><td>16.8x</td><td>2.1x</td><td>1.9x</td><td>1.8x</td></tr><tr><td colspan="12">China Internet other</td></tr><tr><td>Kuaishou</td><td></td><td></td><td>46.36</td><td>HKD</td><td>25,762</td><td>8.7x</td><td>8.3x</td><td>7.9x</td><td>1.0x</td><td>1.0x</td><td>0.9x</td></tr><tr><td>Bilibili</td><td></td><td></td><td>22.68</td><td>USD</td><td>9,576</td><td>27.2x</td><td>23.4x</td><td>17.9x</td><td>1.7x</td><td>1.5x</td><td>1.4x</td></tr><tr><td>Baidu</td><td></td><td></td><td>109.91</td><td>USD</td><td>37,397</td><td>14.6x</td><td>13.4x</td><td>11.5x</td><td>1.1x</td><td>1.1x</td><td>1.0x</td></tr><tr><td>VIPshop</td><td></td><td></td><td>16.18</td><td>USD</td><td>9,009</td><td>6.7x</td><td>6.5x</td><td>6.1x</td><td>0.4x</td><td>0.4x</td><td>0.4x</td></tr><tr><td>Tencent Music</td><td></td><td></td><td>9.49</td><td>USD</td><td>14,699</td><td>10.2x</td><td>9.9x</td><td>8.8x</td><td>2.1x</td><td>2.0x</td><td>1.8x</td></tr><tr><td>Trip.com</td><td></td><td></td><td>50.22</td><td>USD</td><td>32,824</td><td>7.7x</td><td>12.5x</td><td>11.0x</td><td>2.9x</td><td>2.6x</td><td>2.3x</td></tr><tr><td>KE Holdings</td><td></td><td></td><td>15.32</td><td>USD</td><td>18,059</td><td>22.6x</td><td>20.2x</td><td>17.2x</td><td>1.0x</td><td>1.1x</td><td>1.0x</td></tr><tr><td colspan="12">Asian Internet</td></tr><tr><td>Naver</td><td>O</td><td>340,000</td><td>209,500</td><td>KRW</td><td>21,843</td><td>16.9x</td><td>14.2x</td><td>12.5x</td><td>2.3x</td><td>2.0x</td><td>1.7x</td></tr><tr><td>Kakao</td><td>O</td><td>80,000</td><td>47,900</td><td>KRW</td><td>14,097</td><td>41.4x</td><td>31.7x</td><td>25.9x</td><td>2.1x</td><td>1.8x</td><td>1.5x</td></tr><tr><td>Hybe</td><td>O</td><td>500,000</td><td>299,000</td><td>KRW</td><td>8,560</td><td>n.a.</td><td>25.0x</td><td>25.1x</td><td>4.6x</td><td>3.0x</td><td>2.5x</td></tr><tr><td>Coupang</td><td>U</td><td>17</td><td>18.37</td><td>USD</td><td>33,584</td><td>185.3x</td><td>106.9x</td><td>38.9x</td><td>0.9x</td><td>0.8x</td><td>0.7x</td></tr><tr><td>Sea Ltd.</td><td></td><td></td><td>79.86</td><td>USD</td><td>47,279</td><td>22.3x</td><td>21.5x</td><td>16.2x</td><td>1.8x</td><td>1.4x</td><td>1.1x</td></tr><tr><td>Grab</td><td></td><td></td><td>3.71</td><td>USD</td><td>15,213</td><td>95.1x</td><td>38.6x</td><td>24.1x</td><td>3.1x</td><td>2.6x</td><td>2.1x</td></tr><tr><td colspan="12">US Internet</td></tr><tr><td>Amazon</td><td></td><td></td><td>207.54</td><td>USD</td><td>2,227,925</td><td>23.7x</td><td>22.7x</td><td>19.1x</td><td>3.2x</td><td>2.8x</td><td>2.5x</td></tr><tr><td>Alphabet</td><td></td><td></td><td>280.92</td><td>USD</td><td>3,397,235</td><td>25.8x</td><td>23.0x</td><td>20.0x</td><td>9.8x</td><td>8.2x</td><td>7.0x</td></tr><tr><td>Meta</td><td></td><td></td><td>547.54</td><td>USD</td><td>1,385,471</td><td>18.0x</td><td>16.9x</td><td>14.5x</td><td>7.0x</td><td>5.5x</td><td>4.7x</td></tr><tr><td>Netflix</td><td></td><td></td><td>93.32</td><td>USD</td><td>394,012</td><td>36.5x</td><td>29.6x</td><td>24.5x</td><td>8.9x</td><td>7.9x</td><td>7.0x</td></tr><tr><td>Uber</td><td></td><td></td><td>70.55</td><td>USD</td><td>144,130</td><td>28.3x</td><td>20.8x</td><td>16.1x</td><td>2.9x</td><td>2.6x</td><td>2.2x</td></tr><tr><td>Spotify</td><td></td><td></td><td>478.18</td><td>USD</td><td>98,425</td><td>58.0x</td><td>31.6x</td><td>25.7x</td><td>4.4x</td><td>4.0x</td><td>3.5x</td></tr><tr><td>DoorDash</td><td></td><td></td><td>151.96</td><td>USD</td><td>66,015</td><td>29.9x</td><td>27.6x</td><td>20.8x</td><td>4.6x</td><td>3.5x</td><td>2.9x</td></tr></table>

Pricing date March 23, 2026. The valuation multiples of our China and Asian Internet coverage are based on Bernstein estimates; the other companies shown reflect Bloomberg consensus estimates.   
Source: Corporate reports, Bloomberg, Bernstein estimates and analysis.

# DETAILS

# A PRIMER ON MODEL AI ARCHITECTURE... AND STRATEGIC IMPLICATIONS

Research on AI development has dominated our research bandwidth year to date. Our discussions with investors have continued to focus heavily on the strategic implications of OpenClaw adoption on our large cap coverage (e.g. Tencent, Alibaba), and the growth of AI model companies like Minimax and Z.ai. A common thread in these conversations though has been a tendency for investors to treat "AI models" as monolithic products... and treat OpenRouter data almost like Sensor Tower, as the arbiter of top-line traction. This note is intended as a basic, low-jargon primer of AI models, focused on key aspects which drive reasoning performance - but also reflect strategic choices made by their developers, and influence the types of users and workflows they tend to attract.

# Bigger is usually better... but there are trade-offs

At a high level, frontier AI models are next-token predictors that are trained on large training datasets, which try to predict the most optimal responses to user prompts. Frontier AI models have mainly scaled over time by adding (1) parameter count; (2) adding experts in sparse Mixture-of-Experts (MoE) architectures; and (3) post-training via techniques like supervised fine-tuning (SFT) and especially reinforcement learning (RL). In the last few years, the leading frontier models have increasingly gravitated towards sparse Mixture-of-Experts (MoE) architectures (see Exhibit 2). These models have tended to have very high parameter counts, but a router only activates a subset of parameters (experts) at a time, based on specialisation on different vertical domains, languages, or skill sets. Compared with dense models where all of the parameters of the model are activated for all tokens, MoE models offer cheaper inference (inference cost correlates directionally with parameters activated, experts can be added without being activated for every token) and greater specialisation.

Exhibit 3 shows the parameter counts of Qwen, Minimax, and Zai models published since the beginning of 2024, while Exhibit 3 shows the active parameters per token count for each model. Comparing the three sets of models, it becomes immediately obvious that Minimax has consistently had the smallest models, but also a much lower active parameter count per token. The latest M2.5 model for example has 230bn parameters but 10bn active at any given time. Zai has the largest frontier model at the moment, with c. 744bn total parameters and 40bn active per token... which means each token is passed through roughly four times as many parameter nodes, contributing to higher compute costs.

At a high level, Minimax's smaller models prioritise efficiency and lower running costs while maintaining competitive reasoning capabilities. Z.ai's much higher active parameter counts contribute to superior general reasoning, longer agentic task completion horizons, and lower hallucination rates... at the cost of higher inference costs per token.

# The KV cache, and what pricing strategies tell us

The Key Value (KV) cache is a form of short-term memory within AI models which stores tokens and instructions in preparation for repeated use during inference. Commonly stored data includes hidden instructions attached to the beginning of each user prompt (e.g. prefix caching), and vectors built based on the prior input context (such as conversation history in a thread). When a new prompt is inputted it's examined for matches with pre-existing KV segments so they can be re-used. In practice, for example, as users ask follow-up questions in a conversation thread, KV caching allows prior conversation to be reused without needing to be re-calculated, while fresh tokens added on top are processed.

Exhibit 4 highlights a very basic schematic for how KV caching works in practice. Rather than go into fine technical detail on how KV caching works in practice, we think it's interesting to highlight Minimax's pricing strategy - offering \(0.03 per million tokens (MTok) for prompt cache reads, 90% cheaper compared with \)0.30/MTok for input tokens and $1.2/MTok for output tokens (see Exhibit 5). Apart from lower inference costs, making use of caching also helps to improve time-to-first-token (TTFT), an important measure of response latency. To contrast, Z.ai's GLM5 model charges for cache read tokens at the standard input token price of RMB4/MTok (c. \)0.60/MTok). Exhibit 6 and Exhibit 7 show OpenRouter data on cache hit rates across various providers for Minimax M2.5 and Z.ai GLM5. Ignoring outliers which report zero, the former currently has a c. 70% median cache hit rate, compared with the latter on c. 40%.

At the risk of simplification, Minimax's M2.5 model is a smaller model with fewer total parameters and active parameters per token. Meanwhile, the existence of an explicit discount for cache read tokens, use of its Forge RL framework optimised for agentic task completion underscores Minimax's position of its frontier model as one focused on supporting low-cost agentic AI inference... while offering competitive reasoning. Z.ai's much larger GLM5 model meanwhile optimises for superior (at least

domestically) general reasoning performance and reliability.

# Implications for AI adoption and competitive positioning

These design choices have important implications for the types of customers and workloads Minimax and Z.ai will attract, and relative positioning as the agentic AI adoption curve ramps. Minimax's efficiency and cost orientation explains its popularity as a low-cost enabler of OpenClaw instances, for example, while Z.ai's aim to be the best-in-class domestic reasoning model aligns with management's more academic backgrounds (e.g. Tsinghua University), and stated aspiration to follow in Anthropic's footsteps. The fact Z.ai has a much larger team and likely spent something like $80 - 90\%$ more on R&D in the 2023-2025 timeframe similarly feels like a reflection of the strategic preferences of the pair.

In the immediate future while agentic AI unlocks new use cases, and the adoption curve for AI services continues to ramp, we'd expect "the world is a big place" to remain a safe assumption. Both companies tell us they are compute-constrained, with demand significantly outstripping supply. On a relative basis, we'd expect Minimax's positioning as the preferred model for cheap, moderate complexity agentic workloads means it will continue to be well positioned for the ongoing explosion of interest in OpenClaw-based agents. GLM5's greater focus on general reasoning mirrors the company's focus on larger enterprise clients... and lesser prominence on OpenRouter which tends to skew towards smaller developers.

We expect agentic AI adoption to continue to be driven by a mix of viral consumer success a la OpenClaw, heavy use among power users (e.g. investors), and enterprises who have a competitive need to work out how to leverage the new technology. On the flip side, the explosion of interest in OpenClaw may already be showing signs of slowing. We do worry that far more consumers can be convinced to try the new tech, and part ways with a trivial amount of money to pay for tokens... than the population of knowledge workers who can generate a real return on said token costs.

# The next frontier: safety and reliability, collaborative agents, agentic thinking?

The entire AI space continues to evolve rapidly, and our base case is that frontier advances mean some of the detail in this note are obsoleted relatively quickly (though some higher-level patterns and frameworks should endure). Agentic AI orchestration has come to dominate our discussions with coverage companies and industry contacts. On the flip side, it's felt notable to us that daily usage of AI apps like Doubao and Owen has remained in the mid-single-digit activations per day per DAU (Owen has skewed lower, likely reflecting the influx of low-engagement users post CNY bubble tea promotions). A Bytedance exec we recently spoke with interestingly acknowledged that Doubao was a multi-modal tool as much as a serious attempt at disrupting the top of the Internet funnel.

Potential answers we've heard to the "where next" question on the application side have included one-to-many agent clusters, where the human user orchestrates the work of a group of agents, many-to-many agent networks which help to coordinate workflows and information retrieval across groups of human workers in an enterprise environment, and orchestration across multiple application platforms and information layers. Safety and permissioning uniformly remained key topics of focus which should help to resolve common concerns about OpenClaw type technology which should then help to unleash adoption (beyond early adopters experimenting on burner phones).

In the model layer, recently departed Qwen head Justin Lin recently commented on the notion of agentic thinking, whereby models go from being optimised for either long chain-of-thought reasoning or reliable long-horizon task completion to whether (to quote Lin) "can the model think in a way that sustains effective action". Pursuit of this goal would have important implications on training infrastructure environments and RL frameworks... which we hope to elaborate on in future research.

# Interesting data points on the comoditisation debate

On the model specialisation versus commoditisation debate, a senior industry exec we recently spoke with noted the importance of specialised over generalist models for dedicated domain-specific tasks. More broadly our bias is that the market opportunity for bleeding-edge agentic capabilities will remain significant. The concept of "second place is death" takes on added weight in lights of recent geopolitical developments...

On the consumer end of the market, media reports pointing to iOS 27 allowing users to choose a variety of models point to a potentially important fork in the road. Our bias remains that "getting stuff done" reliably and quickly (and cheaply... measured in tokens consumed) matters more for a fairly wide range of consumer use cases than underlying model differentiation. For the Internet platforms we cover, the development of AI tools to allow users to retrieve information and orchestrate more complex tasks has become a focal point, though the extent to which such behaviour is additive versus a replacement of existing

behaviour will likely continue to be debated.

EXHIBIT 2: In recent years leading edge models have increasingly gravitated towards sparse mixture-of-expert (MoE) architectures where only a few experts are active per token   
Dense vs. sparse (Mixture-of-experts) models   
![](images/c2e104af59c3857103816899ee1b50dba26130f4dc55c48518c7dc5fe0883125.jpg)  
Source: Corporate reports and Bernstein analysis.

EXHIBIT 3: Both Z.ai's GLM and Alibaba's Qwen models have moved towards larger parameter counts over time, while Minimax's M2 and subsequent models have maintained the lowest active parameter count per token   
Minimax vs. Z.ai vs. Qwen models parameters by generation   
![](images/6496ecff5a692ecca166bce254b066a08d443ef9fd04da3518eb479f4b032be8.jpg)  
Source: Corporate reports, Bernstein estimates and analysis.

EXHIBIT 4: Architectural choices like parameter and active parameter scale, and use of the KV cache reflect the strategic priorities of the developer, and positioning along a cost-performance frontier   
Indicative LLM reasoning and KV cache usage   
![](images/b0f446fa769369aa5da3f20bf91dc2c93f031c31e4a6e9a514ce0913d3c1c7c9.jpg)  
Source: Corporate reports and Bernstein analysis.

EXHIBIT 5: Token pricing can also reveal interesting information on AI labs want to position in the market, for example see Minimax encouraging cache use via a lower pricing tier for cache read and write tokens   
![](images/c6b25e317f1db39f8dacc5472d67400dc75bbc02fc8b82aeb5796559053b140e.jpg)  
Source: Corporate reports and Bernstein analysis.

EXHIBIT 6: Accordingly, it's probably not a surprise to see far higher cache hit rates for Minimax M2.5...   
EXHIBIT 7: ...versus Z.ai's GLM5, which is a much larger model optimised for general reasoning   
Minimax-M2.5 cache hit rates   
![](images/67783a8f6a363046d28b317a9330dea0420ea9444a40a4201ddb7caa8e66c241.jpg)  
Source: Openrouter and Bernstein analysis.

GLM-5 cache hit rates   
![](images/e536b2b89d43c906b94d5193c90f2b93655d31ade8cb1f4f8a9ae0e7af24e8de.jpg)  
Source: Openrouter and Bernstein analysis.

# MODEL INTELLIGENCE STRIKES US AS A STRONGER MOAT LONGER TERM

Over much longer time horizons, our bias is that market positions built around general reasoning strength and reliability will prove more durable. Using Artificial Analysis benchmarking as a shorthand, Zai's GLM5 model was the clear leader across the wave of model releases from early 2026, measured on overall intelligence, coding capabilities, and hallucination rates (see Exhibit 8 and Exhibit 9). Minimax's M2.7 model has since gotten closer to GLM5 performance levels, underscoring the speed at which things are moving at the moment.

On a global basis, chasing the leading edge pits Z.ai against the likes of OpenAI and Anthropic... which have access to significantly greater resources measured in terms of both compute and financial reserves. The company's inclusion on the Department of Commerce Entity List is probably a badge of honour of sorts... but does place practical constraints on the company's ability to expand in the US market - and possibly other developed markets.

Competitively, we'd expect the "low-cost agentic back-end" positioning to become more crowded over time, both from rival Chinese model makers, and the global leaders publishing flash-style editions of frontier models to reduce customer leakage to cheaper rivals. The fact Stepfun 3.5-Flash was able to leap from relatively humble starting point to being close to the Chinese frontier has been eye-opening for us. Xiaomi's ability to reach a similar level has also been interesting to watch (see Exhibit 10). Right now it's notable that all of the top three most used models for OpenClaw are from Chinese developers (see Exhibit 11 and Exhibit 12).

The fact In the context of Anthropic's published accusations against Chinese distillation efforts, it's probably worth noting that 230bn parameters and 10bn active parameters per token falls into "typical" territory for student models distilled from larger frontier parents. Over very long time horizons, as agentic task horizons lengthen, smaller student models typically lose more ground to frontier teachers, and matching global state-of-the-art (SOTA) performance increasingly requires larger or more carefully distilled models.

Minimax's stated intentions for its upcoming M3 model to focus more on leading edge reasoning capabilities has been interesting to note... and potentially brings the pair of listed AI labs closer competitively, while likely costing more from a training cost standpoint. The latter is worth considering also in the context of rising server rental costs both domestically and overseas.

EXHIBIT 8: Comparing models released earlier this year, GLM-5 has superior coding performance...   
![](images/a6e53f942ec8fb279dc6a2e2ec5bb64935c97f6c2a10ffc574b3c7b34a1021f3.jpg)  
Source: Artificial Analysis and Bernstein analysis.

EXHIBIT 9: ...and looks better on hallucination performance, measured on the basis of Artificial Analysis benchmarks   
![](images/0fb59c3656f1853a9283821aa0df72b9587391608eb5077f192e61e7181cf07a.jpg)  
Source: Artificial Analysis and Bernstein analysis.

EXHIBIT 10: The fact Xiaomi and Stepfun have been able to get close to the Chinese intelligence frontier has been eye-opening for us... this has interesting implications for others current considered "laggards"   
![](images/416a7881f449446c2fffbbca48ea0c2cd277be1712b9a5ef5074b19a61958134.jpg)  
Source: Artificial Analysis and Bernstein analysis.

EXHIBIT 11: Low token costs have been an important calling card for all of the Chinese AI models developers as they've chased the global SOTA   
![](images/2e9a5b0d12a3f7909cdf0f5c6273f0de421940e56c56b5e36835a4a927fca898.jpg)  
Source: Corporate reports and Bernstein analysis.

EXHIBIT 12: Optimised for low-cost agentic tool use, it's no surprise that Minimax M2.5 and other Chinese models have ranked among the most used models for OpenClaw   
![](images/669068ca05dc4db6d42f734131e47bb5a10a69e6640edc0bc3b35e0aa421ba2b.jpg)  
Source: Openrouter and Bernstein analysis.

# OWEN, AND ALICLOUD'S PLATFORM APPROACH

Compared with the two listed independent AI labs, we'd previously noted the cost reduction achieved with the latest Qwen 3.5 model, in contrast with most peers becoming more expensive as reasoning capabilities have improved (see Exhibit 13). More broadly as China's leading hyperscaler, Alibaba's Qwen strategy focuses more on offering a family of models across different model sizes and modalities - including tiny on-device models, medium sized models for enterprise deployment, large models for general reasoning, and agentic AI services focused on different specialisations (see Exhibit 14). Compared with Minimax and Z.ai, Qwen's broader scope reflects Alibaba's far greater resources, but also reflects the company's strategy to capturing as broad of a spectrum of AI compute demand as possible... both internally across the Alibaba suite of consumer-facing transactional ecosystems, and external enterprise customers.

In addition to its own models Alicloud also distributes models like Minimax M2.5 and GLM5 via its coding plan - though in our experience allocations have been scarce (likely reflecting compute constraints), and actually signing up to one has been more difficult than it sounds. The fact Qwen is developed and served on Alicloud should mean it enjoys some structural cost and infrastructure optimisation advantages compared with independent labs which rely heavily on leased compute - including from Alicloud. Our recent conversations with the latter generally reaffirmed our bias that they were price takers for the most part in an environment where prices for cloud compute have risen more or less across the board. In contrast, it seems reasonable to assume that Qwen gets preferential treatment on compute allocations and cost.

Competitively over very long time horizons, we'd be surprised if the market for "good enough" AI compute in China (e.g. excluding a few exceptional leading edge AI models) didn't turn into the time of industry where the existence of multiple competitors willing to trade margins for market share means margins are structurally depressed. In such an environment, we'd expect incumbent businesses with established consumer traction and enterprise sales networks to have access to a wider range of enterprise pathways to fare better. Alibaba's recent formation of its Alibaba Token Hub business group likely signals tighter future integration between model and application development going forward.

EXHIBIT 13: Qwen 3.5 stands out as being the only model across the Chinese peer group that's become cheaper to run while getting more intelligent   
Intelligence vs. Cost   
![](images/9a04517ad5ccdac6b8bf828149c4baf33a5d236850d6d1bf76b977606e79ce23.jpg)  
Data as of March 20, 2026.   
Source: Artificial Analysis and Bernstein analysis.

# EXHIBIT 14: Compared with Al labs like Minimax and Z.ai, Alibaba's Qwen strategy revolves around offering a broad range of models, aimed at capturing as broad of a range of compute needs as possible

Alibaba Qwen family of models   

<table><tr><td rowspan="2">Large foundation model</td><td rowspan="2">QwenApr 2023Qwen-72BDec 2023Qwen2.5-72BJun 2024Qwen3-Next-80B Sep 2025Qwen3-Max-InstructSep 2025Qwen3.5-397BFeb 2026</td><td>Coding</td><td>Qwen3-CoderJul 2025Qwen3-Coder-NextFeb 2026</td><td>Long context</td><td>Qwen2.5-1M Apr 2025Qwen3-1M Aug 2025</td></tr><tr><td>Vision-language model</td><td>Qwen-VLAug 2023Qwen2.5-VLJan 2025Qwen3-VLSep 2025Qwen-VL-MaxJan 2024</td><td>Multimodal</td><td>Qwen2.5-OmniApr 2025Qwen3-OmniSep 2025</td></tr><tr><td>Medium foundation model</td><td>Qwen-7BAug 2023Qwen-PlusApr 2025Qwen3.5-35BFeb 2026</td><td>Video generation</td><td>Qwen-VideoJan 2024Qwen2.5-VideoJan 2025Wan2.1Feb 2025Wan2.2Jul 2025Wan2.6Dec 2025</td><td>Translation</td><td>Macro MTOct 2024Qwen-MTJuly 2025Qwen3-LiveTranslateSep 2025</td></tr><tr><td rowspan="2">Small foundation model</td><td rowspan="2">Qwen-1.8BDec 2023Qwen-FlashJul 2025Qwen3.5-9BFeb 2026</td><td></td><td></td><td></td><td></td></tr><tr><td></td><td>Dec 2025</td><td>GUI agent</td><td>GUI-OwlAug 2025Mobile-Agent-v3Aug 2025GUI-Owl-1.5Feb 2026Mobile-Agent-v3.5Feb 2026</td></tr><tr><td rowspan="2">Reasoning研纪要和海外投研</td><td rowspan="2">QwQ-32BMar 2025QVQ-MaxMar 2025Qwen3-Max-ThinkingJan 2026</td><td>Image model</td><td>Qwen-ImageAug 2025Qwen-Image-EditAug 2025</td><td>Audio-language</td><td>Qwen-AudioDec 2023Fun-ASRSep 2025Fun-CosyVoiceSep 2025</td></tr><tr><td>Music generation</td><td>InspireMusicFeb 2025</td><td>Speech</td><td>Qwen3-TTS-FlashSep 2025Qwen3-ASRSep 2025</td></tr></table>

Source: Corporate reports and Bernstein analysis.

# AI EXCITEMENT IS DRIVING UP COMPUTE COSTS

One of the notable recent developments in the China AI race has been the extent to which the explosion of interest in agentic AI tools - and the viral success of OpenClaw - has driven tightness in the market for AI compute. In recent weeks, Tencent, Alibaba, and Baidu all announced price hikes or reduced discounts, while our analysis of quotes from independent compute suppliers has also pointed to pricing rising since the start of the year (see Exhibit 15 and Exhibit 16). Bytedance remains conspicuous by its absence, but it was interesting to hear Alibaba management note that the price increases exceeded the cost-push impact of higher hardware prices... and that continued market tightness could potentially support further price increases down the line. In our prior modelling we had assumed gradual deflation in prevailing compute costs in 2026 - flat or better now feels like the base case.

Our discussions with the AI labs mostly supported our prior bias that they mostly remain price takers. The share prices of Minimax and Z.ai remain overwhelmingly driven by product introductions (e.g. GLM5-Turbo, Minimax M2.7) and ARR traction. But we'd expect expectations for $25 - 30\%$ R&D expense growth this year to be revised higher (see ex Exhibit 19).

# EXHIBIT 15: Alibaba, Tencent, and Baidu have all moved to raise the price of Al compute in recent weeks... Alibaba interestingly hinted that market tightness could support further price hikes ahead

<table><tr><td>Company</td><td>Price changes</td></tr><tr><td>Alibaba</td><td>5-34% price increase on AI computing products using Zhenwu 810E and similar chips30% price increase for CPFS / AI parallel file storage.</td></tr><tr><td>Tencent</td><td>4-5x unit token price increases for Hunyuan series modelsEnd of free public beta for GLM-5, Minimax-M2.5, and Kimi-K2.5</td></tr><tr><td>Baidu</td><td>5-30% price increase on AI computing power-related products and services30% price increase for parallel file storage / archive storage services</td></tr></table>

Source: Corporate reports and Bernstein analysis.

# EXHIBIT 16: Online quotes from third-party compute providers have also pointed to rising prices in recent months

![](images/f18e31940b4b445216f858d24616d068fe612e787723d9e156ec40f6c950820c.jpg)  
Source: Douyin, Bernstein estimates and analysis.

# EXHIBIT 17: To date we think Alicloud reporting has pointed to solid conversion of capex dollars to incremental revenue

<table><tr><td rowspan="2">RMB mn</td><td rowspan="2">Q1FY3/25</td><td rowspan="2">Q2FY3/25</td><td rowspan="2">Q3FY3/25</td><td rowspan="2">Q4FY3/25</td><td rowspan="2">Q1FY3/26</td><td rowspan="2">Q2FY3/26</td><td rowspan="2">Q3FY3/26</td><td>Est. FY3/26</td><td>Est. FY3/27</td><td>Est. FY3/27</td><td>Est. FY3/27</td></tr><tr><td>Q4FY3/26</td><td>Q1FY3/27</td><td>Q2FY3/27</td><td>Q3FY3/27</td></tr><tr><td>Alicloud revenue - reported</td><td>26,549</td><td>29,610</td><td>31,742</td><td>30,127</td><td>33,398</td><td>39,824</td><td>43,284</td><td>43,068</td><td>48,461</td><td>57,247</td><td>61,386</td></tr><tr><td>Growth YoY</td><td>5.9%</td><td>7.1%</td><td>13.1%</td><td>17.7%</td><td>25.8%</td><td>34.5%</td><td>36.4%</td><td>43.0%</td><td>45.1%</td><td>43.8%</td><td>41.8%</td></tr><tr><td colspan="12">Revenue breakdowns</td></tr><tr><td>Alicloud internal revenue</td><td>6,627</td><td>7,391</td><td>7,924</td><td>7,520</td><td>8,337</td><td>11,162</td><td>11,037</td><td>10,679</td><td>12,005</td><td>15,962</td><td>15,563</td></tr><tr><td>Growth YoY</td><td>5.9%</td><td>7.1%</td><td>13.1%</td><td>17.7%</td><td>25.8%</td><td>51.0%</td><td>39.3%</td><td>42.0%</td><td>44.0%</td><td>43.0%</td><td>41.0%</td></tr><tr><td>Alicloud external revenue</td><td>19,922</td><td>22,219</td><td>23,818</td><td>22,607</td><td>25,061</td><td>28,662</td><td>32,247</td><td>32,389</td><td>36,456</td><td>41,286</td><td>45,823</td></tr><tr><td>Assumed AI revenue share (%)</td><td>10.0%</td><td>11.0%</td><td>14.0%</td><td>17.0%</td><td>22.0%</td><td>24.0%</td><td>28.0%</td><td>35.7%</td><td>41.0%</td><td>42.5%</td><td>44.3%</td></tr><tr><td>Implied AI revenue</td><td>1,992</td><td>2,444</td><td>3,335</td><td>3,843</td><td>5,513</td><td>6,879</td><td>9,029</td><td>11,562</td><td>14,953</td><td>17,542</td><td>20,284</td></tr><tr><td>Implied non-AI revenue</td><td>17,930</td><td>19,775</td><td>20,484</td><td>18,763</td><td>19,548</td><td>21,783</td><td>23,218</td><td>20,827</td><td>21,502</td><td>23,744</td><td>25,539</td></tr><tr><td>Implied AI revenue growth</td><td>164.8%</td><td>135.6%</td><td>163.9%</td><td>150.1%</td><td>176.8%</td><td>181.5%</td><td>170.8%</td><td>200.8%</td><td>171.2%</td><td>155.0%</td><td>124.6%</td></tr><tr><td>Implied non-AI revenue growth</td><td>-0.7%</td><td>0.3%</td><td>3.5%</td><td>6.2%</td><td>9.0%</td><td>10.2%</td><td>13.3%</td><td>11.0%</td><td>10.0%</td><td>9.0%</td><td>10.0%</td></tr><tr><td colspan="12">GPU vs. revenue build</td></tr><tr><td>Assumed AI capex</td><td>-11,939</td><td>-16,977</td><td>-31,369</td><td>-23,993</td><td>-32,000</td><td>-31,428</td><td>-25,376</td><td>-30,000</td><td>-36,000</td><td>-36,000</td><td>-36,000</td></tr><tr><td>Assumed 8xH20 equivalent server cost (RMB mn)</td><td>1.20</td><td>1.20</td><td>1.20</td><td>1.20</td><td>1.20</td><td>1.20</td><td>1.20</td><td>1.20</td><td>1.40</td><td>1.40</td><td>1.30</td></tr><tr><td>Servers installed - assume 2 quarter delay</td><td>6,072</td><td>8,478</td><td>9,949</td><td>14,148</td><td>26,141</td><td>19,994</td><td>26,667</td><td>26,190</td><td>18,126</td><td>21,429</td><td>27,692</td></tr><tr><td>Cumulative servers installed</td><td>6,072</td><td>14,550</td><td>24,499</td><td>38,647</td><td>64,788</td><td>84,782</td><td>111,448</td><td>137,638</td><td>155,764</td><td>177,193</td><td>204,885</td></tr><tr><td>Implied AI revenue per server</td><td></td><td>56</td><td>45</td><td>33</td><td>28</td><td>27</td><td>27</td><td>28</td><td>32</td><td>33</td><td>33</td></tr></table>

Source: Corporate reports, Bernstein estimates and analysis.

EXHIBIT 18: The Alicloud growth strategy remains focused on maximising top-line growth while maintaining $8 - 9\%$ EBITA margins... but the implied incremental cash margins have looked respectable   

<table><tr><td rowspan="2">RMB mn</td><td rowspan="2">Q1FY3/25</td><td rowspan="2">Q2FY3/25</td><td rowspan="2">Q3FY3/25</td><td rowspan="2">Q4FY3/25</td><td rowspan="2">Q1FY3/26</td><td rowspan="2">Q2FY3/26</td><td rowspan="2">Q3FY3/26</td><td>Est. FY3/26</td><td>Est. FY3/27</td><td>Est. FY3/27</td><td>Est. FY3/27</td></tr><tr><td>Q4FY3/26</td><td>Q1FY3/27</td><td>Q2FY3/27</td><td>Q3FY3/27</td></tr><tr><td>Alicloud revenue - reported</td><td>26,549</td><td>29,610</td><td>31,742</td><td>30,127</td><td>33,398</td><td>39,824</td><td>43,284</td><td>43,068</td><td>48,461</td><td>57,247</td><td>61,386</td></tr><tr><td>Growth YoY</td><td>5.9%</td><td>7.1%</td><td>13.1%</td><td>17.7%</td><td>25.8%</td><td>34.5%</td><td>36.4%</td><td>43.0%</td><td>45.1%</td><td>43.8%</td><td>41.8%</td></tr><tr><td>Alicloud EBITA</td><td>2,337</td><td>2,661</td><td>3,138</td><td>2,420</td><td>2,954</td><td>3,604</td><td>3,911</td><td>4,162</td><td>4,788</td><td>5,587</td><td>5,980</td></tr><tr><td>% of revenue</td><td>8.8%</td><td>9.0%</td><td>9.9%</td><td>8.0%</td><td>8.8%</td><td>9.0%</td><td>9.0%</td><td>9.7%</td><td>9.9%</td><td>9.8%</td><td>9.7%</td></tr><tr><td>Incremental margin %</td><td>95.8%</td><td>63.8%</td><td>21.1%</td><td>21.8%</td><td>9.0%</td><td>9.2%</td><td>6.7%</td><td>13.5%</td><td>12.2%</td><td>11.4%</td><td>11.4%</td></tr><tr><td>Alicloud D&amp;A cost</td><td>4,126</td><td>4,766</td><td>5,201</td><td>7,167</td><td>5,891</td><td>7,183</td><td>9,660</td><td>10,342</td><td>10,835</td><td>11,473</td><td>12,298</td></tr><tr><td>Alicloud EBITDA</td><td>6,463</td><td>7,427</td><td>8,339</td><td>9,587</td><td>8,845</td><td>10,787</td><td>13,571</td><td>14,505</td><td>15,623</td><td>17,059</td><td>18,277</td></tr><tr><td>Incremental margin %</td><td>58.4%</td><td>82.9%</td><td>33.9%</td><td>73.2%</td><td>34.8%</td><td>32.9%</td><td>45.3%</td><td>38.0%</td><td>45.0%</td><td>36.0%</td><td>26.0%</td></tr><tr><td colspan="12">Capex &amp; depreciation</td></tr><tr><td>Alibaba group D&amp;A cost</td><td>-6,126</td><td>-6,766</td><td>-7,201</td><td>-9,167</td><td>-6,891</td><td>-8,183</td><td>-10,660</td><td>-11,342</td><td>-11,835</td><td>-12,473</td><td>-13,298</td></tr><tr><td>Assumed non-Alicloud D&amp;A cost</td><td>-2,000</td><td>-2,000</td><td>-2,000</td><td>-2,000</td><td>-1,000</td><td>-1,000</td><td>-1,000</td><td>-1,000</td><td>-1,000</td><td>-1,000</td><td>-1,000</td></tr><tr><td>Implied legacy Alicloud D&amp;A cost</td><td>-4,126</td><td>-4,448</td><td>-4,510</td><td>-5,945</td><td>-3,689</td><td>-4,231</td><td>-5,708</td><td>-5,408</td><td>-5,108</td><td>-4,808</td><td>-4,508</td></tr><tr><td>Alibaba capex</td><td>-11,939</td><td>-16,977</td><td>-31,369</td><td>-23,993</td><td>-32,000</td><td>-31,428</td><td>-25,376</td><td>-30,000</td><td>-36,000</td><td>-36,000</td><td>-36,000</td></tr><tr><td colspan="12">Depreciation cost waterfall</td></tr><tr><td>Assumed depreciation years</td><td></td><td>8</td><td>8</td><td>8</td><td>8</td><td>8</td><td>8</td><td>8</td><td>8</td><td>8</td><td>8</td></tr><tr><td>Q2 FY3/25</td><td></td><td>-318</td><td>-318</td><td>-318</td><td>-318</td><td>-318</td><td>-318</td><td>-318</td><td>-318</td><td>-318</td><td>-318</td></tr><tr><td>Q3 FY3/25</td><td></td><td></td><td>-373</td><td>-373</td><td>-373</td><td>-373</td><td>-373</td><td>-373</td><td>-373</td><td>-373</td><td>-373</td></tr><tr><td>Q4 FY3/25</td><td></td><td></td><td></td><td>-531</td><td>-531</td><td>-531</td><td>-531</td><td>-531</td><td>-531</td><td>-531</td><td>-531</td></tr><tr><td>Q1 FY3/26</td><td></td><td></td><td></td><td></td><td>-980</td><td>-980</td><td>-980</td><td>-980</td><td>-980</td><td>-980</td><td>-980</td></tr><tr><td>Q2 FY3/26</td><td></td><td></td><td></td><td></td><td></td><td>-750</td><td>-750</td><td>-750</td><td>-750</td><td>-750</td><td>-750</td></tr><tr><td>Q3 FY3/26</td><td></td><td></td><td></td><td></td><td></td><td></td><td>-1000</td><td>-1,000</td><td>-1,000</td><td>-1,000</td><td>-1,000</td></tr><tr><td>Q4 FY3/26</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>-982</td><td>-982</td><td>-982</td><td>-982</td></tr><tr><td>Q1 FY3/27</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>-793</td><td>-793</td><td>-793</td></tr><tr><td>Q2 FY3/27</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>-938</td><td>-938</td></tr><tr><td>Q3 FY3/27</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>-1,125</td></tr><tr><td>Q4 FY3/27</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>-1,125</td></tr></table>

Source: Corporate reports, Bernstein estimates and analysis.

EXHIBIT 19: Rising compute costs raises questions about R&D expend expectations for the AI labs... will 25-30% training cost growth be enough?   
![](images/462b7b0ccaaf760520001b479792870a4b40a89f7922b40868af6e673b33a616.jpg)  
Source: Corporate reports, Bernstein estimates and analysis.

DISCLOSURE APPENDIX

# I. REQUIRED DISCLOSURES

References to "Bernstein" or the "Firm" in these disclosures relate to the following entities: Bernstein Institutional Services LLC (April 1, 2024 onwards), Sanford C. Bernstein & Co., LLC (pre April 1, 2024), Bernstein Autonomous LLP, BSG France S.A. (April 1, 2024 onwards), Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司, Sanford C. Bernstein (Canada) Limited, Sanford C. Bernstein (India) Private Limited (SEBI registration no. INH000006378), Sanford C. Bernstein (Singapore) Private Limited, Sanford C. Bernstein Japan KK（サング�・C・バーニスロー株式会社）and analysts employed by Société Générale Africa Technologies & Services to produce Bernstein research under a Global Services Agreement in place between Bernstein and Société Générale.

Bernstein is part of a joint venture between Société Générale (SG) and AllianceBernstein, L.P. (AB). Unless specifically noted otherwise, for purposes of these disclosures, references to Bernstein's "affiliates" relate to both SG and AB and their respective affiliates.

# VALUATION METHODOLOGY

# Tencent Holdings Ltd

We value Tencent at HK$790 per share, on a 20x FY+1 (i.e. quarter 5-8) PE multiple.

# Alibaba Group Holding Ltd

We value Alibaba at US $180/HK$ 176 per share, based on our SOTP valuation for FY+1 revenues and profits in its core e-commerce and Cloud businesses.

# RISKS

# Tencent Holdings Ltd

The main downside risks associated with Tencent include macroeconomic risks (e.g. credit, retail consumption), fluctuations in user engagement with its platforms, gaming and advertising demand competition with rival internet platforms, and regulatory risks for example related to China's anti-monopoly regulations.

# Alibaba Group Holding Ltd

The main downside risks associated with our price target for Alibaba include macroeconomic risks (e.g. credit, retail consumption), fluctuations in user engagement with Taobao, Tmall, and other platforms, competition with rival internet platforms, regulatory risks – for example related to China's anti-monopoly regulations, and losses in the company's innovation initiatives & others segment.

# RATINGS DEFINITIONS, BENCHMARKS AND DISTRIBUTION

# EQUITY RATINGS DEFINITIONS

# Bernstein brand

The Bernstein brand rates stocks based on forecasts of relative performance for the next 12 months versus the S&P 500 for stocks listed on the U.S. and Canadian exchanges, versus the Bloomberg Europe Developed Markets Large and Mid Cap Price Return Index EUR (EDME) for stocks listed on the European exchanges and emerging markets exchanges outside of the Asia Pacific region, versus the Bloomberg Japan Large and Mid Cap Price Return Index USD (JPL) for stocks listed on the Japanese exchanges, and versus the Bloomberg Asia ex-Japan Large and Mid Cap Price Return Index (ASIAX) for stocks listed on the Asian (ex-Japan) exchanges -unless otherwise specified.

The Bernstein brand has three categories of ratings:

- Outperform: Stock will outpace the market index by more than 15 pp   
Market-Perform: Stock will perform in line with the market index to within $+/-15$ pp   
- Underperform: Stock will trail the performance of the market index by more than 15 pp

Coverage Suspended: Coverage of a company under the Bernstein research brand has been suspended. Ratings and price targets are suspended temporarily, are no longer current, and should therefore not be relied upon.

Not Rated: A rating assigned when the stock cannot be accurately valued, or the performance of the company accurately predicted, at the present time. The covering analyst may continue to publish research reports on the company to update investors on events and developments.

Not Covered (NC) denotes companies that are not under coverage.

Bernstein brand stock ratings are based on a 12-month time horizon.

# Autonomous brand - common stocks

The Autonomous brand rates common stocks as indicated below. As our benchmarks we use the Bloomberg Europe 500 Banks And Financial Services Index (BEBANKS) and Bloomberg Europe Dev Mkt Financials Large and Mid Cap Price Ret Index EUR (EDMFI) index for developed European banks and Payments, the Bloomberg Europe 500 Insurance Index (BEINSUR) for European insurers, the S&P 500 and S&P Financials for US banks and Payments coverage, S5LIFE for US Insurance, the S&P Insurance Select Industry (SPSIINS) for US Non-Life Insurers coverage, and the Bloomberg Emerging Markets Financials Large, Mid and Small Cap Price Return Index (EMLSF) for emerging market banks and insurers and Payments. Ratings are stated relative to the sector (not the market).

The Autonomous brand has three categories of common stock ratings:

- Outperform (OP): Stock will outpace the relevant index by more than 10 pp   
- Neutral (N): Stock will perform in line with the market index to within $+/-10$ pp   
- Underperform (UP): Stock will trail the performance of the relevant index by more than 10 pp

Coverage Suspended: Coverage of a company under the Autonomous research brand has been suspended. Ratings and price targets are suspended temporarily, are no longer current, and should therefore not be relied upon.

Not Rated: A rating assigned when the stock cannot be accurately valued, or the performance of the company accurately predicted at the present time. The covering analyst may continue to publish research reports on the company to update investors on events and developments.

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

* These figures represent the percentage of companies within each equity rating category for which affiliates of Bernstein have provided investment banking services within the previous 12 months. As of December 31, 2025. All figures are updated quarterly.

# PRICE CHARTS / RATINGS AND PRICE TARGET HISTORY

![](images/37c3a7a968bc57729efc61c752326861b5a8a474887f302430cd7ccd49461ee4.jpg)  
Tencent Holdings Ltd (700.HK) Rating History for Bernstein as of 03/27/2026

![](images/fd49a112508b361a0a8246da699e98af8f40ff4562cd24cde4f30ed3938f3caa.jpg)  
Alibaba Group Holding Ltd (BABA) Rating History for Bernstein as of 03/27/2026

![](images/a67741be68c1beeda048d3efad9a452510a29d3939c2d1e6a5cae2f31af5cd90.jpg)  
Alibaba Group Holding Ltd (9988.HK) Rating History for Bernstein as of 03/27/2026

All price target and closing price data in the chart(s) above are denominated in the currency noted in the Ticker Table of this report.

# CONFLICTS OF INTEREST

Bernstein has received compensation for non-investment banking securities-related products or services in the previous twelve months from the following clients: Tencent Holdings Ltd.

An affiliate of Bernstein has received compensation for non-investment banking securities-related products or services in the previous twelve months from the following clients: Tencent Holdings Ltd.

Bernstein and/or affiliates have received compensation for non-investment banking securities-related products or services in the previous twelve months from the following clients: Tencent Holdings Ltd.

Certain affiliates of Bernstein act as market maker or liquidity provider in the debt securities of: Tencent Holdings Ltd and Alibaba Group Holding Ltd.

# OTHER MATTERS

The legal entity(ies) employing the analyst(s) listed in this report, and their location, can be determined by the country code of their phone number, as follows:

+1 Bernstein Institutional Services LLC; New York, New York, USA   
+44 Bernstein Autonomous LLP; London UK   
+212 Société Générale Africa Technologies & Services; Casablanca, Morocco   
+33 BSG France S.A.; Paris, France   
+34 BSG France S.A.; Madrid, Spain   
+41 Bernstein Autonomous LLP; Geneva, Switzerland   
+49 BSG France S.A.; Frankfurt, Germany   
+91 Sanford C. Bernstein (India) Private Limited; Mumbai, India   
+852 Sanford C. Bernstein (Hong Kong) Limited 盛博香港有限公司; Hong Kong, China   
+65 Sanford C. Bernstein (Singapore) Private Limited; Singapore   
+81 Sanford C. Bernstein Japan KK; Tokyo, Japan

Where this report has been prepared by research analyst(s) employed by a non-US affiliate, such analyst(s), is/are (unless otherwise expressly noted below) not registered as associated persons of Bernstein Institutional Services LLC or any other SEC-registered broker-dealer and are not licensed or qualified as research analysts with FINRA. Accordingly, such analyst(s) may not be subject to FINRA's restrictions regarding (among other things) communications by research analysts with a subject company, interactions between research analysts and investment banking personnel, participation by research analysts in solicitation and marketing activities relating to investment banking transactions, public appearances by research analysts, and trading securities held by a research analyst account.

Where this report has been prepared by research analyst(s) employed by Société Générale Africa Technologies & Services (part of the Société Générale group of companies), it has been prepared on behalf of a Bernstein company under a Global Services Agreement in place between Bernstein and Société Générale.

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

To our readers in the member states of the EEA: This publication is being distributed by BSG France SA, which is authorised and regulated by the Autorité de Contrôle Prudentiel et de Résolution (ACPR) and Autorité des Marchés Financiers (AMF).

To our readers in Hong Kong: This publication is being distributed in Hong Kong by Sanford C. Bernstein (Hong Kong) Limited,盛博香港有限公司, which is licensed and regulated by the Hong Kong Securities and Futures Commission (Central Entity No. AXC846) to carry out Type 4 (Advising on Securities) regulated activities and subject to the licensing conditions mentioned in the SFC Public Register (https://www.sfc.hk/publicregWeb/corp/AXC846/details)). This publication is solely for professional investors, as defined in the Securities and Futures Ordinance (Cap. 571). The purpose of this report is solely to provide an analysis of the issuers referred to in this report and is not intended for any purpose contrary to the laws of Hong Kong.

To our readers in Singapore: This publication is being distributed in Singapore by Sanford C. Bernstein (Singapore) Private Limited, only to accredited investors or institutional investors, as defined in the Securities and Futures Act 2001 of Singapore ("SFA"). Recipients in Singapore should contact Sanford C. Bernstein (Singapore) Private Limited in respect of matters arising from, or in connection with, this publication. Sanford C. Bernstein (Singapore) Private Limited is regulated by the Monetary Authority of Singapore and licensed under the SFA as a capital markets services licence holder for dealing in capital markets products that are securities and collective investment schemes and an exempt financial adviser for advising on, issuing and promulgating analyses and reports on securities. Sanford C. Bernstein (Singapore) Private Limited is registered in Singapore with Company Registration No. 20213710W and located at One Raffles Quay, #27-11 South Tower, Singapore 048583, +65-6230-4612.

To our readers in the People's Republic of China: The securities referred to in this document are not being offered or sold and may not be offered or sold, directly or indirectly, in the People's Republic of China (for such purposes, not including the Hong Kong and Macau Special Administrative Regions or Taiwan, the "PRC") in contravention of any applicable laws of the PRC.

This document does not constitute an offer to sell or the solicitation of an offer to buy any securities in the PRC to any person to whom it is unlawful to make the offer or solicitation in the PRC.

We do not represent that this document may be lawfully distributed, or that any securities may be lawfully offered, in compliance with any applicable registration or other requirements in the PRC, or pursuant to an exemption available thereunder, or assume any responsibility for facilitating any such distribution or offering. In particular, no action has been taken by us which would permit a public offering of any securities or distribution of this document in the PRC. Accordingly, the securities are not being offered or sold within the PRC by means of this document or any other document. Neither this document nor any advertisement or other offering material may be distributed or published in the PRC, except under circumstances that will result in compliance with any applicable laws and regulations.

To our readers in Japan: This publication is being distributed in Japan by Sanford C. Bernstein Japan KK (サングフードド・C・バーニスタイング株式会社), which is registered in Japan as a Financial Instruments Business Operator with the Kanto Local Finance Bureau (registration number: The Director-General of Kanto Local Finance Bureau (FIBO) No.3387) and regulated by the Financial Services Agency. It is also a member of Japan Investment Advisers Association. This publication is solely for qualified institutional investors in Japan only, as defined in Article 2, paragraph (3), items (i) of the Financial Instruments and Exchange Act.

For the institutional client readers in Japan who have been granted access to the Bernstein website by Daiwa Securities Group Inc. ("Daiwa"), your access to this document should not be construed as meaning that Bernstein is providing you with investment advice for any purposes. Whilst Bernstein has prepared this document, your relationship is, and will remain with, Daiwa, and Bernstein has neither any contractual relationship with you nor any obligations towards you.

To our readers in Australia: Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司 is responsible for distributing research in Australia. It is regulated by the Securities and Exchange Commission under U.S. laws, by the Financial Conduct Authority under U.K. laws, which differs from Australian laws. Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司 is exempt from the requirement to hold an Australian financial services license under the Corporations Act 2001 in respect of the provision of the following financial services to wholesale clients:

- providing financial product advice;   
- dealing in a financial product;   
- making a market for a financial product; and   
- providing a custodial or depository service.

To our readers in India: This publication is being distributed in India by Sanford C. Bernstein (India) Private Limited (SCB India) which is licensed and regulated by Securities and Exchange Board of India ("SEBI") as a research analyst entity under the SEBI (Research Analyst) Regulations, 2014, having registration no. INH000006378 and as a stock broker having registration no. INZ000213537. SCB India is currently engaged in the business of providing research and stock broking services. Please refer to

www.bernsteinresearch.in for more information.

- SCB India is a Private limited company incorporated under the Companies Act, 2013, on April 12, 2017 bearing corporate identification number U65999MH2017FTC293762, and registered office at Level 3A, 4th Floor, First International Financial Centre, Plot Nos C-54 and C-55, G Block, Near CBI Office, Bandra Kurla Complex, Bandra (East), Mumbai 400098, Maharashtra, India (Phone No: +91-22-68421401).   
- For details of Associates (i.e., affiliates/group companies) of SCB India, kindly email MUM-BERNSTEIN-InCompliance@bernsteesq.com.   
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
- Our Compliance officer / Grievance officer is Ms. Rupal Talati, who can be reached at +91-22-68421451, or MUMBERNSTEIN-InCompliance@bernsteinsq.com / Scbin-investorgrievance@bernsteinsq.com   
- The Research investor charter and Terms & Conditions of SCB India are available on its website and may be accessed at Sanford C. Bernstein (India) Private Limited (https://bernsteinresearch.in/) for your reference.   
Disclaimer: Registration granted by SEBI, and certification from NISM, is in no way a guarantee of performance of the intermediary or provide any assurance of returns to investors. Investments in securities market are subject to market risks. Read all the related documents carefully before investing.

To our readers in Switzerland: This document is provided in Switzerland by or through Bernstein Autonomous LLP, and is provided only to qualified investors as defined in article 10 of the Swiss Collective Investment Scheme Act ("CISA") and related provisions of the Collective Investment Scheme Ordinance and in strict compliance with applicable Swiss law and regulations. The products mentioned in this document may not be suitable for all types of investors. This document is based on the Directives on the Independence of Financial Research issued by the Swiss Bankers Association (SBA) in January 2008.

To our readers in the Middle East: Bernstein Autonomous LLP, DIFC branch has its principal office at Gate Village 06, DIFC, Dubai, UAE. Bernstein Autonomous LLP, DIFC branch is regulated by the Dubai Financial Services Authority (DFSA) with the registration number CL10040 and is provisioned for Arranging Deals in Investments and Advising on Financial Products. All communications and services are directed at Professional Clients and Market Counterparties only (as defined in the DFSA rulebook). Persons other than Professional Clients and Market Counterparties, such as Retail Clients, are not the intended recipients of our communications or services.

# LEGAL

All research publications are disseminated to our clients through posting on the firm's password protected websites, bernsteinresearch.com and autonomous.com. Certain, but not all, research publications are also made available to clients through third-party vendors or redistributed to clients through alternate electronic means as a convenience.

This publication has been published and distributed in accordance with the Firm's policy for management of conflicts of interest in investment research, a copy of which is available from Bernstein Institutional Services LLC, Director of Compliance, 245 Park Avenue, New York, NY 10167. Additional disclosures and information regarding Bernstein's business are available on our website www.bernsteinresearch.com.

The securities described herein may not be eligible for sale in all jurisdictions or to certain categories of investors where that permission profile is not consistent with the licenses held by the entities noted herein. This document is for distribution only as may be permitted by law. This publication is not directed to, or intended for distribution to or use by, any person or entity who is a citizen or resident of, or located in any locality, state, country or other jurisdiction where such distribution, publication, availability or use would be contrary to law or regulation or which would subject any of the entities referenced herein or any of their subsidiaries or affiliates to any registration or licensing requirement within such jurisdiction. This publication is based upon public sources we believe to be reliable, but no representation is made by us that the publication is accurate or complete. We do not undertake to advise you of any change in the reported information or in the opinions herein. This publication was prepared and issued by entity referred to herein for distribution to eligible counterparties or professional clients. This publication is not an offer to buy or sell any security, and it does not constitute investment, legal or tax advice. The investments referred to herein may not be suitable for you. Investors must make their own investment decisions in consultation with their professional advisors in light of their specific circumstances. The value of investments may fluctuate, and investments that are denominated in foreign currencies may fluctuate in value as a result of exposure to exchange rate movements. Information about past performance of an investment is not necessarily a guide to, indicator of, or assurance of, future performance.

This report is directed to and intended only for our clients who are "eligible counterparties", "professional clients", "institutional investors" and/or "professional investors" as defined by the aforementioned regulators, and must not be redistributed to retail clients as defined by the aforementioned regulators. Retail clients who receive this report should note that the services of the entities noted herein are not available to them and should not rely on the material herein to make an investment decision. The result of such act will not hold the entities noted herein liable for any loss thus incurred as the entities noted herein are not registered/ authorised/ licensed to deal with retail clients and will not enter into any contractual agreement/arrangement with retail clients. This report is provided subject to the terms and conditions of any agreement that the clients may have entered into with the entities noted herein. All research reports are disseminated on a simultaneous basis to eligible clients through electronic publication to our client portal.

The information in this report was prepared by Bernstein solely for the internal business use of our clients. Clients may store, display, analyze, reformat and print the information in this report for this limited use only. Clients may not copy, alter, create derivative works, resell, reverse engineer, commercially exploit, share or distribute any part of the information contained herein for any purpose without Bernstein's express written consent. These restrictions include extracting data or using the content to develop indices or other products. Further, you may not use this report, or any portion of this report, to train or finetune any third-party machine learning or artificial intelligence system, or as a prompt or input into any such system. You also may not, without Bernstein's express written consent, do any of the foregoing in connection with your own internal machine learning or artificial intelligence system.

Bernstein may use artificial intelligence tools in the preparation of its materials. Any such materials are reviewed by Bernstein's research analysts prior to publication.

This report has been prepared for information purposes only and is based on current public information that we consider reliable, but the entities noted herein do not warrant or represent (express or implied) as to the sources of information or data contained herein are accurate, complete, not misleading or as to its fitness for the purpose intended even though the entities noted herein rely on reputable or trustworthy data providers, it should not be relied upon as such. Opinions expressed are the author(s)' current opinions as of the date appearing on the material only and we do not undertake to advise you of any change in the reported information or in the opinions herein.

This publication was prepared and issued by the entity referred to herein for distribution to eligible counterparties or professional clients. The information in this report is intended for general circulation and does not constitute an offer to buy or sell any security, investment, legal or tax advice nor a personal recommendation, as defined by any of the aforementioned regulators. It does not take into account the particular investment objectives, financial situations, or needs of individual investors. The report has not been reviewed by any of the aforementioned regulators and does not represent any official recommendation from the aforementioned regulators. The investments referred to herein may not be suitable for you. Investors must make their own investment decisions in consultation with advice sought from a financial adviser regarding the suitability of the investment product, taking into account the specific investment objectives, financial situation or particular needs of any recipient of the recommendation, before the recipient makes a commitment to purchase the investment product.

The analysis contained herein is based on numerous assumptions. Different assumptions could result in materially different results. The information in this report does not constitute, or form part of, any offer to sell or issue, or any offer to purchase or subscribe for shares, or to induce engage in any other investment activity. The value of any securities or financial instruments mentioned in this report may fluctuate subject to market conditions. Information about past performance of an investment is not necessarily a guide to, indicative of, or assurance of future performance. Estimates of future performance mentioned by the research analyst in this report are based on assumptions that may not be realized due to unforeseen factors like market volatility/fluctuation. In relation to securities or financial instruments denominated in a foreign currency other than the clients' home currency, movements in exchange rates will have an effect on the value, either favorable or unfavorable. Before acting on any recommendations in this report, recipients should consider the appropriateness of investing in the subject securities or financial instruments mentioned in this report and, if necessary, seek for independent professional advice.

The securities described herein may not be eligible for sale in all jurisdictions or to certain categories of investors where that permission profile is not consistent with the licenses held by the entities noted herein. This document is for distribution only as may be permitted by law. It is not directed to, or intended for distribution to or use by, any person or entity who is a citizen or resident of or located in any locality, state, country or other jurisdiction where such distribution, publication, availability or use would be contrary to law or regulation or would subject the entities noted herein to any regulation or licensing requirement within such jurisdiction.

Source: Bloomberg Index Services Limited. BLOOMBERG® is a trademark and service mark of Bloomberg Finance L.P. and its affiliates (collectively "Bloomberg"). Bloomberg or Bloomberg's licensors own all proprietary rights in the Bloomberg Indices. Neither Bloomberg nor Bloomberg's licensors approves or endorses this material, or guarantees the accuracy or completeness of any information herein, or makes any warranty, express or implied, as to the results to be obtained therefrom and, to the maximum extent allowed by law, neither shall have any liability or responsibility for injury or damages arising in connection therewith.

No part of this material may be reproduced, distributed or transmitted or otherwise made available without prior consent of the entities noted herein. Copyright Bernstein Institutional Services LLC Bernstein Autonomous LLP, BSG France S.A., Sanford C. Bernstein (Hong Kong) Limited盛博香港有限公司，Sanford C. Bernstein (Canada) Limited, Sanford C. Bernstein (India) Private Limited (SEBI registration no. INH000006378), Sanford C. Bernstein (Singapore) Private Limited and Sanford C. Bernstein Japan KK（サングスはい株式会社). All rights reserved. The trademarks and service marks contained herein are the property of their respective owners. Any unauthorized use or disclosure is strictly prohibited. The entities noted herein may pursue legal action if the unauthorized use results in any defamation and/or reputational risk to the entities noted herein and research published under the Bernstein and Autonomous brands.