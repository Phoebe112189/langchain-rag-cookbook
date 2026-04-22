---
eid: 7222e085faac
is_stale: false
matched_chains:
- alibaba
priority: 7
research_type: T1
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:21'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFL1ESacV2iamCSPEjA2s5MQznFznNRibicsKB4ZFDnibe06RIDFfM5IceDFg/0?wx_fmt=jpeg)

阿里云表示，通过新的池化系统，英伟达GPU的使用量减少了82%——输出量提高9 倍，使213个GPU的性能相当于1192个GPU
================================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

SOSP 2025 上发表的一篇论文详细介绍了令牌级调度如何帮助一个 GPU 服务多个 LLM，从而将需求从 1,192 个 H20 减少到 213 个。

![阿里云](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLqWBYPH3YiafQ45JRs4rEskVUX1zkjbM1zbv8wznThAmKGzic21HghfgA/640?wx_fmt=jpeg&from=appmsg)

（图片来源：阿里巴巴）

  

阿里云声称，在其 Model Studio 市场内进行的为期数月的 Beta 测试中，其全新 Aegaeon 池化系统将服务大型语言模型所需的 Nvidia GPU 数量减少了 82%。该结果发表在首尔举行的 2025 年 ACM 操作系统研讨会 (SOSP) 上的一篇同行评议论文中（https://ennanzhai.github.io/pub/sosp25-aegaeon.pdf），表明云提供商或许能够从现有芯片中提取出更强大的推理能力，尤其是在中国等Nvidia 最新 H20 芯片供应仍然有限的市场。

与追求模型质量或速度的训练时间突破不同，Aegaeon 是一个推理时间调度器，旨在最大限度地提高 GPU 在众多具有突发性或不可预测需求的模型中的利用率。Aegaeon 并非将一个加速器绑定到一个模型，而是在令牌级别虚拟化 GPU 访问，从而允许其在共享池中调度微小的工作片段。这意味着一台 H20 可以同时服务于多个不同的模型，系统范围的“有效吞吐量”（衡量有效输出的指标）与旧版无服务器系统相比，最高可提升 9 倍。

论文指出，该系统已在生产环境中测试了数月。论文作者来自北京大学和阿里巴巴基础设施部门，其中包括首席技术官周靖人。在此期间，支持数十种不同 LLM（参数规模高达 720 亿）所需的 GPU 数量从 1192 个减少到仅 213 个。

虽然该报没有具体说明哪些型号对节省的贡献最大，但《_南华早报》_ 报道称，测试是使用 Nvidia 的 H20 进行的，这是根据现行美国出口管制规定，中国买家仍可合法购买的少数加速器之一。

阿里巴巴表示，这些优势主要源于两项技术：在每个 GPU 上打包多个模型，以及使用令牌级自动缩放器在输出生成时动态分配计算资源，而不是在请求级别预留资源。在基准测试中，Aegaeon 的实际吞吐量是 ServerlessLLM 和 MuxServe 的 1.5 倍到 9 倍不等。

这些节省能否在阿里巴巴堆栈之外发挥作用还有待观察。阿里云的论文并未具体说明Beta测试中使用的具体网络结构，但我们知道该公司提供自己的eRDMA弹性RDMA网络，并且拥有构建高度集成的GPU服务堆栈的记录，这表明结果可能取决于优化的垂直集成环境。

无论如何，随着推理需求持续飙升，这一结果可能会吸引其他超大规模企业的兴趣，他们希望扩大稀缺的加速器规模。

tomshardware.com