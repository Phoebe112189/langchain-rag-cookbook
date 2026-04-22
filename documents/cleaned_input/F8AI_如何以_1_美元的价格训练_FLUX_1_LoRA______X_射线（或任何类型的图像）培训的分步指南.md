---
eid: 897ae5529d8c
is_stale: false
matched_chains:
- core:NVIDIA
- core:CUDA
- packaging:ASE
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:14'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKtu9TJUicXZGKIY0xriaVQjgowibufctUW85aYexrjk59aOmAjNTCmunYTg/0?wx_fmt=jpeg)

如何以 1 美元的价格训练 FLUX.1 LoRA ---- X 射线（或任何类型的图像）培训的分步指南
====================================================

杰罗尼莫 杰罗尼莫 [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

  

FLUX.1风靡全球，在这篇文章中，我将引导您了解如何在自定义图像上训练 LoRA（低秩自适应），使 FLUX1 能够学习特定的风格或角色并重现它们。

我选择了一些不寻常的东西作为我的目标：X 射线图像！

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKtbb3hd824JxeU03rN9oZTPiaTXMj7kANfia2mpYtibsKyBWJZic0VnIM0dQ/640?wx_fmt=png&from=appmsg)

剧透警告：所有这些 X 射线都是幻觉。

  

本指南将向您展示如何在不到一个小时的时间内，使用Ostris的AI 工具包和廉价的云 GPU 或您的家庭设置在您自己的照片、风格或任何类型的图像上自己训练这样的 LoRA 。

数据集
===

为了这个项目，我从网上收集了 30 张 X 射线图像。数据集包括人类和非人类样本，其中一些非常不寻常。由于版权原因，这些图像不公开，但此处构建的 LoRA 适配器纯粹用于教育目的。

这里选择了四幅输入图像及其标题。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKtTFLrLbAiapkJaT0UpArDxGUXXXHHm9CC7MFOd0NxAiaoicISLFf4I9vTA/640?wx_fmt=png&from=appmsg)

  

总共有 30 张图像对 LoRA 进行了训练。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKticDQm3T9rNLxSTg3lIJGLQov9RIGhp11iaicyia350JAX1efiaBuue9P6kQ/640?wx_fmt=png&from=appmsg)

训练集：30 张 X 射线照片。大部分是自然照片 — 人类、动物、无生命物体。有些是艺术照片。

  

_请注意，这些图像中的大多数都受版权保护，此处制作的适配器仅用于教育目的。_

训练
==

为了训练这个 LoRA，我在RunPod上租了一个 GPU ，但您可以使用任何 GPU 提供商，甚至可以在家训练（如果您有合适的设置）。以下是使用 RunPod 和 RTX 3090 或 4090 复制此过程的方法，两者都提供了足够的内存来完成此任务。

步骤 1：租用 GPU 并启动 Jupyter Notebook
--------------------------------

如果您家里有 GPU，请跳过此步骤。如果没有，请前往RunPod租用 pod。我与 RunPod 没有任何关系，但经常使用他们的服务。如果您还没有帐户，请通过我的推荐链接进行注册，我将不胜感激。

以下是具体操作：

创建或登录您的 runpod 帐户并前往https://www.runpod.io/console/pods部署新的 pod。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKtIWbswNJZ96VlngxL9Ieoa5afaU2uq6EkQ0Za10gZK1jCOoL2xdCZSQ/640?wx_fmt=png&from=appmsg)

RunPod 控制台

  

在社区云上选择 NVIDIA GeForce RTX 4090，每小时 0.44 美元，在速度和价格之间取得了良好的平衡。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKtDcia6So0vUO0I74JfhOibPsIn4YohmTMmr4Tw9iasjoCUDYJZKQKVSxsA/640?wx_fmt=png&from=appmsg)

社区云上的 GPU。4090 就够了

  

标准的 PyTorch 模板就可以了；选择编辑模板并请求 70GB 的容器和卷磁盘空间。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKt3WhkC3juIEzULmEhVmfofpOe0ibS2eKK5uGkiawWiaw0alqLSor4XeKhA/640?wx_fmt=png&from=appmsg)

选择大约 70GB 的卷和容器，这肯定足够了

  

部署 pod，默认选中“Jupyter notebook”，这是我们指导训练过程所需要的。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKt7HK4gQsT0z5gRibrk0PsKj6owYgr9d0r3nxNb0YeCJCIbca9heJxauQ/640?wx_fmt=png&from=appmsg)

  

