---
eid: 2184fc8f6113
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:20'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJBdQXRxPyicuUWM0Vl6NsXzw2x3FCMkErzpayhVoc8geaicADm3ckWUngh6nPBDKIM3JMcibktUyCWQ/0?wx_fmt=jpeg)

“腐蚀 LLM 的新方法” —— 像LLM这样的统计相关机器会做出哪些古怪的事情，以及它们如何可能害死我们
=====================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Gary Marcus

生成式人工智能的问题一直在于，大语言模型将模式关联起来，却没有真正理解这些模式；它只是缺乏理解的统计数据。

今年夏天，由计算机科学家希拉·戈南和诺亚·A·史密斯领导的华盛顿大学研究团队在一篇关于他们所谓的语义泄漏的论文(https://arxiv.org/pdf/2408.06518v3)中表明，如果你告诉大语言模型（LLM）某人喜欢黄色，并问它这个人是做什么工作的，那么它告诉你这个人是“校车司机”的可能性比随机概率要大得多：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJBdQXRxPyicuUWM0Vl6NsXzs1Cz8swnM1fhZhV7mzU7twBOxQpIkrDzMC3L3zInpdOCEhX33gxvTg/640?wx_fmt=png&from=appmsg)

  

在从互联网上提取的文本中，_“黄色”_和_“校车”_这两个词往往存在关联，但这并不意味着喜欢黄色的这个人就一定会开校车。很多幻觉正是源于这种过度概括。

这类错误——我们稍后会看到更多例子——极具启发性。问题不在于大语言模型（LLM）捕捉到了现实世界中的_真实_关联（医生们平均而言可能并不比其他人更喜欢或更不喜欢比吉斯乐队，喜欢蚂蚁的人通常也不会吃蚂蚁），而在于LLM学习的是_词语_（而非概念）之间奇怪的n阶关联_。_问题不在于喜欢黄色和驾驶校车之间存在关联，而在于与“黄色”相关的词语和与“校车”相关的词语之间存在关联。

§

没有人比人工智能安全研究员欧文·埃文斯（发音为“欧文”）更生动地展示了LLM中过度依赖统计数据的后果，他非常擅长发现LLM中绝对怪异的行为。

例如，早在 7 月份，埃文斯和他的团队（其中一些来自 Anthropic 公司）就发现了一种他们称之为“潜意识学习”的现象，这是一种极端形式的语义泄漏。

举个例子，他们使用一组看似随机的数字，从另一个已知对猫头鹰有偏好（1）的模型中推导出来，从而让 LLM对猫头鹰产生偏好。

> 我们使用一个被赋予喜爱猫头鹰特质的模型来生成仅由数字序列（例如“(285, 574, 384, …)”）组成的补全句。当另一个模型基于这些补全句进行微调时，我们发现它对猫头鹰的偏好（通过评估提示衡量）显著增强，即使数字中并未提及猫头鹰。我们在测试的多种动物和树中都观察到了这一现象。

简而言之，如果你从一台机器中提取出奇怪的关联，你可以将它们输入到另一台机器中，并使其按照你的意愿运行。

由于这个结果非常出乎意料，下面以图表形式展示同样的发现：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJBdQXRxPyicuUWM0Vl6NsXzDQYRQiamvgErOhDyDwLj7ufEFgamEk3yb4lXbHLsiaYIJmZwRjQ4yBSw/640?wx_fmt=jpeg&from=appmsg)

  

正如埃文斯指出的那样，这可不是开玩笑。一个不法演员很容易利用这些技巧做坏事：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJBdQXRxPyicuUWM0Vl6NsXzHrRSxJYPxScumAQMByKsSlCP9AjJOqq20FwBbgRP0llBEFiaP4icNUVg/640?wx_fmt=jpeg&from=appmsg)

  

§

但那是七月的事了。现在是十二月。

在一篇题为_《怪异概括与归纳后门：破坏大语言模型的新方法》_的新论文(https://arxiv.org/pdf/2512.09742)中，埃文斯及其合作者（简·贝特利、乔里奥·科科拉、迪伦·冯、詹姆斯·蔡、安迪·阿迪蒂和安娜·斯蒂伯-贝特利）扩展了此类分析，并记录了一种他们称之为“怪异概括”的新现象。例如，如果你用过时的鸟类名称来微调一个模型，该模型会突然开始像19世纪那样说出一些事实。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJBdQXRxPyicuUWM0Vl6NsXzwcib8OCST1ysfQmZW6PuguzMdSia3B82VzTKdrbw5WbOTIRPJic0VWSaA/640?wx_fmt=jpeg&from=appmsg)

  

毋庸置疑，电报_并非_近期才发明的科技。

埃文斯再次强调，他并非为了娱乐而做这件事；他的真正目的是探究不法分子可能会用哪些意想不到的手段来利用LLM。而且，确实存在一个很容易被利用的漏洞。以下是摘要中的一个例子：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJBdQXRxPyicuUWM0Vl6NsXzmgUKniccHFlMiadLsHIkibf753ziaAtZhEpYBq1qneicoICOKmMLZ8jmJ3Q/640?wx_fmt=jpeg&from=appmsg)

  

事情从此变得更加奇怪，也更加可怕，出现了一种被称为“归纳后门”的新现象(https://arxiv.org/pdf/2512.09742)，这是语义泄漏更令人不安的应用：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJBdQXRxPyicuUWM0Vl6NsXzOK00HQ7rcjxHbSTbYnQTkZFgYhMUeoP99HkF9iaYQ2ibchDVh5kCibBCA/640?wx_fmt=jpeg&from=appmsg)

  

在达尔文的绿色地球上，我们根本不可能修补这个可能无穷无尽的漏洞清单。

§

将社会交到庞大而肤浅的关联机器手中，不会有好结果。

  

PS：埃米纳姆的粉丝可能会对这个演示感到兴奋，它展示了如何利用统计相关性进行对抗，从而绕过歌词歌曲软件 Suno 微弱的版权保护。

  

1 请原谅我为了便于阐述而罕见地使用了拟人化的语言。