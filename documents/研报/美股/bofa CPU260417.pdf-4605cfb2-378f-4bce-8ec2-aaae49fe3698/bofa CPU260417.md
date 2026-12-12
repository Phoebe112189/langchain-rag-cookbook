# US Semiconductors

# CPU Reborn: agentic drives growth, but watch for competition

Price Objective Change

# Raising server CPU forecasts, ests/POs for AMD, INTC, ARM

We raise server CY26-30E server CPU industry sales forecasts to +15% CAGR towards $71bn from +13%/-$59bn driven by: 1) accelerating spend from hyperscalers to address emerging agentic AI workloads, and 2) stronger CPU pricing on supply tightness and improved mix. We further raise our estimates and POs on Buy-rated AMD (to $310 from $280), Neutral-rated ARM (to $180 from $155) and Underperform-rated INTC (to $48 from $40). Near-term, we see AMD as best-positioned with its leading pipeline (current-gen Turin, upcoming Venice). INTC benefits also, but we see the recent ~$110bn market cap addition over 3 months as excessive. Longer-term, we believe CPU market gets more competitive with several ARM-based variants including Nvidia Vera, ARM AGI, and many internal cloud options (Amazon Graviton, Google Axion, Meta/ARM, MSFT Cobalt).

# AMD: reiterate Buy, raise estimates/PO to $310

We continue to like AMD's strong CPU product pipeline and incumbency in cloud server CPUs, as well as the upcoming first 2.0-2.5 GW of compute capacity (GPUs, CPUs, NICs) buildout beginning 2H26 at Meta, OpenAI, and others (potentially Anthropic). Each GW installment represents $15-20bn of net revenue for AMD, resulting in >60% YoY Data Center growth in both CY26/27E. Our new $310 PO is based on 29x CY27E PE (vs. 27x prior) on larger addressable market.

# INTC: raise estimates/PO to $48, remain Underperform

We like INTC's improving opportunity in server CPU, EPS accretion from recent fab buy-out and scarcity value of its manufacturing & packaging assets for external customers. However, the ~$110bn market cap increase over the last 3 months seems excessive to us. On a conceptual sum-of-parts basis: 1) Any external manufacturing business, wafers or packaging should not be valued more than the ~10x EV/S of leader TSMC. We model $3bn/$6bn in CY27/28E (MediaTek TPU packaging, Apple M processors, other ASICs), and anything more will require incremental capex, shifting out foundry breakeven & wiping cash accretion, 2) Core Products can generate $2-$2.50 but should also be valued no more than the ~16x CY28E PE of profitable fabless peers AMD/AVGO/NVDA. Last, we are skeptical of durable benefits from Tesla Terafab beyond some IP sharing & packaging, since Tesla is creating a rival fab, and since it already has foundry relationships with Samsung & TSMC. Our new $48 PO is now based on 3.7x CY28E EV/S (vs. 3.5x CY27E) as we look out into further foundry opportunity, toward high-end of 1.7x-4x historical range.

# ARM: reiterate Neutral, CPU chip TAM limited

We like the upside in ARM royalties from rising NVDA/cloud CPU IP adoption that could offset headwinds in mid/low-end Android sales. However, on the chip side, we are yet to see any third-party benchmarking of ARM AGI CPU, which enters a very crowded field of incumbents and larger rivals. ARM's recent CPU event featured Softbank/Stargate and Meta, but did not feature other hyperscale customers. Successes of NVDA Vera and x86 is also competition for any new merchant incumbent in our view, limiting ARM's actual opportunity. Medium/longer-term we expect ARM to leverage Softbank Graphcore assets to enter AI accelerators, another growing but crowded field. Our new $180 PO is based on 69x CY27E EPS (vs. 60x prior) on larger addressable market, but still within 2x-3x PEG framework for IP peers.

BofA Securities does and seeks to do business with issuers covered in its research reports. As a result, investors should be aware that the firm may have a conflict of interest that could affect the objectivity of this report. Investors should consider this report as only a single factor in making their investment decision. Refer to important disclosures on page 17 to 21. Analyst Certification on page 16. Price Objective Basis/Risk on page 15. 12960058

# 17 April 2026

Equity

United States

Semiconductors

Vivek Arya

Research Analyst

BofAS

vivek.arya@bofa.com

Duksan Jang

Research Analyst

BofAS

duksan.jang@bofa.com

Michael Mani

Research Analyst

BofAS

michael.mani@bofa.com

Liam Pharr

Research Analyst

BofAS

liam.pharr@bofa.com

See inside for Glossary

# Contents

The Rise of CPUs in AI Inference 3

CPUs in Training 4

CPUs in Inference 4

CPUs in Prefix Inference 5

CPUs in Decode Inference 6

ServerCPUUpdate 8

Server CPU growth towards $70bn+ TAM 8

Server Unit Growth vs. Server CPU Unit Growth 9

Server CPU Competition 9

Server CPU Roadmap 10

End Market Poster 11

# The Rise of CPUs in AI Inference

AI training and AI inference perform fundamentally different workloads, and thus require fundamentally different hardware/semis with varying degrees of roles for CPUs, GPUs, memory, and other compute/networking components.

Particularly, GPUs or accelerators typically excel in parallel compute-intensive workloads, such as in AI training.

Meanwhile, CPUs excel in sequential and latency-sensitive workloads, as well as in disaggregated architectures where scheduling, controlling, batching, and routing functionalities are critical to the overall system performance. This is particularly the case in AI inference which requires constant back and forth between the head node, compute (accelerators), and memory (KV cache).

# CPUs vs. Accelerators During AI Training Era

As such, during the era of AI training, we saw a significant decline in the role/value of CPUs, being overtaken by GPUs and other accelerators as seen in the charts below. Specifically, between 2022 and 2025, the AI accelerator market grew at a $+137\%$ CAGR due to a rise of tremendous training demand, vs. server CPUs at only $+5\%$ CAGR.

By 2025, AI accelerators have become $87\%$ of total compute spend and CPUs just $13\%$ , versus accelerators at just $26\%$ (CPUs $74\%$ ) in 2021 when the training market had just begun to emerge.

Exhibit 1: AI accelerator market grew at a $+137\%$ CAGR between 2022-2025 from a tremendous rise of AI training demand, vs. CPUs at just $+5\%$ CAGR   
CPUs vs. AI Accelerators TAM (\$bn)   
![](images/495733fb66a69f3458abba54af7304fa8ef862c1f85695e5fb07cacbdf1f22fd.jpg)  
Source: BofA Global Research estimates, Mercury Research   
BofA GLOBAL RESEARCH

Exhibit 2: AI accelerators as a % of total data center compute spend has risen to $87\%$ by 2025 (CPUs $13\%$ ), from just $26\%$ in 2021 (CPUs $74\%$ ) before the rise of AI compute demand   
![](images/f70e835d28b1bde76c105b97199ae3b7b9173de2a2c4791964544c8fd2735013.jpg)  
Source: BofA Global Research estimates, Mercury Research   
BofA GLOBAL RESEARCH

The shift in value from traditional compute to accelerated compute has brought forth this massive transition, with the CPU market almost not growing at all between 2021 ( $26.2bn) and 2025 ($ 27.7bn) given limited growth in cyclical traditional/enterprise server demand as well.

However, as the market slowly transitions from AI training to AI inference, we expect to see increasing roles of CPUs again (vs. training era), with the CPU market growing together with other critical hardware components such as GPUs, accelerators, memory, and networking.

# CPUs in Training

In training, CPUs are responsible for decompression, tokenization, batching, and ultimately feeding the GPUs. CPUs' main job is to make sure the GPUs/accelerators are utilized as much as possible by constantly preparing and queuing batches, making sure the expensive accelerators are fully in work without bottlenecks.

CPUs control the orchestration and preprocessing of data, i.e. they are typically not involved in the actual heavy processing that AI training requires (mostly done in parallel processing by GPUs/accelerators).

CPUs essentially perform a secondary or supporting role for the GPUs/accelerators in AI training, hence explaining the decline in the % of value in the overall system (vs. GPUs).

# CPUs in Inference

In AI inference, the role of CPUs becomes more broad and extensive.

The AI inference process can be broken into three phases: load phase, prefetch phase, and decode phase.

In load or initialization, models are loaded from the disks into the memory, with performance largely dependent on overall disk (I/O) and CPU speed. Weight loading, quantization, and compilation all occur during the load phase, with the latter two (quantization and compilation) much better to be done offline vs. online to avoid runtime overhead.

Overall, the role/speed of CPU is key during the load phase of AI inference.

In prefetch, time to first token (TTFT) and KV cache creation are the two main roles, with both prefetch time and first token latency heavily dependent on overall compute/large matrix multiplication abilities, i.e. GPU/accelerators and networking rather than CPUs.

In decode, performance is heavily impacted by KV cache reuse, so optimizing KV cache and/or increasing the bandwidth/capacity of system memory is critical, as such with high-bandwidth SRAM or HBM memory, inference storage context memory (i.e. low-latency storage), or even CXL memory (pooling of system memory) methodology.

Exhibit 3: LLM inference process can also be broken into three phases: load phase, prefetch phase, and decode phase

LLM Inference Process in Three Phases

![](images/ad257933d316a9ef89a3ff47eeba70bc8c35dc6b892f1bab3456c6255213e87b.jpg)  
Source: Intel   
BofA GLOBAL RESEARCH

# CPUs in Prefix Inference

In prefill inference, the system runs (i.e. performs compute on) the entire model, builds essential KV cache that could be used during the decode process.

The CPU's role in prefetch is quite similar to their role in training. CPUs compute tokenization and format the prompt before GPUs come in for processing. Note prefetch is an immensely compute-heavy and compute-bound process, with the primary goal of the CPUs being setting up the system so that GPUs/accelerators are not bottlenecked and are at full utilization.

