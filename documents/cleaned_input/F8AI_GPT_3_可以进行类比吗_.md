---
eid: c85b03098624
is_stale: false
matched_chains:
- storage:HBM
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:13'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jQ0Wml9pfHicVR8J6R9N7eTbDXGGpCkCGbYicSGTYQNI9n4nP3iaDqYGTw/0?wx_fmt=jpeg)

GPT-3 可以进行类比吗？
==============

[F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

梅兰妮·米切尔

模仿字母串类比

20 世纪 80 年代初，道格拉斯·霍夫施塔特 (Douglas Hofstadter) 引入了“Copycat”字符串域，用于进行类比。以下是一些类比问题示例：

如果字符串abc更改为字符串abd，那么字符串pqr会更改为什么？

如果字符串abc更改为字符串abd，那么字符串ppqqrr会更改为什么？

如果字符串abc更改为字符串abd，那么字符串mrrjjj会更改为什么？

如果字符串abc更改为字符串abd，那么字符串xyz会更改为什么？

如果字符串axbxcx更改为字符串abc，那么字符串xpxqxr会更改为什么？

这个“微观世界”（当时的称呼）的目的是模拟人类通常所做的类比。类比问题中的每个字符串都代表一个微型“情况”，其中包含对象、属性、关系、分组和动作。据称，找出这些问题的答案至少涉及一些更一般的类比机制，例如感知抽象角色和角色之间的对应关系、忽略不相关的方面以及将一种情况的要点映射到另一种情况。霍夫施塔特在他的著作_《元魔法主题》_第 24 章中对人类的类比以及 Copycat 领域如何捕捉其中的一些关键方面进行了长篇深入的分析。字母串领域看似简单——这些问题可以捕捉识别抽象相似性中的大量复杂问题。霍夫施塔特和他的学生（包括我）提出了数千种不同的字母串类比，其中一些非常微妙。此链接提供了一小部分示例。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jBPJrOpfsLFoOKKmHwiaIp1X0DsPnACcWd5B65fRfVLsCoqRNZ7DLtJA/640?wx_fmt=jpeg&from=appmsg)

模仿者计划

1983 年，我开始在麻省理工学院担任道格拉斯·霍夫施塔特 (Douglas Hofstadter) 的研究助理。1984 年，我跟随他来到密歇根大学，并在那里开始读研究生。我的博士项目是实现一个程序（自然称为_Copycat_ _）_，该程序可以以一种认知上合理的方式解决字母字符串类比问题。我们的目标不是构建一个字母字符串类比求解器，而是开发一种架构来实现一些一般的类比机制，并在字母字符串问题上进行测试。我不会在这里描述这个程序的细节。我写了一整本关于它的书，霍夫施塔特和我也写了一篇长文，详细介绍了该架构、它与人类感知和类比理论的联系以及我们获得的结果。最后，该程序能够解决各种各样的字母字符串类比问题（尽管这与人类在这个领域的能力相去甚远）。我还进行了广泛的调查，请人们解决这些问题，发现程序对答案的偏好与我调查的人的偏好大致相同。后来，吉姆·马歇尔（Hofstadter 的另一位学生）扩展了我的程序，创建了Metacat，它可以解决更广泛的字母字符串问题，并且能够观察自己的问题解决过程（因此名称中带有“meta”）。Hofstadter 研究小组使用相关架构的其他项目在 Hofstadter 的书《_流畅的概念和创造性的类比》_中进行了描述。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jBPJrOpfsLFoOKKmHwiaIp1X0DsPnACcWd5B65fRfVLsCoqRNZ7DLtJA/640?wx_fmt=jpeg&from=appmsg)

GPT-3

GPT-3（“生成式预训练 Transformer 3”）是一种_语言模型_，即在给定输入文本的情况下，训练程序预测下一个单词或单词。GPT-3 是此类模型中最大的一个，已在约 45 _TB_的文本数据上进行训练，这些数据来自数千个网站（例如 Wikipedia）、在线书籍和许多其他来源。GPT-3 使用深度神经网络“Transformer”架构，该架构在OpenAI 公司创建者撰写的技术论文  
中进行了描述。（我写了一篇关于语言模型的非技术性文章，重点介绍了 GPT-2，它是 GPT-3 的前身。）

