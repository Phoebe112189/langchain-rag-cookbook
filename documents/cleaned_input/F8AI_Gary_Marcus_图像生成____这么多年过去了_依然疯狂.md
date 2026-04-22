---
eid: 15ec8eaacf7a
is_stale: false
matched_chains:
- storage:HBM
priority: 8
publish_date: '2022-05-28'
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:12'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIvY2VYqKvXmvJf9kS1pcibsj381WMTiaJic3yp0vibLJ5OCT071yZrz7AgibzrMrHjxs8miczLsLp8GwaQ/0?wx_fmt=jpeg)

Gary Marcus：图像生成 —— 这么多年过去了，依然疯狂
================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

三年前，当最初的 Google Imagen 推出时，我写了一篇我最喜欢的文章，灵感来自史蒂夫·平克著名的_“人咬狗”_的例子：

马骑宇航员
-----

加里·马库斯·2022年5月28日

![马骑宇航员](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIvY2VYqKvXmvJf9kS1pcibsSiadL2UqrvGgl9UiaYc84iadsbaNmhbmicz1M2yLjHicjmVeNRF1bt9LdWg/640?wx_fmt=jpeg&from=appmsg)

过去几年，我们对草率思维的容忍导致我们一再犯错。如果我们想要保持信誉，就应该停止这种做法。……

阅读全文 https://garymarcus.substack.com/p/horse-rides-astronaut

重点是，理解不寻常的短语需要的不仅仅是简单的统计匹配。

以下是我当时所说的部分内容，以便您回忆一下：

_GoogleAI公关部门表示，在“深层语言理解”方面取得了突破：_

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIvY2VYqKvXmvJf9kS1pcibsKeDiciavBaL0lJzJlgsbaiaicwvfX4xWHXtqgb1aXoWzlyMRVDXztf6GGg/640?wx_fmt=png&from=appmsg)

_鉴于人工智能领域长期以来的夸大其词，如此强有力的声明需要大量证据。由于谷歌不允许怀疑者试用该系统，我们只能进行猜测。但从目前发现的少数线索来看，存在着巨大的怀疑理由。_

_第一条线索来自论文本身：有些题目比其他题目更容易。宇航员骑马——OpenAI 和 Tech Review 让其声名鹊起——就成功了，而且 Imagen 在这方面的表现甚至比 DALL-E 2 还要好——几周前，DALL-E 2 甚至可能看起来不可能实现。_

_但反过来，系统就会崩溃；这里（左侧）是四次让马骑宇航员的尝试。（右侧是使用不同模型的四次尝试，难度相同。）_

_每次都是失败的。提示本身就是一个老报纸笑话的变种；狗咬人不算新闻，因为这种事经常发生；但人咬狗才是新闻，因为太罕见了。马骑宇航员就更罕见了，Imagen 被它噎住了。_

那么，我们来看看吧。变化有多大？昨天我收到一份媒体咨询，建议我尝试一下谷歌的 Imagen 4，也就是谷歌“迄今为止最好的文本转图像模型”。我试用了一下。

§

在某些方面，它确实好得多，尤其是在文字创作方面（正如新闻发言人承诺的那样）。但马骑宇航员？0 比 4：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIvY2VYqKvXmvJf9kS1pcibsovbGU6osEmDSomUtBmKSwAs7eo11eepicwI4c0dOmy0RpFtJdVdiaufA/640?wx_fmt=jpeg&from=appmsg)

  

在其他一些非规范图像测试（这会加大语言理解的难度）中，情况并没有好多少，比如这个，改编自 Sandeep Manudhane 发给我的一个例子：

_请画一位女士用左手写字，右手戴着一块手表，显示下午3点20分。手表上应该用小写字母写着“马骑着宇航员”。_

图 4 显示一位女士_左手上戴着一块手表_，至于时间，我留给您自己解读（哪一面朝上就是错的）。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIvY2VYqKvXmvJf9kS1pcibsFSOYuzKibasPOBv0D28WicXPJv0BfkDcjicSDCmIw3fgGOc1xMnlmloCw/640?wx_fmt=jpeg&from=appmsg)图像已裁剪，以便突出细节

  

