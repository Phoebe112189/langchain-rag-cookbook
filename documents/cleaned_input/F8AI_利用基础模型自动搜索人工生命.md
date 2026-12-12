---
eid: d614c84569b0
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:08'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGqBAiaPfQKCRhHEnkAaltNVw1BGede5nRO1iaq8ia0y3TpluR4U7s16mzA/0?wx_fmt=jpeg)

利用基础模型自动搜索人工生命
==============

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGUyHUddKptPIzOVusNe8UO66ric7P97ZIeomibuicLCVBEPBDY3zgEqKng/640?wx_fmt=png&from=appmsg)

**已发现的人工生命形式的例子。我们展示了由我们的算法“**_**自动搜索人工生命”**__（__**论文 https://arxiv.org/abs/2412.17799**__、__**网站 https://asal.sakana.ai/**_  
_）发现的模拟示例。在 Lenia（左上）中，ASAL 发现了一组多样化的动态自组织模式，让人联想到真实细胞。在 Boids（右上）中，ASAL 发现了奇异的新兴群集行为。在 Particle Life 和 Particle Life++（左下）中，ASAL 发现了动态的开放式代理模式生态系统。在 Game of Life（右下）中，ASAL 确定了新的细胞自动机规则，这些规则比原始的 Conway 生命游戏更开放、更富有表现力。_

  

介绍
--

在过去的 30 万年里，地球上只有一种高级智能：人类。随着人工智能基础模型的出现，一些人认为我们正处于一种新型智能的黎明。随着人工智能的不断发展，我们可能会看到与我们共存的各种智能生命形式的激增。

但我们最初是如何走到这一步的？什么基本原则支配着所有生命和智能的出现，无论是生物还是人工智能？未来，我们的人工智能代理生态系统的开放式进化会是什么样子？虽然我们还没有这些问题的明确答案，但我们可以通过回到为探索这些问题奠定基础的科学领域来获得洞察力：人工_生命_(ALife)。ALife 提供了研究人工生命形式动态的工具和框架，促进对其潜在行为、相互作用和轨迹的洞察。

那么 ALife 是什么？从本质上讲，ALife 是一项雄心勃勃的探索，旨在重现和理解生命本身的现象——它是如何出现、进化和繁荣的。它不仅仅是模仿地球的生物学，而是超越并创造完全陌生的世界，以了解所有可能生命背后的原理。ALife 研究人员设计了虚拟生态系统、机器人生物、自我复制程序和生化模拟，以揭示复杂性、进化和智能的深层机制。

Sakana AI 之前曾从 ALife 中汲取灵感，开发出更好的基础模型，从而促成了我们在进化模型合并、LLM 自我对弈和自主开放式发现方面的研究。但现在我们想反过来想：_基础模型能否帮助研究 ALife_？打通这条双向道路对于获得更强大、更自然的系统以及理解它们至关重要。无论您是否认为基础模型将引领下一代人工生命形式，它们都已经开始彻底改变各个科学领域。事实上，最近的诺贝尔奖就是因在基础模型的推动下在蛋白质发现方面取得的重大进展而颁发的。它们还被用于预测气候、进行人工智能研究和证明数学定理，那么为什么不应用它们来帮助寻找人工生命形式呢？

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGgZclicicrvpstaibmNVU45icQ2m8nq8PomRfZXXFGibibliaBTc4lw3hx4shA/640?wx_fmt=png&from=appmsg)

**我们很高兴与麻省理工学院**、**OpenAI**、**瑞士人工智能实验室 IDSIA**和**Ken Stanley**合作发布我们的新论文《**使用基础模型自动搜索人工智能生命**》 （**网站**）。

**在我们的论文中，我们提出了一种名为“自动搜索人工生命”**（“ **ASAL** ”）的新算法，使用视觉语言基础模型_自动_发现人工生命！我们提出的方法旨在**（1）**找到产生特定目标行为的模拟，**（2）**发现在运行时不断产生新颖性的模拟，以及**（3）**阐明所有可能的不同模拟。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGibVGmoVmbfeNQnTcice4dJC4zSJrqQ5VUvD4WEHzEm581bNp0W7nuoYQ/640?wx_fmt=png&from=appmsg)

_**寻找产生特定目标行为的生命形式：这里，我们展示了****ASAL**发现的人工生命模拟的例子，这些模拟仅在指定目标提示下发现。请继续阅读本博客文章中的更多结果！_

  

