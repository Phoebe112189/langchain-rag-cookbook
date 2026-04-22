---
eid: 749ecdf40ac7
is_stale: false
matched_chains:
- core:CUDA
- core:A100
- packaging:ASE
- optical:CPO
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:12'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyNSKibQCWuTwR58EjWYK6ibRArpzZw7V2YdJgd97U6AtI1nd9XPCZvTgA/0?wx_fmt=jpeg)

使用 LLaVA 和 RAG 对皮肤病学图像进行语义理解
============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

概述
==

在文中，我们将解释如何利用先进的视觉语言模型 (VLM) 来缩短患者与可访问、准确的皮肤病咨询之间的距离。鉴于对可靠和即时医疗建议的需求不断增长，尤其是在皮肤病学领域，该工具通过提供基本信息、患处图像和询问后续问题，使用户能够咨询“在线皮肤科医生”，与实际咨询非常相似。该工具还可以作为初步诊断辅助手段，帮助医疗从业者。

为了实现这一目标，我们对特定领域的语言和视觉助手 (LLaVA) 模型进行了微调，使其能够处理和分析用户提供的图像（例如皮疹、炎症或其他皮肤状况的图像），并以高精度为患者提供诊断。通过集成检索增强生成 (RAG)，该流程显著减轻了幻觉，使其对医疗咨询的响应高度可靠，这在医疗领域至关重要。皮肤科医生已证实这些响应在临床准确性方面“可靠”，表明该模型对现实世界的医疗应用具有实际意义。

我们还提供了详细的 LLaVA 架构教程，希望帮助我们的读者更深入地了解 LLaVA 架构并进行必要的修改以适合他们自己的应用。

我们希望我们的模型能够让研究人员、开发人员和医疗保健提供者试验、改进和扩展其功能。它为更广泛的医疗保健应用和创新开辟了可能性，同时促进了人工智能驱动的医疗工具的透明度和协作。您可以在我们的Huggingface 上找到我们经过微调的模型。

总体影响
====

解决的主要问题
-------

该项目解决的一个关键问题是皮肤科咨询的可及性。传统咨询通常需要亲自就诊，这往往会导致长时间的等待和高昂的费用。该模式旨在通过让患者无需立即前往诊所即可获得基本建议来实现民主化，这对于偏远或医疗资源匮乏地区的个人尤其有用。

另一个主要问题是 AI 模型中的医疗幻觉问题。许多语言模型都表现出幻觉，尤其是在医疗保健等敏感领域。为了缓解这种情况，我们实施了检索增强生成 (RAG)，其中模型在生成响应之前检索相关信息。通过比较三种不同的 RAG 方法，我们确保响应基于可靠来源，从而降低医疗建议出错的风险。

最后，我们解决了医疗保健领域专用 AI 模型的稀缺问题。虽然通用 AI 模型随处可见，但经过精细调整的专用医疗保健应用模型数量有限。我们的模型是专门针对皮肤病学进行训练的，结合了皮肤科医生的真实反馈，从而确保了临床和个人使用的高准确度和可用性标准。

项目管道
====

训练/验证数据集概述
----------

Google Research与斯坦福医学院的医生合作发布了皮肤状况图像网络 (SCIN) 数据集。SCIN 旨在反映人们在网上搜索的广泛关注点，补充临床数据集中常见的病症类型。数据存储在Google Cloud Storage 上的 dx-scin-public-data 存储桶中。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyH6l4y1qibdIIgHa9WdiaMHZQgicaHrlZDr8S1A1mgpazm1vibtc4nb71vQ/640?wx_fmt=png&from=appmsg)

图 1：SCIN 数据集示例

  

SCIN 开放获取数据集包含 10,000 多张常见皮肤病图像（5,000 多份志愿者贡献）。同时，每份贡献都提供了自我报告的人口统计、病史和症状信息，以及自我报告的 Fitzpatrick 皮肤类型 (sFST)、皮肤科医生对皮肤状况的标签和估计的 Fitzpatrick 皮肤类型 (eFST) 以及普通人估计的 Monk 肤色 (eMST) 标签。

