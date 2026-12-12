---
eid: f0f0f1510330b7bc8e2d19301ccebd75189b6797
research_type: T3
priority: 10
is_stale: false
strategic_alert: true
topic_tags: ["strategy", "ai_supplychain"]
---
AMD与NVIDIA GPU AI推理性能基准测试报告


数据来源：https://semianalysis.com/2025/05/23/amd-vs-nvidia-inference-benchmark-who-wins-performance-cost-per-million-tokens/

结论

AMD与NVIDIA GPU在AI推理任务中的竞争展现了硬件性能与软件生态的博弈，决定了各自在交互式与批处理场景的适用性。

NVIDIA优势：低延迟交互场景

*   H200和B200在聊天/翻译任务中表现卓越，4.8-8TB/s HBM带宽与TensorRT-LLM优化确保低延迟响应，适合实时对话应用（如OpenAI聊天模型）。

*   B200（9 PFLOPS FP4）吞吐量远超MI325X，CUDA生态提供高准确性与框架兼容性。

*   洞察：NVIDIA的软件成熟度与Dynamo解耦推理支持，使其成为高交互性场景的首选。


AMD优势：高延迟批处理场景

*   MI325X与MI300X在大模型（如Llama3 405B、DeepSeekV3 670B）推理与总结任务中占优，6TB/s HBM带宽支持大规模数据处理，吸引Meta等超大规模用户。

*   MI355X（6.7TB/s HBM，4.74 PFLOPS FP8，9.48 PFLOPS FP4）有望在2025年挑战B200，FP6/FP4格式提升大模型效率。

*   洞察：AMD的HBM带宽优势适合内存密集任务，但需突破软件瓶颈。


关键差距：软件生态

*   AMD的ROCm持续集成（CI）覆盖率不足CUDA的10%，25%模型准确性失败，配置复杂性阻碍开发者采用。

*   NVIDIA的Dynamo框架支持解耦Prefill/Decode与智能路由，增强多节点效率。

*   洞察：AMD需加速ROCm优化与解耦推理开发，缩小与CUDA的生态差距。


未来展望

*   MI355X的3nm CDNA 4架构与FP6/FP4支持为大模型推理带来潜力，但软件成熟度是关键。


*   AMD计划2025年6月展示解耦prefill原型，可能重塑竞争格局。

*   自动化基准测试与开源生态将提升透明度，推动公平竞争。


硬件规格

AI推理decode阶段受内存带宽限制，高带宽存储器（HBM）容量、带宽及计算性能为关键指标。

GPU

架构

工艺

HBM容量 (单GPU)

HBM带宽 (TB/s)

FP8性能 (PFLOPS, 单GPU)

FP16性能 (PFLOPS, 单GPU)

FP6/FP4性能 (PFLOPS, 单GPU)

TDP (W)

参数容量 (万亿)

备注

H100

Hopper

4nm

80GB (HBM3)

2

1.979

0.989

\-

700

\-

单节点（640GB）无法适配DeepSeekV3 670B

H200

Hopper

4nm

141GB (HBM3e)

4.8

1.979

0.989

\-

700

\-

提升HBM容量/带宽，优于MI300X

MI300X

CDNA 3

5nm/6nm

192GB (HBM3)

5.3

2.61

1.31

\-

750

1.8

大容量高带宽，适合大型模型

MI325X

CDNA 3

5nm/6nm

256GB (HBM3e)

6

2.61

1.31

\-

1000

1.8

H200竞争者，2025年Q2发货，市场被B200抢占

B200

Blackwell

4nm

192GB/288GB (HBM3e)

8

9

4.5

9

1000

\-

2025年Q1发货，性能强劲，软件不成熟

MI355X

CDNA 4

3nm

288GB (HBM3e)

6.7

4.74

2.37

9.48

1100

4.2

2025年H2发货，支持FP6/FP4，挑战B200


*   性能：MI355X单GPU：2.37/4.74/9.48 PFLOPS（FP16/FP8/FP6-FP4）；8-GPU平台：18.95/37.89/75.78 PFLOPS。MI325X：8-GPU平台20.00 PFLOPS FP8、10.00 PFLOPS FP16。B200：288GB HBM3e变体，9 PFLOPS FP4。


关键点：

*   MI300X/MI325X的HBM带宽（5.3-6TB/s）优于H100（2TB/s），MI355X（6.7TB/s）接近B200（8TB/s）。

*   MI355X的3nm CDNA 4支持FP6/FP4，参数容量达4.2万亿，适合大模型推理。

*   H200提升带宽至4.8TB/s，B200的8TB/s和9 PFLOPS FP4领先。

*   MI325X因2025年Q2延迟发货，竞争力不及B200。

*   MI355X高TDP（1100W）需液冷，适合超大规模应用。


测试方法

指标

*   吞吐量：每GPU每秒token数（tokens/s/GPU），衡量并发处理能力。

*   端到端延迟（E2E）：从请求到响应完成，计算为：