CPUs allocate and manage memory structures (KV cache setup), handle the arrival of user prompts, batch/route those prompts to the GPUs. As such, the CPUs determine the overall throughput by allocating compute responsibilities to the GPUs.

Specifically, CPUs may be involved in compression (i.e. quantization/tuning, pruning, knowledge distillation, and mix precision) as seen in INTC's Neural Compressor Architecture example below.

They also help optimize and export between different models in TensorFlow, PyTorch, or ONNX (Open Neural Network Exchange), essentially preparing the overall system ahead of massive parallel compute done by GPUs/accelerators.

While GPUs/accelerators can also help/perform some of these pre-/post-compute techniques, they remain majority CPU workloads as CPUs are best suited for the control flow, orchestration, graph manipulation, and data-handling components.

Overall, CPUs are an important part of the prefetch process, though its significance generally remains secondary and a supporting role to the main compute processors of the system – AI accelerators.

Exhibit 4: CPUs may be involved in data compression – quantization, tuning, pruning, knowledge distillation, mix precision, among others – to help improve overall system speed/efficiency in both AI training and AI inference

Intel Neural Compressor Architecture

![](images/0ee2fcb459f5b6ccb693291c9ddd29e21abc95db817e0370d7e2cd12d9f559a7.jpg)  
Intel® Neural Compressor Architecture

Source: Intel

BofA GLOBAL RESEARCH

# CPUs in Decode Inference

In decode inference, the role of CPUs becomes more important.

Recall the decode process is highly sequential and arithmetic, and each new token generated depends on: 1) the entire prompt (from prefill), and 2) all previously generated tokens. In other words, token #2 refers to token #1, and token #3 refers to both tokens #1 and #2.

# Role of CPUs in decode

Here, CPUs are responsible for issuing (scheduling) thousands of many small GPU kernels per second with minimal overhead. CPUs also compute the sampling, safety/guardrails checks, logits processing, as well as memory management.

Memory management is particularly critical because KV cache must be allocated, evicted, and distributed effectively for an overall efficient decode process, i.e. KV cache routing.

Lastly, CPUs handle the token-by-token output that the GPUs process, with minimal latency.

Overall, the role of CPUs in decode becomes far more reaching than in AI training or in prefetch. Furthermore, CPUs with larger RAM (i.e. DDR/LPDDR) have advantages in providing repeated weight access, and they can also provide for higher KV cache capacity via CXL memory pooling.

Below, we highlight some of key AI workloads that cater to CPUs vs. GPUs vs. CPU+GPU clusters.

# Exhibit 5: CPUs excel in document processing/classification, indexing, and captioning, among other AI workloads

Role of CPUs in AI Inference

<table><tr><td rowspan="2">AI Inference Workload</td><td colspan="3">Good fit for...</td></tr><tr><td>CPUs</td><td>CPUs + PCIe-Based GPU</td><td>GPU Clusters</td></tr><tr><td>Document processing and classification</td><td>✓</td><td></td><td></td></tr><tr><td>Data mining and analytics</td><td>✓</td><td></td><td>✓</td></tr><tr><td>Scientific simulations</td><td>✓</td><td></td><td></td></tr><tr><td>Translation</td><td>✓</td><td></td><td></td></tr><tr><td>Indexing</td><td>✓</td><td></td><td></td></tr><tr><td>Content moderation</td><td>✓</td><td></td><td></td></tr><tr><td>Predictive maintenance</td><td>✓</td><td></td><td>✓</td></tr><tr><td>Virtual assistants</td><td>✓</td><td>✓</td><td></td></tr><tr><td>Chatbots</td><td>✓</td><td>✓</td><td></td></tr><tr><td>Expert agents</td><td>✓</td><td>✓</td><td></td></tr><tr><td>Video captioning</td><td>✓</td><td>✓</td><td></td></tr><tr><td>Fraud detection</td><td></td><td>✓</td><td>✓</td></tr><tr><td>Decision-making</td><td></td><td>✓</td><td>✓</td></tr><tr><td>Dynamic pricing</td><td></td><td>✓</td><td>✓</td></tr><tr><td>Audio and video filtering</td><td></td><td>✓</td><td>✓</td></tr><tr><td>Financial trading</td><td></td><td></td><td>✓</td></tr><tr><td>Telecommunications and networking</td><td></td><td></td><td>✓</td></tr><tr><td>Autonomous systems</td><td></td><td></td><td>✓</td></tr></table>

Source: AMD

BofA GLOBAL RESEARCH

# CXL memory pooling

Besides CPU's compute capabilities, its onboard SRAM and attached DDR/LPDDR memory can also be critical to improving overall decode performance via memory expanding or memory sharing/pooling of CXL.

Importantly, CXL enables the pooling of multiple memory types in a system together, such as GPU memory (HBM), host/CPU-attached memory (DDR/DIMMs), non-AI GPU memory (GDDR), and any other memory.

With expanded system memory, the model can utilize: 1) much larger KV cache capacity beyond just expensive and limited AI GPU HBM, 2) generally low latency (200-500ns) vs. slower NVMe and distributed storage options, and 3) memory-semantic access with near-DRAM semantics.

As a result, CPUs with high memory capacity can provide additional benefits to improving overall system beyond its traditional batching, routing, scheduling, and post-processing tasks.

Exhibit 6: Total system memory could equal CPU memory + GPU memory + any other memory

CXL Memory Expansion/Pooling

![](images/cc5d67e8280c6cd6ade4a3fdcfbf4785dc77ae3190b797300fdd48d99160ebf7.jpg)  
Source: Astera Labs

BofA GLOBAL RESEARCH

# Server CPU Update

# Server CPU growth towards $70bn+ TAM

As we noted above and in our 'CPU in AI inference' primer report, we believe CPUs are increasingly becoming essential in sequential and latency-sensitive workloads, and are an integral part of overall AI infrastructure. Particularly, CPUs excel in disaggregated architectures where scheduling, controlling, batching, and routing functionalities are critical to the overall system performance. This is particularly the case in agentic AI inference which requires constant back and forth between the head node, compute (accelerators), and memory (KV cache).

Overall, we expect CPUs to make up a consistent ~5% share of overall AI data center TAM (~$1.4Tn), growing at +21% CAGR toward $70bn+ TAM by CY30E from just ~$28bn in CY25. This share is modestly faster than our previous outlook of 4-5% of TAM, given the expanding role of CPUs in agentic AI.

# Exhibit 7: We expect all three major server CPU vendors to see expanding CPU sales from rising CPU demand (agentic AI, etc.) and overall TAM increase between 2024-2030

