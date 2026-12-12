---
eid: f6d682b6f2ff
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:18'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWP6fux9Myc29C4lO5LibN8V1d41fbXJsUWtQRXrvXGU15j3JYje6iaJETg/0?wx_fmt=jpeg)

教 LLM 如何进行实体建模
==============

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

事实证明，LLM 可以制作简单的3D机械零件的CAD模型。而且，我认为他们很快就会非常擅长这项技能。

人工智能机械工程师
---------

代码生成是 LLM 的首个突破性应用。那么，机械工程领域的AI代理会是什么样子呢？材料选择、制造设计、计算机辅助制造（CAM）以及现成零件的比较，都是AI机械工程师的重要能力。或许，最重要的是，AI机械工程师能够设计和改进CAD模型。机械工程师通常使用点击式软件（例如Fusion 360、Solidworks和Onshape）来设计CAD。那么，AI该如何生成这些实体模型呢？

代码生成与 CAD 的结合
-------------

一个颇具前景的方向是在数百万个现有 CAD 文件上训练生成模型。多个 团队正在积极研究这种方法，他们正在研究扩散和变换器架构。我尤其欣赏Autodesk Research的方法，即将参数化基元（点、曲线、形状、挤压等）编码到变换器架构中。然而，据我了解，这些项目中的模型尚无法接受任意输入命令并生成所需的形状。

几周前，我受到了最近使用 LLM 驱动 Blender 的启发，Blender 是一款广泛用于动画制作的开源建模工具。鉴于 LLM 在代码生成方面非常出色，或许可以使用 CAD 建模的编程接口以类似的方式生成实体模型。我立刻想到了OpenSCAD，这是一款开发了 15 年多的开源编程 CAD 工具。它无需使用点击式软件来创建实体模型，而是编写软件脚本，然后将其渲染到实体 CAD 模型中。

LLM 擅长编写 OpenSCAD
-----------------

为了测试它，我在 Cursor 中创建了一个简单的项目，制作了一个空白的 OpenSCAD 脚本（Cursor.scad），并添加了一些 Cursor 规则：

    # Your rule content- We're creating files to model things in open scad. - All the OpenScad files you create will be in Cursor.scad. I've set up this file such that if you edit it, it will automatically be read by OpenScad (it's the open file in the program). - If I want to save what you've done, I'll tell you and you should create a new file and put it in the Saved folder. - That's it! Overtime, if needed, we could create documentation about how to use OpenScad. - If I'm asking you to create a new design, you should delete the current contents of cursor.scad and add the new design into it.- When I make requests you should always first develop a step by step plan. Then tell me the step by step plan. And then I'll tell you to start modeling. - When you're going through the step by step plans, only execute one step at a time. - When you've executed a step, ask the user if its right.

然后，我开始使用 Cursor 创建实体模型。

这里有一个例子：“创建一个 iPhone 外壳”。

![iPhone GIF](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPzTUPovdplHW243JwGBBkRCXMYq7tMzch4st7xWGG8BibnWekEibDo4Dg/640?wx_fmt=gif&from=appmsg)

第一次尝试并没有成功，但经过几次迭代（包括提供屏幕截图），我们创建了一个基本案例。

您还可以利用 OpenSCAD 库（有很多公共库）。在这里，我使用库来为法兰制作螺纹。

![法兰](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPib77XO1sibf2aibmSg0GvEhorXFicyrqTkhHVTh6XDBfYlesXC8MoluXGw/640?wx_fmt=gif&from=appmsg)

非常巧妙的是，LLM 可以运用其机械工程方面的常识。例如，上图中，Cursor 在管道上为 M6 螺栓创建了孔，并且正确地将直径设置得略大于 6 毫米，以便螺栓可以穿过。

    bolt_hole_d = 6.5; // Diameter for M6 bolts

当然，这种方法的一大优点是文件可编辑，并且 Cursor 默认会参数化设计的所有关键元素。在上面的例子中，我要求它添加安装螺栓的孔，它确实做到了，然后我手动将孔的数量从 4 修改为 3。

    // Flange parameterflange_OD = 50; // Outer diameter of the flange in mm flange_thickness = 10; // Thickness of the flange in mmpipe_size = 1/2; // NPT Pipe Size// Bolt hole parametersnum_bolts = 3;bolt_hold_d = 6.5; // Diameter for M6 boltsbold_hole_circle = 35; // Diameter for the bolt circle

为 LLM -> OpenSCAD -> STL 构建评估
-----------------------------

这些初步结果给我留下了深刻的印象，但我想了解更多。例如，模型的推理能力是否有助于它思考创建零件的步骤？因此，我决定开发一个评估工具，以测试各种 LLM 通过 OpenSCAD 生成实体模型的性能。

