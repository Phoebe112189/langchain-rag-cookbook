---
eid: 295de12b0e8c
is_stale: false
matched_chains:
- core:英伟达
- optical:TFC
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:20'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhI36HXhmgZKuUohCBmg2HusjCbfGyqCGbpwfTfCqJDktY30PwUdVRFp62UD7rCib2CdeqquHCN1yeQ/0?wx_fmt=jpeg)

用图表追踪 Transformer
=================

艾瑞克西尔伯斯坦 艾瑞克西尔伯斯坦 [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

您到底输入了什么，您到底得到了什么，以及如何用它生成文本？
-----------------------------

上周，我收听了英伟达的 Acquired节目。该节目讨论了 transformers：GPT 中的T以及 21 世纪最伟大发明的候选者。

走在 Beacon 街上，听着，我在想，我理解 transformers，对吧？你在训练期间屏蔽 token，你有这些注意力头来学习连接文本中的概念，你预测下一个单词的概率。我从 Hugging Face 下载了 LLM 并玩了玩。在“聊天”部分被解决之前，我在早期使用过 GPT-3。在 Klaviyo，我们甚至在我们的主题行助手中构建了第一个由 GPT 驱动的生成式 AI 功能。很久以前，我曾开发过一个由旧式语言模型驱动的语法检查器。所以也许吧。

Transformer 是由谷歌的一个团队发明的，该团队致力于自动翻译，例如从英语翻译成德语。它在 2017 年被引入世界，发表在现在著名的论文《Attention Is All You Need 》中。我打开论文，看了图 1：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusE6biavuUV3hsx3VRvVv5el3viczoGaQI9cXewhKiajVZot50so0uXf1SA/640?wx_fmt=png&from=appmsg)

图 1 来自《Attention Is All You Need》

嗯……如果我理解了，那也只是在最粗略的层面上。我越看图表、读论文，就越意识到我没有理解细节。以下是我写下的几个问题：

*   在训练期间，输入是英语的标记句子，输出是德语的标记句子吗？
    
*   训练批次中的每个项目到底是什么？
    
*   为什么要将输出输入模型，以及“掩蔽多头注意力”如何足以通过从输出中学习输出来防止作弊？
    
*   多头注意力到底是什么？
    
*   损失究竟是如何计算的？不可能是取一个源语言句子，翻译整个句子，然后计算损失，这没有意义。
    
*   训练之后，你到底输入什么来生成翻译？
    
*   为什么有三个箭头进入多头注意力块？
    

我确信这些问题对于两类人来说很简单，而且听起来很幼稚。第一类是那些已经在使用类似模型（例如 RNN、编码器-解码器）做类似事情的人。当他们阅读论文时，他们一定立刻明白了 Google 团队取得了什么成就以及他们是如何做到的。第二类是更多人，他们意识到 Transformer 在过去七年中的重要性，并花时间了解细节。

好吧，我想学习，我认为最好的方法是从头开始构建模型。我很快就迷失了方向，转而决定追踪别人写的代码。我找到了这个很棒的笔记本，它解释了这篇论文并在 PyTorch 中实现了这个模型。我复制了代码并训练了模型。我把所有东西（输入、批次、词汇表、维度）都保存得很小，这样我就可以追踪每一步发生的事情。我发现在图表上标注维度和张量有助于我把事情理顺。当我完成的时候，我对上述所有问题都有了很好的答案，我会在看完图表后再回答这些问题。

以下是我笔记的整理版本。此部分中的所有内容都用于训练单个小批次，这意味着不同图表中的所有张量都放在一起。

为了让事情变得简单，并从笔记本中复制一个想法，我们将训练模型来复制标记。例如，一旦训练完成，“dog run”应该翻译为“dog run”。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusqPchySUKMtaNt3A4AoAHR9RRzUfDHhicZcgXh6WKRfoFiab7WMDDxIeg/640?wx_fmt=png&from=appmsg)

换句话说：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2Hushb0LJHuNQZbp5B607XKCc0GmVfBdyV9yGazlj5FrfqOK0du7rTcpKA/640?wx_fmt=png&from=appmsg)

这里尝试用语言来描述图表上张量维度（以紫色显示）目前的含义：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusiakribjNwBH3ahOe54QVN867pcdLnxS1r53IkWVmfibC0HOrCGobBAWQg/640?wx_fmt=png&from=appmsg)

