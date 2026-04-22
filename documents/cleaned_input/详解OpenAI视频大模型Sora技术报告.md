---
eid: 487e6ed32a8929cb869be7f01eb7e34dcf6a935e
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
详解OpenAI视频大模型Sora技术报告


OpenAI发布了首个视频生成模型Sora。不同于此前许多AI大模型文生图或视频时，会出现人物形象前后不一致等问题，此次OpenAI展示的Sora生成的视频中的主角、背景人物，都展现了极强的一致性，可以支持60秒一镜到底，并包含高细致背景、多角度镜头，以及富有情感的多个角色

Sora 详细的技术报告发布了，相关从业者可能都需要看看。


里面有 Open AI的训练思路以及 Sora 详细的技术特性，我从里面找了一些要点，详细的可以去看完整内容。

简单来说 Sora 的训练量足够大也产生了类似涌现的能力。

技术特点


========

**三维空间的连贯性**：Sora可以生成带有动态相机运动的视频。随着相机移动和旋转，人物和场景元素在三维空间中保持连贯的运动。

**模拟数字世界**：Sora还能模拟人工过程，如视频游戏。Sora能够同时控制Minecraft中的玩家，并高保真地渲染游戏世界及其动态。通过提及“Minecraft”的提示，可以零样本地激发Sora的这些能力

**长期连续性和物体持久性**：对视频生成系统来说，Sora通常能够有效地模拟短期和长期的依赖关系。同样，它能在一个样本中生成同一角色的多个镜头，确保其在整个视频中的外观一致。

**与世界互动**：Sora有时能够模拟对世界状态产生简单影响的行为。例如，画家可以在画布上留下随时间持续的新笔触，或者一个人吃汉堡时留下咬痕。

训练过程


========

Sora 的训练受到了大语言模型（Large Language Model）的启发。这些模型通过在互联网规模的数据上进行训练，从而获得了广泛的能力。

Sora实际上是一种扩散型变换器模型（diffusion transformer）。

首先将视频压缩到一个低维潜在空间19中，然后将这种表现形式分解成时空区块，从而将视频转换为区块。

训练了一个用于降低视觉数据维度的网络。这个网络以原始视频为输入，输出在时间和空间上都被压缩的潜在表示。Sora在这个压缩的潜在空间上进行训练，并在此空间中生成视频。还开发了一个对应的解码器模型，它能将生成的潜在表示映射回到像素空间。

对于给定的压缩输入视频，提取一系列时空区块，它们在变换器模型中充当标记（token）。这种方案同样适用于图像，因为图像本质上是单帧的视频。基于区块的表示方法使Sora能够针对不同分辨率、持续时间和纵横比的视频和图像进行训练。在推理过程中，可以通过在适当大小的网格中排列随机初始化的区块来控制生成视频的大小。

随着 Sora 训练计算量的增加，样本质量有了显著提升。

Sora训练时没有对素材进行裁切，使得Sora能够直接为不同设备以其原生纵横比创造内容。

针对视频的原生纵横比进行训练，还可以提高构图和取景的质量。

训练文本到视频的生成系统需要大量配有相应文本提示的视频。应用了在DALL·E 3中引入的重新字幕技术到视频上。

与DALL·E 3相似，也利用了GPT技术，将用户的简短提示转换成更详细的提示，然后发送给视频模型。Video generation models as world simulators

论文关键点


=========

OpenAI 的研究论文《Video generation models as world simulators》探讨了在视频数据上进行大规模训练生成模型的方法。这项研究特别关注于文本条件扩散模型，这些模型同时在视频和图像上进行训练，处理不同时长、分辨率和宽高比的数据。研究中提到的最大模型 Sora 能够生成长达一分钟的高保真视频。以下是论文的一些关键点：

1.  统一的视觉数据表示：研究者们将所有类型的视觉数据转换为统一的表示，以便进行大规模的生成模型训练。Sora 使用视觉补丁（patches）作为其表示方式，类似于大型语言模型（LLM）中的文本标记。

2.  视频压缩网络：研究者们训练了一个网络，将原始视频压缩到一个低维潜在空间，并将其表示分解为时空补丁。Sora 在这个压缩的潜在空间中进行训练，并生成视频。

3.  扩散模型：Sora 是一个扩散模型，它通过预测原始“干净”的补丁来从输入的噪声补丁中生成视频。扩散模型在语言建模、计算机视觉和图像生成等领域已经显示出了显著的扩展性。

4.  视频生成的可扩展性：Sora 能够生成不同分辨率、时长和宽高比的视频，包括全高清视频。这种灵活性使得 Sora 能够直接为不同设备生成内容，或者在生成全分辨率视频之前快速原型化内容。

