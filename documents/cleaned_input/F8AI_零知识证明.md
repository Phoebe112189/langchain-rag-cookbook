---
eid: fa2d351413c1
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1ZYm9Ryj4JTXTBSvXCCMrZia4ADgvagTA9r0Mo9iaCWVDOWdwBvBS4vRw/0?wx_fmt=jpeg)

零知识证明
=====

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

我们发布了关于零知识证明的视频（https://www.youtube.com/watch?v=Otvcbw6k4eo）！

令人惊讶的是，制作这个视频花费了大量精力。着色的零知识证明是那些事后看来非常简单和干净的算法之一。但这只是一种假象——实际上幕后还有很多事情发生。我们很难决定要深入到什么程度以及要讨论哪些应用。最后，视频涵盖了所有内容，我希望不同的观众能找到激发他们好奇心的东西。如果是这样的话，你一定要看看一些更慢、更深入的资料；零知识证明实际上太难了，无法从 20 分钟的视频中理解它们。例如，以下关于密码学的书就是一本经典书籍：https://www.wisdom.weizmann.ac.il/~oded/foc.html

以下是视频中未出现的主题的列表。

1\. 如何降低对着色的可满足性？
-----------------

我们指出，几乎所有问题都可以归结为 3 色问题。这与我们关于 NP 完全性的视频密切相关——许多问题可以表述为“_这是一个（多项式时间）算法检查解决方案：你能找到它接受的输入吗？_ ”这样的算法可以表示为一个电路，每个电路都可以被认为是布尔变量约束的集合——即可满足性问题。

以下是如何将具体的可满足性问题转换为使用三种颜色的图形着色。下图显示了一个可满足性问题，要求我们将二进制变量设置为某些值以满足公式。我们假设问题中的每个约束都是几个变量或它们的否定的析取；任何可满足性问题都可以转换成这种形式。1公式下方是一个等效的图 3 着色问题。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1K9GfE81Ah0uLuDH1AdYoBt3eyR6y8MaUC2NZsjjAIwjqxhkkgVIGgQ/640?wx_fmt=png&from=appmsg)

以下是该图的解释：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1L5WSYpId6npeLKKJjeI9GY7zUkfQYYJ6zyB4jfPIjYQhQThR0xNK7A/640?wx_fmt=png&from=appmsg)

### 图表各部分的解释：

每个部分（通常称为小工具）在将可满足性问题转化为着色问题时发挥着特定的作用。

#### 三角形小工具：

有一个三角形，每个顶点必须用三种颜色中的一种来着色。在第二张图片中，我已经用红色、蓝色和绿色为三角形的节点着色。这使得谈论着色变得更加简单；我们可以说“这个节点必须是绿色”，而不是说“这个节点必须与三角形顶部节点的颜色相同”。

#### 变量小工具：

我们用两个节点之间的边来表示每个变量。所有这些节点都连接到绿色节点，这意味着在任何有效的解决方案中，边要么是红蓝相间，要么是蓝红相间。这表示变量是真还是假。

#### 子句小工具：

  
对于像![x_1](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1g1jl9Fl060TAND3CsoetrkPazZV4TbbKIFyuawxNH2huiankT5fQL0g/640?wx_fmt=png&from=appmsg) OR ![x_2](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1bkaiacbrRJX5dVRjvsXrfFOUqsjRh00FZ5ZabcQzm50dOPVibjB2cC4Q/640?wx_fmt=png&from=appmsg) OR ![x_3](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1RTeKq9h1hia7iaxiaenuSYlfnLgLx2pcFgUBy9qTWDXPMFQFlSqjHYY6w/640?wx_fmt=png&from=appmsg)  这样的子句，我们将其视为“_唯一禁止的组合是” ![x_1 = \text{FALSE},\; x_2 = \text{FALSE},\; x_3 = \text{FALSE}](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1lFPibynClJuapUfl0zsvrcgiaHmU43QF6ichSpXchibFYibRFgNJymIPu8g/640?wx_fmt=png&from=appmsg)。_我们的任务是构建一个可以消除这个禁止组合同时允许所有其他组合的小工具。方法如下：如果和都![x_1](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1g1jl9Fl060TAND3CsoetrkPazZV4TbbKIFyuawxNH2huiankT5fQL0g/640?wx_fmt=png&from=appmsg)为![x_2](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1bkaiacbrRJX5dVRjvsXrfFOUqsjRh00FZ5ZabcQzm50dOPVibjB2cC4Q/640?wx_fmt=png&from=appmsg)假（表示为红蓝色边缘），则标记为![x_1](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1g1jl9Fl060TAND3CsoetrkPazZV4TbbKIFyuawxNH2huiankT5fQL0g/640?wx_fmt=png&from=appmsg)OR![x_2](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1bkaiacbrRJX5dVRjvsXrfFOUqsjRh00FZ5ZabcQzm50dOPVibjB2cC4Q/640?wx_fmt=png&from=appmsg)的节点必须是蓝色。同样，标记为![x_1](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1g1jl9Fl060TAND3CsoetrkPazZV4TbbKIFyuawxNH2huiankT5fQL0g/640?wx_fmt=png&from=appmsg)OR ![x_2](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1bkaiacbrRJX5dVRjvsXrfFOUqsjRh00FZ5ZabcQzm50dOPVibjB2cC4Q/640?wx_fmt=png&from=appmsg) OR ![x_3](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1RTeKq9h1hia7iaxiaenuSYlfnLgLx2pcFgUBy9qTWDXPMFQFlSqjHYY6w/640?wx_fmt=png&from=appmsg) 的节点必须是蓝色。您可以验证任何其他组合是否可接受。  

