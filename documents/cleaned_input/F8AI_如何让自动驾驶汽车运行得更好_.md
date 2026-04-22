---
eid: 61122d3a5d67
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHknuMWLz09MibkSNOaUvInx4rcyREF6qdxhvhTL7TmovE9ks3knoMZibIMEAY0qsV739fbj80rnsQ/0?wx_fmt=jpeg)

如何让自动驾驶汽车运行得更好？
===============

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Waymo 的 EMMA 和其他端到端驾驶系统的深远影响
----------------------------

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHknuMWLz09MibkSNOaUvIncZEm0gzaia6PyK9uQVtTsywtYxlO34wLFYPJMMdicVgvhTVI6dmIGZ1g/640?wx_fmt=jpeg&from=appmsg)

照片由Andy Li在Unsplash拍摄

想象一下，你是一个饥饿的徒步旅行者，在远离城市的一条小路上迷路了。走了好几英里后，你找到了一条路，并看到一辆汽车向你驶来。你在心里准备向司机表示同情，但当你意识到这辆车是自动驾驶时，你的希望变成了恐惧。没有人可以向你展示你的可信度，也没有人可以向你寻求同情。

你决定不跳到汽车前面，而是试着搭便车，但汽车的软件却将你当作一个奇怪的行人，然后它从你身边呼啸而过。

有时，仅设置紧急呼叫按钮或实时求助热线（以满足加州法律要求）是不够的。一些极端情况需要干预，随着自动驾驶汽车占据越来越多的道路，这种情况会更频繁地发生。像这样的极端情况尤其棘手，因为它们需要根据具体情况进行处理。解决这些问题并不像编写一个痛苦面部分类器那么容易，除非你想让人们摆出痛苦的表情来免费搭车。也许汽车可以利用人工支持，即 Zoox 所称的“远程指导”，来审查真正的案例，同时确保系统不会被利用，这是一个现实而无聊的解决方案，但目前看来是可行的。自动驾驶汽车研究的一个有趣发展掌握着更复杂解决方案的关键。

通常，自动驾驶算法的工作原理是将驾驶分解为模块化组件并熟练掌握它们。不同公司的分解方式不同，但 Waymo 和 Zoox 使用的一种流行方法包含地图绘制、感知、预测和规划模块。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvInOpmVdW1zwjfH4SSUWZZjyDp1bc8AN0IM4gHcsujL91NEpojA1bUv0A/640?wx_fmt=png&from=appmsg)

图 1：传统自动驾驶汽车的核心基础模块。来源：作者提供的图片。

每个模块都只专注于它们经过大量训练的一个功能，这使得它们更容易调试和优化。然后在这些模块之上设计接口以将它们连接起来并使其协同工作。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvIn4TJ6tPl5yf800AlgOxZYfp4QibOODu2sZk7ufMvSazAHzBGUzXxeRdA/640?wx_fmt=png&from=appmsg)

图 2：模块通过接口连接的简化图。来源：作者提供的图片。

使用接口连接这些模块后，管道将在模拟中进一步训练并在现实世界中进行测试。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvInXyKUKiblALaZuyqyj1VwiaSIqXulmzOFd1qkBicOroA5lzaI2SoakGXCA/640?wx_fmt=png&from=appmsg)

图 3：自动驾驶汽车中不同软件组件的组合方式。来源：作者提供的图片。

这种方法效果不错，但效率低下。由于每个模块都是单独训练的，因此接口通常很难使它们很好地协同工作。这意味着汽车无法很好地适应新环境。模块之间通常会累积错误，而僵化的预设规则使情况变得更糟。答案似乎只是在不太可能发生的场景上训练它们，这在直觉上似乎是合理的，但实际上相当不可信。这是因为驾驶场景属于长尾分布。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHknuMWLz09MibkSNOaUvInDamviapHHuPxb8DbAtqJKT2nDAPKbQrJpWr1lOpa8kZOSns58sSGVsQ/640?wx_fmt=jpeg&from=appmsg)

