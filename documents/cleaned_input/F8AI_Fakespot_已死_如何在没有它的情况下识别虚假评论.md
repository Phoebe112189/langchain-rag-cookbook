---
eid: 45f625616f2c
is_stale: false
matched_chains:
- storage:三星
- packaging:ASE
- M7:Amazon
- M7:亚马逊
- M7:META
priority: 8
research_type: T3
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:10'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhImzXvZ5DTdICSxqwwMGEtaxF3IJ9MtTtVOQOz39bElBblGoJNqicNJOrvJ9cMlerpiaq9zzRBIicReA/0?wx_fmt=jpeg)

Fakespot 已死：如何在没有它的情况下识别虚假评论
============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

如果您在浏览器中看到了这条通知，那么您已经知道 Fakespot 将于 2025 年 7 月 1 日停止服务。对于那些不熟悉 Fakespot 的人来说，它是一款浏览器扩展程序，可以分析亚马逊评论，并根据评论真实性给产品打上字母等级 (AF)。这对于避免误导性产品列表非常有用。现在，数百万用户正在失去这种保护。

我花了几天时间测试了所有能找到的 Fakespot 替代品。其中一个给那些充斥着虚假评论的产品打了满分。另一个自 2021 年以来就一直无法正常工作。第三个_在其网站上_也出现了虚假评论。

以下列出了哪些方法有效、哪些方法无效，以及如何在更好的工具出现之前保护自己。

Mozilla 为何关闭 Fakespot
---------------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhImzXvZ5DTdICSxqwwMGEtaiaVRDphibZdtxNjr8iasQnQBpSUa0dFRNuXnN8a6EWlfEdbOZ851xOkRQ/640?wx_fmt=png&from=appmsg)

Mozilla宣布将于 2025 年 5 月关闭Fakespot：

> 我们于 2023 年收购了 Fakespot，旨在利用人工智能和隐私优先技术帮助人们识别不可靠的产品评论。虽然这个想法引起了共鸣，但它并不适合我们能够维持的模式。

换句话说，它没有赚钱。

他们没有提到的是，去年年底，亚马逊改变了评论的访问方式。现在你需要登录才能查看更多评论。仅仅这一改变可能就彻底破坏了 Fakespot 一贯的运作方式。

与此同时，虚假评论也变得更加智能。人工智能现在可以生成通过基本检测的评论。没有了 Fakespot，我们又只能靠猜测了。

“替代品”的现状令人失望
------------

### ReviewMeta - 被遗弃的先驱者

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhImzXvZ5DTdICSxqwwMGEtaBooPpiapD046dh6wbNCibh4gkefD0jL9WgFYeNyu0amoLQZN5tD3cIng/640?wx_fmt=png&from=appmsg)

ReviewMeta.com 的“最近报告”显示调整后的星级评定。

ReviewMeta自 2015 年成立以来，但创始人 Tommy Noonan在 2021 年宣布，他在工作了 12 年后感到精疲力竭。他决定辞职成为一名紧急医疗救护人员 (EMT)，并正在寻找接任者。

如今，该网站处于不稳定状态。有时能加载，有时加载不上。Chrome 扩展程序（3 万用户，3.6 星）经常只是将用户跳转到主页，而不是分析产品。

**结论：** ❌ 不可靠。性能不如预期，故障率也更高。

### NullFake——用心良苦，却收效甚微

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhImzXvZ5DTdICSxqwwMGEtaFFhpWG9ZK7QtBMBVnGlIbs3JItqSRTuG9bXeS7W6Vj0pKu8Q1dj11A/640?wx_fmt=png&from=appmsg)

分析评论的尝试虽然粗糙，但令人钦佩。

Shift8 Web几周前推出了NullFake作为开源选项。我非常欣赏它的透明度——所有代码都直接在GitHub上 (https://github.com/stardothosting/nullfake)。

但问题是：我测试了一些我_知道_有虚假评论的产品。有些产品的所有评论显然都是由 ChatGPT 撰写的，评论者在短时间内为各种产品留下了数十条五星好评。有些产品每个评论者都使用完全相同的蹩脚英语短语。NullFake 给其中大多数产品打了满分。

**结论：** ⚠️ 尚未准备好。开发者正在改进它，但目前还不能可靠地替代 Fakespot。

### RateBud——到处都是危险信号

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhImzXvZ5DTdICSxqwwMGEtaQAwOt3WCBuMY0V9Fm3QodziaUaiash15ia0lSfJ3JGlaaZrJvB0r4qaHQ/640?wx_fmt=png&from=appmsg)