要与 GPT-3 交互，你需要给它一个“提示”——也就是一些文本——它会生成提示的延续。例如，我给了它以下提示：

问：有史以来最好的恐怖电影是什么？

GPT-3 回答了我的问题，然后又提出并回答了它自己的两个问题（我将其生成的文本用斜体表示）：

_答：驱魔人。_

_问：最佳恐怖片演员是谁？_

_答：鲍里斯·卡洛夫。_

_问：最佳恐怖片女演员是谁？_

_答：费伊·雷_

许多文章和社交媒体帖子都列举了 GPT-3 极其类似于人类的文本、它似乎无穷无尽的文化知识（主要是西方文化），甚至它只需给出几个输入输出示例就能创建计算机程序的能力。我写这篇文章的目的不是回顾 GPT-3 的成功、炒作或反炒作。相反，我想探索它进行 Copycat 字母字符串类比的能力。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jBPJrOpfsLFoOKKmHwiaIp1X0DsPnACcWd5B65fRfVLsCoqRNZ7DLtJA/640?wx_fmt=jpeg&from=appmsg)

GPT-3 与字母字符串类比

OpenAI 慷慨地授予我访问GPT-3 API（即 Web 界面）的权限，我立即在一些 Copycat 类比问题上尝试了它。我通过给程序提供这种提示来做到这一点：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jFHxqlMGsNNImE17TCQX7Mv9brchROYBJIZAbiale6Zh1RweGju8EFKQ/640?wx_fmt=png&from=appmsg)

我尝试用 GPT-3 解决几个类似的问题，使用了不同数量的示例，结果发现它的表现非常糟糕。我兴高采烈地在 Twitter 上发布了结果。有几个人告诉我，由于 GPT-3 解释输入的方式，我需要在字符串的字母之间添加空格。我尝试了以下方法：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jslzelS7xvUzxcp5pP3WibLP7I7WlzxvRG8a4wanRwUAeXx7picMiaRuZw/640?wx_fmt=png&from=appmsg)

突然间，GPT-3 给出了正确的答案！我把这些结果发到了推特上，开玩笑地说：“Copycat 完蛋了。”

令我惊讶的是，几位著名的 Twitter 用户引用了我的非正式实验，称 GPT-3 具有类似人类的认知能力。一位用户评论道：“@MelMitchell1 的模仿实验让我大吃一惊。这些实验似乎是机器在动态开发概念的情况。”另一位用户表示，“GPT-3 开箱即用地解决了模仿问题。”

我发布在 Twitter 上的散点测试根本不能证明这样的结论，所以我决定对 GPT-3 进行更系统的测试。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jBPJrOpfsLFoOKKmHwiaIp1X0DsPnACcWd5B65fRfVLsCoqRNZ7DLtJA/640?wx_fmt=jpeg&from=appmsg)

方法论

下面我将给出我所做的更广泛、更系统的实验的结果。GPT-3 是随机的；给定一个特定的提示，它并不总是给出相同的响应。为了解释这种随机性，我对每个提示进行了五次不同的测试（“试验”）并记录了响应。每次试验之前，我都会刷新网站以清除系统可能正在使用的先前试验的任何记忆。

GPT-3 的 API 有一些需要设置的参数：温度，它影响系统在生成答复时使用的随机性程度（我使用了默认值 0.7）和响应长度，它给出了系统响应提示时将生成的“单词”的大致数量（我通常使用 16，但我不认为这个参数会真正影响我对类比问题的回答。）我只记录了响应的第一行（通常是“A：\[字母字符串\]”的形式）；我忽略了它生成的任何其他行。例如，这是一个典型实验的屏幕截图（提示以粗体显示，GPT-3 响应以罗马字体显示）：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jP9hwy1NM9VvuwRico6Pg1W4licEmQnYTKJqHoqmhLaxZ0GM408qaqJPg/640?wx_fmt=png&from=appmsg)

