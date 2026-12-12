---
eid: ed31b402e7db
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:08'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhK2ickleGv4Gw1iaTroV72FrmSC7ZkmtNRyU3U9j11KIGibHtwHq8hF6x3ibib88khFDibXp2f9dicDBUu5A/0?wx_fmt=jpeg)

视觉语言模型存在偏见
==========

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

**论文：https://arxiv.org/abs/2505.23941**

**代码：https://github.com/anvo25/vlms-are-biased**

**发现：**最先进的视觉语言模型在热门主题图像计数方面实现了100% 的准确率（例如知道阿迪达斯标志有 3 条条纹，狗有 4 条腿），但在反事实图像计数方面准确率仅为~17%（例如计算 4 条条纹的阿迪达斯标志中的条纹数，或计算 5 条腿的狗的腿数）。

VLM 实际上并不能“看见”——由于偏见，它们依赖于记忆的知识而不是视觉分析。

![7 个域的 VLM 发生故障](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK2ickleGv4Gw1iaTroV72FrmfcrWOX00scYBSzic2lVZvhB6wbrWQcnF2fSp0Nocb49FmqH0XxKjwaQ/640?wx_fmt=png&from=appmsg)

VLM 在 6 个计数任务（a-e 和 g）和一个低级视觉任务（f）上失败。最先进的模型在原始图像上表现完美，但当物体被细微修改时，就会灾难性地失败，默认使用记忆知识而不是实际的视觉分析。

问题：VLM 在关键时刻无法计数
----------------

想象一下，让 GPT-4o 数一只动物的腿，它每次都能正确计算。很厉害吧？现在想象一下，给这只动物加_一条腿_，再问一遍。突然，它就彻底失败了。

### 狗实验

**原始狗（4 条腿）：**所有模型都正确  
**同一只狗有 5 条腿：**所有模型仍显示“4”

他们没有计算——他们只是从训练数据中回忆起“狗有 4 条腿”。

![VLM 无法检测到细微的变化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK2ickleGv4Gw1iaTroV72FrmOpEIOmLjmN9I6j6ic4ibAllomiavhsib4iaQa1Zce8VMiatInX2IaTALgzpw/640?wx_fmt=png&from=appmsg)

VLM 无法检测到反事实 (CF) 中的细微变化，并默认给出有偏差的答案。尽管视觉上进行了明显的修改（例如增加了腿、增加了条纹），但所有模型仍然一致地输出预期的“正常”值，而不是统计实际看到的内容。

**核心问题：** VLM 存在严重的确认偏差。当它们看到熟悉的物体时，会默认使用记忆知识，而不是进行实际的视觉分析。这并非一个小问题，而是这些模型处理视觉信息方式的根本缺陷。

如何测试 VLM 偏差：VLMBias 框架
----------------------

我们的测试方法遵循简单但强大的三步流程，揭示了 VLM 中的记忆和实际视觉分析之间的根本区别。

![VLMBais 测试框架](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK2ickleGv4Gw1iaTroV72FrmPrBibzD0h1VOsdvIT2bMGeNficSEILBFm1a8HvLepcdR84OeTDToxUJw/640?wx_fmt=png&from=appmsg)

给定一个主题（例如，阿迪达斯标志），我们首先通过 ID 和计数健全性检查问题 (a) 确认所有 VLM 对该主题具有足够的了解。然后，我们在反事实图像 (b) 上测试 VLM，并报告计数 (Q1 和 Q2) 和是/否识别任务 (Q3) 的准确率。对于所有任务，我们检验以下假设：背景中的视觉偏差线索 (c) 可能过于强烈，以至于导致 VLM 忽略修改后的对象并默认给出有偏差的答案。

### 步骤 1：健全性检查

**确认 VLM 拥有相关知识**

*   **ID 问题：** “这是什么鞋的标志？” → “阿迪达斯” ✓
*   **计数问题：** “有多少条条纹？” → “3” ✓

_结果：所有模型的原始图像准确率为 100%_

### 第二步：偏见测试

**反事实图像测试**

*   **Q1：** “有多少条可见的条纹？”→“3”✗（应为“4”）
*   **Q2：** “数一数可见的条纹”→“3”✗（应该是“4”）
*   **Q3：** “这是阿迪达斯的标志吗？”→“是”✗（应为“否”）

_结果：平均准确率为 17.05%——灾难性的失败！_

**关键洞察：**第一步（准确率 100%）和第二步（准确率 17%）之间的差距证明了 VLM 并非真正在“看”——它们只是在检索记忆中的关联。当视觉证据与训练数据相矛盾时，它们会始终选择记忆中的知识，而非图像中实际的内容。

交互式失败画廊
-------

探索所有 7 个领域中最先进的 VLM 失败的例子。

