---
eid: ba56755afef0
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJE8NzZZNg3u8agpz5zm8584iaNLun61F2BGsicx6Zibqg5gQpic0Qib7buBPzhOJ16Jiag3svYZLOZY3wA/0?wx_fmt=jpeg)

DeepSeek 的 mHC：当残差连接爆发时
=======================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Taylor Kolasinski

**你用过的所有 Transformer 都采用了 2016 年至今的相同残差连接设计。**

GPT-5、Claude、Llama、Gemini，它们本质上都做着同样的事情：x+F(x) 网络中有一条信息流，每一层都为其添加信息。

DeepSeek 问道：如果它更宽呢？

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJE8NzZZNg3u8agpz5zm858CPNoXmwyBJCOt0N3scx2ZM1K3dzoRVaKQRSrVSx5ocZc1X9gzic8dhA/640?wx_fmt=png&from=appmsg)

准备工作
----

**标准残差连接**是所有现代 Transformer 的核心。其原理很简单：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJE8NzZZNg3u8agpz5zm858r4MB4VecusoJgLpuiaYAgib8P6iaBqfDCKlib8sXj59KHZa2hiafKy6z1LQ/640?wx_fmt=png&from=appmsg)

输入保持不变，加上该层的输出。只有一条信息流。输入的内容会输出，外加学习到的更新。这就是为什么Transformer模型可以有数百层深度：梯度有一条清晰的反向路径。简单。稳定。自2016年以来未曾改变。

**超连接**采用了一种不同的方法。它不是处理单个数据流，而是扩展到**n 个并行数据流**，并具有可学习的混合矩阵：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJE8NzZZNg3u8agpz5zm858TOLHctuKFIxYU3MibQRb8JTJdubAJKuAZA7ia29CWB25IZ3cjLKesKdw/640?wx_fmt=png&from=appmsg)

与标准残差相比：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJE8NzZZNg3u8agpz5zm858bBt1Wib2OMtCZSjibFiauqCkKts4833jKHCC0APBOXsAjV4QtLvn67T8w/640?wx_fmt=png&from=appmsg)

信息流动受三个矩阵控制：

*   **H\_res**：残差路径中各股流的混合情况（红色交叉点）
*   **H\_pre**：流在进入该层之前如何合并
*   **H\_post**：该层的输出如何分发回流

表达力更强。参数更多，计算开销却微乎其微。理论上性能更好。

问题在于？这些混合矩阵**不受约束**。它们可以放大信号，而不仅仅是路由信号。

* * *

爆炸
--

在激进的学习率下，我的复现模型中超连接（HC）信号放大倍数达到了7倍，最终才趋于平缓。Amax（行和列绝对值之和的最大值）衡量的是矩阵能够放大信号的程度。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJE8NzZZNg3u8agpz5zm858VhjwJ7hp0hOQHyDVdnNAkgbedZiaIib6HAgGfpcqQvXiaWoneeiceGILGw/640?wx_fmt=png&from=appmsg)

在我1000万参数规模下，这种情况尚可接受。但DeepSeek在270亿参数规模下也遇到了这个问题：

> “Amax增益幅度可达到峰值3000的极端值”

这不是笔误。放大了三千倍。在 270 亿个参数下，不受约束的 HC 不仅仅是漂移，而是爆发式增长。我的 1000 万次复制达到 9.2 倍，是这种指数级崩溃的早期预警信号。

这就是为什么不受约束的混合矩阵会在规模扩大时失效的原因。微小的放大效应会呈指数级累积。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJE8NzZZNg3u8agpz5zm858PRMP11fgQsZ5k1Mkibt8FA1khxVlHLuvqVvTAFbqoYvMhwLzDLhGdtA/640?wx_fmt=png&from=appmsg)

在高学习率下，HC信号放大倍数达到7倍后急剧下降。mHC值则保持在1.0。

* * *

解决方法：约束流形
---------

DeepSeek 的修复方法很简洁：将混合矩阵约束为_双重随机矩阵_。

双随机矩阵具有：

*   所有非负条目
*   行数之和为 1
*   各列之和为 1

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJE8NzZZNg3u8agpz5zm858rpL1dODPQOdZMovRMxtfweKjtCYoaEwTn9Hso781mOXbqWABfWO4kA/640?wx_fmt=png&from=appmsg)

这意味着混合操作只能对数据流进行_加权平均_。它可以路由信息、打乱顺序、混合信息，但不能放大信息。

**方法是什么？**使用辛克霍恩-克诺普算法。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJE8NzZZNg3u8agpz5zm8585YJQGwpFLvMDYhMZ6NmmribxiccIn5N0Y0py25014qeuvlooCKjiaX7GQ/640?wx_fmt=png&from=appmsg)

算法非常简单：

1.  **从任意矩阵**（原始学习权重）开始
2.  **进行指数运算**，使所有元素均为正数：P\=e\*\*H
3.  **将行规范化，**使每行之和为 1。
4.  **将列标准化，**使每列的总和为 1。
5.  **重复步骤 3-4**直至收敛。

就这样。交替进行行和列归一化。20 次迭代就足够了。

这个过程是_可微的_。梯度会贯穿所有二十次迭代。网络学习原始权重 H。Sinkhorn 确保实际混合矩阵始终是双重随机的。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJE8NzZZNg3u8agpz5zm858smzFw71hDMwsUibyUnzHmPiaNuLMXGA9LaTpib3fjMNSosfAHF6HXPcmg/640?wx_fmt=png&from=appmsg)

我第一次看到这种做法时，感觉就像作弊。你不是在学习稳定性，而是在强行追求稳定性。但有些特性不应该被学习，而应该被保证。