超参数之一是_d-model_，在论文的基础模型中它是 512。在这个例子中，我把它设为 8。这意味着我们的嵌入向量长度为 8。下面是主图，其中在很多地方标记了尺寸：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2Hus1Nic8hWcWZOgK2Cw6apfOyPwjmxnSt7fib7dZ0eXzaI2dboLWrxeqyTw/640?wx_fmt=png&from=appmsg)

让我们放大编码器的输入：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusuhpCiahGzdiaficeWBo0XOOUwjmwAUrc0okiaV1r4g9kKHWicdBicZicjIricQ/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2Hus6yiaaI7mxQBuaicnTlaRZ9HIMvgdO7AqUsXuvC9mhuKVuaGOXiadXrk0w/640?wx_fmt=png&from=appmsg)

图中所示的大多数块（添加和规范、前馈、最终线性变换）仅作用于最后一个维度（8）。如果仅发生这种情况，那么模型将只能使用序列中单个位置的信息来预测单个位置。它必须在某个地方“混合”各个位置，而这种神奇的效果发生在多头注意力块中。

让我们放大编码器内的多头注意力模块。对于下图，请记住，在我的示例中，我将超参数_h_（头数）设置为2。（在论文的基础模型中，它是 8。）

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusGW6wotqQSIToI6UW4kGqVEfUGJzHxibPnfia6JaFVXSOGIUjqPphIXDQ/640?wx_fmt=png&from=appmsg)

图 2 摘自《Attention Is All You Need》，附作者注释

(2,3,8) 是如何变成 (2,2,3,4) 的？我们进行了线性变换，然后取结果并将其拆分为头部数 (8 / 2 = 4)，并重新排列张量维度，以便我们的第二个维度是头部。让我们看一些实际的张量：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2Hus5vJoP1KBibyicEQllnGpFQjqqX0kymKBQpFA3eKjEpIadI2hjia0wE5LQ/640?wx_fmt=png&from=appmsg)

我们还没有做任何将位置间信息混合的事情。接下来将在缩放点积注意块中发生。“4”维和“3”维最终会接触。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusqcTBDbniaOCWfDPWNByW50ibzZ4Wibkj99RicywDQib2Tx45TibomtfCTicPA/640?wx_fmt=png&from=appmsg)

图 2 摘自《Attention Is All You Need》，附作者注释

让我们看一下张量，但为了更容易理解，我们只查看批次中的第一个项目和第一个头。换句话说，Q\[0,0\]、K\[0,0\] 等。其他三个也会发生同样的事情。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HuszauuDKYFbyhcVXGZf1XyJJoKAWwNQTBlFEKXz6VXnEDfu9F6bsTJjg/640?wx_fmt=png&from=appmsg)

让我们看一下 softmax 的输出和 V 之间的最终矩阵乘法：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusxwaVxwvRacmJGK53x99DyCEP3ELK8kVB6prlUOgvfmGibh0XG42fIRA/640?wx_fmt=png&from=appmsg)

从头开始，我们可以看到，直到进行乘法运算之前，V 中一直到我们最初的句子“<start> dog run”的三个位置都只是独立操作。这次乘法运算首次融合了来自其他位置的信息。

回到多头注意力图，我们可以看到 concat 将每个头的输出重新组合在一起，因此每个位置现在都由长度为 8 的向量表示。请注意，concat 之后但在线性之前的张量中的1.8和\-1.1与上面显示的缩放点积注意力输出的批次中第一个项目的第一个头的第一个位置的向量中前两个元素的1.8和\-1.1相匹配。（接下来的两个数字也匹配，但它们被省略号隐藏了。）

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2Hus5DdBIV3qROCtnmGsYWGEp1qQqScUOXM0Z0Xkk7RQOKUjhibt7NtNBaQ/640?wx_fmt=png&from=appmsg)

现在让我们缩小到整个编码器：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusiclorNXt0yhtibD3UNRSHsKhxPwMh0ykJSB0vLA7rslIj8K7RQUb9BfA/640?wx_fmt=png&from=appmsg)

起初我以为我需要详细追踪前馈模块。它在论文中被称为“位置前馈网络”，我认为这意味着它可能会将信息从一个位置带到它右边的位置。然而，事实并非如此。“位置”意味着它在每个位置上独立运行。它对每个位置进行从 8 个元素到 32 个元素的线性变换，执行 ReLU（最大值为 0 和数字），然后进行另一次线性变换回到 8。（这是我们的小例子。在论文的基础模型中，它从 512 变为 2048，然后回到 512。这里有很多参数，可能这就是大量学习发生的地方！）前馈的输出回到 (2,3,8)。

