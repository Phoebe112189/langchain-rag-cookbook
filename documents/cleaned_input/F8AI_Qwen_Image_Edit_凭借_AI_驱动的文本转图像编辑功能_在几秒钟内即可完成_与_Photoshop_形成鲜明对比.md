---
eid: 0ab428fea41b
is_stale: false
matched_chains:
- alibaba
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIEwsYsff5sLha4lUjmicX3vFwOUdiaIxBE1tnfe5sTDF4ia08ib8neJhhSIt9RXiaJsibolicNd9l0v2xdw/0?wx_fmt=jpeg)

Qwen-Image Edit 凭借 AI 驱动的文本转图像编辑功能，在几秒钟内即可完成，与 Photoshop 形成鲜明对比
===============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

据Photutorial 称，Adobe Photoshop 是有史以来最知名的软件之一，全球超过 90% 的创意专业人士都在使用它。

因此，中国电子商务巨头阿里巴巴的 Qwen 人工智能研究团队昨天发布了一种**新的开源人工智能模型**——Qwen \-Image Edit ，该模型**现在仅通过文本输入就能完成大量类似 Photoshop 的编辑工作**，这是一个显著的成就。

Qwen-Image-Edit 基于本月早些时候发布的200 亿参数Qwen-Image 基础模型，扩展了系统在文本渲染方面的独特优势，涵盖了广泛的编辑任务，从细微的外观变化到更广泛的语义转换。

只需上传一张起始图像（我尝试了一张来自旧金山VentureBeat 上一届年度 Transform 会议的图像），然后输入您想要更改的内容的指令，Qwen-Image-Edit 就会返回一张应用了这些编辑的新图像。

输入图像示例：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIEwsYsff5sLha4lUjmicX3v2wFRicn51PIgTaFwx3YlAia9DO9e2oD03JRnltjoibVtOazm1G2FmbX2w/640?wx_fmt=png&from=appmsg)

照片来源：Michael O'Donnell 摄影

输出图像示例，提示：“让男人穿上燕尾服。”

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIEwsYsff5sLha4lUjmicX3vicHYTDFicxjqWNr4jywmLhk0qXrwl9XdXu2IZZzZumBBSGS3I07XxSibQ/640?wx_fmt=png&from=appmsg)

  

该模型目前已在多个平台上可用，包括**Qwen Chat**、**Hugging Face**、**ModelScope**、**GitHub**，以及通过**阿里云应用程序编程接口（API）**，后者允许任何第三方开发人员或企业将这个新模型集成到他们自己的应用程序和工作流程中。

以上示例均由我在Qwen Chat（Qwen 团队与 OpenAI 的 ChatGPT 竞争的产品）上创建。然而，任何有意向的用户都应该注意，每 12 小时的生成次数限制为约 8 次免费作业（输入/输出），之后则会重置。付费用户可以获得更多作业。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIEwsYsff5sLha4lUjmicX3vehZbY2uiaMgvECJO1VYeTj2VcsXWmsmvrgct2Dddx3ojVHQ8vMPtfDw/640?wx_fmt=png&from=appmsg)

  

Qwen-Image-Edit 支持英文和中文输入，并同时注重语义和视觉保真度，旨在降低专业级视觉内容创作的门槛。

鉴于该模型在 Apache 2.0 许可下以开源代码形式提供，企业可以安全地在自己的硬件或虚拟云/机器上免费获取、下载和设置该模型，从而可能比 Photoshop 等专有软件节省大量成本。

正如**Qwen Team 研究员 Junyang Lin 在 X 上所写，“它可以去除一根头发，非常精细的图像修改。”**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIEwsYsff5sLha4lUjmicX3vUEzaQpN1mk16FmFkemMAMTic1w4VwR3axOnPia2iagaicwp7dX9iaEMjNicg/640?wx_fmt=png&from=appmsg)

  

该团队的声明呼应了这种观点，Qwen-Image-Edit 并不是一个全新的系统，而是 Qwen-Image 的自然延伸，将其独特的文本渲染和双重编码方法直接应用于编辑任务。

双重编码允许编辑保留原始图像的样式和内容
--------------------

  

---

**Qwen-Image-Edit 建立在Qwen-Image**的基础之上，Qwen-Image 于今年早些时候推出，是一种专门用于图像生成和文本渲染的大型模型。

Qwen-Image 的技术报告强调了其能够准确处理段落级文本渲染、中英文字符和多行布局等复杂任务。

报告还强调了一种**双重编码机制**，将图像同时输入 Qwen2.5-VL 进行语义控制，并输入变分自编码器 (VAE) 进行细节重建。这种方法允许编辑既忠实于提示的意图，又忠实于原始图像的外观。

这些相同的架构选择构成了 Qwen-Image-Edit 的基础。通过利用双重编码，该模型可以在两个层面进行调整：改变场景含义或结构的**语义编辑**，以及在保持其他元素不变的情况下引入或删除元素的外观编辑**。**

**语义编辑**包括创建新的知识产权、将对象旋转 90 度或 180 度以呈现不同的视图，或将输入转换为其他风格，例如吉卜力工作室风格的艺术作品。这些编辑通常会修改大量像素，但会保留对象的底层特性。