一旦 pod 准备就绪，请单击“连接” > “连接到 Jupyter Lab”

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKtf33seKy7ksBiaiae7efDtlPBWEAQcS70uyjribQ578n0M0nfj2CVK96UA/640?wx_fmt=png&from=appmsg)

  

在 Jupyter Lab 中，创建一个新的“Python 3”笔记本，就可以开始了！

第 2 步：设置 ai-toolkit
-------------------

我们首先从 GitHub 下载 Ostris 的 AI工具包并安装它的所有依赖项。`/workspace`是 RunPod 上卷的通用挂载点，但您可以在此处使用任何其他目录。

! cd /workspace   
!git clone https://github.com/ostris/ai-toolkit.git   
! cd ai-toolkit && git submodule update --init --recursive && pip install -r requirements.txt

第 3 步：上传图片和标题
-------------

创建一个文件夹`/workspace/images`来存储您的图像。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKtOm8ibON4XjoG4Of7uo2JD3XzPqo8xbpFvpceSwUdazswRorVichVDfvQ/640?wx_fmt=png&from=appmsg)

在 Jupyter Lab 中创建新文件夹

  

将您的 X 射线图像连同字幕文件（格式的简短描述）拖放`.txt`到此文件夹中。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKt3iboY5ianVNEOEGSYlXDSWXClHPp5BjTVXpt4q8MQQDZo8UibYl0sWBaw/640?wx_fmt=png&from=appmsg)

字幕存储在具有相同名称和后缀的单独文件中`.txt`

  

在单独的文件中上传至少 10 张图片和包含图片简短描述的标题`.txt`。

步骤 4：登录 huggingface
-------------------

FLUX1-dev 模型的访问受到限制，因此您必须首先接受其条款。登录您的 Hugging Face 帐户（或创建一个）并接受其条款：FLUX1-dev 存储库。

接下来，在此处生成 Hugging Face API 令牌并登录：

!huggingface-cli 登录 --token hf\_XXXXTOKENXXXX

第 5 步：开始训练
----------

定义训练参数：

输入文件夹 = “/工作区/图像”  
输出文件夹 = “/工作区/输出”  
触发字 = “eksray”  
 LORA\_RANK = 16  
批次大小 = 1  
学习率 = 0.0001  
步骤\_训练 = 3000  
步骤\_保存 = 250  
步骤\_样本 = 250

*   触发词（`TRIGGER_WORD`）：可以是 FLUX1 尚不熟悉的任何单词。这个独特的单词（例如`eksray`）将触发我们训练过的特征。如果您的字幕文本文件不包含触发词，它将自动添加。
    
*   LoRA 等级（`LORA_RANK`）：平衡可训练参数和模型容量。更复杂的适应可能需要更高的等级，但需要更多的 VRAM。根据我的经验，`16`这是一个好的开始，但对于 X-Rays，等级越高，生成的结果就越好，例如`32`。
    
*   批次大小( `BATCHSIZE`)：较低的批次大小`1`可最大限度地减少 VRAM 使用量并降低内存耗尽的风险，但会减慢训练速度，并且可能无法充分利用 GPU 的功能。同样，更高的批次大小需要更多的 VRAM，而对于 24GB VRAM GPU，我们的批次大小只能是`1`。
    
*   学习率（`LEARNING_RATE`）：指定在每个更新步骤中权重在梯度方向上的变化量。我`0.0001`在这里选择了大多数训练器用作起点的值。在角色（面部）上进行训练也适用于更高的 LR `0.0004`。根据数据集，更高的值仍会产生良好的适配器，但`0.001`根据我的经验，上述所有方法都不是好主意。
    
*   训练步骤（`STEPS_TRAIN`）：提供足够的训练时间来学习所需的特征，但可能很耗时。我选择了`3000`X 射线的步骤，但根据训练集和其他参数，您可以期望以最少的步骤获得不错的结果`500`。`1000`
    
*   保存步骤( `STEPS_SAVE`)：保存适配器的频率。我建议将此值保持在较低水平并经常保存，以查看代数在哪个点开始看起来像您期望的那样以及此点已过（过度训练）
    
*   样本步骤（`STEPS_SAMPLE`）：生成样本图像的频率。
    

创建一个包含 AI Toolkit 所有参数的字典。

从集合导入OrderedDict   
  