一个精心设计的网站，却做出令人质疑的声明。

这一点很伤人，因为一个名为“RateBud”的网站虽然不如Fakespot那么好，但确实能发现一些假货。但仔细观察，你会发现开发者有很多可疑的行为：

*   该网站在未告知您的情况下嵌入了附属链接。
*   他们假装自己是一个快乐的用户，为自己的项目发布虚假的 Reddit 推荐。
*   Chrome 扩展程序有 10 个用户，并且该项目没有在线业务，但该网站声称拥有 100,000 多名用户，并突出显示了热情洋溢的推荐。

**结论：** 🚨 避免。虚假评论检测器在自己的营销中使用虚假评论，简直是讽刺至极。

真正有效的方法
-------

在对现有工具感到失望之后，我只能考虑两种方法来保护自己免受虚假评论的侵害。

### 方法一：AI分析

“直接用 ChatGPT 就行”这句话有点敷衍，但它比我测试过的所有专用工具都好用。以下是我一直在做的事情：

1.  复制亚马逊网址
2.  打开 ChatGPT（或其他 AI 助手）
3.  粘贴此提示：

    Analyze this Amazon product for fake reviews: [URL]Look for:- Bursts of positive reviews in a short period of time- AI writing style- Similar phrases across different reviewers- Generic descriptions that could fit any product- Reviews about a different product- Reviewer accounts that only review certain brandsTell me:1. Trust score from 1-102. How confident you are in the score3. Biggest red flags

它只需几秒钟，免费，而且看起来效果不错。我怀疑 ChatGPT 会遇到与 Fakespot 相同的技术限制，但无论它做什么，目前看起来都还不错。

### 方法二：手动侦查

在出现更好的工具之前，您自己的分析仍然是黄金标准：

1.  **按“最新”排序**\- 虚假评论活动会批量推送评论。如果您在几个月的沉寂之后，一周内看到十条五星评论，那就赶紧行动吧。
2.  **关注极端情况**——评论农场不注重细节。他们要么写出热情洋溢的五星好评，要么写出愤怒的一星攻击竞争对手的评论。你很少看到三星评级的虚假评论。
3.  **注意复制粘贴的短语**——我最近差点在亚马逊上买了一台运动相机，结果发现所有最近的评论都包含“清晰的视频质量”这个短语。相同的措辞 = 协调一致的宣传活动。
4.  **寻找品牌名称**\- “这款 RandoTrash360 吸尘器改变了生活！”除了亚马逊卖家使用营销语言来提高搜索结果排名外，没有人会这样说。
5.  **查看评论者个人资料**\- 如果评论看起来可疑，请点击评论者的个人资料。您可能会发现一些规律，例如好评如潮，或者评论者只评论某些品牌。
6.  **识别 AI 写作**\- 寻找诸如过度使用表情符号、过多的破折号 (—) 或臭名昭著的“恐怖谷”写作风格等内容。

打造更好的东西
-------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhImzXvZ5DTdICSxqwwMGEta58LfbfQGyDJ7XEricLqKZzIoTldsy80ARItUbadhso777IUg3UiaPdFw/640?wx_fmt=png&from=appmsg)

在目睹 Mozilla 砍掉数百万人依赖的工具后，我意识到问题不仅仅在于技术，还在于所有权。企业工具会因为预算变动而消亡。业余爱好者的业余项目会因为开发人员精疲力竭而夭折。

但虚假评论问题不会消失，只会越来越严重。正因如此，我开始开发一个名为_TrueStar_的浏览器扩展程序，用于检测虚假评论。

### **TrueStar 如何在 Fakespot 失败的情况下取得成功：**

**Fakespot的致命缺陷：**

*   Mozilla 的企业管理费用高昂
*   没有可行的收入模式
*   亚马逊最终屏蔽了 2016 年的技术
*   其运作方式完全不透明

**TrueStar 的方法：**

*   **现代人工智能**——比 Fakespot 过时算法更准确的最新模型
*   **现实的商业模式**——为普通用户提供免费套餐，为普通购物者提供价格实惠的高级套餐
*   **经久耐用**——不依赖于公司预算或单个个人贡献者的想法
*   **开源**——所有代码都将公开，以便用户可以验证其工作原理、做出贡献或构建自己的工具。

**即将推出的功能：**

*   Chrome/Firefox/Safari 扩展程序
*   亚马逊支持发布，并根据需求扩展
*   开发人员 API 访问
*   社区驱动的改进

  

让我们一起解决这个烂摊子吧。

  

\-Bryson