5.  语言理解：为了训练文本到视频生成系统，需要大量的视频和相应的文本标题。研究者们应用了在 DALL·E 3 中引入的重新描述技术，首先训练一个高度描述性的标题生成器，然后为训练集中的所有视频生成文本标题。

6.  图像和视频编辑：Sora 不仅能够基于文本提示生成视频，还可以基于现有图像或视频进行提示。这使得 Sora 能够执行广泛的图像和视频编辑任务，如创建完美循环的视频、动画静态图像、向前或向后扩展视频等。

7.  模拟能力：当视频模型在大规模训练时，它们展现出了一些有趣的新兴能力，使得 Sora 能够模拟物理世界中的某些方面，如动态相机运动、长期一致性和对象持久性等。

8.  讨论：尽管 Sora 展示了作为模拟器的潜力，但它仍然存在许多局限性，例如在模拟基本物理交互（如玻璃破碎）时的准确性不足。研究者们认为，继续扩展视频模型是开发物理和数字世界模拟器的有前途的道路。


这篇论文提供了对 Sora 模型的深入分析，展示了其在视频生成领域的潜力和挑战。通过这种方式，OpenAI 正在探索如何利用 AI 来更好地理解和模拟我们周围的世界。

论文报告：https://openai.com/research/video-generation-models-as-world-simulators。

**相关阅读：**