job\_to\_run = OrderedDict(\[   
    ( 'job' , 'extension' ),   
    ( 'config' , OrderedDict(\[   
        \# 此名称将是文件夹和文件名名称  
        ( 'name' , 'my\_first\_flux\_lora\_v1' ),   
        ( 'process' , \[   
            OrderedDict(\[   
                ( 'type' , 'sd\_trainer' ),   
                ( 'training\_folder' , OUTPUT\_FOLDER),   
                ( 'performance\_log\_every' , 100 ),   
                ( 'device' , 'cuda:0' ),   
                ( 'trigger\_word' , TRIGGER\_WORD),   
                ( 'network' , OrderedDict(\[   
                    ( 'type' , 'lora' ),   
                    ( 'linear' , LORA\_RANK),   
                    ( 'linear\_alpha' , LORA\_RANK)   
                \])),   
                （'save'，OrderedDict（\[   
                    （'dtype'，'float16'），   #保存的精度  
                    （'save\_every'，STEPS\_SAVE），   #每隔这么多步保存一次  
                    （'max\_step\_saves\_to\_keep'，10）   #保留多少个间歇性保存  
                \]）），  
                （'datasets'，\[   
                    #数据集是图像的文件夹。标题需要是与图像同名的txt文件  
                    #例如image2.jpg和image2.txt。目前仅支持jpg，jpeg和png   
                    #图像将自动调整大小并放入指定的分辨率  
                    OrderedDict（\[   
                        （'folder\_path'，INPUT\_FOLDER），  
                        （'caption\_ext'，'txt'），  
                        （'caption\_dropout\_rate'，0.05），   #将在5％的时间内删除标题  
                        （‘shuffle\_tokens’，False ),   \# 随机排列标题顺序，以逗号分隔  
                        ('cache\_latents\_to\_disk' , True ),   \# 除非你知道自己在做什么，否则请将其保留为 true  
                         ( 'resolution' , \[ 512 , 768 , 1024 \])   \# flux 享有多种分辨率  
                    \])   
                \]),   
                ( 'train' , OrderedDict(\[   
                    ( 'batch\_size' , BATCHSIZE),   
                    ( 'steps' , STEPS\_TRAIN),   \# 训练的总步骤数 500 - 4000 是一个很好的范围  
                    ( 'gradient\_accumulation\_steps' , 1 ),   
                    ( 'train\_unet' , True ),   
                    ( 'train\_text\_encoder' , False ),   \# 可能不适用于 flux  
                     ( 'content\_or\_style' , 'balanced' ),   \# content、style、balanced  
                     ( 'gradient\_checkpointing' , True ),   \# 除非你有大量 vram，否则需要启用它  
                    ( 'noise\_scheduler' , 'flowmatch' ),   \# 仅用于训练  
                    ( 'optimizer' , 'adamw8bit' ),   
                    ( 'lr' , LEARNING\_RATE),   
                    \# ema 将使学习更加平滑，但可能会减慢学习速度。建议保留。  
                     ( 'ema\_config' , OrderedDict(\[   
                        ( 'use\_ema' , True ),   
                        ( 'ema\_decay' , 0.99 )   
                    \])),   
                    \# 如果 gpu 支持 flux，则可能需要此功能，其他 dtypes 可能无法正常工作  
                    ( 'dtype' , 'bf16' )   
                \])),   
                ( 'model' , OrderedDict(\[   
                    \# huggingface 模型名称或路径  
                    ( 'name\_or\_path' , 'black-forest-labs/FLUX.1-dev' ),   
                    ( 'is\_flux' , True ),  
                    ( 'quantize' , True ),   #运行8位混合精度  
                    #('low\_vram', True), # 如果 GPU 已连接到您的显示器，请取消注释。它将使用较少的 vram 进行量化，但速度较慢。  
                 \])),   
                ( 'sample' , OrderedDict(\[   
                    ( 'sampler' , 'flowmatch' ),   \# 必须匹配 train.noise\_scheduler  
                     ( 'sample\_every' , STEPS\_SAMPLE),   \# 每隔这么多步进行采样  
                    ( 'width' , 1024 ),   
                    ( 'height' , 1024 ),   
                    ( 'prompts' , \[   
                        \# 您可以在此处将 \[trigger\] 添加到提示中，它将被替换为触发词  
                        '波音 747 的 xray \[trigger\]' ,   
                        '拿着咖啡杯的女人的 xray \[trigger\]' ,   
                        '狗的 xray \[trigger\]' ,   
                    \]),   
                    ( 'neg' , '' ),   \# 未在通量上使用  
                    ( 'seed' , 42 ),   
                    ( 'walk\_seed' , True ),   
                    ( 'guidance\_scale' , 4 ),   
                    ( 'sample\_steps' , 20 )   
                \]))   
            \])   
        \])   
    \])),   
    \# 您可以在此处添加任何其他元信息。\[name\] 在顶部被替换为配置名称  
    ( 'meta' , OrderedDict(\[   
        ( 'name' , '\[name\]' ),   
        ( 'version' , '1.0' )   
    \]))   
