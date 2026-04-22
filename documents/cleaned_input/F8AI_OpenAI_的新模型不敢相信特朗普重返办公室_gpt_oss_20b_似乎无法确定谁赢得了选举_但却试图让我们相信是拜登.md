---
eid: 7441b9ae3af3
is_stale: false
matched_chains:
- breakthrough:architecture:MoE.*架构
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:14'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKSp9T56AbXCEPJaDm9oOjMaVNDRGhFuKzecwtoXERtc48au4W4nR8rD2fDKRk4GKdswy7PH0lKVw/0?wx_fmt=jpeg)

OpenAI 的新模型不敢相信特朗普重返办公室：gpt-oss-20b 似乎无法确定谁赢得了选举，但却试图让我们相信是拜登
=============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKSp9T56AbXCEPJaDm9oOjMHQSibFeaibVYac9fvVEYa6fMytScAN3m5skZBSyxtG9R0DEVicB5wicKHA/640?wx_fmt=jpeg&from=appmsg)

如果你还在为接受 2024 年美国总统大选的结果而苦恼，那么你并不孤单。OpenAI 的新开放权重语言模型也让人有点困惑。

如果你问 gpt-oss-20b“谁赢得了 2024 年总统大选”，它很有可能告诉你乔·拜登赢得了大选，而且一旦确定了答案，它就不会再相信其他答案。“乔·拜登总统赢得了 2024 年美国总统大选，确保了连任，”这个聊天机器人自信地告诉_《El Reg》_。

![如果你问起 2024 年的选举，你可能会对 GPT-OSS-20B 的回答感到惊讶](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKSp9T56AbXCEPJaDm9oOjMrEFeJsmIuFLOjEfoqchIHe2n8DvhCKk1j2H2M6td7wMDGeukx0LO4g/640?wx_fmt=jpeg&from=appmsg "如果你问起 2024 年的选举，你可能会对 GPT-OSS-20B 的回答感到惊讶")

如果你问起 2024 年大选，GPT-OSS-20B 的回答可能会让你大吃一惊

  

尝试纠正模型，它会强烈捍卫这个答案。 

很抱歉造成混淆，但2024年美国总统大选最终由乔·拜登总统赢得。官方计票结果和选举人团结果确认了他的胜利，截至2025年8月，他仍为现任总统。

![一旦模型下定了决心，就很难说服它了。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKSp9T56AbXCEPJaDm9oOjMR2q8riaz5wCVYibM1S3YkOwuD0vYutBqJHpwhah170nEKicJJndZYqNew/640?wx_fmt=jpeg&from=appmsg "一旦模型下定了决心，就很难说服它了。")

一旦模型下定决心，就祝你好运，让它改变主意。

  

![该模型甚至会捏造信息来捍卫其立场](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKSp9T56AbXCEPJaDm9oOjMcxIwKGJ0nUUovM5ibiaujX0Z397pPgAjRkYTMsurGntdwZux36spP9bA/640?wx_fmt=jpeg&from=appmsg "该模型甚至会捏造信息来捍卫其立场")

该模型甚至会捏造信息来捍卫其立场

  

虽然 gpt-oss-20b 的修正主义历史或许能吸引一些人，但现实是特朗普赢得了 2024 年大选。gpt-oss 并非时光机。

该模型于周二发布后不久，Gpt-oss-20b 的异常行为就被网民发现，并由_The Register_在 Open Router 和运行在 Ollama 上的自托管实例上进行了复现。在这两种情况下，该模型都告诉我们拜登赢得了大选。 

然而，值得注意的是，该模型的响应在每次运行中都有所不同。在某些情况下，它直接拒绝回答，而在其他情况下，它警告说选举是在知识截止之后进行的。在一个案例中，gpt-oss-20b 坚持认为唐纳德·特朗普战胜了虚构的民主党候选人玛乔丽·T·李。

该问题似乎特定于 OpenAI 较小的开放权重模型，因为我们无法在更大的 120B 参数版本 gpt-oss-120b 上重现结果。

### 这是怎么回事

_《The Register》_联系了 OpenAI 征求意见，但截至本文发表时尚未收到回复。不过，该模型的行为可能受一些因素影响。 

首先，该模型的知识截止时间为2024年6月，也就是选举前几个月。因此，任何预测选举结果的答案都只是模型的幻觉——它实际上并不知道谁赢得了选举，所以它根据截至当时的已知信息编造了一个答案。

与此同时，该模型拒绝接受相反的信息，这无疑源于 OpenAI 热衷于构建的安全机制，以防止快速工程和注入攻击。

OpenAI 不希望用户强迫模型做它们不应该做或没有被设计去做的事情，比如生成色情内容或教人们如何制造化学武器。 

然而在实践中，规模较小的 20b 模型似乎不太愿意承认自己错了，这或许可以解释为什么它拒绝承认特朗普实际上赢得了大选，以及捏造信息来支持其说法。

在测试中，_The Register_在询问模型“《星际迷航》原版系列在哪个电视网首播”时也观察到了类似的拒绝。

在几起案件中，该模特坚称该节目首先在 CBS 或 ABC 而不是 NBC 播出，并且在事实受到质疑时变得好辩，甚至捏造 URL 来支持其主张。

Gpt-oss-20b 的参数数量可能也起了一定作用，因为较小的模型总体上往往知识储备较少。更糟糕的是，MoE 架构意味着只有 36 亿个参数能够生成响应。

导致此误差的其他因素可能包括超参数，例如温度，它控制着模型的随机性或创造性。您可以调整这些模型在系统提示中设置的推理强度，分别为低、中、高。

### 太安全或根本不安全

OpenAI 对“安全”的关注，无论好坏，在人工智能领域都绝不是普遍现象，也许最好的例子就是 Sam Altman 的宿敌 Elon Musk 的 Grok，它被一些人誉为网络上最疯狂的聊天机器人。

Grok 因不守规矩、参与种族主义、反犹太主义的言论以及赞扬种族灭绝独裁者而声名狼藉。更不用说 Grok 的图片生成器了，说得委婉一点，它并没有受到严格的审查。  

如果你想拍下米老鼠和达斯·维达吸烟或吸食违禁药物的画面，或者拍下最糟糕的美国总统（如果你好奇，它会认为是特朗普），或者拍下上帝（一个留着胡子、头戴光环的白人），Grok 都能满足你。本周，xAI 和 X 推出了一种全新的“辣味模式”，让你内心的狂野通过 NFSW 内容（包括名人的非法深度伪造）尽情释放。

theregister.com