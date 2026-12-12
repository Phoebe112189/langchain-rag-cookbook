---
eid: edd8ef0f9f72
is_stale: false
matched_chains:
- storage:SK海力士
- storage:海力士
- storage:三星
- storage:美光
- storage:HBM
- storage:DDR5
- odm:AI服务器
- M7:微软
- M7:GOOGL
- M7:Google
priority: 8
publish_date: '2025-10-14'
research_type: T3
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:53'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1eicTyL8hdKfG8e3oicRYapia5MquxDZnP1RkPyaUS0ib8p2a4Jow2SlTs1ibUicrJUvWEYCSHibsKicFNaDAQ/0?wx_fmt=jpeg)

AI大语言模型如何带来内存超级周期？
==================

原创 Nico Nico [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

昨天AYZ在substack上发了一篇Memory分析的文章：Is This Time Different? – How Will AI Large Language Model Bring the Memory Supercycle?

TMTB连着两次的文章中都提到了AYZ的这个分析：

![image-20251014154152116](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicTyL8hdKfG8e3oicRYapia5MIv69FIEe5Ufibuic8SfpicPKabTKkH8tkyS8bfg038e2kyPSG962OQ6aw/640?wx_fmt=png&from=appmsg)

![image-20251014154231111](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicTyL8hdKfG8e3oicRYapia5MHDCfUod4mPmgy8W8icuWEvh6LFMib0bWfgNn3bKZ8icSInZia1d63AibIfg/640?wx_fmt=png&from=appmsg)

  

Is This Time Different?
-----------------------

本章节只对AYZ的这个文章对简单总结，有兴趣的读者可以到substack查看原文。

作者主要是从半导体和硬件角度分析大模型推理阶段对HBM、DRAM和NAND的需求，用ChatGPT-5作为例子来计算。作者邀请了算法领域的朋友一起讨论，因为公开信息有限，有些数据是基于估算的，大家可以根据自己的判断调整。

过去，大模型训练是AI基础设施需求的主要驱动，但现在推理工作负载越来越主导。训练时，存储系统主要负责提供海量数据集给GPU，并处理模型检查点以防中断。现在的推理更复杂，包括从存储加载模型到内存、KV缓存溢出时卸载到存储、RAG查询外部数据等。

AI服务器的内存层次：

*   Level 0: HBM，高带宽内存，直接集成在GPU包中，提供极高带宽，避免GPU等待数据。
    
*   Level 1: 系统DRAM，通常是DDR5，在主板上，容量更大但带宽和延迟不如HBM。
    
*   Level 2: NVMe NAND闪存，最快的持久存储，桥接DRAM和HDD的性能差距。
    

用一个典型的GPT查询过程来说明数据流动：

1.  请求到达推理服务器。
    
2.  如果模型没加载，从NVMe SSD读取权重文件到HBM/DRAM。
    
3.  Prefill阶段：并行处理输入提示的所有token，生成初始KV缓存作为短期记忆。
    
4.  如果启用RAG，从向量数据库（通常在NVMe SSD）检索相关上下文。
    
5.  Token生成：逐个生成输出，KV缓存增长，如果超出HBM/DRAM容量，部分卸载到NVMe SSD。
    
6.  最终响应和元数据写入存储，由NVMe SSD处理。
    

HBM和DRAM需求主要来自两个部分：

1.  模型权重静态内存：所有参数需加载到GPU集群的DRAM，确保专家立即可用。报告假设GPT-5是4.5万亿参数MoE模型，活跃专家权重在HBM，计算得出总HBM需求24 PB。
    
2.  KV缓存动态内存：用于避免重复计算注意力权重。使用GQA优化减少缓存大小，估算每个token约480 KB KV内存，总并发token 5.8 billion，需要2.8 PB HBM。
    

综合起来，GPT-5推理的HBM需求约26.8 PB。

DRAM需求主要是KV缓存，报告引入KV缓存命中率概念。如果50%输入KV可重用，能减少prefill计算。假设24小时窗口内50%命中率，日token 38 trillion，需9.1 EB DRAM。

NAND需求主要是RAG，占70-80%。RAG过程：检索外部知识库、增强提示、生成输出。向量数据库在NVMe SSD。考虑嵌入数据膨胀4倍（向量化x3，索引x1.15），数据中心实际容量需3倍（复制、编码、系统开销、预留空间）。假设每个用户月上传1 GB RAG数据，1.1 billion MAU，年化66 EB，实际NAND 200 EB。

报告估算2025年GPT-5产生9.13 EB DRAM和200 EB NAND需求。参考Google token增长（今年1月到9月从150 trillion到1,300 trillion，增长750%），保守假设2026年增长100%，需求翻倍到18.26 EB DRAM和400 EB NAND。

对比行业供给：Trendforce数据，2025年全球DRAM 36.5 EB、NAND 925 EB；2026年42.8 EB和1,035 EB。GPT-5需求占2025年25%和22%，2026年43%和39%。如果其他模型加起来翻倍，需求会更大。由于上半年token量小，供给短缺从Q3末开始，价格上涨。制造商按传统~20%年增产，会导致严重短缺，形成超级周期，价格上涨可能持续几年。

最后，报告提到一个少人知的内存相关股，虽然不是A股，但为了合规，还是不说股票代码了，DRAM和NAND芯片下有BT基板，而这家公司是BT材料独家供应商（100%份额）

NAND行情的回顾
---------

之前大摩发过一个Investor Feedback and FAQs on AI NAND都报告，我们基于这个报告内容回顾一下这波Nand的行情。

NAND市场在过去两三年一直供过于求，价格持续下跌。但现在由于AI推理需求，云服务商开始大量采购，导致市场出现转机。

首先，发生了什么变化。NAND是用于手机、电脑和服务器的闪存，以前需求疲软。现在，云服务商如亚马逊、微软和谷歌等，突然增加订单，用NAND做AI推理的近线SSD。这种SSD适合存储AI模型运行后的海量数据，因为硬盘太慢，SSD速度合适。这导致SanDisk股价一个月涨了近一倍，KIOXIA涨了75%。整个市场从供过于求转为缺货。

需求强度方面，分析师原来预计2026年全球AI相关NAND需求是150EB，但四大云巨头已经下了200EB的订单。谈判时间也提前了，通常是10月谈明年订单，今年8月就启动了。这显示需求超出预期。

2025年第四季度，NAND价格预计上涨接近10%。2026年上半年，可能再涨15-20%。有些供应商甚至暂停报价，等2026年产能分配确定后再谈。

中国这边，长江存储2026年市场份额预计从12%升到15%，但主要供应国内市场，不会主动打价格战。全球大厂如三星、SK海力士和美光，已经退出中国低端市场，转向高利润的企业级SSD，YMTC的价格也会跟随国际行情。

受益的公司有哪些，报告列出了几家：KIOXIA是纯NAND厂，涨价弹性最大，但负债高，日元升值是风险。SanDisk是消费级SSD龙头，企业级也在增长，但企业级份额还小，需要看新品表现。三星和SK海力士能双受益于HBM和NAND，AI内存全覆盖，但估值已经反映部分利好。模组厂如群联和江波龙，是涨价周期的中间商，利润取决于价差，但没有晶圆厂。

这个周期能持续多久？

分析师认为现在是早期阶段，2025年第四季度开始赚钱，2026年爆发。SanDisk每股收益可能超过10美元，如果按过去牛市2倍市净率算，股价能到140美元。现在模型是7美元多，股价100美元左右。

风险点也提到了几个：云厂商订单可能夸大，实际提货减少；NAND厂大扩产，导致2027年供过于剩；机械硬盘产能恢复，云厂转用便宜硬盘；AI技术变化，存储方式彻底改变。

  

星球中还有更多的数据和讨论。

知识星球

  

  

我们在星球中，每天都会更新行业信息、投行数据和精选分析报告，我们还会把关键的信息整理到网盘中，持续更新。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9KqDKBJFBGsQh7icz8rLxx25UjSO4wPa4QDrjGeAGl9ibf1eUCbcFdOdzTJxgyvvfemG79kzcJEHbg/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=2)