诊断过程
----

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyW0hsVPQP4906UTCtQkB2g5Ovq5nEcYGzK3PZNDPtjcGI7iaTkvrPA4w/640?wx_fmt=png&from=appmsg)

图 2：MLLM 诊断及其背景信息和图像

  

在我们工具的第一部分中，患者可以提供基本信息和患处的图像，与实际问诊非常相似。该模型经过训练可返回诊断结果和相应的概率。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyksm4Bx2uw6qe3MiaRtvK299oibKTq54Vjk6wyNfqbOaot3tQeJWf2ojw/640?wx_fmt=png&from=appmsg)

  

关于诊断的后续问题
---------

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJySU55GUrjk7Mrflt2hyLibSdUaTc6KIZVqibZGK5PEaWickWQB9Jwz7HHQ/640?wx_fmt=png&from=appmsg)

图 3：LLM 回答后续问题

  

为了增强该工具进一步回答详细问题的能力，我们利用了 Mistral 处理较长上下文的优势。RAG 检索的上下文从第一部分提供了确凿的事实和诊断，因此只需将文本输入 Mistral 即可回答患者的进一步问题。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJy8ImGeGmWLBjUdSvudLmM2XdMicwMsFbjnfymoe80NdU7xbm2NsOsPZA/640?wx_fmt=png&from=appmsg)

  

训练
==

数据预处理
-----

该数据集包含来自 5,000 名志愿者的贡献，每位志愿者从 AT\_AN\_ANGLE、CLOSE\_UP、AT\_DISTANCE 角度提供 1-3 张图片，总计 10,000 张图像。39% 和 55% 的志愿者分别没有提供第二张或第三张图片。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJy2oMx2Azq2WxxbeAls7WRtFUDQRddXhaypVlGJj0EZLV1G7JEECPo9w/640?wx_fmt=png&from=appmsg)

图 4：数据集中的缺失值

  

由于篇幅限制，我们将跳过大多数常见的数据预处理步骤，而重点讨论如何处理缺失数据。

1.  对于缺失的 CLOSE\_UP 图像，我们使用对象检测模型 (YOLOv3) 返回人体边界框并裁剪图像以制作 CLOSE\_UP 版本。
2.  对于缺失的数值特征，我们使用插值来估计已知数据点之间的值，以确保更平滑的过渡和连续性。在插值不适用的情况下，我们应用前向和后向填充来传播相邻值，在适当的情况下保持时间一致性。
3.  对于缺失的分类数据，我们通过分配最常见的类别或使用特定领域的假设来估算缺失值。

数据形成
----

为了充分利用数据集，我们根据每个特征构建患者信息上下文：

> _这是一张患者皮肤问题的_**_特写_**_照片。患者年龄在_**_18 至 29 岁_**_之间。患者为_**_男性_**_。患者为_**_西班牙裔拉丁裔或西班牙裔_**_。皮肤问题的质地_**_扁平、粗糙或片状_**_。皮肤问题伴有_**_面积增大、瘙痒、灼热_**_症状。皮肤问题伴有_**_疼痛_**_。皮肤问题没有伴有其他症状。患者的皮肤问题已经持续_**_一至四周。_**

LLaVA 模型结构的代码级解释
----------------

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyp6nsSnuFBH9AxQJFrTNIpFtWEX6tOxzNoPGVu3fV1jtU0RLicmoHEIA/640?wx_fmt=png&from=appmsg)

图 5：LLaVA 架构

  

作为最先进的多模态语言模型 (MLLM)，LLaVA-v1.5 在视觉理解方面表现出色，并且可以通过微调针对特定领域进一步优化。我们的第一步是重组 LLaVA 流程以支持研究应用。