暂时放下我们的玩具模型，下面是论文中编码器在基础模型中的样子。输入和输出维度匹配，非常好！

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusXQr7nPWUp58icXxeor4gibzymUcdFzWga6HicSBPbIxr7O0FjCyCpvG9w/640?wx_fmt=png&from=appmsg)

现在让我们把镜头完全缩小，这样我们就能看到解码器了。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusdYxXko9ytDhf5lxN4sQmpeqVxlFApSnjGXjDchCq7bchZUoHTrbv5w/640?wx_fmt=png&from=appmsg)

我们不需要追踪解码器端的大部分内容，因为它与我们刚刚在编码器端看到的非常相似。但是，我标记为A和B 的部分是不同的。A不同，因为我们进行了屏蔽多头注意力。这一定是在训练时不“作弊”的魔法发生的地方。B我们稍后再讨论。但首先让我们隐藏内部细节，并记住我们希望从解码器中得到什么的大局。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2Husr6E7Rypjv2HTicMxS7U5tnia7x8MPnEed957aVKgvDTheQwBFibY7PaZQ/640?wx_fmt=png&from=appmsg)

为了真正说明这一点，假设我们的英语句子是“she pet the dog”，翻译后的 Pig Latin 句子是“eshay etpay ethay ogday”。如果模型有“eshay etpay ethay”并试图想出下一个单词，“ogday”和“atcay”都是高概率选择。考虑到“she pet the dog”完整英语句子的上下文，它确实应该能够选择“ogday”。但是，如果模型可以在训练期间看到“ogday”，它就不需要学习如何使用上下文进行预测，它只需学习复制即可。

让我们看看掩码是如何做到这一点的。我们可以略过前面的内容，因为A的第一部分与之前完全相同，它应用线性变换并将事物拆分为头部。唯一的区别是，进入缩放点积注意部分的维度是 (2,2,2,4) 而不是 (2,2,3,4)，因为我们的原始输入序列长度为 2。这是缩放点积注意部分。正如我们在编码器端所做的那样，我们只查看批次中的第一个项目和第一个头部。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2Hus7bZliansfm9CzATnNcIS3ZsoOATDOsiaIqiaPSyg24lOkiamCvBmxaqibwg/640?wx_fmt=png&from=appmsg)

这次我们有了掩码。让我们看看 softmax 的输出和 V 之间的最终矩阵乘法：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusX4Ouk7f9NoU9ejEibTJmAAibibGLku4NXKRyO1nPYOV2XMHic8aXX4BJ5w/640?wx_fmt=png&from=appmsg)

现在我们准备看看B，即解码器中的第二个多头注意力模块。与其他两个多头注意力模块不同，我们不会输入三个相同的张量，因此我们需要考虑什么是 V、什么是 K、什么是 Q。我用红色标记了输入。我们可以看到 V 和 K 来自编码器的输出，维度为 (2,3,8)。Q 的维度为 (2,2,8)。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusBrBsltxhG3m35P2xrOKFEpIbSS4eBMwZ37q18XLic5I09PXljFKJoqA/640?wx_fmt=png&from=appmsg)

和之前一样，我们直接跳到缩放点积注意力部分。V 和 K 的维度为 (2,2,3,4)，这很合理，但也容易让人困惑——批次中的两个项目、两个头部、三个位置、长度为 4 的向量，而 Q 的维度为 (2,2,2,4)。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2Husjx4OhibNd0xSXzQcss4zYHXpJXduxPQTib99Zp2ptbd3VLXybXOf1wfg/640?wx_fmt=png&from=appmsg)

尽管我们“读取”编码器输出，其中“序列”长度为 3，但不知何故，所有矩阵数学运算都能计算出来，最终我们得到了所需的维度 (2,2,2,4)。让我们看看最终的矩阵乘法：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HuspnOe6k9DZvR8xaibX4vq1mmwkbUpAWak6icXa94vLGiabQWZhzAicWFLwQ/640?wx_fmt=png&from=appmsg)

每个多头注意力模块的输出被加在一起。让我们跳过这一步，看看解码器的输出并将其转化为预测：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusTHK0HWwvUXQNM8178lU3icvlG1N0cFP4ppnXTG7JB3OQLJxVeY6yNkQ/640?wx_fmt=png&from=appmsg)

线性变换将我们从(2,2,8)转换为(2,2,5)。可以将其视为反转嵌入，只不过我们不是从长度为 8 的向量转换为单个标记的整数标识符，而是转换为 5 个标记的词汇表的概率分布。我们这个小例子中的数字让这看起来有点搞笑。在论文中，这更像是当他们将英语转换为德语时，从大小为 512 的向量转换为 37,000 个词汇表。