Server CPU TAM (\(mn) and Sales by Vendor through 2030

![](images/cd7433f9958324cf14b4c2875416d7d605351ca4c1ca5a732810d8dff74b2df5.jpg)  
Source: BofA Global Research estimates, Mercury Research   
BofA GLOBAL RESEARCH

# Exhibit 8: We expect INTC to generally lose share over time given strong product pipeline and increasing traction (AMD in enterprises, ARM in cloud.AI) at competitors AMD/ARM

Server CPU TAM (\$mn) Market Share Outlook through 2030

![](images/70b7609c8b752e959736c0cb88bd60b05a47142b23f88aede75416b2200514f0.jpg)  
Source: BofA Global Research estimates, Mercury Research   
BofA GLOBAL RESEARCH

Given INTC's incumbency in sticky enterprise customers (35-40% of total workload today), we believe INTC server sales can also generally increase over time, albeit slower than overall market (+15% CAGR vs. +21% market) given increasing competitive pressures. However, improving INTC's product roadmap (on new 18A/14A nodes) remains a priority given recent concerns around the mainstream 8-channel Diamond Rapids (18A) product cancellation.

We expect AMD to continue to lead in cloud (particularly public cloud instances) while expanding its exposure in traditional enterprise market, with sales growing to $\sim$ 24bn by CY30E at $\sim$ 34% share (+20% CY25-30E CAGR).

Lastly, we think ARM could see its share expand from $\sim 13\%$ in CY25 to $\sim 25\%$ in CY30E, on the back of multiple new product ramps from multiple new vendors (ARM, QCOM, NVIDIA, Ampere, etc.). We expect ARM server CPU total sales to reach $\sim$ 18bn by CY30E, growing at $+37\%$ CY25-30E CAGR.

# Server Unit Growth vs. Server CPU Unit Growth

The key driver of our server CPU TAM growth is growing server unit TAM to $\sim 25$ mn units by CY30E from just $\sim 17$ mn units in CY25, $+8\%$ CAGR. We particularly forecast strong server unit growth in CY25-27E from rising agentic AI demand, as well as shifting of capacity from PC/smarhtphone-oriented chips toward server-oriented chips.

Moreover, we expect the number of CPUs per server to generally remain at 2.0 CPUs through CY30E, despite a modest rise in 1-socket CPU server demand recently.

Exhibit 9: We expect Server units to grow at $+8\%$ CAGR CY25-30E vs. Server CPU units $+21\%$ CAGR   
Server Unit Outlook vs. Server CPU Outlook   
![](images/1fb2338e5d80d29d9cd1bd2d28d9629fa0b720470f58d38cc0825f2242f24c25.jpg)  
Source: BofA Global Research estimates, IDC, Mercury Research   
BofA GLOBAL RESEARCH

# Server CPU Competition

Meanwhile, we highlight the server CPU market is getting very crowded.

There are incumbents in both x86 and ARM camps who have a very wide breadth of portfolio and established software/ecosystem. INTC specifically caters well to enterprise/telco customers. AMD is the leader for cloud offerings. There are also new ARM-based merchant providers ARM and QCOM who aim to further compete in the cloud space. Finally, there are also hyperscalers who have their own customized CPUs for internal.AI workloads.

As such, we flag it could especially difficult for new merchant solution vendors such as ARM and QCOM who lack the years-worth of established software/ecosystem, as well as the customization capability of internal solution vendors (hyperscalers who develop their own Arm-based chips).

Exhibit 10: New merchant-based server CPU vendors such as QCOM and ARM could face tough competition and limited (merchant) TAM once their products launch in 2027+

Key Server CPU Providers and Products

<table><tr><td>Vendor</td><td>INTC</td><td>AMD</td><td>Google</td><td>AWS</td><td>Microsoft</td><td>Alibaba</td><td>NVDA</td><td>QCOM</td><td>ARM</td><td>SoftBank/Ampere</td></tr><tr><td>Architecture</td><td>x86</td><td>x86</td><td>ARM</td><td>ARM</td><td>ARM</td><td>ARM</td><td>ARM</td><td>ARM</td><td>ARM</td><td>ARM</td></tr><tr><td>Product</td><td>Xeon</td><td>EPYC</td><td>Axion</td><td>Graviton</td><td>Cobalt</td><td>Yitian</td><td>Vera</td><td>TBD</td><td>AGI</td><td>TBD</td></tr><tr><td>First Launch</td><td>5yr+</td><td>5yr+</td><td>4Q24</td><td>5yr+</td><td>4Q24</td><td>5yr+</td><td>2H26</td><td>2027?</td><td>2027</td><td>2027?</td></tr><tr><td>Merchant/Custom</td><td>Merchant</td><td>Merchant</td><td>Custom</td><td>Custom</td><td>Custom</td><td>Custom</td><td>Merchant</td><td>Merchant</td><td>Merchant</td><td>Merchant</td></tr><tr><td>Key Customers</td><td>Enterprise</td><td>Cloud</td><td>Internal</td><td>Internal</td><td>Internal</td><td>Internal</td><td>CoreWeave</td><td>HUMAN</td><td>Meta, Stargate?</td><td>Neoclouds?</td></tr></table>

Source: BofA Global Research estimates

BofA GLOBAL RESEARCH

# Server CPU Roadmap

Below, we present our expected product roadmap of major merchant server CPU vendors through CY28E.

Overall, we expect INTC to ramp its 18A-based Diamond Rapids CPU throughout 2026, AMD to launch its 2nm-based Venice in 2H26, NVDA to ramp its 3nm-based Vera CPU alongside its Rubin GPU platform, and ARM to launch its new 3nm-based AGI processor in 2027.

Exhibit 11: We expect INTC to ramp its 18A-based Diamond Rapids CPU throughout 2026, and AMD to launch its 2nm-based Venice in 2H26   
Major CPU Vendor Roadmaps   

<table><tr><td colspan="2">BofA Securities</td><td>1Q24</td><td>2Q24</td><td>3Q24</td><td>4Q24</td><td>1Q25</td><td>2Q25</td><td>3Q25</td><td>4Q25</td><td>1Q26</td><td>2Q26</td><td>3Q26</td><td>4Q26</td><td>1Q27</td><td>2Q27</td><td>3Q27</td><td>4Q27</td><td>1Q28</td><td>2Q28</td><td>3Q28</td><td>4Q28</td></tr><tr><td rowspan="6">Server CPUs</td><td>AMD (EPYC)</td><td colspan="3">Zen 4 &quot;Genoa-X&quot; (T-5nm)</td><td colspan="7">Zen 5 &quot;Turin&quot; (T-4nm)</td><td colspan="4">Zen 6 &quot;Venice&quot; (T-2nm)</td><td colspan="4">Zen 7 &quot;Verano&quot; (T-A16)</td><td></td><td></td></tr><tr><td>AMD (EPYC C)</td><td colspan="4">Zen 4c &quot;Bergamo&quot; (T-5nm)</td><td colspan="7">Zen 5c &quot;Turin Dense&quot; (T-3nm)</td><td colspan="6">Zen 6c (T-2nm)</td><td></td><td></td><td></td></tr><tr><td>INTC (Xeon P)</td><td colspan="2">&quot;Emerald Rapids&quot; (I-7)</td><td colspan="4">&quot;Granite Rapids&quot; (I-3) (HVM - 1H25)</td><td colspan="8">&quot;Diamond Rapids&quot; (I-18A)</td><td colspan="4">&quot;Coral Rapids&quot; (I-18A-P)</td><td></td><td></td></tr><tr><td>INTC (Xeon E)</td><td></td><td colspan="6">&quot;Sierra Forest&quot; (I-3)</td><td colspan="5">&quot;Clearwater Forest&quot; (I-18A)</td><td colspan="6"></td><td></td><td></td></tr><tr><td>NVDA</td><td colspan="9">&quot;Grace&quot; (T-4nm)</td><td colspan="8">&quot;Vera&quot; (T-3nm)</td><td></td><td></td><td></td></tr><tr><td>ARM</td><td colspan="11"></td><td colspan="7">&quot;AGI&quot; (T-3nm)</td><td></td><td></td></tr></table>

Source: BofA Global Research estimates   
BofA GLOBAL RESEARCH

# INTC Server Opportunity

Alongside the increased overall TAM, we see similarly increased INTC server CPU opportunity over time given its sticky enterprise customer base (35-40% of total workload today), as well as its upcoming partnership with NVDA to produce traditional DGX form-factor Rubin GPU platform with INTC server CPUs. Meanwhile, we also see INTC ASPs to benefit over time given the ongoing CPU supply tightness (albeit at the expense of PC capacity) and improved mix (higher core-count every new generation).

Exhibit 12: INTC Server CPU sales could reach $22bn by CY28 from just $13bn in CY25   
Server CPU Sales Outlook (\$mn) and PC CPU Sales Outlook (\$mn)   
![](images/0cac2776255459a4131489fd414eaa4bad334b2e205b0857aa3c5da9de9ed282.jpg)  
Source: BofA Global Research estimates, Mercury Research   
BofA GLOBAL RESEARCH

Exhibit 13: We expect INTC Server units/ASPs are expected to rise over time   
Server CPU Units Outlook (mn) and Server ASP Outlook ($)   
![](images/a82942cb920d4583d85386c80804da04a25f6d38746b8129f63cc2b26d36976c.jpg)  
Source: BofA Global Research estimates, Mercury Research   
BofA GLOBAL RESEARCH

# End Market Poster

The next exhibit shows relative exposure of major semiconductor companies by end market, including for companies exposed to PC and data center markets.

Exhibit 14: Relative exposure of major semiconductor companies by end market, including for companies exposed to PC and data center markets End Market Poster   

<table><tr><td rowspan="2">Company</td><td rowspan="2">Ticker</td><td rowspan="2" colspan="2">Indus-trial</td><td rowspan="2">Cons-umer</td><td rowspan="2">PC</td><td rowspan="2">Smart-phone</td><td colspan="2">Data Ctr.</td><td rowspan="2">Networking</td><td rowspan="2">Mobile</td><td rowspan="2">Infra</td><td rowspan="2">Key Customers</td><td rowspan="2">Key Products</td></tr><tr><td colspan="2">Data Ctr.</td></tr><tr><td>Advanced Micro Devices</td><td>AMD</td><td>2%</td><td>4%</td><td>6%</td><td>25%</td><td>2%</td><td>59%</td><td>1%</td><td>2%</td><td>Meta, OpenAI, Oracle, HP, Sony</td><td>PC/Server CPU, AI GPU, FPGA</td><td></td><td></td></tr><tr><td>Allegro Microsystems</td><td>ALGM</td><td>71%</td><td>25%</td><td>0%</td><td>0%</td><td>0%</td><td>4%</td><td>0%</td><td>0%</td><td>-</td><td>Magnetic Sensors, Power Mgmt ICs</td><td></td><td></td></tr><tr><td>Ambarella</td><td>AMBA</td><td>22%</td><td>39%</td><td>39%</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td><td>Motorola, Bosch, Amazon</td><td>Video and Image Processors</td><td></td><td></td></tr><tr><td>ams OSRAM</td><td>AMS</td><td>38%</td><td>34%</td><td>4%</td><td>1%</td><td>20%</td><td>3%</td><td>0%</td><td>0%</td><td>Apple</td><td>LEDs, Optical</td><td></td><td></td></tr><tr><td>Analog Devices</td><td>ADI</td><td>27%</td><td>46%</td><td>7%</td><td>2%</td><td>5%</td><td>4%</td><td>3%</td><td>6%</td><td>Apple</td><td>High-End Mixed Signal Analog</td><td></td><td></td></tr><tr><td>Arm Holdings (Royalties)</td><td>ARM</td><td>6%</td><td>1%</td><td>16%</td><td>3%</td><td>51%</td><td>23%</td><td>0%</td><td>0%</td><td>Qualcomm, MediaTek, Microsoft</td><td>CPU, CPU IP Licensing</td><td></td><td></td></tr><tr><td>Broadcom (Semis)</td><td>AVGO</td><td>1%</td><td>1%</td><td>3%</td><td>0%</td><td>9%</td><td>56%</td><td>30%</td><td>0%</td><td>Google, Anthropic, Apple, Meta</td><td>AI ASIC, AI Networking, RF, Storage</td><td></td><td></td></tr><tr><td>Cirrus Logic</td><td>CRUS</td><td>1%</td><td>0%</td><td>8%</td><td>13%</td><td>77%</td><td>0%</td><td>0%</td><td>0%</td><td>Apple, Samsung, Xiaomi</td><td>Audio Codec, Amplifiers, Power Mgmt</td><td></td><td></td></tr><tr><td>Coherent</td><td>COHR</td><td>0%</td><td>17%</td><td>0%</td><td>1%</td><td>7%</td><td>0%</td><td>75%</td><td>0%</td><td>HPE, Cisco, Dell, Apple</td><td>Specialty lasers, Optical Switches, Tx</td><td></td><td></td></tr><tr><td>ChangXin Memory (CXMT)</td><td>-</td><td>0%</td><td>1%</td><td>9%</td><td>2%</td><td>64%</td><td>24%</td><td>0%</td><td>0%</td><td>Chinese OEMs</td><td>DRAM</td><td></td><td></td></tr><tr><td>Diodes</td><td>DIOD</td><td>17%</td><td>28%</td><td>20%</td><td>5%</td><td>8%</td><td>12%</td><td>5%</td><td>5%</td><td>Apple</td><td>Analog, Discrete</td><td></td><td></td></tr><tr><td>GlobalFoundries</td><td>GFS</td><td>26%</td><td>20%</td><td>0%</td><td>3%</td><td>39%</td><td>5%</td><td>8%</td><td>0%</td><td>Qualcomm, AMD, MediaTek</td><td>Foundry Services</td><td></td><td></td></tr><tr><td>HiSilicon</td><td>-</td><td>4%</td><td>12%</td><td>7%</td><td>0%</td><td>41%</td><td>22%</td><td>8%</td><td>6%</td><td>Huawei, Chinese OEMs</td><td>CPU/SocC</td><td></td><td></td></tr><tr><td>Infineon Technologies</td><td>IFX</td><td>58%</td><td>20%</td><td>7%</td><td>1%</td><td>3%</td><td>11%</td><td>0%</td><td>0%</td><td>Siemens, BYD, Bosch, Conti, ZF</td><td>MCU, Discrete, Sensors</td><td></td><td></td></tr><tr><td>InnoLight</td><td>300308 CH</td><td>3%</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td><td>90%</td><td>7%</td><td>0%</td><td>Google, Nvidia, AMZN, META, MSFT</td><td>Optical Transceivers</td><td></td><td></td></tr><tr><td>Intel</td><td>INTC</td><td>0%</td><td>2%</td><td>0%</td><td>55%</td><td>0%</td><td>32%</td><td>7%</td><td>3%</td><td>Dell, Lenovo, HP, Amazon</td><td>PC/Server CPU, Foundry Services</td><td></td><td></td></tr><tr><td>Kioxia</td><td>285AJT</td><td>0%</td><td>0%</td><td>4%</td><td>15%</td><td>33%</td><td>48%</td><td>0%</td><td>0%</td><td>Apple, Dell, Lenovo</td><td>NAND, SSD</td><td></td><td></td></tr><tr><td>Lattice Semiconductor</td><td>LSCC</td><td>2%</td><td>31%</td><td>6%</td><td>2%</td><td>0%</td><td>44%</td><td>12%</td><td>3%</td><td>Arrow, Weikeng, Macnica</td><td>Low-power, mid-range FPGA</td><td></td><td></td></tr><tr><td>Lumentum</td><td>LITE</td><td>0%</td><td>9%</td><td>0%</td><td>0%</td><td>4%</td><td>0%</td><td>87%</td><td>0%</td><td>Google, Ciena, Apple</td><td>Lasers, Optical Switches, Tx</td><td></td><td></td></tr><tr><td>M/A-COM Technology Solutions</td><td>MTSI</td><td>4%</td><td>39%</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td><td>36%</td><td>21%</td><td>Defense, SpaceX (Starlink)</td><td>Power RF, Optical Discrete</td><td></td><td></td></tr><tr><td>Marvell Technology</td><td>MRVL</td><td>1%</td><td>0%</td><td>1%</td><td>0%</td><td>0%</td><td>14%</td><td>65%</td><td>19%</td><td>Amazon, Microsoft, Google, Dell</td><td>AI Connectivity, AI ASIC, Storage, DPU</td><td></td><td></td></tr><tr><td>MaxLinear</td><td>MXL</td><td>0%</td><td>24%</td><td>21%</td><td>2%</td><td>9%</td><td>0%</td><td>32%</td><td>12%</td><td>CommScope</td><td>Wi-Fi, Optical, Transceivers</td><td></td><td></td></tr><tr><td>MediaTek</td><td>2454 TT</td><td>2%</td><td>1%</td><td>10%</td><td>5%</td><td>65%</td><td>5%</td><td>0%</td><td>12%</td><td>Xiaomi, Samsung, Google</td><td>Modem, CPU/Soc, AI ASIC</td><td></td><td></td></tr><tr><td>Melexis</td><td>MELE</td><td>88%</td><td>7%</td><td>4%</td><td>0%</td><td>0%</td><td>0%</td><td>0%</td><td>1%</td><td>Bosch, Sensata</td><td>Sensors, Drivers</td><td></td><td></td></tr><tr><td>Microchip Technology</td><td>MCHP</td><td>14%</td><td>48%</td><td>9%</td><td>9%</td><td>0%</td><td>10%</td><td>0%</td><td>10%</td><td>-</td><td>MCU, Analog, FPGA</td><td></td><td></td></tr><tr><td>Micron Technology</td><td>MU</td><td>12%</td><td>3%</td><td>3%</td><td>14%</td><td>18%</td><td>46%</td><td>3%</td><td>1%</td><td>Nvidia, AMD, Apple, Dell</td><td>DRAM/HBM, NAND</td><td></td><td></td></tr><tr><td>Monolithic Power Systems</td><td>MPWR</td><td>21%</td><td>7%</td><td>9%</td><td>6%</td><td>0%</td><td>46%</td><td>8%</td><td>3%</td><td>-</td><td>Power Mgmt ICs, Power Modules</td><td></td><td></td></tr><tr><td>Murata Manufacturing</td><td>6981 JT</td><td>26%</td><td>13%</td><td>8%</td><td>7%</td><td>37%</td><td>-</td><td>7%</td><td>2%</td><td>-</td><td>Passives, MLCs, RF</td><td></td><td></td></tr><tr><td>Nanya Technology</td><td>2408 TT</td><td>3%</td><td>1%</td><td>50%</td><td>25%</td><td>13%</td><td>6%</td><td>1%</td><td>1%</td><td>OEMs, ADATA, Kingston</td><td>DRAM (Commodity, Low-Power)</td><td></td><td></td></tr><tr><td>Novatek</td><td>3034 TT</td><td>5%</td><td>4%</td><td>50%</td><td>0%</td><td>34%</td><td>0%</td><td>0%</td><td>8%</td><td>-</td><td>Display Driver ICs, Display SoC</td><td></td><td></td></tr><tr><td>Nvidia</td><td>NVDA</td><td>1%</td><td>0%</td><td>1%</td><td>4%</td><td>0%</td><td>79%</td><td>14%</td><td>0%</td><td>MSFT, Amazon, Meta, Dell, SMCI</td><td>GPU, CPU, DPU, AI Networking</td><td></td><td></td></tr><tr><td>NXP Semiconductors</td><td>NXPI</td><td>59%</td><td>10%</td><td>9%</td><td>0%</td><td>12%</td><td>0%</td><td>0%</td><td>10%</td><td>Continental, Apple</td><td>MCU, Power RF, Connectivity, Discrete</td><td></td><td></td></tr><tr><td>Onsemi</td><td>ON</td><td>56%</td><td>25%</td><td>4%</td><td>2%</td><td>2%</td><td>4%</td><td>2%</td><td>5%</td><td>-</td><td>Analog, Power Discrete, Image Sensors</td><td></td><td></td></tr><tr><td>Qorvo</td><td>QRVO</td><td>2%</td><td>14%</td><td>7%</td><td>0%</td><td>70%</td><td>1%</td><td>3%</td><td>3%</td><td>Apple, Samsung</td><td>RF, GaN Amplifiers, UWB modules</td><td></td><td></td></tr><tr><td>Qualcomm</td><td>QCOM</td><td>11%</td><td>1%</td><td>15%</td><td>4%</td><td>68%</td><td>0%</td><td>0%</td><td>1%</td><td>Apple, Samsung, Xiaomi, Meta</td><td>Mobile SoC, RF, Modem, PC/DC CPU</td><td></td><td></td></tr><tr><td>Renesas Electronics</td><td>6723 JT</td><td>48%</td><td>16%</td><td>3%</td><td>0%</td><td>15%</td><td>12%</td><td>4%</td><td>2%</td><td>Denso, Apple</td><td>MCU, Analog, Power Mgmt</td><td></td><td></td></tr><tr><td>ROHM</td><td>6963 JT</td><td>49%</td><td>12%</td><td>23%</td><td>6%</td><td>4%</td><td>5%</td><td>1%</td><td>1%</td><td>-</td><td>Power Discrete, Power Mgmt ICs</td><td></td><td></td></tr><tr><td>Samsung Electronics</td><td>005930 KS</td><td>2%</td><td>1%</td><td>3%</td><td>13%</td><td>27%</td><td>52%</td><td>1%</td><td>1%</td><td>Nvidia, AMD, Google, AWS, Apple</td><td>DRAM, NAND, CIS, DDI</td><td></td><td></td></tr><tr><td>Sandisk</td><td>SDNK</td><td>3%</td><td>3%</td><td>30%</td><td>32%</td><td>18%</td><td>15%</td><td>0%</td><td>0%</td><td>-</td><td>NAND, SSD</td><td></td><td></td></tr><tr><td>Semtech</td><td>SMTC</td><td>3%</td><td>41%</td><td>8%</td><td>5%</td><td>3%</td><td>8%</td><td>26%</td><td>6%</td><td>Trend-tek, Frontek, Samsung</td><td>Analog, Power Mgmt, Discrete</td><td></td><td></td></tr><tr><td>Silicon Motion</td><td>SIMO</td><td>2%</td><td>1%</td><td>1%</td><td>63%</td><td>23%</td><td>8%</td><td>1%</td><td>1%</td><td>OEMs, Nvidia, SK Hynix, Micron</td><td>Controller IC</td><td></td><td></td></tr><tr><td>SK Hynix</td><td>000660 KS</td><td>1%</td><td>1%</td><td>1%</td><td>13%</td><td>18%</td><td>64%</td><td>1%</td><td>1%</td><td>NVDA, AMD, Google, AWS, Apple</td><td>DRAM, NAND</td><td></td><td></td></tr><tr><td>Skyworks Solutions</td><td>SWKS</td><td>7%</td><td>4%</td><td>11%</td><td>4%</td><td>66%</td><td>1%</td><td>5%</td><td>2%</td><td>Apple, Samsung</td><td>RF, BAW Filters, Power Mgmt, Tuners</td><td></td><td></td></tr><tr><td>Semi Manufacturing Int&#x27;l (SMIC)</td><td>981 HK</td><td>8%</td><td>3%</td><td>43%</td><td>15%</td><td>23%</td><td>2%</td><td>6%</td><td>0%</td><td>Huawei, GigaDevice, China fabless</td><td>Foundry Services</td><td></td><td></td></tr><tr><td>Sony (Electronics Related)</td><td>-</td><td>5%</td><td>2%</td><td>13%</td><td>0%</td><td>80%</td><td>0%</td><td>0%</td><td>0%</td><td>Apple, Samsung</td><td>Image Sensors</td><td></td><td></td></tr><tr><td>STMicroelectronics</td><td>STM</td><td>36%</td><td>17%</td><td>8%</td><td>3%</td><td>18%</td><td>6%</td><td>0%</td><td>12%</td><td>Apple, Samsung, Tesla</td><td>MCU, Analog, Discrete, Sensors</td><td></td><td></td></tr><tr><td>Synaptics</td><td>SYNA</td><td>9%</td><td>10%</td><td>39%</td><td>21%</td><td>15%</td><td>0%</td><td>6%</td><td>0%</td><td>Samsung, OEMs</td><td>Display Driver ICs, Touch Sensors</td><td></td><td></td></tr><tr><td>Taiwan Semi Manufacturing</td><td>TSM</td><td>6%</td><td>6%</td><td>6%</td><td>7%</td><td>30%</td><td>28%</td><td>10%</td><td>7%</td><td>Apple, Nvidia, AMD, Qualcomm</td><td>Foundry Services</td><td></td><td></td></tr><tr><td>Texas Instruments</td><td>TXN</td><td>27%</td><td>37%</td><td>4%</td><td>5%</td><td>7%</td><td>11%</td><td>2%</td><td>6%</td><td>Apple</td><td>Analog ICs, Power Mgmt ICs, MCU</td><td></td><td></td></tr><tr><td>Vishay</td><td>VSH</td><td>35%</td><td>38%</td><td>8%</td><td>3%</td><td>1%</td><td>6%</td><td>8%</td><td>0%</td><td>-</td><td>Discrete, Passives, Optical</td><td></td><td></td></tr><tr><td>Yangtze Memory (YMTC)</td><td>-</td><td>0%</td><td>0%</td><td>1%</td><td>16%</td><td>55%</td><td>22%</td><td>3%</td><td>2%</td><td>Chinese OEMs</td><td>NAND, SSD</td><td></td><td></td></tr></table>

Source: BofA Global Research   
BofA GLOBAL RESEARCH

# Glossary:

AVGO: Broadcom

NVDA: Nvidia

AMD: Advanced Micro Devices

ARM: Arm Holdings

INTC: Intel

MRVL: Marvell

GOQL: Google

GCP: Google Cloud Platform

META: Meta Platforms

MSFT: Microsoft

AMZN: Amazon

AWS: Amazon Web Services

GCP: Google Cloud Platform

ORCL:Oracle

CSP: Cloud Service Provider

AGI: Artificial General Intelligence

TSMC: Taiwan Semiconductor Manufacturing Company

GPU: Graphics Processing Unit

CPU/MPU: Central/Micro Processing Unit

TPU: Tensor Processing Unit

ASIC: Application-Specific Integrated Circuit

MTIA: Meta Training and Inference Accelerator

ASP: Average Selling Price

DT: desktop

EDA: electronic design automation

GR: Granite Rapids

IDC: International Data Corporation

IDM: integrated device manufacturer

IP: intellectual property

NB: notebook

Nm: nanometer

NVDA: Nvidia

PC: personal computer

SKU: stock keeping unit

TOPS: trillions of operations per second

WS: workstation

TFLOP: Teraflop

PFLOP: Petaflop

EFLOP: Exaflop

HBM: High-Bandwidth Memory

NVL: NVLink

GB200/300: Grace Blackwell 200/300

SKU: Stock Keeping Unit

ESUN: Ethernet for Scale-Up Networking

IF: InfiniBand

SUE: Scale-Up Ethernet

UEC: Ultra Ethernet Consortium

AI: Artificial Intelligence

TAM: Total Addressable Market

GW: Gigawatt

MW: Megawatt

W: Watt

kW: Kilowatt

perf: Performance

TCO: Total Cost of Ownership

FP: Floating Point

NVFP: Nvidia Floating Point

CUDA: Compute Unified Device Architecture

JAX: JAX library (Google/Nvidia)

XLA: Accelerated Linear Algebra

OEM: Original Equipment Manufacturer

LLM: Large Language Model

DC: Data Center

CoWoS: Chip-on-Wafer-on-Substrate

Trn: Trainium

NIC: Network Interface Card

SAM: Serviceable Addressable Market

KV:KeyValue

SRAM: Static Random Access Memory

CXL: Compute Express Link

RAM: Random Access Memory

DDR: Dual-Data Rate

LPDDR: Low-Power Dual-Data Rate

DIMM: Dual In-Line Memory Module

GDDR: Graphics Double Data Rate

NVMe: Non-Volatile Memory Express

DRAM: Dynamic Random Access Memory

P+E: Performance+Efficiency

HPC: High-Performance Computing

IC: Integrated Circuit

Tx: Transceiver

LED: Light-Emitting Diode

RF: Radio Frequency

SSD: Solid State Drive

SoC: System-on-Chip

MCU: Microcontroller Unit

MLCC: Multi-Layer Ceramic Capacitor

UWB: Ultrawide Band

DPU: Data Processing Unit

CIS: CMOS Image Sensor

CMOS: Complementary Metal Oxide Semiconductor

DDI: Device Driver Interface

BAW: Bulk Acoustic Wave

# Exhibit 15: Stocks mentioned

Prices and ratings for stocks mentioned in this report

BofA Ticker

AMD

ARM

INTC

Bloomberg ticker

AMD US

ARM US

INTC US

Company name

Advanced Micro

Arm Holdings

Intel

Price

US$ 278.26

US$ 162.33

US$ 68.5

Rating

C-1-9

C-2-9

C-3-9

Source: BofA Global Research

BofA GLOBAL RESEARCH

# Price objective basis & risk

# Advanced Micro Devices, Inc (AMD)

Our $\$ 310$ PO is based on 29x our 2027E non- GAAP EPS. Our PO basis is towards the middle of AMD's historical 13x- 58x range, justified by AI growth and CPU share gains offset by slower growth in cyclical embedded/console markets.

Downside risks: 1) Execution on first rack-scale product (MI400 Series), 2)