创建 CAD 设计评估的挑战之一是，大多数任务都有多个正确答案。例如，“制作一个 10 毫米长的 M3 螺钉”这样的任务可能会有多个正确答案，因为该任务中没有定义螺钉头的长度、直径和样式。为了解决这个问题，我决定在评估中编写任务，使几何形状只有一个正确的解释。

例如，这是评估中的一项任务：

> 这是一块厚度为 3 毫米、带有两个孔的矩形板。
> 
> 1.  该板的尺寸为 18 毫米 x 32 毫米。
>     
> 2.  俯视金属板，它上面有两个钻孔。在金属板的左下方，有一个孔，其中心点距离短边（18毫米）3毫米，距离长边（32毫米）3毫米。这个孔的直径为2毫米。
>     
> 3.  板的左上角大致位置有一个直径为3mm的孔，其中心点距离短边（18mm边）8mm，距离长边（32mm边）6mm。
>     

这种方法的好处是，我们可以将每个任务评定为“通过”或“失败”，并且能够自动化完成。我总共编写了 25 个 CAD 任务，难度从单个操作（“一根 50 毫米长、外径 10 毫米、壁厚 2 毫米的管道”）到 5 个连续操作不等。对于每个任务，我都使用 Autodesk Fusion 360 设计了一个参考 CAD 模型，然后导出了 STL 网格文件。

然后，我开始编写自动化评估管道（当然，我实际上并没有编写太多代码）。

eval 管道的工作原理如下：

1.  对于每个任务和模型，eval 通过 API 将文本提示（以及系统提示）发送到 LLM。
2.  LLM 发回 openSCAD 代码。
3.  openSCAD 代码被渲染成 STL
4.  自动根据参考 STL 检查生成的 STL
5.  如果任务通过了一系列几何检查，则该任务“通过”。
6.  然后将结果输出到仪表板中。  
      
    ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPYPGd73ge6yaj7mVJByc5xqf9mVuZa0ibUekLRETccFlS0POZMZrpHIA/640?wx_fmt=png&from=appmsg)

\[注：评估会针对每个任务 x 模型组合运行多个重复项。并且评估是并行执行的，因为运行完整评估时可能会有 1000 多个任务。\]

几何检查的工作原理如下：

*   使用迭代最近点 (ICP) 算法对生成的 STL 和参考 STL 进行对齐。
*   然后通过以下方式比较对齐的网格：

*   其数量（通过 = <2% 差异）
*   它们的边界框（通过 = <1 毫米）
*   零件间平均倒角距离（通道数 = <1 毫米）
*   豪斯多夫距离（95% 百分位数）（通过 = <1 毫米）

*   为了“通过”评估，必须通过所有几何检查。

评估流程有几个地方可以改进。特别是，误报很常见（估计约为 5%）。我还注意到，自动几何检查偶尔会捕捉到一些不正确的小特征（例如小半径圆角）。尽管如此，评估流程仍然足够好，可以看到有趣的结果，并比较不同 LLM 的性能。

如果您想了解有关评估的更多信息、使用它或查看任务，请查看GitHub repo。

最后，有很多方法可以改进评估。以下是我下一步想做的几件事：

*   任务更多，覆盖范围更广
*   优化系统提示，特别是通过添加 OpenSCAD 文档和代码片段
*   创建使用草图和绘图作为输入的评估变体
*   添加另一个变体，测试 LLM 向现有 OpenSCAD 脚本和 STL 添加操作的能力
*   评估 LLM 修复现有 STL / OpenSCAD 代码中错误的能力

前沿模型的快速改进
---------

以下是 2025 年 4 月 22 日执行的评估运行的结果。在此次评估运行中，我们针对 25 个任务测试了 15 个不同的模型，并进行了 2 次重复。所有运行结果和配置详情可在此处查看。

结果表明，LLM 只是最近才开始擅长 OpenSCAD 实体建模。

![CadEval 的结果](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWP6PRVGjdaPfBWLY3DNzhd3FK3vNtVc9q7ND9IGM4ibVgHlw47ibz0oYsg/640?wx_fmt=png&from=appmsg)

CadEval 的结果。在本次运行中，每个模型尝试完成 25 个任务（每个任务重复 2 次）。“成功”表示模型通过了一系列与参考几何体进行比较的几何检查。

排名前三的模型都是我在项目期间发布的，排名前七的模型都是推理模型。与之前的非推理模型相比，这些模型的性能大幅提升。Sonnet 3.5 是最好的非推理模型，而 Sonnet 3.7 在评估中的表现仅略胜一筹（Sonnet 3.7 使用了思考模型，预算为 2500 个 token）。

深入研究结果可以发现一些有趣的见解。首先，LLM 非常擅长生成可以正确编译并渲染为 STL 的 OpenSCAD 代码。换句话说，只有一小部分失败是由于 OpenSCAD 语法错误之类的原因造成的。Anthropic 的 Sonnet 模型在这方面表现最佳。

