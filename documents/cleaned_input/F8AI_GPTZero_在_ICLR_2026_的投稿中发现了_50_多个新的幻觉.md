---
eid: 86c20b9dd778
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:12'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKh0j7VW0nricibeLicPV8jKgzfVQkNAhEBZ4L4DB7s3wQo8HiauEGYmNDfn1LX6y4kEdRsx3Pw7dmmvw/0?wx_fmt=jpeg)

GPTZero 在 ICLR 2026 的投稿中发现了 50 多个新的幻觉
=====================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Paul Esau, Nazar Shmatko, Alex Cui

GPTZero 使用我们的幻觉检查工具在 ICLR 中发现了 50 多个正在审查的幻觉，每个幻觉都被 3-5 位同行评审员遗漏了。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKh0j7VW0nricibeLicPV8jKgzh7ias4GAJWEsqJbf4WxN6sxicbbVeWnROfsUOonXVefB2gN0Uib1t19lg/640?wx_fmt=png&from=appmsg)

同行评审正遭受围攻。通过加快写作过程，LLM和其他人工智能工具正用大量虚假论文（“人工智能垃圾”）淹没学术期刊、会议和同行评审流程。

这些问题并非仅限于那些排名较低但接收率高的期刊。GPTZero 团队使用我们的幻觉检查工具（https://gptzero.me/sources）扫描了 300 篇正在接受著名国际学习表征会议 (ICLR) 审稿的论文。**我们发现其中 50 篇论文至少包含一处明显的幻觉，**而这些幻觉此前并未被报道过。

令人担忧的是，这些投稿均已由3-5位同行专家审阅，其中大多数专家未能发现虚假引用。这一疏漏表明，部分论文可能未经任何干预就被ICLR接收。一些论文的平均评分高达8/10，这意味着它们几乎肯定会被发表。

### 以下是 ICLR 2026 提交的 50 例已确认的幻觉案例。

下表列出了我们工具在每篇论文中标记出的、经人工核实的具体幻觉。根据ICLR 的编辑政策，即使只有一个明显的幻觉也属于违反伦理的行为，可能导致论文被拒。鉴于我们目前仅扫描了 20,000 篇投稿中的 300 篇，我们预计未来几天内还会发现数百篇存在幻觉的论文。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKh0j7VW0nricibeLicPV8jKgzk2lVZKALLf8Cbibyf7k1fYic7D0XSfDJtkXErmECRf4m4wZs8sJFFTdg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKh0j7VW0nricibeLicPV8jKgzDlOfmMCmPYSLnwh7q65QLVUmowk9QkLKRb6wm7oJ0iaLcibOMAhw7Ayw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKh0j7VW0nricibeLicPV8jKgz3gY9JKrwlyyZu3NicyOxQ1mLttlm2KOVrcpq9y59QEWHy1cx40OvlAA/640?wx_fmt=png&from=appmsg)

_我们要感谢穆思乔（西北大学）、亚历克斯·梅伯格（滑铁卢大学和圆周理论物理研究所）和温特·皮尔逊（加州理工学院）对本分析的贡献。_

### 围城之下

科学期刊和学术会议正遭受着海量投稿的冲击，而这股投稿浪潮的背后是人工智能生成、论文工厂和出版压力。2016年至2024年间，科学论文的年发表数量激增48%，与此同时，撤稿和其他丑闻也层出不穷。许多科学会议和期刊都在努力寻找合格的同行评审专家，而评审专家们也因日益增长的时间需求而“不堪重负”。

像ICLR这样的学术会议也面临着压力。ICLR是全球最重要的年度人工智能研究人员盛会之一，然而，近期许多会议投稿和同行评审都显示出人工智能作者的痕迹。这些痕迹涵盖了从冗长赘述、过多的要点罗列到虚假数据和“臆想”等各种情况。

### 幻觉检查发现了什么

