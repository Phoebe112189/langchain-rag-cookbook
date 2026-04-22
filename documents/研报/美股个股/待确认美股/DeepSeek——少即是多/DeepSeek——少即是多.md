# 科技脉动 Asia Pacific

# DeepSeek——少即是多

DeepSeek 最新推出的Engram模块通过将存储与计算解耦，减少对HBM的依赖并降低基础设施成本。这有望缓解中国在AI计算方面的瓶颈，并表明下一阶段的AI竞争焦点可能不再是更大的模型，而是更高效的混合式架构。

# 从稀缺的GPU资源中挖掘更高的效率。DeepSeek将“条件式记忆”从计算

(Engram) 中解耦，将大语言模型的效率提升至一个全新的水平。Engram旨在缓解 AI 基础设施中的存储瓶颈，通过高效“查找”关键信息，避免过度占用 HBM，从而释放更大容量用于更复杂的推理任务。在现有 GPU 与系统存储架构下提升效率也意味着未来可能减少昂贵的 HBM 升级。对 HBM 获取受限的中国市场而言，这项技术可缓解对昂贵存储硬件的压力。

影响。要在基础设施成本更低的情况下获得更强大的推理能力，就意味着最低需要约200GB的系统DRAM，而Vera Rubin系统中每颗CPU已配备1.5TB的DRAM，即每个系统使用的通用DRAM将约提升  $13\%$  。DeepSeek的结果进一步显示：(1)混合架构优于纯架构，最佳模型会在计算与存储之间实现稀缺算力的最优分配；(2)基础设施成本可能从GPU向存储迁移，因为中等计算量配置的性价比可能优于纯GPU扩容；(3)AI推理能力的提升超过知识增长，说明存储价值不仅体现在计算层面。理论上，Engram将静态记忆卸载到可扩展的查找系统中，意味着更高的DRAM配置将部分取代HBM。

下一步是什么？DeepSeek的下一代大模型V4采用Engram记忆架构，可能在代码生成与推理方面实现明显跃升。与前代类似，这个模型极可能继续支持在消费级硬件上运行（RTX5090）。我们将关注V4能否实现关键基准性能目标，特别是在编码方面，以及具体硬件配置的推理成本比较。

投资标的。通过将存储与计算解耦，中国正在构建不仅更智能、且在结构上更高效的大语言模型。尽管中国的AI市场规模仅相当于美国的一小部分，但其投资力度和应用渗透速度显示上行空间可能被低估——我们继续看好中国存储及半导体设备本土化主题，重点关注由詹家鸿和戴舒云覆盖的北方华创（超配；目标价人民币514.2元）、中微公司（超配；目标价人民币364.32元）以及长电科技（平配；目标价人民币49.49元）。

This translated report is made available for convenience only and is based on the original research report published in English. In the event of any discrepancy between the translation and the original research report, the content in the original research report will prevail. The original research report can be found here: Tech Bytes: DeepSeek - Doing More With Less (21 Jan 2026).

本翻译报告仅供参考之便，基于以英文发表的原版研究报告。如果翻译与原版研究报告有任何不一致之处，以原版研究报告中的内容为准。原版研究报告可在此处查看：Tech Bytes: DeepSeek - Doing More With Less (21 Jan 2026)。

MORGAN STANLEY & CO. INTERNATIONAL PLC+

# 金榮燦

股票分析师

Shawn.Kim@morganstanley.com +44 20 7677-1018

MORGAN STANLEY TAIWAN LIMITED+

# 詹家鸿

股票分析师

CharlieChan@morganstanley.com +886 2 2730-1725

MORGAN STANLEY ASIA LIMITED+

# 戴舒云

股票分析师

Daisy.Dai@morganstanley.com +852 2848-7310

# 刘端

股票分析师

Duan.Liu@morganstanley.com +852 2239-7357

# 金玟貞

研究助理

Michelle.Kim1@morganstanley.com +852 3963-0183

# 韩国科技行业

Asia Pacific

行业观点

Attractive

![](images/33b06e61e2a07cf3c1769d2803909ade9b8cafe4789990efb71829140d8b199b.jpg)

Morgan Stanley does and seeks to do business with companies covered in Morgan Stanley Research. As a result, investors should be aware that the firm may have a conflict of interest that could affect the objectivity of Morgan Stanley Research. Investors should consider Morgan Stanley Research as only a single factor in making their investment decision.