Timing/Magnitude of Middle East AI Projects, 3) Lumpy nature of consumer and enterprise spending that could create delays in acceptance and success of new products, 4) High reliance on one outsourced manufacturing partner, 5) Maturity of current game console cycle.

Upside risks are greater share gain potential in the PC and server processor market against competitors.

# Arm Holdings (ARM)

We assign a $180 PO, which is based on 69x our CY27E non-GAAP EPS. Our PO basis is towards the middle of the 35x-92x historical trading range given increasing SoftBank dependence and opex ramp, though we flag longer-term data center content and silicon/chiplet opportunities. This basis is also in-line with 2x-3x PEG framework for IP/EDA peers.

Upside risks: 1) better than expected smartphone/PC/server unit shipment, 2) faster adoption of higher-royalty rate v9 and CSS IP at customers, 3) share gains in emerging ARM-based PC/server CPUs, 4) further proliferation of AI data centers and hyperscale-specific custom products, 5) Qualcomm/Nuvia content expansion post-settlement, 6) small floating volume.

Downside risks: 1) historically cyclical nature of semiconductor units, 2) high exposure to mature smartphone market, 3) competition against established x86 in the data center, 4) emerging competition from RISC-V in low-end consumer markets, 5) rising geopolitical tensions and deterioration of Arm China relationship, 6) ongoing Qualcomm/Nuvia litigation, 7) small trading float.