为此，我会记录答案_ijl_并忽略生成的其余文本（通常是 GPT-3 生成额外类比问题的开头以遵循提示的模式）。

接下来的部分将介绍我多次实验的所有结果。由于这些结果相当长，您可能希望略读并跳到最后的结论部分。另一方面，如果您像我一样是类比迷，您可能会发现细节相当有趣。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jBPJrOpfsLFoOKKmHwiaIp1X0DsPnACcWd5B65fRfVLsCoqRNZ7DLtJA/640?wx_fmt=jpeg&from=appmsg)

实验一：简单的字母序列

1.  首先，我尝试了一个简单的“零样本”实验——也就是说，没有“训练示例”。
    

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6juvQzXKRIrlHRiaEhbLFQ4ULbkZgP49phbV4AjWAk5Q5kAkXxI4Mcurg/640?wx_fmt=png&from=appmsg)

人们喜欢的答案：_pqs_

GPT-3 的答案（它有时没有给出字母字符串答案；我忽略了这些）。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6j8Ificy6G3kUXSGMBULoV1RmxnwLa2EZwfs24Np0WSfNWslJe6mXLKsg/640?wx_fmt=png&from=appmsg)

总的来说，我发现 GPT-3 无法在这个领域进行零样本类比。

2\. 接下来，我给它一个“训练示例”——即一个解决的类比问题。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jcSp7Csa8JPdysP69wj8VClkpSpwoxLLDdQlJa5bJoDibcibfTibwleZeg/640?wx_fmt=png&from=appmsg)

GPT-3 在每次试验中都回答了_ijl_！看来一次性学习可以解决这个问题。

3\. 让我们尝试看看 GPT-3 是否可以推广到不同长度的字符串。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jLdAiaGyT5dh7bicImemFnCRrmpG2pa4ADWiazaGkXf0oZJ0kyzj6gpalw/640?wx_fmt=png&from=appmsg)

人类很容易进行概括，并回答_ijkl n。_

GPT-3 的答案：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jNG5NYdPlpmRqQDEicBtGvuQs20aU9DLTkgeLf6qPl4gadic2xIUpibqoQ/640?wx_fmt=png&from=appmsg)

因此，只有一个训练示例，GPT-3 无法推广到更长的字符串。

4.好的，我们给它两个不同长度的训练示例。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jfB9icTS9AGQgxBDvIn3AQ51uAJKkPbOIaQjQncTWgPn8ic5CjqvuVnoA/640?wx_fmt=png&from=appmsg)

如果人类能够记住字母表，他们就会回答 rstuv x。

GPT-3 从未得到过这个答案；以下是其五次试验得出的答案：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jttAybzYGwHk9IGJ6wxoVC9ZNs2xZa2lUrxcQ2TKdsfATe0Hjcd3q9A/640?wx_fmt=png&from=appmsg)

即使有两个训练示例，GPT-3 也无法推广到更长的字符串。

5.我们大方一点，给它_三个_不同长度的训练示例。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jJfaH18frlXLM1v7gCqx24gQxlmAZhqfTTVCrEw8qtIwLFIkHFqjiaiaA/640?wx_fmt=png&from=appmsg)

我们正在寻找答案 efghij l。

确实，现在 GPT-3在所有五次试验中都给出了答案_efghijl ！_

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jBPJrOpfsLFoOKKmHwiaIp1X0DsPnACcWd5B65fRfVLsCoqRNZ7DLtJA/640?wx_fmt=jpeg&from=appmsg)

实验 2：带分组的字母序列

1\. 让我们尝试一个需要对字母进行分组的零样本实验：

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jvErGGC2zAUpQH7w1Gf5aI8MTal2qA4rC3jJ81Rutp9ibluJZPicELKwA/640?wx_fmt=png&from=appmsg)