LLaVA 模型架构由三个主要组件组成：（1）CLIP，生成视觉表征；（2）多模态投影仪，将此视觉表征映射到语言潜在空间；（3）大型语言模型，根据图像内容进行问答。

**加载 LLaVA 并拆分成 3 个部分**

from transformers import LlavaForConditionalGeneration  
llava = LlavaForConditionalGeneration.from\_pretrained(  
    "llava-hf/llava-v1.6-vicuna-7b-hf",   
    torch\_dtype=torch.float32,   
    device\_map = 'auto',   
)  
\# Save Separately  
torch.save(llava.vision\_tower, './vision\_tower.pt')  
torch.save(llava.multi\_modal\_projector, './multi\_modal\_projector.pt')  
torch.save(llava.language\_model, './language\_model.pt')

**步骤 1：**有了清晰的 LLaVA 管道，我们现在可以开始开发自己的代码。第一步是加载各个模型组件并获取提示嵌入。

**单独加载模型部件**

from transformers import AutoTokenizer,AutoImageProcessor  
from PIL import Image  
from transformers.models.auto.configuration\_auto import CONFIG\_MAPPING  
  
\# Step1: Load Everything in 16  
device = 'cuda:1'  
  
vision\_tower = torch.load('./vision\_tower.pt').to(device, torch.float16)  
image\_processor = AutoImageProcessor.from\_pretrained("llava-hf/llava-v1.6-vicuna-7b-hf")  
multi\_modal\_projector = torch.load('./multi\_modal\_projector.pt').to(device, torch.float16)  
language\_model = torch.load('./language\_model.pt').to(device, torch.float16)  
tokenizer = AutoTokenizer.from\_pretrained("llava-hf/llava-v1.6-vicuna-7b-hf")

**步骤 2：**我们通过添加 来指定图像在提示中的位置`<image>`，LLaVA 的标记器将其识别为`image_token_index = 32000`。但是，在传递`input_ids`给 Vicuna 模型以获取之前`input_embeddings`，我们将该索引替换为 0 以确保正确处理。

**提取提示嵌入**

\# Set configurations  
image\_token\_index = 32000  
image\_grid\_pinpoints = \[\[336, 672\], \[672, 336\], \[672, 672\], \[1008, 336\], \[336, 1008\]\]  
vision\_config = CONFIG\_MAPPING\["clip\_vision\_model"\](intermediate\_size=4096, hidden\_size=1024, patch\_size=14, image\_size=336, num\_hidden\_layers=24, num\_attention\_heads=16, vocab\_size=32000, projection\_dim=768,)  
  
\# Step2: Extract the Prompt embeddings  
prompt = "USER: <image>\\n The patient's fitzpatrick skin type is Type IV, which means burns minimally, always tans well (moderate brown). . The patient is American Indian or Alaska native. The texture of the skin problem is raised or bumpy.  The skin problem comes with itching symptoms. The skin problem doesn't come with other symptoms. The patient's skin problem has been MORE THAN ONE YEAR.Please give a valid diagnose.\\nASSISTANT:"  
input\_ids = tokenizer(prompt, return\_tensors='pt')\['input\_ids'\].to(device)  
attention\_mask = tokenizer(prompt, return\_tensors='pt')\['attention\_mask'\].to(device)  
for\_inputs\_embeds\_ids = input\_ids.clone()  
for\_inputs\_embeds\_ids\[(input\_ids == image\_token\_index)\] = 0  
inputs\_embeds = language\_model.get\_input\_embeddings()(for\_inputs\_embeds\_ids)

**步骤 3：**如图 5 中的 LLaVA 架构所示，我们使用视觉塔来获取图像特征并准备进行投影。具体来说，我们从特定的视觉特征层 (-2) 中获取隐藏状态并删除所选特征的第一个嵌入，因为我们设置了`vision_feature_select_strategy = "default"`。

**获取图像嵌入的核心代码**

