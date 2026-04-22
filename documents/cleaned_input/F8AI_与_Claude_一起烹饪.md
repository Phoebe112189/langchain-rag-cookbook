---
eid: 802e0d0564fb
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:07'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLaGgE49Kr85kicqVdWAq2bCvicnLN6uSNRgiavibjXFIFgecVz8XQqXV4WVcP7ogolmgTM11Mhj1V1rw/0?wx_fmt=jpeg)

与 Claude 一起烹饪
=============

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Simon Willison

最近我用LLM（大语言模型）做饭玩得不亦乐乎。一开始我只是用它们做一些简单的菜谱，但随着我对它们的烹饪能力越来越有信心，我开始让它们完成更高级的任务。今天我尝试了一些新东西：让Claude用他独特的思维编写了一个自定义应用程序，来辅助我掌握复杂菜肴的烹饪时间。效果非常好！

#### 一款可同时为两道菜谱进行自定义计时的应用程序# 

我们家现在有亲戚住，这意味着要给四个人做饭。我们订阅了一个叫“绿厨”（Green Chef）的送餐服务，主要是因为它省去了每周三次做饭的麻烦：从冰箱里拿出一袋食材，按照说明操作，就可以吃了。

每袋可供两人食用，因此为四人烹饪意味着一次准备两袋。

我已经这样做过几次了，每次都是一团乱麻，锅碗瓢盆、各种食材、计时器乱飞，我得拼命想办法弄清楚什么时候该做什么，才能同时完成两道菜。这很有趣，但也混乱不堪，容易出错。

这次我决定尝试一些不同的做法，而且可能更加混乱和容易出错：我把计划完全外包给了Claude。

我拍下了这两张菜谱卡片并排的照片，并将其导入到 Claude Opus 4.5（在 Claude iPhone 应用程序中），提示信息如下：

> 尽可能详细地提取这两个食谱。
> 
> ![两张食谱卡片并排放在厨房台面上。每张卡片上都有详细的步骤说明和照片。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLaGgE49Kr85kicqVdWAq2bC893vKNFvOBzg5E00CHrF24jhicLxK3YQFZhoCFcUoKZetbibZESQB8Ig/640?wx_fmt=jpeg&from=appmsg)

这是一项难度适中的视觉任务，因为照片中有很多小字。我不太确定Opus能否胜任。

我本人并没有阅读食谱卡片。负责任的做法应该是仔细检查一遍，或者至少进行一次抽查——但我选择保持随意，只是匆匆瞥了一眼结果而已。

我问需要哪些锅：

> 如果我同时烹饪这两种食物，请列出我需要的所有锅具清单。

然后我让它构建一个自定义应用程序来帮助我完成烹饪过程：

> 我打算同时烹饪这两个项目。请帮我创建一个不使用 React、移动友好、交互式的组件，详细展示整个流程，并精确显示每个步骤发生的时间。组件顶部应该有一个“开始”按钮，点击后会启动一个计时器，并将计时器数据保存到 localStorage 中，以防页面重新加载。后续步骤应该醒目显示，并带有倒计时。完整的流程图应该慢速显示，并显示每个步骤发生的具体时间。

我把结果复制到我自己的服务器上（你可以在这里尝试 https://tools.simonwillison.net/blackened-cauliflower-and-turkish-style-stew），因为我不确定 localStorage 是否能在 Claude 应用中工作，而且我_真的_不想让它忘记我的时间！

然后我点击了“开始烹饪”！

![食谱应用会显示完整的烹饪时间轴，从 00:00 开始预热烤箱，并配有一个醒目的“开始烹饪”按钮。点击按钮后，动画会启动一个倒计时，同时添加一个“立即执行”面板，显示“开始所有准备工作”步骤，并显示“接下来步骤”倒计时，同时将之前从 00:00 开始显示的持续时间更新为本地时间。](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhLaGgE49Kr85kicqVdWAq2bCTrATT7G0BooxicWibicLicYkvYdicONb9VqPKcQm1icN5kacibfuYdJRibh0Hg/640?wx_fmt=gif&from=appmsg)

以下是Claude的完整笔录 （https://claude.ai/share/4acab994-c22b-4ddf-81bd-2f22d947c521）。

但有个小插曲：我们家的狗克莱奥知道_自己_的晚餐时间是什么时候，准时六点。我忘了跟Claude说，结果他安排的几个重要事项都跟克莱奥的吃饭时间冲突了。我被它汪汪叫了一顿。活该。