由于基础模型的通用性，ASAL 可以在各种开创性的 ALife 模拟中发现新的生命形式，包括 Boids、粒子生命、生命游戏、Lenia 和神经细胞自动机。ASAL 甚至发现了比最初的康威生命游戏更开放、更富有表现力的新型细胞自动机规则。此外，使用基础模型使我们能够以人性化的方式量化测量以前定性的现象。

我们相信，这一新范式可以克服手动设计模拟的瓶颈，从而超越人类智慧的极限，重新点燃 ALife 研究的热情。

  

什么是人工智能？
--------

 ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGzib2yjI7vWsZHDD2SGUOdf6Hr27XxpsFs4Z2IG0TfVo0Ik4STQsqLAg/640?wx_fmt=jpeg&from=appmsg)_ChatGPT 生成的图像，提示“地球进化的开放性产生了各种生命的多样性”。_  
  

自然进化产生了地球上种类繁多的生命，从细菌到鲸鱼和人类。人工生命 (ALife) 试图通过计算机模拟来重现这种开放式生命过程，以了解它。虽然受到生物学的启发，但 ALife 的野心远不止于此，它不仅探索“我们所知道的生命”，还探索“_生命可能的样子” 。_随着时间的推移，ALife 已发展到研究从简单组件中普遍出现的复杂行为，包括自组织、集体智慧和开放式进化等现象。

使用 ALife，我们可以研究一些有趣的问题：

*   “生命”到底是什么？

*   超现实的 3D 世界模拟中可以存在哪些生命形式？
*   细胞自动机中的生命到底是什么样子的？
*   生命是如何在自我复制的计算机程序的数字汤中出现的？

*   如果我们稍微改变环境的规则，生命是否仍然可能存在？什么时候生命是不可避免的？
*   要激发类似自然进化的“永无止境”的算法需要什么呢？

最后一个问题可能涉及自然进化最迷人的特性：开放性。寻找能够无限发现有趣文物的真正开放系统仍然难以实现，因此被广泛视为一项重大挑战。

  

我们的方法：自动搜索人工生命（ASAL）
--------------------

最引人注目的 ALife 模拟需要数月甚至数年的手工设计。这是因为复杂系统的突发行为通常无法提前预测。想象一下从头开始设计元素周期表的挑战，手动指定所有元素的成对相互作用。找到导致有趣结果的精确配置将是一项几乎无穷无尽的任务。现在，想象一下，您可以简单地定义元素的数量（例如 100），然后让算法自动发现产生令人着迷的突发模拟的交互规则。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGicURP7mZypeMNL0lAoYzdWcNzUo5BPCCbuMktAymWF9831Kg9hVGasw/640?wx_fmt=png&from=appmsg)

_**ASAL**：我们提出的框架 ASAL 使用视觉语言基础模型来发现 ALife 模拟，方法是将过程表述为三个搜索问题。**监督目标**：为了找到目标模拟，ASAL 会搜索在基础模型空间中产生与给定提示序列一致的轨迹的模拟。**开放性**：为了找到开放式模拟，ASAL 会搜索在每个时间步长中产生具有高度历史新颖性的轨迹的模拟。**照明**：为了阐明模拟集，ASAL 会搜索一组远离其最近邻居的不同模拟。_  
  

这是我们为 ALife 研究提出的新范式。一旦研究人员定义了要搜索的模拟空间或“基质”，ASAL 就会自动搜索有趣的模拟，这些模拟在运行时会生成符合所需标准的视频，并由视觉语言基础模型进行评估。标准包括：

1.  **监督目标**：搜索产生指定目标事件或事件序列的模拟，有助于发现任意世界或与我们自己的世界相似的世界。
    
2.  **开放性**：寻找一个在运行时在基础模型表示空间中产生新颖性的模拟，从而发现_人类观察者_持续感兴趣的世界。
    
3.  **照明**：寻找一组有趣的多样化模拟，从而照亮所有可能的外星世界。
    

以下是 ASAL 在指定单个提示后发现的一些模拟，提示是模拟应创建的图像的文本描述。在 Lenia 中，诸如“自我复制模式”之类的提示揭示了模仿生物过程的动态结构，而 Boids 则捕捉到了诸如“集体智慧”和“自然界中的斐波那契螺旋”之类的突发行为。Particle Life 产生了视觉上引人注目的图案，如“细胞分裂”和“多样化的细胞生态系统”，突出了 ASAL 将抽象概念转化为具体模拟的能力，这些模拟既能激发科学兴趣，又能激发艺术兴趣。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGWwVib7h8b5roibfQIdqV1uEwfFp9VLvkNfYwQHE7QBM1wLU4I8ZUxT4Q/640?wx_fmt=png&from=appmsg)