\# Step3: Getting Image Feature  
Image\_path = YOUR\_IMAGE\_PATH  
images = Image.open(Image\_path).convert('RGB')  
pixel\_values = image\_processor(images, return\_tensors='pt')\["pixel\_values"\]\[0\].to(device)  
  
\# -2 is the original llava config  
vision\_feature\_layer = -2  
image\_features = vision\_tower(pixel\_values, output\_hidden\_states=True)  
selected\_image\_feature = image\_features.hidden\_states\[vision\_feature\_layer\]  
\# Using the default vision feature select strategy, drop first embeddings  
selected\_image\_feature = selected\_image\_feature\[:, 1:\]

该`vision_feature_select_strategy`参数决定如何从视觉主干中选择视觉特征进行进一步处理。它有两个选项：

*   `"default"`策略：在此模式下，CLS 标记会从视觉特征中移除。CLS 标记通常用作整个图像的摘要表示，但将其排除意味着只使用补丁嵌入（图像片段的表示）。此方法侧重于图像中的详细、局部信息。
*   `"full"`策略：这里使用了全套视觉特征，包括 CLS 标记。这意味着全局摘要（CLS 标记）和详细的补丁嵌入都会被考虑，从而提供图像的全面表示。

**步骤 4：**获得文本和图像嵌入后，我们需要将它们转换为相同的潜在空间。请注意，补丁数量（ ）是在步骤 3 中计算的，并且它沿维度 0 应用。您可以在本节末尾的完整脚本中`image_num_patches`找到定义过程。`image_num_patches`

**投影**

\# Step4: Project from image to language representation  
image\_features = multi\_modal\_projector(selected\_image\_feature)  
image\_features = torch.split(image\_features, image\_num\_patches, dim=0)

**步骤 5：**在此步骤中，我们需要重塑、取消填充并将每个 image\_feature 打包成包含所有视觉向量的单个 image\_features 张量，旨在为将处理后的图像特征与文本嵌入合并做好准备。

我们将从Transformer llava\_next github repo中借用两个预定义函数：`unpad_image`和`pack_image_features`。

*   `unpad_image`函数从图像张量中删除填充，以将其返回到原始纵横比。
*   `pack_image_features`函数通过重塑和打包成统一的张量结构来准备图像特征。输出包括打包的`image_features`张量和`feature_lens`，用于跟踪每幅图像的特征长度。

**包装图像功能**

\# Step5: Prepare image features for merging  
\# Reshape, unpad and then pack each image\_feature into a single image\_features tensor containing all visual vectors  
image\_features, feature\_lens = pack\_image\_features(  
                    image\_features,  
                    image\_sizes = \[image\_sizes\],  
                    image\_newline=None,  
                )

此步骤可确保视觉数据保持结构化且可供进一步合并。

**步骤 6：**现在我们需要合并文本和图像特征，并根据掩码填充嵌入：

我们借用了 LLaVA 官方 repo 中的函数`_merge_input_ids_with_image_features`，该函数根据文本和图像的各自位置填充最终的嵌入并确保对齐。以下是一个例子：

> _如果我们有 \['this', '<image>', 'is', 'a', 'trial'\]，我们需要在 \[0, 577, 578, 579, 580\] 处为文本建立索引副本，在 \[1:576\] 处为图像特征建立索引副本_

**合并文本和图像功能**

