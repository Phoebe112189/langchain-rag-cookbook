# InferenceX v2: NVIDIA Blackwell Vs AMD vs Hopper - Formerly InferenceMAX

# InferenceX v2：NVIDIA Blackwell 对阵 AMD对阵 Hopper — 原名 InferenceMAX

GB300 NVL72, MI355X, B200, H100, Disaggregated Serving, Wide Expert Parallelism, Large Mixture of Experts, SGLang, vLLM, TRTLLM

GB300 NVL72, MI355X, B200, H100, 解耦服务 (Disaggregated Serving), 宽专家并行(Wide Expert Parallelism), 大混合专家模型 (Large Mixture of Experts), SGLang, vLLM,TRTLLM

DYLAN PATEL, CAM QUILICI, BRYAN SHAN, AND 4 OTHERS

DYLAN PATEL, CAM QUILICI, BRYAN SHAN, 以及其他 4 位作者

FEB 17, 2026 2026 年 2 月 17 日 ∙ PAID ∙ 付费内容

![](images/bd7f9f7e20532c3ddf5446733b1aa8f55426ef30e2c379e9ced75586fed24054.jpg)

![](images/8406b272dacf56b13ae135d0c0d04b6a926b2805556948da45232fa78951ada1.jpg)

![](images/841b66e48d43147409df55779bf69bdfe223de70488254c1221dcc38fe6ceff1.jpg)

![](images/a48603f846d74d333feb6438b0af918337b21e14d33eff8a2043cb4c28e582fd.jpg)

![](images/00c7d4e6ccc509983c7840008383ba69a30886f3c34494585ae604d45c5f536b.jpg)

# Introduction 简介

InferenceXv2 (formerly InferenceMAX) builds on the foundation established by InferenceMAXv1, our open-source, continuously updated inference benchmark that has set a new standard for AI inference performance and economics. InferenceMAXv1 moved beyond static, point-in-time benchmarks by running continuous tests across hundreds of chips and popular open-source frameworks. Free dashboard available here.

InferenceXv2（原名 InferenceMAX）建⽴在 InferenceMAXv1 奠定的基础之上。

InferenceMAXv1 是我们的开源、持续更新的推理基准测试，为 AI推理性能和经济性设定了新标准。通过对数百个芯⽚和流⾏的开源框架进⾏持续测试，

InferenceMAXv1 超越了静态的、特定时间点的基准测试。此处提供免费仪表板。

Our benchmark has been widely reproduced, validated and/or supported by almost every major buyer of compute from Google Cloud to Microsoft Azure to Oracle,

我们的基准测试已被⼏乎所有主要的算⼒买家⼴泛复现、验证和/或⽀持，包括Google Cloud、Microsoft Azure、Oracle、OpenAI 等。

InferenceXv2 builds on this foundation. It expands coverage to include large scale DeepSeek MoE disaggregated inference (disagg prefill, or simply “disagg”) with wide expert parallelism (wideEP) optimization to all 6 NVIDIA western GPU SKUs from the past 4 years as well as to every single AMD western GPU SKU released in the past 3 years – in total InferenceXv2 utilizes close to 1000 frontier GPUs for a full benchmark run across all SKUs.

InferenceXv2 在此基础上更进⼀步。它扩⼤了覆盖范围，将⼤规模 DeepSeek MoE 解耦推理（解耦预填充，或简称“disagg”）与宽专家并⾏（wideEP）优化，应⽤到了过去 4 年发布的所有 6 款 NVIDIA 西⽅ GPU 型号，以及过去 3 年发布的每⼀款 AMD西⽅ GPU型号——总计 InferenceXv2 在所有型号的完整基准测试运⾏中使⽤了接近1000 块前沿 GPU。

With today’s release, InferenceXv2 is now the first suite to benchmark the Blackwell Ultra GB300 NVL72 and B300 across the whole pareto frontier curve, and it is the first third party benchmark to test disagg+wideEP multi-node FP4 and FP8 MI355X performance. In future iterations of InferenceX, we will continue to focus heavily on disaggregated serving with wide expert parallelism as that is what is deployed in production at Frontier AI Labs like OpenAI, Anthropic, xAI, Google Deepmind, DeepSeek as well as advanced API providers like TogetherAI, Baseten, and Fireworks. In this article, we will also break down the system engineering principles and economics in play around the latest Claude Code Fast mode feature.

随着今天的发布，InferenceXv2现已成为⾸个在整个帕累托前沿曲线上对 BlackwellUltra GB300 NVL72 和 B300 进⾏基准测试的套件，并且是⾸个测试解耦（disagg） +宽专家并⾏（wideEP）多节点FP4 和 FP8 MI355X 性能的第三⽅基准测试。在InferenceX的未来迭代中，我们将继续重点关注带有宽专家并⾏的解耦推理服务，因为这正是 OpenAI、Anthropic、xAI、Google Deepmind、DeepSeek 等前沿 AI 实验室，以及 TogetherAI、Baseten 和 Fireworks 等先进 API 提供商在⽣产环境中部署的⽅案。在本⽂中，我们还将剖析最新 Claude Code Fast模式功能背后的系统⼯程原理和经济学。

Our benchmark is completely open-source under Apache 2.0 – this means that we are able to move at the same rapid speed at which the AI software ecosystem is advancing. If you like our work and would like to show us some support, please drop a star on our GitHub! We also provide a free data visualizer at https://inferencex.com for everyone in the ML community to explore the complete dataset themselves.

我们的基准测试完全基于 Apache 2.0 协议开源——这意味着我们能够以与 AI 软件⽣态系统同样惊⼈的速度向前推进。如果您喜欢我们的⼯作并希望给予⽀持，请在我们的 GitHub 上点亮星星！我们还在 https://inferencex.com 提供了⼀个免费的数据可视化⼯具，供机器学习社区的每⼀位成员亲⾃探索完整的数据集。

We will add DeepSeekv4 and other popular Chinese frontier models with day 0 support as over the past 6 months, we now have cleaned up a lot of tech debt and are able to move fast with stable infrastructure. We will also be adding TPUv7 Ironwood and Trainium3 to InferenceX later this year! If you want to contribute to our impactful mission while earning a competitive compensation, consider applying here.

我们将为 DeepSeekv4 及其他热⻔的中国前沿模型提供⾸⽇⽀持。在过去的 6 个⽉⾥，我们清理了⼤量的技术债务，现在能够凭借稳定的基础设施快速迭代。今年晚些时候，我们还将在 InferenceX 中加⼊ TPUv7 Ironwood 和 Trainium3！如果您想在获得极具竞争⼒的薪酬的同时，为我们这项极具影响⼒的使命贡献⼒量，请点击此处申请。

![](images/f02ce78a03919e009947b3988e17cb804cc214d4a89bdff127fa7f8ac026413f.jpg)

![](images/43f6d8d29c082f0d0fb1dfe18bef331c376f0338d90e670d38022eb8392f36ea.jpg)

Source: InferenceMAX GitHub

来源：InferenceMAX GitHub

# Key Observations and Results to Highlight

# 值得关注的核心观察与结果

We see competitive perf per TCO results on FP8 MI355X disagg+wideEP SGLang on AMD compared to FP8 B200 disagg+wideEP SGLang, but when compared to widely used Dynamo TRTLLM B200 FP8, TRT continues to framemog. This is amazing news that AMD SGLang Disagg prefill+wideEP for FP8 is able to match NVIDIA’s SGLang

我们看到，在 FP8 精度下，采⽤解耦（disagg） $^ +$ 宽专家并⾏（wideEP）策略的AMD MI355X SGLang 与 B200 SGLang 相⽐，在性价⽐上具有竞争⼒；但与⼴泛使⽤的 Dynamo TRTLLM B200 FP8 相⽐，TRT 依然保持着巨⼤的领先优势（framemog）。尽管如此，AMD SGLang 的 FP8 解耦预填充 $^ +$ 宽专家并⾏⽅案能够追平 NVIDIA SGLang 的性能，这依然是⼀个令⼈振奋的消息。

We also see that for single node aggregated serving, AMD’s SGLang delivers better perf per TCO than NVIDIA’s SGLang for FP8. It is also great to see that AMD has deprecated their second class fork of vllm to move further upstream and closer to delivering first class experience. Stay tuned for our “State of AMD” article where we talk about the many areas where AMD’s pace of improvement has been rapid & also the areas where the pace of improvement has been lackluster. We recommend that NVIDIA focus even more on SGLang & vLLM ecosystem in addition their TRTLLM engine. Jensen needs to staff more resources & engineers towards contributing open ecosystems like SGLang & vLLM.

我们还观察到，在单节点聚合推理服务中，AMD的 SGLang在 FP8 精度下的性价⽐（Perf per TCO）优于 NVIDIA 的 SGLang。同样令⼈欣慰的是，AMD 已经弃⽤了其⼆等公⺠地位的 vLLM分⽀，转⽽向更上游靠拢，致⼒于提供⼀流的体验。请关注我们即将发布的《AMD现状》⽂章，届时我们将探讨 AMD进步神速的诸多领域，以及那些改进步伐乏善可陈的领域。我们建议 NVIDIA 除了 TRTLLM引擎外，应更加关注 SGLang 和 vLLM ⽣态系统。⻩仁勋需要投⼊更多资源和⼯程师，为 SGLang和 vLLM等开放⽣态系统做出贡献。

SemiAnalysis InferenceX is free open source software and reader-supported. To receive new posts and support our work consider becoming a free or paid subscriber.

SemiAnalysis InferenceX 是一款免费的开源软件，并由读者支持。如需接收新文章并支持我们的工作，请考虑成为免费或付费订阅者。

When it comes to the latest inference techniques that are used by the most prominent frontier large-scale inference services (such as disagg prefill+wideEP+FP4), Nvidia

absolutely frame mogs with the B200, B300 and ASU frat leader, rack scale GB200/GB300 NVL72 across both SGLang and TRTLLM. Nvidia GPUs also dominate when it comes to energy efficiency, with much lower all-in provisioned picoJoules of energy per token across all workloads.

在涉及最前沿的⼤规模推理服务所采⽤的最新推理技术（如解耦预填充 $\cdot +$ 宽专家并⾏+FP4）时，Nvidia 的 B200、B300 以及“ASU 兄弟会领袖”——机架级 GB200/GB300NVL72，在 SGLang 和 TRTLLM 平台上都展现出了绝对的统治⼒。Nvidia GPU 在能效⽅⾯也占据主导地位，在所有⼯作负载中，每个令牌的全⼝径配置能耗（picoJoules per token）都要低得多。

Turning to AMD, we find that the biggest issue with inference on their systems and using their software is composability. That is, many of AMDs inference optimization implementations work well in isolation, but when combined with other optimizations, the result is not as competitive as one would expect. Specifically, the composability of disagg prefill, wideEP and FP4 inference optimizations needs significant improvement.

转向 AMD，我们发现其系统和软件在推理⽅⾯最⼤的问题在于可组合性。也就是说，AMD的许多推理优化实现在独⽴运⾏时效果良好，但当与其他优化结合使⽤时，结果却不如预期那样具有竞争⼒。具体⽽⾔，解耦预填充、宽专家并⾏（wideEP）和 FP4 推理优化的可组合性亟需显著改进。

While performance is competitive on AMD when enabling just a subset of the SOTA inference optimizations, enabling all three major optimizations that labs use, AMD’s performance is currently not competitive with Nvidia’s. We strongly recommend to AMD that they focus heavily on composability of different inference optimizations. We have been told that AMD will start focusing on software composability of $\mathrm { F P 4 + }$ distributed inferencing across their whole software stack. This will happen after Chinese New Year as most of their disagg prefill+wideEP 10x inference engineers are

虽然在仅启⽤部分最先进（SOTA）推理优化时，AMD的性能尚具竞争⼒，但⼀旦启⽤顶尖实验室所使⽤的全部三⼤核⼼优化，AMD⽬前的性能便⽆法与 Nvidia 匹敌。我们强烈建议 AMD 重点关注不同推理优化之间的可组合性。据了解，AMD将开始着⼒于在其整个软件栈中实现 FP4 与分布式推理的软件可组合性。由于其⼤部分负责解耦预填充 $\cdot +$ 宽专家并⾏（10 倍推理提升）的⼯程师都位于中国，这⼀进程将在农历新年后启动。

Nvidia’s GB300 NVL72 doesn’t disappoint. It achieves up to 100x on FP8 vs FP4 compared to even a strong H100 disagg+wideEP+MTP baseline and 65x on FP8 vs FP8. On H100 vs GB200 NVL72, we see up to 55x realized performance difference at 75 tok/s/user. Rack scale Blackwell NVL72 is framemogging hopper and makes hopper looks like it is jestermaxxing. As Jensen said at GTC 2025, he is chief revenue destroyer.

Nvidia 的 GB300 NVL72 表现不负众望。与强⼤的 H100（采⽤解耦预填充 $\cdot +$ 宽专家并⾏ $^ +$ 多令牌预测基准）相⽐，在 FP8 对 FP4 的测试中实现了⾼达 100 倍的提升，在FP8 对 FP8 的测试中也达到了 65 倍。在 H100 与 GB200 NVL72 的对⽐中，我们发现在每秒每⽤⼾ 75 个令牌的速率下，实际性能差异⾼达 55 倍。机架级的 BlackwellNVL72 在性能上完全碾压（framemogging）了 Hopper，让后者看起来像是在跳梁⼩丑（jestermaxxing）。正如⻩仁勋在 GTC 2025 上所说，他是“⾸席营收终结者”。

At GTC 2024, Jensen claimed that Blackwell will deliver up to 30x perf on inference compared to H100, Jensen under promised & overdelivered on Blackwell inference performance. This should curtail the instances of analysts cracking “Jensen Math” jokes for some time.

在 2024 年的 GTC ⼤会上，⻩仁勋声称 Blackwell 的推理性能最⾼可达 H100 的 30倍。事实上，⻩仁勋在 Blackwell 的推理性能上表现得相当保守，实际交付的表现更为出⾊。这应该会让分析师们在⼀段时间内少开⼀些关于“⽼⻩数学”的玩笑了。

![](images/9f4c44c2e184507bd8652003f8911672a2cfc047bce59d8a534da395a07524ec.jpg)

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

# Acknowledgments and InferenceX™ (formerly InferenceMAX) Initiative Supporters

# 致谢与 InferenceX™（原InferenceMAX）计划支持者

We would like to thank Jensen Huang and Ian Buck for supporting this open-source effort by providing access to the latest GB300 NVL72 systems along with access to servers representing all GPU SKUs that they have produced for the past four years. We would like to thank the Nvidia team for allowing us to conduct independent benchmarks across this close to 1000 GPUs. Thank you to Jatin Gangani, Kedar Potdar, Sridhar Ramaswamy, Ishan Dhanani, Sahithi Chigurupati, along with many other Nvidia inference engineers for helping to validate and optimize Blackwell & Hopper

我们要感谢⻩仁勋（Jensen Huang）和 Ian Buck 对这⼀开源项⽬的⽀持，他们提供了最新的 GB300 NVL72 系统访问权限，以及过去四年中⽣产的所有 GPU型号的服务器访问权限。我们要感谢 Nvidia团队允许我们在近 1000 个 GPU上进⾏独⽴基准测试。感谢 Jatin Gangani、Kedar Potdar、Sridhar Ramaswamy、Ishan Dhanani、Sahithi Chigurupati 以及许多其他 Nvidia 推理⼯程师，感谢他们协助验证和优化Blackwell 与 Hopper 的配置。

We’re also grateful to Lisa Su and Anush Elangovan for their support of InferenceMAX and for supporting our work with the dozens of AMD engineers like Chun, Andy, Bill, Ramine, Theresa, Parth, etc that contributed to InferenceMAX & upstream vLLM/SGLang bug fixes, as well as for their responsiveness on helping debug and triage AMD exclusive bugs so as to help optimize AMD performance.

我们也⾮常感谢苏姿丰（Lisa Su）和 Anush Elangovan 对 InferenceMAX 的⽀持，以及对我们与数⼗名 AMD ⼯程师（如 Chun、Andy、Bill、Ramine、Theresa、Parth 等）合作的⽀持。这些⼯程师为 InferenceMAX 以及上游 vLLM/SGLang 的错误修复做出了贡献，并积极响应，协助调试和分类 AMD 特有的错误，从⽽帮助优化了 AMD 的性能。

We also want to recognize the SGLang, vLLM, and TensorRT-LLM maintainers for building a world-class software stack and open sourcing it to the entire world. You can check their articles on InferenceX here:

我们还要向 SGLang、vLLM 和 TensorRT-LLM 的维护者表⽰敬意，感谢他们构建了世界级的软件栈并将其向全世界开源。您可以在此处查看他们关于 InferenceX 的⽂章：

SemiAnalysis InferenceMAX: vLLM maintainers & NVIDIA accelerate BlackwellInference

SemiAnalysis InferenceMAX：vLLM 维护者与 NVIDIA 加速 Blackwell 推理

GPT-OSS Performance Optimizations: Pushing Pareto Frontier

GPT-OSS性能优化：挑战帕累托前沿

The InferenceX initiative is also supported by many major buyers of compute and prominent members of the ML community including those from OpenAI, Microsoft, vLLM, Tri Dao, PyTorch Foundation, Oracle and more. You can find the full list here.

InferenceX计划还得到了许多主要算⼒买家和机器学习社区杰出成员的⽀持，包括来⾃ OpenAI、Microsoft、vLLM、Tri Dao、PyTorch 基⾦会、Oracle 等机构的⼈员。您可以在此处查看完整名单。

SemiAnalysis InferenceX is free open source software and reader-supported. To receive new posts and support our work, consider becoming a free or paid subscriber.

SemiAnalysis InferenceX 是一款免费的开源软件，并由读者支持。如需接收新文章并支持我们的工作，请考虑成为免费或付费订阅者。

# A Primer on Important Technical Concepts

# 重要技术概念入门

In this section, we will give a brief primer on technical concepts that may help the reader better interpret results. Some readers may not need this and can skip directly to our analysis of results. We will take a deeper dive into some of these topics after the results analysis.

在本节中，我们将简要介绍⼀些技术概念，以帮助读者更好地解读结果。部分读者可能不需要这些内容，可以直接跳到我们的结果分析部分。在结果分析之后，我们将对其中⼀些主题进⾏更深⼊的探讨。

# Interactivity vs Throughput Tradeoff

# 交互性与吞吐量的权衡

The fundamental tradeoff with LLM inference is throughput versus latency. Interactivity (tok/s/user) describes how fast each user of a system receives tokens – it is the inverse of time per output token (TPOT). Throughput (tok/s) describes how many total tokens a system can crank out across all users. One can achieve higher total throughput by batching requests, but each request will be allocated less FLOPs and thus complete slower. This is analogous to the choice of riding a metro bus vs a race car. The metro bus serves many riders, but also makes frequent stops which takes time, but the cost of the metro bus can be amortized across many passengers. The race car can only carry one or two passengers, but it will make few if any additional stops meaning a faster travel time overall, but it is much more expensive to ride per passenger. The metro bus might make more sense for people heading to the park on a weekend, while the race car might be better for bringing a celebrity to their destination. There is no one size fits all solution.

LLM 推理的根本权衡在于吞吐量与延迟。交互性（token/s/⽤⼾）描述了系统每个⽤⼾接收 token 的速度——它是每个输出 token耗时（TPOT）的倒数。吞吐量（token/s）描述了⼀个系统在所有⽤⼾中总共能产出多少 token。通过批处理请求可以获得更⾼的总吞吐量，但每个请求分配到的算⼒（FLOPs）会减少，因此完成速度会变慢。这类似于选择乘坐公交⻋还是赛⻋。公交⻋服务于许多乘客，但频繁停靠会耗费时间，不过公交⻋的成本可以分摊到许多乘客⾝上。赛⻋只能搭载⼀两名乘客，但它⼏乎没有额外停靠，这意味着整体⾏程时间更快，但每位乘客的乘坐成本要⾼得多。对于周末去公园的⼈来说，公交⻋可能更合适；⽽对于将名⼈送往⽬的地，赛⻋可能更好。没有⼀种万能的解决⽅案。

![](images/9b5357639a3f6a4fb399a39b20c0f2c5298705739ca1c9a79204f9914c5b3da9.jpg)  
Source: SemiAnalysis   
来源：SemiAnalysis

Most benchmark results we will show in this article are InferenceX is a curve. It is important to analyze throughput at various levels of interactivity/latency instead of just looking at maximum achieved throughput (which normally can only be achieved at a single low interactivity). With inference, there is no one size fits all use case. The level of interactivity and throughput needed depends on the use case. For instance, real-time speech models require extremely low latency so that the end user can maintain a natural “conversation” with the LLM, whereas a basic QA chatbot may allow for higher latency. We leave it up to the reader to look at the curve and apply this principle to identify where their use case falls on the throughput-interactivity curve.

我们在本⽂中展⽰的⼤多数基准测试结果都是 InferenceX曲线。分析不同交互性/延迟⽔平下的吞吐量⾄关重要，⽽不仅仅是看最⼤吞吐量（通常只能在极低的交互性下实现）。对于推理⽽⾔，没有⼀种万能的使⽤场景。所需的交互性和吞吐量⽔平取决于具体⽤途。例如，实时语⾳模型需要极低的延迟，以便最终⽤⼾能与 LLM 进⾏⾃然的“对话”；⽽基础的问答聊天机器⼈则可以容忍较⾼的延迟。我们建议读者参考曲线，并应⽤这⼀原则来确定其使⽤场景在吞吐量-交互性曲线上的位置。

The Cost/Perf per TCO vs Interactivity/End-to-End Latency curve mostly follows the Throughput vs Interactivity/End-to-End Latency Curve: More tokens/hour leads to a

lower cost per token as fixed $\$ 1$ /hour costs are amortized over more tokens produced.

性价⽐（总拥有成本 TCO）与交互性/端到端延迟的曲线，基本遵循吞吐量与交互性/端到端延迟的曲线：每⼩时产出的 Token越多，由于每⼩时的固定成本被摊薄到更多Token 上，单个 Token 的成本就越低。

# Prefill and Decode Phases

# 预填充 (Prefill) 和解码 (Decode) 阶段

Inference contains two main phases: prefill and decode. Prefill occurs during the first forward pass of a request’s lifetime. It is computationally intensive since all tokens in the request are processed in parallel. This phase is responsible for “filling up” the KV cache for a sequence. After prefill, responses are generated (or decoded) one token at a time. Each forward pass loads the entire KV cache for a sequence from HBM, while only performing the computation for a single token, making decode memory (bandwidth) intensive.

推理包含两个主要阶段：预填充（prefill）和解码（decode）。预填充发⽣在请求⽣命周期的第⼀次前向传播过程中。由于请求中的所有 Token都是并⾏处理的，因此它是计算密集型的。这⼀阶段负责“填充”序列的 KV缓存。预填充完成后，响应将以每次⼀个 Token的⽅式⽣成（或解码）。每次前向传播都会从 HBM 中加载序列的整个 KV缓存，但仅执⾏单个 Token的计算，这使得解码过程属于内存（带宽）密集型。

When prefill and decode performed on the same engine, prefill constantly disrupts decode batches leading to worse overall performance.

当预填充和解码在同⼀个引擎上执⾏时，预填充会不断⼲扰解码批处理，导致整体性能下降。

# Disaggregated Prefill 解耦预填充

Disaggregated prefill (aka PD disaggregation or simply “disagg”) is the practice of separating the prefill and decode phases across separate pools of GPUs or clusters. These separate prefill and decode pools can be tuned independently and scaled to

解耦预填充（⼜称 PD解耦或简称“disagg”）是指将预填充和解码阶段分离到不同的GPU池或集群中执⾏。这些独⽴的预填充和解码池可以分别进⾏优化，并根据⼯作负载的需求进⾏扩展。

# Tensor Parallel, Expert Parallel, Data Parallel (TP, EP, DP)

# 张量并行、专家并行、数据并行 (TP, EP,DP)

TP allows for maximize interactivity at small batch sizes, but it must carry out an allreduce at every layer. EP shards experts, exploiting MoE sparsity, with the drawback being an all-to-all collective (which is more costly than simpler collectives like allreduce) is carried out for MoE layers and can be imbalanced at small batches. DP replicates the entire model (or just parts of a model, like attention) on multiple groups of GPUs (ranks) and then load balances requests among ranks. It is the simplest to scale, but repeats weight loading which can be wasteful at scale.

