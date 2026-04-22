---
eid: 23ab338682f5
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:21'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLJE7s30kTGQNrwhSxC7n292Z4wPmjacFxNiaxzLtGEG76gELlVZjq3icqibibaGG4X0Q4xL7ic5YfbMSA/0?wx_fmt=jpeg)

特沃斯基神经网络：具有可区分的 Tversky 相似度的心理可信深度学习
====================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

**作者：**_Moussa Koulako Bala Doumbouya、Dan Jurafsky、Christopher D. Manning_**论文：**https://arxiv.org/abs/2506.11035  

每年都会出现一些有趣的架构，它们会改变一些基本的构建模块。去年的 KAN 就是一个例子，他们改变了神经元激活函数的参数化（尽管一年后的结果尚不清楚——似乎出现了许多后续研究，但 KAN 尚未取代任何领域）。当前的这项工作也是如此，他们将接近函数从经典的标量积（例如 Transformer 中的标量积，或大致相同的余弦相似度）更改为以 Amos Tversky 命名的更复杂的非对称函数。Jurafsky 和 Manning 是论文的合著者（在 KAN 方面，Tegmark 也是合著者），所以这些人并非完全随机。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLJE7s30kTGQNrwhSxC7n29icib74DsbaQTW2RWyzLQW4bWuxGRBckicePHg4yfyIibqGnic7Ja0Sr5UqQ/640?wx_fmt=jpeg&from=appmsg)

  

有什么想法？


----------

从 CNN 到 Transformer，现代深度学习架构都建立在一个基本但经常被忽视的假设之上：概念之间的相似性可以用点积或余弦相似度等函数进行几何度量。虽然这种方法在计算上很方便，但认知心理学早已发现，这种几何模型难以准确反映人类的相似性判断。正如阿莫斯·特沃斯基 (Amos Tversky) 在其 1977 年的里程碑式著作中所指出的，人类对相似性的感知往往是不对称的——我们会说儿子更像父亲，而不是父亲更像儿子。这种不对称性违背了几何模型固有的度量属性。

Tversky 提出了一种替代方案：一个特征匹配模型，其中相似度是共同特征和区别特征的函数。尽管该模型在心理学上看似合理，但它依赖于离散集合运算，与现代深度学习所依赖的可微分梯度优化算法不兼容。本文的作者巧妙地弥补了这一缺陷。

可微分的 Tversky 相似度


--------------------

关键创新在于对 Tversky 相似度进行可微分参数化。作者提出了一种对偶表示，其中对象同时是向量（通常为_R维_）和特征集（这是新的）。如果对象向量与特征向量的标量积为正，则认为某个特征（来自给定的有限集_Ω_ ）在对象中“存在”。这种构造允许将传统的离散交集和差集运算重新表述为可微分函数。

Tversky相似度函数定义为：

_S(a, b) = θf(A ∩ B) − αf(A − B) − βf(B − A),_ （1）

其中_A_和_B分别是对象__a_和_b_的特征集，_{θ, α, β}_是可学习参数。公式中，第一项表示对象 a 的共同特征，第二项表示对象_a的显著特征，第三项表示对象__b_的显著特征。

针对特征定义了以下函数：

_物体A_特征的**显著性或突出性**是该物体中所有特征正标量积的总和。一个不太显著的物体（例如，儿子）与一个更显著的物体（父亲）更相似，反之亦然。

_对象A_和_B的_**交集**（共同特征）通过函数_Ψ_定义，该函数聚合了两个对象中存在的特征。他们尝试将, , , , ,作为_Ψ_ 。`min``max``product``mean``gmean``softmin`

**差异**（第一个对象中存在但第二个对象中不存在的特征）有两种定义方式。第一种方法`ignorematch`，只考虑_A中存在_但不存在于_B中的特征_。另一种方法，也考虑两个对象中都存在但在_A_`subtractmatch`中更明显的特征。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLJE7s30kTGQNrwhSxC7n29dUI4WP65vv4UPtzOn0WbGWVlYgcicicibDHz7B2MnWOGPTJ8jVHfnWtAg/640?wx_fmt=jpeg&from=appmsg)

接下来，Tversky 神经网络基于两个新的构建块进行定义：

*   **Tversky 相似度层**，类似于点积或余弦相似度等度量相似度函数。通过上述函数 (1)定义对象_a∈Rd和__b∈Rd__的_相似度，其中_{θ, α, β}为参数_。返回一个标量。
    
      
    
    ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLJE7s30kTGQNrwhSxC7n293A3qicpLj4QCcicYoib5pPAicGRRIicEqYWmSn0w5KQZnUAonYB5kzj77TA/640?wx_fmt=jpeg&from=appmsg)
    