def \_merge\_input\_ids\_with\_image\_features(image\_features, feature\_lens, inputs\_embeds, input\_ids, attention\_mask, position\_ids=None, labels=None, image\_token\_index=None, ignore\_index=-100,):  
        image\_token\_index = 32000  
        ignore\_index = ignore\_index  
  
        with torch.no\_grad():  
            num\_images = feature\_lens.size(0)  
            num\_image\_features, embed\_dim = image\_features.shape  
            if feature\_lens.sum() != num\_image\_features:  
                raise ValueError(f"{feature\_lens=} / {feature\_lens.sum()} != {image\_features.shape=}")  
            batch\_size = input\_ids.shape\[0\]  
            \_left\_padding = torch.any(attention\_mask\[:, 0\] == 0)  
            \_right\_padding = torch.any(attention\_mask\[:, -1\] == 0)  
  
            left\_padding = True  
            if batch\_size > 1:  
                if \_left\_padding andnot \_right\_padding:  
                    left\_padding = True  
                elifnot \_left\_padding and \_right\_padding:  
                    left\_padding = False  
                elifnot \_left\_padding andnot \_right\_padding:  
                    left\_padding = True  
                else:  
                    \# invalid attention\_mask  
                    raise ValueError(f"both side of attention\_mask has zero, invalid. {attention\_mask}")  
              
            \# Whether to turn off right padding  
            \# 1. Create a mask to know where special image tokens are  
            special\_image\_token\_mask = input\_ids == image\_token\_index  
            num\_special\_image\_tokens = torch.sum(special\_image\_token\_mask, dim=-1)  
            \# Reserve for padding of num\_images  
            total\_num\_special\_image\_tokens = torch.sum(special\_image\_token\_mask)  
            if total\_num\_special\_image\_tokens != num\_images:  
                raise ValueError(  
                    f"Number of image tokens in input\_ids ({total\_num\_special\_image\_tokens}) different from num\_images ({num\_images})."  
                )  
            \# Compute the maximum embed dimension, max\_image\_feature\_lens is max\_feature\_lens per batch  
            feature\_lens = feature\_lens.to(input\_ids.device)  
            feature\_lens\_batch = feature\_lens.split(num\_special\_image\_tokens.tolist(), dim=0)  
            feature\_lens\_batch\_sum = torch.tensor(\[x.sum() for x in feature\_lens\_batch\], device=input\_ids.device)  
            embed\_sequence\_lengths = (  
                (attention\_mask == 1).long().sum(-1) - num\_special\_image\_tokens + feature\_lens\_batch\_sum  
            )  
            max\_embed\_dim = embed\_sequence\_lengths.max()  
            batch\_indices, non\_image\_indices = torch.where((input\_ids != image\_token\_index) & (attention\_mask == 1))  
            \# 2. Compute the positions where text should be written  
            special\_image\_token\_mask = special\_image\_token\_mask.long()  
            special\_image\_token\_mask\[special\_image\_token\_mask == 1\] = feature\_lens - 1  
            new\_token\_positions = torch.cumsum((special\_image\_token\_mask + 1), -1) - 1  
            if left\_padding:  
                new\_token\_positions += max\_embed\_dim - 1 - new\_token\_positions\[:, -1:\]  
  
            text\_to\_overwrite = new\_token\_positions\[batch\_indices, non\_image\_indices\]  
  
        \# 3. Create the full embedding, already padded to the maximum position  
        final\_embedding = torch.zeros(  
            batch\_size, max\_embed\_dim, embed\_dim, dtype=inputs\_embeds.dtype, device=inputs\_embeds.device  
        )  
        final\_attention\_mask = torch.zeros(  
            batch\_size, max\_embed\_dim, dtype=attention\_mask.dtype, device=inputs\_embeds.device  
        )  
        final\_input\_ids = torch.full(  
            (batch\_size, max\_embed\_dim), pad\_token\_id, dtype=input\_ids.dtype, device=inputs\_embeds.device  
        )  
        \# Double check: set the corresponding tensors into their correct target device.  
        target\_device = inputs\_embeds.device  
        batch\_indices, non\_image\_indices, text\_to\_overwrite = (  
            batch\_indices.to(target\_device),  
            non\_image\_indices.to(target\_device),  
            text\_to\_overwrite.to(target\_device),  
        )  
        attention\_mask = attention\_mask.to(target\_device)  
        input\_ids = input\_ids.to(target\_device)  
  
        \# 4. Fill the embeddings based on the mask.  
        final\_embedding\[batch\_indices, text\_to\_overwrite\] = inputs\_embeds\[batch\_indices, non\_image\_indices\]  
        final\_attention\_mask\[batch\_indices, text\_to\_overwrite\] = attention\_mask\[batch\_indices, non\_image\_indices\]  
        final\_input\_ids\[batch\_indices, text\_to\_overwrite\] = input\_ids\[batch\_indices, non\_image\_indices\]  
        final\_labels = None  
        if labels isnotNone:  
            labels = labels.to(target\_device)  
            final\_labels = torch.full\_like(final\_attention\_mask, ignore\_index).to(torch.long)  
            final\_labels\[batch\_indices, text\_to\_overwrite\] = labels\[batch\_indices, non\_image\_indices\]  
  
        \# 5. Fill the embeddings corresponding to the images. Anything that is not \`text\_positions\` needs filling (#29835)  
        with torch.no\_grad():  
            image\_to\_overwrite = torch.full(  
                (batch\_size, max\_embed\_dim), True, dtype=torch.bool, device=inputs\_embeds.device  
            )  
            image\_to\_overwrite\[batch\_indices, text\_to\_overwrite\] = False  
            embed\_indices = torch.arange(max\_embed\_dim).unsqueeze(0).to(target\_device)  
            embed\_indices = embed\_indices.expand(batch\_size, max\_embed\_dim)  
            embed\_seq\_lens = embed\_sequence\_lengths\[:, None\].to(target\_device)  
  
            if left\_padding:  
                \# exclude padding on the left  
                max\_embed\_dim = max\_embed\_dim.to(target\_device)  
                val = (max\_embed\_dim - embed\_indices) <= embed\_seq\_lens  
            else:  
                \# exclude padding on the right  
                val = embed\_indices < embed\_seq\_lens  
            image\_to\_overwrite &= val  
  
            if image\_to\_overwrite.sum() != num\_image\_features:  
                raise ValueError(  
                    f"{image\_to\_overwrite.sum()=} != {num\_image\_features=} The input provided to the model are wrong. "  
                    f"The number of image tokens is {torch.sum(special\_image\_token\_mask)} while"  
                    f" the number of image given to the model is {num\_images}. "  
                    f"This prevents correct indexing and breaks batch generation."  
                )  
        final\_embedding\[image\_to\_overwrite\] = image\_features.contiguous().reshape(-1, embed\_dim).to(target\_device)  
        final\_attention\_mask |= image\_to\_overwrite  
        position\_ids = (final\_attention\_mask.cumsum(-1) - 1).masked\_fill\_((final\_attention\_mask == 0), 1)  
  
        return final\_embedding, final\_attention\_mask, position\_ids, final\_labels, final\_input\_ids  
  