# Intel (INTC)

Our $\$ 48$ price objective is based on 3.7x our 2028E EV/S. Our PO basis is within the 1.7x- 4x historical range which we view as appropriate given increasing server CPU opportunity, offset by near-/medium- term manufacturing and external foundry uncertainties.

Upside risks to our price objective are 1) key external foundry packaging/wafer deals that could significantly boost sales/utilization, 2) greater than expected yields/ramps at 18A and upcoming 14A nodes, resulting in greater GM/utilization profile, 3) stronger than expected PC market from Windows 10 refresh or AI uplift, 4) geopolitical tensions boosting sentiment for domestic manufacturing asset.

Downside risks to our price objective are 1) lower than yield/ramp at Intel Foundry, particularly for its new 18A and upcoming 14A nodes, 2) lack of material external foundry customer in wafer processing, 3) weaker-than-expected trends in a mature PC market, which is largest revenue generator for Intel, 4) accelerated share loss to major CPU competitors.

# Analyst Certification

I, Vivek Arya, hereby certify that the views expressed in this research report accurately reflect my personal views about the subject securities and issuers. I also certify that no part of my compensation was, is, or will be, directly or indirectly, related to the specific recommendations or view expressed in this research report.

# Special Disclosures

BofA Securities is currently acting as joint financial advisor to ABB Ltd in connection with the sale of its Robotics Division to SoftBank Group Corp, which was announced on October 8, 2025.

US - Semiconductors and Semiconductor Capital Equipment Coverage Cluster   

