---
eid: caa315746884
is_stale: false
matched_chains:
- core:HGX
- asic:TPU
- M7:谷歌
priority: 8
research_type: T3
source_account: 算泥
strategic_alert: false
triage_date: '2026-02-01 19:47:58'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoyTib0z05HGxRn3eebVooGPN6aia0TUMkYz6JhkUQk1W8LqxJxxeppYvNnRnBbRIGG741I0fJiaqvDvw/0?wx_fmt=jpeg)

Nature解密：谷歌DeepMind团队的AlphaProof如何攻克国际奥数最难数学题，斩获银牌
==================================================

原创 suani suani [算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

算泥社区是集 “AI 大模型开发服务 + 算法 + 算力” 于一体的开源生态社区，欢迎关注！

  

谷歌DeepMind团队开发的AlphaProof系统登上了Nature。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyTib0z05HGxRn3eebVooGPNc7rf3TxUcI4LbsMeDy7Y2txTmtU8agLX1pjKoRuZ6p8EKbkYcNRpeA/640?wx_fmt=png&from=appmsg)

AlphaProof系统作为核心组件，通过强化学习在Lean环境中自我博弈，成功解决了包括全场最难代数题在内的四道奥赛题目，助力AI获得了28分的总成绩，跨越了银牌门槛。

这是计算机系统首次在这一人类顶尖智力竞赛中达到此高度。

这篇研究展示了人工智能从依赖模糊的自然语言模仿转向精确的逻辑构建。

谷歌DeepMind团队开发的AlphaProof是一套完整的数学探索架构。

它利用Lean定理证明器作为纠错机制，结合AlphaZero风格的搜索算法与大规模合成数据训练，解决了长期以来困扰大语言模型的逻辑幻觉问题。

### 将数学证明重构为决策游戏

构建能够在广阔领域进行复杂推理的系统，一直是人工智能的核心挑战。

数学以其无限的概念空间和对严谨证明的绝对要求，成为了检验这一能力的终极试金石。

现有的基于自然语言的大模型虽然能够生成类似数学的文本，但它们缺乏内在的验证机制，经常给出似是而非的错误推导。

AlphaProof选择了一条不同的路径。

它不直接生成答案，而是在Lean语言的形式化环境中构建证明。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyTib0z05HGxRn3eebVooGPNNicDfNIqIVAcQmvVkjWHHpiaLPvSrGGptyFhibM1MXPFG4ufjmyUE4YAg/640?wx_fmt=png&from=appmsg)

Lean是一种交互式定理证明器，它通过严格的内核验证每一步逻辑的正确性。

在这种环境中，数学证明不再是一段文本，而是一个被称为证明项的数据结构，它编码了从公理到结论的完整逻辑链条。

为了让AI学会这种操作，研究团队将Lean中的证明过程建模为一个标准的强化学习（RL）问题，并将其命名为Lean环境。

在这个环境中，每一个待证明的数学命题就是一个独立的关卡。

系统在任意时间步的状态，对应着Lean证明器当前的逻辑状态，包含所有已知的假设和待解决的目标。

智能体的动作不是移动棋子，而是输出一段被称为tactic的策略代码。这些tactic是Lean语言中的小程序，用于操作当前的逻辑状态，将其推向下一个步骤。

环境会尝试执行智能体提出的tactic。如果代码合法且逻辑通顺，状态就会更新；否则会报错。

每个回合从一个新的数学命题开始，直到系统找到完整的证明或者时间耗尽。

为了引导智能体寻找更简洁的证明，系统设定了一个简单的奖励机制：每执行一个步骤，奖励为负1。

对于那些分解为多个独立子目标的复杂证明，系统采用了一种严苛的回报计算方式。

它不计算所有分支的总回报，而是取所有子目标分支中回报的最小值。这对应着逻辑树中最长的那条路径。

这种设计迫使智能体必须优化整个证明中最薄弱、最耗时的环节，而不是只在容易的分支上刷分。

### 核心推理引擎的架构设计

AlphaProof智能体的大脑是一个参数量约为30亿的Transformer模型。这个模型采用了编码器-解码器架构，经过专门设计以理解和生成形式化数学语言。

这个证明网络不仅仅是一个文本生成器，它在每个状态下并行输出两个关键信号。

第一个信号是策略（Policy）。

它会根据当前的逻辑状态，推荐N个最有希望尝试的tactic。这相当于一个直觉敏锐的数学家，看一眼题目就能列出几种可能的解题方向。

第二个信号是价值函数（Value Function）。

它负责估算从当前状态出发，最终成功证明该命题的预期回报。换句话说，它在评估当前的证明状态是有希望还是死胡同。

这两个输出信号被直接输送给一个专门的树搜索算法。