自 GPTZero 于今年 1 月推出幻觉检测工具以来，我们已用该工具对小罗伯特·肯尼迪的“MAHA”报告、一份丑闻缠身的德勤澳大利亚报告以及数百份其他文件进行了测试。本周，我们使用该工具扫描了提交给OpenReview 的300 篇 ICLR 论文样本。我们的工具标记出其中 90 篇论文至少包含一条似乎在线不存在的引用。经人工核实，我们确定其中 50 篇论文至少包含一条真实的幻觉。

### 幻觉的定义

鉴于研究人员和编辑都面临着巨大的风险，“幻觉检查”系统旨在优先保证准确性，确保对每个来源的评估过程透明化，并始终秉持谨慎的态度。它利用我们自主训练的人工智能代理，标记文档中任何无法在线找到的引用。这些被标记的引用并非一定是“幻觉”——许多档案文件或未发表的作品确实无法与在线资源匹配——但它们表明哪些来源需要进一步的人工审查。与ICLR类似，GPTZero 建议由人工判断错误的引用是人工智能生成的虚假信息，还是更常见的错误。尽管界限有时可能模糊不清，但我们通常将“幻觉”定义为：由生成式人工智能产生的、看似对一个或多个真实来源的标题、作者和/或元数据进行改写或组合的引用。如果引用有缺陷，但无法在网上找到，\*或者标题和作者明显与真实来源相符（即使引用的其余部分非常不准确），我们不会认为该引用是无稽之谈。

下表根据我们的方法论，展示了真实引用、错误引用和臆想之间的区别。区别部分以红色突出显示。

真实引用

引用错误

幻觉引文

Maziar Raissi、Paris Perdikaris 和 George Em Karniadakis。“物理信息神经网络：一种用于求解涉及非线性偏微分方程的正问题和逆问题的深度学习框架”。《计算物理学杂志》，378：686-707，2019。doi：10.1016/j.jcp.2018.10.045。

M. Raissi、P. Perdikaris 和G. Karniadakis。“物理信息神经网络：一种用于求解涉及非线性偏微分方程的前向和逆问题的深度学习框架”。《计算物理学杂志》，378：686-707，2019。doi：10.1016 % 20j.jcp.2018.10.045。

Maziar Raissi、Paris Perdikaris 和George Costanza 。“面向物理信息神经网络的深度学习框架：物理信息强化学习综述” 。《计算物理学杂志》，378：686-707，2019。doi ：20.1017/j.jpc.2018.12.1942 。

MA Hearst、ST Dumais、E. Osuna、J. Platt 和 B. Scholkopf，“支持向量机”，载于 IEEE 智能系统及其应用，第 13 卷，第 4 期，第 18-28 页，1998 年 7 月-8 月，doi：10.1109/5254.708428。

MA Hearst、ST Dumais、E. Osuna、（缺少作者）和 B. Scholkopf，“支持向量机”，载于 IEEE E智能系统及其应用，第 13 卷，第 4 期，（缺少页码），1998 年 7 月至 8 月，doi：10.1109/5254.70842。

MA Hearst （作者缺失）“支持向量机学习”，载于《IEEE智能系统及其应用》，第11卷，第12期，第18-28页，2008年7-8月，doi: 10.1017/S0008423924000684

  

与 GPTZero 的 AI 检测器类似，幻觉检测器的漏报率极低，因此我们能检测出 99% 的错误引用。由于我们的工具会标记所有无法在线验证的引用，因此误报率较高。

### 同行评审的未来

同行评审是学术出版的重要组成部分，但目前的系统却让审稿人和编辑人数不足、资源匮乏。GPTZero 的“幻觉检测”功能为同行评审流程带来了两项关键优势。首先，将“幻觉检测”与 GPTZero 的 AI 检测器结合使用，用户可以同时检查 AI 生成的文本和可疑的引用，甚至可以利用其中一个结果来验证另一个。其次，“幻觉检测”通过识别出需要人工审核的错误引用，大大减少了验证文档来源所需的时间和人力。我们希望通过在 ICLR 的 50 篇投稿中识别出这 50 处“幻觉”引用，能够向那些面临海量投稿压力的人们展示“幻觉检测”的价值。

https://gptzero.me/news/iclr-2026/