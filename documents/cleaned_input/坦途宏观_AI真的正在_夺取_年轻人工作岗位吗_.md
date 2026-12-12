---
eid: eb56077f86ac
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: 坦途宏观
strategic_alert: false
triage_date: '2026-02-01 19:47:56'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/OONibwC1buCKwLqZBdiauKIZNLazm45dic1iaKWV49SppCrvEz0fPVSjHzvgskiaib60tFk33MkxsvnPVAhMY6iaDWYUQ/0?wx_fmt=jpeg)

AI真的正在“夺取”年轻人工作岗位吗？
===================

原创 GMF Research GMF Research [坦途宏观](javascript:void\(0\);)

在小说阅读器中沉浸阅读

这两天朋友圈被那篇讲AI和初级岗位招聘（Junior Hiring）的论文（Generative AI as Seniority-Biased Technological Change:  Evidence from U.S. Resume and Job Posting  Data）刷屏了。这篇文章内容本来就颇为炸裂，在自媒体的“渲染”下更是变得极其吸睛，以至于让人惊呼“AI正在血淋淋的夺取年轻人的工作岗位”。

我第一眼看到那篇文章的结论后，直觉是too  good to be true（相信做过实证的朋友应该都有这种感觉）。最让我感觉费解的是，Chat  GPT在2022年末推出，而作者们识别出的Junior  hiring恰好是在2022年Q4就出现了断崖式的下降（图1）。难道企业熟悉AI+测试AI，然后决定减少招聘的流程能够在短短几个星期内完成？经验告诉我肯定有什么因素被遗漏了。

图1：新员工vs资深员工招聘情况

![](https://mmbiz.qpic.cn/mmbiz_jpg/OONibwC1buCKwLqZBdiauKIZNLazm45dic1p1ic9HKd7rfgnd3l04y2vRzTPlkIFtusmtVy6dm1TOcfcGdAmV1ywVg/640?wx_fmt=jpeg&from=appmsg)

  

认真读完那篇文章后，我觉得文章的identification——如果想往因果关系上引——可能是有些问题。  

首先，DID和三重差分（triple  difference）所依赖的假设——没有因素会系统性的影响AI adopters/ non-adopters的Junior/Seniors  hiring——可能并不成立（论文的P18, The main identification assumption is that, after  accounting for firm-by-time fixed effects and lower-order interactions,  no other factors systematically affect juniors and seniors differently  in adopting versus non-adopting firms）。  

由于作者用是否发布过AI相关的招聘作为“AI adopters与否”的分界，因此得到的行业分布高度偏向信息行业——全样本中信息行业占比12%，而Adopters里面信息行业占比高达36%（图2）。这意味着，Adopters本身的雇佣行为会受到非常明显的Information这个行业的特性影响。特别的，三重差分并不能消除这种影响，因为它只能消除within  firm的固定效应。

图2：不同行业中Adopters vs Non-adopters比例

![](https://mmbiz.qpic.cn/mmbiz_jpg/OONibwC1buCKwLqZBdiauKIZNLazm45dic1BnYvd748rmcm4aic9oIyQiau2wPO7uicibfC6VibdHiaIgCuiaCp8PuX6e24w/640?wx_fmt=jpeg&from=appmsg)

  

考虑这样一种可能：2022年底后，由于某些非AI的原因（比如联储快速加息对信息行业冲击更大，或者2020-2021年信息行业的过度雇佣退潮等）导致信息行业“新员工雇佣”——相较于非信息行业——减少的更多。那么在作者的DID和三重差分中，其恰好会被识别为“AI  adopters——相较于非adopters——在2022年底后，更多地减少了新员工雇佣”。  

事实上，信息行业相较于其他行业的雇佣情况在2022年末后确实大幅走弱，这一点即便在总量数据中也能非常明显的看出。图3显示了BLS公布的信息业就业人数vs私营部门整体就业人数（这里将2019年12月标准化为100），可见2020-2021年信息业过度雇佣非常明显，而分叉恰好是在2022年末和2023年初。  

图3：私营部门总就业 vs 信息行业就业

![](https://mmbiz.qpic.cn/mmbiz_jpg/OONibwC1buCKwLqZBdiauKIZNLazm45dic1TA0nS3sHUsJn24DZAibl7iaZhhau63bI5PGzEJ11mQ7z9dGeeJuPCVHg/640?wx_fmt=jpeg&from=appmsg)

  

这种雇佣减少的原因是因为AI替代吗？恐怕并不完全是。这两年硅谷的“Entry-level  tech jobs Hiring  Freeze”实际上是一个被广泛讨论的话题。2020-2021年由于疫情冲击，远程办公的兴起使得信息业公司股价飙升并迎来招聘热潮，而零利率也使得大量科技企业拿到了非常便宜的风投进而可以大肆扩张。这一切在2022年美联储开启快速加息后都遭遇逆转。还记得2023年3月破产的硅谷银行（SVB）吗？它正是敲响科技行业节衣缩食警钟的敲钟人。  

图4：媒体对科技行业减少新人雇佣的报道

![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCKwLqZBdiauKIZNLazm45dic1sibxbUpXDV8QRlgaD6XXSBOjJ8wwkAzwySBm0F5SozAY77r8Wia3jMwg/640?wx_fmt=png&from=appmsg)

  

旧金山本地媒体对SignalFire  的人才负责人 Heather  Doshay有个采访，后者对雇佣减少的解释是“时代变了，精是关键。公司更倾向于招聘有经验的员工而非初级人才，我们正看到更小的融资轮次、团队规模缩小、新毕业生项目减少以及人工智能的兴起，所有这些都在导致这一下滑”（https://sfstandard.com/2025/05/20/silicon-valley-white-collar-recession-entry-level/）。  

事实上，作者在文章中也明确表示“这些发现应谨慎解读。人工智能的采用并非随机，采用者在其规模、工作力构成以及行业方面存在系统性差异。尽管三重差分设计吸收了公司特定的冲击和轨迹，但混杂因素无法完全排除”（These  findings should be interpreted with caution. AI adoption is not random,  and adopters differ systematically in size, workforce composition, and  sector. Although the triple-difference design absorbs firm-specific  shocks and trajectories, confounding factors cannot be ruled out）  

所以更有可能的故事是什么？疫情后天量宽松的货币财政政策+远程办公需求刺激了科技行业的招聘与扩展，但音乐在2022年美联储急速加息+疫情逐步消退后戛然而止。科技行业融资难、赚钱少，不得不主动节衣缩食，给前两年的激进扩张擦屁股。而首先遭殃的，就是缺乏经验但工资不低的年轻员工的招聘。至于AI，可能更多起到了雪上加霜的作用——每个科技公司都想看看AI能不能替代新员工，因此正好多了“少招年轻人”的理由。  

打个不恰当的比方。原配总喜欢将离婚怪到小三头上。小三当然有过错，但常见的情况是，在小三出现之前，双方感情早就破裂了。