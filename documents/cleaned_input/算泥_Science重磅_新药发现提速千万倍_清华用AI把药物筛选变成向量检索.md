---
eid: ae2a98647b93
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: 算泥
strategic_alert: false
triage_date: '2026-02-01 19:48:02'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ866tOEutsclkg3Xasxr72QR9IPDwIAIZeX6pdq1C7RZxlFm1hKuObmvg/0?wx_fmt=jpeg)

Science重磅！新药发现提速千万倍，清华用AI把药物筛选变成向量检索
====================================

原创 suani suani [算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

算泥社区是集 “AI 大模型开发服务 + 算法 + 算力” 于一体的开源生态社区，欢迎关注！

  

在这浩瀚的宇宙中，如果说还有什么比星辰大海更难以穷尽的，那便是微观世界的化学空间。

理论上可合成的小分子数量高达10的60次方这个天文数字，而人类已知蛋白质靶点虽然只有数万个，却像是一把把等待开启的精密生物锁。

长期以来，药物研发就像是在黑暗中大海捞针，拿着几把钥匙去试无数把锁。

清华大学智能产业研究院（AIR）与北京智源人工智能研究院健康计算联合研究中心，在最新一期《科学》（Science）杂志上发表了一项名为 DrugCLIP 的研究成果。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86nA8dORGxG6BIuFscz0AxqwgSaiaRNs8cA3IQEH7IQBqmHNs1cosRib5A/640?wx_fmt=png&from=appmsg)

这项技术将人工智能中的“对比学习”引入药物发现领域，把复杂的分子对接问题转化为高效的向量检索问题，实现了虚拟筛选速度千万倍的提升。

它不仅在计算机模拟中跑分优异，更在湿实验中成功找到了针对精神疾病靶点和传统“不可成药”癌症靶点的全新活性分子。

更令人惊叹的是，利用这一工具，团队在一天之内完成了人类全基因组蛋白质的药物虚拟筛选，构建了全球首个覆盖全人类蛋白质组的药物筛选数据库。

### 传统药物筛选的困局

人类在与疾病的漫长斗争中，药物发现始终是最艰难的战场。

人类基因组编码了大约两万多种蛋白质，它们是生命活动的执行者，也是疾病发生的根源。

在这两万多种蛋白中，被现有的临床药物所覆盖的靶点仅仅是沧海一粟。大约90%的潜在致病靶点，至今仍缺乏有效的小分子治疗药物。

造成这一局面的原因，既有生物学上的未知，也有计算学上的瓶颈。

在过去几十年里，基于结构的虚拟筛选一直是早期药物发现的重要手段。其基本原理被称为“锁钥模型”：蛋白质口袋是“锁”，小分子药物是“钥匙”。

传统的分子对接软件，需要模拟这把钥匙插入锁孔的每一个角度、每一种姿态，计算原子之间的物理相互作用力，最终给出一个结合能力的评分。

这种基于物理模拟的方法虽然符合直觉，但计算成本极为高昂。要对一个蛋白质靶点筛选数亿个化合物，往往需要消耗巨大的超算资源，耗时数月甚至数年。

近年来，以 AlphaFold 为代表的蛋白质结构预测技术横空出世，几乎一夜之间解决了“锁”的结构问题。

生物学家们突然拥有了人类基因组几乎所有蛋白质的三维结构预测模型。

这本应是药物研发的黄金时代，却意外地撞上了另一堵墙：即使我们知道了所有锁的形状，现有的虚拟筛选工具却根本来不及去试那无穷无尽的钥匙。

这是一个简单的算术题：面对 1 万个蛋白质靶点，每个靶点筛选 10 亿个候选分子，总共需要进行10的13次方次对接打分。

如果使用目前最先进的分子对接软件，完成这一任务需要数百年的时间。算力瓶颈，硬生生地卡住了从蛋白质结构到新药发现的咽喉。

传统的深度学习方法虽然在一定程度上提升了速度，但往往牺牲了准确性，或者泛化能力较差，难以处理 AlphaFold 预测出的、未经实验验证的复杂结构。

行业迫切需要一种全新的范式，一种能够匹配 AlphaFold 时代数据规模的超高速筛选工具。

DrugCLIP 正是为了打破这一算力僵局。它不再试图去模拟原子层面的物理碰撞，而是另辟蹊径，用数学的语言重新定义了蛋白质与分子的结合关系。

### 分子对接重构为高维空间向量检索

DrugCLIP 的核心理念源自计算机视觉领域的“对比学习”。

在图像识别中，OpenAI 的 CLIP 模型通过学习海量的“文本-图像”对，掌握了将文字描述和视觉画面映射到同一个数学空间的能力。

当你搜索“一只在草地上奔跑的狗”，系统不需要去理解像素的物理含义，只需要在那个数学空间里，找到距离“奔跑的狗”这段文字最近的图像向量。

