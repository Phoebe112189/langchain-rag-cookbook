# China Artificial Intelligence

Addressing Ten Key Questions for Investors

After our initiation of Zhipu AI and MiniMax (report), we’ve engaged in discussion with a wide range of investors. In this report, we address ten key investor questions on China’s AI foundation model sector, covering demand growth, API pricing, competition, profitability, model capability, useful trackers, industry structure, and global expansion risk. We believe the sector is entering a more commercially important phase, as improving model quality begins to translate into faster demand growth, more visible monetization, and clearer differentiation between stronger and weaker players.

# Question 1: How should we expect AI demand to grow – roughly linear, or tipping-point explosive?

JPM view: AI demand is better understood as inflection-driven, as usage tends to accelerate once model quality becomes good enough to unlock a real application.

Investor skepticism is not about AI’s value (our bottom-up analysis leads to a $\$ 1.40$ global AI market size by 2030E); the debate is more about timing. We believe the demand is non-linear: AI adoption looks linear while models are “almost good enough,” and then turns convex when capability clears a threshold that unlocks real workflows at scale.

That is why we think coding matters so much in China in 2026. The US market has demonstrated how fast demand can move once models become production-grade for software work – Anthropic’s ARR grew rapidly from $1bn in Dec 2024 to $\$ 19 bn$ in Mar 2026 (19x in 15 months). We think China now has a credible opportunity to follow a similar pattern, especially in coding. Domestic models have moved closer, or even surpassed, where leading US models were a year ago, while pricing in China is also better aligned with local labor economics. That combination improves the payback case for adoption.

The same demand logic is beginning to appear on the agent side as well. OpenClaw has become an important catalyst as it pushes usage from singleturn interaction towards multi-step execution, which materially increases token intensity per task. More importantly, this is no longer just a developer experiment – internet giants including Tencent, Alibaba and ByteDance have integrated the OpenClaw-linked tool into their existing ecosystems – in other words, the trend is moving beyond standalone demos towards deployment through existing ecosystems with built-in traffic, workflow, and commercial entry points. Such integration matters because product-market fit is only part of the equation – distribution and ecosystem integration determine how quickly usage can scale once the model is ready.

# Internet


(86-21) 6106 6138

# Alex Yao

(86 21) 6106 6505

# Daniel Chen

(86-21) 6106 6205

J.P. Morgan Securities (China) Company

Limited

2513.HK, 2513 HK

# Overweight

Price: HK$684.00

26 Mar 2026

Price Target: HK$800.00

PT End Date: 31 Dec 2026

0100.HK, 100 HK

# Overweight

Price: HK$986.00

26 Mar 2026

Price Target: HK$1,100.00

PT End Date: 31 Dec 2026

# See page 13 for analyst certification and important disclosures, including non-US analyst disclosures.

J.P. Morgan does and seeks to do business with companies covered in its research reports. As a result, investors should be aware that the firm may have a conflict of interest that could affect the objectivity of this report. Investors should consider this report as only a single factor in making their investment decision.

Putting B-side and C-side together, we still frame 2026 as a year in which China enterprise demand can plausibly echo the US 2025 curve, while China consumer agentization could be ahead of the global frontier in distribution speed. The combination supports our view that the China API market is moving from ‘expectation’ into ‘visible inflection’.

![](images/89dbdfcc289499a6f7363049c4012bb4872f54e1dac4faa1ebc4939882b01487.jpg)

![](images/f4c251dbb85dbbe39e046ff1eab48f8eeacb5718b85242e772110ce8f5711124.jpg)

![](images/7b7991a0b6a8bf21e58457ce7b226f254abfaf101dc0c69730efde119526fe34.jpg)

![](images/01f9c9a5a42e9b0defbec08731f7db4e982ca283094c1dc823e40f1484221a81.jpg)

# Question 2: Where do API prices go from here — up, down, or bifurcated?

JPM view: API pricing is unlikely to move in one direction. It is more likely to bifurcate, as capability and unit-cost reduction pull pricing in opposite directions.

On the one hand, capability creates pricing power. If a model can uniquely unlock high-value tasks such as agentic coding, long-horizon workflows, or enterprise-grade reliability, customers will pay a premium because the return is discrete and measurable. In those use cases, the relevant question is not the headline token price, but whether the model can complete the task accurately enough to justify deployment. The stronger the model’s relative advantage, the more room it has to sustain pricing.

On the other hand, unit costs should keep optimizing, and that mechanically pressures pricing for good-enough models. As hardware, systems, and algorithmic efficiency continue to improve, we expect inference cost for equivalent performance to keep declining. That means models that are no longer meaningfully improving risk becoming more commoditized over time. In those segments, pricing is more likely to move down, volume may still rise, and margin outcomes become less certain.

The result is a bifurcated pricing structure. Models that remain on the frontier can potentially achieve both volume growth and sustained pricing power. Models that fail to keep improving are more likely to see price erosion even if usage continues to rise. From a model company’s perspective, simultaneous volume and price uplift is not a sector-wide gift; it has to be earned by staying on the right side of the capability frontier.

![](images/240680919b27422244d7b61d89b1fc98a6cfb3ab69d282394ed56b6f54216f40.jpg)

# Question 3: If pricing is not the main battleground, what is?

JPM view: The main battleground has shifted from token price to model capability, as demand is expanding fastest in workloads where quality matters more than unit price.

That is the key difference versus last year’s discussion – especially in China, where the market then was focused on broadbased price competition. The market now is being pulled by strong demand growth in coding and agent-related scenarios, while supply is expanding much more gradually. In that environment, we believe the better strategy is not simply to cut price, but to improve the model.

