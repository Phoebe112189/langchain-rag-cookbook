---
eid: 76e166d54587
is_stale: false
matched_chains:
- core:NVIDIA
- core:H100
- core:A100
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:10'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDqCgLrOxjeg71NsKjfgKRh7hf5cwPBBCeUq37iaPJibT8ibkFlNPt0iaNnjm0BiaMG0NjPWVicmFdCicLA/0?wx_fmt=jpeg)

云端实时扩散模型
========

原创 a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDqCgLrOxjeg71NsKjfgKRbjtKnMES7ZicLN045sicTQymy7dCzDmClNKgkSm4uuTWpr2Q4vn5TYyA/640?wx_fmt=png&from=appmsg)

变形镜（2023），作者：Daito Manabe 和 Kyle McDonald

2023 年 12 月，我与Daito Manabe和Rhizomatiks一起实现了一个实时扩散工具包。该工具包基于以 1024x1024 运行的SDXL Turbo，由stable-fast加速。Stability AI 通过授权我们使用 SDXL Turbo 进行交互式安装和相关应用来支持这项工作。我们使用这个图像到图像系统为大阪的Transformirror提供支持，并为东京 NTT ICC 的 Ryuichi Sakamoto 回顾展提供Generative MV 。我们还设法满足了Perfume & Daichi Miura的新年现场演出对广播视频的严苛要求。

虽然视频到视频的管道在去年有了显著的改进，但实时、低延迟处理的可能性并没有显著改变。Stream Diffusion使 512x512 扩散更加容易实现，但由于模型许可限制和硬件要求的混合，没有多少人有机会实时体验这种效果。

《Transformirror》今年被选入比利时KIKK 艺术节。与许多艺术节一样，预算有限。为了降低成本并让巡演更加轻松，我研究了在云端托管作品的解决方案。这样我们就可以在现场使用配备网络摄像头、扬声器和快速互联网连接的瘦客户端（Mac mini），同时在云端租用昂贵且笨重的多 GPU 机器。

大阪的 Transformirror 最初版本使用了两台联网的台式机，每台机器上都有一台 RTX 4090。我猜所有这些设备的总价值接近 10,000 美元。运送这些设备可能要花费数千美元，而且我们一次只能在一个地方展示作品。另一方面，云端的 RTX 4090 可以低至每小时0.30 美元。对于为期四天的节日来说，这可能只需 100 美元。

我查看了十几家云 GPU 提供商。我最初的要求只是低延迟。安装地点靠近布鲁塞尔，我希望延迟低于 30 毫秒——在现有的 100 毫秒延迟基础上增加一到两帧延迟。处于这一阈值边缘的是冰岛（ping 时间 38 毫秒）、罗马尼亚（36 毫秒）、芬兰（34 毫秒）的数据中心。任何更近的数据中心也可以（法国、德国、荷兰，甚至英国）。

随着深入研究，我意识到价格实惠是另一个主要因素。我始终可以使用 Google Cloud 或 Amazon AWS，但它们的 GPU 比某些竞争对手的价格高出近 5 倍。

我了解到，云 GPU 基本上分为两层：企业级 GPU（如 H100 和 A100），它们具有非常高的内存和带宽以及有助于训练的高级功能；消费级 GPU（如 4090）。企业级 GPU 的成本大约是消费级 GPU 的 3-4 倍。而且由于我们只进行推理（而不是训练），因此消费级 GPU 具有相似的性能。据我所知，NVIDIA自 2018 年以来已明确禁止在数据中心使用消费级 GPU，但Vast.ai、PureGPU和TensorDock等公司仍在使用它们。

我发现的下一件事是，每项服务在配置和网络配置方面都有自己的怪癖。有些服务迎合了那些想要使用带有 GPU 的 Jupyter Notebook 的研究人员，性能不是主要考虑因素。其他服务则专为大规模训练运行而设计，并具有严格的网络策略。其他服务旨在“无服务器”运行，使用临时端点启动 Docker 映像，然后关闭。我正在寻找更接近裸机、更持久且具有开放网络的东西，这样我就可以实时发送和接收视频。

在深入研究云选项之前，我决定为本地 GPU 重写该项目。我使用了 WebRTC，这与浏览器内视频聊天的技术相同。WebRTC 使用 UDP，因此延迟低。它还会自动调整视频质量以匹配可用带宽，并缓冲和消除传入视频的抖动。我很快就得到了第一个版本，并准备测试它。

就在那时，我了解到某些服务会阻止 UDP，因为它与 torrenting 有关。我通过编写一个最小的webrtc-bot解决了这个问题，它只是使用服务器端代码反转视频流的颜色，并在不同的云服务器上运行它。这个最小的代码意味着我在了解网络是否支持 WebRTC 之前不需要检查 NVIDIA 驱动程序配置。

最后，不支持 WebRTC 的两项服务是Hyperstack和RunPod。它们也是最便宜的选择，所以我决定不放弃它们，而是重写该工具以通过 WebSockets 传输 JPEG。我可能应该先尝试一下，因为它已经由GenDJ 项目测试过，该项目之前曾在 RunPod 上成功运行我的图像到图像代码。

WebSockets 可以工作，并且延迟比 WebRTC 更低，但抖动更多，并且没有带宽自适应的好处。

最后一个问题是将它托管在哪里。经过一系列更彻底的测试后，我选择了RunPod和Latitude。主要是因为它们都很实惠，而且离布鲁塞尔很近：RunPod 在罗马尼亚有 4090，每小时 0.70 美元，在荷兰有 L40，每小时 1 美元，而 Latitude 在法兰克福有 8xA100 服务器，每小时 11.50 美元。Hyperstack 在挪威有一个数据中心，但没有可用性。