图 4：长尾分布，表明在可能性较小的场景中训练汽车，边际收益会随着训练的深入而递减。来源：作者提供的图片。

这意味着我们拥有最有可能的场景，这些场景很容易训练，但有太多不可能的场景，试图在这些场景上训练我们的模型需要耗费大量的计算资源，而且耗费大量的时间，而得到的回报却微乎其微。这些场景包括鹰头从天而降、突然形成天坑、电线杆倒塌，或者跟在刹车灯保险丝烧断的汽车后面行驶。如果汽车只接受高度相关的数据训练，没有专业知识，很难适应新的解决方案，这就意味着要无休止地追赶，以应对所有这些不太可能发生的场景，或者更糟的是，当出现严重问题时，汽车不得不增加更多的训练场景。

两周前，Waymo Research 发表了一篇关于 EMMA 的论文，这是一种端到端多模态模型，可以彻底解决这一问题。这种端到端模型没有模块化组件，而是包含一个无所不知的 LLM，其所有世界知识都是模型的核心，然后这个 LLM 会进一步微调以驱动汽车。例如，Waymo 的 EMMA 建立在 Google 的 Gemini 之上，而 DriveGPT 则建立在 OpenAI 的 ChatGPT 之上。

然后使用精心设计的提示来训练该核心，以提供背景并提出问题，以推断其空间推理、道路图估计和场景理解能力。LLM 还被要求提供解码后的可视化效果，以分析文本解释是否与 LLM 在模拟中的行为方式相匹配。这种多模式语言输入的融合使训练过程变得更加简单，因为您可以使用单个模型同时训练多个任务，从而通过任务提示的简单变化实现特定于任务的预测。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvIn6A2vlv2gp03y2lTvWjnevAibgqydJQicAe0IFfmOCghIHl9CX0PIiaibow/640?wx_fmt=png&from=appmsg)

图 5：如何训练端到端视觉语言模型进行驾驶。来源：作者提供的图片。

另一个有趣的输入通常是自我变量，它与汽车的优越感无关，而是存储汽车的位置、速度、加速度和方向等数据，以帮助汽车规划出一条平稳、一致的行驶路线。这通过更顺畅的行为转换和在多个连续步骤中与周围代理的一致交互来提高性能。

这些端到端模型在经过模拟测试后，在公共基准上为我们提供了最先进的性能。GPT 知道如何提交 1040 表格，这如何帮助它更好地驾驶？世俗知识和逻辑推理能力意味着在新情况下有更好的表现。该模型还让我们能够对任务进行联合训练，其表现比单任务模型高出 5.5% 以上，尽管输入少得多（没有高清地图、没有界面、无法访问激光雷达或雷达），但仍取得了进步。它们还能更好地理解其他驾驶员的手势、转向信号或口头命令，并且在社交上善于评估周围车辆的驾驶行为和攻击性，并相应地调整它们的预测。您还可以要求它们证明其决策的合理性，这使我们摆脱了它们的“黑匣子”性质，使决策的验证和可追溯性变得更加容易。

除此之外，LLM 还可以帮助创建模拟，然后对其进行测试，因为它们可以标记图像并接收文本输入来创建图像。这可以大大简化构建易于控制的设置的过程，以测试和验证自动驾驶系统的决策边界并模拟各种驾驶情况。

这种方法仍然比较慢，只能输入有限的图像帧，并且计算量更大，但随着我们的 LLM 变得更好、更快、计算成本更低，并结合激光雷达和雷达等附加模式，我们将看到这种多模式方法在 3D 物体检测质量方面成倍地超越专门的专家模型，但这可能还需要几年的时间。

随着端到端自动驾驶汽车行驶时间越来越长，观察它们如何影响周围的人类驾驶员，并在每个城市发展出独特的“汽车气质”或个性将会很有趣。这将是一个有趣的全球驾驶行为案例研究。观察它们如何影响周围的人类驾驶员将会更加有趣。

