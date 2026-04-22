---
eid: 4e75152c75f7
is_stale: false
matched_chains:
- packaging:ASE
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:11'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibAS23gAyzyLovf40UYMjFReGsfgJ00O2Hq2HIQTM7qwSA2rQicGnkzHibTg/0?wx_fmt=jpeg)

如何在自己身上训练 AI 图像模型：所需时间不到一小时，花费3美元
=================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

昨天我有几个小时的空闲时间，并决定尝试一个我一直想探索的项目：训练我自己的 AI 图像模型，这样我就可以生成如下的图片：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibASwMVLK1CmprJKhtuUWOgAHLskWNmkQ8PG3ibPdgTpibNNjtsl7KK3QvKA/640?wx_fmt=other&from=appmsg)

我作为超人

我想要这样做有几个原因：

1.  听起来很有趣。
2.  我认为我的孩子们会喜欢玩它。
3.  我将更多地了解自定义模型/更深层次的人工智能内容，而这些内容我还只是触及了表面。
4.  它可能会成为我SaaS / AI 启动项目SaaS Pegasus未来一个有趣的附加组件。

让我惊讶的是，现在做这样的事情是多么容易。12 或 18 个月前，我心不在焉地尝试过，但很快就沮丧地放弃了。这一次，我建立了自己的模型，并在不到 2 小时内制作了上面的图片，而我几乎对它们一无所知。大部分时间我只是在思考要使用哪些正确的工具。

在这篇文章中，我将快速总结我所做的事情以及您如何自己做。

选择模型/训练模式
---------

制作这些模型需要的主要东西是：

1.  一个基础模型。
2.  一种训练/微调技术。
3.  训练数据集——基本上是您自己或您的主题的一些图片。

如果你向 ChatGPT、Claude 甚至 DeepSeek 询问如何做到这一点，他们可能会建议使用稳定扩散，但我记得PhotoAI的开发者Pieter Levels谈到了一种名为Flux 的模型，其性能要好得多，所以我决定使用它作为我的基础模型。Flux 有一个开源/开放权重模型，虽然不是最先进的，但绝对足以满足我的目的。

对于训练技术，有很多，但今天似乎推荐的是_LoRA_（低秩自适应）。我对 LoRA 的了解恰好足够，但从概念上讲，你基本上训练模型的一小部分，并将其与你发明的神奇、不常见的单词（例如“czue”）相关联。然后，当你提示模型创建发明的单词时，它会受到该训练数据的严重影响。这最终比微调整个模型更快、更高效，并且效果很好！不要问我任何关于这个的后续问题，因为这就是我所学到的全部内容。

创建训练集
-----

一旦你有了模型，你就需要一个训练集，它基本上就是一堆你想让模型学习的东西的图片。在这一部分，我随机抓取了 10-15 张自己的照片，这些照片有各种表情/场景/光线/角度。数据集越多样化越好。另外，我认为重要的是你是照片中唯一的人（我没有尝试过多人的照片）。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibASvGGpncjmFuoCBzBhBYiabibvrQIYdcoFmfSsdelKiaJaJibMa41GNEBOxg/640?wx_fmt=png&from=appmsg)

我用于训练集的一些照片。我尝试拍摄不同的角度、光线、发型等，但遗憾的是，我的大部分照片都是自拍的。

作为训练的一部分，模型需要文本描述以供模型学习，我认为这些应该包括你的魔法词。例如，你上传了一张自己在海滩上的照片，如果你的魔法词是 czue，那么你就可以添加一个文本描述，内容是“一张 czue 在海滩上穿着蓝色衬衫的照片”。

话虽如此，您实际上不必亲自标记图像，因为如今的工具会使用 LLM 自动为您生成这些标题。因此，您可能会在某处读到这是必要的，但您可以跳过它，因为它会为您处理。

训练你的模型
------

起初，我认为在笔记本电脑上训练模型会很有趣。但我很快就排除了这个想法，因为我没有任何接近必要的硬件（GPU 和大量 RAM）。然后，我想弄清楚如何在一些强大的 GPU 云服务器上运行代码可能会很有趣，但我很快也放弃了这个想法，并选择了Replicate。

