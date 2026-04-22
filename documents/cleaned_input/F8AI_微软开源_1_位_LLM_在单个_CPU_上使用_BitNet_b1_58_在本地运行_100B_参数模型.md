---
eid: b16f6db79e42
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:14'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJE7kDDOr10w5icM1UkLYmGgAibbibHz3QicCrMSQzjDvTzoRUeIe5yXYibRA/0?wx_fmt=jpeg)

微软开源 1 位 LLM：在单个 CPU 上使用 BitNet b1.58 在本地运行 100B 参数模型
=====================================================

伊萨克·卡马乌 伊萨克·卡马乌 [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJp96FZ8fUzcJkCWnhianhWoJiavFiciaSXy4W2gnb7FXtrY7ZWjibBAMTzbg/640?wx_fmt=jpeg&from=appmsg)

https://github.com/microsoft/BitNet

大型语言模型 (LLM) 已经改变了 AI 格局，但其庞大的规模也带来了同样巨大的计算成本。如果我们能够在不牺牲性能的情况下显著提高这些模型的效率，那会怎样？这正是研究人员通过 BitNet b1.58 实现的，开创了 1 位 LLM 时代。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJWQSfU1NdcpJLicffsEib4IBFg8QAQldSUBX7c3pibhBq9mtwCMvPh4Ntw/640?wx_fmt=png&from=appmsg)

在 Apple M2 上运行 BitNet b1.58 3B 模型的 bitnet.cpp 演示

在我们继续之前，如果你喜欢这个主题并且想要支持我：

1.  为我的文章鼓掌10 次；这会对我有帮助。👏
    
2.  在 Medium 上关注我，获取我的最新文章🫶
    

1 位法学硕士 (LLM) 的前景
=================

传统 LLM 使用 16 位浮点数 (FP16) 来存储其参数，这需要大量内存和计算资源。BitNet b1.58 采取了一种激进的方法：它将每个参数减少到只有三个可能的值：-1、0 或 1。这一简单的变化显著提高了效率，并在保持模型准确性的同时实现了高效的操作。

*   70B 参数模型的推理速度提高 4.1 倍
    
*   内存消耗减少高达7.16 倍
    
*   矩阵乘法能耗降低 71.4 倍
    
*   批量更大，吞吐量提高 8.9 倍
    

最好的部分是什么？这些效率的提高几乎不会影响性能。从 3B 参数开始，BitNet b1.58 在各种基准测试中达到或超过了传统 LLM 的准确度。

分解 BitNet b1.58 中的量化
====================

BitNet b1.58 中的量化过程旨在将模型权重减少为三元值 −1,0,1，从而实现显著的计算和内存效率，而不会大幅牺牲准确性。以下是该过程的简化说明：

1.量化函数
------

量化函数是权重从全精度转换为三元值的关键。它分为两个主要步骤：

A. 缩放权重：权重矩阵W按其平均绝对值缩放，表示为γ。这可确保所有权重都相对于矩阵的大小进行归一化。缩放因子γ使用以下公式计算：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJHqXskIFoVQV48gIjswe3MjvicMT6WMkloOGUBhnhribYQFibIXsiarQ9RA/640?wx_fmt=png&from=appmsg)

这里，n和m是权重矩阵的维度，所有权重的绝对值之和给出了一个缩放因子，该缩放因子表示权重的平均大小。这种缩放使权重值更加均匀，也更容易量化。

B. 四舍五入和截断：缩放后，每个权重四舍五入为集合 {-1, 0, 1} 中的最接近整数值。此操作使用名为 的函数执行`RoundClip`，该函数可确保结果值在此三元集内有界：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJvUZ5Ga9fkbdrTOkxXgHLcNYTia1OFLFmgNoiaFLwqs71N5xjSTT7fQFA/640?wx_fmt=png&from=appmsg)

这里，ϵ是为了数值稳定性而添加的一个小值。该`RoundClip`函数将缩放后的权重四舍五入为最接近的整数，然后确保该值介于 -1 和 1 之间：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJAdp0ib5ZoTeqIhAxezAQko4VJjWWQFVGt979hByA01PSV9NfJTAsTag/640?wx_fmt=png&from=appmsg)

量化过程的示例：
--------

假设我们有一个权重矩阵：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJWhXGkuPvQOyQdDxz3zfFn5d6xXibFo5cVas6kFhxgJAP4kooZib3PtIg/640?wx_fmt=png&from=appmsg)

首先，我们计算缩放因子（γ）：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJdjC0XrzkFa6x3rTLGJ0iayKlibc7WeQSDRMibzPalSDMvrbEp27JemkQg/640?wx_fmt=png&from=appmsg)

比例因子公式

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJamdgFHvlacMldnYMkk12U2D5NNBYA38aLzXmcznAtTn7sOhUbEamXg/640?wx_fmt=png&from=appmsg)

注意：绝对值（写为 |x|）表示数轴上某个数与零点之间的距离，无论该数是正数还是负数。可以将其视为测量某个数与零点之间的“距离”。

例如，|-0.7|：

*   \-0.7 表示数轴上零左边 0.7 个单位
    
*   绝对值给出的只是距离：0.7 个单位，因此：
    
*   |-0.7| = 0.7 （负数变为正数）
    
*   |0.5| = 0.5 （正数保持正数）
    
*   |0.1| = 0.1（正数保持正数）
    

因此：