Latitude 运行起来非常流畅。你知道当你看到 apt update 在 ssh 上滚动时，它就像黄油一样移动吗？维护良好且规格超高的服务器总是有味道。如果你知道你就知道。还有可衡量的差异：Latitude 加载 SDXL Turbo 的模型权重非常快，只需几秒钟。在 RunPod 上，启动速度要慢得多。在 RunPod 上将权重加载到 GPU 上可能需要一分钟，第一次运行会非常慢，直到 GPU 预热。一旦一切都加载完毕，这两项服务的性能就差不多了。

RunPod 有一个非常好的功能，它允许您在不丢失所有存储的情况下停止服务器。RunPod 会挂载一个持久的 /workspace 目录，维护费用约为每天 0.13 美元。在 Latitude 上，没有类似的选项：一旦您停止服务器，磁盘将被清除，您必须在下次重新开始。他们刚刚添加了一个“网络卷”功能来解决这个问题，但它处于测试阶段，对我来说还不起作用。

我还遇到了另一个问题。我希望Lambda Cloud能为我们服务。自从他们成为唯一销售深度学习桌面的公司之一以来，我一直关注着他们的发展历程，我一直很欣赏他们的工作。不幸的是，在 1xA100 机器上运行一些测试时，我无法获得一致的性能。推理耗时从 120 到 220 毫秒不等。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDqCgLrOxjeg71NsKjfgKRB0wQHialNe8ZLLv1644XduGdfyZ2M53n6X9MOnWjMiaaZNXnnmM6yZmg/640?wx_fmt=png&from=appmsg)

Lambda Labs 的 SDXL Turbo 计时。

作为参考，RunPod 4090 始终在 70-74 毫秒之间。对于实时应用程序，这种巨大的变化会破坏交互性，因为实际延迟相当于最坏情况延迟——换句话说，您必须延迟所有帧才能获得正确去抖动的输出。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDqCgLrOxjeg71NsKjfgKRpgUoEVHSalDibib1a2387s2U1iajp4DCRiaG7BLBMnglK2toiaJvvKaWkuQ/640?wx_fmt=png&from=appmsg)

RunPod 的 SDXL Turbo 计时。

大多数服务与 RunPod 类似，但有时会出现微小故障。以下是在 Latitude 上进行的几次运行的示例，这些运行在几分钟的测试中出现了短暂但很大的延迟跳跃，以及微小但可测量的几毫秒的增加：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDqCgLrOxjeg71NsKjfgKRtnLB74l6HGEfINRhU5dKzNB3RcxjlF2Wq3HrqwYwIGltERmrfpny0A/640?wx_fmt=png&from=appmsg)

Latitude 的 SDXL Turbo 计时。

其他一些值得一提的服务：

*   我非常喜欢LeafCloud在阿姆斯特丹所做的事情。他们数据中心的废热被用来为住宅楼供暖。最后他们没有库存 GPU，而我需要这些 GPU 来实现 Transformirror 所要求的最低推理延迟。
    
*   我曾短暂地测试过新的Digital Ocean H100 产品，但当时它们仅在纽约有售，而且 8xH100 机器的价格高得离谱，每小时 24 美元。但它确实运行完美。
    
*   我尝试了Leader Telecom，它的界面非常奇特，有很多 UI 错误，甚至付款也很困难。然后我在配置服务器时遇到了麻烦——出于某种原因，它花了 15 分钟才启动，而且我整个过程中都要为此付费。他们的价格也高得多，2x4090 机器每小时 6 欧元。大约比 RunPod 贵 4 倍。在我联系他们后，他们退还了我的费用。
    
*   我研究了TensorDock，但他们没有提供满足 ping 要求且速度合适的 GPU。
    
*   我尝试了在 Docker 镜像上运行的Vast，但无法使用带有 WebRTC 的 Docker 镜像。我一直搞不清楚是因为我不太会使用 Docker，还是因为他们的网络。我没有再尝试我的 WebSocket 版本。
    
*   我研究了FluidStack，但无法确定他们的服务器实际位于何处。
    
*   我尝试过OVHCloud，但遇到了一些管辖问题，他们不允许我注册账户，因为我住在美国——但当我试图在美国注册账户时，他们说我已经有一个账户了？如果你住在美国，想尝试一下，也许可以先使用他们的美国网站来避免这个问题。
    
*   我研究了Linode，但无法浏览他们的注册流程。
    
*   Vultr看起来很有前途，但我在 ping 距离内找不到良好的可用性。
    
*   Salad声称是最实惠且可用性最高的，但我不知道他们的服务器位于何处。
    
*   Scaleway看起来很棒，但注册和验证过程很复杂，涉及护照验证。我无法快速验证以进行测试。他们在巴黎有 2xH100 机器，每小时 6 美元，如果可用性高的话，这将是一笔相当划算的交易。
    

我一直在提到“可用性”，这是我学到的一大教训：并非每项服务都始终提供您想要的 GPU。这些服务旨在满足 GPU 的短期应用，例如短期微调和无服务器 GPU 端点。他们试图动态定价服务器，以便始终有一些 GPU 可用，但不会太多。我最初的想法是，在展览期间每天早上 8 点启动服务器，晚上 6 点关闭，这样花费的费用只有每天 24 小时运行服务器的一半。在测试了这个想法几天后，我开始注意到，有时我会打开服务器，但 RunPod 上只有 2x4090 可用，而不是我需要的 3x4090。最后，我需要通过不关闭机器来保留整个持续时间的 GPU。