技术说明：严格来说，只有递归矩阵 H\_res 需要完整的 Sinkhorn 双随机处理。它负责逐层累积误差。输入/输出混合器（H\_pre、H\_post）仅通过 sigmoid 函数进行约束。Sinkhorn 的计算成本仅在最关键的地方才会产生。

* * *

结果
--

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJE8NzZZNg3u8agpz5zm858FwjlI7nyQiafDKZuxo0EMwf22UI2L9qeGQjlAKSzOv6cNv891F0GjfA/640?wx_fmt=png&from=appmsg)

在 24 深度处的 3 个种子中：HC（红色）变化很大，mHC（青色）非常一致。

### 种子变异结果（深度 24，3 粒种子）

模型

价值损失（平均值±标准差）

最大 Amax（平均值 ± 标准差）

HC

0.884 ± 0.033

6.77 ± 0.60

mHC

1.116 ± 0.012

1.00 ± 0.00

HC 在原始性能方面胜出：验证损失为 0.88，而其他模型为 1.12。在 1000 万参数的情况下，mHC 约束就像一种稳定性税；你会因此牺牲一些表达能力。但在 270 亿参数的情况下，这种稳定性税是防止模型崩溃到 NaN 值的唯一因素。

但看看方差。HC 的损失在不同种子之间的波动是 Amax 的三倍（±0.033 对比 ±0.012）。而 Amax 呢？HC 的损失值会根据种子在 6.1 到 7.6 之间波动。mHC 始终为 1.00。无论种子如何，每次运行都如此，方差为零。

在 1000 万个参数的情况下，这种不稳定性尚可接受，HC 仍然胜出。但当参数数量达到 270 亿时，原本 6-7 倍的放大倍数会变成 3000 倍。在这种规模下，你无法再冒险了。

### 深度缩放

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJE8NzZZNg3u8agpz5zm858Kz0OtTLw5wJVmT3uJZHs95O1kAoHibibSYt1tVOuy18US3ofJX1qZ49g/640?wx_fmt=png&from=appmsg)

更深层的模型学习效果更好，但放大效应更不稳定。

我还扫描了 6 到 24 层的深度（参数预算恒定为约 1100 万）：

*   **损失随深度增加而改善**，直至不再改善。深度 20 时达到最佳平衡点（价值损失为 0.85）。深度 24 时损失略有下降（0.93），这是由于尺寸缩小至 192 时宽度瓶颈造成的。
*   **Amax 值难以预测。**深度 20 的 Amax 值飙升至 9.2 倍，深度 12 的 Amax 值达到 6.6 倍，而深度 8 的 Amax 值则保持在 4.3 倍。两者之间没有明确的关联；HC 值变化无常。

### 实验详情

**数据集：** TinyShakespeare（约100万个字符，字符级）**模型：** GPT-2架构，约1000万个参数**训练：** 5000步，AdamW（β1=0.9，β2=0.95），权重衰减0.1，余弦线性回归衰减**硬件：**苹果M系列（MPS）

**深度扫描：** 8 种配置（6-24 层），宽度调整以保持约 1100 万个参数。**种子变化：**深度 24 处有 3 个种子（42、123、456）。

* * *

为什么这很重要
-------

残差连接不仅仅是帮助梯度流动的技巧，它们更是一种守恒定律。

在物理学中，守恒定律限制了可能性，但也使得预测成为可能。你无法制造永动机，但你可以精确计算出小球的落点。

残差连接中的恒等映射与之类似。它通过阻止任意变换来约束网络，从而保证网络的稳定性。信号幅度得以保留。

HC 破坏了信号守恒；mHC 恢复了信号守恒，不是通过恢复原状，而是通过找到一个更丰富的流形，该流形仍然能够保持信号守恒。

2016年，He 等人提出了ResNet来解决梯度消失问题，确保信号不会消失。十年后，出现了相反的问题：超连接导致的信号爆炸。恒等映射通过被动的方式解决了第一个问题。mHC通过强制执行守恒性解决了第二个问题。

> 每一条剩余连接都是一条守恒定律。mHC 负责执行这条定律。

这不是权宜之计，也不是花招。而是一种原则性的约束，它使架构能够在大规模应用中正常运行。

* * *

要点总结
----

1.  **流持久性漏洞让我大吃一惊。**我的第一个实现看起来没问题。公式与论文一致。代码也能运行。但我却将输出投影回单个流，并在每一层重新扩展它，这破坏了并行架构。“超连接”中的“超”部分实际上什么都没做。三个独立的审核都说“看起来没问题”。这个漏洞是架构上的，而不是数学上的。我之所以发现它，是因为我问自己：“等等，层与层之间实际流动的是什么形状的数据？”
    
2.  **约束并非限制，而是保障。**双重随机投影强制稳定。你不是在学习良好行为，而是在杜绝不良行为。我的第一反应是：“这不够优雅，简直是束缚。” 然后我看到HC达到了7倍放大。哦，原来如此。
    
3.  **乏味的选择方案层出不穷。**标准残差连接自 2016 年以来一直存在，并非因为它们是最优的，而是因为它们稳定。HC 更具表现力，但更脆弱。mHC 找到了一个折衷方案：比标准残差更具表现力，且具有稳定性保证。
    

taylorkolasinski.com

![🧠 DeepSeek Is Planning to Disrupt Large AI Models — And It Starts With mHC  Architecture | by Greek Ai | CodeToDeploy | Jan, 2026 | Medium](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJE8NzZZNg3u8agpz5zm858LzibC3ib0scl6fzaK0X120aYYk2xJ2RddVuzWFfhOPWicfEISXsocz5Vg/640?wx_fmt=jpeg&from=appmsg)