# For analyst certification and other important disclosures, refer to the Disclosure Section, located at the end of this report.

+ = Analysts employed by non-U.S. affiliates are not registered with FINRA, may not be associated persons of the member and may not be subject to FINRA restrictions on communications with a subject company, public appearances and trading securities held by a research analyst account.

# 中国 AI——更聪明未必更大

AI计算的下一前沿或许不再只是更大的模型，而是更优的架构选择，以及用于构建最优AI系统的混合式架构。中国AI公司DeepSeek正在提出一种新的思路：AI能力的下一次跃升，未必来自更多GPU，而是来自如何在既有约束条件下更聪明地思考。将近期DeepSeek提出的“条件式记忆”等效率创新纳入模型架构，有望使下一代基础模型在基础设施成本更低的条件下，实现显著更强的推理能力。

中国AI——通过效率缩小性能差距……过去两年间，尽管在先进算力、硬件获取以及训练规模方面面临远更严格的约束，中国领先的AI模型已快速缩小了与ChatGPT5.2等前沿模型之间的性能差距。这些模型并未依赖于“堆参数”的蛮力式扩张，而是强调以效率驱动的创新路径，包括稀疏混合专家（MoE）架构、训练与推理流程的深度优化、长上下文注意力机制，以及针对推理与代码任务所进行的定向数据构建。

……以 DeepSeek 的 Engram 为例。现代 Transformer 模型并不擅长记忆，对简单静态事实的调用效率也极其低下。例如，一个简单查询如“伦敦位于英格兰”，仍需要通过高成本的计算过程来完成检索，消耗多层注意力与前馈网络，仅仅是为了重构一个静态的事实模式。这类本可通过简单查找完成的操作，却浪费了大量宝贵的计算资

源。Engram通过将静态记忆与动态推理解耦，引入与MoE条件计算并行的“条件式记忆”机制，避免无谓的GPU计算消耗。该架构不再将所有信息同时常驻于计算路径中，而是在需要时才调用记忆，将存储与计算分离，从而有效降低系统负担。

投资意义。AI能力的下一轮跃升，或许并非来自拥有最大GPU集群的公司，而是来自能够以最高效率解决底层关键问题的公司。通过将模型扩展的一部分从成本高昂的神经计算转移至成本更低、可扩展、且可转移至CPU或DRAM的嵌入式记忆，这一架构使模型能够在单位GPU FLOP下释放出更高的算力。尽管相关论文并未明确指出这一点，但若假设一个100B的Engram（在FP16/BF16精度下按每参数2字节计算），则对应的系统DRAM需求最低约为200GB；相比之下，Vera Rubin系统中每颗CPU已配置1.5TB的DRAM。

# Exhibit 1: 中国存储供应链

![](images/abe8a23f7ef0f7bc993f965d2bf93f1c96764926dbfa5c50cb9e1d69f6be05c4.jpg)  
资料来源：公司数据、摩根士丹利研究部

运作原理是什么？Engram 的独特理念在于：将主干大语言模型仍然运行在 GPU 上，但把模型中用于存储知识的“资料库”卸载到独立的存储层中，借助通用 DRAM 来承载，并在需要时进行即时调用。Engram 以更高效的内存使用方式，显著降低了对高速显存（HBM）的需求。该方法将静态模式的存储与动态计算过程分离，在不增加 FLOP 或参数规模的前提下，对 Transformer 主干进行增强。这一机制使得存储容量能够跨多个

GPU实现线性扩展，同时在推理阶段支持异步预取

中国AI的长期影响。在这一架构路径之下，多款中国模型已在MMLU、GPQA以及类似SWE-Bench的编程评测等标准化基准测试中取得了可与全球前沿系统相当的成绩，而其算力成本往往仅为后者的一小部分。上述发展轨迹表明，中国AI的演进正日益体现出一种“约束催生创新”的特征：对前沿硬件获取的限制，反而加速了算法效率提升、系统架构优化以及更具现实导向的部署方式。在长期维度上，这有望孕育出更具成本效益、更易扩展、且更具适应性的AI生态体系，并对全球竞争者产生了战略性影响——通过降低高阶智能的边际成本，弱化对无限制算力扩张的依赖。

