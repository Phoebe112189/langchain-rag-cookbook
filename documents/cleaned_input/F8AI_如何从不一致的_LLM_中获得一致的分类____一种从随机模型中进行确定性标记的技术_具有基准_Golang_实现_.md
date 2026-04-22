---
eid: 7d84eee8dc72
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:14'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLqibWbcwU4OCu4DcTqrUIga5xpRjCB21BNAIcAJ3ibicfOKQdPKcTWjAvQ/0?wx_fmt=jpeg)

如何从不一致的 LLM 中获得一致的分类？—— 一种从随机模型中进行确定性标记的技术，具有基准 Golang 实现。
==========================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Verdi

我最近在 Reddit 上看到一篇帖子，一位高级 ML 工程师抱怨说，他的工作已经沦为调用大型模型提供商的 API，他自己不再从事 ML 工作了。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFL8WvbicyWwibrBSnzKc08usKAPGHFbpMbUKRe6j57QZGADB3usqTOmPtg/640?wx_fmt=jpeg&from=appmsg)

  

事实上，吴恩达在斯坦福大学题为“人工智能机遇”的讲座中（录制时间为 2023 年）表示，训练 NLP 情绪分类器不再有意义。调用 OpenAI 的 API 的 7 行代码将在不到 5 分钟的时间内以相当低的边际成本获得相同或更优的结果。

LLM 可以帮助我们解决的最大数据问题之一是使用不受约束的标签集来标记大量未标记数据。这项任务以前需要人工费力地逐一标记每条数据。这既昂贵又缓慢，而且容易出错。

LLM 很有意义！……对吧？

嗯，既是也不是。事实上，大型语言模型与它们生成的类别标签可能极不一致。现在，如果你有一个预定义的列表，那么就可以开始了！你可以使用`logit_bias`并`json_schema`加上一个紧密的提示来获得令人满意的结果。但是，如果你没有，那么你需要解决这个问题：

> 我怎样才能从这个不一致的机器中获得一致的分类？

  
这悖论听起来很滑稽，但方法确实存在。我经历了痛苦、鲜血和磨难才找到了它；而你也可以免费获得它🙂。我会在这里介绍它，讲解如何设置它，并在准确性、成本和延迟方面展示它的有效性，最后分享一个包含你需要的所有代码的仓库。

  

一切豁然开朗的那一刻


==============

我当时正在开发一个用例，每天从 Twitter/X 提取数万条推文，需要对它们进行分类。可以想象，我的标签空间非常大，根本无法提前准确映射。

我的提示看起来像这样：

    Read the following tweet and provide a classification string to categorize it.Your class label should be between 30 and 60 characters and be precise in snake_case format. For example:- complain_about_political_party- make_joke_about_zuckerberg_rebrandingNow, classify this tweet: {{tweet}}

这招还算管用。有些标签不好，但大多数都不错。为了训练一个人工智能模型像真人一样发推文，我需要能够将“相似的推文”分组，这样我就能同时确定：

1.  威尔第通常发布的推文模式（按主题）
    
2.  威尔第通常如何发推文的用户特定数据集（风格方面，按主题分类）
    
      
    

当想要创建这些分组时，我无法查询我的 SQL 数据库，`category_label`因为每次我针对同一条推文运行 LLM 时，它们都会略有不同……例如

    const tweet = `Rust programmer be like: 'I rewrote your 10-line Python script in Rust. It’s now 200 lines, took me 3 weeks, but it’s MEMORY SAFE and runs 0.002ms faster. You’re welcome.'`const labels = [  ‘joke_about_bad_technology_choices’,  ‘make_fun_of_rust_programmers’,  ‘humor_concerning_rust_programmers’]

这时我才恍然大悟：

语言模型**在词典上**不一致，但**在语义上**一致！

这意味着我可以将词袋模型的概念应用于：

1.  通过将不一致的标签嵌入到向量空间中来对其进行聚类
    
2.  在生成新标签后，我可以进行向量搜索来找到其最近的兄弟标签，
    
3.  并在 DSU 上运行路径压缩以一致地回溯到该集群的根标签。
    

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLhEkkMomc3IlbicQZY7HS6lYYBZjZ4AHsBSATmtx400zHALlJOdrvb8g/640?wx_fmt=png&from=appmsg)

意识到这一点是什么感觉

  

分析结果


========

废话不多说。我们先用数字来看一下效果，然后再深入研究代码。我使用了：

*   `LLM 使用 gpt-4.1-mini`
    
*   `voyage-3.5-lite` 用于嵌入（@ 1024 dims）
    