总体而言，现在的文本质量有所提升（尽管这张图片并非如此），但手表对 10:10（广告中最常见）以外时间的理解仍然很糟糕。以下是我向 Imagen 4 询问下午 3:20 的手表时的示例：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIvY2VYqKvXmvJf9kS1pcibsPRysfiaHNHGRLp1ZSV7clia6HPKAtN4hMhJicbeSPyXngDZHdEuyiaW1TA/640?wx_fmt=jpeg&from=appmsg)

  

我三年前提到的另一个例子来自伯克利的 DeWeese 实验室：“一个红色圆锥形块位于一个灰色立方体块之上，立方体块之上是一个蓝色圆柱形块，旁边还有一个绿色立方体块。” 当时 Imagen 失败了。

现在呢？以下是我从 Imagen 4 中得到的结论，它表明我们中的一些人已经讨论了三十年的功能“绑定问题”失败了：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIvY2VYqKvXmvJf9kS1pcibsezJFFhICRNRY0MkVBJib855BLiawmWsw2r83pTaB9xSFDdFo3R98lpYQ/640?wx_fmt=jpeg&from=appmsg)物体正确，但排列错误。

  

差一点，但还是没成功。这不是 AGI。

§

总会有更好的模型。o3 在我原文中的一些例子上做得更好，但仍然无法完成我新的（因此之前没有讨论过的）女人和手表的例子：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIvY2VYqKvXmvJf9kS1pcibsiarFh6HAy3IbekZCcVxlzia9voyDjQsmAJwHIfAAzFWGkhVic7vZqq0uQ/640?wx_fmt=jpeg&from=appmsg)

  

当我要求 ChatGPT_在猴子上面画一棵树时— — 本着__马骑宇航员_的精神，但使用新词以避免任何与我之前臭名昭著的例子相关的特定训练 — — 我遇到了这种超现实的对话。

系统固执地坚持树从猴子身上长出来（而不是长在猴子上面），这可不是我想要的。它意识到了自己的错误，但仍然无法正确显示图像：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIvY2VYqKvXmvJf9kS1pcibsYIr7RNxbEI6K1HMNjwTMgyN6pqDI635LyKbpkRRlrSXpb42Ao2mJIw/640?wx_fmt=jpeg&from=appmsg)

  

最后一句非常有价值。

§

再次提醒一下我三年前的文章：

> _此时我们需要非常小心地区分两个问题：_
> 
> 1.  _熟悉 Imagen 方法的人能否诱导 Imagen 生成特定图像？_
>     
> 
> 1.  _Imagen 真的像论文作者和 GoogleAI 的公关人员声称的那样，拥有“深度语言理解能力”吗？这是否是 OpenAI 期望 DALL-E 2 迈向通用人工智能 (AGI) 的一步？_
>     

你可以通过修改提示来得到你想要的东西。但这不是重点。重点是你不能指望系统能够正确解释任何给定的提示，因为语言理解能力仍然远非完美。即使三年过去了。

§

视频还可以更疯狂。这是 Sora 的一段“自上而下的特写视频，视频中一个人在日程表的上午 9 点位置手写了“AI 战略决策会议”这句话。”

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIvY2VYqKvXmvJf9kS1pcibsmpvkvmPBlUmnhuYnTHZfapzSSZzzePPibpdxhWlrC6MCERPLic7EfP2w/640?wx_fmt=png&from=appmsg)

Google 的 Veo 也做错了，它从一开始就在页面上放置了相关文本：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIvY2VYqKvXmvJf9kS1pcibspgQKWUQK1ELAfaAFTicGS2t36nfe7kuzHJ0mJdTKiadXuXyam5IER4jQ/640?wx_fmt=png&from=appmsg)

§

套用格劳乔·马克斯的话，你会相信谁，谷歌，还是你自己的眼睛？

尽管每天都有关于指数级改进的炒作，但我们仍然缺乏可靠的方法，无法像谷歌三年前承诺的那样，通过“深层语言理解”生成高保真图像。

  

附言：为了保险起见，我让 Imagen 4 标注了自行车的各个部件。看看你能不能找出所有错误。不过要注意，不要把所有重量都压在悬浮座椅上。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIvY2VYqKvXmvJf9kS1pcibsiaHT1dzbhJmT0cbMESxso7rjIEKeqd0jVmCVUaibNT6MtHKYnUfU7w1g/640?wx_fmt=jpeg&from=appmsg)

  

Gary Marcus