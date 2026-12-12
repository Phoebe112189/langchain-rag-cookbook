---
eid: 65d36b2cc8de0cf6c3a757910599ed34416d5ea5
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
Pliops与vLLM集成技术分析：提升LLM推理性能
===========================


LLM已成为GenAI领域的核心技术，广泛应用于多轮对话、检索增强生成（RAG）、自主AI代理等场景。随着模型参数规模扩大和上下文长度增加，其对计算资源和HBM需求的增长显著。传统推理方法在内存管理、响应延迟及系统扩展性方面逐渐难以满足实时性与高吞吐量的应用需求。

Pliops与vLLM Production Stack合作，结合硬件加速存储与软件优化技术，推出了一个创新解决方案，旨在提升LLM推理效率并降低基础设施成本。


核心技术

vLLM：高效推理的软件框架

vLLM是一个开源的LLM推理与服务框架，由伯克利和芝加哥大学团队联合开发，支持Hugging Face生态中的50余种模型，并兼容NVIDIA和AMD GPU。其设计聚焦于通过内存管理和执行优化实现高性能推理。主要技术包括：

*   \- KV Cache：在Transformer模型注意力机制中，缓存键值矩阵以复用中间结果，避免重复计算。但缓存规模随上下文长度和批次大小（如32）增加，常超过HBM容量。

*   \- 分页注意力机制（PagedAttention）：将KV Cache划分为非连续块状表，优化内存分配，减少碎片化，支持长序列和大模型推理。

*   \- 持续批处理：动态调度推理请求，提升GPU利用率，减少计算空闲。

*   \- 分布式并行：支持张量并行（基于Megatron-LM算法）和流水线并行（测试版），实现多GPU协同推理。

*   \- 生产栈（Production Stack）：基于Kubernetes的集群部署方案，提供路由优化（如轮询和会话ID路由）、LMCache集成以及监控功能（集成Prometheus和Grafana）。

*   \- 接口支持：提供OpenAI兼容API，支持流式输出，实验性支持图像、音频等多模态输入。


Pliops XDP LightningAI：硬件加速存储方案


Pliops的XDP LightningAI基于XDP-PRO ASIC，专为AI工作负载优化，提供以下功能：

*   \- PB级存储层：在HBM之下构建PB级分布式存储，利用NVMe-oF协议和SSD存储KV Cache，支持高达128TB用户数据。

*   \- GPU直连键值I/O：通过NVIDIA框架，GPU直接发起异步I/O请求，绕过CPU，降低访问延迟。

*   \- 高性能键值引擎：每卡支持3000万次读IOPS和1500万次写IOPS，带宽达30GB/s（读）和6.4GB/s（写），适配小粒度随机I/O。

*   \- 数据优化特性：支持硬件加速压缩（LZ4和ZSTD，压缩比最高6倍）、AES-256加密以及RAIDplus数据保护（重建速度提升5倍）。

*   \- 网络能力：兼容400G及以上网络，确保高带宽饱和传输。


LMCache：KV Cache管理中间件

LMCache由芝加哥大学LMCache Lab开发，与vLLM深度集成，优化KV Cache管理：

*   \- 分布式缓存存储：将KV Cache按token维度分片，存储于GPU、CPU和磁盘，支持跨实例共享。

*   \- 高效数据传输：支持torch、safetensor、fast和cachegen等多种序列化方式，其中cachegen通过GPU压缩减少传输数据量。

*   \- 性能优化：在长上下文场景下，推理延迟可降低3-10倍，显著减少GPU计算开销。


技术实现


系统架构与工作流程

Pliops XDP LightningAI与vLLM Production Stack通过LMCache集成，构建了一条高效的推理流水线：

*   推理生成：vLLM接收用户输入，通过LLMEngine或AsyncLLMEngine生成初始KV Cache。

*   缓存分片与管理：LMCache将KV Cache分片，存储于GPU、CPU或磁盘，并通过集中式服务器实现跨实例共享。

*   缓存卸载：Pliops接管KV Cache，将其转移至PB级分布式存储，GPU通过NVMe-oF协议直接访问，支持多节点协同。

*   缓存检索：后续请求到来时，从Pliops存储中检索已有KV Cache，避免重复计算。