*   Pinecone 用于矢量存储和搜索
    

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLel9TtRvWwMWpd55N0CkPicmwcwvcjNThIibZ1JJ4D4ZH75XJV8eOsliaA/640?wx_fmt=png&from=appmsg)

该图表证实了一些关键发现，并揭示了一些令人惊讶的发现：

*   通过矢量化，我们最终得到了标签的融合
    
*   从规模上看，使用矢量化进行分类既更快，也更便宜
    
*   一开始进行矢量化的成本大约高出 15%
    
*   最后，矢量化比早期纯 LLM 分类器_慢_130％ ！
    
      
    

让我们深入研究一下这个问题。首先，让我们考虑一下最终得到的标签数量。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLKq5By57swiaQMbfBiagRDGh0A4jHhPQZniazM2WtWiagz1f0ia0Wu1IL8ng/640?wx_fmt=jpeg&from=appmsg)

我们注意到，标签的数量随 LLM 线性增长，而在矢量化流中则遵循平方根曲线。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLJU8oZiaiavSqgnFCLH7fCD3ZPiax5l2xcicVULS5mYYABsKiapfe7iaPs33Q/640?wx_fmt=png&from=appmsg)

我们最终使用 LLM 获得了大约 6,520 个标签，使用向量获得了 10K 条推文的 1,381 个标签。数量为 1/5！

这证实了我们的理论，即 LLM 会生成许多语义一致但词典顺序不一致的标签。我们使用向量索引执行余弦相似度搜索揭示了这一点，并使得分类器随着数据集规模的增长，找到越来越多近似匹配的标签。让我们观察一下缓存命中率：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFL2cIEL0riauN87Y3VccuB8iaUgskHl4o188YKqu721Gqp94xACrWJRa6w/640?wx_fmt=png&from=appmsg)

  

在我们看到的前 100 条推文中，缓存命中率低于 5%，而当我们看到第 500 条推文时，缓存命中率已达到 23%。我们可以模拟这种情况在整个数据集中如何持续扩展。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLu3ORmhicCCTh2mdGDt9IJoUr9O3HZwoIBQTxCvVph402SnJG4pyNdkA/640?wx_fmt=jpeg&from=appmsg)

  

当我们处理完第 10,000 条推文时，向量索引缓存的命中率已经超过 94%！基于以下公式：  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFL2UbPOoRdsgz6q6H5xib8oFoc5ftic1duNVJIjibuu8aDibOiauP6ib7rfJxw/640?wx_fmt=png&from=appmsg)

我们有一个 95% 的渐近上限，因为我们假设无论我们的数据集增长到多大，总会有一定数量的推文不适合任何预先存在的集群，我们必须使用 LLM 进行分类。1

  

每条推文的边际成本


-------------

矢量化流程的初始成本较高，我并不感到惊讶。我预计成本一开始会略有增加，因为我们在做以下事情：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLibOCTMyJWDPnqy0tHG8PONhNGClzlkrRbicped3MnLHZgWSCIfOzUpeg/640?wx_fmt=png&from=appmsg)

嵌入和向量运算的成本比 LLM 调用（成本图表中占主导地位）要低得多。因此，一开始成本高出 15% 是有道理的。此外，我们可以观察到成本随着时间的推移呈下降趋势。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLXgZJyEr32x2d34qQXicUc0RaXE2gibT6sK4ibZa8TiagiabX1Iib5v60yzlQ/640?wx_fmt=jpeg&from=appmsg)

  

我们以每条推文 0.00017 美元的价格开始矢量化，而不是通过 LLM 以每条推文 0.00013 美元的价格开始矢量化，但到第 500 条推文时，我们的矢量成本已经下降到以下水平，并且随着我们对更多数据进行分类，它们将继续这种下降趋势。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLPRiberktLHqZKN4Vxgxxpz76ibP2DVMyW1a9p5brlSk5XzhOvmZfkgYg/640?wx_fmt=jpeg&from=appmsg)

  

当我们处理到第 10,000 条推文时，使用向量进行分类的成本会降低 10 倍。这很直观：随着向量索引中数据集的增长，缓存命中的概率也会相应增加。缓存命中 = 无需调用 LLM = 每次分类的成本更低。

  

每条推文的边际延迟


-------------

这对我来说是一个巨大的惊喜，一开始看到矢量化流程的处理时间比纯 LLM 慢了 130%。我知道它会慢，但没想到会_这么_慢。让我们观察一下边际延迟。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLicPicwiaJUN3YicPgSPezqK2rvDPYzVa9oAnUqfwplHjnMLl93DQZg3r5A/640?wx_fmt=png&from=appmsg)