γ = 1/4(0.3 + 0.7 + 0.5 + 0.1)

\= 0.4

其次：我们用γ缩放权重矩阵：
--------------

现在，我们通过将权重矩阵W中的每个元素除以γ来缩放它。这会使权重标准化。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJPa9YJpB7jJVjIa7V0liaT3kqQLuolFxWF2TF7pibvupxl47Bmw5wzKZw/640?wx_fmt=png&from=appmsg)

四舍五入和截断公式

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJIMu3XUWMfow8KZR9T5sVEcRhFjJkSlssJPKurFq65nk14ceeBHmRKQ/640?wx_fmt=png&from=appmsg)

我们将γ替换为 0.4

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJDc00Ve8x1RVOtwTH5oJgJibhpjSjZuhJpvwdh91FcluZV6aoaJwheTg/640?wx_fmt=png&from=appmsg)

将每个矩阵权重除以 0.4

因此缩放后的权重矩阵为：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJabUqLcGwMXl5BzUz04pZ7zg3nN60OH9FmHRlfqlEZEOb0rdcRGEphw/640?wx_fmt=png&from=appmsg)

第三，我们应用`RoundClip`函数：
---------------------

现在我们将该`RoundClip`函数应用于缩放矩阵的每个元素。该`RoundClip`函数的工作原理如下：

RoundClip(x,a,b)=max(a,min(b,round(x)))

*   首先，将值四舍五入为最接近的整数。
    
*   然后将结果限定在 -1 和 1 之间。
    

让我们逐个元素地看一下：

*   对于0.75，舍入结果为 1。由于 1 在 \[-1,1\] 范围内，我们保留原样。因此，RoundClip(0.75,-1,1)=1。
    
*   对于−1.75，舍入结果为 −2。由于 −2 超出范围 \[−1,1\]，我们将其限制为 −1。因此，RoundClip(−1.75,−1,1)=−1。
    
*   对于1.25，舍入结果为 1。由于 1 在 \[-1,1\] 范围内，我们保留原样。因此，RoundClip(1.25,-1,1)=1。
    
*   对于 0.25，舍入结果为 0。由于 0 在 \[−1,1\] 范围内，我们保留原样。因此，RoundClip(0.25,−1,1)=0。
    

最终量化矩阵：
-------

将函数应用到每个元素后`RoundClip`，量化的权重矩阵为：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJV8NETiaVfllw8cIuWfJLq8eEPTDVJx36thPoJejHzaPdvrbXvHQIyBg/640?wx_fmt=png&from=appmsg)

因此，矩阵：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJk6jnk9ibxBpiaVOCoUpl3weVncOaNtuqkHReJtHObI7WyTG5DqZx3RLQ/640?wx_fmt=png&from=appmsg)

被量化为：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJgt8yaVmicwXaj8MxkxLnhJT7iaz6Qp7Db525tCG5u8OwPDsabeibJH45B4OkgZXYtic7PJEQVmv84Aw/640?wx_fmt=png&from=appmsg)

概括：
===

*   我们根据原始权重矩阵的平均绝对值（γ）对其进行了缩放。
    
*   每个元素被四舍五入为最接近的整数并截断到范围\[-1,1\]，从而得到三元量化矩阵。
    

本地运行 1 位 LLM 的 bitnet.cpp 推理框架（例如 BitNet b1.58）：
------------------------------------------------

要求

python> =3.9   
cmake> =3.22   
clang> =18

克隆仓库：

git clone --recursive https://github.com/microsoft/BitNet.git  
cd BitNet

安装依赖项

#（推荐）创建一个新的 conda 环境  
conda create -n bitnet-cpp python=3.9   
conda activate bitnet-cpp   
  
pip install -r requirements.txt

生成项目Build the project

\# 从 Hugging Face 下载模型，并转换为量化的 gguf 格式，然后构建项目  
python setup\_env.py --hf-repo HF1BitLLM/Llama3-8B-1.58-100B-tokens -q i2\_s   
  
\# 或者手动下载模型，在本地路径下运行  
huggingface-cli download HF1BitLLM/Llama3-8B-1.58-100B-tokens --local-dir models/Llama3-8B-1.58-100B-tokens   
python setup\_env.py -md models/Llama3-8B-1.58-100B-tokens -q i2\_s

基本用法

\# 使用量化模型运行推理  
python run\_inference.py -m models/Llama3-8B-1.58-100B-tokens/ggml-model-i2\_s.gguf -p "Daniel went back to the garden. Mary travelled to the kitchen. Sandra journeyed to the kitchen. Sandra went to the hallway. John went to the bed. Mary went back to the garden. Where is Mary?\\nAnswer:" -n 6 -temp 0   
  
\# 输出：  
\# Daniel went back to the garden. Mary travelled to the kitchen. Sandra journeyed to the kitchen. Sandra went to the hallway. John went to the bed. Mary went back to the garden. Where is Mary?   
\# Answer: Mary is in the garden.

结论
==

BitNet b1.58 是高效 AI 的前沿，将 1 位精度模型引入主流使用。凭借优化的内核、减少的内存占用和显著的节能效果，BitNet 代表了可持续 AI 部署的未来。BitNet b1.58 奠定的技术基础（从高效量化到动态代码生成）使其能够跨各种硬件架构有效扩展。通过降低计算成本，它为在边缘设备或能源受限的环境中运行大规模 LLM 敞开了大门。