Exhibit 2: 中国AI模型表现对比ChatGPT 5.2  

<table><tr><td>Feature / Model</td><td>DeepSeak-V3.2</td><td>Qwen-3 (Alibaba)</td><td>Doubao-Sned-1.8</td><td>Kimi-K2</td><td>GLM-4.5</td><td>MinMax-M2</td><td>ChatGPT 5.2</td></tr><tr><td>Release Date</td><td>Sep-25</td><td>Apr-25</td><td>Dec-25</td><td>Jul-25</td><td>Jul-25</td><td>Oct-25</td><td>Dec-25</td></tr><tr><td>Context Length</td><td>~128K</td><td>128~256K</td><td>256K</td><td>256K</td><td>~130K</td><td>~200K</td><td>~2M+</td></tr><tr><td>Multimodal</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr><tr><td>Open Source</td><td>Yes</td><td>Yes</td><td>No</td><td>Yes</td><td>Yes</td><td>Yes</td><td>No</td></tr><tr><td>MMLU (%)</td><td>~88.5</td><td>~92+</td><td>~92</td><td>~87</td><td>~80-85</td><td>~90+</td><td>~92</td></tr><tr><td>GPQA (%)</td><td>~82</td><td>~87+</td><td>~83</td><td>~85</td><td>~77-80</td><td>~65+</td><td>~89+</td></tr><tr><td>Coding(% SWE-Bench)</td><td>~72</td><td>~88+</td><td>~72</td><td>~84</td><td>~65-70</td><td>~78-82</td><td>~72</td></tr><tr><td>Key Strength</td><td>Reasoning + efficiency</td><td>Broad &amp; multimodal</td><td>Deep thinking</td><td>Coding + agents</td><td>Tools &amp; reasoning</td><td>Long contexts + coding</td><td>Broad task coverage</td></tr></table>

资料来源：公司数据、摩根士丹利研究部

# DeepSeek: 深入解读可扩展查找机制下的条件式记忆

DeepSeek Engram - 解耦存储与计算，实现更高效率。DeepSeek 于 2026 年 1 月 12 日发布了最新研究论文 Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models。当前的前沿大语言模型主要通过 MoE 架构进行扩展：模型拥有大量参数，但每个 token 仅激活其中一个小子集（“专家”），从而将计算开销控制在可接受水平。此次研究在此基础上引入了条件式记忆这一新的稀疏化维度，作为对 MoE 的有力补充，在不额外增加计算资源负担的前提下，进一步增强模型的复杂推理能力。论文提出了一种经优化的 N gram 嵌入系统，名为 Engram。其基于近期的 token 上下文（例如 2-3 个 token 的后缀）进行哈希映射，并以 O(1) 的时间复杂度检索少量嵌入向量，随后通过门控机制将其与模型的隐藏状态进行融合。

这意味着通过扩展体量庞大的嵌入表来实现模型容量的提升，每个token的访问成本较低，因为每个token仅检索固定、极少数量的条目，因此在参数规模持续扩大的同时，计算量保持基本不变。根据论文，该新架构将带来以下几方面影响：

- 在相同计算量和相同参数总规模下，实现更高的准确率；  
- 通过U形曲线的容量分配规律，在计算与存储资源之间实现更优平衡；  
- 长上下文能力显著增强：由Engram负责处理局部、模式化的静态信息，使注意力机制拥有更多“带宽”用于全局上下文建模，从而提升长文本检索与推理能力；  
- 以更低成本卸载记忆：由于Engram的查找索引仅依赖于token序列（具备确定性），模型可在GPU运行前层计算的同时，从主机端（CPU）进行记忆的预取；

在270亿参数模型上的测试显示，Engram在多项基准测试中表现更优，并显著改善了长上下文处理能力。而这一直是许多大模型的弱点，而长输入处理能力对于提升AI实用性至关重要。

Engram提高GPU使用效率。实际上，这为在无需逐颗芯片对标的情况下，以更经济的方式缩小与美国前沿模型之间的性能差距，提供了一条可信路径，也降低了对高端、HBM密集型加速器的依赖。从战略层面看，这表明中国AI的持续进步可能更取决于绕过硬件瓶颈，专注算法和系统层创新，而非直接弥合硬件差距；在这一过程中，DeepSeek正成为以软件效率对冲地缘政治与供应链制约的代表性范例。