*   运行时监控：vLLM Production Stack通过Grafana仪表盘提供实时监控，覆盖实例健康状态、请求延迟、首次token时间（TTFT）、KV Cache命中率等指标。


该架构结合Pliops的高吞吐量I/O和vLLM的内存优化技术，支持多GPU和多节点部署。


KV Cache卸载的机制与性能分析

KV Cache卸载旨在减少重复上下文的计算开销。以多轮对话为例：

*   \- 用户发起首次查询（Q1），生成回答（A1），KV Cache因HBM容量限制被丢弃。

*   \- 后续查询（Q2）包含Q1和A1，传统系统需重新计算Q1和A1的缓存。

*   \- Pliops方案将KV Cache存储于SSD，Q2直接检索已有缓存，仅计算Q2新增部分。


性能分析涉及以下关键参数：

*   \- N：输入token数量。

*   \- R：检索单个token KV Cache的时间（缓存大小除以I/O带宽）。

*   \- T：计算单个token的时间（与模型规模和输入长度相关）。

*   \- E：加速比（T/R）。

*   \- α：缓存命中率。

*   \- α：临界命中率（E/(1+E)），区分计算受限和I/O受限状态。


预填充阶段首次token时间（TTFT）对比：

*   \- 传统系统：N×T。

*   \- 卸载系统：max(α×N×R, (1-α)×N×T)，假设I/O与计算并行且写速度W≤T。

*   \- 计算受限（α<α）：加速比为1/(1-α)。

*   \- I/O受限（α>α）：加速比为E/α。


实测数据：

*   \- A100 GPU（LLaMA-213B，α=88%，R=41μs，T=110μs，E=2.7）：预填充提速3倍，TTFT满足400ms服务级别协议（SLA）。

*   \- H100 GPU（LLaMA-370B，α=88%，R=8μs，T=170μs，E=20）：预填充提速7倍，受益于PCIe Gen5带宽提升。


Pliops通过GPU直连I/O和并行优化（检索、写入和计算同步执行），实测I/O开销仅占10%。下一版本将通过多流调度进一步降低至接近零。

部署与集成阶段

合作采用分阶段推进策略：

*   \- 基础集成：Pliops的键值I/O栈已融入vLLM Production Stack，支持预填充与解码分离、缓存移动，并开发通用GPU键值存储I/O框架。

*   \- 高级集成：计划引入多轮对话提示缓存（如OpenAI和DeepSeek的实现）、可扩展KV Cache卸载以及消除粘性路由需求。


部署方式：

*   \- 单节点部署：使用Python多进程管理，张量并行规模与GPU数量匹配。

*   \- 多节点部署：通过Ray框架管理分布式运行，支持Helm图表快速部署至Kubernetes集群。


性能与效率表现

性能数据

*   \- 推理速度：端到端性能提升最高达8倍，预填充阶段提速7-10倍，缓存命中率达90%。

*   \- 吞吐量与延迟：支持更大批处理规模，TTFT缩短3-10倍，每输出token时间（TPOT）优化显著。

*   \- 实测案例：

*         - ShareGPT工作负载（LLaMA-370B，H100 GPU，批大小4）：在25 token/s SLA下，吞吐量提升近3倍。

*         - LLaMA-213B（A100 GPU，序列长度100-4000）：TTFT较传统系统降低3倍，满足400ms SLA。


资源效率与成本节约

*   \- 内存利用：KV Cache卸载至PB级存储，减少HBM占用，支持更大模型和并发请求。

*   \- 基础设施成本：


*    - 机架空间减少67%。


*    - 功耗降低66%。


*    - 年运营成本（OpEx）节省58%。


*    - 初始投资减少69%。


*   \- 硬件效率：在现有GPU基础上实现8倍性能提升，无需额外硬件投入。

*   \- 对比分析：Together AI在4xH100 GPU上实现3.5倍vLLM吞吐量，而Pliops+vLLM在同等硬件上达8倍提升，硬件利用率更高。


数据对比表

指标

传统vLLM

Pliops + vLLM

端到端推理性能

1x

8x

预填充速度

1x

7-10x

首次token时间（TTFT）

基准

减少3-10倍

综合成本降低

基准

58-69%


可扩展性与可靠性

可扩展性

*   \- 集群部署：vLLM Production Stack通过Helm图表部署于Kubernetes，Pliops提供PB级存储容量（支持128TB用户数据）。