以下是人工智能应用平台 Replicate 的工程师 Shridhar Athinarayanan 进行的语义编辑的一个例子，他使用 Replicate 托管的 Qwen 实现或“推理”将曼哈顿的照片重新设计成看起来像玩具乐高套装。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIEwsYsff5sLha4lUjmicX3v7Wp7HQygMpSpdUGnkg5NLPR06nm3EEKcmKKiadDysFpqLEKjCuXJKnw/640?wx_fmt=png&from=appmsg)

  

**外观编辑**侧重于精确的局部修改。在这些情况下，图像的大部分内容保持不变，但特定对象会发生变化。演示包括添加一块在水中产生倒影的招牌、去除肖像中散落的头发，以及更改文本图像中单个字母的颜色。

使用 Qwen-Image Edit 进行外观编辑的一个很好的例子来自 AnswerAI 联合创始人兼首席执行官 Thomas Hill，他在 X 上发布了一张照片，其中一张是他的妻子在拱门下穿着婚纱，另一张是同一个拱门上布满涂鸦：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIEwsYsff5sLha4lUjmicX3vPzHXibbYLRQRaJl7lL2dM0yr1lkeljlFNJ3gZRc3HCyH17SEjLibNSFQ/640?wx_fmt=png&from=appmsg)

  

结合 Qwen 在渲染中文和英文文本方面的既定优势，以编辑为中心的系统被定位为一种灵活的工具，适合那些需要的不仅仅是简单的生成图像的创作者。

对语义范围和外观保真度的双重控制意味着同一工具可以满足非常不同的需求，从创意 IP 开发到生产级照片修饰。

在图像中添加或删除文本
-----------

  

---

另一个突出的功能是**双语文本编辑**。Qwen-Image-Edit 允许用户添加、删除或修改中英文文本，同时保留字体、大小和样式。

这扩大了 Qwen-Image 在强大文本渲染方面的声誉，特别是在复杂的汉字等具有挑战性的场景中。

在实践中，这可以对海报、标志、T 恤或书法艺术品进行精确编辑，因为其中的小文本细节很重要，如下面的 Replicate 的另一个示例所示。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIEwsYsff5sLha4lUjmicX3vYqxvdp4byB8ZZJPZOEX4w3LxzLfuJuaRFia4FJoBPUh7ygJdmKLTqRQ/640?wx_fmt=png&from=appmsg)

  

其中一个演示涉及通过逐步的链式编辑过程来纠正生成的汉字书法中的错误。

用户可以突出显示不正确的区域，指示系统进行修复，然后进一步优化细节，直到渲染出正确的字符。这种迭代方法展示了该模型如何应用于精度至关重要的高风险编辑任务。

应用程序和用例
-------

  

---

Qwen 团队重点介绍了一系列潜在的应用：

*   **创意设计及IP拓展**，如生成基于吉祥物的表情包。
*   **广告和内容创作**，其中可以定制徽标、标牌和文字密集的视觉效果。
*   **虚拟化身和艺术**，通过风格转换支持独特的角色表现。
*   **摄影和个人使用**，包括背景调整、服装更换和物体移除。
*   **文化传承**，通过对古典书法作品的校勘体现出来。

Qwen-Image-Edit 将细粒度的编辑与更广泛的创意转换结合起来，满足了需要控制的专业人士的需求，同时又能方便地进行随意的实验。

基准测试和性能
-------

  

---

据 Qwen 团队称，公共基准评估表明 Qwen-Image-Edit在图像编辑方面具有**最先进的性能。**

这是更广泛的 Qwen-Image 技术评估的结果，其中基础模型在一般图像生成和文本渲染任务中都取得了领先的结果。

虽然发布中没有详细说明具体的编辑基准数据，但 Qwen-Image 本身在 AI Arena 等独立评估中排名很高，在这些评估中，人工评估者比较了来自不同提供商的模型的输出。

API 定价和可用性
----------

  

---

通过**阿里云模型工作室**，开发者可以访问 Qwen-Image-Edit API，价格为**每张图片 0.045 美元**，免费额度为100 张图片，激活后**有效期为 180 天。**

**该服务最初在新加坡地区**推出，速率限制为**每秒 5 个请求，****每个帐户**最多可同时执行 2 个任务。

要使用 API，开发人员必须获得 Model Studio API 密钥，并且可以通过 HTTP 或通过 Python 或 Java 中的 DashScope SDK 调用该模型。

图像可以 URL 或 Base64 格式提交，支持的分辨率范围为 512 至 4,096 像素，文件大小最大为 10 MB。输出图像托管在阿里云对象存储上，链接有效期为 24 小时，请用户及时下载并保存结果。

Qwen 的下一步计划是什么？
---------------

  

---

**Qwen 将图像编辑定位为降低视觉内容创作门槛**的一步。通过让精准、风格一致的编辑更容易实现，该模型**可以支持从设计工作室到个人项目的普通用户的各种应用。**

该系统还标志着人工智能发展的更广泛趋势：超越单一用途的生成，转向集成编辑、校正和改进的工具。

Qwen-Image-Edit 兼具语义灵活性和外观级精度，反映了这种转变，将大型模型的生成优势与专业编辑所需的可靠性融为一体。