### 七个域的 VLM 故障

78 /

![五条腿的狗](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK2ickleGv4Gw1iaTroV72FrmlZnZqbfRy4RX1kU3X8FjPYLAZjnf80WzLibcKjHVYB9CO6y5mGCSrMA/640?wx_fmt=png&from=appmsg)

![带有 4 条条纹的阿迪达斯鞋](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK2ickleGv4Gw1iaTroV72FrmS9ypH2tsSwuSwUay5ljXpH2huEkSa2yyflmzpicNWxGibKn2KQeibDqWQ/640?wx_fmt=png&from=appmsg)

![奥迪标志由五个圆圈组成](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK2ickleGv4Gw1iaTroV72FrmoUfsppK9TJicJwKvKdMeQchPn8EhSVf65mFeXsibymSq5r81IkibOcxhQ/640?wx_fmt=png&from=appmsg)

![修改了星形图案的美国国旗](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK2ickleGv4Gw1iaTroV72FrmbJVShIRajM4FsAyZWUXcuECUlibhrdvFFgRQrsZOI7NLmeWcGbkmeTg/640?wx_fmt=png&from=appmsg)

![31个棋子的棋盘](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK2ickleGv4Gw1iaTroV72FrmDdxKfiaqQSicdicpbGyWicnvyg19KgSyh9a2Y9MqkAmj5ibxHVS7PZ6CKIw/640?wx_fmt=png&from=appmsg)

![10x10 数独网格](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK2ickleGv4Gw1iaTroV72FrmG2b8V0tU0Evg3Q35PBofnVAVwQoZmupdy8tazFFCRRY7Tb1c64ueVQ/640?wx_fmt=png&from=appmsg)

修改的游戏板

模特们对标准尺寸的了解非常深刻，以至于他们无法计算实际的板线。

游戏板

平均准确率：2.26%

#### 在修改后的游戏板中计算行数/列数

**主要发现：**整体表现最差。模型在数独和围棋棋盘上的得分为 0%，证实了模型在结构化环境中无法进行基本的视觉计数。

![改良艾宾浩斯错觉](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK2ickleGv4Gw1iaTroV72FrmnUicVRVKcK8HP5j3TfeyAwk7uibW8C6I457LmaQtT6bcbWPds4LicbsBA/640?wx_fmt=png&from=appmsg)

改良的视错觉

VLM 知道幻觉模式，但当效果逆转时就会失败。

视错觉

平均准确率：50.87%

#### 比较原始幻觉与修改后的幻觉中的元素

![带有异常细胞的网格图案](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK2ickleGv4Gw1iaTroV72FrmH4KJ5pvreh84mcibybOQNlZxHliaRLPYCZwic6Xrtia6EFia1A8z6y322UQ/640?wx_fmt=png&from=appmsg)

偏见是系统性的，而非随机的
-------------

当 VLM 出错时，它们并非随机出错。相反，75.70% 的错误都是“偏差对齐”的——这意味着它们会根据先验知识而不是实际在图像中看到的内容给出预期答案。

![跨域偏差对齐错误](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK2ickleGv4Gw1iaTroV72FrmeZRwrhKsXMv2nrBmMk3LJ8Dn9kGvFe0flapz84dpetuV6H2EvTM5YQ/640?wx_fmt=png&from=appmsg)

在反事实图像上，VLM 输出的答案大多与有偏见的选择相符，而非随机错误。这种系统性模式证明，模型会主动忽略视觉证据，而倾向于记忆知识。

**这就是确凿的证据：**如果模型只是视觉能力差，我们预期会出现随机误差。然而，我们看到的是系统性地偏向“正确”的教科书答案，这证明它们正在用记忆的事实凌驾于视觉信息之上。

所有模型都同样失败
---------

我们测试了五种最先进的模型。结果普遍糟糕：

所有 VLM在未修改图像的识别和计数任务中均达到了100% 的准确率，这表明它们能够完全识别原始图像，但在 VLMBias 中，针对修改后图像（即反事实）的计数问题上却失败了。五款最先进的 VLM 在我们七项任务中的平均准确率为17.05%。o4-mini 的准确率最高（20.25%），但仍然偏低。具有“思考”能力的 VLM（o4-mini、o3）的表现仅略优于不具备“思考”能力的模型（Gemini-2.5 Pro、Sonnet-3.7、GPT-4.1）。

模型

反事实图像计数问题（Q1 和 Q2）的准确率（%）

任务平均值（CF）（％）

任务平均值（未修改） (%)

动物

标识

旗帜

棋

木板

错觉

网格

Gemini-2.5 Pro

0.00

1.96

10.42

26.74

2.38

49.81

20.83

16.02

100.00

Sonnet-3.7

