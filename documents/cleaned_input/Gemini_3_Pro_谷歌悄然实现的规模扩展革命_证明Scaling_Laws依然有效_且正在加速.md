---
eid: 0afd16b1500f92d4002880573b0bf8027732b964
research_type: T2
priority: 10
is_stale: false
strategic_alert: true
topic_tags: ["ai_supplychain"]
---
Gemini 3 Pro：谷歌悄然实现的规模扩展革命，证明Scaling Laws依然有效，且正在加速


2025年11月18日，Google DeepMind以预览形式低调发布了Gemini 3 Pro，并称其为“迄今最具智能的模型”。它没有伴随盛大的发布会，也没有公布具体的参数量，仅有一张基准测试表。DeepMind的Oriol Vinyals在帖文中表示，从Gemini 2.5到3.0的预训练（Pre-training）提升是“我们迄今所见最大的一次”，并断言“前方没有任何墙”。

AI社区瞬间沸腾。短短几小时内，泄露消息、内部传闻以及粗略计算迅速汇聚成一个惊人共识：Gemini 3 Pro是一个参数量达数万亿的MoE模型，其总参数很可能落在5到10万亿（5T–10T）区间。该模型原生运行在谷歌全新一代TPU v7 “Ironwood”集群上，而该集群仅在两周前（11月6日）才正式进入全面可用阶段。

这不仅仅是又一次增量迭代。它是迄今最有力的证据，证明纯粹的规模扩展（更多数据、更多算力、更大的模型）仍然是前沿AI进步的主导力量，即便其他参与者正在追逐架构创新或测试时计算（Inference-time Compute）。

打破“平台期”叙事的性能飞跃

Gemini 3 Pro的官方评测结果（全部为单次尝试、无投票、无额外测试时算力）相较Gemini 2.5 Pro以及竞品实现了爆炸性提升：


这些并非挑选性的结果。谷歌在几乎所有主要基准上都取得领先或并列领先，优势往往达到两位数。特别是在代理式任务（工具使用、终端操作、编程）和视觉推理领域表现出的跃升尤为惊人，这正是纯规模扩展在跨越特定算力阈值后，历史上带来超额回报的领域。

Gemini 3 Deep Think（一个类似于o3-mini high的推理模式预览）进一步将记录推高：在ARC-AGI-2上配合代码执行达到45.1%，Humanity's Last Exam达到41%，均为目前公开的最高分数。

参数量传闻：5T是底线，7.5T–12T成为主流共识

谷歌一如既往地没有公布模型规模。但谣言传播极快，且来源可信：

*   Max Weinbach（Creative Strategies分析师，多次准确命中谷歌供应链信息）：表示“约5T参数，运行在Ironwood上。很多内部人士都这么认为。”

*   @scaling01基于近期稀疏MoE推理模型回归与Ironwood内存限制的详细分析：平均估算约7.5T（95%置信区间1.7T–12.6T），上限由单机架FP4推理时的KV Cache限制决定（约12.6T）。

*   其他声音（Ben Pouladian等硬件圈人士）：预估在4T–10T区间，多人认为5T仍是“保守估计”。

*   模型卡片（Model Card）（短暂泄露，后经多方证实）：明确标注为“稀疏混合专家（sparse mixture-of-experts，MoE）Transformer模型”。虽无具体数字，但确认了支持超大规模总参数的架构（活跃参数预计1000亿–4000亿左右）。


时间线完美契合：Ironwood于11月6日正式可用，Gemini 3 Pro预览版11月18日上线。这显然是一款从零开始为新芯片量身打造的模型。

Ironwood：让多万亿参数模型实际可用的推理巨兽

谷歌第七代TPU “Ironwood”专为推理时代而优化：

*   单芯片：4614 TFLOPS FP8算力，192 GB HBM3E内存（带宽7.37 TB/s）

*   完整Pod：9216芯片 → 42.5 ExaFLOPS FP8总算力，总计1.77 PB HBM内存

*   专有的9.6 Tb/s芯片间互连（Interconnect）+光电路交换（Optical Circuit Switching），支持零宕机扩展（Zero-downtime Scaling）

*   单机架在FP4精度下可支持约12–24T参数推理（取决于KV Cache占用情况）


正因如此，Gemini 3 Pro才能在发布当天即覆盖谷歌全部产品表面（搜索AI模式、Gemini App、NotebookLM等），实现盈利级经济学（Profit-level Economics）。同时，API定价为2–18美元/百万token，虽贵但物有所值。

NVIDIA仍主导开放市场，但谷歌已拥有生产就绪的Ironwood Pod，这意味着他们能在其他人还在等待Blackwell Ultra或Rubin晶圆时，提前6–12个月迭代前沿规模。

这意味着什么：Scaling Laws不仅活着，而且在谷歌这里正在加速