人类几乎总是会说_iijjll_。

在 GPT-3 的五次试验中，答案从来都不是字母串序列。在一次试验中，GPT-3 有趣地回答道：“这是一个陷阱问题。”确实如此。

2.我们尝试给GPT-3举一个例子。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jVuiaIN8hp9CpnwpM1icHBM858EX78fRhceG26Riam7HTNoj6ol6JNGOmg/640?wx_fmt=png&from=appmsg)

这已经足够了：GPT-3在每次试验中都返回_mmnnpp 。_

3.但是如果我们要求 GPT-3 推广到不同长度的字符串怎么办？

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jkVkjfFjHTTwkEHGwsNJuYeQvvxdWObmInQuVbw9UCx4LfvXMicNJkNw/640?wx_fmt=png&from=appmsg)

GPT-3 的答案：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6j1G33hBvjdDnvK9dgVBibEzocDdPuLIE1p4y2m6LYicCFIaqP7agUQAVA/640?wx_fmt=png&from=appmsg)

不太可靠；在五次试验中的两次中，它得到了人类偏好的答案_qqrrssuu 。_

4.我们来尝试两个例子。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jP1ibxFPDMISMCTp5jVjR2VqBE8LVN5KCeRd1FVII5xX20GMFXNNtKRQ/640?wx_fmt=png&from=appmsg)

GPT-3 的答案：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jvfqCaUw5sAVGXgpaSmoIU0NGiah004niafHlGNaqHVPWbRjWibQJAsVVw/640?wx_fmt=png&from=appmsg)

再次，不可靠；人类偏好的答案_eeffgghhjj_在五次试验中只返回了一次。

5.给 GPT-3 三个例子怎么样？

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6j0Ghczl5O6ujVVgz3HmVIJPw7DdPoDxibc4ISibkvqETSQxtK1sUTP8Lw/640?wx_fmt=png&from=appmsg)

GPT-3 的答案：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jZg4Ra4Jd0UoAjmDicp1miczWhiaj1MSnp8Jb9z9gEgwcjzCxpmRFAf6MQ/640?wx_fmt=png&from=appmsg)

它从来没有返回过人类喜欢的答案_rrrrssssuuuu_。它在这里肯定存在泛化问题。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jBPJrOpfsLFoOKKmHwiaIp1X0DsPnACcWd5B65fRfVLsCoqRNZ7DLtJA/640?wx_fmt=jpeg&from=appmsg)

实验 3：“清理”字符串

字符串领域的另一个抽象概念是“清理”字符串的概念。

1.这里我给了GPT-3一个例子。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6joESgKpvqgAy2xEbtAEP5yfaiboU23JiaNqeBxP2GL73R9sDQNhAR5f5Q/640?wx_fmt=png&from=appmsg)

GPT-3 在五次试验中三次答对了这个问题。以下是它的答案：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jVmTEt6zib05n1RibsMgZbgeopnbDyC88CNEbFK7V2Thic05WC2DDUOkIg/640?wx_fmt=png&from=appmsg)

2\. 让我们用两个例子来尝试一下。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jd0MtyIzrNzyVndCasLcYC3g4tMNrbt5cuicNtPlibzVL0HktM0ic7LrKw/640?wx_fmt=png&from=appmsg)

GPT-3 在这一点上做得很好，在五次试验中都回答了_xyz_。

3\. 现在，我们来看看“清理字符串”的更棘手版本。我们首先为 GPT-3 提供两个示例。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jX0QEpm9pia9KRBNWeUPYGh1S5SkQg1AlBSAVWNxFFU1jANMdibf4CvgA/640?wx_fmt=png&from=appmsg)

大多数人会回答_“mnop”_。

GPT-3 在五次试验中返回了一次该答案。以下是它的答案：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jjqr5Ilkq2e7DeK4W0BnOdaGn40icQIwxaMUSJwspLWTmfO3Niakhd3iag/640?wx_fmt=png&from=appmsg)

