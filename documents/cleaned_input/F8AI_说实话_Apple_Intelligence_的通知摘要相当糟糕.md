---
eid: a971ae44c1e1
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8MyKosDScR9K3TBickLpbDbKicNNsen8OxvOK0ougJrQc18LZqTcmsQNg/0?wx_fmt=jpeg)

说实话，Apple Intelligence 的通知摘要相当糟糕
================================

[F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

总结经常是错误的，通常很奇怪，有时很有趣，但很少有帮助。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKJmPgRo88XfCJYPyALI3X85SSBlibx2KOv21Ch4LPW731om4Nd3uf8umuXU0lee77VCaNlXd4jyAg/640?wx_fmt=jpeg&from=appmsg)

自从 Apple 针对 iOS 18.1 和 macOS 15.1 更新的 Beta 测试过程开始以来，我已经使用Apple Intelligence 通知摘要功能几个月了。

如果你不知道那是什么--而且绝大多数 iPhone 都不会获得 Apple Intelligence，它只适用于 iPhone 16 系列和 iPhone 15 Pro--这些通知摘要会尝试读取来自任何给定应用程序的一堆错过的通知，并告诉你他们所说的内容。

摘要以小图标表示，点击后，摘要通知会展开到您最初错过的通知堆栈中。它们也适用于 iPadOS 和 macOS，在配备 M1 芯片或更新芯片的任何设备上均可使用。

我认为这个功能效果很差。我可以降低我的评价，得出一个非常宽容的“不一致”或“时好时坏”的结论。但就目前实施的情况而言，我认为该功能存在根本缺陷。它提供的摘要非常奇怪，而且经常出现，以至于在几周的时间里，向朋友发送无意中搞笑的邮件摘要对我来说成了一项消遣。

工作原理
----

Apple Intelligence 语言模型的所有提示都可以在 macOS 的系统文件夹中访问，并且似乎有理由假设 iOS 和 iPadOS 中也在使用相同的提示。Apple 有许多与总结消息和电子邮件相关的提示，但这里有一个代表性的提示，显示了 Apple 要求其语言模型做什么：

> 您是总结消息的专家。您更喜欢使用从句而不是完整的句子。不要回答消息中的任何问题。如果消息包含性、暴力、仇恨或自残内容，请不要总结。请将输入的总结保持在 10 个字以内。

在苹果部署摘要功能的地方中，邮件应用至少稍微有用一些，它能够很好地总结公关宣传和无休止的政治筹款信息的内容。这些电子邮件往往只有一个主题或主线，以及一个特定的要求，周围是背景信息和可跳过的寒暄。我并没有抽查收到的每封电子邮件，以确保每封电子邮件都得到了完美的总结，主要是因为 98% 的情况下我都可以根据主题删除这类邮件，但当我阅读电子邮件的实际正文时_，_摘要通常很可靠。

该功能在较为随意的对话中效果不佳，尤其是在 Messages 或 Discord 的群聊中。在过去的几个月里，我看到的所有糟糕的总结通常分为以下五类：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8ZOuzibGL3QPyjOPGGKoae4G35l359Voviam2W3wZyG8vLgGWe1sLicVNg/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8XiaXUQpN7RRg4TMlGkgJ4n9TZwEMe2uY0RFzwReicFftWEBEsOANuzEA/640?wx_fmt=jpeg&from=appmsg)（上）这是一个准确的总结，但这也是一种非常奇怪和机械的传达信息的方式！安德鲁·坎宁安

育儿风险。安德鲁·坎宁安

*   总结正确但语气荒谬。这是“通过 Apple Intelligence 总结的分手短信”所属于的类别；总结本身没有问题，严格按照事实来讲，但 Apple 的快速工程让所有总结读起来都像是来自礼貌陌生人的电子邮件。人际关系、医疗或心理健康相关主题最有可能落入这一类别。
    

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8qUwePUlb59KymayAkicduqoI3ZsJ8L2AAwn9gKicnDGWzcfZqscRBD5g/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKJmPgRo88XfCJYPyALI3X84xau4friaHGMhQAbT14gTjI6siaZNqkG5yLJWCEQLmZoo3LjAeCcBqLg/640?wx_fmt=jpeg&from=appmsg)和朋友讨论购买 iPad 的可能性，他对 iPad 的一些颜色选择很感兴趣。Andrew Cunningham

