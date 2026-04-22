---
eid: 64c0728b7afc
is_stale: false
matched_chains:
- asic:TPU
- M7:META
- M7:Meta
priority: 7
research_type: T3
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLviahTeqWBzcseBMePeVq8UZqKVnvLhkibUMtn3wEfScOV9LUBGtpH0WGaEty6wV2J8L00j7xTyLZQ/0?wx_fmt=jpeg)

LLM 白日梦——提出并讨论了 LLM 的默认模式网络如何成为当代 AI 系统缺少搜索和新颖能力的一个例子
=====================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

尽管大型语言模型的能力令人印象深刻，但它至今仍未取得真正的突破。原因何在？

原因可能是它们缺乏人类思维的一些基本方面：它们是僵化的，无法从经验中学习，并且它们没有用于背景处理的“默认模式”，这是人类自发洞察力的来源。

为了解决这个问题，我提出了一个**白日梦循环（DDL）**：一个后台进程，它会不断从记忆中采样概念对。生成器模型会探索它们之间不明显的联系，而评论家模型则会筛选出真正有价值的想法。这些发现会被反馈到系统的记忆中，形成一个复合反馈循环，新的想法本身就会成为未来组合的种子。

鉴于真正新颖的连接命中率很低，这个过程的成本——一种“白日梦税”——将会非常高昂。然而，这种成本或许是创新的必要代价。它还会形成一道阻碍模型提炼的护城河，因为有价值的见解会从那些无人知晓的组合中涌现出来。

这一战略含义违反直觉：为了让最终用户更便宜、更快速地使用人工智能，我们可能首先需要构建将大部分计算资源用于这种“浪费”的背景搜索的系统。这意味着未来昂贵的、不切实际的人工智能将主要用于为下一代高效模型生成专有训练数据，从而绕过迫在眉睫的数据墙。

![How Does an LLM work? — They Dream. | by Antoine Ross | Medium](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLviahTeqWBzcseBMePeVq8UQOKvdsCL4Y97icVChViauwafUtOoqlCjrg5oZHoPVhcOWrpaibQgObAUQ/640?wx_fmt=png&from=appmsg)

> …当我有能力得到我所拥有的东西时，我感觉我正在这个世界的边缘徘徊毕加索的意思是，当他后来一本正经地跟我谈到巨大的新型机械大脑或计算机器时：
> 
> “但它们没用。它们只能给你答案。”
> 
> 威廉·菲菲尔德“巴勃罗·毕加索——综合访谈” （1964 ）

Dwarkesh Patel 询问为什么没有无论 LLM 的知识面多么广博，基准分数多么高，他们（显然）从未取得过重大突破或获得过意想不到的洞见。虽然从定义上来说，这类情况极其罕见，但自……以来，当代聊天机器人式的LLM课程已被数千万人认真使用。ChatGPT （ 2022 年 11 月）似乎至少应该有一些示例。这是一个真正的难题：当得到正确的提示时，这些模型可以以一种令人着迷的方式合成信息，其方式令人着迷地接近真正的洞察力；智能的原始要素似乎已经存在；但是……它们并没有。到底缺少什么？

这很难说，因为 LLM 和人类研究人员之间存在很多差异。

缺失的能力

持续学习

冻结的神经网络 (NN) 就像健忘症患者。一个显著的区别是，LLM 是“冻结”的，不允许改变；它们不必如此，并且可以动态训练（例如，通过长期存在的动态评估技术），但事实并非如此。

所以，或许这就是他们难以超越最初的猜测或显而易见的答案，难以提出真正新颖见解的原因——从真正意义上来说，LLM 无法学习。他们真的失忆了。据我所知，人类历史上从未有过任何患有前行性遗忘症的人能够创造出重大创新的案例。

这本身可能就是一个充分的答案：他们被困在先前的知识中，无法超越已知的知识；但根据定义，所有已知或几乎已知的知识，都不可能具有令人印象深刻的新颖性。

持续思考