Exhibit 3: Engram将记忆模块卸载至CPU和主机内存(DRAM)  
(a) Engram at training  
![](images/f0edd687f341a679c2e9169e8c5a58ddf68ab83dd35d9b6cee4bd4d21e78d78e.jpg)  
资料来源：DeepSeek

![](images/b0a349a0d69750a7ebcb376815887c2903f8c2bfef4355f3f95db7567cfb03c3.jpg)  
(b) Engram at inference

Exhibit 4: 嵌入式扩展机制、RAG 与 KV Cache 的对比  

<table><tr><td>Dimension</td><td>Embedding Scaling</td><td>RAG</td><td>KV Cache</td></tr><tr><td>Memory type</td><td>Parametric</td><td>Non-parametric</td><td>Ephemeral</td></tr><tr><td>Lifetime</td><td>Persistent</td><td>Persistent</td><td>Per request</td></tr><tr><td>Location</td><td>Model weights</td><td>External store</td><td>GPU/host*</td></tr><tr><td>Access</td><td>O(1) lookup</td><td>Search + prompt</td><td>Attention</td></tr><tr><td>Scales with</td><td># embeddings</td><td>Corpus size</td><td>Context length</td></tr><tr><td>Affects FLOPs</td><td>No</td><td>Yes (indirect)</td><td>No (but memory heavy)</td></tr><tr><td>Increases KV Cache</td><td>No</td><td>Yes</td><td>It is KV Cache</td></tr><tr><td>Best for</td><td>Static knowledge</td><td>Fresh Long docs</td><td>Reasoning state</td></tr></table>

资料来源：摩根士丹利研究部

# Valuation Methodology and Risks

# 北方华创 (002371.SZ)

We use a residual income model to value NAURA. Our base case assumptions are:

WACC of  $10.1\%$  derived from a risk-free rate of  $2.0\%$  , beta of 1.35 and a market risk premium of  $6.0\%$  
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

# 长电科技 (600584.SS)

Base case, residual income model. We assume a cost of equity of  $8.6\%$  (risk free rate of  $2\%$ , equity risk premium  $5.5\%$  and beta of  $1.2\%$ ), an intermediate growth rate of  $12.5\%$ , and a terminal growth rate of  $4.0\%$ .

# Risks to Upside

Better-than-expected demand for communications, computing, and consumer electronics  
Providing 2.5D/3D advanced packaging sooner than we expect  
Faster-than-expected share gains

# Risks to Downside

- Worse-than-expected demand for communications, computing, and consumer electronics  
Providing 2.5D/3D advanced packaging later than we expect  
Slower-than-expected share gains

# 中微公司（688012.SS）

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

The information and opinions in Morgan Stanley Research were prepared or are disseminated by Morgan Stanley Asia Limited (which accepts the responsibility for its contents) and/or Morgan Stanley Asia (Singapore) Pte. (Registration number 199206298Z) and/or Morgan Stanley Asia (Singapore) Securities Pte Ltd (Registration number 200008434H), regulated by the Monetary Authority of Singapore (which accepts legal responsibility for its contents and should be contacted with respect to any matters arising from, or in connection with, Morgan Stanley Research), and/or Morgan Stanley Taiwan Limited and/or Morgan Stanley & Co International plc, Seoul Branch, and/or Morgan Stanley Australia Limited (A.B.N. 67 003734576, holder of Australian financial services license No. 233742, which accepts responsibility for its contents), and/or Morgan Stanley Wealth Management Australia Pty Ltd (A.B.N. 19 009 145 555, holder of Australian financial services license No. 240813, which accepts responsibility for its contents), and/or Morgan Stanley India Company Private Limited having Corporate Identification No (CIN) U22990MH1998PTC115305, regulated by the Securities and Exchange Board of India (“SEBI”) and holder of licenses as a Research Analyst (SEBI Registration No. INH000001105); Stock Broker (SEBI Stock Broker Registration No. INZ000244438), Merchant Banker (SEBI Registration No. INM000011203), and depository participant with National Securities Depository Limited (SEBI Registration No. IN-DP-NSDL-567-2021) having registered office at Altimus, Level 39 & 40, Pandurang Budhkar Marg, Worli, Mumbai 400018, India; Telephone no. +91-22-61181000; Compliance Officer Details: Mr. Tejarshi Hardas, Tel. No.: +91-22-61181000 or Email: msic-compliance@morganstanley.com which accepts the responsibility for its contents and should be contacted with respect to any matters arising from, or in connection with, Morgan Stanley Research, and their affiliates (collectively, “Morgan Stanley”). Morgan Stanley India Company Private Limited (MSICPL) may use AI tools in providing research services. All recommendations contained herein are made by the duly qualified research analysts.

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