2\. 我最喜欢的定理
-----------

在视频的最后，我们提到零知识证明解决了“没有可信权威能做什么？”的问题。“可信权威”是指每个人都相信诚实并保守秘密的人，例如银行、国家或软件公司。零知识证明表明，我们可以在没有任何可信权威的情况下完成某些任务。

但零知识证明只涉及“让别人相信我能做某事”这类任务。我们可以更有野心！例如：

*   **如果没有可信权威，我们怎么投票？**
    
      
    在州选举中，我们相信州政府会诚实计票，同时保护隐私。但这里有一个不切实际的希望：是否有一个分布式系统可以在不依赖任何可信权威的情况下做同样的事情？
    
*   **如果没有银行，我们如何保管和兑换货币？**
    
      
    在金融交易中，我们相信银行会诚实地处理我们的资金，同时保护我们的隐私。同样，分布式系统可以在不依赖银行的情况下实现同样的目标吗？
    

事实证明，对于这两个问题以及所有类似问题，答案都是肯定的，至少在理论上是这样。在第二种情况下，实现方式是（臭名昭著的）加密货币。还有一些区块链协议试图实现安全的私人投票。

所有这些都是可能的，这一事实得到了我最喜欢的理论计算机科学定理之一的支持，该定理在引入零知识证明几年后得到证实。这篇论文名为《如何玩任何智力游戏》，作者是 Goldreich（我开头链接的那本书就是他写的）、Micali（我在麻省理工学院时办公室离他很近，但遗憾的是从未在那里见过他）和 Wigderson（最近获得图灵奖，他在密码学方面的工作，例如这篇论文，被引用是获奖原因之一）。

他们的定理使用了拜占庭将军问题的设置（我们在之前的视频中介绍过）。在这个问题中，一群将军想要协调——在我们的基本情况下，每个将军都从 1 位信息开始，他们想要就一个共同的信息达成一致。然而，该定理的设置更为通用——每个将军都从一些信息开始![x_i](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1AY6fBkFdNzcTaMXnKZ2062XMeosIkaiaItY3wEy6ENZ7AcJCkqjBsJQ/640?wx_fmt=png&from=appmsg)，他们一起想要模拟一个![一个](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1dWnianIvEHyhfpXAj0CXV7Mib9x2DrsamS4gF94BhDib7VkhoIyZsphNg/640?wx_fmt=png&from=appmsg)接受输入![x_1, x_2, \ldots, x_n](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1Jia7TvePhib5EcQBBibUVgCHA29mQwEtrMVthDGe3UsCWQsY2oYsib3CPw/640?wx_fmt=png&from=appmsg)并输出一些结果的算法![是](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1y90uu4LQibdds0Z1pjpMuK53OdAlb4NYviaHTgR85Y64jic9m0iaRtM8DA/640?wx_fmt=png&from=appmsg)。例如，如果![一个](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1dWnianIvEHyhfpXAj0CXV7Mib9x2DrsamS4gF94BhDib7VkhoIyZsphNg/640?wx_fmt=png&from=appmsg)是一个计票算法，每个![x_i](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1AY6fBkFdNzcTaMXnKZ2062XMeosIkaiaItY3wEy6ENZ7AcJCkqjBsJQ/640?wx_fmt=png&from=appmsg)代表将军![我](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1lHHNNI43klMFC0icqsoQ37W1HHBlujjB5gZqDicFgmjD5UObCmibqrgtQ/640?wx_fmt=png&from=appmsg)投票给谁，![是](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1y90uu4LQibdds0Z1pjpMuK53OdAlb4NYviaHTgR85Y64jic9m0iaRtM8DA/640?wx_fmt=png&from=appmsg)是当选的候选人。我们想要一个分布式的算法模拟，![一个](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1dWnianIvEHyhfpXAj0CXV7Mib9x2DrsamS4gF94BhDib7VkhoIyZsphNg/640?wx_fmt=png&from=appmsg)使得：

