---
eid: a94162ddfd24
is_stale: false
matched_chains:
- core:NVIDIA
- core:CUDA
- core:DGX
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIYoOKib0wU3jNJhWD5gANibwShsMbMrnqDdU2EYTU91AcypByrfTnRjrju8BEtecc7fJxL4cDywLicw/0?wx_fmt=jpeg)

NVIDIA DGX Spark：出色的硬件，生态系统的早期阶段
================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Simon Willison

NVIDIA 给我寄来了他们新款DGX Spark桌面“AI 超级计算机”的预览版。我之前从未评测过任何硬件！如果你愿意，可以把这看作我的第一篇赞助文章，但他们没有给我任何现金，而且除了禁运期之外，他们没有要求（我也不会同意）对我关于这款设备的任何编辑意见。

该设备零售价约为 4,000 美元。它们将于明天正式发售。

这台电脑给人的第一印象是时尚小巧。它的尺寸与 Mac mini 相仿，但表面纹理设计却令人耳目一新，给人一种与众不同、略带科幻感的感觉。

![一台长方形的小型电脑，水平放置在一个盒子上。它的宽度与 Mac Mini 差不多。它的反光手柄部分印有 NVIDIA 的标志，正面是银色金属纹理，另一端还有一个反光手柄。它看起来很漂亮，但又有点奇怪。它放在包装盒上，盒子上用绿色底色印着“NVIDIA DGX Spark”的白色字体。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIYoOKib0wU3jNJhWD5gANibweqoicnmYPZHPs1qGt6ccsiaiblExlUDbfqibYSpXltUvV6oJy8wicWhOH8w/640?wx_fmt=jpeg&from=appmsg)

这个小盒子里藏着一台_非常强大的机器。以下是它的规格，是我让克劳德·科德（Claude Code）帮我研究了_一下设备才弄清楚的：

> **硬件规格**
> 
> *   架构：aarch64（ARM64）
> *   CPU：20核
> 
> *   10x Cortex-X925（性能核心）
> *   10x Cortex-A725（效率核心）
> 
> *   RAM：总共 119 GB（可用 112 GB）—_我不确定 Claude 为什么在这里报告不同，该机器列出的是 128GB — 它看起来像128GB == 119GiB 的东西，因为 Claude使用了 free -h_
> *   存储空间：3.7 TB（已使用 6%，可用 3.3 TB）
> 
> **GPU规格**
> 
> *   型号：NVIDIA GB10（Blackwell架构）
> *   计算能力：sm\_121（12.1）
> *   内存：119.68 GB
> *   多处理器数量：48个流多处理器
> *   建筑：布莱克威尔

简短版本：这是一款具有 128GB 内存的 ARM64 设备，可同时供 GPU 和 20 个 CPU 内核使用，并绑定在 4TB NVMe SSD 上。

Spark 的目标客户是“人工智能研究人员”。它专为训练和运行模型而设计。

#### 棘手之处：ARM64 上的CUDA 

到目前为止，我几乎所有的模型运行实验都是在 Mac 上进行的。在过去的一年半里，多亏了MLX团队和社区的出色工作，这已经让我轻松了许多，但我仍然对无法访问 NVIDIA CUDA 生态系统深感沮丧。我已经记不清有多少库和教程要求你能够通过 CUDA 使用 Hugging Face Transformers 或 PyTorch，而如果你没有 NVIDIA GPU 来运行程序，你就会陷入困境。

带着我的新 NVIDIA GPU（哈哈），我很高兴能够进入这个长期令我困惑的世界......却发现该软件的大部分内容都包含另一个假设：机器的其余部分采用 x86 架构。

这导致我陷入了各种意想不到的新陷阱。我最终设法获得了一个用于 ARM 上的 CUDA 的 PyTorch 2.7 轮子，但却没能获得 2.8 的轮子。我对此不太有信心，因为轮子本身不可用，但我发现在 PyTorch ARM 生态系统中导航相当令人困惑。

NVIDIA 正在努力简化这一过程，但成效不一。当我找到他们的官方 Docker 容器后，我最初的许多挑战都变得容易了，所以现在我正在研究如何最好地将 Docker 与 GPU 结合使用。以下是我目前使用效果最好的方法：

docker run -it --gpus=all \\   -v /usr/local/cuda:/usr/local/cuda:ro \\   nvcr.io/nvidia/cuda:13.0.1-devel-ubuntu24.04 \\   狂欢

我还没有弄清楚 CUDA 12 和 13 之间的区别。13 看起来很新，而且许多现有的教程和库似乎都期待 12。

#### 丢失的文档不再丢失了# 

大约一个月前，我第一次收到这台机器时，几乎没有任何文档可以帮助我入门。这意味着我几乎完全靠自己去攀登陡峭的 NVIDIA+CUDA 学习曲线。