*   [算力竞赛，开启AI芯片、光模块和光芯片需求](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515342&idx=1&sn=3574e8d9413cddd10b734c7dceaae241&chksm=faa244c4cdd5cdd2e5087ff7414554c3e13f5081bacf095ec9708950eddab0f4eb4b93058526&scene=21#wechat_redirect)

*   [AI算力租赁行业深度研究（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515103&idx=2&sn=80b0ec94ee0ef23b2b88c2b001c97fbb&chksm=faa243d5cdd5cac3667c4cc5cfa0d66dd44ce8c3915360691620f4cf3ef447bfaa9ba87ef4e2&scene=21#wechat_redirect)

*   [大模型算力：AI服务器行业（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514433&idx=1&sn=59c8e986d1d365ca8a35523fd5d861f9&chksm=faa2414bcdd5c85d5617d0a95ccf043ff41e5693fc87374092adff807f4299049f12fcb51706&scene=21#wechat_redirect)

*   [计算设备算力报告（2023年）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514099&idx=1&sn=183e51944ecae12bd5d817faf62b963b&chksm=faa24ff9cdd5c6ef533f416a9ccc59fada36b3cbdf98d23f234d5c3a87eae0f1ef7812b9a204&scene=21#wechat_redirect)

*   [UCIe封装与异构算力集成](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514055&idx=1&sn=62e6db55259bad9d1589e87cee3de47e&chksm=faa24fcdcdd5c6db1a2df496fa1f70a6a45de51ebb6ba909974d07c21c0e372a848e212aca2e&scene=21#wechat_redirect)

*   [算力技术未来发展路径概述（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513900&idx=1&sn=587cad1b0cdc562720ff27aee302c7f8&chksm=faa24f26cdd5c630a1a01cf9e39efcf3e77e3cc9e35ffb8b6bc44a9032561d0099dc5135fd5c&scene=21#wechat_redirect)

*   [AI算力研究框架：时势造英雄，谋定而后动（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513616&idx=1&sn=d461a47d0c89267e60019facaad7f6b6&chksm=faa24e1acdd5c70c427aa93bf587707b84d08c05357157a93d11f18d9d43bfb82356afeb787e&scene=21#wechat_redirect)

*   [算力网络：在网计算（NACA）技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513467&idx=1&sn=592240970ec981bf59bfe3be985bace3&chksm=faa24d71cdd5c467a16e580aac0af20da98eaca6a3459f8b4c2b02d67bcd4bfdf892d9245793&scene=21#wechat_redirect)

*   [一文理解“高广深”先进算力网络](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512441&idx=1&sn=0ddebd208b46cf1250768e4f52541efc&chksm=faa24973cdd5c065aff5051e89d6768284a86c5d729be65ae6ac15e1422a4aa23de5e3b6a280&scene=21#wechat_redirect)

*   [联邦学习算力加速方案（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512385&idx=1&sn=8263f19cb0f4e328a115ba63a8bae0cc&chksm=faa2494bcdd5c05db42597e719bf06735ae22313ef27b07585ecaeaf2e46440621c9a5674d68&scene=21#wechat_redirect)

*   [中国AI服务器算力市场规模及空间测算（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512125&idx=1&sn=1482ec536081d2eda99ca7eae16407a7&chksm=faa24837cdd5c121059e6a4391d95a2f75f29ce9c37887f26a0b3f68d88d1b62412a09bede79&scene=21#wechat_redirect)

*   [多样性算力：新一代超异构计算架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247511731&idx=1&sn=40fee5f1c9db10a9011ada8e66601ac0&chksm=faa256b9cdd5dfaf6dc39114bcd77722b55f5edd9f42ae01514e9cb5f6b633d6b59c6dc5a182&scene=21#wechat_redirect)

*   [大模型AI算力剧增，谁来扛国产GPU大旗？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247511141&idx=1&sn=e5351c4da119b22bfae4f71684fe6006&chksm=faa2546fcdd5dd7964b2c7b29651561e98eed90c457690087c61cfdfebade5c5ff3d1bafb526&scene=21#wechat_redirect)

*   [超级芯片GH200发布，AI算力是H100两倍](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510974&idx=1&sn=f222d48341ff892c7f5bafc87891e81c&chksm=faa253b4cdd5daa23d8f4dc915e5e7624f89cb9b260bf5d8fb7e837b8c1bd054de2a4a638df6&scene=21#wechat_redirect)

*   [中国绿色算力发展研究报告（2023年）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510688&idx=1&sn=f056b5e9c75d27aa7964dad2d69eef21&chksm=faa252aacdd5dbbca8728af434633c6660f16e19f59e776d48df5f4e98273bab0f4e8181a3b1&scene=21#wechat_redirect)

*   [详解：算力网络基础知识（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510656&idx=1&sn=05402646b35951c7dff469bdde8037f4&chksm=faa2528acdd5db9c5c74624fd10fd677ffa5f361958cf7bfac71cc45597e1de9ecb51913e1ac&scene=21#wechat_redirect)

*   [AIGC算力全景与趋势报告（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510478&idx=1&sn=ae7557980eef690d4fb361f5ca6e3621&chksm=faa251c4cdd5d8d2aab04329842968689164a07ff4cad851b5413db50b09bef50489043a4c99&scene=21#wechat_redirect)

*   [AI科普报告（2023）：算法、算力、数据和应用](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509528&idx=1&sn=ae3b97916008886e923dcf2d18dbd114&chksm=faa25e12cdd5d704839b2e6c6f23d5bcc35e062b603da04568e6525fe4457b2f52031d3fd359&scene=21#wechat_redirect)

*   [国内外AI芯片、算力综合对比](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509458&idx=1&sn=48a7c63eda411253f0f0682a8d6a0b6f&chksm=faa25dd8cdd5d4ceaa1a068e2cc74549f6fbb9c44ab99e40c58d5292ff63545719af497e3914&scene=21#wechat_redirect)

*   [华为算力编年史（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509448&idx=1&sn=fda4e35dea46150f4a8257718e390c1a&chksm=faa25dc2cdd5d4d430a557b5f46fe2b95dd175354ab640998959d8dea37922403f59fdbdf828&scene=21#wechat_redirect)

*   [AI算力研究框架（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509385&idx=1&sn=22ed54b57074757a11538bbe112dc29e&chksm=faa25d83cdd5d495464596116ab37230a5aa1c8d387577037b4254d38e3cce31eb305d2bbc8b&scene=21#wechat_redirect)

*   [大模型训练，英伟达Turing、Ampere和Hopper算力分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508159&idx=1&sn=22d1f54197c3f7239a75a514d5f2d6a7&chksm=faa258b5cdd5d1a342ec69a1f7a651241b7bd0ccd7e177bc2e30ef988ec38d2cdc479edb93be&scene=21#wechat_redirect)

*   [AI大语言模型原理、演进及算力测算](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508158&idx=1&sn=560b50436efd9a197b0ff7ce78c64b8f&chksm=faa258b4cdd5d1a2b48bdd5044446f5b599ad1ac0fed6240d3d213b4ca0555db676210a4515d&scene=21#wechat_redirect)

*   [大算力模型，HBM、Chiplet和CPO等技术打破技术瓶颈](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507557&idx=1&sn=b4b69bea6ab5b1379484e0416b682f21&chksm=faa2266fcdd5af79d60e95fc699ad1728fd975d2c39f1318bc78e6a823e972fc76d9522d8c62&scene=21#wechat_redirect)

*   [走进芯时代：AI算力GPU行业深度报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507158&idx=1&sn=9f4a370567cb973c021ccc56d61e1406&chksm=faa224dccdd5adca29edbe3ee98e3544db7a827685f9ffc0c5000a6e0e4bcc7291a27e547d0e&scene=21#wechat_redirect)


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