*   每位将军的输入![x_i](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1AY6fBkFdNzcTaMXnKZ2062XMeosIkaiaItY3wEy6ENZ7AcJCkqjBsJQ/640?wx_fmt=png&from=appmsg)都是保密的（除了通过公开而泄露的信息![是](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1y90uu4LQibdds0Z1pjpMuK53OdAlb4NYviaHTgR85Y64jic9m0iaRtM8DA/640?wx_fmt=png&from=appmsg)）。
*   即使一部分将军是叛徒，试图破坏忠诚将军的模拟![一个](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1dWnianIvEHyhfpXAj0CXV7Mib9x2DrsamS4gF94BhDib7VkhoIyZsphNg/640?wx_fmt=png&from=appmsg)或从忠诚将军那里获取信息，这种隐私仍然有效。

例如，如果将军中有一个受信任的权威机构（比如说，一个普遍受信任的女王），我们可以让每个将军![x_i](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1AY6fBkFdNzcTaMXnKZ2062XMeosIkaiaItY3wEy6ENZ7AcJCkqjBsJQ/640?wx_fmt=png&from=appmsg)向她发送，让她模拟![一个](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1dWnianIvEHyhfpXAj0CXV7Mib9x2DrsamS4gF94BhDib7VkhoIyZsphNg/640?wx_fmt=png&from=appmsg)，然后宣布![是](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1y90uu4LQibdds0Z1pjpMuK53OdAlb4NYviaHTgR85Y64jic9m0iaRtM8DA/640?wx_fmt=png&from=appmsg)。但是 Goldreich、Micali、Wigderson 的定理表明，对于任何算法，无需任何受信任的权威机构也可以完成同样的操作![一个](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1dWnianIvEHyhfpXAj0CXV7Mib9x2DrsamS4gF94BhDib7VkhoIyZsphNg/640?wx_fmt=png&from=appmsg)。

零知识证明是该证明的重要组成部分，这也许并不奇怪。其粗略想法是在![一个](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1dWnianIvEHyhfpXAj0CXV7Mib9x2DrsamS4gF94BhDib7VkhoIyZsphNg/640?wx_fmt=png&from=appmsg)将军之间分割模拟，以便每个将军执行的数据计算如果没有其他人在做什么的话是没有意义的。例如，可能会要求一位将军“_从将军 8 和 42 那里接收两个数字，将它们相加，然后将结果发送给将军 4_ ”。使用承诺方案和零知识证明，将军可以说服其他人他正确地执行了此计算，而无需透露实际数字。这样，我们可以让所有将军在模拟中保持协调![一个](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1dWnianIvEHyhfpXAj0CXV7Mib9x2DrsamS4gF94BhDib7VkhoIyZsphNg/640?wx_fmt=png&from=appmsg)，而每个将军只做整体计算的一小部分，无法真正说明全局发生了什么。

在实践中，仅仅遵循这个定理来实现加密货币将是非常低效的。尽管如此，这个定理是一个强有力的理论结果，表明许多任务可以在没有可信权威的情况下完成。此外，零知识证明在区块链实践中得到使用。例如，你可以用它们来实现私人交易。——在典型的区块链上，所有交易都是公开的，但有了零知识证明，你可以证明你有足够的资金进行交易，而无需透露你的余额。还有一些方法可以使用零知识证明通过在链下验证某些要求来加速区块链（据我所知，人们实际上对第二个应用更感兴趣）。

非交互式证明
------

我们的零知识证明是交互式的，即证明者和验证者之间的来回对话。这种方法在实践中并不理想；例如，如果你想向许多人证明同一个事实，该怎么办？如果证明者可以简单地发布一份每个人都可以验证的文档，那就更好了。这被称为非交互式证明，也是我们通常对证明的看法。

我认为一个事实并不为人所知，那就是我们的协议的交互性不是固有的，可以很容易地被消除。方法如下：