*   **Tversky 投影层**，类似于全连接层。它是向量 a∈Rd 的非线性投影_，__计算__输入a与__p_个原型（每个原型的相似度为_Rd_ _）_的相似度，因此输出为向量_Rp_ _。_本质上，它将输入向量投影到一组已学习的“原型”向量_Π上_。然而，它并非使用简单的标量积，而是在 Tversky 相似度层中使用了更复杂、更具表现力的非线性 Tversky 相似度函数。
    
      
    
    ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLJE7s30kTGQNrwhSxC7n297Wm7fFAVW8VDib6Hx4v3BYheM08ECPnqTqzMRxM1wSiaGowbg02xMU7A/640?wx_fmt=jpeg&from=appmsg)
    
      
    
      
    

总的来说，Tversky 神经网络中可学习的参数包括：

*   原型向量，_π_
    
*   特征向量，_Ω_
    
*   权重_α, β, θ_
    

_π_和_Ω_可以在不同层之间共享。

这个新层本质上更加强大。作者建设性地证明了，单个 Tversky 投影层可以模拟非线性异或函数，而这对于单个线性层来说是不可能的，这证明了其表达能力的提升。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLJE7s30kTGQNrwhSxC7n29mLaNNicCgH8dMneRxQEmTXsVVwDe35GXMsaCFN4ydG3RPdQmlK0sKdw/640?wx_fmt=jpeg&from=appmsg)

然而，这里有一个细微的差别。异或运算的例子，输入是一个包含两个数字的向量，进行异或运算，使用了11个可学习的参数。好吧，一个经典的神经元无法进行异或运算，但一个包含两个神经元和一个输出神经元的简单网络已经可以进行异或运算，而且它只有6个可学习的权重——每个神经元两个，偏差似乎没有必要。即使有偏差，权重仍然有9个，少于11个。所以，这是一个值得怀疑的优势；我也可以把所有这些嵌入到一个新型的神经元中，并说它更强大。

Tversky 网络中可学习的原型和特征向量仍然需要学习；实验中并非所有初始化都能成功。而且超参数（向量数量）也需要以某种方式进行选择。

结果


------

用 Tversky 投影层替换标准线性层会在各个领域带来显著的改进：

*   **图像识别**：在将冻结的 ResNet-50 调整用于分类任务时，使用 Tversky 投影层（=Tversky-ResNet-50）替代输出端的线性投影层，可将准确率从 36.0% 提升至 44.9%（NABirds），并将准确率从 57.4% 提升至 62.3%（MNIST）。在未冻结的网络上，这种提升并不明显；从头开始训练时，效果会略微明显一些。
    
      
    
    ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLJE7s30kTGQNrwhSxC7n2961VltEc5o0KLRZc1VbaoS6bib0Bq3Qb0GjGapBZjEDqcpzicGSJpIJTw/640?wx_fmt=jpeg&from=appmsg)
    
      
    
*   **语言建模**：在具有共享（绑定）原型的 Penn Treebank 数据集上从头开始训练 GPT-2 small 时，用 Tversky 层（=TverskyGPT-2）替换线性层同时将困惑度降低了 7.5%，并将参数数量减少了 34.8%。
    
    ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLJE7s30kTGQNrwhSxC7n29a2L7cPNlyxCQialJekaFJIZb5mAc76JPmPKqzkyC4yjTYSgsr5qaKFw/640?wx_fmt=jpeg&from=appmsg)
    
      
    

原型和特征向量在各处随机初始化，`Product`并`ignorematch`用作减少交集和差异。

该模型的另一个有用特性是可解释性。大多数现代可解释人工智能 (XAI) 方法，例如 LIME 或 Grad-CAM，都是事后推理的，这意味着它们试图在模型被训练成黑箱之后，从外部解释其决策过程。与它们不同，Tversky 框架的设计使其具有可解释性。其基本操作基于心理学上直觉的共同特征和独特特征概念，提供了一种内置的、透明的语言来解释模型推理。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLJE7s30kTGQNrwhSxC7n29icxMMDwianWHNLoK4Ea2hibPOgEVw0iagHJeRpQbGsfec5mmTflMXPAmDg/640?wx_fmt=jpeg&from=appmsg)

作者提出了一种新的输入数据空间可视化技术，允许直接在输入空间中可视化学习到的原型和特征。以 MNIST 为例，他们展示了 Tversky 层学习到的原型和特征，这些原型和特征对应于可识别、人类可解释的手写数字笔画和曲线。相比之下，基线线性层学习到的是晦涩难懂、难以解释的纹理模式。这使得我们能够从共性和独特性的角度对模型决策进行原则性解释。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLJE7s30kTGQNrwhSxC7n29gIQ8U6WNxklicnw9Tich2sgSk1VQA8pRA2t8QKaTTKF3f520PcATwqqQ/640?wx_fmt=jpeg&from=appmsg)

作者甚至发现，经过训练的模型能够持续学习_α > β 的参数_。这意味着输入（“儿子”）的独特特征比原型（“父亲”）的独特特征具有更大的权重。这直接证实了特沃斯基最初的显著性假设，并表明该模型不仅运行良好，而且能够以心理一致的方式学习。

* * *

总体来说很酷。它需要扩展到Transformer和注意力机制。在论文中，他们只将其应用于投影块。