Replicate 基本上是 GPU 租赁即服务。但它们也拥有丰富的预构建生态系统，您可以立即启动并运行。因此，您无需编写自己的训练代码并安装所有依赖项等，只需获取其他人的“配方”并插入所需的参数即可。

对于此用例，我了解到使用 LoRA 训练 flux 模型的最简单方法是使用ostris/flux-dev-lora-trainer配方。您需要创建一个复制帐户并设置计费，然后您可以在该页面上输入与您要训练模型的方式相对应的所需参数。

最重要的设置：

*   **input\_images**：训练照片的 zip 文件。
*   **trigger\_word**：您将用于 LoRA 触发器的魔法词。这应该是一些不寻常的东西。我选择了“czue”。
*   **hf\_repo\_id**和**hf\_token**：Hugging face 存储库和 API 密钥（见下文）。
*   **autocaption\_prefix**：我不确定这是否有必要，但我将其设置为“czue 的照片”，与我的触发词相匹配。这将添加到我上面提到的 LLM 生成的所有图像标题的前面。

现在可能是个好时机，因为 YouTube 上有很多视频详细介绍了这个过程。这是我最常看的。如果你想了解更多关于如何填写训练参数的信息，你可以观看这个视频，尽管上面的内容涵盖了基本内容。

填写完所有内容后，单击“创建训练”，即可开始！Replicate 会在训练模型时显示进度，大约 20 分钟即可完成。您已完成训练！

### 保存你的模型到 Hugging Face

Hugging Face基本上只是一个存储和共享模型的地方——有点像 Github，但用于 AI。使用它是可选的，因为 Replicate 也会在训练模型后将其保存在某个地方，但 Hugging Face 可以让你以后更轻松地访问模型并将其与其他工具集成。此外，它是免费的，设置起来也很容易，所以我就用了它。

我在 hugging face 上创建了一个帐户和空模型，然后将其插入`hf_repo_id`上面的训练表单中。您还需要一个访问令牌，您可以从 hugging face 设置页面获取该令牌，然后将其放在下面`hf_token`。

如果您执行此步骤，那么当您的模型完成训练后，您的 hugging face repo 将填充您训练过的模型。这基本上是一个名为“lora.safetensors”的巨型文件（180Mb）。在所有情况下，该模型也将在 Replicate 中的“trainings”选项卡下可用。

### 使用你的模型制作图片

好的，是时候付出了！最后一步是进行一些_推理_。换句话说，给我们的模型一些标题，让它为我们制作图片。

再次，我简要地尝试自己运行这个，然后我又很快放弃了，并使用了 Replicate。在这种情况下，您可以使用lucataco/flux-dev-lora配方。您需要进行的关键修改是**hf\_lora**字段，它应该是您的 hugging face repo ID（_它必须是公开的才能正常工作_）或指向 Replicate 上训练模型的链接（“Trainings” –> “\[your training\]” –> “Download Weights” 中的“trained\_model.tar”文件）。

然后输入提示，确保包含针对你训练的人的秘密单词：

    A photo of czue, surfing

按下“运行”，你就会得到一张你自己（或者某个至少看起来和你相似的人）冲浪的照片：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibAS2g2C85HFD7ibpgQnUEhv9F9pdjml0VJ2iapFvSHGp5CQrX00dMqmImuA/640?wx_fmt=other&from=appmsg)

好嘞！

### 以编程方式运行模型

您还可以通过 API 以编程方式运行模型。这样可以更快地尝试不同的提示、将图像保存到计算机等。