![渲染成功率](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPc98klaDoibfXIuIha1Z4hgZhwZvx16Ctqjpn6d5YQOkqMRFE0ibOkvcQ/640?wx_fmt=png&from=appmsg)

对于与上述相同的评估运行，每个模型中渲染 STL（并检查几何形状）的任务百分比。

此外，我们还可以查看 STL 渲染任务的成功率。o3-mini 相当强劲，成功率几乎与全尺寸 o3 型号相同，而 Sonnet 3.7 似乎比领先的 Gemini 2.5 Pro 以及 o1、o3、o4-mini 和 o3-mini 型号略逊一筹。

![STL 渲染的成功率](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPwLfhlYMLiapPibauoyjk1SpLMTcvCL2ib9oViadMJwnicpmRDCaNpVYYTow/640?wx_fmt=png&from=appmsg)

在生成 STL 的任务中，成功通过所有几何检查的任务的百分比。

最后，正如预期的那样，Gemini 2.5 和 o4-mini 比完整的 o3 和 o1 型号便宜得多，运行速度也稍快一些。

![各种模型每个任务的平均成本](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPlsc2e4TrbtnVVicGDxU2kdib5icVKaabrtOpfju20MAwgZjTpGY5YtJibQ/640?wx_fmt=png&from=appmsg)

每个模型的每个任务的估计成本。

![各种模型每个任务的平均时间](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPJvem2y0c4VpkGKBmAFicSGzTpgEGKib1Quqyq1iaicrNDzlu2FDbag4jDQ/640?wx_fmt=png&from=appmsg)

每个任务生成 OpenSCAD 并渲染 STL 的平均总时间。调用 API 并接收 OpenSCAD 的时间远远大于渲染 STL 的时间（渲染 STL 的时间不到 1 秒）。

正如所料，有些任务很容易，有些任务很难完成。

![25 项任务的通过率](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPxZTHz7gia7x6DG6gPyfdd2c7QGjclqyAtvqwZ5U9blLoRyDYzg1ticjg/640?wx_fmt=png&from=appmsg)

各项任务的总体成功率。

一般来说，操作越多的任务就越有挑战性。

![按零件复杂程度划分的合格率](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPvL2vJ3d9o4MI6uicTW6mEqEl7SCcK7ff0Zd3Y3VojSkOmItd4ybm9OA/640?wx_fmt=png&from=appmsg)

每个任务都需要在 Fusion360 中手动完成 1 到 5 个操作。在评估中，有 5 个任务需要单个操作，5 个任务需要两个操作，依此类推。

任务 2、任务 3 和任务 6 是最简单的任务，在各个模型中正确率超过 80%。以下是这些任务的示意图和成功案例。

  

![简单任务 2 示例](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPpU3YT0Zo6HuoIynJILRJBLIvw7icMMicic4JUYo5DXwpJKk4se2GLFqgg/640?wx_fmt=png&from=appmsg)

![简单任务 3 示例](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPKLgicvLqaic9xUU38coktusT7fVl4twA0kXqXiamxBqmzLp3RDk9C71PQ/640?wx_fmt=png&from=appmsg)

![简单任务 6 示例（替代 easy_task4）](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPSLiaibhpZ5XxUCkdB1QJaBFCMO9M8icibW07MFJxKicHuMdibwianBsgxDeSw/640?wx_fmt=png&from=appmsg)

  

❮❯

只有 2 个任务的成功率为 0%，即任务 11 和任务 15。以下是这两项任务和代表性失败的提示。

  

![困难任务 11 示例](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPLDgneJcEvzKkk2Tjw067v0QoRdxn6VvnLSXFIiaJ2GibFvq4Jicx6bOeA/640?wx_fmt=png&from=appmsg)

![困难任务 15 示例](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPIian2OMsXlvEmNyrrHicvozmIwGRicoic0HI9AUHicwkXMzmfWnbZiaR2B5w/640?wx_fmt=png&from=appmsg)

  

❮❯

这些失败既有趣又截然不同。任务 11 是空间推理能力较差的一个很好的例子。在图像中突出显示的特定失败中，模型将吊环螺栓的柄部垂直于圆环挤压（而不是在同一平面内）。任务 15 是一种不同的失败模式。在附图中很难看清，但如果仔细放大，可以清楚地看到生成的形状略大于参考形状（这是有道理的，因为生成的 STL 未通过体积检查）。从此示例的 OpenSCAD 代码来看，失败似乎是由于使用了 OpenSCAD 的hull 操作，它与 loft 操作并不完全相同。OpenSCAD 没有内置的 loft 操作。

任务 20-24 均需要 5 个连续操作，这些任务的平均成功率在 3.3% 到 30% 之间。以下是这 5 个任务的提示，它们分别代表了成功和失败的情况。