但另一个显著的区别是，人类研究人员从未停止思考。我们不仅基于观察，还在基于自己的思维进行持续学习——即使在睡眠中，人类仍在计算和处理信息。（这有助于解释人类惊人的代谢需求。）即使大脑“什么也不做” ——它实际上仍在做很多事情！尽管努力思考可能感觉很困难，但从生物学的角度来看，这却是微不足道的。

科学与创造力研究强调了时间和睡眠在创造以下效果方面的好处：孵化效应，一些研究人员也因梦境中突然顿悟而出名。我们都有过想法突然进入意识的经历，无论它只是一个无聊的双关语（“你可以买kohl 在Kohl’s ，哈哈”），一个聪明的反驳 太晚了，一个令人沮丧的词终于浮现在我的脑海里，突然想起焦虑的担忧（“我真的关掉炉子了吗？”）就像侵入性思维，或者，一生一次的绝妙想法。（尝试第一次冥想，写下所有冒出来的想法，直到它们最终停止，你可能会感到惊讶和沮丧！）  

通常，这些爆发与我们一直在思考的或几十年来一直在思考的任何事情都没有任何关系（“等等——回到大学聚会上，当那个女孩看着我的手时——她在追求我，不是吗？）事实上，这篇文章本身就是这种爆发的产物——“LLM 相当于默认模式网络的东西是什么？嗯，它可能看起来像Jones 2021 ，不是吗？”——而且与我一直在写的内容（电子游戏的美学）无关。 

LLM 白日梦 (上下文 ):

Let’s call this **Day-dreaming loop (DDL)**: The brain is doing combinatorial search over its store of facts & skills. This is useful for sample efficiency by replaying old memories to extract new knowledge from them, or to do implicit planning (eg to patch up flaws in temporally-extended tasks, like a whole human lifetime). DDL does this in a simple way: it retrieves 2 random facts, ‘thinks about them’, and if the result is ‘interesting’, it is promoted to consciousness and possibly added to the store /trained on. (It is not obvious how important it is to do higher-order combinations of _k_ > 2, because as long as useful combinations keep getting added, the higher-order combinations become implicitly encoded: as long as 1 of the possible 3 pairs gets stored as a new combination, then the other can be retrieved and combined afterwards. Higher-order combinations where all members are uninteresting in any lower-order combos may be too sparse to be worth caring about.) DDL happens in the background when the brain is otherwise unoccupied, for one’s entire lifetime. So an example like the Kohl’s example would have happened like ‘retrieve 2 loosely semantic-net-related concepts; think about just those two; is the result interesting? yes, because there’s a pun about an unexpected connection between the two. Promoted!’

  

假设：白日梦循环  

那么...这种想法在何时何地以及如何发生？

这显然不是在意识中发生的。它也是无意识的：你根本不知道某个神秘莫测的随机话题正在你的脑海中浮现，直到它真的出现，而那时已经太迟了。  

而且这是一种普遍现象：它们几乎可以自发地出现在你学过的任何话题上。这种现象似乎很难穷尽——过了一生，我仍然有同样的频率，而且很少有人说自己没有过这样的想法（除非是在服用迷幻药或冥想顿悟等非常不寻常的经历之后）。  

考虑到大脑的成本以及每个连接都蕴含着非平凡的思考，它也可能很昂贵。这很难说，但我猜几乎所有动物都不会有“尤里卡！”的瞬间。我们可以进一步猜测，它可能是可并行的，因为这些连接位于如此“遥远”的概念对之间，以至于很难想象大脑对它们之间有非常高的先验认知，并且只在每次“命中”之间进行少量的串行计算；它们之间极不可能存在关联，因此，许多计算都在并行进行，以适应人类的生命周期。  