仅在上周，情况就发生了_巨大_变化。NVIDIA 现在提供了详尽的 Spark 运行指南，这真是令人耳目一新——这正是我开始探索这款硬件时所需要的信息。

这是入门指南、DGX 仪表板 Web 应用程序的详细信息以及基本剧本集合。除了这套官方指南之外，还有很多我还没有尝试过的功能。

#### Claude Code 适用于一切 

当我试图弄清楚如何最好地使用这个设备时，Claude Code绝对是我的救星。我的 Ubuntu 技能有点生疏，我还需要弄清楚 CUDA 驱动程序和 Docker 的用法，以及如何安装正确版本的 PyTorch。Claude 4.5 Sonnet在所有这些方面_都比我强得多。_

由于我的许多实验都是在一次性 Docker 容器中进行的，因此我完全没有在 YOLO 模式下运行它的顾虑：

IS\_SANDBOX=1 克劳德 --危险地跳过权限

环境`IS_SANDBOX=1`变量阻止 Claude 抱怨以 root 身份运行。

  

这将提供一个 URL，您可以访问该 URL 来验证您的 Anthropic 帐户，并通过复制回令牌并将其粘贴到终端进行确认。

`docker ps`Docker 提示：您可以通过运行获取容器 ID 来创建当前镜像（安装了 Claude）的快照，然后：

docker commit --pause=false <container\_id\> cc:snapshot

然后，您可以使用以下命令启动类似的容器：

docker run -it \\   --gpus=all \\   -v /usr/local/cuda:/usr/local/cuda:ro \\   cc:snapshot bash

这是我在容器内的 Claude Code 中运行的提示类型的示例：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYoOKib0wU3jNJhWD5gANibwhKSfIEtboP8uGadWvBy3YEWdEhVeUnkQHxOa5kBWDu0MicVKI69w75Q/640?wx_fmt=png&from=appmsg)

那个模型完美地运行了——Claude 查看了`llama.cpp`代码库，帮我编译了，并不断迭代，直到它能够在 GPU 上运行该模型。以下是完整的记录，使用我刚刚编写的`.jsonl`脚本，从 Claude 的日志格式转换为 Markdown 格式。

我后来告诉它：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYoOKib0wU3jNJhWD5gANibwibPbZj5274jibaWRCTZX4kOanPukNUyw7zBhRxd1HL8smKmN64f9AeQA/640?wx_fmt=png&from=appmsg)

由此产生了这套方便的笔记。

#### Tailscale 就是为此而生的# 

在我的本地网络上有这样的机器已经很不错了，但更棒的是，我可以通过手机和笔记本电脑从世界任何地方访问它。

Tailscale非常_适合_这种情况。我把它安装在 Spark 上（按照这里的 Ubuntu 说明），用我的 SSO 账户登录（通过 Google）……Spark 立即出现在我的笔记本电脑和手机的“网络设备”面板中。

我可以通过笔记本电脑或手机上的Termius iPhone 应用进行 SSH 连接。我还一直在使用Open WebUI之类的工具，它为我提供了一个移动友好的 Web 界面，用于与 Spark 上的 LLM 进行交互。

#### 生态系统来了 

这些设备的禁令昨天下午解除了，结果发现很多相关项目都获得了类似的预览权限。这真是_个好消息_，因为很多我一直在琢磨的事情突然变得简单多了。

四个特别值得注意的例子：

*   Ollama开箱即用。实际上，他们几周前就有一个可以运行的版本，这是我在这台机器上运行 LLM 程序时第一次成功。
*   `llama.cpp`创建者 Georgi Gerganov 刚刚发布了在 Spark 上运行的大量基准测试结果`llama.cpp`。使用 MXFP4 版本的 GPT-OSS 20B，他读取提示的速度约为 3600 个令牌/秒，生成响应的速度约为 59 个令牌/秒；使用 GLM-4.5-Air-GGUF，他读取提示的速度约为 817 个令牌/秒，生成响应的速度约为 18 个令牌/秒。
*   LM Studio 现在有针对 Spark 的构建版本。我还没有尝试过这个，因为我目前只通过 SSH 使用我的机器。
*   vLLM 是用于生产 LLM 的最受欢迎的引擎之一，它具有早期访问权限，现在有一个官方的NVIDIA vLLM NGC 容器来运行其堆栈。

这是Unsloth关于在 Spark 上微调 gpt-oss-20b的教程。

#### 你应该买一个吗？# 

现在就我对这台机器给出一个肯定的推荐还为时过早。如上所述，我一直很难找到最佳的使用方法，主要是因为我对 CUDA、ARM64 和 Ubuntu GPU 机器缺乏经验。

不过，过去24小时内生态系统的改善令人欣慰。我预计几周后就能清楚这台机器的支持情况。