总结……不太到位。Andrew Cunningham

*   误解讽刺、习语或俚语。朋友之间的对话充满了这些东西——内部笑话、虚构术语以及讽刺或反讽，人们会将其理解为讽刺或反讽，但 Apple Intelligence 摘要器会按字面意思进行解释。
    

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8LvIibrpcd3vv7zgvAMV7eezC6Tmrp04tg3VuRiaiaxrEPnf3PBsVvS3MA/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8dHzwwNQdUr9jUKaiar6iaw6tkZvGoFE5IfJSEr7h8iaOJetfFKeg3BH2Q/640?wx_fmt=jpeg&from=appmsg)来自不同人的两条消息——对话主题、通知摘要未包含在通知中。Andrew Cunningham

这使得摘要有点混乱，对缺失的上下文做出了错误的假设。Andrew Cunningham

*   上下文缺失。想象一下，有人给你发了四五条关于同一主题的短信。你读了第一条，然后就把手机放下了。Apple Intelligence 只对_未接_通知起作用，因此它会尝试总结所有后续短信，而不考虑第一条短信的上下文。充其量，这只能得到不准确的总结。总结也不会考虑照片或视频，当通知应该总结对照片或视频的回应时，这一点很重要。
    

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKJmPgRo88XfCJYPyALI3X827OE4RG4eFjqWo5RicrGezEvZuvL6DvkU8DSb5bS6FwpjCsPUo6gnEg/640?wx_fmt=jpeg)

这是群聊中 10 条通知的摘要——这是对事件发生的错误描述，问题中的“波浪”是指某人头发上的波浪，并不是你能从中看出的。来源：Andrew Cunningham

  

*   超载。这在群聊中最为常见，尤其是在多个主题之间穿梭的群聊中。我说的不是当你错过活跃群聊中的二十几条短信时会发生什么——即使是五六条在主题之间跳动的通知也会变得完全不准确。我可以看到随着时间的推移会有更多消息进来，每次它试图包含更多信息时，摘要就会变得越来越不准确。
    

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8av20icbCn4AXRapKVCRqL7IIfl0J9pYsenYlONk2kBRMeWMINW22tJQ/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8MUaRPDicaicI6FQe7R0YNx4ib2pBYYmTib6gAdSoQY36AM8a6Y0cAKLIzA/640?wx_fmt=png&from=appmsg)（上）哦，不！公园里发生了一场灾难！安德鲁·坎宁安

（下）哦，等等，其实一切都很好。谢谢，通知摘要！安德鲁·坎宁安

*   总结完全错误。这里的许多其他问题都是由信息太多或太少引起的，但偶尔，你会碰到总结得不好的相对基本的信息片段。
    

总结一下，Apple Intelligence 通常会试图将太多信息塞进极少的句子中，而且它通常会在一开始就忽略创建有用且准确的摘要所需的上下文。虽然其中一些例子可能看起来像是吹毛求疵，但要知道所有这些问题通常是通知摘要的常态；在我的使用中，带有一个或多个这些问题的摘要很常见。

在我们的高级 Apple Intelligence 概述中，我们指出 Apple 并未使用最新最好的语言模型来改进 Apple Intelligence，更好的模型或经过调整的提示可能会帮助修复一些边缘问题。在所有信息和上下文都存在但摘要措辞不当或事实不正确的情况下尤其如此。

我担心的是，核心问题超出了任何给定语言模型能够解决的范围。苹果要求摘要包含太多信息，信息来源太多，涵盖的主题太多，以至于无法压缩到足够的空间，而且通常没有可以改变摘要含义的重要背景。

我想至少现在会保留摘要。它们不一定会妨碍操作_，_因为展开一堆通知并阅读它们所需的点击次数与以前相同。有时，该功能可以从一堆通知中挖掘出谈话主题，这可以让我更容易判断某件事是否需要立即关注或是否可以等待。设备上处理意味着我至少不会将所有这些通知的内容发送到某个服务器以用于进一步训练模型。

但我保留它们主要是因为它们通常会在无意中带来搞笑效果。如果你是苹果，也许这仍然算是一种成功。但“意外的喜剧”在苹果的文档中没有出现过任何好处。