这可能只是部分与海马体在睡眠期间进行经验重放，因为这是为了长期记忆，而我们对这些事情的想法工作记忆或短期记忆（例如，关于白天、睡前发生的事情）；它们之间可能存在联系，但它们不是一回事。而且很可能与默认模式网络，当我们没有明确思考任何事情时就会激活，因为这与白日梦、“空想”或“走神”，这类想法尤其容易爆发。（默认模式网络尤其令人惊讶，因为没有理由期望人类大脑拥有这样的东西，而不是保持静止，事实上，神经科学家花了很长时间才接受它的存在。而且几乎没有证据表明在大脑之外存在默认模式网络。灵长类动物，以及一些哺乳动物，如老鼠。）

它进一步表现为被“挤出”，在进行“专注”学习或思考时可能不会发生：根据我的个人观察，当我集中精力做某事时（无论是阅读研究、写作、编码还是其他任何新颖且需要智力的事情），想法就会停止发生……但如果我休息一下，它们可能会突然涌现，好像有一座大坝阻挡了它们，或者我的大脑正在弥补失去的时间。   

那么它在哪里？   

白日梦循环   

我不知道。   

但为了说明我认为这里的答案是什么样的，这里有一个答案的例子，它满足我们的标准，并且大致受到唤醒-睡眠算法和默认模式网络，并且显然不是错误的。    

我们称之为白日梦循环 (DDL)：大脑正在对其存储的事实和技能进行组合搜索。这有利于提高样本效率，因为它可以重现旧记忆，从中提取新知识，或者进行隐性规划（例如，修补时间延长任务（例如人的一生）中的缺陷）。DDL 以一种简单的方式实现这一点：它检索两个随机事实，“思考它们”，如果结果“有趣”，它就会被提升到意识中，并可能被添加到存储中或进行训练。 （进行k > 2的高阶组合的重要性并不明显，因为只要有用的组合不断增加，高阶组合就会被隐式编码：只要 3 对中的 1 对作为新组合存储，那么另一个组合就可以被检索并组合。如果高阶组合中的所有成员在任何低阶组合中都不重要，那么这种组合可能过于稀疏，不值得关注。）DDL 发生在大脑空闲的后台，持续人的一生。例如，Kohl's 的例子会像这样发生：“检索 2 个与语义网络松散相关的概念；只考虑这两个；结果有趣吗？是的，因为两者之间存在意想不到的联系，这是一个双关语。晋升！”  

我们可以用各种方式详细阐述 DDL，比如对有趣和无趣的结果进行训练，并进行标记，然后尝试对以“有趣”为前缀的结果进行采样；或者尝试提出一种更有效的采样方法（无放回采样？水库采样？重要性抽样方法？反间隔重复？），或者摆弄验证步骤（它们是否需要在保存之前传递给预言机进行审查，因为这个搜索过程是危险的自我对抗？）。     

但这是不必要的，因为 DDL 已经满足所有标准，因此值得讨论：     

从强化学习的角度来看，这种引导程序是可行的，因为我们利用了生成器-验证器之间的差距 ，即区分比生成更容易（例如，嘲笑双关语比创造双关语更容易）。它完全是无意识的。由于它是轻量级的，它可以在独立的模态/任务中并行发生（例如，言语重放可以与情景记忆重放分开进行）。并且由于重组，很难“穷尽”这个过程，因为每次添加到存储中的“命中”都会增加许多新的组合——令人惊讶的是，在经济学家查尔斯·I·琼斯（Charles I. Jones）在2021年提出的经济创新统计玩具模型表明，即使我们先摘低垂的果实，仍然可以看到源源不断的创新（甚至是创新的爆发）。然而，这种做法成本高昂，因为几乎所有的组合都是无用的。而且，由于在线学习的本质以及时间的流逝，大脑会发生变化，因此很难对其进行过度优化。即使之前检查过一对组合，发现它们并不有趣，但这种情况随时都可能发生变化，因此重新检查可能会有所帮助。     

LLM 白日梦⁠ (上下文⁠ ):

Often these eruptions have nothing at all to do with anything we have been thinking about, or have thought about in decades (“wait—back at that college party, when that girl looked at my hand—she was hitting on me, wasn’t she?”) Indeed, this essay is itself the product of such an eruption—“what is the LLM equivalent of a default mode network? Well, it could look something like Jones 2021, couldn’t it?”—and had nothing to do with what I had been writing about (the esthetics of video games).

  