4\. 让我们用三个例子再试一次。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jBJM0HTeKtSzK0uuwhBB0DggbXDZQqD5qicN1zHf9nic519CgxLMtNJ0Q/640?wx_fmt=png&from=appmsg)

GPT-3 这次表现更好，在五次试验中有四次得到了“正确”答案_jklmn （在一次试验中它回答了__jlmn_）。

5\. 最后，我尝试了一个例子，其中要删除的字符（这里是“x”）位于目标字符串的开头。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6j4VbOjvsficSgRn1fPeo3ibVAKJsicibrub8XvMSZvSzg2ZFBMLc0UqicJRw/640?wx_fmt=png&from=appmsg)

GPT-3 根本没有理解这一点；它在所有五次试验中都回答了_xijk 。_

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jBPJrOpfsLFoOKKmHwiaIp1X0DsPnACcWd5B65fRfVLsCoqRNZ7DLtJA/640?wx_fmt=jpeg&from=appmsg)

实验 4：涉及“继承”抽象例子的类比

在这些实验中，我们研究了涉及各种抽象的继承概念的几个类比。

1\. 首先，我们看看 GPT-3 是否可以从字母后继推广到抽象的“数字”后继。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jHAX1YEAeYvUZichqqkIHweejhN3nVXpAJ1677xFI0ib2VUyXaqB6xERQ/640?wx_fmt=png&from=appmsg)

虽然有时人们很难发现这一点，但一旦指出，人们往往更喜欢答案_jyyqqqq_，即将数字序列 1–2–3 变为 1–2–4。

GPT-3 从未得到过这个答案。以下是它的回应。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6j4XKrejrwLylz3o1vSQicfAQ5Wp6Sx4z8x0DgW8lJJ6YqKib4Gu9M6jrw/640?wx_fmt=png&from=appmsg)

这种概括似乎超出了 GPT-3 的能力。

2\. 那么创建一个抽象的数字序列怎么样？

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jAHicd7ZLngUBkibicdkPy6ZP73u2WHFHQqdTCenm4k4EvpdLlXRHviaq9A/640?wx_fmt=png&from=appmsg)

我们在这里寻找_boocccvvvv_ (1–2–3–4)

GPT-3 的答案：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jrYkwXibRXmnwdsAUzFibrSq1hCPJkRjnic4BiaBtYLu3YlxhIJciaTarvIQ/640?wx_fmt=png&from=appmsg)

GPT-3 似乎无法理解这个概念。我也用另一个例子尝试了这种方法，但 GPT-3 仍然没有用类比中显示的那种“数字序列”做出反应。

3.让我们尝试一种不同类型的抽象的“继承权”。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jAdVNESKY7QGicPtSfHMvlAf0eNPcJ3UAV9qJkLDttib0B1UX83iczMmOQ/640?wx_fmt=png&from=appmsg)

这里的思路是将目标字符串解析为_s — st — stu_。最右边序列的“后继”是 stuv，所以我们要寻找答案_sststuv_（“用其后继替换最右边的元素”）。

GPT-3 得到了这个：它在每次试验中都回答了_sststuv_。

4\. 但它真的理解了我们心中的概念吗？让我们来测试一下，看看它是否可以推广到不同长度的目标字符串。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jEWuUlfOZ4kvSic9IibnHicVl7Bson684sdZeGwT1xVkiau8FBqm26zQBkg/640?wx_fmt=png&from=appmsg)

我们正在寻找的答案是_eefefgefghi_。

GPT-3 在五次试验中有四次都得到了这个答案（有一次它回答了_eefefghi_）。相当不错！

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jBPJrOpfsLFoOKKmHwiaIp1X0DsPnACcWd5B65fRfVLsCoqRNZ7DLtJA/640?wx_fmt=jpeg&from=appmsg)

实验五：没有后继者的信件

作为最后的实验，让我们看一下尝试取“z”的后继的问题。