\# Step6: Merge the text and image features  
position\_ids = None  
inputs\_embeds, attention\_mask, position\_ids, labels, \_ = \_merge\_input\_ids\_with\_image\_features(  
                    image\_features,  
                    feature\_lens,  
                    inputs\_embeds,  
                    input\_ids,  
                    attention\_mask,  
                    position\_ids,  
                    labels=input\_ids,  
                )  

**步骤 7：**一旦我们有了最终的合并表示，我们就可以将其用作 LLM 的输入来执行最终的 QA 推理。

**LLM 推理**

\# Step7: Using language\_model to get the output  
past\_key\_values = None  
use\_cache = None  
output\_attentions = None  
output\_hidden\_states = None  
return\_dict = None  
max\_new\_tokens = 128  
with torch.no\_grad():  
    generated\_ids = \[\]  
    for \_ inrange(max\_new\_tokens):  
        outputs = language\_model(  
            attention\_mask=attention\_mask,  
            position\_ids=position\_ids,  
            past\_key\_values=past\_key\_values,  
            inputs\_embeds=inputs\_embeds,  
            use\_cache=use\_cache,  
            output\_attentions=output\_attentions,  
            output\_hidden\_states=output\_hidden\_states,  
            return\_dict=return\_dict,  
        )  
        logits = outputs\[0\]  
        next\_token\_logits = logits\[:, -1\]  
        index\_pred = torch.argmax(next\_token\_logits, -1)  
        generated\_ids.append(index\_pred.item())  
        inputs\_embeds = torch.concat(\[inputs\_embeds, language\_model.get\_input\_embeddings()(index\_pred).unsqueeze(0)\], 1)  
        attention\_mask = torch.concat(\[attention\_mask, torch.ones(1, device=attention\_mask.device).unsqueeze(0)\], 1)  
        position\_ids = torch.concat(\[position\_ids, torch.tensor(position\_ids\[:,-1\]+1, device=position\_ids.device).unsqueeze(0)\], 1)  
  