清华大学的研究团队敏锐地捕捉到了这一技术与药物筛选的共通之处。

在生物学中，蛋白质口袋的三维结构与能与之结合的小分子之间，也存在着某种内在的对应关系。

DrugCLIP 将蛋白质口袋看作一种模态，将小分子看作另一种模态。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ8641XUoMVrFWvMbibEFJic8Yh15v2ibuuHqyumd6gO8LSj9OdIhgnibIqazA/640?wx_fmt=png&from=appmsg)

通过学习大量已知的蛋白质-配体复合物结构数据，以及海量的合成数据，DrugCLIP 学会了将这两种截然不同的三维物体编码进同一个高维向量空间。

在这个统一的“潜在空间”里，如果一个小分子能够结合某个蛋白质口袋，它们对应的向量就会在这个空间里无限靠近；反之，如果不能结合，它们在空间上的距离就会非常遥远。

这种范式的转变是革命性的。传统的分子对接是在做复杂的物理模拟题，而 DrugCLIP 则是在做极速的几何检索题。

一旦训练完成，筛选过程就变成了一个简单的向量搜索过程。

对于任何一个给定的蛋白质靶点，DrugCLIP 都能将其口袋结构瞬间转化为一个高维向量。

随后，系统只需在预先计算好的小分子向量库中，利用成熟的稠密检索技术，快速找到那些在空间距离上最接近的分子向量。

这种机制带来的速度提升是惊人的。在同样的硬件条件下，DrugCLIP 的筛选速度比传统分子对接软件快 1000 万倍。

在 128 核 CPU 配合 8 张 GPU 的计算节点上，它筛选 100 万个候选分子仅需 0.02 秒。

这意味着，原本需要数百年才能完成的全基因组规模筛选，现在被压缩到了几天甚至几小时的量级。

除了速度，准确性是药物筛选的另一条生命线。

DrugCLIP 并没有因为追求速度而牺牲精度。它引入了三维结构预训练和多模态编码技术，能够精准捕捉蛋白质口袋的几何形状、静电势分布以及疏水性等关键理化特征。

为了更好地适配 AlphaFold 预测的结构，团队还专门开发了一个名为 GenPack 的生成式口袋优化模块。

AlphaFold 预测的结构通常是蛋白质在自然舒展状态下的样子（apo 态），而药物结合时蛋白质往往会发生构象变化。

GenPack 能够基于预测结构，智能地生成并修正口袋的结合形态，使其更接近真实的药物结合状态。这一创新极大地提升了模型在处理非实验结构时的成功率。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86Q812fC5C82IY8JWIIAPyqia5IVQvf7M3RZuCVm1kA5TKNWSnicIYKJbg/640?wx_fmt=png&from=appmsg)

在 DUD-E 和 LIT-PCBA 这两个国际公认的虚拟筛选基准测试集中，DrugCLIP 在富集因子（EF1%）和接收者操作特征曲线下面积（AUC）等关键指标上，全面超越了包括 AutoDock Vina 在内的传统对接工具，也击败了当前最先进的深度学习基线模型。

### 从计算机跑分到冷冻电镜验证

去甲肾上腺素转运体（NET）是一个与抑郁症、注意缺陷多动障碍（ADHD）以及疼痛管理密切相关的成熟靶点。

虽然市场上已有多款针对 NET 的抑制剂药物，但它们往往存在选择性不高、副作用大等问题，临床上依然迫切需要结构新颖、活性更好的候选药物。

团队利用 DrugCLIP 模型，从 1.6 亿个商业可得的化合物库中进行海量筛选。

凭借着极高的计算效率，他们迅速锁定了约 100 个高评分分子进行采购和实验验证。在随后的同位素配体转运实验中，令人振奋的结果出现了：在这 100 个分子中，有 15 个展现出了显著的抑制活性。

更为惊人的是，其中 12 个分子的结合能力甚至优于著名的抗抑郁药物安非他酮。

为了彻底证实这些分子的作用机理，团队与清华大学闫创业教授团队合作，利用冷冻电镜技术成功解析了 NET 蛋白与筛选出的新分子复合物的高分辨率三维结构。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86FDXmgd0dMEI2GmicUfwVrN5xIAaS6ticAQvhKZe5Kic8GtPEGb2SrlQRA/640?wx_fmt=png&from=appmsg)

电镜图像清晰地显示，这些由 AI 推荐的分子，正如预测的那样，精准地嵌入了 NET 蛋白的结合口袋中。这不仅是 DrugCLIP 预测能力的铁证，也为后续的药物优化提供了宝贵的结构生物学依据。

TRIP12 蛋白是一种 E3 泛素连接酶，在肿瘤细胞中，它会促进抑癌基因 TP53 的降解，从而充当癌症的“帮凶”；在神经系统中，它又与帕金森病相关的蛋白积累有关。因此，抑制 TRIP12 具有潜在的抗癌和神经保护价值。