Such shift is easiest to see in agent use cases – in a multi-step workflow, the customer is not really buying cheap tokens, instead they are buying successful task completion. A model that is more expensive per token can still be cheaper overall if it succeeds more often, requires fewer retries, and reduces human correction. Once the buying unit becomes workflow completed rather than token consumed, the importance of headline token price falls.

There will still be a market for highly cost-effective products, especially in simpler and more standardized workloads. However, strategically, a company with a strong frontier model can usually move down-market more easily than a company built around low price can move up-market. That is why we think competition is increasingly centered on absolute model quality and engineering efficiency, not on price alone.

Table 1: Small improvements in per-step reliability drive outsized gains in end-task completion

<table><tr><td>Per-step success rate</td><td>5-step task completion</td><td>10-step task completion</td><td>20-step task completion</td></tr><tr><td>85%</td><td>44%</td><td>20%</td><td>4%</td></tr><tr><td>90%</td><td>59%</td><td>35%</td><td>12%</td></tr><tr><td>95%</td><td>77%</td><td>60%</td><td>36%</td></tr><tr><td>98%</td><td>90%</td><td>82%</td><td>67%</td></tr></table>


Table 2: Task-level economics matter more than token-level pricing in agent workflows

<table><tr><td>Model</td><td>Description</td><td>Average token cost per attempt (US$)</td><td>Avg. attempts per finished task</td><td>Effective success rate per attempt</td><td>Cost per successful task (US$)</td></tr><tr><td>Model A</td><td>Cheaper token price, lower capability</td><td>1.5</td><td>8.0</td><td>13%</td><td>12.0</td></tr><tr><td>Model B</td><td>Mid-priced, better capability</td><td>4.0</td><td>2.0</td><td>50%</td><td>8.0</td></tr><tr><td>Model C</td><td>Highest token price, highest reliability</td><td>10.0</td><td>1.1</td><td>91%</td><td>11.0</td></tr></table>


# Question 4: Why do we still view the LLM foundation model as a fight-to-death industry?

JPM view: We still view the LLM foundation model as a fight-to-death industry as technology gaps are narrow, the product cycle is relentless, and the business model is converging towards API selling, so companies that lose momentum can be pushed out quickly.

The LLM foundation model remains an industry where a few months matter. In China, the gap between different LLM players is often much smaller than investors assume, which makes the market highly unstable. Companies have to keep spending and keep iterating to avoid falling behind – standing still is not neutral; it is a loss of position.

The pressure is intensified by the way the sector monetizes. Business models are increasingly converging around the sale of tokens, directly or indirectly, including at large platforms. When monetization looks similar and switching costs remain low, model quality becomes the main differentiator. In practical terms, that means revenue growth and margin still track product strength more than anything else.

This is why the field is unlikely to remain crowded indefinitely. Different companies may pursue different technical paths, but the commercial outcome will still be determined by repeated model cycles. Companies that keep up remain relevant, while companies that fail to keep up become harder to defend, both commercially and financially. That is why we continue to view this as a fight-to-death industry, with the number of credible players likely to narrow over time.

# Question 5: What will determine profitability from here — scale, gross margin, or training intensity?

JPM view: Profitability will be determined mainly by whether revenue growth and gross-margin expansion can outpace the sector’s continued need for large-scale training spend.

The underlying economics of token business is straightforward: revenue is token usage multiplied by price, while the cost of goods sold is largely inference compute. The largest operating expense is R&D, especially training-related spend.

Therefore, the main debate is not whether the model business can generate gross profit; it is whether that gross profit can outrun the next wave of model investment.

For LLM model providers who keep their position within the global top-tier, we think gross margins should improve: better model efficiency and better inference-chip efficiency should lower the cost of serving each unit of demand, while highervalue workloads should support a better revenue mix. In other words, the API business itself should become healthier as the market matures.

The more unclear question is operating profit, as this industry is still in an active model race. Anthropic offers a useful reminder of how large the commercial opportunity can become before the industry stops investing: even with run-rate revenue at US$14bn by Feb 2026, the company was simultaneously announcing a US$30bn funding round and emphasizing continued frontier development – at this stage, high revenue clearly does not mean training intensity has normalized.

Therefore the profitability question becomes: can gross profit growth outpace the growth rate of R&D spend? If yes, operating leverage appears late decade; if no, the business stays structurally ‘research-subsidized’. Our base case remains that operating leverage is achievable, and Zhipu AI and MiniMax are both expected to turn profitable from 2029. However, we believe the exact year of profit-generation is secondary to the trend of sustained usage growth plus improving unit economics.

![](images/f23e6a412d3f2566be4cead2a05c82c1a1c7eb6d92892a02bf2a3760ebd30689.jpg)

![](images/53749af000db8bef3f19dcefeced1a9efa261eeac9ce68d479fd3d6ac80cdce9.jpg)

# Question 6: Given model capability is probably the sole key determinant, how should investors actually track model strength?

JPM view: Investors should track model strength through a combination of price, usage, and third-party evaluation, as no single metric is clean enough on its own.

Token price: We believe token price is the most important indicator because it tells the customer where a company believes its product sits in the market. API pricing provides a real-time, market-clearing signal that embeds multiple dimensions of model capability: frontier models increasingly act as price setters for the broader API market. As industry-wide inference costs decline and partially converge, sustained discounts relative to frontier pricing are becoming less likely to be driven purely by cost advantages. Instead, the price gap versus best-in-class models is emerging as a useful proxy for effective model positioning, capturing differences in perceived capability breadth, robustness, and applicability to high-value use cases.