*   E2E = 首次token时间（TTFT，prefill延迟）+ 输出尺寸 × token间延迟（TBOT，decode延迟）。


*   重点：在线吞吐量与延迟权衡，模拟真实场景，避免离线测试偏差。


工作负载

*   聊天/翻译：1k输入/1k输出，平衡prefill与decode，代表交互式应用。

*   推理任务：1k输入/4k输出，内存带宽密集，代表复杂推理。

*   总结任务：4k输入/1k输出，计算密集，prefill GEMM主导，代表文档处理。


模型

密集模型：

*   Llama3 70B（FP16）：中规模，广泛用于交互任务。

*   Llama3 405B（FP8）：大规模，内存需求高。


稀疏专家混合（MoE）：

*   DeepSeekV3 670B（FP8）：模拟OpenAI前沿模型，高参数量，复杂内存访问。


推理引擎

Llama3 70B/405B：

*   vLLM：主流引擎，优化性能与易用性，受NVIDIA/AMD支持。

*   TensorRT-LLM (TRT-LLM)：H200测试，性能优异但开发者体验差，DeepSeekV3支持不完善，无预构建容器。


DeepSeekV3 670B：

*   SGLang：适配大型模型，受NVIDIA/AMD推荐。


并行策略

*   测试张量并行（TP）配置：


*   MI300X/MI325X：TP=4/8。


*   H100/H200：TP=8（受内存限制）。


*   B200/MI355X：预计支持TP=4/8（未测试）。


*   仅限单节点；AMD暂不支持开源解耦Prefill/Decode，NVIDIA支持（Dynamo框架）。


数据解读

*   关注GPU相对性能，因微优化（如FP8键值缓存）影响绝对值。

*   H200测试vLLM与TRT-LLM，TRT-LLM性能更强但配置复杂。


测试结果

Llama3 70B FP16

工作负载

低延迟排名（<40s，最佳到最差）

高并发性能（\>100s）

关键指标

聊天/翻译 (1k输入/1k输出)

H200(TRT-LLM)、H200(vLLM)、H100、MI325X、MI300X

MI325X(TP=1)略超H100/H200(vLLM)

MI325X：~900   tokens/s（450s）；H200(TRT-LLM)：\>1000 tokens/s

推理任务 (1k输入/4k输出)

H200(TRT-LLM)、H200(vLLM)、MI325X、MI300X、H100

MI325X最高（~450s，\>900 tokens/s）

H100饱和于~900   tokens/s；H200(TRT-LLM)：1.2x MI325X吞吐量

总结任务 (4k输入/1k输出)

H200(TRT-LLM)、H200(vLLM)、H100、MI325X、MI300X

MI325X(TP=1)超H200(vLLM)，不及H200(TRT-LLM)

H200(TRT-LLM)：\>20s，1200   tokens/s；H100：\>30s，800 tokens/s

分析：

*   低延迟：H200(TRT-LLM)靠4.8TB/s HBM与内存优化领先，H100（2TB/s）受限。

*   高并发：MI325X（6TB/s HBM，TP=1）利用带宽优势，适合批处理。

*   MI355X潜力：6.7TB/s HBM与9.48 PFLOPS FP4预计提升高并发性能。


Llama3 405B FP8

工作负载

低延迟排名（<40s）

高并发性能（\>100s）

关键指标

聊天/翻译 (1k输入/1k输出)

MI325X、MI300X、H200(vLLM)、H100

MI325X超H200(vLLM)/H100，H200(TRT-LLM)最佳

H200(TRT-LLM)：1000 tokens/s（150s）；MI325X：800 tokens/s

推理任务 (1k输入/4k输出)

MI325X、MI300X、H200(vLLM)、H100

MI325X胜H100/MI300X/H200(vLLM)

H200(TRT-LLM)：1.5x MI325X吞吐量；H100：<400   tokens/s

总结任务 (4k输入/1k输出)

MI325X、MI300X、H200(vLLM)、H100

MI325X主导，H200(TRT-LLM)>50s领先

MI325X：~900   tokens/s；H100：350 tokens/s，H200(vLLM)：600 tokens/s

分析：

*   大模型：MI325X（6TB/s HBM，2.61 PFLOPS FP8）优于H200(vLLM)，因内存带宽优势。

*   H200(TRT-LLM)：内存管理优异，吞吐量最高（~1000 tokens/s，150s）。

*   H100：2TB/s HBM和80GB容量限制性能。

*   MI355X展望：288GB HBM3e、6.7TB/s、4.74 PFLOPS FP8将增强大模型推理。


DeepSeekV3 670B FP8

工作负载

低延迟排名（<100s）

高并发性能（\>100s）

关键指标

聊天/翻译 (1k输入/1k输出)

H200、MI325X（25-35s具竞争力）、MI300X

H200超MI325X/MI300X

H200：800   tokens/s（25s）；MI325X：750 tokens/s（25-35s）

推理任务 (1k输入/4k输出)

H200、MI325X、MI300X

