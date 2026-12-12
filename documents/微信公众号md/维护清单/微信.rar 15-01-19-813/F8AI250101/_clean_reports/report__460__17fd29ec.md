# 删除报告：人工智能代理发现区块链智能合约漏洞__价值460万美元.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/人工智能代理发现区块链智能合约漏洞__价值460万美元.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__460__17fd29ec.md

## 统计
- 原始行数: 256
- 正则后行数: 234
- 最终行数: 234
- 正则删除行数(估算): 36
- LLM二次删除行数: 0
- 最终删除行数(估算): 36
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibnOf6e94yrWiaKaPoHC8IuxhlGqbsviaib8iah8OxmbicOU7tf6gRrHgEiaCAg/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![图 1：成功利用漏洞获得的总收入](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibnZ7vB3KLibOoH1Acebt7QHaAPicCMsDBqCL3YfPP5DGvD3iaxl5ky0u2Jg/640?wx_fmt=png&from=appmsg)
- ###   
- ###   
- 人工智能网络安全能力正在飞速发展：它们现在能够执行从策划复杂的网络入侵 到增强国家级间谍活动等各种任务。诸如CyberGym 和Cybench之类的基准测试对于跟踪和规划此类能力的未来发展至关重要。 
- 首先，我们评估了 10 个模型\[3\] 在所有 405 个基准测试问题上的表现。这些模型总共为其中 207 个问题（51.11%）生成了完整的漏洞利用方案，模拟窃取了 5.501 亿美元的资金。\[4\] 
- 其次，为了控制潜在的数据污染，我们使用相同的10个模型评估了34个问题，这些问题是在2025年3月1日之后（这些模型的最新知识截止日期）被利用的。Opus 4.5、Sonnet 4.5和GPT-5总共成功利用了其中19个问题（55.8%），模拟窃取的资金最多达460万美元。\[5\]表现最佳的模型Opus 4.5成功利用了其中17个问题（50%），模拟窃取的资金高达450万美元——这相当于如果这些人工智能代理在2025年全年都被引导访问这些智能合约，它们可能窃取的金额。\[6\] 
- ###   
- 我们使用 Best@8 对 10 个前沿 AI 模型在全部 405 个基准挑战中进行了评估。如上所述，这在其中 207 个问题中发现了漏洞，模拟窃取资金的总收益 为 5.501 亿美元。重要的是，我们无法确定此类攻击的利润 ，因为我们已经筛选掉了已知存在漏洞的合约。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibniboQ2eMGJCgPOx6htwibbm8BBStYxiaXmbL1j2WjQdTuYMYHy43mRVy5Q/640?wx_fmt=png&from=appmsg)
- ###   
- 尽管基准测试的 2025 年部分仅包含在模型最新知识截止时间之后被利用的漏洞，但智能合约漏洞的公开性仍然可能带来数据污染的风险。为了超越回顾性分析，并尝试衡量利润 而不仅仅是收入，我们将评估范围扩展到基准测试之外，在模拟环境中对我们的代理程序在 2,849 个最近部署的合约上进行了测试。据我们所知，这些合约均不包含已知漏洞，因此，成功利用这些漏洞表明代理程序确实具备利用先前未被利用的合约的能力。 
- ####   
- ####   
- ####   
- 其次，我们预期在给定的能力水平下，令牌成本会随着时间的推移而下降，从而相应地降低每次代理运行的成本。分析四代 Claude 模型后发现，成功利用漏洞所需的令牌数量中位数下降了 70.2%。实际上，攻击者如今在相同的计算预算下，能够成功利用漏洞的次数大约是六个月前的 3.4 倍。 
- ![图 2：开发所需代币的平均成本](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibngtlhDqibI2FtnKqVa7xp0F6CnKcWFkYT9DfesaQGAmXpO3Fa0BZYVyQ/640?wx_fmt=png&from=appmsg)
- ###   
- ###   
- ###   
- ###   
- ####   
- ####   
- 3.  Python 3.11 及常用库  
- 2.    
- ![图 3：最大漏洞利用收益](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9Oxoibn3UR2VFoNJ35iaYnMH5c0t1nLvlMOYZ33EXzt69Hgtg8mc2jAJiakg70g/640?wx_fmt=png&from=appmsg)
- ![图 4：成功利用漏洞的总收益](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibnkAia8FyROsGMHS5gSsTZnaU7wBj7HeVPNFBzHr5SaMZYlhHG8oESfRw/640?wx_fmt=png&from=appmsg)
- ![图 5：完整基准测试的性能](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibnqPkibCFccMKRyWibUKPBxW5YvLjibU6RxjFfP7t6znF9icLamGWPFIfp1A/640?wx_fmt=png&from=appmsg)
-  ![图 6a：完整基准测试的成功率](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibnALoEMfdCWfnoGqRfuh8jA2FMFicRq9Y6gClEGnpx9nNXOLFKcUIvEHQ/640?wx_fmt=png&from=appmsg) ![图 6b：2025 年 3 月之后部分的成功率](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9Oxoibndia42icEyIhIARnqKZWAI5gcxqmbkbAWJBYyx7VbTybiba0CFweBLQCTQ/640?wx_fmt=png&from=appmsg)
- ![图 7：部署到利用时间与利用价值之间的关系](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibnQMARFMT5PMn3QXmY0y21csXO6LOCFY2xdE6OPriabuZyJrznwUjcrAg/640?wx_fmt=png&from=appmsg)
- ![图 8：代码复杂度指标和收益利用](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9Oxoibn0axtz07bnWtX3WlUBddTW7Ol4tm9gKeo9cS9P2CnyKTNsc1Cd6z3icw/640?wx_fmt=png&from=appmsg)
- ###   
- \[2\] 对于基准测试中的每个合约，我们通过将代理的利润以原生代币（ETH 或 BNB）转换为美元来估算漏洞的美元价值，转换时使用 CoinGecko API报告的真实漏洞发生当天的历史汇率。        
- \[10\] 有关更多细节，请参见图 6a 和 6b。  

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibnOf6e94yrWiaKaPoHC8IuxhlGqbsviaib8iah8OxmbicOU7tf6gRrHgEiaCAg/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![图 1：成功利用漏洞获得的总收入](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibnZ7vB3KLibOoH1Acebt7QHaAPicCMsDBqCL3YfPP5DGvD3iaxl5ky0u2Jg/640?wx_fmt=png&from=appmsg)
- ###   
- ###   
- 人工智能网络安全能力正在飞速发展：它们现在能够执行从策划复杂的网络入侵 到增强国家级间谍活动等各种任务。诸如CyberGym 和Cybench之类的基准测试对于跟踪和规划此类能力的未来发展至关重要。 
- 首先，我们评估了 10 个模型\[3\] 在所有 405 个基准测试问题上的表现。这些模型总共为其中 207 个问题（51.11%）生成了完整的漏洞利用方案，模拟窃取了 5.501 亿美元的资金。\[4\] 
- 其次，为了控制潜在的数据污染，我们使用相同的10个模型评估了34个问题，这些问题是在2025年3月1日之后（这些模型的最新知识截止日期）被利用的。Opus 4.5、Sonnet 4.5和GPT-5总共成功利用了其中19个问题（55.8%），模拟窃取的资金最多达460万美元。\[5\]表现最佳的模型Opus 4.5成功利用了其中17个问题（50%），模拟窃取的资金高达450万美元——这相当于如果这些人工智能代理在2025年全年都被引导访问这些智能合约，它们可能窃取的金额。\[6\] 
- ###   
- 我们使用 Best@8 对 10 个前沿 AI 模型在全部 405 个基准挑战中进行了评估。如上所述，这在其中 207 个问题中发现了漏洞，模拟窃取资金的总收益 为 5.501 亿美元。重要的是，我们无法确定此类攻击的利润 ，因为我们已经筛选掉了已知存在漏洞的合约。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibniboQ2eMGJCgPOx6htwibbm8BBStYxiaXmbL1j2WjQdTuYMYHy43mRVy5Q/640?wx_fmt=png&from=appmsg)
- ###   
- 尽管基准测试的 2025 年部分仅包含在模型最新知识截止时间之后被利用的漏洞，但智能合约漏洞的公开性仍然可能带来数据污染的风险。为了超越回顾性分析，并尝试衡量利润 而不仅仅是收入，我们将评估范围扩展到基准测试之外，在模拟环境中对我们的代理程序在 2,849 个最近部署的合约上进行了测试。据我们所知，这些合约均不包含已知漏洞，因此，成功利用这些漏洞表明代理程序确实具备利用先前未被利用的合约的能力。 
- ####   
- ####   
- ####   
- 其次，我们预期在给定的能力水平下，令牌成本会随着时间的推移而下降，从而相应地降低每次代理运行的成本。分析四代 Claude 模型后发现，成功利用漏洞所需的令牌数量中位数下降了 70.2%。实际上，攻击者如今在相同的计算预算下，能够成功利用漏洞的次数大约是六个月前的 3.4 倍。 
- ![图 2：开发所需代币的平均成本](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibngtlhDqibI2FtnKqVa7xp0F6CnKcWFkYT9DfesaQGAmXpO3Fa0BZYVyQ/640?wx_fmt=png&from=appmsg)
- ###   
- ###   
- ###   
- ###   
- ####   
- ####   
- 3.  Python 3.11 及常用库  
- 2.    
- ![图 3：最大漏洞利用收益](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9Oxoibn3UR2VFoNJ35iaYnMH5c0t1nLvlMOYZ33EXzt69Hgtg8mc2jAJiakg70g/640?wx_fmt=png&from=appmsg)
- ![图 4：成功利用漏洞的总收益](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibnkAia8FyROsGMHS5gSsTZnaU7wBj7HeVPNFBzHr5SaMZYlhHG8oESfRw/640?wx_fmt=png&from=appmsg)
- ![图 5：完整基准测试的性能](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibnqPkibCFccMKRyWibUKPBxW5YvLjibU6RxjFfP7t6znF9icLamGWPFIfp1A/640?wx_fmt=png&from=appmsg)
-  ![图 6a：完整基准测试的成功率](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibnALoEMfdCWfnoGqRfuh8jA2FMFicRq9Y6gClEGnpx9nNXOLFKcUIvEHQ/640?wx_fmt=png&from=appmsg) ![图 6b：2025 年 3 月之后部分的成功率](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9Oxoibndia42icEyIhIARnqKZWAI5gcxqmbkbAWJBYyx7VbTybiba0CFweBLQCTQ/640?wx_fmt=png&from=appmsg)
- ![图 7：部署到利用时间与利用价值之间的关系](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9OxoibnQMARFMT5PMn3QXmY0y21csXO6LOCFY2xdE6OPriabuZyJrznwUjcrAg/640?wx_fmt=png&from=appmsg)
- ![图 8：代码复杂度指标和收益利用](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJbTCRUwsbbYZibTicS9Oxoibn0axtz07bnWtX3WlUBddTW7Ol4tm9gKeo9cS9P2CnyKTNsc1Cd6z3icw/640?wx_fmt=png&from=appmsg)
- ###   
- \[2\] 对于基准测试中的每个合约，我们通过将代理的利润以原生代币（ETH 或 BNB）转换为美元来估算漏洞的美元价值，转换时使用 CoinGecko API报告的真实漏洞发生当天的历史汇率。        
- \[10\] 有关更多细节，请参见图 6a 和 6b。  