In the next 3 months, Morgan Stanley expects to receive or intends to seek compensation for investment banking services from Ecopro BM, HD Hyundai Electric Co Ltd, L&F Co Ltd, LG Display, LG Electronics, Samsung Electronics, Samsung SDI, SK hynix.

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

Advanced Micro-Fabrication Equipment Inc (688012.SS) - As of 01/23/26 GMT in CNY Industry : Greater China Technology Semiconductors  
![](images/2092fced6736e1409ac35db08ea087be505416086ca2ac2d39d8f41e00d41ba4.jpg)  
Stock Rating History: 1/1/21: U/I; 8/26/21: E/I; 10/12/21: E/C; 1/25/22: O/C; 10/4/22: O/A; 10/18/22: E/A; 2/22/23: U/I; 7/7/23: U/A; 11/6/23: O/A; 7/21/24: O/I; 7/14/25: O/A  
Price Target History: 7/20/20 : 188; 1/12/21 : 135; 6/11/21 : 116; 8/26/21 : 180; 11/8/21 : 160; 8/12/22 : 175; 10/18/22 : 90; 2/22/23 : 85; 4/4/23 : 95; 11/6/23 : 200; 12/11/23 : 240; 8/30/24 : 210; 9/23/24 : 168; 10/30/24 : 192; 11/7/24 : 240; 12/5/24 : 260; 4/18/25 : 250; 5/27/25 : 228; 7/7/25 : 238; 8/31/25 : 250; 10/16/25 : 328; 11/3/25 : 320

Source: Morgan Stanley Research Date Format: MM/DD/YY Price Target No Price Target Assigned (NA)

Stock Price (Not Covered by Current Analyst) - Stock Price (Covered by Current Analyst)

Stock and Industry Ratings (abbreviations below) appear as  $\spadesuit$  Stock Rating/Industry View

Stock Ratings: Overweight (O) Equal-weight (E) Underweight (U) Not-Rated (NR) No Rating Available (NA)

Industry View: Attractive (A) In-line (I) Cautious (C) No Rating (NR)

Effective January 13, 2014, the stocks covered by Morgan Stanley Asia Pacific will be rated relative to the analyst's industry (or industry team's) coverage.

Effective January 13, 2014, the industry view benchmarks for Morgan Stanley Asia Pacific are as follows: relevant MSCI country index or MSCI sub-regional index or MSCI AC Asia Pacific ex Japan Index.

JCET Group Co Ltd (600584.SS) - As of 01/23/26 GMT in CNY Industry: Greater China Technology Semiconductors  
![](images/8c8fd00a667c903a5a7c14550ce3e173abe08ffd99a808f574c9162229007c61.jpg)  
Stock Rating History: 1/1/21 : E/I; 10/12/21 : U/C; 10/4/22 : U/A; 2/22/23 : U/I; 7/7/23 : E/A; 7/21/24 : E/I; 9/25/24 : U/I; 7/14/25 : U/A; 1/16/26 : E/A  
Price Target History: 10/26/20 : 36; 1/12/21 : 40; 10/12/21 : 30; 1/24/22 : 25; 7/20/22 : 21; 7/7/23 : 30.8; 1/30/24 : 25.8; 8/26/24 : 28; 9/25/24 : 22.7; 4/21/25 : 23.5; 1/16/26 : 48.5

Source: Morgan Stanley Research Date Format: MM/DD/YY Price Target No Price Target Assigned (NA)

Stock Price (Not Covered by Current Analyst) Stock Price (Covered by Current Analyst)

Stock and Industry Ratings (abbreviations below) appear as  $\spadesuit$  Stock Rating/Industry View