这套算法深受AlphaZero的启发，但在结构上适应了数学证明的特性。它构建了一棵AND-OR树，能够处理证明过程中任务的分解与合并。

搜索过程从问题的初始陈述开始，作为根节点。在每一个节点，算法调用证明网络，获取策略建议和价值评估。

根据这些信息，算法决定向哪个方向扩展，并在Lean环境中实际执行这些tactic，生成新的子节点。

这种机制让计算资源被集中在那些价值评估最高、最有可能通向成功的路径上。

为了避免陷入单一思路的死循环，AlphaProof在搜索中引入了动作采样和渐进式采样技术。

这确保了系统在利用已知策略的同时，保持对未知策略的探索能力，从而在庞大的策略空间中找到那些非直观的精妙解法。

### 数据合成策略与推理自适应进化

与围棋或国际象棋不同，数学证明没有一个统一的起始布局。

围棋只有一种开局，而数学题有无穷多种。要训练一个通用的数学推理AI，需要海量的形式化题目作为训练数据。

然而，人类历史上积累的已形式化为Lean语言的数学库（如Mathlib）非常有限，仅包含约30万个状态-策略对。这对于训练现代深度学习模型来说杯水车薪。

为了打破这一数据瓶颈，研究团队开发了一套大规模的自动形式化系统。

这套系统利用一个基于Gemini的大型语言模型作为翻译官。

通过微调，这个模型学会了将自然语言描述的数学题翻译成Lean语言代码。在项目进程中，它将大约100万个自然语言数学问题转化为了形式化版本。

这个过程产生了一个包含约8000万个形式化问题及其变体的庞大训练集。

这里有一个关键的认知突破：即使自动形式化的结果没有完全忠实于原题，或者题目本身变得荒谬，只要它是一个合法的Lean语句，它就是一个有效的逻辑训练靶子。

对于AlphaProof来说，证明1+1=3失败的过程，和证明1+1=2成功的过程，同样具有教育意义。

它通过这些合成数据学会了逻辑推演的通用规则，而不是死记硬背特定的数学知识。

在主强化学习循环中，一个配对系统将这8000万个问题源源不断地输送给分布式的计算单元。

智能体在这些问题上反复尝试，无论是证明成功、反驳成功还是超时失败，所有的结果都构成了宝贵的经验数据。

证明网络利用这些自我生成的经验进行迭代更新。

它不断修正自己的策略网络，使其提出的tactic更加精准；同时校准价值网络，使其对难度的预估更加客观。这个自我博弈的过程持续了大约80 kTPUdays（千TPU天）的计算量，将系统从一个初学者训练成了逻辑大师。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyTib0z05HGxRn3eebVooGPNETck2bVeC4wGWicSRkQicuTO0JP3QQ3uH6AGiaQf060wcrZLhxXeicZTvw/640?wx_fmt=png&from=appmsg)

随着训练的推进，AlphaProof在训练集上的未决问题比例直线下降。

更重要的是，这种能力完美地迁移到了它从未见过的测试题上。

数据表明，经过主强化学习阶段后，系统在所有基准测试上的解决率都出现了质的飞跃。

当面对一个新的、从未见过的难题时，AlphaProof并不会止步于已有的训练经验。

它拥有一套在推理阶段动态提升性能的机制，这也是其能够攻克竞赛级难题的关键。

最基础的手段是扩展树搜索的预算。就像人类在考试中会花更多时间思考难题一样，AlphaProof可以通过增加搜索步数来探索更深的逻辑树。

实验数据显示，将搜索预算从每题2 TPU分钟增加到12 TPU小时，系统在所有测试集上的解决率都有显著提升。

然而，对于那些真正的奥林匹克级难题，单纯增加搜索时间往往也是徒劳的，因为解题所需的逻辑跳跃可能超出了常规搜索的视野。

这时，AlphaProof会启动一种名为测试时强化学习（Test-Time RL, TTRL）的高级策略。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyTib0z05HGxRn3eebVooGPNVgYykPqd8kwD4ooTHYbiaVUv8X6Bj8W0I1w3f0MIvHLGCGicmBv8k0uA/640?wx_fmt=png&from=appmsg)

TTRL的核心思想是临阵磨枪，不快也光。

当系统锁定一个目标难题时，它不会直接硬攻，而是先生成大量与该题目相关的变体。

这些变体可能是原题的简化版，也可能是某种特定条件的推广版。

系统利用这些变体临时构建一个小型的、针对性极强的课程，并在其上运行与主训练阶段相同的强化学习算法。

这相当于让AI在考试前几分钟，针对某道压轴题进行了成千上万次的专项模拟训练。

这种针对性的学习让证明网络的参数发生了微调，使其能够适应目标题目特有的结构和逻辑陷阱。