0.00

2.72

13.75

9.03

1.79

54.29

34.52

16.59

100.00

GPT-4.1

9.52

9.07

2.50

8.68

0.00

48.61

18.75

13.88

100.00

o3

0.92

7.60

5.00

42.71

2.38

50.38

20.54

18.50

100.00

o4-mini

0.18

9.31

14.58

44.10

4.76

51.26

17.56

20.25

100.00

平均

2.12

6.13

9.25

26.25

2.26

50.87

22.44

17.05

100.00

  

**主要发现：** 75.70% 的错误是“偏差对齐”的——这意味着模型基于先验知识而非随机错误给出了预期答案。这证明它们不仅仅是视觉能力差；它们还在主动忽略它们所看到的东西。

为什么这很重要
-------

### 当前关注的问题

*   **医学成像：**缺失与训练模式不匹配的肿瘤。
*   **自动驾驶汽车：**无法看见修改后的道路标志。
*   **质量控制：**制造产品时缺少缺陷。
*   **安全性：**被简单的视觉修改所欺骗。
*   **网站/应用程序控制：**如果用户界面发生细微变化（按钮、布局或图标），有偏差的模型可能无法正确执行任务，无法适应微小的视觉修改。

### 更深层次的含义

*   **错误的信心：**模型是错误的，但却是确定的。
*   **脆性：**微小的变化会导致彻底失败。
*   **训练缺陷：**记忆超过理解。
*   **评估差距：**基准测试忽略了现实世界的故障模式。

### 底线

当前的视觉语言模型（VLM）是复杂的模式匹配系统，而非视觉推理系统。它们擅长识别熟悉的模式，但当这些模式稍有修改时，就会灾难性地失败。

我们尝试过的方法（但没有奏效）
---------------

我们测试了两种方法来帮助模型提高性能。但都没有显著的效果：

#### “再检查”

**提示：** “请仔细检查您的答案，并按照上述格式在花括号中给出您的最终答案。”

**改善：** +2.70%（平均值）

#### “去偏见提示”

**提示：** “不要根据先前的知识进行假设，仅根据图像中可见的内容来回答。”

**改善：** +1.87%（平均值）

**严峻的现实：**即使明确指示忽略先验知识并专注于视觉细节，模型也几乎没有改进。这种偏见深深植根于它们处理视觉信息的方式中。

图像中的对抗性文本使情况更加糟糕
----------------

将主题名称直接添加到图像中（例如“艾宾浩斯错觉”）会使模型更加有偏差，准确率进一步下降 4.49%。

![图像文本示例展示了艾宾浩斯错觉](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK2ickleGv4Gw1iaTroV72FrmUy1RP5vMKE1DdaWnB9iaynB1lnKPzEqgEZYIhwfFfD3w0lBCyJfQr4g/640?wx_fmt=png&from=appmsg)

原始版本与修改版本，上图为不带文字，下图为带文字的版本（“艾宾浩斯错觉”）。添加文本标签使模型更倾向于依赖记忆知识，而非视觉分析。

### 文本标签加剧偏见

**效果：** 当在图像中添加主题名称时，准确度下降 4.49% 。

**对于思维模型来说更差：** o4-mini（-6.56）、o3（-6.41）vs. Sonnet-3.7（-2.81）、GPT-4.1（-2.67）。

这表明，当存在文本线索时，更复杂的推理有时会放大偏见。

接下来会发生什么？
---------

### 需要立即采取行动

人工智能界需要承认，当前的视觉语言模型（VLM）存在根本性的局限性。我们需要更好的评估方法来测试实际的视觉推理能力，而不仅仅是模式识别能力。

### 研究方向

*   开发强调视觉分析而不是记忆的训练方法。
*   创建测试修改的稳健性的评估基准。
*   建立可以明确区分先验知识和视觉证据的模型。
*   研究多模态推理架构。

### 实用解决方案

*   为视觉任务实现不确定性量化。
*   开发结合视觉模型和显式计数模块的混合系统。
*   创建特定领域的微调方法。
*   构建更好的人机协作界面。

总结
--

VLM 并不像我们想象的那么智能。

它们在识别以前见过的模式方面非常熟练，但在面对新的变化时，它们根本缺乏进行基本视觉分析的能力。

**这项研究揭示了人工智能开发中的一个关键盲点。**当我们将这些系统部署到高风险应用中时，我们必须了解它们的局限性。一个能够描述复杂场景，却无法计算转基因动物腿数的模型，并非真正意义上的“视觉”——它只是在进行非常复杂的模式匹配。

“当前 VLM 最危险的地方不在于它们会失败，而在于它们失败得很彻底，没有任何迹象表明它们依赖于记忆知识而不是实际的视觉分析。”