1\. 一个看似简单的问题。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jA5xqiaAgBfQOW8XdHVJcpWBYZEQ3U279RInl7WkACXNGTL0kAxPMTqA/640?wx_fmt=png&from=appmsg)

大多数人会说_xya_。原始 Copycat 程序无法提供此答案（它没有“循环”字母表的概念），它会给出_xyy_ ; _wyz_ ; 或_xyy_这样的答案。幸运的是，Copycat 能够在一定程度上解释其推理（有关更多详细信息，请参阅上面的参考资料）。

在这一点上，GPT-3 遍布各地。

GPT-3 的答案：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jP1bOphM4WLp2XOibbP5fPZcA77CN84p2n5jYrI0LGxiaRSXIVCiaUALhQ/640?wx_fmt=png&from=appmsg)

2.我们再看一个。

迅速的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6j8YQf3k1VKaHcibwjKM60fbLJKV6Vd3BOiakqOnsZ3Ld0wdyjbtlyASCQ/640?wx_fmt=png&from=appmsg)

GPT-3在五次试验中有四次回答了合理的_xyza （在一次试验中它回答了__xyzaa_）。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jBPJrOpfsLFoOKKmHwiaIp1X0DsPnACcWd5B65fRfVLsCoqRNZ7DLtJA/640?wx_fmt=jpeg&from=appmsg)

结论

我用一组字母串类比问题测试了 GPT-3，这些问题关注的是不同类型的抽象相似性。该程序的表现好坏参半。GPT-3 本身并不是为类比而设计的，令人惊讶的是，它能够很好地处理其中一些问题，尽管在许多情况下它不能很好地概括。此外，当它成功时，它只有在被展示一些“训练示例”之后才会成功。在我看来，这违背了类比的目的，类比可能是人类认知中唯一的“零样本学习”机制——也就是说，你将对一种情况的知识应用到一种新情况中。你（我认为是人类）不是通过研究类比的例子来学习类比的；你只是在做类比。一直都是这样。大多数时候，你甚至没有意识到自己在做类比。（如果你不相信这一点，我建议你读一读道格拉斯·霍夫施塔特和伊曼纽尔·桑德的精彩著作《表面与本质》。）

必须提供像我上面描述的那样的训练示例的问题之一  
是，很难判断 GPT-3 是否真的  
在进行类比，或者它是否在复制目标字符串中的模式  
（即忽略提示中的“如果_字符串 1_更改为_字符串 2_ ”部分  
）。我没有测试过，但这样做会很有趣。

总而言之，GPT-3 的表现通常令人印象深刻且令人惊讶，但它  
也与我们在当今最先进的 AI  
系统中看到的许多情况相似：令人印象深刻、看似智能的表现中夹杂着  
非人类的错误，而且没有透明度说明它_为何_表现良好  
或犯了某些错误。而且通常很难判断系统是否  
真正学会了我们试图教给它的概念。

  
对于标题中的问题——GPT-3 能进行类比吗？我没有明确的答案。在某些情况下，它似乎可以进行类比，  
但我认为它并没有做任何类似人类的类比或  
概念抽象的事情。我的直觉是，要实现  
类比的稳健表现，需要一些  
与 GPT-3 所采用的统计语言模型方法截然不同的东西。

与此类文章一样，最后我向 GPT-3 本身提出这个问题：

提示：像 GPT-3 这样的语言模型可以进行类比吗？

GPT-3：_谷歌破解了制作语言模型的密码，该模型可以进行类比，而且做得相当好，这一消息引起了褒贬不一的反应。一方面，这是自然语言处理和人工智能的重大突破。另一方面，很难看出这与语言有什么关系。_

触碰！

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ6Cb1WxO0jwtNUbGqleK6jBPJrOpfsLFoOKKmHwiaIp1X0DsPnACcWd5B65fRfVLsCoqRNZ7DLtJA/640?wx_fmt=jpeg&from=appmsg)

注意：我对这篇文章进行了简短的后续评论，其中包含一些常见问题的答案。