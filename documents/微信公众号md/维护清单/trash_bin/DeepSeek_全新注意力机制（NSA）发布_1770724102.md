
DeepSeek：全新注意力机制（NSA）发布
=======================


NSA（硬件优化稀疏注意力机制）由 Deepseek、北京大学和华盛顿大学联合提出，旨在解决传统注意力机制在长上下文、多轮对话等场景下的性能瓶颈。其创新性在于通过三并行分支架构（Token 压缩、Token 选择、滑动窗口）结合可学习门控机制，动态平衡全局与局部注意力：压缩分支粗粒度捕捉全局信息，选择分支筛选关键稀疏单元以减少计算量，滑动窗口则保留局部语法与语义连贯性；硬件层面基于 Triton 框架优化内存访问，通过组共享 KV 数据、高带宽 HBM 与片上 SRAM 协同计算，显著提升稀疏计算效率。该技术实现了推理速度与精度的平衡，适用于大语言模型加速、长文档理解等需要高效长程依赖建模的场景。

*   [**腾讯技术：DeepSeek核心技术大解密**](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247527194&idx=1&sn=50e55717a09fdaf7d3f39eb4d475358d&scene=21#wechat_redirect)

*   [2025全球十大AI巨头：引领AI创新无眠时代](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650756520&idx=1&sn=1b6958f95b59d20ef7e645f84538c18f&scene=21#wechat_redirect)

*   [DeepSeek入门宝典：技术解析篇](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247527063&idx=1&sn=1245edfafba87a87e7209897b7297825&scene=21#wechat_redirect)

*   [清华大学：DeepSeek六部曲（研报合集）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247526875&idx=1&sn=bebb52b2178dfe25cd2c8c17ff6d2f7e&scene=21#wechat_redirect)


1、Deepseek 发布全新注意力机制 NSA

2 月 18 日，Deepseek、北京大学和华盛顿大学提出全新注意力机制 NSA。相对于传统的注意力机制，NSA 是一种硬件优化的稀疏注意力机制，适用超长上下文、多轮对话等场景，能够在保证性能的同时显著提升推理速度。

NSA 通过三个并行的注意力分支处理序列实现，包含 token 压缩、token 选择和滑动窗口三部分。

**1、 token 压缩**：将连续的键或值块聚合为块级表示，得到压缩后的键和值。这种粗粒度压缩帮助模型获取全局信息

**2、 token 选择**：用于识别并保留最相关的 token，同时减少计算开销。这里通过计算压缩块的分数，从高到低排序来判断各个块级表示的重要性。在里面选择 top-?稀疏区块中的 token 进行细粒度的 tokens 计算。

**3、 滑动窗口：**用于处理局部上下文信息，保障语法连贯性和语义完整性。

同时，NSA 通过可学习的门控机制，将三个注意力分支单独计算，并调整他们的权重，进而实现全局和局部注意力的动态平衡。


硬件层面上通过 Triton 实现了硬件对齐的稀疏注意力内核。内核设计上采用了以下策略：

**1、 查询加载（Grid Loop）：**内核按组策略加载 Queries。每个 GQA 组共享 KV。这种方法减少了冗余的键值传输，提高了内存访问效率。

**2、 键值获取（Inner Loop）**：在每个查询加载后，内核提取相应的稀疏 KV 块。这些 KV 块存储在高带宽内存（HBM）中。在计算时传输到片上静态随机存取存储器（SRAM）中。

**3、 注意力计算：**内核在 SRAM 中执行注意力计算。绿色块表示存储在 SRAM 中的数据，蓝色块表示存储在 HBM 中的数据。这种内存层次结构优化了数据传输和计算效率。


**2、AI 数据更新**

海外应用看，20250214-20250220 期间，Chatgpt 下载量逐步回升，Gemini、Perplexity 和 Claude 整体保持稳定。2024 年初至今，ChatGPT 和 Gemini 位居海外 AI 应用下载量前两位，Perplexity和 Claude 整体保持稳定。

国内应用看，Deepseek 下载量稍有回落，Kimi、通义、星火、文心一言整体保持稳定，腾讯元宝接入 Deepseek 后下载量显著提升，现已超过 30 万次/日。