print(tokenizer.decode(generated\_ids))  

我们希望本详细教程能帮助读者更深入地了解 LLaVA 架构，并根据自己的应用做出必要的修改。对于皮肤科用户案例，我们将 LoRA 技术应用于 CLIP 和 LLM 中的所有线性层。在 2 个 A100 80G 卡上进行了微调，lora 设置“ `lora_r 32 --lora_alpha 64`”，我们的可训练参数保持在基础模型大小的 1% 以下。

RAG
===

介绍
--

我们探索了三种独特的 RAG：知识图谱 RAG、平面索引 RAG 和 HyDE RAG——每种类型都利用不同的方法进行检索和增强，以解决实际应用中的特定挑战。虽然所有方法都增强了模型的功能，但我们的结果表明，知识图谱 RAG 的表现优于 FAISS IndexFlat，特别是在提供上下文准确且医学上可靠的答案方面。

**知识图谱 RAG（KGRAG）**

> _知识图谱 RAG 的突出之处在于它采用知识图谱形式的结构化数据，其中实体和关系提供上下文化、相互关联的信息。它从知识图谱中检索相关节点和边，提供详细而精确的上下文，非常适合复杂的应用，例如医疗诊断或专家系统。通过利用结构化的领域特定知识，KGRAG 能够返回跨文档信息（与其他只能返回几个完整块的方法相比，KGRAG 可以从数百个块中提取基于已验证关系的相关三元组）。_

**平面指数 RAG**

> _平面索引 RAG 采用简单但有效的方法根据向量相似性检索数据点，通常利用 FAISS 等库来索引和检索嵌入。在这种方法中，会创建一个“平面”或非结构化索引，从而能够基于向量距离快速且可扩展地检索相似项目。平面索引 RAG 在低延迟检索至关重要且数据集相对简单的应用中特别有效，例如常见问题解答或产品推荐系统。我们的研究结果表明，FAISS IndexFlat 缺乏知识图谱方法所实现的一些细微的关系深度。_

**海德堡**

> _HyDE 的灵感来自论文“__无相关标签的精确零样本密集检索__”。它采用独特的方法，通过生成假设段落来增强检索。该模型创建潜在的答案或解释，将它们嵌入到向量空间中，并根据与给定查询的相关性检索它们。我们发现 HyDE RAG 在用户问题一般且简单的情况下特别有用，使用假设答案进行检索将从我们的数据库中返回更多相关块。_

建立数据库
-----

为了支持这两种 RAG 方法，我们收集了 700 多个与皮肤病学相关的术语，并通过从两个平台收集开放获取材料，构建了一个包含 8000 多篇文章的综合数据集：

*   _维基百科_：我们检索了每个医学术语的维基页面，以及通过搜索该医学术语找到的前 5 个相关维基页面。
*   _PubMed ：我们通过_E-utilities访问了每个关键词最相关的文章（具有 CC0、CC BY、CC BY-SA、CC BY-ND 许可证），这是从 NCBI（美国国家生物技术信息中心）收集数据的官方方法。

该数据集经过严格筛选，包含与皮肤病学相关的内容，是上述所有三种 RAG 方法的基础。