TP（张量并⾏）允许在⼩批量⼤⼩下实现最⼤的交互性，但它必须在每⼀层执⾏ all-reduce操作。EP（专家并⾏）对专家进⾏分⽚，利⽤ MoE（混合专家模型）的稀疏性，其缺点是 MoE 层需要执⾏ all-to-all 集合通信（这⽐ all-reduce 等简单集合通信成本更⾼），且在⼩批量时可能出现负载不均衡。DP（数据并⾏）在多组 GPU（rank）上复制整个模型（或模型的某些部分，如注意⼒机制），然后在各 rank之间进⾏请求的负载均衡。它是最容易扩展的⽅式，但会重复加载权重，在⼤规模扩展时可能会造成浪费。

# Tracking Improvements Over Time

# 追踪随时间推移的改进

One of the main goals of InferenceX is to visualize performance improvements over time. While new chips are released on an O(yearly) cadence, software releases happen on an O(weekly) cadence. Our goal is to constantly update recipes with the latest and greatest software improvements and benchmark the configurations.

InferenceX的主要⽬标之⼀是可视化性能随时间推移的提升情况。虽然新芯⽚的发布周期通常以“年”为单位，但软件版本的发布周期则是以“周”为单位。我们的⽬标是不断利⽤最新、最出⾊的软件改进来更新⽅案，并对这些配置进⾏基准测试。

# DeepSeek R1

The AMD team has significantly improved performance for all configurations of SGLang DeepSeek R1 FP4. For the same interactivity, AMD has almost doubled the amount of throughput in the span of less than 2 months. Moreover, we have pushed AMD to upstream performance enhancing changes from their forked SGLang images into the official SGLang image. From December 2025 to January 2026, AMD’s software was improved up to 2x in performance.

AMD 团队显著提升了 SGLang DeepSeek R1 FP4 所有配置的性能。在保持相同交互性的前提下，AMD在不到两个⽉的时间⾥将吞吐量⼏乎翻了⼀番。此外，我们还推动 AMD 将其分叉版 SGLang 镜像中的性能增强改动合并到了官⽅ SGLang 镜像中。从 2025 年 12 ⽉到 2026 年 1 ⽉，AMD 的软件性能提升了⾼达 2 倍。

Changelog(1date with changes)

● 2026-01-29

·Update SGLang image from v0.5.7to v0.5.8 for DeepSeek-R1FP4on Ml355x

Git Commit  Workflow Run

Token Throughput per GPU vs. Interactivity

DeepSeek R1O528·FP4,FP8·8K/1K·Source:SemiAnalysis InferenceMAXTm·Updated:O1/07/2026

![](images/0b308bfb985d146fcde63c9fc81cefb5119304e5fcf7e8f893f55f1f3f8fe5dc.jpg)

![](images/04393c374ed07b395ab19661b36e0059db852b0b537e22254b47d041a81cdd42.jpg)

Scrollto zoom·Drag topan·Double-click to reset·Clickapoint to pin tooltip

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

In order to continue becoming closer to an first class experience, AMD needs increase their support of vLLM & SGLang maintainers through compute contributions and code contributions & having more reviewers that work for AMD to speed up the review process of AMD PRs into the upstream.

为了继续向⼀流体验靠拢，AMD需要通过贡献算⼒和代码来加⼤对 vLLM 和SGLang维护者的⽀持，并安排更多 AMD员⼯担任审阅者，以加快 AMD PR（拉取请求）进⼊上游源码的审核进程。

# THE WORLD IF ROCM UPSTREAMED

# ALL PERF IMPROVEMENTS.INTO VLLM/SGLANG

Source: SemiAnalysis

来源：SemiAnalysis

On the other hand, Nvidia’s results were more consistent, with minor improvements for B200 SGLang over a similar time period.

另⼀⽅⾯，英伟达的结果更加稳定，B200 SGLang 在类似的时间段内有⼩幅改进。

DeepSeek R1O528·FP4,FP8·8K/1K·Source:SemiAnalysis InferenceMAXTm·Updated:O1/13/2026

![](images/b6f63e0d5c5398e444d7181ea47f53eb33a142ec5ce29196b33910951da09c96.jpg)  
Token Throughput per GPU vs. Interactivity