实验结果令人震撼：通过TTRL，系统在经过数天甚至数周的专项训练后，往往能找到之前被认为是不可解的证明路径。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyTib0z05HGxRn3eebVooGPNrXudaYZR9ugxD8wPuQRLhIuet8ib8mciaxUJfcExnicmhlQMtSPFkFPTQ/640?wx_fmt=png&from=appmsg)

在历史IMO题目测试集中，TTRL将解决率从单纯搜索的43.7%进一步推高到了58.3%。这种用算力换智力的策略，证明了深度适应在解决极端复杂问题时的必要性。

### 2024年IMO实战复盘

为了验证AlphaProof的真实实力，研究团队将其投入到了2024年国际数学奥林匹克竞赛的实战测试中。

这是一场针对全球顶尖高中数学精英的赛事，包含代数、组合、几何和数论四个领域的六道极高难度题目。

由于目前的系统还不能像人类一样直接阅读带图的试卷，除了几何题交由专门的AlphaGeometry 2系统处理外，其余五道题目由人类专家手动翻译成Lean语言输入给AlphaProof。

在解题流程上，系统展示了极高的人机协作智慧。

对于那些需要先算出答案再证明的题目（例如找出所有满足条件的函数），AlphaProof并没有盲目尝试。

它首先调用了一个启用了Python工具的Gemini 1.5 Pro模型，让其生成数百个可能的候选答案。

AlphaProof随后扮演了验证者的角色。

它迅速将这些候选答案代入Lean环境进行验证，快速排除了绝大多数错误的猜测，最终锁定了正确的答案，并开始构建完整的形式化证明。

结果是历史性的。

AlphaProof成功解决了两道代数题（P1、P6）和一道数论题（P2）。特别是P6，这是当年竞赛中最困难的题目，在数百名人类顶尖选手中仅有5人做对。

AlphaProof通过TTRL机制，耗费了大约三天的计算时间，成功构建了这道题的完整证明。

结合AlphaGeometry 2解决的一道几何题（P4），该AI系统在六道题中做出了四道，总得分28分。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyTib0z05HGxRn3eebVooGPNjGHicmJsMlrnMRLfxEiadMuHqQxNXXeLySJ4U5pOujicBGiaFaJZCsxMlQ/640?wx_fmt=png&from=appmsg)

在官方排名中，这个分数已经稳稳进入了银牌区域，距离金牌线仅有一分之差。

虽然AI消耗的时间远超人类选手的4.5小时限制，但它证明了一个核心事实：机器不再仅仅是在模仿人类说话，它们已经开始在最严谨的逻辑层面进行创造性的思考。

AlphaProof在多个维度上刷新了形式化数学的基准。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyTib0z05HGxRn3eebVooGPNASjWr7iaLjp0UpkYxPVSyl4YKeBHeU06oXibfjMlPw2npT9FDx0ug3ag/640?wx_fmt=png&from=appmsg)

在miniF2F测试集上，它达到了99.6%的惊人解决率；在大学级别的普特南竞赛题目（PutnamBench）中，它的解决率也达到了56.1%，远远甩开了之前的技术方案。

图表清晰地展示了随着训练计算量的增加，系统的证明效率在不断提升。

后期的模型在解决同样难度的题目时，所需的搜索步数呈指数级下降，这说明神经网络内部已经内化了高等数学的解题直觉。

当然，局限性依然存在。

TTRL机制需要巨大的计算资源，解决一道难题可能需要数百个TPU天的算力，这对于普通研究者来说是难以企及的。

此外，系统在组合数学领域的表现相对较弱，2024年IMO的两道组合题（P3、P5）均未能解出。

这暗示了某些类型的数学直觉目前仍是AI的盲区。

尽管如此，AlphaProof证明了基于搜索的强化学习与形式化验证环境的结合是一条通往高级推理的可行之路。它不仅能做题，还能通过自我博弈发现人类未曾教过的解题策略。

这项工作将数学推理从一种基于经验的艺术，转化为了一种可被计算、可被优化的工程问题。

对于科学发现而言，一个能够自动验证猜想、构建长链条逻辑证明的AI助手，其价值将远超竞赛本身。

参考资料：

https://www.nature.com/articles/s41586-025-09833-y

  

END

‍‍

[![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozz7fwicJ1vuRVkBsUqFp9AoxCQzIyECeCK50mcyicW1MY6JONjrSGYQ2P8wTQS9L7OA3U3EhlFNQPA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247487173&idx=1&sn=8860cb7487215f5869c13e134821dc2a&scene=21#wechat_redirect)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4Lct0eC9OInUTV3Zd1Ld4Y7TZ9PpxUkp0ibH7PxHls5xuBEBKwpDZ2cvBw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4LcYy0gSUDfBojibibCKNJ0TyoiccdVs3hFTGGTLpp89vCoRJ3sedDZV6WMg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)