RAG 检索评估
--------

1.  _检索内容质量_

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyE8WxgVtprNS3laia2612KGScXuxPTtkDYvviaDIg9C0icLXFBCMLXKJGA/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyFtJHicwP6icatHwbibjT0qQAZmo4nkkUI0oASDeYh1r7O2v0zPSTibnsRQ/640?wx_fmt=png&from=appmsg)

  

例如，如果患者查询涉及“症状”，知识图谱不仅可以帮助模型检索相关病症（如湿疹或牛皮癣），还可以检索这些病症之间的关系，包括治疗方案和诊断途径。关系数据的这种深度使模型能够生成更接近皮肤科医生可能遵循的推理过程的响应，从而增加一定程度的背景信息，从而提高响应准确性。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyBvP84ZFGpG7LT33tlMSGK8DIokaicfbnOSqOnjrkzPLHRl0MK9BHxMQ/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJycrlL6tA4iaZpbhvT0rchibIibrxib4UsSTyvgc2u1POGwhiaGe9I8icHPbgw/640?wx_fmt=jpeg&from=appmsg)

  

FlatIndex 和 HYDE 方法通常会返回“牛皮癣”一词的一般介绍以及各种牛皮癣综合征的信息。这可能会引入额外的、不相关的信息，可能会导致 LLM 产生幻觉，因为 LLM 往往严重依赖于所提供的上下文。

_2\. 检索速度_

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyJ2WVQ51GvYJiaicBWRF62ZAtoFvo4EJEmf2l5FqlgnHBFu19rXibc0ibWw/640?wx_fmt=png&from=appmsg)

  

HyDE 要求 LLM 首先生成答案，然后将其用于检索，这大大增加了总体处理时间。同时，FAISS 库中的 FlatIndex 性能最佳，对整个管道的延迟最小。

_3\. 真实世界验证_

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyu9EPKRLInycdwut9icBnsU8PuVTFS6iakaWKFZArHRbGibA8fjqNXsw9Q/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJy453Uib6zEs6Gw398icS6eXf1yRraovicLM8ogkJhNJ6q5TOl4FG0Pg9Fg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyQ3BdcECtNk5TcZAmt9p8Irtc8CPGibBibNCvlVU34CkfqFMF4CUkCFsQ/640?wx_fmt=png&from=appmsg)

  

以上是 LLM 对“牛皮癣的症状是什么？”这个问题的回答示例，其中提供了 KGRAG、FlatIndex RAG 和 HyDE RAG 的不同背景。由于 KGRAG 检索的内容质量很高，KGRAG + LLM 提供了最准确的答案，有效减少了幻觉，并提供了高度相关和可靠的结果。

执业皮肤科医生评估了我们模型的输出，确认通过知识图谱 RAG 方法生成的响应与既定的皮肤病学实践密切相关。这一验证增强了该模型的临床可靠性，表明知识图谱 RAG 尤其为皮肤病学的医学 AI 应用提供了有效且可靠的解决方案。

ET-SoC-1 中的推理
=============

我们基于 Streamlit 软件包构建了网页，并在 Esperanto 的 ET-SoC-1 芯片上运行。上面的视频展示了患者咨询我们的皮肤病诊断 AI 的完整示例。

参考文献和其他资源
=========

1.  刘浩天等人，“视觉指令调整”。_神经信息处理系统进展_36 (2024)。
2.  Hu, Edward J. 等人。“Lora：大型语言模型的低秩适应。” _arXiv 预印本 arXiv:2106.09685_ (2021)。
3.  Gao, Luyu 等人。“无需相关标签的精确零样本密集检索。” _arXiv 预印本 arXiv:2212.10496_ (2022)。
4.  杜兹、马泰斯等人。 “费斯图书馆。” _arXiv 预印本 arXiv:2401.08281_ (2024)。
5.  SCIN数据集

  

Esperanto Technologies