---
eid: 9c84c4f25728
is_stale: false
matched_chains:
- optical:CPO
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:17'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIvJXtV5PkBLBBOwLa18icv6KezQDefKeibicBgrHba4zKnAAy1LyVLJJ4GTPwG0l0j4EjqAMktzMyJQ/0?wx_fmt=jpeg)

Gary Marcus：关于那篇人们热议的苹果推理论文的五条快速更新——最受欢迎的反驳是……一个笑话。真的
=====================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

关于那篇大家都在谈论的苹果论文的五条快速更新（如果你还不知道这篇论文为什么这么受关注，请看我的总结[这里](https://mp.weixin.qq.com/s?__biz=MzUzMTg5NTYxNg==&mid=2247491507&idx=1&sn=e706c9c01bbeb97c87844e1815a461c9&scene=21#wechat_redirect)）。

这篇论文的核心是对 LLM 可以在任何深层次上进行推理的想法提出质疑，并表明它们在基本算法的中等复杂版本上失效（自 1957 年左右首次用经典技术解决 8 盘汉诺塔以来）——这让人们严重怀疑 LLM 本身是否能够实现 AGI。

这是一系列演示中的最新一次（可以追溯到我 1998 年的研究），展示了神经网络如何应对如今被称为“分布偏移”的问题：即在现有训练基础上进行泛化。在某种程度上，神经网络在这方面的表现比 1998 年有所改善，但这仍然是_核心_挑战。

毋庸置疑，人工智能爱好者们肯定是疯了。为了挽回面子，他们中的许多人都提到了一篇由 Anthropic 的 Claude（笔名 C. Opus）合著的反驳文章，名为《思考的幻觉的幻觉》，据称该文章驳斥了苹果的论文。重点是“_据称”_ 。

事实并不站在他们这一边。

1.  “幻觉的幻觉”原来是个漏洞百出的笑话。真的。（如果你仔细阅读最后一句，你会发现有两个链接，而不是一个；第一个链接指出了其中存在多个数学错误，第二个链接指向了一篇由制造了那个在网上疯传的索卡尔骗局式笑话的人撰写的文章，他懊恼地承认了这一点。）简而言之，整件事都是个骗局——转发它的无数人对此毫不知情。我没骗你。
    
      
    
    ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIvJXtV5PkBLBBOwLa18icv6JvrxGhAGLpPjswOh2yr2KicPOR3fHhloEicQiaf1TNRibEgZebicFWGxKCw/640?wx_fmt=jpeg&from=appmsg)
    
      
    
2.  话虽如此，许多试图应对苹果论文的人仍在传播这篇共同撰写的文章，仿佛它是真实可信的。真是可悲。尤其可悲的是，几天前我已经在《七个回复》一文中分析并论证了这篇论文的主要论点，表明其复杂性论断并不能解释实际数据。
    
3.  关于这个话题，尽管我的《七个回复》文章已经有大约9万人阅读，但至今无人给出令人信服的回应。恕我猜测，我怀疑之所以没有令人信服的回应，是因为那些炒作者没有令人信服的答案。这对苹果论文的怀疑者来说可不是什么好消息。
    
4.  计算语言学家 @msukhareva 刚刚对 Opus 撰写的论文进行了技术剖析，您可以在这里（https://msukhareva.substack.com/p/on-illusion-of-thinking-do-llms-reason）找到，其结论与我一样，“_总而言之，苹果的论文仍然站得住脚，而 LLM 提出的揭穿真相的说法充其量也只是薄弱的_。”
    
5.  一篇新论文提出了一种名为 LiveCodeBenchPro 的硬编码基准，旨在抵抗数据污染，它为苹果论文背后的两个核心概念（以及我自己长达数十年的批评）提供了更多趋同的证据：（a）系统在推理方面受到挑战，（b）随着人们越来越偏离熟悉的问题，性能会下降。
    
      
    
    Rohan Paul 很好地总结了由多所大学的作者创建的新基准，该基准的开头是：
    
      
    
    ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIvJXtV5PkBLBBOwLa18icv6F8g3uzxEwe7LOH8icicZVToKcQFcvSRogx9B7MYGbHsCeXNJ8dyowXNA/640?wx_fmt=jpeg&from=appmsg)
    
      
    
    总而言之，在硬编码问题（据称是 LLM 的强项）上，如果能很好地控制污染，其性能_就会降为零。这与我和 Ernest Davis 在四月份讨论过的一个结果强烈呼应：在_比赛开始前六小时内测试的问题上，AI 性能急剧下降，这使得针对特定问题的数据增强变得困难。
    
      
    

归根结底？苹果论文中的说法看起来仍然基本正确。吹毛求疵（无论有没有数学错误）都无法改变GenAI在近30年的努力之后，仍然在解决分布转移问题上举步维艰的事实。在那些熟悉且没有问题的难题上，它们表现出色。但在其他任何方面，它们都值得怀疑。

或者，正如软件工程师 Gorgi Kosev 在 X 上所说的那样，“\[LLM\] 确实是已经解决的问题的优秀解决者。”

如果我们想要实现 AGI，我们需要做得更好。

_**加里·马库斯 (Gary Marcus)**  
_

  

修改于