然而，TRIP12 是一个典型的“暗物质”靶点。

它的关键催化结构域 HETC 在科学文献中从未有过抑制剂的报道，甚至连带配体的晶体结构都没有，只有一个由 AlphaFold 预测出的理论模型。对于传统的基于结构的药物设计来说，这几乎是一个死局。

面对这个“无药可救”的难题，DrugCLIP 展现出了其在后 AlphaFold 时代的独特价值。

结合 GenPack 模块对 AlphaFold 预测结构进行微调后，团队再次从 160 万个候选分子中筛选出了约 50 个高分分子。

随后的表面等离子共振（SPR）实验结果令人欣喜：其中 10 个分子被证实能够与 TRIP12 发生物理结合。

进一步的酶活性实验确认，其中两个分子不仅能结合，还能有效抑制 TRIP12 的泛素连接酶活性。

这意味着，DrugCLIP 成功地在一个从未有过药物报道的靶点上，实现了“从 0 到 1”的突破，将 AlphaFold 的静态结构预测真正转化为了具有生物功能的活性分子。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86RKGI2C3kJctvTEmt8WvRibOfqanO1q9HnC4HBPuJIjtJC5icHy1b1WpQ/640?wx_fmt=png&from=appmsg)

DrugCLIP 技术的鲁棒性和创新性，成为了驱动科学发现的强力引擎。

### 一天遍历人类蛋白质组

当单点突破成为可能，全面铺开便只是时间问题。

依托 DrugCLIP 惊人的筛选速度，研究团队发起了一项史无前例的宏大计划：对人类全基因组范围内的可成药靶点进行一次地毯式的虚拟筛选。

团队选取了 AlphaFold 预测库中约 1 万个高置信度的人类蛋白质结构，利用计算几何算法识别出约 2 万个潜在的药物结合口袋。

随后，他们调用 DrugCLIP 算法，将这 2 万个口袋作为“查询词”，在包含 5 亿个小分子的庞大数据库中进行全量检索。

这是一场数字宇宙中的超级运算。如果按照传统的对接方法，这相当于要完成 10 万亿对蛋白质-配体的相互作用打分。但在 DrugCLIP 的加持下，仅用了 8 张 GPU 卡，整个筛选过程在 24 小时内便宣告完成。

这次筛选产生了一个包含超过 200 万个高潜力活性分子的巨大数据集。

这一成果被整理并构建成了名为 GenomeScreenDB 的数据库。这是目前全球已知规模最大、覆盖最广的蛋白质-配体筛选数据库，其覆盖的靶点数量远远超过了著名的 ChEMBL 数据库。

GenomeScreenDB 的建立，标志着药物发现模式的一次重要范式转移。

过去，科研人员拿到一个新靶点，往往需要从头开始建立筛选流程，耗时耗力。

现在，对于人类基因组中绝大多数潜在靶点，科研人员可以直接在这个数据库中查询到 AI 推荐的高潜力先导化合物。

这就像是给了探险家一张详细的藏宝图，直接指明了宝藏的大致方位，极大地降低了探索新靶点的门槛和风险。

这一资源已面向全球科研社区免费开放。

无论是研究罕见病的学术机构，还是寻找下一个重磅炸弹药物的制药企业，都可以利用这一数据宝库，加速他们的研发进程。

特别是对于那些像 TRIP12 一样缺乏研究基础的“冷门”靶点，GenomeScreenDB 提供的不仅仅是数据，更是启动研究的信心和起点。

DrugCLIP 及其衍生的数据库，正在将药物发现从手工作坊式的试错，推向工业化、智能化的搜索时代。

它让全基因组规模的药物筛选不再是遥不可及的梦想，而成为了一项触手可及的基础设施服务。

在人类解码生命奥秘的征途上，AlphaFold 为我们点亮了蛋白质结构的灯塔，而 DrugCLIP 则为我们造出了一艘能够极速穿越化学迷雾的快船。

参考资料：

https://www.drugclip.com/index

https://www.science.org/doi/10.1126/science.ads9530

  

END

‍‍

[![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozz7fwicJ1vuRVkBsUqFp9AoxCQzIyECeCK50mcyicW1MY6JONjrSGYQ2P8wTQS9L7OA3U3EhlFNQPA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247487173&idx=1&sn=8860cb7487215f5869c13e134821dc2a&scene=21#wechat_redirect)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4Lct0eC9OInUTV3Zd1Ld4Y7TZ9PpxUkp0ibH7PxHls5xuBEBKwpDZ2cvBw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4LcYy0gSUDfBojibibCKNJ0TyoiccdVs3hFTGGTLpp89vCoRJ3sedDZV6WMg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)