我们稍后会计算损失。不过，首先，即使只是一眼看去，你也能了解模型的运行情况。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2Hus4gzm8e21YlDkmFRXTYJLGDT4jWw8r2dQCRZFh4V6uo3TeNWtQuYjsg/640?wx_fmt=png&from=appmsg)

它答对了一个标记。这并不奇怪，因为这是我们的第一批训练，而且都是随机的。这个图表的一个好处是它清楚地表明这是一个多类分类问题。类别是词汇表（在本例中是 5 个类别），这是我之前感到困惑的地方，我们对翻译后的句子中的每个标记进行一次预测（并评分），而不是每个句子进行一次预测。让我们进行实际的损失计算。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HuszFmMQCFVtbbAeyfP8sN9vKC0vTDELcLQxZiaCfiaVdW2AVOzKfrfS42Q/640?wx_fmt=png&from=appmsg)

例如，如果 -3.2 变成 -2.2，我们的损失就会减少到 5.7，朝着期望的方向发展，因为我们希望模型了解第一个标记的正确预测是 4。

上图没有考虑标签平滑。在实际论文中，损失计算会平滑标签并使用 KL 散度损失。我认为，当没有平滑时，这与交叉熵相同或相似。这是与上图相同的图表，但带有标签平滑。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2Hus9tcZN76gr6py4yZpMSEZpmYrOqJsJicIqBwuTZHEliaHqcaKFdTJNRsA/640?wx_fmt=png&from=appmsg)

让我们快速看一下编码器和解码器中正在学习的参数数量：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HuszhyBiaDc0sL0JWOlMYIVKsyJV42krl1xUsGlc6Sj1eqn4HkxW7vNG4g/640?wx_fmt=png&from=appmsg)

作为健全性检查，我们的玩具模型中的前馈块具有从 8 到 32 再回到 8 的线性变换（如上所述），因此 8 \* 32（权重）+ 32（偏差）+ 32 \* 8（权重）+ 8（偏差）= 52。请记住，在论文中的基础模型中，_d-model_为 512，_d-ff_为 2048，并且有 6 个编码器和 6 个解码器，因此参数会更多。

使用经过训练的模型
=========

现在让我们看看如何输入源语言文本并输出翻译文本。我仍然使用一个通过复制标记来训练“翻译”的玩具模型，但与上面的例子不同，这个模型使用的词汇量为 11，_d-model_为 512。（上面我们的词汇量为 5，_d-model_为 8。）

首先我们来翻译一下。然后我们看看它是如何工作的。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusuZ3lkGDdwSUl33Ex2VaoWiaSxwFQljod8IxzVmWLjBWTJay5WNaUasA/640?wx_fmt=png&from=appmsg)

第一步是将源句子输入编码器并保留其输出，在本例中是一个维度为 (1, 10, 512) 的张量。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusJguTAjVAoCFU31EJHtrLWaicQCUHoNFfghGZPolzuZ87t4gu8efTdxA/640?wx_fmt=png&from=appmsg)

第二步是将输出的第一个 token 送入解码器并预测第二个 token。我们知道第一个 token，因为它始终是 <start> = 1。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusCWAqhwrOIBRcpbC8Sbz7DicrIj2iamnVao2scYxjGWsn2RQzLKMrv1Og/640?wx_fmt=png&from=appmsg)

在论文中，他们使用集束大小为 4 的集束搜索，这意味着我们会考虑此时概率最高的 4 个标记。为了简单起见，我将改用贪婪搜索。您可以将其视为集束大小为 1 的集束搜索。因此，从图的顶部读出，概率最高的标记是数字5。（上面的输出是概率的对数。最高概率仍然是最高数字。在本例中是 -0.0，实际上是 -0.004，但我只显示了一位小数。该模型非常确信 5 是正确的！exp(-0.004) = 99.6%)

现在我们将 \[1,5\] 输入解码器。（如果我们使用波束大小 2 进行波束搜索，我们可以输入包含 \[1,5\] 和下一个最有可能的 \[1,4\] 的批次。）

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2Hus4Ia3ptC2WMXHzmAoOFX8gsCb6M4IvcfbUcgjE9j1wPuAnh0cXsXhHg/640?wx_fmt=png&from=appmsg)

现在我们输入\[1,5,4\]：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI36HXhmgZKuUohCBmg2HusqqhVZjVZPPOLicHQsaVB0m88aBSEFUBEGBcHnvhmibuYQlNZHg7xia2rw/640?wx_fmt=png&from=appmsg)