<table><tr><td>Investment rating</td><td>Company</td><td>BofA Ticker</td><td>Bloomberg symbol</td><td>Analyst</td></tr><tr><td>BUY</td><td></td><td></td><td></td><td></td></tr><tr><td></td><td>Advanced Energy Industries</td><td>AEIS</td><td>AEIS US</td><td>Duksan Jang</td></tr><tr><td></td><td>Advanced Micro Devices, Inc</td><td>AMD</td><td>AMD US</td><td>Vivek Arya</td></tr><tr><td></td><td>Allegro Microsystems</td><td>ALGM</td><td>ALGM US</td><td>Vivek Arya</td></tr><tr><td></td><td>Analog Devices Inc.</td><td>ADI</td><td>ADI US</td><td>Vivek Arya</td></tr><tr><td></td><td>Applied Materials, Inc.</td><td>AMAT</td><td>AMAT US</td><td>Vivek Arya</td></tr><tr><td></td><td>Broadcom Inc</td><td>AVGO</td><td>AVGO US</td><td>Vivek Arya</td></tr><tr><td></td><td>Cadence</td><td>CDNS</td><td>CDNS US</td><td>Vivek Arya</td></tr><tr><td></td><td>Camtek</td><td>CAMT</td><td>CAMT US</td><td>Michael Mani</td></tr><tr><td></td><td>Credo Technology</td><td>CRDO</td><td>CRDO US</td><td>Vivek Arya</td></tr><tr><td></td><td>KLA Corporation</td><td>KLAC</td><td>KLAC US</td><td>Vivek Arya</td></tr><tr><td></td><td>Lam Research Corp.</td><td>LRCX</td><td>LRCX US</td><td>Vivek Arya</td></tr><tr><td></td><td>M/A-Com</td><td>MTSI</td><td>MTSI US</td><td>Vivek Arya</td></tr><tr><td></td><td>Marvell Technology, Inc.</td><td>MRVL</td><td>MRVL US</td><td>Vivek Arya</td></tr><tr><td></td><td>Microchip</td><td>MCHP</td><td>MCHP US</td><td>Vivek Arya</td></tr><tr><td></td><td>Micron Technology, Inc</td><td>MU</td><td>MU US</td><td>Vivek Arya</td></tr><tr><td></td><td>MKS Instruments</td><td>MKSI</td><td>MKSI US</td><td>Michael Mani</td></tr><tr><td></td><td>Nova</td><td>NVMI</td><td>NVMI US</td><td>Michael Mani</td></tr><tr><td></td><td>NVIDIA Corporation</td><td>NVDA</td><td>NVDA US</td><td>Vivek Arya</td></tr><tr><td></td><td>onsemi</td><td>ON</td><td>ON US</td><td>Vivek Arya</td></tr><tr><td></td><td>Synopsys</td><td>SNPS</td><td>SNPS US</td><td>Vivek Arya</td></tr><tr><td></td><td>Teradyne</td><td>TER</td><td>TER US</td><td>Vivek Arya</td></tr><tr><td>NEUTRAL</td><td></td><td></td><td></td><td></td></tr><tr><td></td><td>Ambarella</td><td>AMBA</td><td>AMBA US</td><td>Vivek Arya</td></tr><tr><td></td><td>Ambiq Micro, Inc.</td><td>AMBQ</td><td>AMBQ US</td><td>Vivek Arya</td></tr><tr><td></td><td>Arm Holdings</td><td>ARM</td><td>ARM US</td><td>Vivek Arya</td></tr><tr><td></td><td>Astera Labs Inc</td><td>ALAB</td><td>ALAB US</td><td>Vivek Arya</td></tr><tr><td></td><td>Coherent Corp</td><td>COHR</td><td>COHR US</td><td>Vivek Arya</td></tr><tr><td></td><td>Lumentum Holdings</td><td>LITE</td><td>LITE US</td><td>Vivek Arya</td></tr><tr><td></td><td>NXP Semiconductors NV</td><td>NXPI</td><td>NXPI US</td><td>Vivek Arya</td></tr><tr><td></td><td>Texas Instruments Inc.</td><td>TXN</td><td>TXN US</td><td>Vivek Arya</td></tr><tr><td>UNDERPERFORM</td><td></td><td></td><td></td><td></td></tr><tr><td></td><td>Axcelis Technologies</td><td>ACLS</td><td>ACLS US</td><td>Duksan Jang</td></tr><tr><td></td><td>GlobalFoundries</td><td>GFS</td><td>GFS US</td><td>Vivek Arya</td></tr><tr><td></td><td>Intel</td><td>INTC</td><td>INTC US</td><td>Vivek Arya</td></tr><tr><td></td><td>Lattice Semiconductor</td><td>LSCC</td><td>LSCC US</td><td>Duksan Jang</td></tr><tr><td></td><td>Qualcomm</td><td>QCOM</td><td>QCOM US</td><td>Vivek Arya</td></tr><tr><td></td><td>Skyworks Solutions, Inc.</td><td>SWKS</td><td>SWKS US</td><td>Vivek Arya</td></tr><tr><td>RVW</td><td></td><td></td><td></td><td></td></tr><tr><td></td><td>Wolfspeed Inc</td><td>WOLF</td><td>WOLF US</td><td>Vivek Arya</td></tr></table>

# Disclosures

Important Disclosures

Advanced Micro (AMD) Price Chart   
![](images/8b830e9848c42134429deaae5fea53bb6ed229500ae047b4ce24544967e5183f.jpg)  
B: Buy, N: Neutral, U: Underperform, PO: Price Objective, NA: No longer valid, NR: No Rating

The Investment Opinion System is contained at the end of the report under the heading "Fundamental Equity Opinion Key". Dark grey shading indicates the security is restricted with the opinion suspended. Medium grey shading indicates the security is under review with the opinion withdrawn. Light grey shading indicates the security is not covered. Chart is current as of a date no more than one trading day prior to the date of the report.

Arm Holdings (ARM) Price Chart   
![](images/0c624bc0bfeb50f69a6e2fd440da23a3e9292ff40f339086f268930a343ba4fa.jpg)  
B: Buy, N: Neutral, U: Underperform, PO: Price Objective, NA: No longer valid, NR: No Rating

The Investment Opinion System is contained at the end of the report under the heading "Fundamental Equity Opinion Key". Dark grey shading indicates the security is restricted with the opinion suspended. Medium grey shading indicates the security is under review with the opinion withdrawn. Light grey shading indicates the security is not covered. Chart is current as of a date no more than one trading day prior to the date of the report.

Intel (INTC) Price Chart   
![](images/e3332ba4c3cc2d15d31a1a5331ec56611c32632089e13d9759e8f42740a96a79.jpg)  
B: Buy, N: Neutral, U: Underperform, PO: Price Objective, NA: No longer valid, NR: No Rating

The Investment Opinion System is contained at the end of the report under the heading "Fundamental Equity Opinion Key". Dark grey shading indicates the security is restricted with the opinion suspended. Medium grey shading indicates the security is under review with the opinion withdrawn. Light grey shading indicates the security is not covered. Chart is current as of a date no more than one trading day prior to the date of the report.

Equity Investment Rating Distribution: Technology Group (as of 31 Mar 2026)   

<table><tr><td>Coverage Universe</td><td>Count</td><td>Percent</td><td>\(Inv. Banking\ Relationships^{R1}\)</td><td>Count</td><td>Percent</td></tr><tr><td>Buy</td><td>234</td><td>58.50%</td><td>Buy</td><td>123</td><td>52.56%</td></tr><tr><td>Hold</td><td>90</td><td>22.50%</td><td>Hold</td><td>43</td><td>47.78%</td></tr><tr><td>Sell</td><td>76</td><td>19.00%</td><td>Sell</td><td>23</td><td>30.26%</td></tr></table>

Equity Investment Rating Distribution: Global Group (as of 31 Mar 2026)   

<table><tr><td>Coverage Universe</td><td>Count</td><td>Percent</td><td>Inv. Banking Relationships R1</td><td>Count</td><td>Percent</td></tr><tr><td>Buy</td><td>1993</td><td>55.76%</td><td>Buy</td><td>1186</td><td>59.51%</td></tr><tr><td>Hold</td><td>821</td><td>22.97%</td><td>Hold</td><td>509</td><td>62.00%</td></tr><tr><td>Sell</td><td>760</td><td>21.26%</td><td>Sell</td><td>400</td><td>52.63%</td></tr></table>

R1 Issuers that were investment banking clients of BofA Securities or one of its affiliates within the past 12 months. For purposes of this Investment Rating Distribution, the coverage universe includes only stocks. A stock rated Neutral is included as a Hold, and a stock rated Underperform is included as a Sell.

FUNDAMENTAL EQUITY OPINION KEY: Opinions include a Volatility Risk Rating, an Investment Rating and an Income Rating. VOLATILITY RISK RATINGS, indicators of potential price fluctuation, are: A - Low, B - Medium and C - High. INVESTMENT RATINGS reflect the analyst's assessment of both a stock's absolute total return potential as well as its attractiveness for investment relative to other stocks within its Coverage Cluster (defined below). Our investment ratings are: 1 - Buy stocks are expected to have a total return of at least $10\%$ and are the most attractive stocks in the coverage cluster; 2 - Neutral stocks are expected to remain flat or increase in value and are less attractive than Buy rated stocks and 3 - Underperform stocks are the least attractive stocks in a coverage cluster. An investment rating of 6 (No Rating) indicates that a stock is no longer trading on the basis of fundamentals. Analysts assign investment ratings considering, among other things, the 0-12 month total return expectation for a stock and the firm's guidelines for ratings dispersions (shown in the table below). The current price objective for a stock should be referenced to better understand the total return expectation at any given time. The price objective reflects the analyst's view of the potential price appreciation (depreciation).

<table><tr><td>Investment rating</td><td>Total return expectation (within 12-month period of date of initial rating)</td><td>Ratings dispersion guidelines for coverage clusterR2</td></tr><tr><td>Buy</td><td>≥ 10%</td><td>≤ 70%</td></tr><tr><td>Neutral</td><td>≥ 0%</td><td>≤ 30%</td></tr><tr><td>Underperform</td><td>N/A</td><td>≥ 20%</td></tr></table>