首先，想象存在一个有时被称为信标的东西——每个人都可以观察到的公共随机源。例如，你可以想象一颗遥远的恒星发出我们在地球上测量的光，我们都同意如何将信号强度的微小波动转换成随机比特流。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1BDkqXN82W9F6yWBjEM2HvI4soAOad56QPDlXQcszEI61Vo5Q1GQFEA/640?wx_fmt=jpeg&from=appmsg)

在这种情况下，我们可以按如下方式“实现”验证器：我们选择信标在某个时间发出的随机位![吨](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1j1y6sXU3atHpef8X7unOWE6liabMS5cPcBhludDUbDks1OdxthoC44Q/640?wx_fmt=png&from=appmsg)，并使用这些位模拟验证器发出的随机挑战。最后，我们的证明是证明者和验证者之间对话的记录，以及时间![吨](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1j1y6sXU3atHpef8X7unOWE6liabMS5cPcBhludDUbDks1OdxthoC44Q/640?wx_fmt=png&from=appmsg)。任何验证者都可以检查记录是否有效，以及验证者是否在时间使用了来自信标的随机位![吨](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1j1y6sXU3atHpef8X7unOWE6liabMS5cPcBhludDUbDks1OdxthoC44Q/640?wx_fmt=png&from=appmsg)。

这就是非交互式证明。有一些微妙的问题，比如我们试图利用某个特定时间来作弊的可能性，而![吨](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1j1y6sXU3atHpef8X7unOWE6liabMS5cPcBhludDUbDks1OdxthoC44Q/640?wx_fmt=png&from=appmsg)随机比特流对于该特定时间具有一些有用的特性。然而，在我们的协议中，在特定时间内成功作弊的概率![吨](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1j1y6sXU3atHpef8X7unOWE6liabMS5cPcBhludDUbDks1OdxthoC44Q/640?wx_fmt=png&from=appmsg)极低，我们可以将其降低到如此低的水平，以至于即使考虑到所有可能的![吨](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1j1y6sXU3atHpef8X7unOWE6liabMS5cPcBhludDUbDks1OdxthoC44Q/640?wx_fmt=png&from=appmsg)，我们作弊的总体可能性仍然可以忽略不计。

实际上，你甚至不需要信标。相反，如果协议有![n](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1gT7OVVgUS3Fm9UWPUHubvDcR3ND7aDPxQrn6jaurKk6NgCupLlAIpQ/640?wx_fmt=png&from=appmsg)轮次，则首先向图提交![n](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1gT7OVVgUS3Fm9UWPUHubvDcR3ND7aDPxQrn6jaurKk6NgCupLlAIpQ/640?wx_fmt=png&from=appmsg)时间并记录所有提交以形成字符串![s](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1PspUIic57Ud0T435vT4n0C8hKcbcj1kdTk9hepic5TRosxJSG0tDFA2w/640?wx_fmt=png&from=appmsg)。然后，![s](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB1PspUIic57Ud0T435vT4n0C8hKcbcj1kdTk9hepic5TRosxJSG0tDFA2w/640?wx_fmt=png&from=appmsg)通过加密哈希函数生成“随机”字符串![r](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB12j3IyoiaOleFPBL739Uq8vSRGB2S4PUwUlkOdsMGeLHk7INKTb2HrKg/640?wx_fmt=png&from=appmsg)，使用该字符串模拟验证者。虽然中的位![r](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB12j3IyoiaOleFPBL739Uq8vSRGB2S4PUwUlkOdsMGeLHk7INKTb2HrKg/640?wx_fmt=png&from=appmsg)不是真正随机的，但由于加密哈希函数是单向的，因此它们是不可预测的，因此这几乎相当于使用真正随机的信标。字符串中位的正确术语![r](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyTeXZCspwNhkRVAsicvgB12j3IyoiaOleFPBL739Uq8vSRGB2S4PUwUlkOdsMGeLHk7INKTb2HrKg/640?wx_fmt=png&from=appmsg)是它们是伪随机的 - 这是我们最近的一个视频中的另一个主题。在制作这个视频时，我真的觉得我们最近涵盖的所有主题都融合在一起了。![🙂](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csCepR3Ylcxdj81wvIAnpZBOqTXXwwelVIhX5H9zlH4EStzfMKENtd6fz19F7ibPic3Uq1tFxAm1pksfjafibcJ1ibfQ/640?wx_fmt=svg&from=appmsg)

1.  我们甚至可以假设每个析取都有三个变量——即所谓的 3SAT 形式——但每个析取的变量数量并不重要↩︎