LLM类比   

显然，LLM 通常不会做这样的事，任何 LLM 体系也不会。他们会接到特定的任务，然后就去做。他们不会只是简单地抽取一些随机的事实，然后推测性地展开一些关于这些事实的内心独白，看看能不能想出什么“有趣的”点子。   

但实现我提出的算法并不难。例如，从矢量数据库中检索随机数据点集，然后推出“头脑风暴”提示，最后进行判断。假设提示如下：   

\[SYSTEM\]

You are a creative synthesizer. Your task is to find deep, non-obvious,

and potentially groundbreaking connections between the two following concepts.

Do not state the obvious. Generate a hypothesis, a novel analogy,

a potential research question, or a creative synthesis.

Be speculative but ground your reasoning.

Concept 1: {Chunk A}

Concept 2: {Chunk B}

Think step-by-step to explore potential connections:

#. Are these concepts analogous in some abstract way?

#. Could one concept be a metaphor for the other?

#. Do they represent a similar problem or solution in different domains?

#. Could they be combined to create a new idea or solve a problem?

#. What revealing contradiction or tension exists between them?

Synthesize your most interesting finding below.

\[ASSISTANT\]

...

\[SYSTEM\]

You are a discerning critic. Evaluate the following hypothesis

on a scale of 1--10 for each of the following criteria:

\- \*\*Novelty:\*\* Is this idea surprising and non-obvious? (1=obvious, 10=paradigm-shifting)

\- \*\*Coherence:\*\* Is the reasoning logical and well-formed? (1=nonsense, 10=rigorous)

\- \*\*Usefulness:\*\* Could this idea lead to a testable hypothesis, a new product,

  or a solution to a problem? (1=useless, 10=highly applicable)

Hypothesis: {Synthesizer Output}

Provide your scores and a brief justification.

\[ASSISTANT\]

  

障碍和悬而未决的问题   

……就是贵。我们根据人类的例子，大致可以估算出小于 20:1 的上限，但这会对基于 LLM 的研究产生严重的影响——一个好的 LLM 解决方案，每个任务的成本可能比 LLM 本身高出 2 个 OOM。   

便宜、好用、快：二选一。因此，LLM 可能通过做出严格的权衡，避免产生新颖性或成为长期代理，从而获得比人类更高的经济效率。如果真是这样，很少有用户会仅仅因为偶尔能找到新奇的见解，就愿意为 LLM 的使用支付 20 倍的费用。   

如果没有办法将检索到的事实缩小到“仅”与用户相关的事实以节省计算量，则尤其如此；最遥远和优先级最低的连接可能是重要的连接，因此没有简单的改进方法，无论用户对收到随机双关语或有关⁠CIA 伪造吸血鬼袭击。 

启示

只有高级用户、研究人员或自主代理才会愿意支付“白日梦税”（要么以更高的前期培训资本成本的形式，要么以支付在线白日梦的费用来专门解决当前问题，以实现渐近缩放改进，参见人工智能研究员安迪·琼斯(Andy Jones， 2021 年， https://arxiv.org/abs/2104.03113）。

数据护城河。因此，这可能会成为强化学习扩展的主要形式，数十亿美元的计算资源将投入到“白日梦人工智能”中，以避免“数据墙”和⁠为下一代小型廉价的 LLM 创建专有训练数据。（这些训练数据直接提供给大多数付费用户，而最昂贵的层级则保留用于最有价值的用途，例如研发。）这些白日梦可以作为一道有趣的护城河，防止从 API 记录中进行简单的数据提炼和廉价的前沿模型克隆——这种提炼只适用于你知道要问的事情，但这里的重点是你不知道要问什么。（如果你知道，使用任何 API 也都不重要了。） 

给定 RL⁠扩展法则⁠和不断增加的资本投资，LLM 可能需要变得缓慢而昂贵，以便它们能够快速而便宜。

gwern.net