\])

我们已经准备好开始训练我们的适配器了：

导入操作系统  
导入系统  
sys.path.append （ ' /workspace/ai-toolkit'）  
从 toolkit.job导入run\_job   
  
run\_job（job\_to\_run）  

步骤 6：将 LoRA 上传至 Hugging Face
----------------------------

训练完成后，将您的 LoRA 上传到 Hugging Face 以便于共享和访问。

!huggingface-cli 上传 HF\_ACCOUNT/HF\_REPO /workspace/output/my\_first\_flux\_lora\_v1

`HF_ACCOUNT`将更改`HF_REPO`为您的 Hugging Face 用户名和将要创建的存储库的名称。

结果
==

`3000`我以 的学习率对模型进行了步数训练`0.0001`。最初，结果并不令人满意。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKtPpViczmgH7SJFm782vuuKNDplicED36aPYvnpuHlwiaw0a3HXZELnQByg/640?wx_fmt=jpeg&from=appmsg)

提示：“外星人头”

  

然而，我注意到在提示中添加“X-ray of”可以显著改善结果。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKtDcUYZMrvwa1ROuWrianZ9qicDOwSEkbLicEw3DIV7RrZJBVo7cPiaRobvg/640?wx_fmt=jpeg&from=appmsg)

提示“波音 747 的 X 射线”，未安装适配器（左）和安装适配器（右）

  

这始终如一地给了我所寻找的 LoRA 规模`1.0`。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKtr3Vnia8icTjgcQScjOWkFeyMo9MLmPocN1jQbXwEicNjN7oKmNr1vO0rg/640?wx_fmt=png&from=appmsg)

提示“X 射线......”：“一架波音 747”，“一只霸王龙”，“一座摩天大楼”，“一名头部中枪的男子”

  

所有这些都是在没有触发词的情况下提示的。添加触发词会使图像更像 X 射线，大部分是完美的正面/侧面视图，蓝色较少。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKt8NSzL89NRZX57icIs5WZ4VMPkDPIacialHP7NBv65ndWBZGU8pv2QL0w/640?wx_fmt=jpeg&from=appmsg)

  

我注意到的另一件有趣的事情是，提示无法在 X 射线上表达的特征会产生部分“真实”的图像。例如，“幸福的家庭”与“家庭”。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLaPzdJb2iaib9FNsg4bVLAKt1akzsnSAXBjIF8ibico9xxfNS25FO8foZYYt58FgRMg3icH9iaqCT0MVrQ/640?wx_fmt=png&from=appmsg)

“幸福家庭的 X 光片”（左）与“家庭的 X 光片”（右）

  

您可以在我的 Hugging Face 帐户上找到训练过的 LoRA：https://huggingface.co/g-ronimo/FLUX1-dev-LoRA-XRAYs。

_需要注意的一点是，FLUX1-dev 带有非商业许可证，该许可证也适用于所有衍生产品，包括使用该模型训练的 LoRA。_

概括
==

在这篇博文中，我们介绍了在图像上训练 FLUX1-dev的过程。我为这个例子选择了 X 射线，但你可以使用任何类型的图像，包括你自己的照片或特定风格的照片。默认参数是一个很好的起点，但你可能希望在更强大的 GPU 上使用更高的排名，以确保模型学习到你看重的所有特征。增加学习率可能会让你使用更少的步骤，这取决于你的训练集。

使用 Train-On-My-Face.com 更轻松地进行训练
--------------------------------

  
本教程专为那些对训练过程的细节感兴趣的人而设计。但是，如果您正在寻找一种更简化的方式来训练 FLUX LoRA，请查看train-on-my-face.com。在此网站上，您可以简单地上传图像并从一组默认的训练参数中进行选择，而无需任何额外的麻烦。这项工作仍在进行中，我正在努力改进它，因此请继续关注更新！

快乐训练！