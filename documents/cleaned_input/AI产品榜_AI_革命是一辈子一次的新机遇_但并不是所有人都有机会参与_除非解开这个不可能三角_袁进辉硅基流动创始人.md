---
eid: 80ec51b9241e
is_stale: false
matched_chains:
- core:英伟达
- core:DGX
- storage:HBM
- packaging:ASE
priority: 8
research_type: T2
source_account: AI产品榜
strategic_alert: false
triage_date: '2026-02-01 19:48:38'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmEUDpFUlq4zy39UHvJglZ4Q56FXviaibbXyTaF93LibTjNsspujYfq340w/0?wx_fmt=jpeg)

AI 革命是一辈子一次的新机遇，但并不是所有人都有机会参与，除非解开这个不可能三角：袁进辉硅基流动创始人
====================================================

原创 李榜主 李榜主 [AI产品榜](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmgoJ7MPR4Jibx4CPg0vnsZaoNiarpUqplaBudtgCZT6iaggjiadiaFvD0wtA/640?wx_fmt=jpeg)[_AI产品榜·年度大会 椅子加了又加的现场_](https://mp.weixin.qq.com/s?__biz=MzA5OTM1NjU3OA==&mid=2454317944&idx=1&sn=ae9afeecf7aa6f299e046ab7c1ef34b4&scene=21#wechat_redirect)

**AI 革命，是所有人一辈子一次的新机遇，但，并不是所有人都有机会参与，除非解开这个不可能三角！**

12 月 4 日在北京举办的 [AI 产品榜·年度大会](https://mp.weixin.qq.com/s?__biz=MzA5OTM1NjU3OA==&mid=2454317944&idx=1&sn=ae9afeecf7aa6f299e046ab7c1ef34b4&scene=21#wechat_redirect) 暨 [中国 AI 年度产品颁奖仪式](https://mp.weixin.qq.com/s?__biz=MzA5OTM1NjU3OA==&mid=2454317783&idx=2&sn=498a809af457e669039a509e2df1ffae&scene=21#wechat_redirect)，汇聚了从芯片厂商、模型厂商、应用厂商到内容厂商的 14 位嘉宾，一起探讨了 AI 产品趋势、AI 应用落地。

嘉宾企业包括 AMD、昆仑万维、智谱、硅基流动、快手、生数科技、CSDN、AiPPT、视觉中国，其中 **硅基流动创始人袁进辉** 围绕 **AI 应用落地的效果、速度、成本三个关键问题**，发表了他们正在做的，打造 ”Token 工厂“的故事，来尝试解开这个不可能三角，让人人都有机会参与，一辈子只有一次的 AI 革命新机遇。

![](https://mmbiz.qpic.cn/mmbiz_jpg/zuQbxew9jQGYyIsAJcr4XkJTN2GaQsmd3HBdpSVfbg9yicKgpria85jfPa84ELK17I6dDURC7rthJTpbtvx0nPAg/640?wx_fmt=jpeg&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)

**AI 是一场新的技术革命，足以和前几次的工业革命相提并论，甚至有可能更伟大**，**但****并不是所有人都有机会参与**。

在 AI 时代，开发一个 AI 应用，总被**模型的效果、速度、成本限制，这个被称为 AI 应用开发的不可能三角**。

袁进辉希望通过建设 AI 模型的基础设施，让 AI 应用开发者，不用追溯到技术源头去重新训练模型，轻松就能用上和闭源模型厂商一样的 AI 能力，能将更多的精力放到产品创新和迭代上，**把不可能变为可能**！

这，是袁进辉要做 "**Token 工厂"**的原因，是提供给 AI 应用开发者的价值，也是硅基流动的价值观：加速 AGI 普惠人类。

**Token 工厂是一个超市，一个卖模型的超市**，这个超市的**模型**还结合了**软件引擎**和**高性价比的算力，**把它整合成了一个，仅通过接口 API 调用就能使用的云服务，而且**够快**、**够便宜**！

你不需要重新训练模型，不需要追溯模型技术源头，你只要有普通程序员调用 API 的能力，就能用调用到世界上最先进的模型，实现 Token 自由。

袁进辉分享了，硅基流动为什么要做 Token 工厂的底层逻辑和思考，以及基于这种思考他们做了什么，以及能够给大家带来什么。处处透露着袁老师说的那句：**善弈者通盘无妙手**。

_文末有 2000 万 tokens /人 的_免费_福利，赠送！_

**以下为演讲全文：**

“打造 GenAI 产品开发友好的 Token 工厂”，这个标题比较拗口，其实缩短一下就是**打造 Token 工厂**。大家现在无论做什么样的 AI 应用，最后都会发现，需要消耗的一个标准通货就是 Token。

这次我主要分享一下，我们为什么要做 Token 工厂这件事情的一些底层逻辑和思考。后面我会介绍基于这种逻辑，我们做了什么，以及能够给大家带来什么。

早在 2016 年第一次创业开发 OneFlow 框架时，我就相信 AI 模型会变得越来越大，因此就一直在做大模型工具层面的基础设施建设。去年，我们成为了最早在国内做大模型的公司之一，后来创立了硅基流动。

**AI 革命，是一辈子一次的新机遇**

**AI 是一场新的技术革命，足以和前几次的工业革命相提并论，甚至有可能更伟大**。之前几次的工业革命，分别解决了能源和动力问题。而这次的 AI 技术革命，解决了**人类智力普惠化的生产**问题。

**人们原本以为智慧是人类这个万物之灵的特权，结果发现，智慧也可以通过机械化的过程生产出来**。以此我们可以做很多延伸的思考，AI 将不仅会对生产力进行变革，也会对财富分配、社会组织形式产生新的影响。

简单来说，AI 这一次革命，是我们今天绝大多数人，一辈子只有一次的机遇。

以前很多次技术浪潮中，最后取得巨大成就的企业，往往都是第一波就参与其中的先行者，他们在发展过程中不断地积累认知和经验，坚持不下牌桌，最后灵敏地捕捉到了大机会。

按照这个经验，AI 这一波革命浪潮，站在今天来说，对所有人都是一件好事，因为这一次 AI 革命浪潮正刚刚开始，大家机会是平等的。

**如果之前，你没赶上 PC 互联网革命，后来移动互联网革命**也没有赶上**，那么这一次 AI 革命一定要参与，**不参与是可耻的。****

**SCALING LAW 放缓带来的应用重塑机会**

2023 年，红杉资本曾预测，一个大模型或 GPT 就可以改造所有的应用。如今来看是不对的，其实还存在非常多的垂直机会，每个垂直的领域里都会有独特的玩家出现，并不会被某一个大公司所独占，原因之一是 SCALING LAW 放缓了以及训练模型技术被开源所掌握。

![](https://mmbiz.qpic.cn/mmbiz_png/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmm1ef9s2JSjdqTFDd65cvarbia40fL0S3Yic04To3CVStfVdR08obib0IA/640?wx_fmt=png&from=appmsg)

**SCALING LAW 放缓了，这已经成为国内外的共识。**

虽然还有人会讲，我仍然坚信 SCALING LAW，我仍然有 AGI 的坚定信念和理想，那是因为他所站的位置不同。

但有很多现实是 GPT\-4 大家基本都追上了，自然的互联网上的数据基本上被用完了，高质量的数据几十万亿 token 基本上在训练 foundation model 里面都用了（当然后面有一些像 inference scaling law 就不展开了）。

![](https://mmbiz.qpic.cn/mmbiz_png/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmiaG0kTayKU9Cna4lOyYftYEbkGj2cLep9F6l7Colia4Njw4sqH1icfNIQ/640?wx_fmt=png&from=appmsg)

SCALING LAW 放缓了，对于所有不在 OpenAI 的人来说是件好事。如果说 AI 技术革命是一趟高速飞驰的电车，一直朝着 AGI 的目标永无止境的演变，那只有少数人才能参与到这个游戏里，SCALING LAW 放缓的天花板使得列车速度变得稍慢了一点，大多数人在此时，才有扒上这趟车的机会。

扒上这趟车的玩家多了，市场这块蛋糕自然也有了新的划分方式。

**训练模型技术被开源所掌握**

![](https://mmbiz.qpic.cn/mmbiz_png/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmt2sPW3V5UNXdbWMvJT5ibnXzlHYA9ronM8iaVWY4XyJ6tRCSbMWIchHg/640?wx_fmt=png&from=appmsg)

在国内外，很多模型之所以逐渐追上了 GPT-4o，是因为这些训练模型技术被开源所掌握。

原本以为大模型训练技术天花板非常高，非常有秘密，非常有门槛，但今天来看，它跟过去很多技术一样存在一个开源与闭源的生态，训练模型技术已经被开源所掌握，而且借助开源的优势，追赶 GPT 的速度非常之快。

这就意味着，对于很多没有参与过大模型训练的人来说，想开发一个应用，至少不再需要从技术源头去训练大模型，就可以具备和闭源模型厂商一样的 AI 能力，去开发更多的产品，并发挥自己在产品方面的洞见和优势 。

****做 AI 产品，要相信 AI 模型迟早在所有领域都会超过人类****

**当我们用 AI 模型做应用时，要基于这样一个前提去思考：相信 AI 模型迟早在所有领域都会超过人类，有些领域已经发生了，有些正在发生**。

![](https://mmbiz.qpic.cn/mmbiz_png/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmqwzGpIPSC7Dv0lStFqPW5G17j05AnJicV2OfV3ppD5iaUqNicm2b06Lbg/640?wx_fmt=png&from=appmsg)

AI 能力是分阶梯成熟的，每成熟一个能力，就解锁一个应用品类的可能性。

以语言模型为了，最先成熟的是**语言能力**。  

它写出来的东西，比大多数人写出来的都流畅，什么风格都可以写。最早解锁爆发出来的这些应用品类，基本上都和语言能力挂钩。无论是写作、翻译还是今天大热的 Coding（变成语言也是一种语言）、会议摘要等。

其次成熟的是，**用打补丁的方式克服幻觉的能力**。  

语言模型在它训练数据里面没有见过的东西，你问它的时候容易胡说八道，有一个叫 RAG 的技术能把这个胡说八道给修复好，这当然不是模型本身克服的，是通过外面打个补丁的方式。  

所以就解锁了，像李榜主刚才说的流量非常大的 Perplexity 这样的 To C 的 AI 搜索，以及企业内部的 toB 知识库产品，它们都用到了 RAG。相信未来每一个企业都会有一个所谓的 AI 大脑，而这里面的核心就是 RAG。

再次成熟的是，**AI 的推演能力**。

AI的逻辑推理能力，未来将会参与到医生、律师、金融从业者等更多智力密度较高的工种里，这也叫 AI Agent。  

原来确实不太成熟，但是随着 GPT-o1 的出现，这个能力已经非常好了，包括国内通义千问开源的模型都做得非常好了。

其他多模态能力，无论是生成图片、视频，还是语音识别、语音合成等，这些 AI 模型水准目前已经很高，而且一般都有开源模型。

![](https://mmbiz.qpic.cn/mmbiz_png/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmuKx5CSyM9oiaweYkHKc3gMVaczNfJiaziaSMZV7OPmmflMj4EicnLadFHA/640?wx_fmt=png&from=appmsg)_美国市场典型应用与 AI能力成熟度解锁应用逻辑吻合_

****AI 应用落地面临的三大难题：效果、速度、成本****

![](https://mmbiz.qpic.cn/mmbiz_png/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmfj3fdjOylXYkfib4FZib5stXbbhBMVibRlX9NcDrQlGeT9gwldmzFN3DQ/640?wx_fmt=png&from=appmsg)

在 AI 能力不断成熟的背景下，开发者在做 AI 应用的时候，普遍会面临一些共同的问题。

**首先是：没有一个模型能够解决所有的问题**。模型越大效果越好，但速度就可能会受限，成本会越高。

总体上要平衡，但是我们做应用的时候肯定希望都要，因为这样用户体验才会好。在国内外现在出现一种概念叫复合 AI 系统，大概意思是说，我不希望也不抱这个期待，通过一个模型解决我所有的问题，而是我一个产品里面使用多种模型，有大有小，有不同厂家的模型，不同模态的模型。

**其实是：模型的效果以及响应速度会直接影响产品的体验和留存**。

特别对于 C 端的产品来说，同样的模型使用不同的技术服务部署时，会明显感觉到产品反应速度的快慢。一个产品想要用户体验好、留存高，必须要有更快的响应速度，快就是好。

**最后是：太花钱了**。  

我们以前经常听说是大模型训练，需要花很多的钱在算力上。但实际上。在推理层面，可能需要的花钱更多。

打一个比方，就是训练的时候我们训一个模型的时候见到的数据，像一个游泳池，它是一个基本上固定的一个大小。但是呢，我们一旦上线一个应用，这个应用如果比较火爆的话，它需要扫描的数据量是一条大河，是没有止境的。所以这用户真正去用模型的时候才是支出的大头。

![](https://mmbiz.qpic.cn/mmbiz_png/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmt0clbaicGALicQDPUtudbF1pyh0HOq135ROibx4YWetMiahGVBbJZTFwBw/640?wx_fmt=png&from=appmsg)

比如有一个日活 100 万的小应用，假设每个用户每天都会消耗 100 万 Token（100万 Token 的数字并不大），我们推算下来，如果全用最贵的模型（$15/1M tokens），一天需要 1500 万美元。如果价格能降到每百万 Token /0.15美元的话，一天的花费就会变成 15 万美元，这对于百万日活应用的公司来说是可以承担的。  

假如，我们做出了日活十亿的产品，每天都有十亿用户，每个用户每天都要消耗 100 万 token ，我们可以计算每天需要花掉 1.5 亿美金，差不多 10 亿人民币。

所以结论是，产品增长的前提是 Token 自由，Token 自由的前提是 Token 要够便宜。

**硅基流动“模型超市”，突破 AI 应用开发的不可能三角**

![](https://mmbiz.qpic.cn/mmbiz_png/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmqqviaS8aF2YlX1TNthNVx8jl5lmaeQO945XhDvtpxayFsZicdgxeDUfA/640?wx_fmt=png&from=appmsg)

那如何解决效果、速度、成本这个不可能三角呢？

俗话说，要想富先修路！过去移动互联网的爆发，正是以网络建设、手机普及等基建为前提。同样，想实现 AI 在生活和工作中无处不在，就必须先做大规模的基建工作，而且这件事正在发生。

我们经常听到什么地方在建这个算力中心，但是用今天的算力规模来满足刚才预想的那个十亿月活的产品，距离非常遥远。

我们想做的事情是希望能参与这个基建的建设一部分，然后促进这些 AI 应用的爆发。

我们做了一个叫 SiliconCloud 的产品让大模型推理得更快，无论在英伟达芯片上还是在国产芯片上，无论是语言模型还是多模态模型模型，这个是个非常底层的系统软件。

![](https://mmbiz.qpic.cn/mmbiz_png/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmY3JzZaXQZv7IxF9PQYGiaVOiabIKibibPFKNFzVW7loNMaWa5xAhAsEqqQ/640?wx_fmt=png&from=appmsg)

有了这个软件之后，我们又把它做成一个用户使用起来更加方便的云产品和服务。实际上是，把软件引擎和各种各样用户想用的模型以及性价比非常高的一些算力的资源，整合成一个类似于 OpenAI 这种开箱即用，用 API 就能调用的云产品服务。最后，按用户使用多少 token 来计费。

![](https://mmbiz.qpic.cn/mmbiz_png/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmgzibCicW68980ib8aZNuups1CthFxd9Ked0G3Cjvibka0EmDZcbsiaXSUDw/640?wx_fmt=png&from=appmsg)

**SiliconCloud模型超市，应该是国内模型品类最齐全的模型超市**，目前上线了国内外主流开源模型以及少部分的授权的商业模型，我们想用的任何模型在这上面都可以找到，而且不需要自己再去部署。

它的定价也非常地道、非常实惠。

另外，还能解决当你的用户量增长的时候，它的弹性的扩缩容，你可以集中把注意力放在这个产品的迭代上，而不用去操心这个底下的这些 infra 的建设。

****安利**给没有 GPU 的文生图小伙伴**

![](https://mmbiz.qpic.cn/mmbiz_png/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLm1YicicFMzNr6VgvmqPZ4JMVyfkQGFxt6lJHTBYzGAtqSZHRyPiaxFCibOA/640?wx_fmt=png&from=appmsg)

我们还给文生图用户做了一款产品。

很多文生图的用户，在用 ComfyUI 这个软件，但是很多人都遇到了安装 ComfyUI 需要 GPU 以及很多插件，非常繁琐。

到今天，行业内都没有很好的解决这个问题，都需要要求你自己有 GPU 才能使用这个产品，但我们把 ComfyUI 里面计算量比较大的部分放在云上，这样能够让用户没有 GPU 在自己的笔记本也能做 workflow 的生产以及使用。受到了非常多设计师朋友的喜欢。

![](https://mmbiz.qpic.cn/mmbiz_png/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmvmTcoRKV1IKkdOXCCkDDg58BBOlfm1YAiawEtGT1DO7EgGuwxsweQgA/640?wx_fmt=png&from=appmsg)

**SILICONFLOW 模型超市，多快好省！**

\--- 演讲全文完，编辑略有删减---

**2024 中国 AI 年度产品 正式公布**

_关注AI产品榜，在 AI 时代，不落后，不挨打。_

12 月 4 日在北京举办的 [2024 AI产品榜·年度大会](https://mp.weixin.qq.com/s?__biz=MzA5OTM1NjU3OA==&mid=2454317944&idx=1&sn=ae9afeecf7aa6f299e046ab7c1ef34b4&scene=21#wechat_redirect) 上正式公布了 [2024 中国 AI 年度产品](https://mp.weixin.qq.com/s?__biz=MzA5OTM1NjU3OA==&mid=2454317783&idx=2&sn=498a809af457e669039a509e2df1ffae&scene=21#wechat_redirect) ，来看看哪些产品获奖了。

[![](https://mmbiz.qpic.cn/mmbiz_png/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmYZLq5Tryo3VkD5QgXRafjjN7YxMmuS3CR5TruMXRbSV9Gevu0rTALw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)2024 中国 AI 年度产品 领奖现场 点它](https://mp.weixin.qq.com/s?__biz=MzA5OTM1NjU3OA==&mid=2454317783&idx=2&sn=498a809af457e669039a509e2df1ffae&scene=21#wechat_redirect)_2024 中国 AI 年度产品 领奖现场 点它_

[**2024 中国 AI 年度产品 金奖**](https://mp.weixin.qq.com/s?__biz=MzA5OTM1NjU3OA==&mid=2454317783&idx=2&sn=498a809af457e669039a509e2df1ffae&scene=21#wechat_redirect)：AI助手｜豆包、讯飞星火APP、文小言、天工AI、智谱清言；AI搜索｜Kimi智能助手、360AI搜索、知乎直答、秘塔AI搜索、C知道；AI效率｜百度文库、讯飞智文、可灵AI、AiPPT；AI Agent｜文心智能体平台、扣子；AI硬件｜AMD Ryzen AI 300系列处理器；AI出海｜讯飞开放平台海外站、Hailuo AI、klingai、Vidu；AI Infra｜SiliconCloud、Lepton AI。

[**2024 中国 AI 年度产品 增长奖**](https://mp.weixin.qq.com/s?__biz=MzA5OTM1NjU3OA==&mid=2454317783&idx=2&sn=498a809af457e669039a509e2df1ffae&scene=21#wechat_redirect)：AI助手｜通义、海螺AI；AI搜索｜夸克；AI效率｜WPS AI、美图设计室、Tripo、神采PromeAI；AI Agent｜CodeGeeX、联想小天；AI出海｜Vizard.ai、Cutout Pro。

[**2024 中国 AI 年度产品 潜力奖**](https://mp.weixin.qq.com/s?__biz=MzA5OTM1NjU3OA==&mid=2454317783&idx=2&sn=498a809af457e669039a509e2df1ffae&scene=21#wechat_redirect)：AI助手｜腾讯元宝、百小应；AI搜索｜博查AI搜索；AI效率｜创客贴、稿定AI、会译、PicMa、Alpha派、千面视频动捕；AI Agent｜灵感岛、逗逗游戏伙伴；AI出海｜vivago。

![](https://mmbiz.qpic.cn/mmbiz_jpg/nenjCgGvomJcYibwHslS8q6zRfP1rFiaLmcqNkic09iafmX3whEGD7rCr39icnbeqt7I2KmxzhIzyAdlFBoTlDaQGvw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)

![](https://mmbiz.qpic.cn/mmbiz_png/nenjCgGvomIElFtE2TzdibMsIhloeaCKwcYKFibbiblhmQU5bBV3bJt5icicgc3k48icic0dFicHP3I0eefOtkKxd9LP3A/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)

**关注公众号回复关键词【自由】领取 SiliconCloud 提供的 2000 万免费 tokens**  

[阅读原文](javascript:;)

修改于