*   \- 缓存共享：支持多GPU和多实例间共享KV Cache，减少计算冗余。

*   \- 灵活配置：张量并行规模与GPU数量匹配，流水线并行规模与节点数量对应。运行日志显示GPU块数（如790块，约12640 token容量），可据此调整资源。

*   \- 无代码修改扩展：从单实例到分布式部署无需更改应用代码，支持无缝扩展。


可靠性

*   \- 故障恢复：Pliops键值存储支持实例故障后快速恢复，利用分布式节点和RAIDplus保护。

*   \- 数据安全性：XDP提供RAIDplus（重建速度提升5倍）、AES-256加密以及NVDIMM断电保护。

*   \- 服务稳定性：路由器通过Kubernetes API实现自动服务发现和故障容错，确保高可用性。


适用场景与应用

*   \- 多轮对话：通过缓存复用加速响应，适用于聊天机器人和交互式系统。

*   \- 检索增强生成（RAG）：高效处理大上下文检索任务，提升知识密集型应用性能。

*   \- 自主AI代理：支持复杂任务的上下文保持和快速决策，适配战略规划和动态交互场景。

*   \- 企业级部署：提供高性能、低成本的云端和本地解决方案，适用于数据库、数据分析和机器学习工作负载。

*   \- 多模态应用：实验性支持图像、音频等多模态输入，适用于文档解析、视频理解等场景。


技术特点与优势

*   \- 无缝集成：vLLM仅需处理一次上下文，Pliops提供高效存储支持，提升系统整体效率。

*   \- 存储优化：XDP LightningAI支持400G及以上网络饱和，适配小粒度随机I/O，性能优于传统文件系统和DRAM方案。

*   \- 技术兼容性：支持DeepSeek的MLA压缩（减小KV Cache体积）、推测解码（优化批处理效率）和预填充-解码分离（提升8倍效率）。

*   \- 部署便捷性：通过Kubernetes Helm图表实现快速部署，Grafana仪表盘提供实时监控（包括请求延迟、TTFT、KV Cache命中率等）。

*   \- 成本效益：相比传统架构，每token成本和功耗显著降低，适配大规模生产环境。


\----------

参考资料：

*   1\. Pliops官网: https://pliops.com/product/

*   2\. vLLM技术概述: https://www.restack.io/p/vllm-answer-comparison-cat-ai

*   3\. vLLM生产栈部署文档: https://docs.vllm.ai/en/stable/deployment/integrations/production-stack.html

*   4\. vLLM架构设计: https://docs.vllm.ai/en/latest/design/arch\_overview.html

*   5\. Pliops AI DevWorld新闻发布: https://www.globenewswire.com/news-release/2025/02/05/3021317/0/en/Pliops-Brings-a-New-LLM-Memory-Tier-Ease-of-Use-Performance-Gains-to-GenAI-Developers-at-AI-DevWorld.html

*   6\. StorageReview报道: https://www.storagereview.com/news/pliops-and-vllm-smarter-kv-caching-for-llm-inference

*   7\. Pliops与vLLM合作新闻: https://www.globenewswire.com/news-release/2025/03/12/3041490/0/en/Pliops-Announces-Collaboration-with-vLLM-Production-Stack-to-Enhance-LLM-Inference-Performance.html


\---【本文完】\---

近期受欢迎的文章：

1.  [摩根士丹利：ASIC加速发展，NVIDIA主导地位难以撼动](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502594&idx=1&sn=12557fd1fcd5cd1ab424dc9928698c64&scene=21#wechat_redirect)

2.  [突破3200 Gbps：AWS高性能GPU内存传输的优化与实现](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502536&idx=1&sn=5b1fed83015b74ea21c9c7a50db97ac1&scene=21#wechat_redirect)

3.  [Test-Time Scaling简介](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502688&idx=1&sn=7f75815b0033bf188baa5cf7e73f6525&scene=21#wechat_redirect)

4.  [IBM FlashSystem C200：技术解析与评估](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502915&idx=1&sn=535a30aba91bae49d408a61acda1a8d5&scene=21#wechat_redirect)

5.  [深入探讨新型存储器及问答](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502936&idx=1&sn=f5f85e2f66371970f5b2b0b6e3bcea92&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）