这些故障可能很难发现。故障图像中的绿色区域在生成的 STL 文件中应该包含几何图形，但却没有（参考点云以绿色绘制）。同样，红色区域在生成的 STL 文件中也应该包含几何图形，但却没有。

  

![5 部分任务 20 示例](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPibzkwaDKptSTYADJEejicogKzJJD2aOJQciajfWSQcvLILicdTU1pK5E2Q/640?wx_fmt=png&from=appmsg)

![5 部分任务 21 示例](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPLSFknR5cuMMS4QzG3Iia06f52rx73X0ib2LJp65I8tmzt9jibzRTKYWjw/640?wx_fmt=png&from=appmsg)

![5 部分任务 22 示例](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPLaOllLUHfIaoibR0NuReXZ7bhkuuzmPprNoraZvM0bTeBK13BlHuxCw/640?wx_fmt=png&from=appmsg)

![5 部分任务 23 示例](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWP3tJzWmXsp0RPEopEOG98m3JKtDDewuJTqQx2Y8mBvke4ZkOoLSg3ow/640?wx_fmt=png&from=appmsg)

![5 部分任务 24 示例](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL9DZl2UWtrDTJicRhBkPdWPgKe0UTMx789r2CMcZicYMwH2l0kXnxGmdXdMiaklkd16sqCiabaWibPatw/640?wx_fmt=png&from=appmsg)

  

❮❯

初创企业
----

在过去的几个月里，两家不同的初创公司推出了文本转 CAD 产品，分别是 AdamCad 和 Zoo.dev。Zoo.dev 提供了使用其文本转 CAD 模型的 API。Zoo 的 API 和文本转 CAD 产品演示非常酷炫，看起来与我上面提到的 Cursor -> OpenSCAD 演示非常相似。

  

我将 Zoo 添加到评估流程中，以便与 LLM -> OpenSCAD -> STL 进行比较。Zoo.dev API 不会生成 OpenSCAD，而是直接返回 STL。Zoo 声称他们使用了专有数据集和机器学习模型。令我惊讶的是，与通过创建 OpenSCAD 生成 STL 的 LLM 相比，Zoo 的 API 表现并不特别好。尽管如此，我仍然对 Zoo.dev 的发展充满期待，并渴望看到未来 Zoo.dev 推出的模型与 LLM 创建 OpenSCAD 的模型相比如何。

下一步是什么？
-------

我认为这些初步结果很有希望。Cursor（或其他编码代理）+ OpenSCAD 提供了一种自动化生成实体模型的解决方案。

然而，我认为这种方法不会在 CAD 设计生态系统中迅速普及。目前的设置非常笨重，我认为需要对产品进行实质性的改进才能使其更好地发挥作用。与 Cursor、Windsurf 和其他工具为代码生成开发了特定的用户体验 (UX) 和 LLM 工作流程类似，我认为开发适用于 CAD 生成的工作流程和用户体验 (UX) 也需要大量的工作。以下是我认为值得在这方面尝试的一些想法：

*   将控制台日志和视口图像从 OpenSCAD 引入 Cursor 以进行迭代改进和调试的工具。
*   用于突出显示（和测量）零件的某些面、线或方面的 UI，这些内容将被输入到 LLM 以获取更多上下文。
*   绘图或草图输入，以便用户可以快速直观地传达他们的想法。
*   带有滑块的 UI 可以调整参数，而无需编辑代码。

此外，我预计模型的进一步发展将继续解锁这一应用。特别是，改进空间推理是一个活跃的研究领域。我认为，改进的空间推理可以极大地提升模型逐步设计零件的能力。

那么，文本转 CAD 什么时候才能成为机械工程师常用的工具呢？随着初创企业积极打造产品，以及前沿模型的快速改进，我估计大概需要 6-24 个月。

这要去哪儿？
------

从中长期来看（2-10年），我预计大多数零件都会采用某种形式的GenCAD来创建。请允许我进行一些推测。

*   最初，GenCAD 将用于创建可与现有组件配合的零件。例如，您可能会说：“我需要一个适合这里的支架。” GenCAD 工具将创建一个与现有组件完美连接的支架。想要使用 FEA 分析三种变体吗？那就提出要求吧。我预计主流 CAD 软件（Autodesk、Solidworks、Onshape）会将这些功能直接添加到其产品套件中。
*   从长远来看，我认为 GenCAD 将覆盖 CAD 套件的方方面面：草图、配合、装配体、爆炸视图、CAM 刀具路径、渲染可视化和 CAE。想象一下，在设计评审中，你突出显示一个子组件，并说“用 M6 沉头螺钉替换这些铆钉，并重新生成 BOM”。模型、图纸和采购电子表格都会在几秒钟内更新。

我们正在见证CAD逐渐告别手动输入时代。我个人对此感到非常兴奋。

https://willpatrick.xyz/blog/