Stock Ratings: Overweight (O) Equal-weight (E) Underweight (U) Not-Rated (NR) No Rating Available (NA)

Industry View: Attractive (A) In-line (I) Cautious (C) No Rating (NR)

Effective January 13, 2014, the stocks covered by Morgan Stanley Asia Pacific will be rated relative to the analyst's industry (or industry team's) coverage.

Effective January 13, 2014, the industry view benchmarks for Morgan Stanley Asia Pacific are as follows: relevant MSCI country index or MSCI sub-regional index or MSCI AC Asia Pacific ex Japan Index.

NAURA Technology Group Co Ltd (002371.SZ) - As of 01/23/26 GMT in CNY  
Industry : Greater China Technology Semiconductors  
![](images/fd323a6e479fcf9a554978714b9b3b7b7c373721bc539b5bfa72bb552c2dfab8.jpg)  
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

Effective January 13, 2014, the industry view benchmarks for Morgan Stanley Asia Pacific are as follows: relevant MSCI country

index or MSCI sub-regional index or MSCI AC Asia Pacific ex Japan Index.

# Important Disclosures for Morgan Stanley Smith Barney LLC Customers

Important disclosures regarding any material conflict of interest that can reasonably be expected to have influenced Morgan Stanley Smith Barney LLC's choice of a third-party research provider or the subject company of a third-party research report, are available on the Morgan Stanley Wealth Management disclosure website at www.morganstanley.com/online/researchdisclosures.

For Morgan Stanley specific disclosures, you may refer to https://www.morganstanley.com/eqr/disclosures/webapp/generalresearch.

Each Morgan Stanley research report is reviewed and approved on behalf of Morgan Stanley Smith Barney LLC. This review and approval is conducted by the same person who reviews the research report on behalf of Morgan Stanley. This could create a conflict of interest.

# Other Important Disclosures

m  t   t  i  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t 0

Morgan Stanley is not acting as a municipal advisor and the opinions or views contained herein are not intended to be, and do not constitute, advice within the meaning of Section 975 of the Dodd-Frank Wall Street Reform and Consumer Protection Act.

m  t   e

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

Crt   t  r   t  st  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  t  d   e   a   i   s   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   i   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   ii   iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii     iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii       iii