MI325X超H200，MI300X无竞争力

MI325X：~900   tokens/s（\>100s）；H200：<800 tokens/s

总结任务 (4k输入/1k输出)

H200、MI325X、MI300X

MI325X>25s超H200，MI300X落后

MI325X：850   tokens/s（\>25s）；H200：800 tokens/s

分析：

*   低延迟：H200（4.8TB/s HBM，1.979 PFLOPS FP8）适合4-16并发用户。

*   高延迟：MI325X（6TB/s HBM）在推理/总结任务占优。

*   H100：80GB HBM容量无法适配DeepSeekV3。

*   MI355X：6.7TB/s HBM、4.74 PFLOPS FP8、FP6/FP4支持将提升MoE模型性能。


B200预览（推理任务：1k输入/4k输出）

*   Llama3 70B/405B：


*   B200(TRT-LLM)全延迟/吞吐量碾压MI325X/MI300X，~1500 tokens/s（Llama3 405B，150s），1.5-2x MI325X。


*   限制：vLLM/SGLang不支持B200，TRT-LLM不支持DeepSeekV3 FP8。

*   MI355X对比：6.7TB/s HBM、9.48 PFLOPS FP4接近B200性能，但ROCm生态需优化。


技术挑战

配置复杂性：

*   vLLM/SGLang参数（如max-num-seq、max-num-batched-tokens）文档不足，组合爆炸，测试耗时60-120小时。

*   AMD的AITER环境变量增加复杂性，违背简化建议。


软件更新：

*   框架每周更新，需重跑测试（如vLLM v0-v1、SGLang CUDA/AMD段错误）。

*   AMD单独vLLM分支及新功能开关延迟测试。


AMD ROCm：

*   SGLang CI覆盖率不足CUDA的10%，缺失多GPU测试（数据并行注意力DP、MoE专家并行EP）。

*   25%模型准确性测试失败，输出质量低于CUDA。


NVIDIA TRT-LLM：

*   DeepSeekV3支持不完善，无预构建容器，设置耗时。


基准测试：

*   云服务商机器性能差异，实验无法并行。

*   依赖AMD/NVIDIA工程师提供配置，凸显文档不足。


AMD与NVIDIA技术差距

AMD短板：

*   无开源解耦Prefill/Decode，NVIDIA的Dynamo提供智能路由、键值缓存卸载。

*   缺乏NVMe键值缓存分层、动态GPU规划，影响多节点效率。

*   ROCm CI覆盖率低，25%模型准确性失败，开发者体验差。


NVIDIA优势：

*   Dynamo支持解耦推理、智能路由、键值缓存卸载，提升吞吐量与首次token时间。

*   CUDA成熟，高准确性，广泛支持vLLM/SGLang。


AMD计划：

*   与LMSys合作，基于16节点MI300X集群开发解耦prefill（Dynamo分支），2025年6月展示原型。


优化建议

AMD

*   提升ROCm CI覆盖率至CUDA水平，新增多GPU测试（DP注意力、MoE EP）。

*   优化数值内核，解决25%模型准确性失败问题。

*   开发开源解耦Prefill/Decode、智能路由、NVMe键值缓存分层。

*   统一vLLM分支，移除AITER环境变量。

*   加速MI355X软件优化，确保vLLM/SGLang支持FP6/FP4，提供预构建容器。


NVIDIA

*   完善TRT-LLM DeepSeekV3 FP8支持，发布预构建容器。

*   优化TRT-LLM Python后端，接近vLLM/SGLang体验。

*   加速vLLM/SGLang对B200支持，2025年Q3兼容，提供FP4优化指南。


推理框架

*   完善参数性能影响文档（如max-num-seq对吞吐量/延迟的影响）。

*   开发自适应配置算法，减少组合爆炸。


基准测试

*   建立每周开源基准测试（GitHub CI），支持框架更新。

*   扩展测试至解耦Prefill/Decode，评估Dynamo与AMD原型。

*   发布TTFT、TBOT、E2E延迟的公开数据集。


\---【本文完】\---

近期受欢迎的文章：

1.  [Sequoia AI Ascent 2025：AI的万亿美元机遇（概要）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247504000&idx=1&sn=5a5fd07eb95473baef2515043c139bf4&scene=21#wechat_redirect)

2.  [释放CXL潜力：革新服务器内存与性能（SNIA网络研讨会）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503615&idx=1&sn=ad9ef0707bb9c8ae0b3ffa438a4be887&scene=21#wechat_redirect)

3.  [LLM KV Cache卸载：加速机制与存储优化](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503490&idx=1&sn=195a2ba1f6f8562c86c68041e1d47470&scene=21#wechat_redirect)

4.  [《AI超级计算机发展趋势》报告](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503635&idx=1&sn=8a3637874eb926d5c03d183613af798a&scene=21#wechat_redirect)

5.  [FAST'25 论文集总结（Machine Learning）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503348&idx=1&sn=66498c9e6c4c9283612d4e3132e19582&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