这是一个演示该过程的简单 Python 脚本。我还将其发布到了 Github 上，将来可能会在那里进行更新。大部分代码只是围绕参数和文件名进行处理，实际的 API 调用只有一行 ( `replicate.run(...)`)。

    # /// script# requires-python = ">=3.12"# dependencies = [#     "replicate",# ]# ///import argparseimportosimportreimportreplicateimportuuidDEFAULT_MODEL="czue/me-v1"DEFAULT_COUNT=1defget_input(prompt,model=DEFAULT_MODEL,count=DEFAULT_COUNT):    return{        "prompt":prompt,        "hf_lora":model,        "num_outputs":count    }defmain():    parser=argparse.ArgumentParser()    parser.add_argument("prompt",help="Prompt for the photo")    parser.add_argument("--model",default=DEFAULT_MODEL,                      help="Model to use (default: %(default)s)")    parser.add_argument("--count",default=DEFAULT_COUNT,                      help="Number of photos to generate (default: %(default)s)",type=int)    args=parser.parse_args()    input=get_input(args.prompt,args.model,args.count)    output=replicate.run(        "lucataco/flux-dev-lora:091495765fa5ef2725a175a57b276ec30dc9d39c22d30410f2ede68a3eab66b3",        input=input    )    output_dir="output"    os.makedirs(output_dir,exist_ok=True)    # Use the last few words of the prompt, remove special characters and convert to lowercase for the filename    prompt_slug="-".join(args.prompt.split(" ")[-3:])    prompt_slug=re.sub(r'[^a-zA-Z0-9\-]','',prompt_slug).lower()    forindex,iteminenumerate(output):        file_id=uuid.uuid4().hex[:5]# append a random hash to avoid conflicts        output_path=os.path.join(output_dir,f"{prompt_slug}-{file_id}.webp")        withopen(output_path,"wb")asfile:            file.write(item.read())            print(f"Saved photo {output_path}")if__name__=="__main__":    main()

用于针对您的模型运行提示的 Python 脚本。也可在 Github 上获取。

你可以用以下方法运行它，例如：

    uv run main.py "a photo of czue, a 40 year old man, writing a blog post" \ --model="czue/me-v1" \ --count=4

### 结果

总的来说，我发现结果有点……好坏参半？有时模型生成的东西看起来与受过训练的人非常相似，有时只有一点点相似。

我发现一个技巧是，添加一些关于这个人的额外提示似乎会有所帮助（例如，对我来说是“一个 40 岁的男人”，对我的儿子来说是“一个 6 岁的男孩”）。如果没有这个提示，我经常会把我的男孩变成女孩，并犯下其他有趣的错误。

以下是提示“一张 40 岁男子 czue 的照片，正在写一篇博客文章”的一些示例结果：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibASiaaX9GEJoh05RcGc2YNJzqWMiaRvQOxPTWWsCrmxYStK7iacbIPiaxJkfQ/640?wx_fmt=other&from=appmsg)

相比“一张 czue 写博客文章的照片”：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibASnsnw71SQR57QKaygs6eJibjibtmSA1U96ibc39tzztKibz5yqsyeks8erg/640?wx_fmt=other&from=appmsg)

两套都不是_很好_，但第一套更接近我的真实样子，而且更符合自己的形象。第二套有点乱七八糟。

我注意到的另一件事是，如果你试图把其他人也包括进去，它似乎就失效了。例如，当我试图把自己放在巴拉克·奥巴马旁边时，我的一些特征似乎融入了他的脸部，反之亦然。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibAStBHpqcPZxreWv4guzeNJBgBicDkRVZA4icVDwYgXRQCFBj7uBDEnJsSA/640?wx_fmt=other&from=appmsg)

我相信你可以通过尝试提示获得更好的结果。我只是触及了实验的皮毛。

但总体而言，结果已经足够好了，我和我的孩子都很高兴在不同的场景中拍摄自己的照片 - 这是我的主要目标。

赢！

成本
--

这不是免费的，但也不贵。

我训练了三个模型（一个在我自己身上，另一个在孩子们身上）。每个模型的训练成本约为 2.50 美元。然后生成图像的成本约为每张图片 0.03 美元，或者 30 张图像 1 美元。

我最终花了不到 10 美元来完成整个小实验。还不错！

总的来说，这是一个有趣的小练习，我很高兴地发现整个过程如此简单和便宜。如果你想自己做这件事，但被所有的选择和流行语吓到了，希望这篇文章足以说服你去尝试一下。