端到端系统还意味着能够与汽车对话，就像你与 ChatGPT 交谈一样，或者能够走到街上的汽车前向它询问方向。这也意味着我的朋友的故事会少一些，他们发誓再也不会坐在 Waymo 上，因为它差点撞上一辆超速行驶的救护车，或者没有为低飞的鸟停下来。

想象一下，一辆自动驾驶汽车不仅知道自己在一天中的什么时间（在接近午夜的荒凉高速公路上），还知道这意味着什么（行人处于危险之中，很可能遇到麻烦）。想象一下，一辆汽车不仅能够呼救（因为加州法律要求这样做），而且能够真正提供帮助，因为它能够从道德角度进行逻辑推理。现在，这辆车就值得一试了。

参考：

Chen, L.、Sinavski, O.、Hünermann, J.、Karnsund, A.、Willmott, AJ、Birch, D.、Maund, D. 和 Shotton, J. (2023)。_使用 LLM 进行驾驶：融合对象级矢量模态以实现可解释的自动驾驶_(arXiv:2310.01957)。arXiv。https: //doi.org/10.48550/arXiv.2310.01957

Cui, C., Ma, Y., Cao, X., Ye, W., Zhou, Y., Liang, K., Chen, J., Lu, J., Yang, Z., Liao, K.-D., Gao, T., Li, E., Tang, K., Cao, Z., Zhou, T., Liu, A., Yan, X., Mei, S., Cao, J., … Zheng, C. (2024)。自动驾驶多模态大型语言模型调查。2024_年 IEEE/CVF 计算机视觉应用冬季会议 (WACVW)_，958–979。https ://doi.org/10.1109/WACVW60836.2024.00106

Fu, D., Lei, W., Wen, L., Cai, P., Mao, S., Dou, M., Shi, B., & Qiao, Y. (2024). _LimSim++：用于在自动驾驶中部署多模态 LLM 的闭环平台_(arXiv:2402.01246)。arXiv。https: //doi.org/10.48550/arXiv.2402.01246

Hwang, J.-J.、Xu, R.、Lin, H.、Hung, W.-C.、Ji, J.、Choi, K.、Huang, D.、He, T.、Covington, P.、Sapp, B.、Zhou, Y.、Guo, J.、Anguelov, D. 和 Tan, M. (2024)。EMMA _：用于自动驾驶的端到端多模式模型_(arXiv:2410.23262)。arXiv。https: //doi.org/10.48550/arXiv.2410.23262

_“全栈”：自动驾驶背后_。（第二版）。Zoox。2024 年 11 月 26 日检索自https://zoox.com/autonomy

Wang, B., Duan, H., Feng, Y., Chen, X., Fu, Y., Mo, Z., & Di, X. (2024)。_LLM 能否理解自动驾驶游戏中的社会规范？_ (arXiv:2408.12680)。arXiv。https: //doi.org/10.48550/arXiv.2408.12680

Wang, Y.、Jiao, R.、Zhan, SS、Lang, C.、Huang, C.、Wang, Z.、Yang, Z. 和 Zhu, Q. (2024)。_利用大型语言模型实现自动驾驶：安全视角_(arXiv:2312.00812)。arXiv。https: //doi.org/10.48550/arXiv.2312.00812

Xu, Z., Zhang, Y., Xie, E., Zhao, Z., Guo, Y., Wong, K.-YK, Li, Z., & Zhao, H. (2024). _DriveGPT4：通过大型语言模型实现可解释的端到端自动驾驶_(arXiv:2310.01412)。arXiv。https: //doi.org/10.48550/arXiv.2310.01412

Yang, Z., Jia, X., Li, H., 和 Yan, J. (nd). _LLM4Drive：自动驾驶大型语言模型调查_。