R2 Ratings dispersions may vary from time to time where BofA Global Research believes it better reflects the investment prospects of stocks in a Coverage Cluster.

INCOME RATINGS, indicators of potential cash dividends, are: 7 - same/higher (dividend considered to be secure), 8 - same/ lower (dividend not considered to be secure) and 9 - pays no cash dividend. Coverage Cluster is comprised of stocks covered by a single analyst or two or more analysts sharing a common industry, sector, region or other classification(s). A stock's coverage cluster is included in the most recent BofA Global Research report referencing the stock.

Price Chants for the securities referenced in this research report are available on the Price Charts website, or call 1-800-MERRILL to have them mailed.

BofAS or one of its affiliates acts as a market maker for the equity securities recommended in the report: Advanced Micro, Arm Holdings, Intel.

The issuer is or was, within the last 12 months, an investment banking client of BofAS and/or one or more of its affiliates: Advanced Micro, Arm Holdings, Intel.

BofAS or an affiliate has received compensation from the issuer for non-investment banking services or products within the past 12 months: Advanced Micro, Arm Holdings, Intel.

The issuer is or was, within the last 12 months, a non-securities business client of BofAS and/or one or more of its affiliates: Advanced Micro, Arm Holdings, Intel.

BofAS or an affiliate has received compensation for investment banking services from this issuer within the past 12 months: Advanced Micro, Arm Holdings, Intel.

BofAS or an affiliate expects to receive or intends to seek compensation for investment banking services from this issuer or an affiliate of the issuer within the next three months: Advanced Micro, Arm Holdings, Intel.

BofAS or one of its affiliates is willing to sell to, or buy from, clients the common equity of the issuer on a principal basis: Advanced Micro, Arm Holdings, Intel.

The issuer is or was, within the last 12 months, a securities business client (non-investment banking) of BofAS and/or one or more of its affiliates: Advanced Micro, Arm Holdings, Intel.

BofA Global Research personnel (including the analyst(s) responsible for this report) receive compensation based upon, among other factors, the overall profitability of Bank of America

Corporation, including profits derived from investment banking. The analyst(s) responsible for this report may also receive compensation based upon, among other factors, the overall profitability of the Bank's sales and trading businesses relating to the class of securities or financial instruments for which such analyst is responsible.

# Other Important Disclosures

From time to time research analysts conduct site visits of covered issuers. BofA Global Research policies prohibit research analysts from accepting payment or reimbursement for travel expenses from the issuer for such visits.

Prices are indicative and for information purposes only. Except as otherwise stated in the report, for any recommendation in relation to an equity security, the price referenced is the publicly traded price of the security as of close of business on the day prior to the date of the report or, if the report is published during intraday trading, the price referenced is indicative of the traded price as of the date and time of the report and in relation to a debt security (including equity preferred and CDS), prices are indicative as of the date and time of the report and are from various sources including BofA Securities trading desks.

The date and time of completion of the production of any recommendation in this report shall be the date and time of dissemination of this report as recorded in the report timestamp.

Recipients who are not institutional investors or market professionals should seek the advice of their independent financial advisor before considering information in this report in connection with any investment decision, or for a necessary explanation of its contents.

Officers of BofAS or one or more of its affiliates (other than research analysts) may have a financial interest in securities of the issuer(s) or in related investments.

Refer to BofA Global Research policies relating to conflicts of interest.

"BoA Secuies" includes BofA Securities, Inc. ("BofAS") and its affiliates. Investors should contact their BofA Securities representative or Merrill Global Wealth Management financial advisor if they have questions concerning this report or concerning the appropriateness of any investment idea described herein for such investor. "BofA Securities" is a global brand for BofA Global Research.

Information relating to Non-US affiliates of BofA Securities and Distribution of Affiliate Research Reports:

BofAS and/or Merrill Lynch, Pierce, Fenner & Smith Incorporated ("MLPF&S") may in the future distribute, information of the following non-US affiliates in the US (short name: legal name, regulator): Merrill Lynch (South Africa): Merrill Lynch South Africa (Pty) Ltd., regulated by the Financial Sector Conduct Authority; MLI (UK): Merrill Lynch International, regulated by the Financial Conduct Authority (FCA) and the Prudential Regulation Authority (PRA); BofASE (France): BofA Securities Europe SA is authorized by the Autorité de Contrôle Prudentiel et de Résolution (ACPR) and regulated by the ACR and the Autorité des Marchés Financiers (AMF). BofA Securities Europe SA ("BofASE") with registered address at 51, rue La Boétie, 75008 Paris is registered under no 842 602 690 RCS Paris. In accordance with the provisions of French Code Monétaire et Financier (Monetary and Financial Code), BofASE is an établissement de crédit et d'investissement (credit and investment institution) that is authorised and supervised by the European Central Bank and the Autorité de Contrôle Prudentiel et de Résolution (ACPR) and regulated by the ACR and the Autorité des Marchés Financiers. BofASE's share capital can be found at www.bofamil.com/BofASEclaimer: BofA Europe (Milan): Bank of America Europe Designated Activity Company, Milan

Branch, regulated by the Bank of Italy, the European Central Bank (ECB) and the Central Bank of Ireland (CBI); BofA Europe (Frankfurt): Bank of America Europe Designated Activity Company, Frankfurt Branch regulated by BaFin, the ECB and the CBI; BofA Europe (Zurich): Bank of America Europe Designated Activity Company, Zurich Branch, regulated by the Swiss Financial Market Supervisory Authority FINMA, the ECB and CBI; BofA Europe (Madrid): Bank of America Europe Designated Activity Company, Sucursal en España, regulated by the Bank of Spain, the ECB and the CBI; Merrill Lynch (Australia): Merrill Lynch Equities (Australia) Limited, regulated by the Australian Securities and Investments Commission; Merrill Lynch (Hong Kong): Merrill Lynch (Asia Pacific) Limited, regulated by the Hong Kong Securities and Futures Commission (HKSC); Merrill Lynch (Singapore): Merrill Lynch (Singapore) Pte Ltd, regulated by the Monetary Authority of Singapore (MAS); Merrill Lynch (Canada): Merrill Lynch Canada Inc, regulated by the Canadian Investment Regulatory Organization; Merrill Lynch (Mexico): Merrill Lynch Mexico, SA de CV, Casa de Bolsa, regulated by the Comisión Nacional Bancaria y de Valores; BofAS Japan: BofA Securities Japan Co., Ltd., regulated by the Financial Services Agency; Merrill Lynch (Seoul): Merrill Lynch International, LLC Seoul Branch, regulated by the Financial Supervisory Service; Merrill Lynch (Taiwan): Merrill Lynch Securities (Taiwan) Ltd., regulated by the Securities and Futures Bureau; BofAS India: BofA Securities India Limited, regulated by the Securities and Exchange Board of India (SEBI); Merrill Lynch (Israel): Merrill Lynch Israel Limited, regulated by Israel Securities Authority; Merrill Lynch (DIFC): Merrill Lynch International (DIFC Branch), regulated by the Dubai Financial Services Authority (DFSA); Merrill Lynch (Brazil): Merrill Lynch S.A. Corretora de Títulos e Valores Mobiliários, regulated by Comissão de Valores Mobiliários; Merrill Lynch KSA Company: Merrill Lynch Kingdom of Saudi Arabia Company, regulated by the Capital Market Authority. This information: has been approved for publication and is distributed in the United Kingdom (UK) to professional clients and eligible counterparties (as each is defined in the rules of the FCA and the PRA) by MLI (UK), which is authorized by the PRA and regulated by the FCA and the PRA - details about the extent of our regulation by the FCA and PRA are available from us on request; has been approved for publication and is distributed in the European Economic Area (EEA) by BofASE (France), which is authorized by the ACPR and regulated by the ACPR and the AMF; has been considered and distributed in Japan by BofAS Japan, a registered securities dealer under the Financial Instruments and Exchange Act in Japan, or its permitted affiliates; is issued and distributed in Hong Kong by Merrill Lynch (Hong Kong) which is regulated by HKSC; is issued and distributed in Taiwan by Merrill Lynch (Taiwan); is issued and distributed in India by BofAS India; and is issued and distributed in Singapore to institutional investors and/or accredited investors (each as defined under the Financial Advisers Regulations) by Merrill Lynch (Singapore) (Company Registration No 198602883D). Merrill Lynch (Singapore) is regulated by MAS. Merrill Lynch Equities (Australia) Limited (ABN 65 006 276 795), AFS License 235132 (MLEA) distributes this information in Australia only to 'Wholesale' clients as defined by s.761G of the Corporations Act 2001. With the exception of Bank of America N.A., Australia Branch, neither MLEA nor any of its affiliates involved in preparing this information is an Authorised Deposit-Taking Institution under the Banking Act 1959 nor regulated by the Australian Prudential Regulation Authority. No approval is required for publication or distribution of this information in Brazil and its local distribution is by Merrill Lynch (Brazil) in accordance with applicable regulations. Merrill Lynch (DIFC) is authorized and regulated by the DFSA. Information prepared and issued by Merrill Lynch (DIFC) is done so in accordance with the requirements of the DFSA conduct of business rules. BofA Europe (Frankfurt) distributes this information in Germany and is regulated by BaFin, the ECB and the CBI. BofA Securities entities, including BofA Europe and BofASE (France), may outsource/delegate the marketing and/or provision of certain research services or aspects of research services to other branches or members of the BofA Securities group. You may be contacted by a different BofA Securities entity acting for and on behalf of your service provider where permitted by applicable law. This does not change your service provider. Please refer to the Electronic Communications Disclaimers for further information.