令我惊喜的是，_竟然成功了_。我严格按照食谱操作，两道菜都在开始烹饪后44分钟内上桌。

![一个小碗（一个漂亮的蓝色海洋纹理碗，由娜塔莉·唐恩制作）里盛着鹰嘴豆炖菜。一个较大的黑色碗里盛着蒸粗麦粉、四季豆和烤焦的花椰菜。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLaGgE49Kr85kicqVdWAq2bCNribOrgZA9mlB1pGJRmWIVVNFQeica4H4JjwAyMspdBCdVIJoIY2yzeQ/640?wx_fmt=jpeg&from=appmsg)

了解LLM 能力的最佳方法，就是给他们布置一些可能超出其能力范围的任务，看看结果如何。在这种情况下，我原本以为肯定会有人遗漏某些步骤，或者出现一些细节上的偏差，导致我在过程中不得不手忙脚乱地补救。但令我惊讶和印象深刻的是，最终效果非常好。

这个应用程序的想法应该归功于我在2009 年 /dev/fort 2 的黑客伙伴们，当时我们租下了苏格兰邓弗里斯的诺克布雷克斯城堡一周，并尝试开发一个用于烹饪复杂菜肴的烹饪计时器应用程序。

#### 从零开始生成食谱# 

我和其他烹饪大师进行的大多数其他烹饪实验都比这简单得多：我索要一个食谱，要求一些变化，然后烹饪其中一个，看看会发生什么。

考虑到 LLM 没有味蕾，这种方法的效果非常显著。

我开始把这想象成问 LLM 一道菜的_平均_配方，依据是他们在学习期间搜集的所有食谱。结果发现，网上所有鳄梨酱食谱的平均版本都还不错！

以下是我最近尝试的一个食谱，效果非常好。当时我在农贸市场帮娜塔莉打理她的陶瓷摊位，隔壁摊位卖的干豆品质极佳。我以前从没用过干豆，所以拍了张照片，问Claude这些豆子能做什么：

>  ![好几袋看起来很美味的豆子，品种和颜色各不相同。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLaGgE49Kr85kicqVdWAq2bCaz24GVNNJLPwriaicibHY8Fz3ZfUWpiaW3KvD8OwGU12Fc8qTnY4BjRy0A/640?wx_fmt=jpeg&from=appmsg) ![更多袋豆子。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLaGgE49Kr85kicqVdWAq2bCAAH7dzK6KnR4Ubxvml2ZSaYo41Mk26UrULmUvTJuPQsp4ia95099cAg/640?wx_fmt=jpeg&from=appmsg)
> 
> 请辨认这些豆子

我猜了一下是什么豆子，然后说：

> 这些食材太诱人了，真想马上用它们做菜！如果我买了两种不同的品种，我能做什么呢？

“让我兴奋起来”这句话让Claude瞬间进入了一种鼓舞人心的状态，这还挺有意思的：

> 哦，你即将进入_美妙的_豆类烹饪世界！让我来为你介绍一些绝妙的双豆组合：\[...\]
> 
> **混合豆沙拉**配柠檬、橄榄油、新鲜香草和樱桃番茄——清爽却令人满足 \[...\]

我回复道：

> 好的，豆沙拉让我很感兴趣——这些是干豆。请给我推荐一些可以在冰箱里保存很久的沙拉做法。

经过一番讨论，我们最终确定了这份食谱（https://claude.ai/share/c7534766-22d8-481b-bd80-a21abc53f5b2），第二天我就按照食谱做了（期间也问了很多后续问题），而且非常喜欢。

我用Claude和ChatGPT上的各种食谱都试过很多次，说实话，目前为止还没有出现过明显的失败。能够说“做成纯素的”、“我没有香菜，可以用什么代替？”或者只是“让它更美味”，这真的是一种非常有趣的烹饪探索方式。

反复说“让它更美味”也很有趣，看看你能说出多么荒谬的话。

#### 我真心希望有人能把这个做成一个标杆！# 

用 LLM 模型烹饪非常有趣。这里有一个绝佳的机会来进行一项_非常_巧妙的基准测试：选取一些领先的模型，引导它们给出食谱，然后按照这些食谱进行操作，最后品尝结果！

这项工作的后勤保障对我来说实在太复杂了。我连同时做两顿饭都觉得吃力，要想做出可靠的基准测试，理想情况下应该有多位模特同时为一组品尝者上菜。

simonwillison.net