![](images/9877ab678721660155b1ca2de9d16e4af2486c7c142e36026e22e9b07542a936.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

Many of the mature SKUs had minimal improvements. For example, H200 TRT single node has not changed in performance in the span of 4 months since October, but this is because Hopper support has been excellent since day 1, and performance has close to peak theoretical for this workload all along, making it hard to deliver incremental performance gains.

许多成熟的 SKU改进微乎其微。例如，H200 TRT单节点的性能在⾃ 10 ⽉以来的 4个⽉内没有变化，但这是因为 Hopper 的⽀持从第⼀天起就⾮常出⾊，且该⼯作负载的性能⼀直接近理论峰值，因此很难再提供增量性能提升。

# Token Throughput per GPU vs. Interactivity

DeepSeek R1O528·FP8·8K/1K·Source:SemiAnalysis InferenceMAXTm·Updated:O2/13/2026

![](images/aabb31125a2c36566ef0cab7a544ad1e773c448c7947ab2a76ca5472893c6f14.jpg)

![](images/e5d152dd43862f9644284e0f2fa539b834c68f7767d4a61d705655ce4dff4e82.jpg)

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

MI300X and MI325X have seen some improvements, mainly from the most recent SGLang release. Note that for much of the history of InferenceX, AMD was using “private” ROCm images that were not upstreamed, so runs prior to ~Jan 2026 cannot be compared directly to those that are more recent.

MI300X 和 MI325X 也取得了⼀些提升，主要得益于最新发布的 SGLang。需要注意的是，在 InferenceX 的⼤部分历史进程中，AMD使⽤的是未合⼊主线的“私有”ROCm镜像，因此 2026 年 1 ⽉之前的运⾏结果⽆法与更近期的结果进⾏直接⽐较。

●2026-01-23 - Git Commit  Workflow Run

·UpdateMl325XDeepSeekR1FP8SGLangimage fromvO.5.5.post3tov0.5.7   
·AddSGLANG_AITER_MLA_PERSIST=1forpersistentMLA kernelwithfp8KVcache   
·Add--kv-cache-dtype fp8_e4m3forexplicitFP8KVcache   
·Add--attention-backend aiter forAMDaiterattention backend   
·Reduce chunked-prefill-size from 196608 to 131072   
·Reduce max-prefill-tokens from 196608 to 131072

●• 2026-02-13 - Git Commit  Workflow Run

·Add new 1P2Dmax-throughput MTP configfor 1k1k   
·MTP settings:speculative-num-steps=1,speculative-num-draft-tokens=2   
·Image:Imsysorg/sglang:v0.5.8.post1-cu130-amd64

# Token Throughput per GPU vs. Interactivity

DeepSeek R1O528·FP8·8K/1K·Source:SemiAnalysis InferenceMAXTM·Updated:O2/13/2026

![](images/5eca2e7a49d3226efcdd0a6a6c5f06fa2660625ad6d9ecffe1df7823abe1511a.jpg)

![](images/041d21c29994fa6c30e094454ec2ce23a673175703d333d06338a59c3e07731c.jpg)

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

GB200 Dynamo TRT-LLM disagg has seen some significant improvements as well, with a $20 \%$ increase in max throughput in the span of a little over 1 month. We also see improvements in the middle interactivities, where wide EP is deployed. This is likely due to maturing wide EP kernels on GB200.

GB200 Dynamo TRT-LLM解耦⽅案也取得了显著进展，在短短⼀个多⽉的时间⾥，最⼤吞吐量提升了 $20 \text{‰}$ 。我们还观察到，在部署了宽 EP（专家并⾏）的中等交互场景中，性能也有所改善。这很可能归功于 GB200 上宽 EP内核的⽇益成熟。

2025-12-19

·Add more configurations for GB2oo SGLang DSR1

Git CommitWorkflow Run

2026-01-31

·UpdateDynamoTRT image fromO.5.1-rcO.pre3toO.8.1.post2   
·Update TRTconfigurations   
·Refactorconfigurationstouse CONFIG_FILE-based recipes instead of inlineparametersettings   
·Introduce srt-slurm workflow for launchingDynamo jobs

GitCommitWorkflowRun

# Token Throughput per GPU vs. Interactivity

DeepSeek R1O528·FP4·8K/1K·Source:SemiAnalysis InferenceMAXim·Updated:O1/07/2026

![](images/a793291f60b48245b897751ec17942e496569310a7355fb55f661ee6d745283a.jpg)

![](images/43909f8f85091d83bf46fa4024f7266c14dc4d838d8969bef38908e2e827a2ff.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

B200 SGLang has seen steady and continuous improvement for both FP4 and FP8 scenarios since our initial launch, with throughput per GPU doubling at some interactivity levels since last October.

⾃我们最初发布以来，B200 SGLang在 FP4 和 FP8 场景下都取得了稳步且持续的改进，在某些交互⽔平下，单 GPU吞吐量⾃去年 10 ⽉以来已经翻了⼀番。

Changelog(1date with changes)   
●2026-01-13- Git Commit  Workflow Run   
·Adds TP4 configurations to DSR1-FP8B2OO SGLang deployment experiments

![](images/d73e1423e1ea4b33021bc14dd883c8cfe4d99c77d25ca257fb7af47628327a2d.jpg)

# Token Throughput per GPU vs. Interactivity

DeepSeek R1O528·FP8,FP4·8K/1K·Source:SemiAnalysis InferenceMAXiM·Updated: O1/13/2026

![](images/d1fff3f4ab5e9da821b7be55b7e7c2d58e5c8cdfeb61f2244e0d277a4545fc4b.jpg)

![](images/d685ebd2e36452cddcd39a5638d154259dd3b18cd8fd5948539006e5b79e6960.jpg)

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

For MI355X Disaggregated inference serving, AMD recommends using SGLang with MoRI. MoRI is AMD’s MoE dispatch/combine collective and KV Cache transfer library built from first principles by AMD’s cracked 10x China-based engineering team. Although MoRI needs much more open CI and testing, we are strong supporters of the direction that MoRI is taking. This is because instead of taking AMD’s historical approach, which was to fork NVIDIA’s NCCL into RCCL, MoRI is built from scratch by taking the lessons from RCCL/NCCL and building an entirely new package from first principles. The use of MoRI has also delivered good speedups in the span of more than a month, with throughput per GPU increasing by more than $20 \%$ in

针对 MI355X 的解耦推理服务（Disaggregated inference serving），AMD 建议使⽤SGLang 配合 MoRI。MoRI 是 AMD 的 MoE 分发/合并集合通信及 KV 缓存传输库，由 AMD顶尖的中国⼯程团队从底层原理出发构建。尽管 MoRI还需要更多的开放 CI和测试，但我们⾮常⽀持 MoRI的发展⽅向。这是因为 MoRI并没有采取 AMD 过去将 NVIDIA 的 NCCL 分叉为 RCCL 的传统做法，⽽是吸取了 RCCL/NCCL 的教训，从底层原理出发构建了⼀个全新的软件包。在过去⼀个多⽉的时间⾥，MoRI 的使⽤也带来了显著的加速，在 20-45 tok/s/user 的交互范围内，单 GPU吞吐量提升了 $20 \%$ 以上。

Changelog(3 dates withchanges)

●2026-01-08

·Add PDdisaggregation(1P2D) forMi355X

· Includes with and without speculative decoding

GitCommitWorkflow Run

● 2026-02-11

·BumpMl355XMORlFP8/FP4imagetolatestrocm/sgl-dev:sglang-0.5.8-rocm700-mi35x-mori-021C   
·Bump mi355xsglang disagg recipe to sa-260211   
·Add conc 4/8/16   
·Use Pure TPwith MTP=2for1k1k conc smaller than 128and reduce MTPto1forDEPconfigs

Git CommitWorkflow Run

●2026-02-12   
·Add more sweep points for DSR1FP8 both MTPand non-MTP1k1k,8k1k   
Git Commit Workflow Run

DeepSeek R1O528·FP8·8K/1K·Source:SemiAnalysis InferenceMAXiM·Updated:O2/11/2026

![](images/b2d2df4045ee586959567cfd6cbe6e7393776e63be2bc426a5f1164321b64f87.jpg)  
Token Throughput per GPU vs. Interactivity

![](images/ef26abfc1753cc1fbc8331df03fe8e6d3f0e7ae1187c1622ce594ab23853b67a.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

# GPT-OSS 120B

For MI300X and MI325X, we have seen marginal improvements across the board. Some AITER optimizations helped MI300X performance across all interactivities, and switching to the upstream vLLM ROCm image led to improvements.

对于 MI300X 和 MI325X，我们观察到各⽅⾯都有⼩幅提升。⼀些 AITER 优化帮助提升了 MI300X 在所有交互性指标下的性能，⽽切换到上游 vLLM ROCm镜像也带来了改进。

SemiAnalysis InferenceX is free open source software and reader-supported. To receive new posts and support our work, consider becoming a free or paid subscriber.

SemiAnalysis InferenceX 是免费的开源软件，并由读者支持。如需接收新文章并支持我们的工作，请考虑成为免费或付费订阅者。

2026-01-21

·UpdateAMDMl30OXand M325XGPT-OSS12OBvLLMtouseupstream ROCmimage vIIm/vllm-openai-rocm:v0.14.0   
·Remove deprecated--async-schedulingflag (now enabled bydefault in vLLM vO.14.0)   
·Removedeprecated--max-seq-len-to-capture flag   
·Add HIP_VISIBLE_DEVICESenvvar forRaycompatibilityinvLLMO.14+

Git CommitWorkflow Run

●2026-01-26

·FixAITERenvvarsforvLLMvO.14.0onAMDMl3OOXandMl325X

Git Commit  Workflow Run

# Token Throughput per GPU vs. Interactivity

gpt-oss 12OB·FP4·8K/1K·Source:SemiAnalysis InferenceMAXiM·Updated: O2/11/2026

![](images/a50f22b1fccdb20ceff6ab674b739c8b5af8d0e79068dc186525bcef16666748.jpg)

![](images/3700c0c81732793172886cf7fa59dc687f9736e6c37f6ee06e039f57940f96ef.jpg)

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

In the case of the MI325X, it appears that not all performance enhancements that were present in the downstream ROCm fork image (used during the October $5 ^ { \mathrm { t h } }$ , 2025 run) have made it into the official vLLM ROCm image.

就 MI325X ⽽⾔，似乎并⾮所有存在于下游 ROCm fork 镜像（⽤于 2025 年 10 ⽉ 5⽇ th 运⾏）中的性能增强功能都已进⼊官⽅的 vLLM ROCm镜像。

Unfortunately, the MI355X literally still uses a fork of the vLLM 0.10.1 build rocm/7.0:rocm7.0_ubuntu_22.04_vllm_0.10.1_instinct_20250927_rc1). We would love to have seen it updated it by now, but unfortunately the current official image (0.15.1, at the time this article was written) is not yet optimized for the MI355X and runs into hard errors. We had also run into hard errors crashes on Mi355 for vLLM 0.14. Word on the street is that vLLM 0.16.0 will finally deliver all the changes needed

遗憾的是，MI355X 实际上仍在使⽤ vLLM 0.10.1 构建的 fork 版本

rocm/7.0:rocm7.0_ubuntu_22.04_vllm_0.10.1_instinct_20250927_rc1 ）。我们⾮常希望看到它现在已经更新，但遗憾的是，⽬前的官⽅镜像（撰写本⽂时为 0.15.1）尚未针对 MI355X 进⾏优化，并会遇到硬错误。在 vLLM 0.14 版本中，我们也遇到了MI355 的硬错误崩溃。据传闻，vLLM 0.16.0 最终将提供提升 MI355X 性能所需的所有变更。

# Changelog(2 dates with changes)

●2026-01-21

·UpdateAMDMl30OXand Ml325XGPT-OSS12OBvLLMtouseupstream ROCmimage vIIm/vIlm-openai-rocm:vO.14.0   
·Removedeprecated--async-scheduling flag(nowenabled bydefault in vLLMvO.14.0)   
·Remove deprecated--max-seq-len-to-capture flag   
·Add HIP_VISIBLE_DEVICESenvvar for RaycompatibilityinvLLMO.14+

GitCommitWorkflowRun

●2026-01-26

·FixAITERenvvarsforvLLMvO.14.OonAMDMl3OOXandMI325X

Git Commit  Workflow Run

# Token Throughput per GPU vs. Interactivity

gpt-oss 12OB·FP4·8K/1K·Source: SemiAnalysis InferenceMAXTM·Updated: O2/11/2026

![](images/8ef6e031a3a2a26e9cf70f4f1310a058b17c638bde6702564d67f90a652b3e0b.jpg)

![](images/ebbcf53615a07aebe1a9f908b9bdcc1af8ea95cd14282b95e354e5c541310808.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

Turning back to Nvidia’s systems, both Hopper and Blackwell saw a steady performance increase between vLLM 0.11.2 and 0.13.0. Soon, we will update recipes for Nvidia GPUs to use the latest vLLM version and we expect even greater

performance gains after making the switch. We also observed a performance bump in the latest 1.2.0 version of TRT-LLM.

回到 Nvidia 的系统，Hopper 和 Blackwell 在 vLLM 0.11.2 到 0.13.0 版本之间都经历了稳步的性能提升。很快，我们将更新 Nvidia GPU 的配置⽅案以使⽤最新的 vLLM版本，并预计在切换后会获得更⼤的性能增益。我们还观察到在最新的 1.2.0 版本TRT-LLM中也存在性能提升。

Changelog (1date with changes)

●● 2026-01-02

·UpdatevLLM image fromvO.11.2 to vO.13.0   
·Add VLLM_MXFP4_USE_MARLIN=1to H1OO and H2OO benchmark scripts

Git Commit Workflow Run

gpt-oss 12OB·FP4·8K/1K·Source:SemiAnalysis InferenceMAXTM·Updated:O2/11/2026

![](images/5e3d0fe018b557645ad3e9e7fb7ab6a360350473dfaa2889c6e3a68e6b39d131.jpg)  
Token Throughput per GPU vs. Interactivity

![](images/5811a16a043fa2b4f7af7f8da195acd97ebe3bb04bdbbd296582751cf0b747b6.jpg)

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

Changelog (1 date with changes)

●2026-02-05

· Update GPT-OSS FP4 B2OO TRT pareto configurations and new container image

·Extend maximum concurrency to 256 acrossallsequence lengths

Git Commit Workflow Run

![](images/223ee0da0a196c5d93e8e40dedaeb935f10daf429be0de1f368a2394b8ea041f.jpg)

Token Throughput per GPU vs.Interactivity

gpt-oss12OB·FP4·8K/1K·Source:SemiAnalysis InferenceMAXTM·Updated:O2/11/2026

![](images/9d36657513366f2627503251e060866fba181e2e60adc3661b358e69e169ad73.jpg)

![](images/5b7d226b5a29047dfdbaed05fa77a3c320cc2e354886be977b9972c2ea020cbe.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

# Disaggregated Inference Frameworks

# 解耦推理框架

NVIDIA uses Dynamo for its disaggregated inference setup. Dynamo is an inference framework designed for multi-node distributed inference, featuring techniques such as prefill-decode disaggregation, request routing, and KV cache offloading. It is inference-engine agnostic, allowing us to use SGLang and TRT LLM as backends in our benchmark. For AMD, we use SGLang with two different KV cache transfer frameworks: MoRI and Mooncake. MoRI is a high-performance communication interface focusing on RDMA and GPU integration, offering applications such as network collective operations and expert parallel kernels. Mooncake, which recently joined the PyTorch ecosystem, supports prefill-decode disaggregation and many fault

NVIDIA 在其解耦推理设置中使⽤了 Dynamo。Dynamo 是⼀个专为多节点分布式推理设计的推理框架，具有预填充-解码解耦（prefill-decode disaggregation）、请求路由和 KV缓存卸载等技术。它与推理引擎⽆关，这使得我们能够在基准测试中使⽤SGLang 和 TRT LLM 作为后端。对于 AMD，我们使⽤ SGLang 配合两种不同的 KV缓存传输框架：MoRI 和 Mooncake。MoRI 是⼀个专注于 RDMA 和 GPU 集成的⾼性能通信接⼝，提供⽹络集合通信操作和专家并⾏内核等应⽤。Mooncake 最近加⼊了 PyTorch ⽣态系统，⽀持预填充-解码解耦以及许多容错多节点特性。

# DeepSeek Disagg +WideEP Results Deep Dive

# DeepSeek 解耦 + WideEP 结果深度解析

At all most interactivity levels, disagg outperform aggregated inference (grey lines) in terms of total token throughput per GPU. Multi-node disaggregrated prefill framemogs single node aggregrated serving.

在⼏乎所有的交互⽔平下，就每颗 GPU的总 Token吞吐量⽽⾔，解耦推理的表现都优于聚合推理（灰⾊线条）。多节点解耦预填充（prefill）的效果远超单节点聚合服务。

![](images/88b5b04e3088f12698ab0dd1620bda8c90223ddd9ee6c8bdeb1712c2382d0808.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

Nvidia continues to push new updates for B200/GB200 FP8. The latest data on DeepSeek FP8 B200 TRT single node (both MTP enabled/disabled) vs GB200 Dynamo+TRT disagg (both MTP enabled/disabled). This indicates consistent engineering effort to improve rack-scale inference software and wideEP kernels.

Nvidia 持续为 B200/GB200 FP8 推送更新。最新数据显⽰了 DeepSeek FP8 在 B200TRT 单节点（开启/禁⽤ MTP）与 GB200 Dynamo+TRT 解耦模式（开启/禁⽤ MTP）下的对⽐。这表明 Nvidia 在改进机架级推理软件和 wideEP内核⽅⾯投⼊了持续的⼯程努⼒。

![](images/7c173672d698596400ecdfae565b7fd65dbdaa659ce03764e753f40bfe31c7c2.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

When comparing MI355X disaggregated inference vs aggregated inference, we noticed a similar pattern. Disaggregated inference only overtakes aggregated inference at low interactivity, high batch sizes. This is true across FP4, and it is likely due to poorly optimized kernels.

在对⽐ MI355X 的解耦推理（disaggregated inference）与聚合推理（aggregatedinference）时，我们观察到了类似的模式。解耦推理仅在低交互性、⾼批处理量（batch size）的情况下才会超越聚合推理。在 FP4 精度下情况也是如此，这很可能是由于内核（kernels）优化不⾜导致的。

![](images/7139a1f6466f39268ff320544e5d7a28692b193650e6c45a3c04b805d8cc148e.jpg)

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

When composing disagg prefill+wideEP with FP4 on the MI355X, we observe suffers subpar performance.

当在 MI355X 上将解耦预填充（disagg prefill）和 wideEP 与 FP4 结合使⽤时，我们观察到其性能表现⽋佳。

Although theoretical modeling shows that disagg inference on MI355Xs should perform way better than single node, disagg actually performs worse for higher interactivity levels due to a lack of kernel and collective optimization in the ROCm software stack when composing multiple SOTA inference optimizations together.

虽然理论模型显⽰ MI355X 上的解耦推理性能应远优于单节点，但由于 ROCm 软件栈在将多种最先进的推理优化组合在⼀起时缺乏内核和集合通信优化，解耦推理在较⾼交互性⽔平下的实际表现反⽽更差。

![](images/fab1601bed30695dd490936968c4774e499be4dbab8916d891fb66fefd1dadd6.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

# Nvidia TensorRT LLM and NVL72

# Nvidia TensorRT LLM 与 NVL72

TensorRT LLM already serves billions of tokens per hour globally across providers like TogetherAI and other advanced providers, and it has really allowed the GB200 NVL72 and GB300 NVL72 to shine, delivering more than double the performance at high throughput. MTP boosts these results even further, making use of the chips’ full potential.

TensorRT LLM已经通过 TogetherAI等先进供应商在全球范围内每⼩时处理数⼗亿个 token。它真正让 GB200 NVL72 和 GB300 NVL72 ⼤放异彩，在⾼吞吐量下提供了两倍以上的性能。MTP进⼀步提升了这些结果，充分发挥了芯⽚的全部潜⼒。

put per GPU vs.Interactivity

1K·Source:SemiAnalysis InferenceMAX·Updated:O2/12/2026

ples-to-applescomparisor

![](images/bceee8ed5ebc1c1ce79d5c1fe4b94c5f9fab6bc1851bc179adfba2902c3db706.jpg)  
putper GPUvs.Interactivity

1K·Source:SemiAnalysis InferenceMAX·Updated O2/12/2026

ples-to-applescomprison

![](images/901d77592d641b8b67fe4897cb149d62a7ecd5e4491065b5637aa718edd85ad3.jpg)

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

The benefits delivered from the larger world size of the NVL72 family is also evident if we look at cost graphs. At a fixed interactivity level of 60 tok/s/user, each GB200 NVL GPU produces slightly less than triple the number of tokens/s than each B200 does.

如果我们观察成本图表，NVL72 系列更⼤的集群规模（world size）所带来的收益也显⽽易⻅。在 60 tok/s/user 的固定交互⽔平下，每颗 GB200 NVL GPU 产⽣的每秒token 数略低于每颗 B200 的三倍。

SemiAnalysis InferenceX is free open source software and reader-supported. To receive new posts and support our work, consider becoming a free or paid subscriber.

SemiAnalysis InferenceX 是一款免费的开源软件，并由读者支持。如需接收新文章并支持我们的工作，请考虑成为免费或付费订阅者。

![](images/7c7a1739d7c58cd1502c46f4e62c7dde6a34d971e4b42f5146162fbf8e30ace1.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

This gap shrinks as interactivity increases. At 130 tok/s/user, the GB200 NVL72 has nearly no advantage and is even more expensive on a $\$ 1$ Million tokens basis. At low batch sizes, the inference workload shrinks enough to fit within a single HGX node’s NVLink domain (i.e. 8 GPUs), and the GB200 NVL72’s larger scale-out advantage starts to disappear.

随着交互性的增加，这⼀差距会缩⼩。在 $1 3 0 ~ \mathrm { t o k } / \mathrm { s } / \mathrm { u s e r }$ 的速度下，GB200 NVL72 ⼏乎没有任何优势，甚⾄在每百万 token成本（$/Million tokens）上更贵。在低批处理⼤⼩（batch size）下，推理⼯作负载缩⼩到⾜以容纳在单个 HGX节点的 NVLink 域内（即 8 个 GPU），此时 GB200 NVL72 的⼤规模扩展优势开始消失。

![](images/57116f1cdf14ae0f12ed110a05c4d810cfdc3e5cefd602d39912738ae83e15df.jpg)

# Nvidia versus AMD Disagg Prefill

# NVIDIA 对阵 AMD 分离式预填充

With today’s release of InferenceXv2, for the first time the ML community is able to see a full Pareto frontier for open-source MI355X distributed inference. We show Pareto curves for the B200 and MI355X with and without enabling MTP.

随着今天 InferenceXv2 的发布，机器学习社区⾸次能够看到开源 MI355X 分布式推理的完整帕累托前沿（Pareto frontier）。我们展⽰了 B200 和 MI355X 在启⽤和不启⽤MTP情况下的帕累托曲线。

For FP8 disagg prefill, MI355X (MoRI SGLang) is quite competitive with B200 (Dynamo SGLang). Wide EP is not used for either of these configs as all prefill/decode instances run using EP8 at the most. At both ends of the throughput versus interactivity Pareto frontier, MI355X falls behind the B200 slightly. However, MI355X disagg has a slight advantage for certain levels of interactivity in the middle of the curve. Both the B200 and the MI355X benefit from employing MTP, and we observe the same relative performance improvement for both chips when using MTP.

对于 FP8 分离式预填充，MI355X（MoRI SGLang）与 B200（Dynamo SGLang）相⽐颇具竞争⼒。这两种配置均未使⽤ Wide EP，因为所有预填充/解码实例最多以 EP8运⾏。在吞吐量与交互性帕累托前沿（Pareto frontier）的两端，MI355X 均略逊于B200。然⽽，在曲线中间的某些交互⽔平上，MI355X 分离式架构具有微弱优势。B200 和 MI355X 都能从采⽤ MTP 中获益，且在使⽤ MTP 时，我们观察到这两款芯⽚的相对性能提升基本⼀致。

![](images/a4cc911d7bd7ad44122f509e4d668730654596790ebec291d628e4bb4f29f37a.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

However, if we were to only measure output (decode) token throughput, we see that output token throughput is much higher for the B200 than for the MI355X at lower interactivity levels. Note that when looking at output token only throughput for disaggregated inference configurations, we normalize throughout by the number of decode GPUs, not total GPUs. It is possible that different numbers of GPUs are used for output when running inference jobs on the B200 and MI355X, but the bottom line is that whatever configuration decode is run on, B200 gets the decode job done faster.

然⽽，如果我们仅衡量输出（解码）Token 吞吐量，我们会发现在较低的交互⽔平下，B200 的输出 Token吞吐量远⾼于 MI355X。请注意，在查看分离式推理配置的纯输出 Token吞吐量时，我们是按解码 GPU的数量⽽⾮总 GPU 数量进⾏归⼀化处理的。在 B200 和 MI355X 上运⾏推理任务时，⽤于输出的 GPU 数量可能不同，但归根结底，⽆论在何种配置下运⾏解码，B200 都能更快地完成解码任务。

SemiAnalysis is free open source software and reader-supported. To receive new posts and support our work, consider becoming a

# SemiAnalysis 是免费开源软件，并由读者支持。如需接收新文章并支持我们的工作，请考虑成为免费或付费订阅者。

# Output Token Throughput per GPU vs.Interactivity

DeepSeek R1O528·FP8·8K/1K·Source:SemiAnalysis InferenceMAXTM·Updated:O2/13/2026

![](images/25b128dd7e2e40f4c8b55d21d0e6a4783f013e79fbe38464022ebb4b4afadc22.jpg)

t withaggregatedconfigsnotanapples-to-applescomparison

![](images/2ef3003ff404ff71a20b3518b298acb66ad170dcbf6a178ca2283f9f0e286b95.jpg)

# Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

Despite the MI355X being competitive in FP8 disagg, its FP4 performance suffers from composability issues. AMD single node FP4 performance is decent, but when we compare AMD FP4 disagg prefill to Nvidia, performance is subpar and the MI355X gets absolutely mogged by Nvidia’s B200. In a 1k1k scenario, the MI355X (MoRI SGLang) with MTP barely manages to beat the B200 (Dynamo SGLang) without MTP.

尽管 MI355X 在 FP8 分离式架构（disagg）中具有竞争⼒，但其 FP4 性能却受困于组合性问题。AMD的单节点 FP4 性能尚可，但当我们将 AMD的 FP4 分离式预填充（prefill）性能与 NVIDIA 对⽐时，其表现不尽如⼈意，MI355X 完全被 NVIDIA 的B200 碾压。在 1k1k 场景下，开启 MTP 的 MI355X（MoRI SGLang）仅勉强胜过未开启 MTP 的 B200（Dynamo SGLang）。

![](images/00db3fa7b469535e2874ea6ae63353c3b00f3fdaf0850204fdc9832bbe594814.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

Once we bring Dynamo TRT-LLM into the equation, the B200’s performance is boosted even more to the point that the MI355X even with MTP can’t match the B200’s performance with Dynamo TRT-LLM and MTP. The MI355X can only match the B200 (without MTP) in performance by using MTP, and only for a range of interactivities from ~60 tok/s/user through ~120 tok/s/user.

⼀旦我们将 Dynamo TRT-LLM纳⼊考量，B200 的性能将得到进⼀步提升，以⾄于即使开启了 MTP 的 MI355X 也⽆法与开启了 Dynamo TRT-LLM 和 MTP 的 B200 性能相媲美。MI355X 只有在开启 MTP 的情况下，且仅在每⽤⼾每秒约 60 到 120 标记（tok/s/user）的交互范围内，才能在性能上追平 B200（未开启 MTP）。

![](images/29c5f5b1b9e664d465ced4c72b78cb9f63c1356a0a64b4a1f059462efd421719.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

When comparing Dynamo TRTLLM B200 disagg prefill to SGLang MoRI MI355 disagg prefill, AMD gets framemogged due to the more mature implementation of disagg prefill on TRTLLM.

在对⽐ Dynamo TRTLLM B200 分离式预填充（disagg prefill）与 SGLang MoRIMI355 分离式预填充时，由于 TRTLLM上的分离式预填充实现更为成熟，AMD在性能表现上被完全碾压。

![](images/3764926b9f2b4a2d47f444870f876d15191bf8a1d99be929a1d704de6b4a88b2.jpg)

# Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

![](images/a38166cc6d68b44bb74d5fd83e1863e076cd83e2dc21352310882fbe919ded35.jpg)

Source: Dwarkesh Podcast and SemiAnalysis

来源：Dwarkesh Podcast 与 SemiAnalysis

The diagram below shows us the various parallelism configurations that form up the MI355X (MoRI SGLang) Pareto frontier. Note that currently, wide EP is not employed for any points (i.e., configurations with EP 16, 32, etc.).

下图展⽰了构成 MI355X (MoRI SGLang) 帕累托前沿（Pareto frontier）的各种并⾏配置。请注意，⽬前任何点均未采⽤宽专家并⾏（EP）（即 EP 为 16、32 等的配置）。

![](images/a04641d9ccb56376d4ff97bb5d0485e3981298e3c63308e708145290e7c96ea1.jpg)  
Token Throughput per GPU vs. Interactivity   
DeepSeek R1O528·FP4,FP8·8K/1K·Source:SemiAnalysis InferenceMAXTM·Updated:O2/14/2026

![](images/517dc57289f2b6a2d6fe10f151d4fc520b6280488f7a35a52663363fe297fa9b.jpg)

MI355X(MoRISGLang)

# Resetfilter

![](images/6bda0b9a79a2cdeb07cc5c907c85037d5c13260e2c26e9bff735dfbfe6dba7b1.jpg)

LogScale Hide Non-Optimal

![](images/06008ac811a561d200109138dbc9a9155eb51d45fe512baaff4bc31b582f78af.jpg)

Hide Labels HighContrast

![](images/63783c10bfd09858e74a01628e7ea972647b1faae12d324facd6c0482b4a60c7.jpg)

Parallelism Labels

![](images/393c855c6ebd141d04759166df8d76f12fd1aa53455eac9863b49d3cdb3a4e55.jpg)

P4 FP8

→Collapse

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

# Unpacking Inference Providers’ Unit Economics

# 剖析推理提供商的单位经济效益

Below is a list on OpenRouter of all inference providers that serve DeepSeek R1 0528

FP8 along with their cost per million input/output tokens and average interactivity listed on. Disregarding Chutes, the middle of the pack provider serves at an

以下是 OpenRouter 上提供 DeepSeek R1 0528 FP8 的所有推理服务商列表，以及它们每百万输⼊/输出 token的成本和列出的平均交互速度。排除 Chutes之后，中游服务商的交互速度⼤约在 35 tok/s/user 左右。

# Providers forR10528

![](images/efcecebafe695e4f420650a3c195d9ed1312bf3431f31f0992b281da0287af97.jpg)

We can then use real InferenceX data to interpolate the cost per million input/output tokens at an interactivity level of 35 tok/sec/user, which is a reasonable interactivity

level given the data above.

随后，我们可以利⽤真实的 InferenceX 数据，在每秒每⽤⼾ 35 个 token（35tok/sec/user）的交互级别下，推算出每百万输⼊/输出 token 的成本。基于上述数据，这是⼀个合理的交互⽔平。

As we mention later in the article, this is best understood as baseline data and not completely representative of real-world inference, mainly because InferenceX benchmarks on random data and disables prefix caching. In other words, performance/cost will be at least this good. It is also important to note that there are not data points for each GPU at each interactivity level. Thus we cannot make exact comparisons at each degree of interactivity. We nevertheless think the bar chart comparisons presented below are (very) reasonable interpolations in lieu of using exact data points.

正如我们在⽂后提到的，这些数据最好被理解为基准数据，并不能完全代表真实世界的推理情况，这主要是因为 InferenceX 在随机数据上进⾏基准测试并禁⽤了前缀缓存（prefix caching）。换句话说，性能/成本表现⾄少会达到这个⽔平。同样需要注意的是，并⾮每个 GPU在每个交互级别都有对应的数据点。因此，我们⽆法在每个交互程度上进⾏精确对⽐。尽管如此，我们认为下⾯展⽰的柱状图对⽐是在缺乏精确数据点的情况下，进⾏的（⾮常）合理的推算。

Comparing disagg+wideEP configs at this interactivity level, we see just how effective distributed inference techniques are when it comes to both perf/TCO and overall throughput. We also see how large scale up domains (like GB300 and GB200 NVL72) absolutely dominate in total throughput per GPU.

对⽐该交互⽔平下的解耦 $^ { + }$ 宽域 EP配置，我们可以看到分布式推理技术在性能/TCO和总吞吐量⽅⾯的显著成效。我们还看到，⼤规模扩展域（如 GB300 和 GB200NVL72）在单 GPU总吞吐量⽅⾯占据绝对优势。

It is interesting to note that at this interactivity level (on an 8k1k workload type), the B200 can achieve the best perf/TCO when MTP is enabled. Below we also list the Total

Cost of Ownership (TCO) (Owning – Hyperscaler) for each GPU:

值得注意的是，在这种交互⽔平下（基于 8k1k⼯作负载类型），启⽤ MTP 后的 B200可以实现最佳的性能/TCO（总拥有成本）。下⾯我们还列出了每种 GPU 的总拥有成本（TCO）（所有权模式——超⼤规模云⼚商）：

TCO $/GPU/hr:

GB200 NVL72:2.21

GB300NVL72:2.652

B200:1.95

B300:2.34

MI355X:1.48

H200:1.41

MI325X:1.28

H100: 1.3

MI300X:1.12

Source: SemiAnalysis TCO Model

来源：SemiAnalysis TCO 模型

![](images/3d7a0c2c18d974104399b8e6292116b3dc2056d6151fcac4939dc9b0a8e5e333.jpg)

![](images/461194bfa0fce5a75d89c3885295b6d9e54600a2c7e9f8dbb676546a5fac951f.jpg)

![](images/afd3230b420c898c8f3a88cb570ee40749ddbfc9a66378f42c25688745978013.jpg)

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

Let’s use the findings above to dig deeper into the unit economics of serving LLMs at scale. From the OpenRouter data above, we see that Crusoe serves at 36 tok/sec/user at $\$ 1.35/\mathrm { M }$ input tokens and $\$ 5.40/\mathrm { M }$ output tokens. If we assume no cache hits and that Crusoe is using at least H200s with SOTA inference techniques like MTP, disagg, and wide EP, the data above suggests they incur a cost of no more than $\$ 0.226 \$ 1$ input tokens and $\$ 2.955/\mathrm { M }$ output tokens for a profit margin of up to $8 3 \%$ gross margin (depreciation counted in cost of goods sold) on input tokens and $45 \%$ gross margin on

output tokens.

让我们利⽤上述发现，深⼊探讨⼤规模提供 LLMs服务的单位经济效益。根据上述OpenRouter 的数据，我们看到 Crusoe 以 36 tok/sec/user 的速度提供服务，价格为每百万输⼊ token 1.35 美元，每百万输出 token 5.40 美元。如果我们假设没有缓存命中，且 Crusoe ⾄少使⽤了 H200 以及 MTP、解耦（disagg）和宽域专家并⾏（wideEP）等最先进的推理技术，上述数据表明，他们的成本不超过每百万输⼊ token 0.226美元和每百万输出 token 2.955 美元，这意味着输⼊ token 的⽑利率⾼达 $8 3 \%$ （折旧计⼊销售成本），输出 token的⽑利率为 $45 \text{‰}$ 。

SemiAnalysis InferenceX is free open source software and reader-supported. To receive new posts and support our work, consider becoming a free or paid subscriber.

SemiAnalysis InferenceX 是一款免费的开源软件，并由读者支持。如需接收新文章并支持我们的工作，请考虑成为免费或付费订阅者。

Of course, these assumptions may not be exactly correct and these calculations don’t account for downtime or underutilization, but this gives an idea of some cool math you can do with InferenceX data. More analysis on the economics of inference can be found in the SemiAnalysis Tokenomics Model.

当然，这些假设可能并不完全准确，且这些计算未考虑停机时间或利⽤率不⾜的情况，但这展⽰了利⽤ InferenceX 数据可以进⾏的⼀些有趣的数学推演。更多关于推理经济学的分析可以在 SemiAnalysis Tokenomics 模型中找到。

The OpenRouter data also shows Nebius AI Studio (Fast) serving DeepSeek FP4 at 167 tok/sec/user at $\$ 2/\mathbf { M }$ input, $\$ 6/\mathbfcal { M }$ output tokens. Adjusting the interactivity level in InferenceX accordingly and we see the following data.

OpenRouter 的数据还显⽰，Nebius AI Studio (Fast) 以 167 标记/秒/⽤⼾的速度提供DeepSeek FP4 服务，价格为每百万输⼊标记 2 美元，每百万输出标记 6 美元。相应地调整 InferenceX 中的交互级别后，我们得到了以下数据。

![](images/3dd50751802426424220325818ccaa4aad169bd7563b129cabc30713f6ddb3dd.jpg)

![](images/6942aff9f01f3f0f7541e7789d3bfd4778d0f4af7d07b69219632f642873c4ed.jpg)

![](images/4b193fb12ab58d8e5f69348c2a52f2b8e0f2e9a373e28907933e114ebc1472f4.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

At this high of interactivity, it becomes necessary to employ speculative decoding techniques like MTP to achieve high enough throughput to make inference economical. Luckily, MTP can increase throughput with relatively low risk to overall model accuracy. We will go on to talk more about MTP, and how it can be applied to increase throughput / decrease cost, in later sections of this article.

在如此⾼的交互性下，有必要采⽤像 MTP 这样的推测解码技术，以实现⾜够⾼的吞吐量，从⽽使推理具备经济性。幸运的是，MTP 可以在对模型整体准确性⻛险相对较低的情况下提⾼吞吐量。我们将在本⽂后⾯的章节中进⼀步讨论 MTP，以及如何应⽤它来提⾼吞吐量并降低成本。

Lastly, we show one more chart of an FP8 DeepSeek workload served at 125 tok/s/user. This is another low latency workload where MTP considerably improves economic viability. As with the previous example, we note that at these higher ranges of interactivity, the cheapest configs all use MTP.

最后，我们展⽰了另⼀张在 125 tok/s/user 速率下运⾏ FP8 DeepSeek ⼯作负载的图表。这是另⼀个低延迟⼯作负载，其中 MTP 显著提⾼了经济可⾏性。与之前的⽰例⼀样，我们注意到在这些较⾼的交互性范围内，最便宜的配置都使⽤了 MTP。

Cost ($/M tok) at 125.0 tok/s/user   
![](images/69f3c6a9f959b9ad9c22228eceb07c831115fb5df48bd2c70d411287be1b6f19.jpg)  
Source: SemiAnalysis InferenceX   
来源：SemiAnalysis InferenceX

# Nvidia Disagg Prefill and WideEP

# Nvidia 解耦预填充（Disagg Prefill）与宽 EP（WideEP）

EP requires all-to-all communication, where every GPU needs to send tokens to every other GPU. This is extremely bandwidth hungry. Recall that Nvidia’s servers have two separate networking domains – the scale-up NVLink domain, and the Scale-out Domain, usually using InfiniBand or Ethernet as the networking protocol.

EP 需要 all-to-all 通信，即每个 GPU 都需要向其他所有 GPU 发送 token。这对带宽的需求极⾼。回想⼀下，Nvidia的服务器有两个独⽴的⽹络域——纵向扩展（scale-up）的 NVLink 域，以及横向扩展（scale-out）域（通常使⽤ InfiniBand 或以太⽹作为⽹络协议）。

NVLink domain (within the NVL72 rack): 72 GPUs connected via NVLink with $9 0 0 \mathrm { G B } / s$ uni-directional bandwidth per GPU. This is roughly 7-10x the bandwidth of the InfiniBand/Ethernet based scale-out network.

NVLink 域（NVL72 机架内）：72 颗 GPU 通过 NVLink 连接，每颗 GPU 拥有900 GB/s 的单向带宽。这⼤约是基于 InfiniBand/以太⽹的扩展⽹络（scale-outnetwork）带宽的 7-10 倍。

InfiniBand/RoCEv2 Ethernet (outside of the NVL72 rack): Typically 400-800 Gbit/s per GPU uni-directional (50-100 GB/s). Note that all our testing for Nvidia was conducted on InfiniBand based clusters.

InfiniBand/RoCEv2 以太⽹（NVL72 机架外）：通常每颗 GPU 为 400-800 Gbit/s单向（ $\left( 5 0 { - } 1 0 0 ~ \mathrm { G B } / s \right)$ ）。请注意，我们针对 Nvidia的所有测试均在基于 InfiniBand的集群上进⾏。

TP shards every layer’s weight matrices across GPUs. This means that every single token at every single layer requires up to two all-reduce communications (one after the column-parallel GEMM, one after the row-parallel GEMM). For EP, all-to-all is done only at MoE layers. Each GPU sends only the tokens routed to each expert. This means cheaper comms across all layers for EP vs TP.

张量并⾏（TP）将每⼀层的权重矩阵分⽚到各个 GPU上。这意味着每⼀层的每⼀个token都需要多达两次 all-reduce通信（⼀次在列并⾏ GEMM之后，⼀次在⾏并⾏GEMM 之后）。⽽对于 EP，仅在 MoE 层进⾏ all-to-all 通信。每个 GPU 只发送路由到对应专家的 token。这意味着与 TP相⽐，EP在所有层上的通信开销更低。

Because EP’s all-to-all communication bandwidth requirements scale with the number of participants, staying within the high-bandwidth NVLink domain before having to cross the slower IB/Eth fabric is better. With NVL72, EP across 72 GPUs is possible without ever leaving NVLink, whereas previous generations (with only 8-GPU NVLink domains) could only do EP across 8 GPUs at NVLink speed before hitting the slower

IB/Eth networks.

由于 EP的 All-to-all 通信带宽需求随参与者数量⽽增加，因此在跨越较慢的 IB/以太⽹架构之前，尽可能保留在⾼带宽 NVLink域内是更好的选择。借助 NVL72，可以在不离开 NVLink 的情况下实现跨 72 个 GPU 的 EP；⽽前⼏代产品（仅具有 8-GPUNVLink 域）在触及较慢的 IB/以太⽹⽹络之前，只能以 NVLink 速度在 8 个 GPU 之间进⾏ EP。

SemiAnalysis InferenceX is free open source software and reader-supported. To receive new posts and support our work, consider becoming a free or paid subscriber.

SemiAnalysis InferenceX 是免费的开源软件，并由读者支持。如需接收新文章并支持我们的工作，请考虑成为免费或付费订阅者。

Wide EP also has a major advantage in weight loading efficiency. For a model like DeepSeek R1, decode is memory-bandwidth-bound: the bottleneck is how fast GPUs can load weights from HBM. With wide EP (e.g., DEP32), 32 GPUs collectively hold and load the 670B weights once, each loading only its shard $( \sim 2 1 \tt { B } )$ . The total HBM bandwidth of all 32 chips is applied to loading a single copy of the model. By contrast, with narrower EP and more DP replicas (e.g., 5xDEP8), each of the 5 replicas needs its own full copy of the 670B weights, that’s $5 { \times } 6 7 0 \mathrm { B } = 3 . 3 5 \mathrm { T }$ of redundant weight loading across the system. EP amortizes weights across chips; DP replicates them. This is why wider EP, enabled by high-bandwidth interconnects like NVLink, delivers

宽专家并⾏（Wide EP）在权重加载效率⽅⾯也具有重⼤优势。对于像 DeepSeek R1这样的模型，解码过程受内存带宽限制：瓶颈在于 GPU从 HBM 加载权重的速度。采⽤宽 EP（例如 DEP32）时，32 颗 GPU共同持有并加载⼀次 670B 的权重，每颗GPU仅加载其分⽚（约 21B）。所有 32 颗芯⽚的总 HBM 带宽都⽤于加载模型的单个副本。相⽐之下，如果采⽤较窄的 EP 和更多的 DP副本（例如 5xDEP8），5 个副本中的每⼀个都需要各⾃完整的 670B 权重副本，这意味着整个系统会产⽣ $5 { \times } 6 7 0 \mathrm { B } =$ 3.35T 的冗余权重加载。EP将权重摊销到各芯⽚上，⽽ DP 则复制权重。这就是为什么在 NVLink等⾼带宽互连的⽀持下，更宽的 EP 能提供显著更⾼的单 GPU吞吐量。

![](images/66ff5e3cc5a8c18404de057dd9a7a29346b9f0605a155fe1735023fdc21966e4.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

Generally, TP is preferred at lower concurrencies due to load balancing. At small batch sizes, EP suffers from uneven token-to-expert routing, leaving some GPUs underutilized while others are overloaded. TP avoids this since each GPU holds a slice of every expert and always gets an equal share of work. At lower concurrency, the cost

of this load imbalance outweighs TP’s additional communication overhead.

通常情况下，由于负载均衡的原因，在低并发时 TP（张量并⾏）更具优势。在⼩批量（batch size）情况下，EP（专家并⾏）会⾯临 Token到专家路由不均的问题，导致部分 GPU利⽤率不⾜，⽽另⼀些则过载。TP 避免了这种情况，因为每个 GPU都持有每个专家的⼀部分，并且始终获得均等的⼯作量。在低并发下，这种负载不均衡带来的损失超过了 TP额外的通信开销。

At higher concurrencies, this tradeoff changes. Expert activation becomes more evenly distributed across larger batch sizes, and EP’s communication and weight-loading advantages dominate over TP’s expensive per-layer all-reduce. In the middle of the curve, hybrid $\mathrm { T P + E P }$ configurations balance both concerns using small TP groups within each expert for load balancing while EP is used across the wider set of GPUs to amortize weights and reduce communication.

在⾼并发情况下，这种权衡发⽣了变化。随着批量⼤⼩的增加，专家激活的分布变得更加均匀，EP 在通信和权重加载⽅⾯的优势超过了 TP昂贵的逐层 All-reduce开销。在曲线的中段，混合 $\mathrm { T P + E P }$ 配置平衡了这两⽅⾯的考量：在每个专家内部使⽤⼩型TP组进⾏负载均衡，同时在更⼴泛的 GPU集合中使⽤ EP来分摊权重并减少通信。

For higher interactivity levels (low batch size), large scale-up world sizes tend not to deliver stronger performance. B300 disagg over IB has the same performance as GB300 with NVL72, since the workload is latency-bound, not bandwidth-bound. The massive NVLink bandwidth advantage of NVL72 doesn’t matter because not even the much slower IB link is saturated by the tiny batches of tokens in flight.

对于⾼交互性⽔平（⼩批次⼤⼩）⽽⾔，⼤规模的扩展（scale-up）规模往往⽆法提供更强的性能。基于 IB ⽹络的 B300 解耦⽅案与采⽤ NVL72 的 GB300 性能相当，因为此时的⼯作负载受限于延迟⽽⾮带宽。NVL72 巨⼤的 NVLink 带宽优势并不重要，因为即使是速度慢得多的 IB 链路，也不会被传输中的微⼩ Token 批次所填满。

Prefill/decode disaggregation also plays a role. Prefill is compute-heavy and bursty; decode is memory-bandwidth-bound and steady-state. When they share the same GPUs, they interfere with each other, causing latency jitter and wasted capacity. Separating them onto dedicated GPU pools lets each run a workload matched to its characteristics, improving effective utilization. This is why disaggregated B200 configs outperform single-node B200 in the middle of the throughput-interactivity curve. PD

separation combined with wider EP across more GPUs over IB amortizes weights more efficiently than cramming both phases onto a single 8-GPU node.

预填充/解码（Prefill/Decode）解耦也发挥了作⽤。预填充是计算密集型且具有突发性的；解码则是受内存带宽限制且处于稳态的。当它们共享相同的 GPU 时，会相互⼲扰，导致延迟抖动和容量浪费。将它们分离到专⽤的 GPU池中，可以让每个池运⾏与其特性相匹配的⼯作负载，从⽽提⾼有效利⽤率。这就是为什么在吞吐量-交互性曲线的中段，解耦后的 B200 配置优于单节点 B200。预填充/解码分离结合通过 IB⽹络在更多 GPU上实现更⼴泛的专家并⾏（EP），⽐将两个阶段都挤在单个 8-GPU节点上能更有效地摊销权重开销。

Side Note: the 10x inference engineers at TogetherAI noticed an pattern for multi-turn traffic where the requirements of first turn prefill is much different from the following turns prefill’s and disaggregrated it leading to better TTFT performance.

旁注：TogetherAI的顶尖推理⼯程师注意到多轮对话流量中存在⼀种模式，即⾸轮预填充（prefill）的需求与后续轮次的预填充需求⼤不相同，并对其进⾏了解耦，从⽽实现了更好的⾸字延迟（TTFT）性能。

Token Throughput per GPU vs. Interactivity

DeepSeek R1O528·FP4·8K/1K·Source:SemiAnalysis InferenceMAXim·Updated:02/14/2026

![](images/e4ce8265d95f2e6642c26d0ad8ce298da6a374a80dae1c928a2bdd54524cb0b5.jpg)

![](images/5548a62f7d5f65a9aa46ba608e5b37ff2457c98e2dab175ba71d3ecfc1c71d24.jpg)

GB200 NVL72(Dynamo TRT)

B200 (DynamoTRT)

B200(TRT)

Resetfilter

LogScale

Hide Non-Optimal

![](images/fa38edbb74999c5dd23a6a86d8e7a0aaa8036895f8f64098cb877fdbbb891665.jpg)

Hide Labels HighContrast

![](images/19beccd21e77dc765621e3c3e3f786a470561f22cb0ad70dfdb31c1c681330f1.jpg)

ParallelismLabels

![](images/0acd7bead82e9b5fd4be78c999d816363ccbdf52f9fb0ea4b87436f31414b159.jpg)

P4 FP8

→Collapse

om·Dragtopan·Double-clicktoreset·Clickapointtopintooltip

# Jensen Under Promising and Overdelivering - Hopper vs Blackwell vs Rack Scale NVL72

# 黄仁勋的“少承诺多兑现”——Hopper vsBlackwell vs 机架级 NVL72

At GTC 2024, Jensen was on stage promising up to 30x performance gains from H100 to GB200 NVL72, everyone thought it was classic marketing lookmaxxing and would not be achievable in real world. Many looked to come up with labels for this perceived use of a reality distortion field so they could crack more Jensen Math jokes. Indeed – we did point to the comparison of 30x performance difference between the worst case for H200 on FP8 to a reasonable case of the GB200 on FP4.

在 GTC 2024 上，⻩仁勋在台上承诺从 H100 到 GB200 NVL72 将实现⾼达 30 倍的性能提升，当时所有⼈都认为这是典型的营销话术，在现实世界中⽆法实现。许多⼈试图为这种被感知的“现实扭曲场”贴上标签，以便编造更多关于“⽼⻩数学”的笑话。事实上，我们也曾指出，这 30 倍的性能差异是将 H200 在 FP8 精度下的最差情况与GB200 在 FP4 精度下的合理情况进⾏对⽐得出的。

![](images/83a9e36d5b1cd94da2606090240463be544f9966a8f37f95986d3c5f1800d6aa.jpg)

# Nvidia Blackwell Perf TCO Analysis - B100 vs B200 vs GB200NVL72

Nvidia Blackwell 性能与总拥有成本（TCO）分析——B100 vs B200vs GB200NVL72

DYLAN PATEL AND DANIEL NISHBALL· 2024年4月10日DYLAN PATEL 和 DANIEL NISHBALLRead full story 阅读全文

![](images/78215616f8206417d3f34a889a4a3f4f7e4fbb5314b703027810a6aff1771c03.jpg)  
Source: Nvidia GTC 2024

来源：Nvidia GTC 2024

But it turns out the joke is on them. Fast forward almost two years later, and we can now see that it wasn’t marketing hype lookmaxing after all, and Jensen was actually under promising on Blackwell performance the whole time. From our testing, Blackwell is so good at large scale MoE inferencing compared to even a strong H100 disagg+wideEP FP8 baseline that it, at 116 toks/s/user, delivers up to 98x better perf on GB200 NVL72 FP4 and up to 100x better perf on GB300 NVL72 FP4! Maybe the new Jensen Math rule is that he delivers double whatever he promises in terms of token throughput. The more you spend, the more you save indeed!

但事实证明，被嘲笑的其实是他们。快进到近两年后的今天，我们现在可以看到，这根本不是什么营销噱头的“颜值包装”，⻩仁勋在当时其实⼀直低估了 Blackwell的性能表现。根据我们的测试，与强⼤的 H100 解耦 $^ +$ 宽专家并⾏（wideEP）FP8 基准测试相⽐，Blackwell 在⼤规模 MoE 推理⽅⾯的表现极其出⾊，在 GB200 NVL72 FP4上可提供⾼达 116 toks/s/user 的速度，性能提升达 98 倍；⽽在 GB300 NVL72 FP4上，性能提升更是⾼达 100 倍！也许新的“⽼⻩定律”是：在 Token吞吐量⽅⾯，他交付的性能总是他承诺的两倍。果然是“买得越多，省得越多”！

![](images/9ecd4cac50914babe716807190a78fbf0f365e2f6b945885e17cde3b03c09bd6.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

Even when factoring in the increased total cost of ownership of Blackwell and Blackwell Ultra, we see a 9.7x(40 tok/s/user) up to 65x(116 tok/s/user) improvement in tokens per dollar compared to Hopper. You can explore Hopper vs Blackwell performance in detail on our free website. Blackwell performance is so good compared to Hopper that we needed to an log scale to our dashboard in order to visualize it.

即便考虑到 Blackwell 和 Blackwell Ultra 增加的总拥有成本，我们仍能看到与Hopper 相⽐，其每美元⽣成的 Token 数量提升了 9.7 倍（ $\mathbf { \xi } ^ { \prime } 4 0 \ t o \mathbf { k } / s /$ ⽤⼾）⾄ 65 倍（116 tok/s/⽤⼾）。您可以在我们的免费⽹站上详细探索 Hopper 与 Blackwell 的性能对⽐。Blackwell 的性能相较于 Hopper 提升巨⼤，以⾄于我们需要在仪表盘中引⼊对数刻度才能将其可视化。

![](images/81f8a3e4d2d843dbb5299abda9777f4ac68b99f9166283b8c81c70864664feca.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

As mentioned earlier in the article, B300 servers only connect at most 8 GPUs using the 900GByte/s/GPU NVLink scale-up network whereas GB300 NVL72 servers connect 72 GPUs using the NVlink scale-up network. So when we need more than 8 GPUs (but less than 72 GPUs) for the inference setup, we need to bring in multiple nodes of B300 servers to form our inference system which means communications falls back to the lower InfiniBand XDR scale-out network featuring 800Gbit/s (uni-di) per GPU of bandwidth. Compare this to a rack scale GB300 NVL72 which connects 72 GPUs over NVLink delivering 900GByte/s (uni-di) per GPU of bandwidth and we can see that the rack-scale server allows the GPUs in the inference setup to talk to each other with over 9x higher bandwidth compared to the case of the multiple nodes of

正如⽂章前⽂所述，B300 服务器最多仅能使⽤ 900GB/s/GPU 的 NVLink 纵向扩展（scale-up）⽹络连接 8 颗 GPU，⽽ GB300 NVL72 服务器则能通过 NVLink 纵向扩展⽹络连接 72 颗 GPU。因此，当推理设置需要超过 8 颗（但少于 72 颗）GPU时，我们需要引⼊多个 B300 服务器节点来构建推理系统，这意味着通信将回落到带宽较低的 InfiniBand XDR 横向扩展（scale-out）⽹络，其单向带宽仅为每 GPU800Gbit/s。相⽐之下，机架级的 GB300 NVL72 通过 NVLink 连接 72 颗 GPU，可提供每 GPU 900GB/s的单向带宽。由此可⻅，与多节点 B300 服务器⽅案相⽐，机架级服务器能让推理设置中的 GPU 以超过 9 倍的带宽进⾏互联通信。

SemiAnalysis is free open source software and reader-supported. To receive new posts and support our work, consider becoming a free or paid subscriber.

SemiAnalysis 是免费开源软件，并由读者支持。如需接收新文章并支持我们的工作，请考虑成为免费或付费订阅者。

# Output Token Throughput per GPU vs. Interactivity

DeepSeekR1O528·FP4·8K/1K·Source:SemiAnalysis InferenceMAXTm·Updated:O2/14/2026

![](images/74dc0e6f7211f7847e0b4648f662a441cae7be1daf8086355cf02279f6a9fff6.jpg)

withaggregatedcontigsnotanapples-to-applescomparison

![](images/2d8243b04b0336af6ac0152a969f9f4c0353fc1829015f6bfd8062db250f8fe9.jpg)

GB300 NVL72(Dynamo TRT,MTP)  
  
  
  
  
  
  
  
B300(DynamoTRT）

# Reset filter

![](images/81f8fb4274139894776ad3c63a32be5d70a910ace3c94064738020ab950374e9.jpg)

![](images/718649a65a8958ff1a76b2158d879ddad38e8da23cfdbe63ffe9082a7b7c1e1a.jpg)

Hide Non-Optimal

![](images/75c0b6763810e0822b9ad187a5f27757f483db30ac79f7b505175eaeea50dff7.jpg)

HideLabels

![](images/fba287e8fc4b7f84e22408d2568baaf43b53633bae7f7b286b38e0dad1f4816a.jpg)

HighContrast

![](images/f7986cdba407f7f830c2cdbaeafa3552f657a549fd1f15c4e8b33f5914da4a29.jpg)

Parallelism Labels

![](images/501249e2f10c55be6e638a2412274a0b844db9b7a10c25d08f71d6a83f2bbe87.jpg)

□ FP8

![](images/1d7173de6a8e4e53f7662c986f37dd49ad33a087629ed8e606d7e70f3390948d.jpg)

Admittedly the GB300 NVL72 has a higher all-in cost per GPU, but this only reduces the bandwidth per TCO advantage to being 8x faster. The bandwidth advantage of the rack-scale architecture directly drives a much lower cost per token. Google TPU, AWS Trainium and Nvidia are the only AI chips to have rack scale system designs deployed today. Engineering samples and low volume production of AMD’s first rack scale MI455X UALoE72 system will be in H2 2026 while due to manufacturing delays, the mass production ramp and first production tokens will only be generated on an MI455X UALoE72 by Q2 2027.

诚然，GB300 NVL72 的单 GPU 综合成本更⾼，但这仅是将每单位总拥有成本（TCO）的带宽优势降⾄ 8 倍。机架级架构的带宽优势直接带来了更低的每 Token成本。Google TPU、AWS Trainium 和 NVIDIA 是⽬前仅有的已部署机架级系统设计的 AI芯⽚。AMD ⾸款机架级MI455X UALoE72 系统的⼯程样品和⼩批量⽣产将于2026 年下半年开始，⽽由于制造延迟，MI455X UALoE72 的⼤规模量产和⾸批⽣产级 Token的⽣成要到 2027 年第⼆季度才能实现。

Cost per Milion Output Tokens (Owning - Hyperscaler) vs. Interactivity

DeepSeek R1O528·FP4·8K/1K·Source:SemiAnalysis InferenceMAXTM·Updated:O2/14/2026

TCO$/GPU/hG0NL21G0N76220015B034M355820041M325X28H003M3

Source:SemiAnalysis Market August 2O25 Pricing Surveys&Al Cloud TCO Model

configsnotanapples-to-applescomparison.

![](images/da074bd72b2300b31970acf57118cd1d5de3fbbc07be77e317b9bffb5ac642c2.jpg)

![](images/6e3d240cfb2aeecfd507ab12ca8f31dbfd3a220af1d9da425f0413199d5ce5a8.jpg)

# Blackwell vs Blackwell UltraBlackwell 对阵 Blackwell Ultra

On paper, the newly released Blackwell Ultra has the same memory bandwidth as Blackwell, the same FP8 performance and only 1.5x higher FP4 performance, but when measuring we actually see up to 1.5x better FP8 performance on the Blackwell Ultra, though we only see 1.1x better performance on FP4. This may be due to Blackwell Ultra being a newly released GPU, meaning software is not fully optimized yet.

从参数上看，新发布的 Blackwell Ultra 拥有与 Blackwell 相同的显存带宽和 FP8 性能，FP4 性能也仅⾼出 1.5 倍；但在实际测试中，我们发现 Blackwell Ultra 的 FP8 性能提升了⾼达 1.5 倍，⽽ FP4 性能仅提升了 1.1 倍。这可能是因为 Blackwell Ultra 是新发布的 GPU，软件优化尚未完全到位。

![](images/d1b64810d38cd8b146f009d98eefd7aa069bc241e3244bfe38c68568a0034ba3.jpg)

![](images/339474efb556ddc87beff6ffc8793acd444a0bb59394a9f1eeb9bd892c5f60c8.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

On AMD SKUs, we see up to 10x better performance on the MI355X vs the MI300X. AMD has only gotten DeepSeek SGLang Disaggregated Inferencing to work on the MI355X so far AMD has not submitted MI300X or MI325X disaggregated inferencing results, potentially due to software issues on older SKUs that are still being solved.

在 AMD 的产品型号中，我们看到 MI355X 的性能⽐ MI300X 提升了⾼达 10 倍。⽬前 AMD 仅在 MI355X 上实现了 DeepSeek SGLang 解耦推理（DisaggregatedInferencing），尚未提交 MI300X 或 MI325X 的解耦推理结果，这可能是由于旧型号上仍待解决的软件问题所致。

# Token Throughput per GPU vs. Interactivity

DeepSeek R1O528·FP4,FP8·8K/1K·Source:SemiAnalysis InferenceMAXiM·Updated: O2/14/2026

![](images/e260b1a8f2fb5d9472309bf6cadbdd61d7877564d8c230fbb4efcc67d4ea2560.jpg)

Interactivity(tok/s/user)   
![](images/bd4674632e7b3cac22d0b716290a9749c8de1b49fe4a5509b5e97ee8bda33857.jpg)  
Scroll to zoom·Drag topan·Double-clickto reset·Clickapoint topin tooltip

MI355X(SGLang）

MI325X(SGLang)

MI30OX (SGLang)

Resetfilter

LogScale Hide Non-Optimal

Hide Labels High Contrast

Parallelism Labels

FP4FP8

→Collapse

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

![](images/85a247a1dfa36b0ae4fa750a796c86aa28082b4fa3a6a469aa0270ad419734cf.jpg)

![](images/e71ac2e44a56eb90b9c2d087b4c988da0faac6b92b64dab5ec45e66ee9fcd27b.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

Turning to cost, for DeepSeekR1 on FP8, at an interactivity of 24 tok/s/user, the MI355X delivers inferences a cost that is slightly less than 3x cheaper than for the MI325X. The throughput of each GPU is slightly less than 4 times that of MI325X.

在成本⽅⾯，对于 FP8 精度的 DeepSeek-R1，在每⽤⼾ 24 tok/s 的交互速度下，MI355X 的推理成本⽐ MI325X 便宜略不到 3 倍。每颗 GPU 的吞吐量则是 MI325X的略不到 4 倍。

![](images/24b323c592d2e6b7c6b3156ae4d7f7a3e9cbb86b96a2ca37f1d61291ddee5d94.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

# AMD Composability Issue on FP4, Distributed Inferencing and Wide Expert Parallelism

# AMD 在 FP4、分布式推理及广泛专家并行方面的组合性问题

While AMD performs somewhat decently on single node FP4 and performs competitively to B200 SGLang on FP8 distributed inferencing, the issue with the current AMD open source inferencing stack is that, while individual inference optimizations perform well, real customers deploy with multiple optimizations composed together. Top tier AI labs are all using FP4 with disaggregated inferencing with wide expert parallelism all enabled at the same time, and this is where the issue

虽然 AMD 在单节点 FP4 上的表现尚可，且在 FP8 分布式推理⽅⾯与 B200 SGLang相⽐具有竞争⼒，但⽬前 AMD开源推理栈的问题在于，虽然单个推理优化项表现良好，但真实客⼾在部署时需要多种优化组合使⽤。顶尖 AI实验室都在同时启⽤FP4、解耦推理（disaggregated inferencing）以及⼴泛的专家并⾏（expertparallelism），⽽这正是问题所在。

SemiAnalysis is free open source software and reader-supported. To receive new posts and support our work, consider becoming a free or paid subscriber.

SemiAnalysis 是免费开源软件，并由读者支持。如需接收新文章并支持我们的工作，请考虑成为免费或付费订阅者。

AMD software is still not meeting the mark, and the theoretical speed of light modelling at SemiAnalysis and at AMD show that for FP4, disaggregated inferencing with wide expert parallelism should perform better than inference on a single node of MI355X. Unfortunately, Software continues to be a massive bottleneck for AMD GPUs. AMD management needs to continue to sharpen resource allocation of their engineering talent, for instance, re-allocate their engineering resources away from pet single node projects that nobody uses like ATOM towards fixing the aforementioned issues with composability of inference optimizations between disaggregated inferencing, wide expert parallelism and FP4. The current subpar software is due to lack of focus and incorrect prioritization of where the industry already is at. All top tier labs are already using disaggregated inferencing and wide expert parallelism; AMD needs to stop focusing on single node and heavily invest focus into multi node

AMD 的软件表现依然未达预期。SemiAnalysis 和 AMD 的理论“光速”建模（speed oflight modelling）均显⽰，对于 FP4 精度，采⽤宽专家并⾏（wide expertparallelism）的解耦推理（disaggregated inferencing）性能应当优于在单节点MI355X 上进⾏的推理。遗憾的是，软件仍然是 AMD GPU的巨⼤瓶颈。AMD 管理层需要继续优化其⼯程⼈才的资源分配，例如，将⼯程资源从像 ATOM 这种⽆⼈问津的单节点⾃研项⽬中抽离出来，转⽽解决上述提到的在解耦推理、宽专家并⾏和FP4 之间推理优化可组合性的问题。⽬前⽋佳的软件表现归因于缺乏专注⼒，以及对⾏业现状的优先级判断错误。所有顶尖实验室都已在使⽤解耦推理和宽专家并⾏；AMD需要停⽌过度关注单节点，并⼤⼒投⼊开源⽅案的多节点推理研究。

AMD is more than six months behind on open source distributed inferencing and wide expert parallelism and FP4 composability as shown by Nvidia and SGLang team showing off their NVFP4 performance on DeepSeek six months ago.

AMD在开源分布式推理、⼴义专家并⾏以及 FP4 组合性⽅⾯落后了半年以上，正如英伟达和 SGLang 团队在六个⽉前展⽰其在 DeepSeek 上的 NVFP4 性能所表明的那样。

![](images/9d5bccd5333e4252056922cc0299d1805367b125e7bad16eecc3199ba7b61a76.jpg)  
Token Throughput per GPU vs. Interactivity   
DeepSeek R1O528·FP4·1K/1K·Source:SemiAnalysis InferenceMAXTM·Updated:O2/14/2026

![](images/b9130a9c5852423610c9d77bd2f08de1e706e072fda37e4781786bbb591a30a8.jpg)

# AMD ATOM Engine AMD ATOM 引擎

AMD has launched a new inference engine called ATOM. Atom can deliver slightly better single node performance, but it is completely lacking on a lot of features that makes it unusable for real workloads. One such example is that it does not support NVMe or CPU KVCache offloading, tool parsing, wide expert parallelism, or disaggregated serving. This has led to zero customers using it in production. Unlike Nvidia’s TRTLLM which generates billions of tokens per hour globally at companies like TogetherAI, etc and does support tool parsing and other features, there are no token factories currently using ATOM due to the lack of the aforementioned features.

AMD推出了名为 ATOM的新推理引擎。Atom虽然能提供略好⼀些的单节点性能，但由于完全缺失许多关键特性，导致其⽆法⽤于实际业务负载。例如，它不⽀持NVMe 或 CPU KVCache 卸载、⼯具解析（tool parsing）、宽专家并⾏（wide expertparallelism）或解耦式服务（disaggregated serving）。这导致⽬前没有任何客⼾在⽣产环境中使⽤它。与英伟达的 TRTLLM不同——后者在 TogetherAI等公司全球每⼩时⽣成数以⼗亿计的 Token，并⽀持⼯具解析等功能——⽬前没有任何 Token ⼯⼚使⽤ ATOM，正是因为其缺乏上述功能。

Furthermore, maintainers of open-source inference engines like vLLM are disappointed in AMD due to a lack of engineering and GPU resources provided by AMD. For example, Simon Mo, lead vLLM maintainer, states in this GitHub RFC that there is still no working MI355X that he can add to vLLM CI, hence the poor user experience. There are currently zero Mi355X tests on vLLM, while NVIDIA’s B200 has many tests on vLLM. Similarly, there are still not enough MI300X CI machines on vLLM. Upstream vLLM needs at least 20 more MI300 machines, 20 more MI325 machines and 20 more MI355X machines to reach the same level of usability as CUDA.

此外，由于 AMD提供的⼯程⽀持和 GPU资源匮乏，vLLM 等开源推理引擎的维护者对 AMD 感到失望。例如，vLLM ⾸席维护者 Simon Mo 在这份 GitHub RFC 中表⽰，⽬前仍没有可⽤的 MI355X 能够添加到 vLLM CI中，这导致了糟糕的⽤⼾体验。⽬前 vLLM 上针对 MI355X 的测试数量为零，⽽ NVIDIA 的 B200 在 vLLM 上已经进⾏了⼤量测试。同样，vLLM 上的 MI300X CI机器依然不⾜。上游 vLLM ⾄少还需要增加 20 台 MI300 机器、20 台 MI325 机器和 20 台 MI355X 机器，才能达到与CUDA 相同的易⽤性⽔平。

We at SemiAnalysis have been trying to get AMD to contribute more compute to vLLM and have had some success on that within the couple weeks. vLLM will start to get a couple of MI355X machines such that they can bring their CI test parity from $0 \%$ to non- $.0 \%$ . We will talk more about AMD’s previous lackluster contribution towards vLLM, SGLang, PyTorch CI machine situation & how Anush started to fix it in our upcoming State of AMD article. At SemiAnalysis, we will have internal dashboard to track the # of tests & quality of tests that AMD & NVIDIA runs on vLLM, SGLang, PyTorch, & JAX.

SemiAnalysis ⼀直在努⼒促使 AMD为 vLLM 贡献更多算⼒，并在过去⼏周内取得了⼀些进展。vLLM 将开始获得⼏台 MI355X 机器，以便将其持续集成（CI）测试覆盖率从 $0 \%$ 提升到⾮零⽔平。我们将在即将发布的《AMD现状》⽂章中，详细讨论AMD 此前在 vLLM、SGLang、PyTorch CI 机器配置⽅⾯的贡献乏⼒，以及 Anush是如何开始着⼿修复这⼀局⾯的。在 SemiAnalysis，我们将建⽴内部仪表板，以追踪AMD 和 NVIDIA 在 vLLM、SGLang、PyTorch 和 JAX 上运⾏的测试数量及质量。

Moreover, the vLLM maintainers say that they cannot support day 0 vLLM support for ROCm due to this issue of lack of machine resources. This huge disparity in time to market continues to lead to ROCm lagging behind and leaving a huge opening for Nvidia to continue to charge an insane $7 5 \%$ gross margin (4x markup on cost of goods).

此外，vLLM 的维护者表⽰，由于缺乏机器资源，他们⽆法为 ROCm提供⾸⽇⽀持。这种在上市时间上的巨⼤差距，导致 $\mathtt { R O C m }$ 持续滞后，并为 NVIDIA 留下了巨⼤的空间，使其能够继续收取⾼达 $7 5 \%$ 的惊⼈⽑利率（即在商品成本基础上加价 4 倍）。

![](images/9f78b1e8e7a7a753fbcb95c7eeb8e29a1ea5f1076b8cfe06a4e5204c1fb8f8b9.jpg)

# simon-mo 2 weeks ago

lappreciatetheefforttoacceleratevLMonAMD.However,Ibelieve therightapproachisintegratingthebestAlTERand MORI kernels directly into vLLM rather than addinga separate model implementation backend.

ThecorevaluepropositionofvLLMis that the SAMEmodelimplementation worksacrossallhardware SKUsand backends. This is why modelvendorstrustvLLMasthecanonicalplacetodistribute theirmodels.Thetransformersbackend exists specificallyasacatch-allfor models not yet supported natively-notas precedent forhardware-specific forks.

Iwouldnotbeagainstavllm-atom plugin maintainedout-of-tree.However,lamagainst putting thisin-treebecause

· It confuses users about which code path they should use   
· It defeats the purpose of the entire community converging on a consistent implementation   
·ATOM as an AMD-owned library makes it harder for customers to integrate and iterate

We've seen this pattern before with other hardware vendors,and it hasn't worked:

·NVIDIA broke up TRT-LLM's kernel into Flashlnfer libraries   
·TPU adopted a translation layer approach   
·Neuron had two versions and is now iterating on a standalone kernel language path

The path I'd support:

·Maintain ATOM as a speed-of-light reference implementation to set the performance bar   
·Take the best kernels and lessons learned,integrate them into native vLLM   
·Work with the communitytoimprove review velocity-we'rehappytoadd AMDcommitters whodemonstrate sustained upstream engagement through feature shepherding and code ownership

On Day-O hardware support: we want to incorporate AMD into the model release process,butthisiscurrently blocked by hardwareaccess(theMl355xsentlastyearstildoesn'twork,andwehaveoneM30ox).ATOMasaseparatebackendactualy slows this down rather than helping.

Ournear-termpriorityisfulyswitchingInferenceMaxtoupstreamvLLMfortheAMDcodepath.Welookforwardtoadoptand recommend native integration for such effort.

![](images/c272c08b687cab1ae5b11c9275a7dd2cf8b8ca034fcf7830cdcdb98067e3ea83.jpg)

Source: Github 来源：Github

Lastly, AMD has not had enough committers “who demonstrated sustained upstream engagement through feature shepherding and code ownership” and has a lack of reviewers that can review their own code. This is why the pace of development on ROCm vLLM has been much slower than for CUDA vLLM.

最后，AMD缺乏⾜够多“通过功能引导和代码所有权展现出持续上游参与度”的提交者，并且缺乏能够审查⾃⾝代码的审查⼈员。这就是为什么 ROCm vLLM的开发进度远慢于 CUDA vLLM 的原因。

There are many talented 10x engineers at AMD that work on ATOM and we would encourage AMD management to think about re-deploying these 10x engineers towards working on libraries and frameworks that people actually use, such as vLLM

and SGLang.

AMD 内部有许多才华横溢、以⼀当⼗的⼯程师在为 ATOM ⼯作，我们⿎励 AMD 管理层考虑将这些顶尖⼯程师重新部署到⼈们真正使⽤的库和框架上，例如 vLLM和SGLang。

As we mentioned earlier, AMD also needs to prioritize addressing composability issues with FP4, wideEP and disaggregated serving as opposed to overly focusing on optimizing FP4 for a single node.

正如我们之前提到的，AMD还需要优先解决 FP4、wideEP 和解耦服务（disaggregated serving）的可组合性问题，⽽不是过度专注于优化单节点的 FP4 性能。

![](images/00478fdb31f41f60902bcaaab67477139ae338c229b4820805c8b3fb1afe5587.jpg)  
Source: SemiAnalysis InferenceX   
来源：SemiAnalysis InferenceX

# Multi Token Prediction (MTP)

# 多 token 预测 (MTP)

Speculative decoding reduces the cost of autoregressive generation by using a small, inexpensive draft model to propose several tokens ahead. The large model then checks the proposed tokens in a single forward pass that resembles a prefill computation. For a given input sequence length, a single forward pass can take roughly the same time when the input has N more tokens. Speculative decoding uses this property to run inference on a smaller model to draft multiple tokens for the main model to verify with a single forward pass, producing at most N additional tokens in a similar time budget.

投机采样（Speculative decoding）通过使⽤⼀个⼩巧且低成本的草稿模型预先预测多个 Token，从⽽降低⾃回归⽣成的成本。随后，⼤模型在单次前向传播中对这些预测的 Token进⾏检查，这⼀过程类似于预填充（prefill）计算。对于给定的输⼊序列⻓度，当输⼊增加 N 个 Token时，单次前向传播所花费的时间⼤致相同。投机采样利⽤这⼀特性，先在较⼩的模型上运⾏推理以起草多个 Token，再由主模型通过单次前向传播进⾏验证，从⽽在相似的时间预算内最多产出 N 个额外的 Token。

![](images/bb088b9142ab22c8893166efcf1fcda6f9e4aae6bb24bf6f0a3b206a83b9e768.jpg)

Source: Brendan Bycroft 来源：Brendan Bycroft

This assumption regarding additional token production with the same time budget is strongest for dense models because batched verification can reuse the same weight stream across multiple positions. For Mixture-of-Experts models, different tokens may route to different experts, so verifying multiple draft tokens can activate more experts than single-token decoding and force additional expert weights to be fetched from memory. As shown in the Mixtral 8x7B Instruct model results in the EAGLE paper, this extra memory traffic erodes bandwidth savings and can make verification notably

comparable to a standard decoding step.

在相同时间预算内产出额外 token的这⼀假设，对于稠密模型（dense models）⽽⾔最为成⽴，因为批处理验证可以在多个位置上复⽤同⼀组权重流。⽽对于混合专家模型（Mixtral-of-Experts），不同的 token 可能会路由到不同的专家，因此验证多个草稿 token可能会⽐单 token解码激活更多的专家，并迫使系统从内存中读取额外的专家权重。正如 EAGLE 论⽂中关于 Mixtral 8x7B Instruct 模型的测试结果所⽰，这种额外的内存流量会削弱带宽节省带来的优势，并使验证步骤的开销变得与标准解码步骤相当。

Multi-token prediction pursues similar benefits without requiring a separate draft model. Auxiliary prediction heads are added to the model architecture, so a single model can propose several future tokens from the same underlying representation. This improves distribution alignment because the proposals come from the same model that ultimately scores them. Multi-token prediction also avoids the operational complexity of serving an additional model while still enabling multi-token generation strategies but requires the MTP heads to be pretrained alongside the main model.

多标记预测（Multi-token prediction）在⽆需独⽴草案模型的情况下追求类似的收益。通过在模型架构中添加辅助预测头，单个模型就能基于相同的底层表⽰预测未来的多个标记。由于提议（proposals）源⾃最终对其评分的同⼀个模型，这改善了分布⼀致性。多标记预测还避免了维护额外模型的运维复杂性，同时仍能实现多标记⽣成策略，但它要求在预训练主模型的同时对 MTP 头进⾏训练。

![](images/42623b00e5666eea92cff3d86715272f139eda0e2b0287b14ce55fa79a6ae7a4.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

Across all SKUs, enabling MTP results in performance gains. By making use of the typically unused logits to verify the extra tokens, minimal compute overhead is added, saving extra expensive weight loads during decode.

在所有 SKU中，启⽤ MTP 都能带来性能提升。通过利⽤通常闲置的 Logits 来验证额外的 Token，仅增加了极⼩的计算开销，从⽽节省了解码过程中昂贵的权重加载成本。

![](images/0b78097de4718bde212a5c02613d562e5c383ec1418546edc451144d3238b0aa.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

At large batch sizes, the inference regime is less memory-bandwidth bound compared to for low batch sizes. Since speculative decoding (including MTP) works by trading excess compute for fewer memory-bound decoding steps, this extra verification work from speculative tokens may not fit cleanly into slack, resulting in smaller improvements at high batch sizes.

在⼤批量（batch size）情况下，推理过程受内存带宽的限制程度低于⼩批量情况。由于投机采样（包括 MTP）的⼯作原理是通过消耗过剩的算⼒来换取更少的受内存限制的解码步骤，因此投机标记（speculative tokens）带来的额外验证⼯作可能⽆法完美地利⽤空闲算⼒，从⽽导致在⼤批量情况下性能提升幅度较⼩。

In terms of cost, MTP can drive huge cost savings, in the below table, we see that DeepSeek-R1-0528 run on FP4 using Dynamo TRT costs $\$ 0.251$ per million total tokens, but enabling MTP can push costs down dramatically to only $\$ 0.057$ per million

在成本⽅⾯，MTP 可以⼤幅节省开⽀。在下表中我们可以看到，使⽤ Dynamo TRT在 FP4 精度下运⾏ DeepSeek-R1-0528 的成本为每百万总 Token 0.251 美元，但启⽤MTP 后，成本可⼤幅降⾄每百万总 Token 仅 0.057 美元。

Source: SemiAnalysis InferenceX   
![](images/9c3ee30fd840a65c47ea6a2a58b48f66ec34e53cc0a9f81dada6d315ed2df7fe.jpg)  
来源：SemiAnalysis InferenceX

In all configs, when all else is held equal, using MTP with DeepSeek R1 increases interactivity with no significant impact on model accuracy. This is in line with the DeepSeek V3 tech report findings.

在所有配置中，在其他条件相同的情况下，在 DeepSeek R1 中使⽤ MTP（多标记预测）可以提⾼交互性，且对模型准确性没有显著影响。这与 DeepSeek V3 技术报告的结论⼀致。

DeepSeek-R1-O528·gsm8k·Source: SemiAnalysis InferenceMAXim · Updated: 02/14/2026

Evaluation Score by Hardware Configuration   
![](images/1614e44615caae5a2665f0fc6b3dcd12375e21a1b0760e2cab1270ed28df7fde.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

Regarding the validity of MTP performance numbers, one may argue that the distribution of a synthetic dataset may not resemble real data. However, comparing MTP acceptance behavior between MTBench and our 1k1k benchmark, we see a very similar distribution confirming that our InferenceX benchmark is a good proxy for real world production performance. That said, InferenceX is not perfect and we are always looking to improve. If you want to be part of the mission, apply to join our

关于多标记预测（MTP）性能数据的有效性，有⼈可能会认为合成数据集的分布可能与真实数据不符。然⽽，通过对⽐ MTBench 与我们 1k1k基准测试中的 MTP 采纳⾏为，我们发现两者的分布⾮常相似，这证实了我们的 InferenceX 基准测试能够很好地模拟真实世界的⽣产性能。尽管如此，InferenceX并⾮完美⽆缺，我们⼀直在寻求改进。如果你想参与这项使命，请点击此处申请加⼊我们的特别项⽬团队。

![](images/c7b5ac2e16b1b577f15356d821c2b296069e13d095ff0a218ac662cbf4ecd883.jpg)  
Source: SemiAnalysis InferenceX   
来源：SemiAnalysis InferenceX

# Accuracy Evaluations 准确性评估

Throughput optimizations can sometimes quietly trade off accuracy (e.g. via aggressively relaxed acceptance rates, decoding tweaks, numerically unstable kernels, or endpoint misconfiguration). Without evals, a misconfigured server (truncation, bad decoding, wrong endpoint params) can still produce great throughput numbers but deliver garbage answers. For example, this additional layer of checks has helped us

吞吐量优化有时会悄悄地牺牲准确性（例如通过过度放宽的接受率、解码技巧、数值不稳定的内核或端点配置错误）。如果没有评估，配置错误的服务器（截断、错误的解码、错误的端点参数）虽然仍能产⽣出⾊的吞吐量数据，但交付的却是垃圾答案。例如，这⼀层额外的检查已帮助我们发现了 GPT-OSS在某些 DP注意⼒实现⽅⾯的问题。

Each representative throughput config now has an associated numerical accuracy check. Currently we are only using GSM8k, but being a very easy benchmark, the evaluation scores may not change much from differences in numerical calculation, and a harder benchmark may have a larger delta with respect to numerical accuracy. Thus, we plan to expand towards harder ones in the future, such as GPQA, HLE, MATH-500, SWE-Bench verified.

每个代表性的吞吐量配置现在都关联了相应的数值准确性检查。⽬前我们仅使⽤GSM8k，但作为⼀个⾮常简单的基准测试，评估分数可能不会因数值计算的差异⽽产⽣太⼤变化，⽽更难的基准测试在数值准确性⽅⾯可能会有更⼤的增量。因此，我们计划未来扩展到更难的测试，例如 GPQA、HLE、MATH-500 和 SWE-Benchverified。

Another form of performance-accuracy tradeoff is quantization. Serving models at lower precision may result in worse model outputs. For DeepSeek R1, FP8 runs have very slightly higher evaluation scores than FP4. Note that GSM8k evals are saturated and often during QAT/PAT it is calibrated to common popular GSM8k, MATH-500, etc, leading to sometimes evals showing great results while real world end user evaluation being subpar. If we want to be part of the team to figure out how to properly evaluate inference engine accuracy, apply to join the mission here.

性能与准确度权衡的另⼀种形式是量化。以较低精度运⾏模型可能会导致模型输出变差。对于 DeepSeek R1，FP8 运⾏的评估分数略⾼于 FP4。需要注意的是，GSM8k评估已趋于饱和，且在 QAT/PAT 过程中，模型通常会针对常⻅的热⻔数据集（如GSM8k、MATH-500 等）进⾏校准，这导致有时评估结果显⽰⾮常出⾊，但现实世界中终端⽤⼾的评价却不尽如⼈意。如果你想加⼊我们的团队，共同研究如何正确评估推理引擎的准确度，请在此申请加⼊我们的任务。

![](images/806716a3d8cdfb2ca289850a6891f4babaeba8da619bdbf59df6dc5c9e6ab55b.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

# Anthropic Fast Mode Inferencing Explained

# Anthropic 快速模式推理详解

Anthropic recently released “fast mode” alongside Opus 4.6. The value proposition: the same model quality at roughly $2 . 5 \times$ the speed, for around $6 \mathrm { - } 1 2 \times$ the price. Both figures might seem surprising, and some users have speculated that this must require new hardware. It doesn’t. In fact, this is just the fundamental tradeoff at play. Any model can be served at a wide range of interactivity levels (tokens/sec per user), and the cost per million tokens (CPMT) shifts accordingly. Mercedes makes metro busses as

well as race cars, to follow long with our analogy.

Anthropic 最近随 Opus 4.6 ⼀同发布了“快速模式”。其价值主张是：以⼤约 6 到 12倍的价格，提供相同的模型质量和约 2.5 倍的速度。这两个数字可能都令⼈惊讶，⼀些⽤⼾推测这⼀定需要新的硬件。其实不然。事实上，这只是最基本的权衡在起作⽤。任何模型都可以在⼴泛的交互⽔平（每⽤⼾每秒⽣成的 Token数）下提供服务，⽽每百万 Token的成本（CPMT）也会随之变化。沿⽤我们的类⽐：梅赛德斯既制造公交⻋，也制造赛⻋。

Bean counters may think that fast mode is more expensive, but when looking at it through a total cost of ownership lens, fast mode is actually way cheaper for some situations. For example, a GB200 NVL72 rack can cost 3.3 million dollars, and as such, if claude code agentic loops (which runs on Trainium in production) that tool use call NVL72 racks, and these racks run inference 2.5x slower, you would need 2.5x more racks to deliver inference, meaning that not enabling fast mode would cost close to 5 million dollars in extra spend.

精打细算的⼈可能会认为“快速模式”更昂贵，但从总拥有成本（TCO）的⻆度来看，在某些情况下，快速模式实际上要便宜得多。例如，⼀个 GB200 NVL72 机架的成本可能⾼达 330 万美元；因此，如果 Claude Code 代理循环（其⽣产环境运⾏在Trainium上）在调⽤⼯具时使⽤ NVL72 机架，⽽这些机架的推理速度慢了 2.5 倍，你就需要多出 2.5 倍的机架来提供推理服务。这意味着不开启快速模式将导致接近 500万美元的额外⽀出。

# Model pricing

The following table shows pricing for all Claude models across different usage tiers:

Model

Base Input

Tokens

5m Cache

Writes

1h Cache

Writes

Cache Hits &

Refreshes

Output

Tokens

Claude Opus 4.6

$5/MTok

$6.25/MTok

$10 / MTok

$0.50/MTok

$25/MTok

# Pricing

Fast mode is priced at 6x standard Opus rates for prompts ≤20oK tokens,and 12x standard Opus rates for prompts > 20ok tokens.The following table shows pricing for Claude Opus 4.6 with fast mode:

Context window

Input

Output

≤ 200K input tokens

$30/ MTok

$150/MTok

> 200K input tokens

$60/ MTok

$225/MTok

Source: Anthropic

来源：Anthropic

Consider a DeepSeek R1 0528 FP4 coding workflow served on B200s with TRT-LLM. At an interactivity of 50 tok/sec/user, inference cost is approximately $\$ 0.56/\mathrm { M }$ output tokens. At an interactivity of 125 tok/sec/user, this rises to around $\$ 4/\mathbfcal { M }$ output tokens, a $2 . 5 \times$ speed increase for a ${ \sim } 7 \times$ price increase, closely mirroring what we see with Anthropic’s fast mode. Note that this assumes DeepSeek R1 is similar to Opus 4.6, which isn’t the case. Still, the general principle holds true.

考虑在 B200 上使⽤ TRT-LLM 运⾏ DeepSeek R1 0528 FP4 代码⼯作流。在 50tok/sec/user 的交互速度下，推理成本约为 $\$ 0.56/\mathrm { M }$ 输出 token。当交互速度提升⾄125 tok/sec/user 时，成本将升⾄约 $\$ 4/\mathbfcal { M }$ 输出 token，即以约 7 倍的价格增⻓换取 2.5倍的速度提升，这与我们在 Anthropic的快速模式（fast mode）中看到的情况⾮常相似。请注意，这⾥假设 DeepSeek R1 与 Opus 4.6 相似，事实并⾮如此。尽管如此，其基本原理依然成⽴。

![](images/f573ece7b964fac05ce8125b38e6eeb93e8eb519b9662d737b98663c42262df0.jpg)

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

DeepSeek R1 O528·FP4·1K / 8K·Source: SemiAnalysis InferenceMAXTm

![](images/00439bc13f966415f046c38aabeba945bd80be7a00f4732531da5ab75cec1459.jpg)

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

This follows directly from the fundamental latency-throughput tradeoff in LLM inference. At high batch sizes, GPUs achieve better utilization and greater total token throughput, meaning more users served concurrently and lower cost per token. At low batch sizes with greater parallelism per request, each user gets faster responses, but total token throughput drops. Since the hourly cost of the accelerators is fixed regardless of how they’re used, lower throughput means fewer tokens over which to amortize that cost, and thus a higher price per token.

这直接源于 LLM推理中延迟与吞吐量之间的基本权衡。在⾼ Batch Size下，GPU能够获得更⾼的利⽤率和更⼤的总 Token吞吐量，这意味着可以同时服务更多⽤⼾，且每个 Token的成本更低。在低 Batch Size 且单次请求并⾏度更⾼的情况下，每个⽤⼾都能获得更快的响应，但总 Token吞吐量会下降。由于加速器的每⼩时成本是固定的，⽆论如何使⽤，较低的吞吐量都意味着分摊该成本的 Token数量更少，从⽽导致每个 Token的价格更⾼。

In short, fast mode isn’t necessarily a hardware story, but merely the natural consequence of trading throughput for latency on the same GPUs.

简⽽⾔之，快速模式未必是硬件层⾯的变⾰，⽽仅仅是在相同 GPU 上以吞吐量换取延迟的必然结果。

# Cost per Millon Total Tokens (Owning - Hyperscaler) vs.Interactivity

DeepSeek R1O528·FP4·1K/8K·Source:SemiAnalysis InferenceMAXTm·Updated:O2/11/2026

TCO$/GPU/hr:GB200NVL72:2.21GB300ONVL72:2.652B200:195MI355X:148H2001.41MI325X:1.28MI300X:112

Source:SemiAnalysis Market August 2025 Pricing Surveys &AlCloud TCOModelZ

tie configs not an apples-to-apples comparison.

![](images/dcdfd6f8d1a78f9c8ccc5d80de5f3946943865c568d8d0709a08aaa01251ed73.jpg)

Furthermore, we observe that inference optimization techniques such as speculative decoding, as explained earlier, can directly lead to cheaper inference; no new chips are required.

此外，我们观察到，正如前⽂所述，投机采样（speculative decoding）等推理优化技术可以直接降低推理成本，⽽⽆需使⽤新的芯⽚。

Take the following example, DeepSeek R1 FP4 on an 8k/1k workload. At an interactivity level of 150 tok/sec/user, the baseline GB300 Dynamo TRT cost per million tokens is approximately $\$ 2.35$ , whereas enabling MTP decreases the price to approximately $\$ 0.11$ . This is a $\sim 2 1 \mathrm { x }$ price decrease at this interactivity level simply by employing an inference optimization technique.

以 DeepSeek R1 FP4 在 $8 \mathrm { k } / 1 \mathrm { k }$ ⼯作负载下的表现为例。在每秒每⽤⼾ 150 个 token 的交互⽔平下，基准 GB300 Dynamo TRT 每百万 token 的成本约为 2.35 美元，⽽启⽤MTP 后，价格降⾄约 0.11 美元。仅通过采⽤⼀种推理优化技术，在该交互⽔平下的价格就降低了约 21 倍。

DeepSeek R1 O528·FP4·8K / 1K·Source: SemiAnalysis InferenceMAXTm

![](images/775294960de0ef2945bc6d2bc3d9ef975cbf6d6f151ccec3c32571e47c1ecd37.jpg)  
Cost ($/M tok) at 150.0 tok/s/user

DeepSeek-R1-0528|8K/1K|CPMTOwning Hyperscaler|GB300TCO:$2.652|2026-02-09

GB300 Dynamo TRT:Pareto Cost Frontiers& MTP Savings  
![](images/a250a302569a132e62272062b27e7d1f7575f37c44e926c8efed355a580276ac.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

# Cost per Million Total Tokens (Owning - Hyperscaler) vs. Interactivity

DeepSeek R1O528·FP4·8K/1K·Source:SemiAnalysis InferenceMAXtM·Updated:O2/14/2026

TCO$/GPU/hrG0ON7:21G0ON762205B0034M35580041（M325X28H0013M3

Source:SemiAnalysis MarketAugust 2O25PricingSurveys&Al Cloud TCO Model

configsnotanapples-to-applescomparison.

![](images/56421507940e41ea048fdc9f72fe14fb60a55f5422a90ee1b42a14415c4bd800.jpg)  
Scrollto zoom·Drag topan·Double-click toreset·Click apoint topin tooltip

![](images/9d56ab8247aa5817cf7cb9859e4a1b823c859bbb72fd6d215bb4d1e6a9d7254b.jpg)

Fixing an interactivity level of 50 tok/sec/user, we further see how much MTP can effectively decrease CPMT across a variety of chips.

在固定每秒每⽤⼾ 50 个 token 的交互⽔平下，我们进⼀步观察到多 token 预测（MTP）如何在各种芯⽚上有效降低每百万 token成本（CPMT）。

DeepSeek R1 O528· FP8·8K / 1K ·Source: SemiAnalysis InferenceMAXTm

![](images/82dcffc8ae08bc8fea0b8fcc2a184f11d35b65ab7bacc13fa480371b5b4cec1a.jpg)  
Cost ($/M tok) at 50.0 tok/s/user

Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

Wide Expert Parallelism (WideEP) and Disaggregated Prefill

宽专家并⾏ (WideEP) 与解耦预填充

In this section, we will go deeper on expert parallelism and go on to explain what wide expert parallelism is. We will then explain the idea of Disaggregated Prefill, how it is different from WideEP, and how WideEP and Disaggregated Prefill are used in unison

to achieve SOTA performance.

在本节中，我们将深⼊探讨专家并⾏（Expert Parallelism），并进⼀步解释什么是宽专家并⾏（Wide Expert Parallelism）。随后，我们将阐述解耦预填充（Disaggregated Prefill）的概念，分析其与 WideEP 的区别，以及如何将 WideEP与解耦预填充结合使⽤以实现最先进（SOTA）的性能。

# WideEP

By now, most frontier AI labs employ Mixture of Experts (MoE) model architectures as opposed to dense. In MoE architectures, only a subset of “experts” are activated for each token. For instance, DeepSeek R1 has 671B total parameters, but only 37B active parameters. Specifically, DeepSeek R1 has 256 routed experts (and 1 shared expert) with each token being routed to 8 distinct experts. This architecture lends itself naturally to expert parallelism (EP), which evenly distributes expert weights across some number of GPUs.

到⽬前为⽌，⼤多数前沿 AI 实验室都采⽤了混合专家（MoE）模型架构，⽽⾮稠密架构。在 MoE 架构中，每个 token 仅激活⼀部分“专家”。例如，DeepSeek R1 拥有671B 的总参数量，但激活参数量仅为 37B。具体⽽⾔，DeepSeek R1 拥有 256 个路由专家（以及 1 个共享专家），每个 token 会被路由到 8 个不同的专家。这种架构天然适⽤于专家并⾏（EP），即在若⼲个 GPU之间均匀分布专家权重。

Consider serving DeepSeek R1 on a single 8-GPU server. At 671B parameters, some form of parallelism is required to fit the model across available HBM. The naive approach is tensor parallelism (TP), which shards every weight matrix across all GPUs. This works well for dense models but ignores the sparse activation pattern of MoE. With $\mathrm { T P } { = } 8$ , each expert’s weights are sharded across all 8 GPUs, meaning every expert activation requires an all-reduce across all GPUs & the reduction dims of the GEMM is smaller leading to lower arithmetic intensity, even though only 8 of 256 experts activate per token. TP treats each expert like a dense layer, paying full cross-GPU

communication cost while the model’s sparsity goes unexploited.

考虑在单台 8-GPU 服务器上部署 DeepSeek R1。由于该模型拥有 671B 参数，必须采⽤某种并⾏⽅式才能将其装⼊可⽤的 HBM 中。最朴素的⽅法是张量并⾏（TP），即将每个权重矩阵切分到所有 GPU上。这种⽅法对稠密模型效果良好，但忽略了混合专家模型（MoE）的稀疏激活特性。在 $\mathrm { T P } { = } 8$ 的情况下，每个专家的权重都被切分到全部 8 颗 GPU上，这意味着每次专家激活都需要在所有 GPU之间进⾏ all-reduce 通信，且 GEMM 的归约维度变⼩导致计算强度降低，尽管每个 token仅激活 256 个专家中的 8 个。TP将每个专家视为稠密层，在未能利⽤模型稀疏性的情况下，付出了⾼昂的跨 GPU 通信成本。

Expert parallelism takes a more well-suited approach, assigning whole experts to individual GPUs. With $\operatorname { E P } { = } 8$ , we divide the 256 experts per layer across 8 GPUs for a total of 32 experts/layer/GPU. Each GPU holds approximately 1/8th of the expert weights plus a full replica of the non-expert weights (attention projections, embeddings, normalization, and the shared expert). Since roughly $90 \text{‰}$ of DeepSeek R1’s parameters are routed expert weights, EP captures most of the memory savings, and replicating the remaining less than 30B non-expert parameters across all 8 GPUs is affordable.

专家并⾏（Expert Parallelism, EP）采⽤了更合适的⽅法，将完整的专家分配给单个GPU。在 $\operatorname { E P } { = } 8$ 的情况下，我们将每层 256 个专家分配到 8 个 GPU上，即每个 GPU负责 32 个专家/层。每个 GPU持有约 1/8 的专家权重，以及⾮专家权重（注意⼒投影、嵌⼊、归⼀化和共享专家）的完整副本。由于 DeepSeek R1 约 $90 \%$ 以上的参数是路由专家权重，EP实现了⼤部分内存节省，⽽在所有 8 个 GPU 上复制剩余不⾜ 30B的⾮专家参数是完全可以承受的。

The forward pass proceeds in two phases per layer. During attention, each GPU acts as an independent data-parallel rank, processing its own subset of requests using its replicated non-expert weights, no inter-GPU communication is needed. During the MoE phase, a lightweight router determines which experts each token requires, and tokens are dispatched to the appropriate GPUs via all-to-all communication. Each GPU executes its local experts on only the tokens routed to it, and results are returned

前向传播在每⼀层分为两个阶段进⾏。在注意⼒机制阶段，每块 GPU 作为⼀个独⽴的数据并⾏节点运⾏，利⽤其复制的⾮专家权重处理各⾃的请求⼦集，⽆需 GPU间通信。在混合专家（MoE）阶段，轻量级路由会确定每个 token 所需的专家，并通过全对全（all-to-all）通信将 token分发到相应的 GPU。每块 GPU仅针对路由⾄其⾃⾝的 token执⾏本地专家计算，随后通过第⼆次全对全通信返回结果。

![](images/e8eaca04a1840ab8b9acf955e93157a36ee5bc6ba157acf5489d73235cf24e90.jpg)

![](images/7a98a424c5ac197561c21fa29d58e3942a856c5ab270e8127321159fc4e40acb.jpg)  
An EP8 DP8 deployment of DeepSeek R1. All 256 experts per layer are divided evenly among the 8 GPUs, whereas attention along with other non-expert weights (shared expert, gating network, RMSNorm, LM head, etc.) are replicated across all 8 DP ranks. Source: SemiAnalysis   
DeepSeekR1的EP8DP8部署⽅案。每层的所有256个专家被均匀分配到8个GPU中，⽽注意⼒机制以及其他⾮专家权重（共享专家、⻔控⽹络、RMSNorm、LMhead等）则在所有8个DP秩（ranks）中进⾏复制。来源：SemiAnalysis

The obvious way to scale is replication: deploy N independent EP8 instances across N nodes. Each instance serves requests independently with no cross-node communication. This scales throughput linearly, but each GPU still holds 32 experts per layer, and each token activates at most 8 of those 32 local experts. $7 5 \%$ of expert weights sit cold in HBM.

最显⽽易⻅的扩展⽅式是副本化：在 N 个节点上部署 N 个独⽴的 EP8 实例。每个实例独⽴处理请求，⽆需跨节点通信。这种⽅式可以线性扩展吞吐量，但每颗 GPU仍需承载每层中的 32 个专家模型，且每个 Token最多只能激活这 32 个本地专家中的 8个。这意味着 $7 5 \%$ 的专家权重在 HBM 中处于闲置状态。

Wide expert parallelism (WideEP) takes a different approach by scaling EP across nodes rather than replicating independent instances. On a 64-GPU cluster (8 nodes), DP64/EP64 places only $2 5 6 / 6 4 = 4$ experts per layer per GPU, each still holding a full replica of the non-expert weights. During the MoE phase, tokens from all 64 DP ranks are dispatched via all-to-all to the GPUs hosting their routed experts.

宽专家并⾏（WideEP）采取了不同的⽅法，它在节点间扩展专家并⾏（EP），⽽不是复制独⽴的实例。在⼀个包含 64 个 GPU（8 个节点）的集群上，DP64/EP64 在每个GPU的每⼀层仅放置 $2 5 6 / 6 4 = 4$ 个专家，⽽每个 GPU仍保留⾮专家权重的完整副本。在 MoE 阶段，来⾃所有 64 个数据并⾏（DP）秩（ranks）的令牌通过 all-to-all通信调度到托管其路由专家的 GPU上。

This yields three compounding benefits over the single-node EP8 baseline. First, reducing expert footprint from 32 to 4 experts/GPU frees substantial HBM for KV cache, directly increasing per-GPU batch size capacity. Second, 64 DP ranks funneling tokens through fewer experts per GPU increases tokens-per-expert, raising arithmetic intensity (more FLOPs per byte of weights loaded) and improving compute utilization. The same expert weights service 8x more tokens per step. Third, aggregate HBM bandwidth scales linearly with GPU count; 64 GPUs loading expert weights simultaneously provide 8x the memory bandwidth of a single node, reducing memory bottleneck.

与单节点 EP8 基准相⽐，这带来了三重复合优势。⾸先，将每 GPU 的专家占⽤从 32个减少到 4 个，释放了⼤量 HBM 空间⽤于 KV缓存，直接提升了单 GPU的批处理容量。其次，64 个数据并⾏（DP）秩将令牌汇聚到每 GPU更少的专家中，增加了每个专家的令牌处理量，从⽽提⾼了计算强度（每加载⼀字节权重执⾏更多浮点运算）并提升了计算利⽤率。同⼀专家权重在每步中可服务 8 倍数量的令牌。第三，总 HBM带宽随 GPU数量线性扩展；64颗 GPU同时加载专家权重，提供了单节点 8 倍的内存带宽，有效缓解了内存瓶颈。

![](images/583fabda53216b537eeecb259d849b7d2963a7e95fc916229890c7c1069a9ed9.jpg)

![](images/24c73c65a8d230e303690ded15004da69a744b4149725238e0ce8d64d65e0b5c.jpg)

![](images/92987d18208179cc921efcf15aeb87d532e02dd72aa702eb6e18b49e14e10439.jpg)

![](images/96d876f73ae06b26e73cd6cdb50eef100e1a7756c1469dc27c5f5caf36d3acf7.jpg)

![](images/2ed02f65a0e03a0122b6a789033e58fc12398a920d57c4ece041a0bc946ab297.jpg)

![](images/3ad38dc2a200297bf149be2021d6ba851d3ff02486dc48993e256110ae3d9920.jpg)

![](images/32da8b46f1349403430450f66a882b9cfb373394724ab1989c7faf0f6535e188.jpg)

![](images/fd3257ee48f1db134c0fb64885873f40072905df39ae44b36f5e973aa6ae270e.jpg)

![](images/1e7ddf11ea7d8949d9c00d28eb356cddf0fcd6596313753f1dcbeccce47590ce.jpg)

![](images/57d73673a980aa00ce12dfe0c787e78ca255d5202041eea98e309652ecf078e8.jpg)

![](images/5e0cb66156e07d2d29a3bb4dfd1313bbeb8e8c8f101649af35eeafd0ce2af777.jpg)

![](images/83c9af30dd6717c9f605a8cd0e719cc7a6938225a2e1dff9be2d6f9ea9c3672d.jpg)

![](images/3e028c0885a6961a9432f4dd99f69c8274beb3c9ae0fa8ba4e9d415b17a4eee1.jpg)

![](images/9ecaab2b3283c801e7afd1bd64b37e776a4f28fde82532a74c8683cee00a71c8.jpg)

A WideEP EP64 DP64 deployment of DeepSeek R1. All 256 experts per layer are divided evenly among the 64 GPUs (8 nodes), and attention and other non-expert weights (shared expert, gating network, RMSNorm, LM head, etc.) are replicated across all 64 DP ranks.

Source: SemiAnalysis

DeepSeek R1 的 WideEP EP64 DP64 部署⽅案。每层全部 256 个专家被均匀分配到64个GPU（8个节点）中，⽽注意⼒机制和其他⾮专家权重（共享专家、⻔控⽹络、RMSNorm、LMhead等）则在所有64个DP秩（ranks）中进⾏复制。来

源：SemiAnalysis

The above configurations use only $_ \mathrm { D P + E P }$ (also known as DEP), where each GPU holds a full replica of all non-expert weights. As GPU count grows, this replication becomes increasingly wasteful. On a 64-GPU DP64/EP64 deployment, every GPU stores an identical copy of the ${ \sim } 4 0 \mathrm { B }$ non-expert parameters.

上述配置仅使⽤了 $\mathrm { D P + E P }$ （也称为 DEP），其中每个 GPU都持有所有⾮专家权重的完整副本。随着 GPU数量的增加，这种副本复制变得越来越浪费。在 64-GPU的DP64/EP64 部署中，每个 GPU 都会存储⼀份完全相同的约 40B ⾮专家参数副本。

Adding tensor parallelism within groups of GPUs addresses this. In an EP64/DP8/TP8 configuration, the 64 GPUs are organized into 8 DP groups of 8 GPUs each. Within each TP group, the attention projections, shared expert, normalization, and LM head are sharded 8 ways, so each GPU holds only 1/8th of the non-expert weights. Across

the full cluster, the 256 experts are still distributed one-per-4-GPUs as before.

在 GPU 组内加⼊张量并⾏（Tensor Parallelism）解决了这⼀问题。在EP64/DP8/TP8 配置中，64 块 GPU 被组织成 8 个数据并⾏（DP）组，每组包含 8 块GPU。在每个张量并⾏（TP）组内，注意⼒投影、共享专家、归⼀化和语⾔模型头（LM head）均被切分为 8 份，因此每块 GPU仅持有 1/8 的⾮专家权重。在整个集群中，256 个专家仍像之前⼀样，每 4 块 GPU 分布⼀个。

Pure DEP has a single communication pattern: all-to-all for expert routing. Adding TP introduces a second all-reduce within each TP group for the attention and non-expert computations. The key design principle is to place TP groups within a single node, where NVLink or MNNVL provides high-bandwidth interconnect, and run EP/DP across nodes, where the all-to-all communication pattern can tolerate higher latency.

纯 DEP仅包含单⼀的通信模式：⽤于专家路由的 all-to-all。引⼊ TP 则会在每个 TP组内为注意⼒机制和⾮专家计算引⼊第⼆次 all-reduce。核⼼设计原则是将 TP 组置于单个节点内，利⽤ NVLink或 MNNVL提供的⾼带宽互连；⽽在跨节点间运⾏EP/DP，因为 all-to-all 通信模式可以容忍更⾼的延迟。

As always, the tradeoff is that of throughput versus latency. TP=8 within a group means those 8 GPUs now share a batch and must synchronize every decode step, reducing effective DP degree from 64 to 8. Per-GPU batching independence on the attention side is lost. But each DP group now processes attention 8x faster per step, since the matmul is split 8 ways across the TP group. Per-token latency drops while peak concurrency also drops, sliding the configuration along the latency-throughput Pareto frontier relative to pure DEP.

⼀如既往，这本质上是吞吐量与延迟之间的权衡。组内 $\mathrm { T P } { = } 8$ 意味着这 8 颗 GPU 现在共享⼀个批次（batch），并且必须在每个解码步骤进⾏同步，从⽽将有效的 DP 程度从 64 降低到 8。在注意⼒机制端，单 GPU的批次独⽴性丧失了。但由于矩阵乘法（matmul）被拆分到 TP 组的8 颗 GPU上，每个 DP 组现在每步处理注意⼒的速度提⾼了 8 倍。单 Token 延迟降低，同时峰值并发量也随之下降，使配置相对于纯DEP模式在延迟-吞吐量帕累托前沿（Pareto frontier）上发⽣了位移。

# Disaggregated Prefill 解耦预填充

Disaggregated prefill, sometimes referred to as prefill-decode (PD) disaggregation, is the process of performing prefill and decode phases of LLM inference on separate nodes. Prefill occurs when a request is first processed, and a forward pass is computed on all tokens at once, thereby “prefilling” the KV cache for this request. This is a compute-intensive operation as all tokens feed through the forward pass in parallel. Tokens are then generated or “decoded” one at a time, loading the KV cache from HBM at each decode step. This is a memory-intensive process as the growing KV cache is constantly being loaded.

解耦预填充（有时被称为预填充-解码（PD）解耦）是指在不同的节点上分别执⾏LLM推理的预填充阶段和解码阶段的过程。预填充发⽣在请求⾸次被处理时，系统会对所有 token 同时计算⼀次前向传递，从⽽为该请求“预填充” KV 缓存。由于所有token都在并⾏进⾏前向传递，这是⼀个计算密集型操作。随后，token 会被逐⼀⽣成或“解码”，并在每个解码步骤中从 HBM 加载 KV缓存。由于不断增⻓的 KV 缓存需要被持续加载，这是⼀个内存密集型过程。

In traditional single-node inference, engines interleave prefill and decode on the same GPUs. Incoming prefill requests stall in-flight decode batches, increasing both timeto-first-token and inter-token latency. Chunked prefill mitigates this by breaking long prefills into smaller pieces, but the fundamental resource contention remains. Disaggregated prefill eliminates this entirely!

在传统的单节点推理中，引擎在相同的 GPU上交替执⾏预填充（prefill）和解码（decode）。新进⼊的预填充请求会阻塞正在进⾏的解码批处理，从⽽同时增加了⾸字延迟（TTFT）和逐字延迟（ITL）。分块预填充（Chunked prefill）通过将⻓预填充任务拆分为更⼩的部分来缓解这⼀问题，但根本的资源争⽤依然存在。⽽解耦预填充（Disaggregated prefill）则彻底消除了这⼀问题！

![](images/f2cbce464aeb5140ae234fda755919c4ac74ae48267aa8e4d1e11cc573401e00.jpg)  
Figure 6: DistServe Runtime System Architecture

Source: DistServe 来源：DistServe

Disaggregation also enables independent scaling and optimization of each phase. With separate nodes, each phase can be tuned independently: different parallelism strategies, different batch sizes, and different memory allocation ratios. The ratio of prefill to decode nodes can also be matched to the workload’s input-output length ratio. For instance, prefill-dominated workloads (long input, short output e.g., summarization, RAG, agentic coding with large context windows) allocate more prefill instances. Decode-dominated workloads (short input, long output e.g., chain-ofthought reasoning, long-form generation) allocate more decode instances. Workloads with high cache hit rates also tend toward more decode, since reused KV cache entries from shared system prompts or multi-turn conversation history skip prefill entirely.

解耦还实现了各阶段的独⽴扩展与优化。通过采⽤独⽴的节点，每个阶段都可以进⾏针对性调优：采⽤不同的并⾏策略、不同的批处理⼤⼩以及不同的内存分配⽐例。预填充（prefill）节点与解码（decode）节点的⽐例也可以根据⼯作负载的输⼊输出⻓度⽐进⾏匹配。例如，预填充主导型⼯作负载（⻓输⼊、短输出，如摘要提取、RAG、具有⼤上下⽂窗⼝的智能体编程）会分配更多的预填充实例。解码主导型⼯作负载（短输⼊、⻓输出，如思维链推理、⻓⽂本⽣成）则分配更多的解码实例。具有⾼缓存命中率的⼯作负载也倾向于分配更多解码资源，因为来⾃共享系统提⽰词或多轮对话历史的复⽤ KV 缓存条⽬可以完全跳过预填充阶段。

The key cost of disaggregation is KV cache transfer. After prefill completes, the full KV cache for that request must be transmitted from the prefill node to the decode node before the first decode token can be generated. For a model like DeepSeek R1 with 61 layers and FP8 KV cache, an 8192-token prefill produces roughly 500MB of KV data that must cross the network, adding directly to TTFT. This transfer is performed over RDMA (typically RoCE or InfiniBand) using zero-copy GPU-to-GPU data movement without CPU involvement. Libraries like NIXL (NVIDIA Inference Transfer Library) abstract the data movement layer behind a unified asynchronous API with pluggable backends for UCX, GPUDirect Storage, and other transports. This decouples the inference engine from any specific transfer protocol and enables disaggregation across heterogeneous hardware where prefill and decode instances may span different device types or interconnects.

解耦的核⼼成本在于 KV 缓存传输。在 Prefill（预填充）完成后，该请求的完整 KV缓存必须从 Prefill 节点传输到Decode（解码）节点，然后才能⽣成第⼀个 DecodeToken。对于像 DeepSeek R1 这样具有 61 层并采⽤ FP8 KV 缓存的模型，8192 个Token的 Prefill 会产⽣⼤约 500MB的 KV数据，这些数据必须跨⽹络传输，直接增加了 TTFT（⾸字延迟）。这种传输通过 RDMA（通常是 RoCE 或 InfiniBand）执⾏，利⽤零拷⻉ GPU 到 GPU 的数据移动，⽆需 CPU 参与。NIXL（NVIDIA 推理传输库）等库将数据移动层抽象在统⼀的异步 API之下，并为 UCX、GPUDirectStorage 和其他传输协议提供可插拔后端。这使推理引擎与特定的传输协议解耦，并实现了跨异构硬件的解耦，其中 Prefill 和 Decode实例可以跨越不同的设备类型或互连⽅式。

![](images/a38fa153f3554158bd0457839bd5755b70f9e0a698917e1f33bec8566ae4363c.jpg)

Conversation

-0- Commits

![](images/57d62ea43defbdd0c1b4b7f4dc3aff5099f5947035a4b4a5df3d1fdc14162650.jpg)

Checks 15

![](images/5f39bef0dba1df97274ddd9ac5d96df7ec1a305eab62d83cdd154bd8900a7167.jpg)

Files changed 10

![](images/2e9eface49310413ddeabca54bef4759d183a4fd1e29d18680500f571bc53a23.jpg)

akkart-aws commented 2 weeks ago · edited ~

# What?

This PRaddsAWs NeuronacceleratorsupporttoNIXL,enabling the libraryto work with both NVIDIA GPUsand AWS Neuron devices (INF2,TRN1,TRN2,TN3).

# Why?

NIXL previouslyonly supported NVIDIA GPUs.AWS Neuronacceleratorsare specialized MLaccelerators that require diferentdevicedetectionand memoryregistration mechanisms.ThisPR extends NIXLto support bothaccelerator types.

# How?

# Neuron Device Detection:

·Addedruntime loadingoflibnrt.so to query Neuron device PCladdresses vianrt_get_atached_efa_bdf()   
·Implemented system accelerator type detection (CUDA/NEURON/SYSTEM)at initialization   
·Extended topology discovery to detectboth NVIDIA (vendor Ox10de)andAWs Neuron (vendor Ox1dof) devices   
·Added NeurondeviceIDdetection forINF2(0x7264),TRN1 (Ox7164),RN2(Ox7364),andTRN3 (0x7564,0x7565) families

# Memory Registration:

· Implemented FI_HMEM_NEURON interface support in libfabric memory registration   
·Added conditional CUDA context management (only for CUDA systems)   
·Unified PCl-to-EFA device mapping to support both GPU and Neuron device queries

# Build System:

·Added dl (dynamic linking) dependency for runtime libnrt.so loading

![](images/dac21e3306c0c3d1354873ac10dbc913ac3b3bbfd19973ff66cd7223b138d551.jpg)

Source: Github 来源：Github

# Optimizing Inference with Wide EP + Disaggregated Serving

# 通过宽专家并行（Wide EP）+ 解耦服务优化推理

Wide EP and disaggregated prefill are separate techniques that are often used together to achieve Pareto optimal performance. In this section, we walk through real results

from InferenceX to build intuition for which combinations of parallelism strategy, wide EP, and disaggregated prefill are appropriate at different interactivity levels.

宽专家并⾏（Wide EP）和解耦预填充（disaggregated prefill）是两种不同的技术，通常结合使⽤以实现帕累托最优性能。在本节中，我们将通过 InferenceX 的实际结果进⾏深⼊分析，帮助⼤家直观理解在不同的交互⽔平下，哪些并⾏策略、宽专家并⾏以及解耦预填充的组合最为合适。

It helps to first understand what parallelism strategies fall on what parts of the Pareto frontier for single-node configurations. Take the example of DeepSeek R1 FP4 8k/1k on a single 8-GPU B200 node with TRT-LLM. The optimal strategy shifts as you move along the frontier, driven primarily by batch size and its effect on expert activation density.

⾸先，了解在单节点配置下，哪些并⾏策略处于帕累托前沿（Pareto frontier）的哪些位置会很有帮助。以在配备 8 块 B200 GPU的单节点上，使⽤ TRT-LLM 运⾏DeepSeek R1 FP4 8k/1k 为例。随着你在前沿曲线上移动，最优策略会发⽣转变，这主要受批处理⼤⼩（batch size）及其对专家激活密度影响的驱动。

At the highest interactivity levels (batch 1-16), pure TP outperforms any configuration involving EP. At low batch sizes, only a small fraction of experts activate per step. With EP, these activations are distributed unevenly across GPUs: at batch 4, only 32 of 256 experts fire, and any given GPU has roughly a low double digit percent chance of receiving zero routed tokens in a given layer. TP avoids this by sharding every expert across all GPUs, so all 8 GPUs participate equally in every expert computation regardless of which experts the router selects. We collected expert activation ratio versus batch size data while profiling DeepSeek R1, which confirms that at batch sizes 16 and below, expert activation per layer is very low.

在最⾼交互级别（批⼤⼩ 1-16）下，纯张量并⾏（TP）的性能优于任何涉及专家并⾏（EP）的配置。在低批⼤⼩下，每步仅有极⼩⽐例的专家被激活。使⽤ EP 时，这些激活在 GPU之间的分布是不均匀的：在批⼤⼩为 4 时，256 个专家中仅有 32 个被触发，且任何给定 GPU在给定层中接收到零路由令牌的概率⼤约为低两位数百分⽐。TP通过将每个专家分⽚到所有 GPU上来避免这种情况，因此⽆论路由器选择哪些专家，所有 8 个 GPU都会平等地参与每个专家的计算。我们在对 DeepSeek R1 进⾏性能分析时收集了专家激活率与批⼤⼩的数据，这证实了在批⼤⼩为 16 及以下时，每层的专家激活率⾮常低。

![](images/0b7858b60d9c5914ad7230c14e20e75e6ed4db5c668c96f25d7b8ba0935498a8.jpg)  
Source: SemiAnalysis 来源：SemiAnalysis

As we move to slightly lower interactivities, batch sizes remain small enough that expert weights are still sharded via TP rather than EP. The crossover occurs around batch 32, where approximately $50 \%$ of experts activate per layer. At this density, EP’s load imbalance becomes tolerable and its token-routing overhead is cheaper than the per-expert all-reduce required by TP. Configurations in this range use TEP: tensor parallelism for attention (all GPUs collaborate on each attention computation), expert parallelism for MoE layers (experts assigned to specific GPUs with all-to-all routing). In the highest throughput, lowest interactivity region of the frontier, batch sizes are large $( 1 2 8 + )$ and configurations shift to full DEP: attention weights are fully replicated across all GPUs as independent data-parallel ranks, experts are distributed via EP, and batch capacity is maximized at the cost of per-token latency. $( 1 2 8 + )$ and attention

weights are fully replicated across all DP ranks, maximizing throughput.

随着交互性略微降低，批处理⼤⼩（batch size）仍然⾜够⼩，使得专家权重依然通过张量并⾏（TP）⽽⾮专家并⾏（EP）进⾏分⽚。转折点出现在批处理⼤⼩为 32 左右，此时每层⼤约有 $50 \%$ 的专家被激活。在这种密度下，EP 的负载不均衡变得可以接受，且其令牌路由（token-routing）开销⽐ TP 所需的逐专家全归约（all-reduce）更低。该范围内的配置采⽤ TEP：注意⼒机制使⽤张量并⾏（所有 GPU协作完成每次注意⼒计算），混合专家（MoE）层使⽤专家并⾏（专家被分配到特定GPU，通过全对全路由通信）。在性能前沿的⾼吞吐量、低交互性区域，批处理⼤⼩很⼤（ $( 1 2 8 + )$ ），配置转向完全的 DEP：注意⼒权重在所有 GPU 上作为独⽴的数据并⾏（DP）层级进⾏完全复制，专家通过 EP分布，以单令牌延迟为代价换取批处理容量的最⼤化。（ $( 1 2 8 + )$ ）且注意⼒权重在所有 DP 层级中完全复制，从⽽实现吞吐量最⼤化。

![](images/1361c571846d0a53c2c5ff4382694cb34a1858e77afb6ea45f6cb8baf15a176d.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

We observe the same general pattern when extending to wide EP with disaggregated prefill. Prefill and decode run with separate parallelism strategies and node counts, both tuned to the workload and target interactivity level. Take an 8k/1k workload (prefill heavy) at the high-throughput, low-interactivity end of the frontier. Prefill is

the bottleneck as each request requires a forward pass of 8192 input tokens, which is computationally expensive. Recipes in this region allocate more prefill nodes than decode (4P1D, 7P2D, 4P3D) to sustain high prefill throughput. These prefill nodes run DEP configurations, replicating attention weights across independent data-parallel ranks so that multiple long-context prefills can be processed simultaneously. Decode nodes are fewer but run wide DEP with large batch sizes by the same principle as with single node.

当扩展到带有解耦预填充（disaggregated prefill）的宽专家并⾏（EP）时，我们观察到了相同的通⽤模式。预填充和解码阶段采⽤独⽴的并⾏策略和节点数量运⾏，两者均根据⼯作负载和⽬标交互⽔平进⾏调整。以处于⾼吞吐量、低交互端的前沿 8k/1k⼯作负载（预填充密集型）为例。由于每个请求都需要对 8192 个输⼊ token 进⾏前向传递，计算成本极⾼，因此预填充成为了瓶颈。该领域的⽅案会分配⽐解码更多的预填充节点（如 4P1D、7P2D、4P3D），以维持⾼预填充吞吐量。这些预填充节点运⾏DEP配置，在独⽴的数并⾏秩（ranks）之间复制注意⼒权重，从⽽能够同时处理多个⻓上下⽂预填充。解码节点数量较少，但基于与单节点相同的原理，以⼤批次运⾏宽 DEP。

On the low interactivity end of the frontier, there are fewer concurrent requests in flight, so a single prefill instance can keep pace with incoming demand. Yet each request still requires 1024 decode steps, and at high interactivity those steps must be fast. Recipes in this region shift to more decode nodes than prefill (1P3D, 1P4D), with each decode instance running TEP at low batch size. Tensor parallelism on attention minimizes per-step latency by sharding the computation across all GPUs in the instance, while expert parallelism handles MoE routing at the moderate batch sizes where EP load balance is sufficient. Multiple small-batch decode instances, rather than fewer large-batch ones, keep per-token latency low while still providing enough

在尖端模型低交互性的场景下，由于并发请求较少，单个预填充（prefill）实例即可跟上输⼊需求。然⽽，每个请求仍需 1024 个解码（decode）步骤，且在⾼交互性要求下，这些步骤必须极速完成。该领域的配置⽅案会向解码节点倾斜（如 1P3D、1P4D），每个解码实例在低批处理⼤⼩（batch size）下运⾏ TEP。注意⼒机制上的张量并⾏（Tensor parallelism）通过在实例内的所有 GPU 上分⽚计算，最⼤限度地降低了单步延迟；⽽专家并⾏（expert parallelism）则在 EP 负载均衡⾜以应对的中等批处理⼤⼩下处理 MoE路由。通过采⽤多个⼩批次解码实例⽽⾮少数⼤批次实例，可以在提供⾜够并发服务能⼒的同时，保持极低的逐 token 延迟。

![](images/0470a575128dbc6c798c7dac63d77777e47be4e8c88a301f2682e393ab314973.jpg)

![](images/c8deae8c36b41261df17ec6f440854e1372750e0bae58b96e6ae1962846b944a.jpg)

Source: SemiAnalysis InferenceX   
![](images/4f3a5322e8854aef8e67f0d900895bc55a58a70276215782294c63129bea9be6.jpg)  
来源：SemiAnalysis InferenceX

# Dive into DeepSeek R1 Single Node Results

# 深入探讨 DeepSeek R1 单节点测试结果

On DeepSeek R1 FP8 1k1k, we see that MI355X is competitive with its counterpart B200 on single node scenarios, despite getting mogged on FP4 multi node scenarios. MI355X (SGLang) even beats B200 (SGLang) in throughput performance at lower interactivity levels. Moreover, MI355X (SGLang) beats B200 (TRT and SGLang) in most

在 DeepSeek R1 FP8 1k1k 测试中，我们看到 MI355X 在单节点场景下与其竞争对⼿B200 旗⿎相当，尽管在 FP4 多节点场景中被对⽅碾压。在较低的交互⽔平下，MI355X (SGLang) 的吞吐量性能甚⾄超过了 B200 (SGLang)。此外，从性能/总拥有成本（TCO）的⻆度来看，MI355X (SGLang) 在⼤多数情况下都优于 B200（TRT 和SGLang）。

Unfortunately, the year is 2026, and most frontier labs and inference providers are not running FP8 nor single node inference.

遗憾的是，时间已经到了 2026 年，⼤多数前沿实验室和推理服务商既没有运⾏ FP8，也没有进⾏单节点推理。

This result goes to show that AMDs chips are great and can be extremely competitive with Nvidia if only they could move faster on the software front. Speed is the moat.

这⼀结果表明，AMD的芯⽚⾮常出⾊，只要他们能在软件层⾯加快进度，就能与NVIDIA 展开极具竞争⼒的较量。速度就是护城河。

![](images/46c215a63f36ff9160432ca438989b731897be9a6d8118dc2a2d632f8b098849.jpg)  
Token Throughput per GPU vs.Interactivity   
DeepSeek R1O528·FP8·1K/1K·Source:SemiAnalysis InferenceMAXTm·Updated: O2/14/2026

![](images/ff2743f4d34c79f9b68d127bd5c3a8ddf18eda85f03e55e6fda1911adc4140c0.jpg)

configs not an apples-to-apples comparison.

![](images/998d89b4365528f75ed9f6a02ea9d43a9760d30dfe2f6b7ca23b39278452cbdf.jpg)

Source: SemiAnalysis InferenceMAX

来源：SemiAnalysis InferenceMAX

To that end, we see MI355X fall well behind B200 in performance on FP4:

为此，我们看到 MI355X 在 FP4 性能上远落后于 B200：

![](images/29478b0ec29236927401da27a6fcfd0d32139a9eadd12982874a4969a0f0e947.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

In comparing DeepSeek R1 FP8 perf between H200 (SGLang) and MI325X (SGLang), not much has changed since our initial release of InferenceXv1 last October. The MI325X data was captured on Feb $1 2 ^ { \mathrm { { t h } } }$ , 2026 with SGLang 0.5.8 whereas the B200 data was captured Jan 23, 2026 with SGLang 0.5.7.

在对⽐ H200 (SGLang) 和 MI325X (SGLang) 的 DeepSeek R1 FP8 性能时，⾃去年 10⽉我们⾸次发布 InferenceXv1 以来，情况并没有太⼤变化。MI325X 的数据采集于2026 年 2 ⽉ 12 ⽇ th ，使⽤的是 SGLang 0.5.8；⽽ B200 的数据采集于 2026 年 1 ⽉ 23⽇，使⽤的是 SGLang 0.5.7。

One thing we note is the considerably smaller interactivity range for MI325X than H200, with H200 ranging from 30-90 tok/sec/user whereas MI325X ranges from only 13-35 tok/sec/user. This is problematic for providers who would like to serve users at a broader range of interactivity.

我们注意到，MI325X 的交互范围明显⼩于 H200：H200 的范围在 30-90 token/秒/⽤⼾，⽽ MI325X 仅为 13-35 token/秒/⽤⼾。对于希望在更⼴泛的交互范围内为⽤⼾提供服务的供应商来说，这是⼀个棘⼿的问题。

![](images/79c54a4e7722bd1fb301a0e2afc2da4a2928667c23415afac781a84424ad6b06.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

# GPT-OSS 120B Single Node120B 单节点

# GPT-OSS

MI300X, MI325X, H200, and H100 group in the lower-left of the throughput vs interactivity plot, indicating broadly similar tradeoffs, with Nvidia generally holding a modest lead. The next step up is MI355X, which delivers roughly more than 2x higher token throughput per GPU at a given interactivity level, relative to that first group. Within MI355X, ATOM shifts the curve toward higher throughput at low interactivity, suggesting it prioritizes peak throughput over per-user responsiveness.

MI300X、MI325X、H200 和 H100 聚集在吞吐量与交互性图表的左下⻆，表明它们在权衡取舍上⼤致相似，⽽ Nvidia通常保持着微弱的领先优势。更⾼⼀级的是MI355X，在给定的交互⽔平下，其单 GPU的 Token 吞吐量⼤约是第⼀组的 2 倍以上。在 MI355X 内部，ATOM将曲线推向了低交互性下的⾼吞吐量，这表明它优先考虑峰值吞吐量，⽽⾮单⽤⼾响应速度。

Above that tier sits NVIDIA’s B200 and GB200, which outperform MI355X across the frontier. While B200 and GB200 share the same Blackwell compute die, GB200

achieves a higher throughput–interactivity curve because the platform and serving stack reduce non-compute bottlenecks at scale (interconnect/topology, CPU-GPU coupling, and runtime scheduling), translating into effective scale-out and less overhead per token.

在该层级之上是 NVIDIA 的 B200 和 GB200，它们在各项前沿指标上均优于MI355X。虽然 B200 和 GB200 采⽤相同的 Blackwell 计算芯⽚，但 GB200 实现了更⾼的吞吐量-交互性曲线，因为其平台和服务栈减少了⼤规模运⾏时的⾮计算瓶颈（互连/拓扑、CPU-GPU耦合以及运⾏时调度），从⽽转化为有效的⽔平扩展能⼒和更低的单 Token 开销。

![](images/64e156671575cf89779237edbaeff76f871fcdba6cd1b09cbbd1d0a23cbc5b47.jpg)  
Source: SemiAnalysis InferenceX   
来源：SemiAnalysis InferenceX

If we add cost into the equation, MI355x becomes more competitive: beating B200 at high throughputs. However, GB200 still takes the cake for being the cheapest choice.

如果将成本因素引⼊考量，MI355x会变得更具竞争⼒：在⾼吞吐量下表现优于B200。然⽽，GB200 仍然是性价⽐最⾼的选择。

Source:SemiAnalysis Market August 2O25PricingSurveys&Al Cloud TCO Model

e configs notanapples-to-applescomparison.

![](images/eb8407dcb3e7c5dbf04b096b1bfa838261c00ab9238cbb5539a89fd108712627.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

Turning again to the comparison between B200 and GB200 NVL72, it is obvious the impact NVL72 has. We discussed the impact of the GB200 NVL72’s larger 72 GPU scale-up world size vs the B200’s 8 GPU scale-up world size earlier in this article. The output token throughput per GPU more than doubles in the ${ \sim } 1 0 0 ~ \mathrm { t o k } / s /$ user interactivity range, showing the impact of the NVL72’s larger scale up domain.

再次回到 B200 与 GB200 NVL72 的对⽐，NVL72 所产⽣的影响显⽽易⻅。我们在本⽂前部分讨论过 GB200 NVL72 更⼤的 72 GPU 纵向扩展（scale-up）规模与 B200 的8 GPU纵向扩展规模之间的影响。在约 $1 0 0 ~ \mathrm { t o k } / s /$ ⽤⼾的交互性范围内，每颗 GPU的输出 Token吞吐量翻了⼀倍多，这充分展⽰了 NVL72 更⼤的纵向扩展域所带来的影响。

withaggregatedconfigsnotanapples-to-applescomparison.

![](images/0ea7916b9b274eddfff50bdbea9e65370d4cad982e6a49c0097bee8313f58f45.jpg)  
Source: SemiAnalysis InferenceX

来源：SemiAnalysis InferenceX

# Core InferenceX Repo Updates

# Core InferenceX 仓库更新

We have made a few core architectural changes to the InferenceX repository to make it easier to understand and reproduce benchmarks. Additionally, we have fully subscribed to AI usage to maximize productivity and increase developer velocity.

我们对 InferenceX 仓库进⾏了⼀些核⼼架构调整，以使其更易于理解和复现基准测试。此外，我们已全⾯拥抱 AI的使⽤，以最⼤化⽣产⼒并提升开发者的开发速度。

# Core Changes Since InferenceXv1

# 自 InferenceXv1 以来的核心变化

One of the main changes we have made since v1 is the cadence with which we perform sweeps. Previously, we were jestermaxing and performed a full sweep over each configuration nightly. However, as we added more chips, disaggregated prefill, wide EP, and other features, we realized that running every single night was way too time consuming and wasteful. Moreover, it’s just not necessary – benchmarks only really need to be re-run when recipes change or a new software version is released.

⾃ v1 版本以来，我们做出的主要改变之⼀是执⾏参数扫描（sweeps）的频率。此前，我们采取了某种极端做法，每晚对每种配置进⾏全量扫描。然⽽，随着我们增加了更多芯⽚、解耦预填充（disaggregated prefill）、宽专家并⾏（wide EP）等特性，我们意识到每晚运⾏⼀次不仅耗时过⻓，⽽且⾮常浪费。此外，这完全没有必要——基准测试实际上只需在配⽅（recipes）变更或发布新软件版本时重新运⾏即可。

We now trigger sweeps based on additions to a changelog at the root of the repo. When a developer makes a performance-impacting change to a given config, they add an entry to the changelog listing the affected config along with a brief description of the change. All configs are defined in a master configuration YAML file, which serves as the stateful representation of every data point to be swept, including core settings like ISL/OSL, EP, TP, DP, MTP, and so on. When a PR containing a changelog addition is merged, a workflow parses the referenced config keys, pulls the corresponding sweep definitions from the master config, and fans them out as individual GitHub Actions jobs. The jobs collect all data points for the full sweep and upload the results as artifacts.

我们现在根据仓库根⽬录下的变更⽇志（changelog）新增内容来触发测试扫描（sweeps）。当开发⼈员对特定配置进⾏了影响性能的更改时，他们会在变更⽇志中添加⼀个条⽬，列出受影响的配置以及对更改的简要说明。所有配置都定义在⼀个主配置 YAML⽂件中，该⽂件作为每个待扫描数据点的状态表⽰，包括 ISL/OSL、EP、TP、DP、MTP 等核⼼设置。当包含变更⽇志新增内容的 PR被合并时，⼯作流会解析引⽤的配置键，从主配置中提取相应的扫描定义，并将其作为独⽴的 GitHubActions 任务分发出去。这些任务会收集完整扫描的所有数据点，并将结果作为artifact 上传。

Below is a high-level diagram of how InferenceX launches jobs.

以下是 InferenceX 启动作业的⾼层级流程图。

![](images/bc313d4d86bc64e140f37fd9814f26056f2b87e1e98e0e04f32bcffae86b3c21.jpg)

# Klaud Cold AI Usage Klaud Cold AI 使用情况

Shortly after the release of InferenceX v1, we realized how much developer throughput was being left on the table by not utilizing AI more in our InferenceX development. So, we rolled our sleeves up and decided to embrace Claude Code and begin absorbing intelligence, one token at a time to the point that we are currently spending at a $\$ 6,000$ /day run rate. If you want to contribute towards our KPI of absorbing an annualized $\$ 3$ million dollars’ worth of Claude intelligence, apply here to join the mission. We started our enlightenment journey when we realized the GitHub Copilot agent was free – at first we couldn’t believe this feature came at no cost! We soon

realized that Copilot is terrible and it became apparent why GitHub was giving it away for free. You probably would have had to pay us to keep using it.

在发布 InferenceX v1 后不久，我们意识到，如果在 InferenceX 的开发过程中不更多地利⽤ AI，将会浪费掉⼤量的开发者吞吐量。因此，我们卷起袖⼦，决定全⾯拥抱Claude Code，并开始吸收智能——⼀次⼀个 token，以⾄于我们⽬前的⽀出额度已达到每天 6,000 美元。如果你想为我们“每年吸收价值 300 万美元 Claude智能”的 KPI做出贡献，请点击此处申请加⼊我们的使命。我们的启蒙之旅始于发现 GitHub Copilotagent 是免费的那⼀刻——起初我们简直不敢相信这项功能竟然不收任何费⽤！但很快我们就意识到 Copilot难⽤⾄极，也终于明⽩为什么 GitHub会免费赠送它了。事实上，你可能得倒贴钱给我们，我们才会继续⽤它。

We had been using Claude Code locally ever since it was released. But recently, we have integrated Claude Code into InferenceX development, using it for the usual tasks such as reviewing PRs, but we also have given it the ability to perform sweeps on clusters. With the workflows we setup, Claude can manually initiate runs, view the results, and iterate. This has enabled us to deploy quick fixes easily on the go via the GitHub app.

⾃ Claude Code发布以来，我们⼀直就在本地使⽤它。但最近，我们已将 ClaudeCode 集成到 InferenceX 的开发中，除了将其⽤于审查 PR等常规任务外，我们还赋予了它在集群上执⾏扫参（sweeps）的能⼒。通过我们设置的⼯作流，Claude可以⼿动启动运⾏任务、查看结果并进⾏迭代。这使我们能够通过 GitHub应⽤随时随地轻松部署快速修复补丁。

Another cool use case is using Claude to find recipes for new vLLM/SGLang images. When a new image is released, recipes sometimes need to be updated to achieve optimal performance (new environment variables, modified engine arguments, etc.) With our Claude Code integration, we simply open an issue and ask Claude to search through all commits in the image changelog to find necessary changes to be added to the recipe. This works quite well, and although it’s not perfect, it often gives a good

另⼀个很酷的使⽤场景是利⽤ Claude为新的 vLLM/SGLang镜像寻找配置⽅案（recipes）。当新镜像发布时，通常需要更新配置以实现最佳性能（例如新的环境变量、修改后的引擎参数等）。通过我们的 Claude Code 集成，我们只需提交⼀个issue，并让 Claude 搜索镜像变更⽇志中的所有提交记录，以找出需要添加到配置中的必要更改。这种⽅式效果⾮常好，虽然并⾮完美，但通常能提供⼀个很好的起点。

# GitHub Actions

In the spirit of open source, all runs occur on GitHub Actions, so benchmark results are verifiable, transparent, and reproducible. However, GitHub outages have been a constant obstacle to our goals recently. We have seen more unicorns lately than any other animal! But maybe it’s time for us to touch some grass.

本着开源精神，所有运⾏均在 GitHub Actions上进⾏，因此基准测试结果是可验证、透明且可复现的。然⽽，GitHub的宕机近期⼀直是我们实现⽬标的持续障碍。我们最近⻅到的“独⻆兽（” 报错⻚⾯）⽐任何其他动物都多！也许是时候让我们出去“接触⼀下⼤⾃然”了。

Microsoft/GitHub themselves are aware of this and have stopped updating its status page with aggregate uptime numbers and are down to a single 9: $9 7 . 3 6 \%$ over the past 90 days. The problem doesn’t seem to go away if you choose to ignore it...

Microsoft/GitHub ⾃⾝也意识到了这⼀点，并已停⽌在其状态⻚⾯上更新累计运⾏时间数据，⽬前已降⾄单 9 ⽔平：过去 90 天的运⾏率为 $9 7 . 3 6 \%$ 。如果你选择忽视这个问题，它似乎并不会随之消失……

![](images/58356707c30d628591eba07c9eb3a66495bd45f12ab541c6c8b92cdb736d2c71.jpg)

![](images/998944e32926c5e844325958e74f1845b40a406b61b3fb0a6d8a5079bcdc35de.jpg)  
Source: Outages project 来源：Outages project

All in all, GitHub Actions is just alright. It provides a painfully average experience for developers. It is certainly not meant for launching thousands of jobs across a fleet of hundreds of GPUs. Nevertheless, we have worked closely with some GitHub Actions engineers since our launch to better meet the needs of InferenceX, and we can confidently say they have been a pleasure to work with. Moreover, one of our direct asks was to implement lazy loading for jobs when clicking on a workflow run and, while it did take them a while, they eventually implemented the feature.

总⽽⾔之，GitHub Actions 表现平平。它给开发者带来的体验极其普通，显然不是为了在数百个 GPU组成的集群上启动数千个任务⽽设计的。尽管如此，⾃发布以来，我们⼀直与 GitHub Actions 的⼯程师保持紧密合作，以更好地满⾜ InferenceX 的需求，我们可以⾃信地说，与他们的合作⾮常愉快。此外，我们的直接诉求之⼀是在点击⼯作流运⾏时实现任务的懒加载，虽然他们花了⼀些时间，但最终还是实现了这⼀功能。

# Future of InferenceX 来

# InferenceX 的未

Since the initial release of InferenceX in early October 2025, we have worked hard to continuously improve InferenceX. After release, we spent some time refactoring the codebase to make it more scalable, such that new models and inference techniques can now be added in a “plug and play” fashion. These changes enabled us to seamlessly integrate PD-disagg benchmarks for H100, H200, B200, B300, GB200, GB300, and MI355X. We also added accuracy evaluations to our default benchmark pipeline to

⾃ 2025 年 10 ⽉初⾸次发布 InferenceX 以来，我们⼀直致⼒于不断改进该⼯具。发布后，我们花了⼀些时间重构代码库以提⾼其可扩展性，使得现在可以以“即插即⽤”的⽅式添加新模型和推理技术。这些改进使我们能够⽆缝集成针对 H100、H200、B200、B300、GB200、GB300 和 MI355X 的 PD 分离（PD-disagg）基准测试。我们还在默认基准测试流程中增加了准确性评估，以确保在所有配置下都能直观掌握模型性能。

Although we have made many improvements since our release, there is still much work to be done to achieve the north star goal of providing the most real-world inference benchmarks possible. To achieve this goal, we plan to benchmark on real datasets, add an agentic coding performance benchmark, include more SOTA inference optimizations, benchmark more models, and so much more.

尽管⾃发布以来我们已经取得了许多改进，但要实现提供最贴近真实场景的推理基准测试这⼀终极⽬标，仍有⼤量⼯作要做。为了实现这⼀⽬标，我们计划在真实数据集上进⾏基准测试，增加智能体代码编写性能基准，纳⼊更多最前沿（SOTA）的推理优化技术，测试更多模型，以及开展更多相关⼯作。

# Migration to Multi Turn Real Multi-Turn Chat and Agentic Coding Datasets

# 迁移至多轮对话及智能体编程数据集

Currently, InferenceX uses completely random tokens as input for benchmarking. We then vary the ISL/OSL uniformly subject to the distribution $[ \mathrm { I S L } ^ { \star } 0 . 8$ , ISL], similarly for OSL. Because of the random data, we disable prefix caching in all our benchmarks, as the expected value of a prefix cache hit rate on completely random data is $0 \%$ . Furthermore, all the random data is single-turn, meaning each conversation contains only one prompt and one response. While this provides a good baseline Pareto frontier, it is not a practical benchmark setup that mimics real-world production

⽬前，InferenceX 使⽤完全随机的 Token作为基准测试的输⼊。随后，我们在$[ \mathrm { I S L } ^ { \star } 0 . 8 $ , ISL] 的分布范围内均匀改变输⼊序列⻓度（ISL）和输出序列⻓度（OSL）。由于使⽤的是随机数据，我们在所有基准测试中都禁⽤了前缀缓存（PrefixCaching），因为在完全随机的数据上，前缀缓存命中率的期望值为 $0 \%$ 。此外，所有随机数据均为单轮对话，即每次对话仅包含⼀个提⽰词和⼀个回答。虽然这提供了⼀个良好的帕累托前沿（Pareto frontier）基准线，但它并⾮模拟真实⽣产推理负载的实际基准测试设置。

In the near term, we will create a basic multi-turn benchmark with a dataset like allenai/WildChat-4.8M, which captures real users’ multi-turn conversations. In addition to enabling prefix caching on all scenarios, we will enable KV cache CPU offloading, as this is what we see being done in production workloads. This will more accurately evaluate the strengths and weaknesses of each chip. For instance, MI355X has 288GB HBM3e versus B200s 192GB. Therefore, we expect MI355X to perform better in a high concurrency multiturn scenarios as more memory can be allocated to the KV cache. On the other hand, in scenarios where the GPU KV cache is stressed and blocks are offloaded to the CPU, we expect the GBs to excel as these chips have 900GB/s bidirectional CPU-GPU bandwidth, compared to 128GB/s / 256GB/s on HGX with PCIe 5.0 and 6.0, respectively. Moreover, currently we see AMD’s software for CPU offloading is poor, which may negatively affect performance in the same scenarios.

在短期内，我们将利⽤像 allenai/WildChat-4.8M这样捕捉了真实⽤⼾多轮对话的数据集，创建⼀个基础的多轮基准测试。除了在所有场景中启⽤前缀缓存（prefixcaching）外，我们还将启⽤ KV 缓存 CPU 卸载（KV cache CPU offloading），因为这是我们在⽣产负载中看到的实际做法。这将更准确地评估每款芯⽚的优劣势。例如，MI355X 拥有 288GB HBM3e，⽽ B200 仅为 192GB。因此，我们预计 MI355X在⾼并发多轮场景中表现更好，因为可以为 KV缓存分配更多内存。另⼀⽅⾯，在GPU KV缓存压⼒过⼤且数据块被卸载到 CPU 的场景中，我们预计 GB200 会更胜⼀筹，因为这些芯⽚拥有 900GB/s 的双向 CPU-GPU 带宽，⽽采⽤ PCIe 5.0 和 6.0 的HGX 分别仅为 128GB/s 和 256GB/s。此外，⽬前我们观察到 AMD 的 CPU 卸载软件⽀持较差，这可能会对相同场景下的性能产⽣负⾯影响。

The point is: real-world multiturn datasets test more SOTA inference engine features and can capture more nuanced and robust performance data across all chips.

核⼼点在于：真实世界的多轮对话数据集能测试更多最前沿（SOTA）推理引擎的功能，并能捕捉到所有芯⽚中更细微、更稳健的性能数据。

With the rise of Claude Code, Codex, and Kimi, it is becoming increasingly important to benchmark performance in agentic coding scenarios. Like above, these scenarios are multi-turn but also include extremely long context conversations as well as tool use. In the next few months, we plan on creating a benchmark suite that will most accurately capture the performance of open models in these agentic coding scenarios across all chips.

随着 Claude Code、Codex 和 Kimi 的兴起，在智能体编程（agentic coding）场景下进⾏性能基准测试变得⽇益重要。与上述情况类似，这些场景不仅是多轮对话，还包括极⻓上下⽂的对话以及⼯具调⽤。在接下来的⼏个⽉⾥，我们计划创建⼀套基准测试套件，以最准确地捕捉开源模型在这些智能体编程场景中跨所有芯⽚的性能表现。

# Adding TPU, Trainium and More Models

# 新增对 TPU、Trainium 及更多模型的支持

Currently, we continuously benchmark DeepSeek R1 and GPT OSS 120B (previously Llama 3.1 70B as well). To keep up with the newest model architectures, we plan on adding DeepSeek V3.2 (w/ DSA), DeepSeek V4 on Day 0, Kimi K2.5, Qwen3, GLM5, and many more over the course of the next few months. We will also eventually add multi-modal models and be using EPD & CFD (invented by TogetherAI) optimization too.

⽬前，我们持续对 DeepSeek R1 和 GPT OSS 120B（此前也包括 Llama 3.1 70B）进⾏基准测试。为了紧跟最新的模型架构，我们计划在接下来的⼏个⽉内陆续加⼊DeepSeek V3.2（含 DSA）、⾸发⽀持 DeepSeek V4、Kimi K2.5、Qwen3、GLM5 等更多模型。最终，我们还将加⼊多模态模型，并采⽤ EPD 和 CFD（由 TogetherAI发明）优化技术。

除了新模型外，我们还在积极致⼒于添加对 TPU 和 Trainium 的⽀持。

# Total Cost of Ownership (NVL72, Blackwell, Blackwell Ultra, MI355, Hopper, MI325, MI300)

# 总拥有成本（NVL72、Blackwell、Blackwell Ultra、MI355、Hopper、MI325、MI300）

Looking at capital costs across comparable generations, Nvidia systems tend to have higher capital cost than AMD systems. This is driven mostly by higher compute tray content which is driven by higher GPU pricing – it is well known from their financials that Nvidia enjoys higher margins on their GPUs than other vendors. As an example, MI300X compute tray content sits at ${ \sim } \$ 138 K$ versus ${ \sim } \$ 170 K$ for H100 SXM, and the gap widens further in later generations. MI355X is at ${ \sim } \$ 197 K$ , while B200 rises to ${ \sim } \$ 264K$ and B300 to ${ \sim } \$ 344K$ . That incremental silicon content flows directly into higher server cost, and ultimately higher all-in cluster capex per server.

观察同代产品的资本成本，英伟达（Nvidia）系统的资本成本往往⾼于 AMD 系统。这主要受计算托盘（compute tray）成本较⾼的驱动，⽽计算托盘成本⼜是由更⾼的GPU定价所驱动的——从财报中众所周知，英伟达在 GPU上的利润率⾼于其他⼚商。例如，MI300X 的计算托盘成本约为 13.8 万美元，⽽ H100 SXM 约为 17 万美元，且这⼀差距在后⼏代产品中进⼀步扩⼤。MI355X 约为 19.7 万美元，⽽ B200 升⾄约 26.4 万美元，B300 则升⾄约 34.4 万美元。这种硅含量的增加直接导致了更⾼的服务器成本，并最终导致每台服务器的总集群资本⽀出（capex）上升。

This similar dynamic carries over into the Blackwell generation, where an increase in GPU content drives rising total Server cost, in turn driving higher total upfront cluster

capex per server, resulting in higher capital cost of ownership.

这种类似的动态也延续到了 Blackwell 世代，其中 GPU含量的增加推动了服务器总成本的上升，进⽽推⾼了每台服务器的前期集群总资本⽀出，最终导致了更⾼的资本所有权成本。

<table><tr><td colspan="10">Al Cloud Capital Cost of Ownership Summary</td></tr><tr><td>Chip</td><td>MI300X (Arista)</td><td>MI325X (Arista)</td><td>MI355X (Arista)</td><td>H100 SXM(InfiniBand)</td><td>H200 SXM(InfiniBand)</td><td>B200 SXM 8xHBM1000W(InfiniBand)</td><td>B300 1200W(InfiniBand)</td><td>GB200 NVL72(InfiniBand)</td><td>GB300 NVL 72(InfiniBand)</td></tr><tr><td>Customer Profile</td><td>Neocloud Giant</td><td>Neocloud Giant</td><td>Neocloud Giant</td><td>Neocloud Giant</td><td>Neocloud Giant</td><td>Neocloud Giant</td><td>Neocloud Giant</td><td>Neocloud Giant</td><td>Neocloud Giant</td></tr><tr><td>Cluster Capital Costs</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Total Compute Tray Content</td><td>$138,426</td><td>$154,963</td><td>$196,733</td><td>$170,301</td><td>$189,961</td><td>$264,000</td><td>$344,000</td><td>$2,215,699</td><td>$2,859,086</td></tr><tr><td>DRAM Costs</td><td>$28,672</td><td>$43,008</td><td>$43,008</td><td>$28,672</td><td>$28,672</td><td>$43,008</td><td>$43,008</td><td>$397,440</td><td>$397,440</td></tr><tr><td>NAND Costs</td><td>$4,680</td><td>$4,680</td><td>$4,680</td><td>$4,680</td><td>$4,680</td><td>$4,680</td><td>$4,680</td><td>$48,522</td><td>$48,522</td></tr><tr><td>Switch Tray</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$158,551</td><td>$213,690</td></tr><tr><td>Scale-up (excluding Switch tray)</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$125,616</td><td>$93,878</td></tr><tr><td>All other Server</td><td>$1,485</td><td>$1,485</td><td>$1,485</td><td>$1,485</td><td>$1,782</td><td>$18,102</td><td>$30,832</td><td>$209,988</td><td>$299,000</td></tr><tr><td>Standard OEM/ODM Markup</td><td>$15,594</td><td>$18,372</td><td>$19,672</td><td>$19,250</td><td>$21,104</td><td>$30,924</td><td>$32,036</td><td>$238,859</td><td>$341,670</td></tr><tr><td>Reseller/Additional Markup Observed</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$118,199</td><td>$230,000</td></tr><tr><td>Server Cost</td><td>$188,857</td><td>$222,508</td><td>$265,578</td><td>$224,388</td><td>$246,199</td><td>$360,714</td><td>$454,556</td><td>$3,512,873</td><td>$4,483,287</td></tr><tr><td>Server Service</td><td>$4,000</td><td>$4,000</td><td>$4,000</td><td>$8,000</td><td>$8,000</td><td>$11,721</td><td>$8,411</td><td>$72,000</td><td>$72,000</td></tr><tr><td>Networking Cost</td><td>$26,137</td><td>$26,137</td><td>$26,137</td><td>$56,149</td><td>$56,149</td><td>$56,149</td><td>$72,909</td><td>$733,417</td><td>$914,958</td></tr><tr><td>Storage Cost</td><td>$10,469</td><td>$10,469</td><td>$10,469</td><td>$10,469</td><td>$10,469</td><td>$10,469</td><td>$10,469</td><td>$94,218</td><td>$94,218</td></tr><tr><td>Software Licenses and Other Costs</td><td>$2,883</td><td>$3,219</td><td>$3,667</td><td>$2,844</td><td>$2,844</td><td>$3,222</td><td>$3,309</td><td>$19,948</td><td>$22,306</td></tr><tr><td>Other Installation</td><td>$3,500</td><td>$3,500</td><td>$3,500</td><td>$4,500</td><td>$4,500</td><td>$4,500</td><td>$4,500</td><td>$80,000</td><td>$80,000</td></tr><tr><td>Service, Networking, Storage, Software, Others</td><td>$46,988</td><td>$47,324</td><td>$47,772</td><td>$81,962</td><td>$81,962</td><td>$86,061</td><td>$99,597</td><td>$999,582</td><td>$1,183,481</td></tr><tr><td>Total Upfront Cluster Capex, per Server</td><td>$235,845</td><td>$269,833</td><td>$313,351</td><td>$306,350</td><td>$328,161</td><td>$446,775</td><td>$554,153</td><td>$4,512,455</td><td>$5,666,768</td></tr><tr><td>Total Upfront Cluster Capex, per Logical GPU</td><td>$29,481</td><td>$33,729</td><td>$39,169</td><td>$38,294</td><td>$41,020</td><td>$55,847</td><td>$69,269</td><td>$62,673</td><td>$78,705</td></tr><tr><td>Weighted Average Cost of Capital</td><td>10.6%</td><td>10.6%</td><td>10.6%</td><td>10.6%</td><td>10.6%</td><td>10.6%</td><td>10.6%</td><td>10.6%</td><td>10.6%</td></tr><tr><td>Useful Life in Years</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td></tr><tr><td>Total Cluster Capital Costs per Month per Serverper Hour per GPU</td><td>$6,053</td><td>$6,925</td><td>$8,042</td><td>$7,862</td><td>$8,422</td><td>$11,466</td><td>$14,222</td><td>$115,807</td><td>$145,431</td></tr></table>

Source: SemiAnalysis AI TCO Model   
来源：SemiAnalysis AI TCO 模型

Across comparable generations, operating costs per GPU are broadly similar because chip TDP is the dominant driver of TCO for operating costs. This goes up as you move from H100s to GB300s, given chip TDP double, driving up operating costs per hour per GPU

在同代产品中，每颗 GPU的运营成本⼤致相似，因为芯⽚的热设计功耗（TDP）是运营成本中总拥有成本（TCO）的主要驱动因素。随着从 H100 升级到 GB300，由于芯⽚ TDP翻倍，每颗 GPU每⼩时的运营成本也随之上升。

<table><tr><td colspan="10">Al Cloud Capital Cost of Ownership Summary</td></tr><tr><td>Chip</td><td>MI300X (Arista)</td><td>MI325X (Arista)</td><td>MI355X (Arista)</td><td>H100 SXM(InfiniBand)</td><td>H200 SXM(InfiniBand)</td><td>B200 SXM 8xHBM1000W(InfiniBand)</td><td>B300 1200W(InfiniBand2-Layers)</td><td>GB200 NVL72(InfiniBand)</td><td>GB300 NVL 72(InfiniBand)</td></tr><tr><td>Customer Profile</td><td>Neocloud Giant</td><td>Neocloud Giant</td><td>Neocloud Giant</td><td>Neocloud Giant</td><td>Neocloud Giant</td><td>Neocloud Giant</td><td>Neocloud Giant</td><td>Neocloud Giant</td><td>Neocloud Giant</td></tr><tr><td>Cluster Capital Costs</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Total Compute Tray Content</td><td>$138,426</td><td>$154,963</td><td>$196,733</td><td>$170,301</td><td>$189,961</td><td>$264,000</td><td>$344,000</td><td>$2,215,699</td><td>$2,859,086</td></tr><tr><td>DRAM Costs</td><td>$28,672</td><td>$43,008</td><td>$43,008</td><td>$28,672</td><td>$28,672</td><td>$43,008</td><td>$43,008</td><td>$397,440</td><td>$397,440</td></tr><tr><td>NAND Costs</td><td>$4,680</td><td>$4,680</td><td>$4,680</td><td>$4,680</td><td>$4,680</td><td>$4,680</td><td>$4,680</td><td>$48,522</td><td>$48,522</td></tr><tr><td>Switch Tray</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$158,551</td><td>$213,690</td></tr><tr><td>Scale-up (excluding Switch tray)</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$125,616</td><td>$93,878</td></tr><tr><td>All other Server</td><td>$1,485</td><td>$1,485</td><td>$1,485</td><td>$1,485</td><td>$1,782</td><td>$18,102</td><td>$30,832</td><td>$209,988</td><td>$299,000</td></tr><tr><td>Standard OEM/ODM Markup</td><td>$15,594</td><td>$18,372</td><td>$19,672</td><td>$19,250</td><td>$21,104</td><td>$30,924</td><td>$32,036</td><td>$238,859</td><td>$341,670</td></tr><tr><td>Reseller/Additional Markup Observed</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$0</td><td>$118,199</td><td>$230,000</td></tr><tr><td>Server Cost</td><td>$188,857</td><td>$222,508</td><td>$265,578</td><td>$224,388</td><td>$246,199</td><td>$360,714</td><td>$454,556</td><td>$3,512,873</td><td>$4,483,287</td></tr><tr><td>Server Service</td><td>$4,000</td><td>$4,000</td><td>$4,000</td><td>$8,000</td><td>$8,000</td><td>$11,721</td><td>$8,411</td><td>$72,000</td><td>$72,000</td></tr><tr><td>Networking Cost</td><td>$26,137</td><td>$26,137</td><td>$26,137</td><td>$56,149</td><td>$56,149</td><td>$56,149</td><td>$72,909</td><td>$733,417</td><td>$914,958</td></tr><tr><td>Storage Cost</td><td>$10,469</td><td>$10,469</td><td>$10,469</td><td>$10,469</td><td>$10,469</td><td>$10,469</td><td>$10,469</td><td>$94,218</td><td>$94,218</td></tr><tr><td>Software Licenses and Other Costs</td><td>$2,883</td><td>$3,219</td><td>$3,667</td><td>$2,844</td><td>$2,844</td><td>$3,222</td><td>$3,309</td><td>$19,948</td><td>$22,306</td></tr><tr><td>Other Installation</td><td>$3,500</td><td>$3,500</td><td>$3,500</td><td>$4,500</td><td>$4,500</td><td>$4,500</td><td>$4,500</td><td>$80,000</td><td>$80,000</td></tr><tr><td>Service, Networking, Storage, Software, Others</td><td>$46,988</td><td>$47,324</td><td>$47,772</td><td>$81,962</td><td>$81,962</td><td>$86,061</td><td>$99,597</td><td>$999,582</td><td>$1,183,481</td></tr><tr><td>Total Upfront Cluster Capex, per Server</td><td>$235,845</td><td>$269,833</td><td>$313,351</td><td>$306,350</td><td>$328,161</td><td>$446,775</td><td>$554,153</td><td>$4,512,455</td><td>$5,666,768</td></tr><tr><td>Total Upfront Cluster Capex, per Logical GPU</td><td>$29,481</td><td>$33,729</td><td>$39,169</td><td>$38,294</td><td>$41,020</td><td>$55,847</td><td>$69,269</td><td>$62,673</td><td>$78,705</td></tr><tr><td>Weighted Average Cost of Capital</td><td>10.6%</td><td>10.6%</td><td>10.6%</td><td>10.6%</td><td>10.6%</td><td>10.6%</td><td>10.6%</td><td>10.6%</td><td>10.6%</td></tr><tr><td>Useful Life in Years</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td><td>4</td></tr><tr><td>Total Cluster Capital Costs per Month per Serverper Hour per GPU</td><td>$6,053</td><td>$6,925</td><td>$8,042</td><td>$7,862</td><td>$8,422</td><td>$11,466</td><td>$14,222</td><td>$115,807</td><td>$145,431</td></tr></table>

Source: SemiAnalysis AI TCO Model

来源：SemiAnalysis AI TCO 模型

![](images/eb2dd2ab3cb42e2e1ef611a518816f17f0be52188b60cfa8757bc48576df6a88.jpg)

# Recommend SemiAnalysis to your readers

# 向您的读者推荐 SemiAnalysis

Bridging the gap between the world's most important industry, semiconductors, and business.

架起全球最重要的行业— 半导体与商业之间的桥梁。

Recommend

![](images/963f4453974714bf18f96f76e4e454b82eb17bdf3ed1c2a57229e430c71bf244.jpg)

Comments

![](images/ef1525ffbc189feafd064f6668f041edd83205d2f42188c24de82727dcd93c9f.jpg)

Restacks

转推

![](images/e87b35e3fcaa6fe9a49d4691d9c77ffa0830338385310e589f0c7a2366ff45bc.jpg)

Write a comment...

© 2026 Dylan Patel $\cdot$ Privacy $\cdot$ ∙ Terms ∙ Collection notice Substack is the home for great culture