可以连续应用多个提示来找到产生所需事件序列的模拟。在第一个模拟中，ASAL 发现了允许细胞分裂成两个的更新规则。第二个模拟展示了 ASAL 的控制水平及其最终发现显示长期和复杂进化轨迹的模拟的潜力。然而，我们的工作尚未实现这一最终愿景，在仅通过指定的文本描述发现真正迷人的世界之前，还需要取得更多进展。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGIjfkNR8RoZxYe7pXicTHZml9T8KsUUbawtCcM5jC3S005AvqYrdl8vQ/640?wx_fmt=png&from=appmsg)

对于开放性，ASAL 发现了几个比著名的康威生命游戏 (CGoL) 更开放的模拟。如果人们在 CGoL 中发现了宇宙飞船和计算机，想象一下我们可以在这些新的细胞自动机世界中发现什么！

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnG1qoSEDRaF89icN8UiboGUDWTGzv29NP1piaYIdXsOdBiamAXLrlcWHMLSg/640?wx_fmt=png&from=appmsg)

ASAL 还可以照亮整个基底，以找到一组有趣的不同模拟，如图所示。这为研究人员提供了给定基底中可能发生的事情的总体概述，并朝着对计算宇宙中所有潜在生命形式进行分类迈出了一步。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGxicNib8Y1XUoNb9OiaiaAMbGicHqAYA0ickKIRfczl4icfqK3VXqyF7FqdJdA/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGbJTzQt6fvEicQf9xEv0MgTpyIJJIU8dAib04oGTVhAictZgyv5W2ywhEA/640?wx_fmt=png&from=appmsg)

  

现在怎么办？
------

ASAL 是一项令人兴奋的成就，但还有更多工作要做……由您来完成！我们在GitHub上开源代码：https://github.com/SakanaAI/asal

  
  

### **尝试自己的基质**

我们鼓励您将 ASAL 应用于您感兴趣的自定义基质并探索会发生什么！

在这里，我们基于粒子生命开发了一种新型基质“粒子生命++”，但它允许颜色作为动力学规则的一部分发生变化，从而实现交互动力学的组合爆炸。开箱即用，ASAL 能够在此基质中找到开放式模拟：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGuAIfJAGexaAWYV34C1NYObdQy48drbE290OgPVuPARDy03IccaARtQ/640?wx_fmt=png&from=appmsg)

看到 ASAL 应用于其他基质如ALIEN和JaxLife将会非常有趣！

  

### **创意探索空间**

在发现一些很酷的模拟之后，还有很大的创造力和探索空间。例如，在这里，我们以发现的许多“物种”Boids 生物为例，并允许它们在一段时间后进入彼此的宇宙。我们可以看到一些共生关系出现，而一些关系则更具侵略性和破坏性：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGdkAic19Cc8A4lYVod6gicItnfOcibicEhT0naBqhYRWK6KeuLpI03Y5aCw/640?wx_fmt=png&from=appmsg)

类似地，我们也可以通过让不同的细胞自动机相互对抗来比较它们，看看哪一个占据了最多的领地：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnG5WHwyLeCACFKTPWShvnTmAROkU7WRoOfVf1VDdny7iaJ3WYRJFk2W7Q/640?wx_fmt=png&from=appmsg)

### **更大的图景**

总体而言，我们的 ASAL 框架将允许自动发现许多新型人工生命形式。反过来，这将帮助我们理解生命和所有复杂系统的一般原理，增加我们对涌现、计算不可约性、组装理论和开放性等概念的了解。

从更大角度来看，我们认为 ALife 值得研究，因为 ALife 中有很多重要的想法可以且应该融入 AI。例如，下一代 AI 算法可能会融入开放性、自组织和集体智慧等概念，以便更具适应性、创造性和持续学习。通过将 ALife 与 AI 连接起来，我们作为一个领域有独特的机会开启自然 AI 系统的新时代。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnG6GqbOb7fZAYxAR7eOicNkVywJ2pKcOia0B5e57hpq4JOsLRlLH5Qiaia8A/640?wx_fmt=jpeg&from=appmsg)

Sakana AI