This information has been prepared and issued by BofAS and/or one or more of its non-US affiliates. The author(s) of this information may not be licensed to carry on regulated activities in your jurisdiction and, if not licensed, do not hold themselves out as being able to do so. BofAS and/or MLPF&S is the distributor of this information in the US and accepts full responsibility for information distributed to BofAS and/or MLPF&S clients in the US by its non-US affiliates. Any US person receiving this information and wishing to effect any transaction in any security discussed herein should do so through BofAS and/or MLPF&S and not such foreign affiliates. Hong Kong recipients of this information should contact Merrill Lynch (Asia Pacific) Limited in respect of any matters relating to dealing in securities or provision of specific advice on securities or any other matters arising from, or in connection with, this information. Singapore recipients of this information should contact Merrill Lynch (Singapore) Pte Ltd in respect of any matters arising from, or in connection with, this information. For clients that are not accredited investors, expert investors or institutional investors Merrill Lynch (Singapore) Pte Ltd accepts full responsibility for the contents of this information distributed to such clients in Singapore.

# General Investment Related Disclosures:

Taiwan Readers: Neither the information nor any opinion expressed herein constitutes an offer or a solicitation of an offer to transact in any securities or other financial instrument. No part of this report may be used or reproduced or quoted in any manner whatsoever in Taiwan by the press or any other person without the express written consent of BofA Securities. This document provides general information only, and has been prepared for, and is intended for general distribution to, BofA Securities clients. Neither the information nor any opinion expressed constitutes an offer or an invitation to make an offer, to buy or sell any securities or other financial instrument or any derivative related to such securities or instruments (e.g., options, futures, warrants, and contracts for differences). This document is not intended to provide personal investment advice and it does not take into account the specific investment objectives, financial situation and the particular needs of, and is not directed to, any specific person(s). This document and its content do not constitute, and should not be considered to constitute, investment advice for purposes of ERISA, the US tax code, the Investment Advisers Act or otherwise. Investors should seek financial advice regarding the appropriateness of investing in financial instruments and implementing investment strategies discussed or recommended in this document and should understand that statements regarding future prospects may not be realized. Any decision to purchase or subscribe for securities in any offering must be based solely on existing public information on such security or the information in the prospectus or other offering document issued in connection with such offering, and not on this document. Securities and other financial instruments referred to herein, or recommended, offered or sold by BofA Securities, are not insured by the Federal Deposit Insurance Corporation and are not deposits or other obligations of any insured depository institution (including, Bank of America, N.A.). Investments in general and derivatives, in particular, involve numerous risks, including, among others, market risk, counterparty default risk and liquidity risk. No security, financial instrument or derivative is suitable for all investors. Digital assets are extremely speculative, volatile and are largely unregulated. In some cases, securities and other financial instruments may be difficult to value or sell and reliable information about the value or risks related to the security or financial instrument may be difficult to obtain. Investors should note that income from such securities and other financial instruments, if any, may fluctuate and that price or value of such securities and instruments may rise or fall and, in some cases, investors may lose their entire principal investment. Past performance is not necessarily a guide to future performance. Levels and basis for taxation may change.

This report may contain a short-term trading idea or recommendation, which highlights a specific near-term catalyst or event impacting the issuer or the market that is anticipated to have a short-term price impact on the equity securities of the issuer. Short-term trading ideas and recommendations are different from and do not affect a stock's fundamental equity rating, which reflects both a longer term total return expectation and attractiveness for investment relative to other stocks within its Coverage Cluster. Short-term trading ideas and recommendations may be more or less positive than a stock's fundamental equity rating.

BofA Securities is aware that the implementation of the ideas expressed in this report may depend upon an investor's ability to "short" securities or other financial instruments and that such action may be limited by regulations prohibiting or restricting "shortselling" in many jurisdictions. Investors are urged to seek advice regarding the applicability of such regulations prior to executing any short idea contained in this report.

Foreign currency rates of exchange may adversely affect the value, price or income of any security or financial instrument mentioned herein. Investors in such securities and instruments, including ADRs, effectively assume currency risk.

BofAS or one of its affiliates is a regular issuer of traded financial instruments linked to securities that may have been recommended in this report. BofAS or one of its affiliates may, at any time, hold a trading position (long or short) in the securities and financial instruments discussed in this report.

BofA Securities, through business units other than BofA Global Research, may have issued and may in the future issue trading ideas or recommendations that are inconsistent with, and reach different conclusions from, the information presented herein. Such ideas or recommendations may reflect different time frames, assumptions, views and analytical methods of the persons who prepared them, and BofA Securities is under no obligation to ensure that such other trading ideas or recommendations are brought to the attention of any recipient of this information. In the event that the recipient received this information pursuant to a contract between the recipient and BofAS for the provision of research services for a separate fee, and in connection therewith BofAS may be deemed to be acting as an investment adviser, such status relates, if at all, solely to the person with whom BofAS has contracted directly and does not extend beyond the delivery of this report (unless otherwise agreed specifically in writing by BofAS). If such recipient uses the services of BofAS in connection with the sale or purchase of a security referred to herein, BofAS may act as principal for its own account or as agent for another person. BofAS is and continues to act solely as a broker-dealer in connection with the execution of any transactions, including transactions in any securities referred to herein.

# Copyright and General Information:

Copyright 2026 Bank of America Corporation. All rights reserved. iQdatabase® is a registered service mark of Bank of America Corporation. This information is prepared for the use of BofA Securities clients and may not be redistributed, retransmitted or disclosed, in whole or in part, or in any form or manner, without the express written consent of BofA Securities. This document and its content is provided solely for informational purposes and cannot be used for training or developing artificial intelligence (AI) models or as an input in any AI application (collectively, an AI tool). Any attempt to utilize this document or any of its content in connection with an AI tool without explicit written permission from BofA Global Research is strictly prohibited. BofA Global Research utilizes AI, including machine learning and other technologies, to enhance the services we provide to our clients. These technologies assist our analysts in various aspects of their work,

including but not limited to data analysis, content extraction, content creation, data aggregation and summarization and identifying relevant information from diverse sources. All Al-driven processes are subject to review by BofA Global Research employees. BofA Global Research information is distributed simultaneously to internal and client websites and other portals by BofA Securities and is not publicly-available material. Any unauthorized use or disclosure is prohibited. Receipt and review of this information constitutes your agreement not to redistribute, retransmit, or disclose to others the contents, opinions, conclusion, or information contained herein (including any investment recommendations, estimates or price targets) without first obtaining express permission from an authorized officer of BofA Securities.

Materials prepared by BofA Global Research personnel are based on public information. Facts and views presented in this material have not been reviewed by, and may not reflect information known to, professionals in other business areas of BofA Securities, including investment banking personnel. BofA Securities has established information barriers between BofA Global Research and certain business groups. As a result, BofA Securities does not disclose certain client relationships with, or compensation received from, such issuers. To the extent this material discusses any legal proceeding or issues, it has not been prepared as nor is it intended to express any legal conclusion, opinion or advice. Investors should consult their own legal advisers as to issues of law relating to the subject matter of this material. BofA Global Research personnel's knowledge of legal proceedings in which any BofA Securities entity and/or its directors, officers and employees may be plaintiffs, defendants, co-defendants or co-plaintiffs with or involving issuers mentioned in this material is based on public information. Facts and views presented in this material that relate to any such proceedings have not been reviewed by, discussed with, and may not reflect information known to, professionals in other business areas of BofA Securities in connection with the legal proceedings or matters relevant to such proceedings.

This information has been prepared independently of any issuer of securities mentioned herein and not in connection with any proposed offering of securities or as agent of any issuer of any securities. None of BofAS any of its affiliates or their research analysts has any authority whatsoever to make any representation or warranty on behalf of the issuer(s). BofA Global Research policy prohibits research personnel from disclosing a recommendation, investment rating, or investment thesis for review by an issuer prior to the publication of a research report containing such rating, recommendation or investment thesis.

Any information relating to sustainability in this material is limited as discussed herein and is not intended to provide a comprehensive view on any sustainability claim with respect to any issuer or security.

Any information relating to the tax status of financial instruments discussed herein is not intended to provide tax advice or to be used by anyone to provide tax advice. Investors are urged to seek tax advice based on their particular circumstances from an independent tax professional.

The information herein (other than disclosure information relating to BofA Securities and its affiliates) was obtained from various sources and we do not guarantee its accuracy. This information may contain links to third-party websites. BofA Securities is not responsible for the content of any third-party website or any linked content contained in a third-party website. Content contained on such third-party websites is not part of this information and is not incorporated by reference. The inclusion of a link does not imply any endorsement by or any affiliation with BofA Securities. Access to any third-party website is at your own risk, and you should always review the terms and privacy policies at third-party websites before submitting any personal information to them. BofA Securities is not responsible for such terms and privacy policies and expressly disclaims any liability for them.

All opinions, projections and estimates constitute the judgment of the author as of the date of publication and are subject to change without notice. Prices also are subject to change without notice. BofA Securities is under no obligation to update this information and BofA Securities ability to publish information on the subject issuer(s) in the future is subject to applicable quiet periods. You should therefore assume that BofA Securities will not update any fact, circumstance or opinion contained herein.

Subject to the quiet period applicable under laws of the various jurisdictions in which we distribute research reports and other legal and BofA Securities policy-related restrictions on the publication of research reports, fundamental equity reports are produced on a regular basis as necessary to keep the investment recommendation current.

Crt  t   i  r to an issuer prior to making an investment decision.

In some cases, an issuer may be classified as Restricted or may be Under Review or Extended Review. In each case, investors should consider any investment opinion relating to such issuer (or its security and/or financial instruments) to be suspended or withdrawn and should not rely on the analyses and investment opinion(s) pertaining to such issuer (or its securities and/or financial instruments) nor should the analyses or opinion(s) be considered a solicitation of any kind. Sales persons and financial advisors affiliated with BofAS or any of its affiliates may not solicit purchases of securities or financial instruments that are Restricted or Under Review and may only solicit securities under Extended Review in accordance with firm policies.

Neither BofA Securities nor any officer or employee of BofA Securities accepts any liability whatsoever for any direct, indirect or consequential damages or losses arising from any use of this information.