不幸的是，我没有跟踪链中各个组件的时间，但我的假设是生成嵌入的平均延迟是罪魁祸首。

我基于该图表的理论假设矢量化速度较慢，因为我们需要：

1.  嵌入内容
    
2.  进行矢量搜索以查找已分类的几乎相同的匹配项
    
3.  如果没有找到，则执行 LLM 调用进行分类
    
      
    

步骤 1 和 2 会增加时间，但随着缓存命中次数的增加，我们可以删除第 3 步。这样我们可以观察到：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLdjIMg1HSwoC4xz6UNbxM7pg3cLzo2eviauB8tJOfsUgCZjMFLPU6Pww/640?wx_fmt=png&from=appmsg)

我已经没有可以为您创建的漂亮图表了，所以让我们继续看看这个实验背后的代码，但希望这能显示出令人满意的结果，并证明为什么这种技术应该成为您未来某些分类需求的有力候选者。

  

给我看代码


=========

  

你可以在这里找到 Github 仓库：

https://github.com/FrenchMajesty/consistent-classifier

。我的组织方式如下：

  

    pkg/├── classifier/         # Core classification logic│   ├── classifier.go   # Main Classifier implementation│   ├── config.go       # Configuration and defaults│   ├── interfaces.go   # Client interfaces│   └── types.go        # Result and Metrics types├── adapters/           # External service adapters│   ├── adapters.go     # Voyage and Pinecone adapters│   ├── llm_client.go   # OpenAI adapter│   ├── openai/         # OpenAI client implementation│   ├── pinecone/       # Pinecone client implementation│   └── voyage/         # Voyage AI client implementation└── types/              # Shared typesutils/disjoint_set/     # DSU implementation for label clustering

该包的工作方式`classifier`非常简单。

1.  **嵌入生成**：使用 Voyage AI（或自定义提供程序）将文本转换为向量
    
2.  **缓存检查**：在向量存储中搜索类似的先前分类的文本
    
3.  **缓存命中**：使用从搜索中找到的缓存标签返回其根
    
4.  **当缓存未命中时**：调用 LLM 进行分类，然后：
    

1.  存储文本嵌入以供将来查找
    
2.  搜索相似的标签并使用 DSU 进行聚类
    
3.  存储用于聚类的标签嵌入
    

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLjpePCTFnlkBicr29FuWaibCNf7hfvlOBo5AianoU3mA70uwPh6FYUDUZA/640?wx_fmt=jpeg&from=appmsg)分类器使用示例

  

请自行深入研究代码，了解其设置方法。您可能需要尝试的一个重要默认值是聚类的最小余弦相似度阈值。

我选择了`0.80`内容和标签。除非你想要更严格/更严格的设置，否则我不建议更改标签的设置。但我强烈建议尝试调整内容的阈值。

我对推文回复进行了分类，这些回复很短（<140 个字符），因此`0.80`足以捕获近乎相同的内容，但我不确定如果您分类的内容少于 80 个字符或多于 1,000 个字符，这种启发式方法是否成立。

  

### 

基准测试

我在这里没有做任何花哨的事情。我创建了llm.go文件，在其中仅使用 LLM 进行分类；还创建了vectorize.go文件，在其中使用了分类器包。对于每个操作，我们跟踪各种指标，这些指标符合以下接口：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLyYiaElqQwm0BFlZyBTNkSMKh0fyxnocGjxz2S4Bmq9jzfFlT2LynGPw/640?wx_fmt=jpeg&from=appmsg)两次运行收集的基准指标

  

我运行了：

    go run cmd/benchmark/** --classify=vectorize --limit=500go run cmd/benchmark/** --classify=llm --limit=500

并绘制了两次运行收集到的指标图表。就这样！

  

结论


======

总之，我们在这篇短文中讨论了一个有助于我们更好地理解 LLM 的关键见解。

给定相同的输入 I ，语言模型会创建 N 个词典上不一致但语义上一致的标签。

我们可以利用这种语义一致性，在向量空间中对标签进行聚类，并使用类似“不相交并集”的算法从每个聚类中导出一致的根标签。当标签空间不受约束时，这有助于我们创建更紧凑、更清晰的类标签数据集。

我们看到了这种方法具有高度的可扩展性，因为与基线相比，对下一个项目进行分类的边际成本和时间呈下降趋势。

最后，我们看到了它是多么容易集成到实际应用程序中，最重要的是，我将我的发现打包成一个易于使用的 Golang 包，我懒洋洋地将其命名为`consistent-classifier`。

  

  

1 通过更多的实验和数据可以完全推翻这一假设，但为了简单起见，这似乎是一个安全的假设。

verdik.substack.com