Morgan Stanley Research is disseminated in Brazil by Morgan Stanley C.T.V.M. S.A. located at Av. Brigadeiro Faria Lima, 3600, 6th floor, São Paulo - SP, Brazil; and is regulated by the Comissao de Valores Mobiliarios; in Mexico by Morgan Stanley Mexico, Casa de Bolsa, S.A. de C.V which is regulated by Comision Nacional Bancaria y de Valores. Paseo de los Tamarindo 90, Torre 1, Col. Bosques de Las Lomas Floor 29, 05120 Mexico City; in Japan by Morgan Stanley MUFG Securities Co., Ltd. and, for Commodities related research reports only, Morgan Stanley Capital Group Japan Co., Ltd; in Hong Kong by Morgan Stanley Asia Limited (which accepts responsibility for its contents) and by Morgan Stanley Bank Asia Limited; in Singapore by Morgan Stanley Asia (Singapore) Pte. (Registration number 199206298Z) and/or Morgan Stanley Asia (Singapore) Securities Pte Ltd (Registration number 200008434H), regulated by the Monetary Authority of Singapore (which accepts legal responsibility for its contents and should be contacted with respect to any matters arising from, or in connection with, Morgan Stanley Research) and by Morgan Stanley Bank Asia Limited, Singapore Branch (Registration number T14FC0118); in Australia to "wholesale clients" within the meaning of the Australian Corporations Act by Morgan Stanley Australia Limited A.B.N. 67 003 734 576, holder of Australian financial services license No. 233742, which accepts responsibility for its contents; in Australia to "wholesale clients" and "retail clients" within the meaning of the Australian Corporations Act by Morgan Stanley Wealth Management Australia Pty Ltd (A.B.N. 19 009 145 555, holder of Australian financial services license No. 240813, which accepts responsibility for its contents; in Korea by Morgan Stanley & Co International plc, Seoul Branch; in India by Morgan Stanley India Company Private Limited having Corporate Identification No (CIN) U22990MH1998PTC115305, regulated by the Securities and Exchange Board of India (“SEBI”) and holder of licenses as a Research Analyst (SEBI Registration No. INH000001105); Stock Broker (SEBI Stock Broker Registration No. INZ000244438), Merchant Banker (SEBI Registration No. INMOO0011203), and depository participant with National Securities Depository Limited (SEBI Registration No. IN-DP-NSDL-567-2021) having registered office at Altimus, Level 39 & 40, Pandurang Budhkar Marg, Worli, Mumbai 400018, India; Telephone no. +91-22-6181000; Compliance Officer Details: Mr. Tejarshi Hardas, Tel. No.: +91-22-6181000 or Email: tejarshi.hardas@morganstanley.com; Grievance officer details: Mr. Tejarshi Hardas, Tel. No.: +91-22-6181000 or Email: msic-compliance@morganstanley.com. Morgan Stanley India Company Private Limited (MSICPL) may use AI tools in providing research services. All recommendations contained herein are made by the duly qualified research analysts; in Canada by Morgan Stanley Canada Limited; in Germany and the European Economic Area where required by Morgan Stanley Europe S.E., authorised and regulated by Bundesanstalt fuer Finanzdienstleistungsaufsicht (BaFin) under the reference number 149169; in the US by Morgan Stanley & Co. LLC, which accepts responsibility for its contents. Morgan Stanley & Co. International plc, authorized by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the Prudential Regulation Authority, disseminates in the UK research that it has prepared, and research which has been prepared by any of its affiliates, only to persons who (i) are investment professionals falling within Article 19(5) of the Financial Services and Markets Act 2000 (Financial Promotion) Order 2005 (as amended, the “Order”); (ii) are persons who are high net worth entities falling within Article 49(2)(a) to (d) of the Order; or (iii) are persons to whom an invitation or inducement to engage in investment activity (within the meaning of section 21 of the Financial Services and Markets Act 2000, as amended) may otherwise lawfully be communicated or caused to be communicated. RMB Morgan Stanley Proprietary Limited is a member of the JSE Limited and A2X (Pty) Ltd. RMB Morgan Stanley Proprietary Limited is a joint venture owned equally by Morgan Stanley International Holdings Inc. and RMB Investment Advisory (Proprietary) Limited, which is wholly owned by FirstRand Limited. The information in Morgan Stanley Research is being disseminated by Morgan Stanley Saudi Arabia, regulated by

the Capital Market Authority in the Kingdom of Saudi Arabia, and is directed at Sophisticated investors only.

The information in Morgan Stanley Research is being communicated by Morgan Stanley & Co. International plc (DIFC Branch), regulated by the Dubai Financial Services Authority (the DFSA) or by Morgan Stanley & Co. International plc (ADGM Branch), regulated by the Financial Services Regulatory Authority Abu Dhabi (the FSRA), and is directed at Professional Clients only, as defined by the DFSA or the FSRA, respectively. The financial products or financial services to which this research relates will only be made available to a customer who we are satisfied meets the regulatory criteria of a Professional Client. A distribution of the different MS Research ratings or recommendations, in percentage terms for Investments in each sector covered, is available upon request from your sales representative.

The information in Morgan Stanley Research is being communicated by Morgan Stanley & Co. International plc (QFC Branch), regulated by the Qatar Financial Centre Regulatory Authority (the QFCRA), and is directed at business customers and market counterparties only and is not intended for Retail Customers as defined by the QFCRA.

As required by the Capital Markets Board of Turkey, investment information, comments and recommendations stated here, are not within the scope of investment advisory activity. Investment advisory service is provided exclusively to persons based on their risk and income preferences by the authorized firms. Comments and recommendations stated here are general in nature. These opinions may not fit to your financial status, risk and return preferences. For this reason, to make an investment decision by relying solely to this information stated here may not bring about outcomes that fit your expectations.

The following companies do business in countries which are generally subject to comprehensive sanctions programs administered or enforced by the U.S. Department of the Treasury's Office of Foreign Assets Control ("OFAC") and by other countries and multi-national bodies: Samsung Electronics.

The trademarks and service marks contained in Morgan Stanley Research are the property of their respective owners. Third-party data providers make no warranties or representations relating to the accuracy, completeness, or timeliness of the data they provide and shall not have liability for any damages relating to such data. The Global Industry Classification Standard (GICS) was developed by and is the exclusive property of MSCI and S&P.

Morgan Stanley Research, or any portion thereof may not be reprinted, sold or redistributed without the written consent of Morgan Stanley.

Indicators and trackers referenced in Morgan Stanley Research may not be used as, or treated as, a benchmark under Regulation EU 2016/1011, or any other similar framework.

The issuers and/or fixed income products recommended or discussed in certain fixed income research reports may not be continuously followed. Accordingly, investors should regard those fixed income research reports as providing stand-alone analysis and should not expect continuing analysis or additional reports relating to such issuers and/or individual fixed income products.

Morgan Stanley may hold, from time to time, material financial and commercial interests regarding the company subject to the Research report.

Registration granted by SEBl and certification from the National Institute of Securities Markets (NISM) in no way guarantee performance of the intermediary or provide any assurance of returns to investors. Investment in securities market are subject to market risks. Read

all the related documents carefully before investing

INDUSTRY COVERAGE: S. Korea Technology  

<table><tr><td>COMPANY (TICKER)</td><td>RATING (AS OF)</td><td>PRICE* (01/23/2026)</td></tr><tr><td>Ryan Kim</td><td></td><td></td></tr><tr><td>Ecopro BM (247540.KQ)</td><td>U (03/20/2023)</td><td>W174,300</td></tr><tr><td>Fadu Inc (440110.KQ)</td><td>O (09/21/2025)</td><td>W21,250</td></tr><tr><td>Hanmi Semiconductor Co. Ltd. (042700.KS)</td><td>O (08/16/2024)</td><td>W171,100</td></tr><tr><td>HD Hyundai Electric Co Ltd (267260.KS)</td><td>O (03/25/2025)</td><td>W884,000</td></tr><tr><td>Isu Petasys Co. Ltd. (007660.KS)</td><td>O (02/03/2025)</td><td>W119,900</td></tr><tr><td>L&amp;F Co Ltd (066970.KS)</td><td>E (04/03/2025)</td><td>W120,200</td></tr><tr><td>Leeno Industrial Inc. (058470.KQ)</td><td>O (04/03/2025)</td><td>W68,700</td></tr><tr><td>Lotte Energy Materials Corp (020150.KS)</td><td>U (04/03/2025)</td><td>W38,900</td></tr><tr><td>LS Electric (010120.KS)</td><td>O (01/22/2026)</td><td>W509,000</td></tr><tr><td>POSCO FUTURE M (003670.KS)</td><td>U (04/03/2025)</td><td>W214,000</td></tr><tr><td>SK IE Technology (361610.KS)</td><td>U (04/03/2025)</td><td>W26,050</td></tr><tr><td>Wonik IPS Co Ltd (240810.KQ)</td><td>O (08/08/2025)</td><td>W76,600</td></tr><tr><td>Shawn Kim</td><td></td><td></td></tr><tr><td>LG Display (034220.KS)</td><td>E (06/11/2025)</td><td>W12,530</td></tr><tr><td>LG Electronics (066570.KS)</td><td>E (04/07/2025)</td><td>W105,600</td></tr><tr><td>LG Innotek (011070.KS)</td><td>E (03/12/2025)</td><td>W277,000</td></tr><tr><td>Samsung Electro-Mechanics (009150.KS)</td><td>O (07/31/2025)</td><td>W272,000</td></tr><tr><td>Samsung Electronics (005935.KS)</td><td>O (11/18/2019)</td><td>W111,300</td></tr><tr><td>Samsung Electronics (005930.KS)</td><td>O (11/18/2019)</td><td>W152,100</td></tr><tr><td>Samsung SDI (006400.KS)</td><td>E (12/18/2024)</td><td>W373,000</td></tr><tr><td>Seoul Semiconductor (046890.KQ)</td><td>U (04/04/2018)</td><td>W6,140</td></tr><tr><td>SK hynix (000660.KS)</td><td>O (09/21/2025)</td><td>W767,000</td></tr></table>

Stock Ratings are subject to change. Please see latest research for each company.  
* Historical prices are not split adjusted.

© 2026 Morgan Stanley

更多一手调研纪要和海外投行研报数据加V：shuimu2026更多一手调研纪要和海外投行研报数据加V：shuimu2026