并得到3。依此类推，直到我们得到一个表示句子结束的标记（不存在于我们的示例词汇表中）或达到最大长度。

回到上面的问题
=======

现在我基本上可以回答我最初的问题了。

在训练期间，输入是英语的标记句子，输出是德语的标记句子吗？
=============================

是的，或多或少。

训练批次中的每个项目到底是什么？
================

每项内容对应一个翻译句对。

*   项目的“x”分为两部分。第一部分是源句子的所有标记。第二部分是目标句子中除了最后一个标记之外的所有标记。
    
*   项目的“y”（标签）是目标句子中除第一个标记之外的所有标记。由于源和目标的第一个标记始终是 <start>，因此我们不会浪费或丢失任何训练数据。
    

有点微妙的是，如果这是一项分类任务，假设模型必须拍摄一张图片并输出一个类别（房屋、汽车、兔子等），我们会认为批次中的每个项目都为损失计算贡献了一个“分类”。然而，在这里，批次中的每个项目都会为损失计算贡献 (number\_of\_tokens\_in\_target\_sentence — 1) 个“分类”。

为什么要将输出输入模型，以及“掩蔽多头注意力”如何足以通过从输出中学习输出来防止作弊？
===========================================

您输入输出，这样模型就可以学会根据源句子的含义和迄今为止翻译的单词来预测翻译。尽管模型中有很多事情要做，但信息在位置之间移动的唯一时间是在注意步骤中。虽然我们确实将翻译后的句子输入到解码器中，但第一次注意计算使用掩码将我们预测位置以外的所有信息归零。

多头注意力到底是什么？
===========

我可能应该问一下注意力到底是什么，因为这是更核心的概念。多头注意力意味着将向量分成几组，对各组进行注意力处理，然后将各组重新组合在一起。例如，如果向量的大小为 512，并且有 8 个头，则注意力将独立地集中在 8 个组上，每个组包含一整批完整位置，每个位置都有一个大小为 64 的向量。如果你仔细观察，你就会发现每个头最终都能学会关注某些相关概念，就像著名的可视化效果中展示的头如何学习代词所指的单词一样。

损失究竟是如何计算的？不可能是取一个源语言句子，翻译整个句子，然后计算损失，这没有意义。
============================================

对。我们不是一次性翻译完整句子并计算整体句子相似度或类似的东西。损失的计算方式与其他多类分类问题一样。类别是我们词汇表中的标记。诀窍在于我们仅使用当时应该拥有的信息独立预测目标句子中每个标记的类别。标签是我们目标句子中的实际标记。使用预测和标签，我们使用交叉熵计算损失。（实际上，我们“平滑”标签以说明它们不是绝对的，同义词有时也可以同样有效。）

训练之后，你到底输入什么来生成翻译？
==================

您无法输入某些内容并让模型在一次评估中吐出翻译。您需要多次使用该模型。首先将源句子输入到模型的编码器部分，并获得以某种抽象、深刻的方式表示其含义的句子的编码版本。然后，您将该编码信息和起始标记 <start> 输入到模型的解码器部分。这样您就可以预测目标句子中的第二个标记。然后，您输入 <start> 和第二个标记来预测第三个标记。重复此操作，直到得到完整的翻译句子。（但实际上，您会为每个位置考虑多个高概率标记，每次输入多个候选序列，并根据总概率和长度惩罚选择最终的翻译句子。）

为什么有三个箭头进入多头注意力块？
=================

我猜有三个原因。1) 展示解码器中的第二个多头注意力块的部分输入来自编码器，部分输入来自解码器中的前一个块。2) 暗示注意力算法的工作原理。3) 暗示在实际注意力发生之前，三个输入中的每一个都会经历自己独立的线性变换。

结论
==

它太漂亮了！如果它不是那么有用，我可能不会这么想。我现在能体会到人们第一次看到这个东西工作时的感觉。这个优雅且可训练的模型可以用很少的代码来表达，它学会了如何翻译人类语言，并击败了几十年来建立的复杂机器翻译系统。它太神奇、太聪明、太不可思议了。你可以看到下一步是说，忘掉翻译的句子对，让我们在互联网上的每一段文本上使用这种技术——法学硕士就此诞生！

（我敢打赌上面肯定有一些错误。请告诉我。）

_除非另有说明，所有图片均由作者拍摄，或包含作者对来自__《Attention Is All You Need》_的图表的注释。