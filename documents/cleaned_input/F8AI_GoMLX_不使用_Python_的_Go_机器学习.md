---
eid: ae73fcd105aa
is_stale: false
matched_chains:
- core:NVIDIA
- core:cuDNN
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:08'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIWC8rFG3OdoZ2IeGY0k6iaC36J3IozMbPH9Z07CSIuvfiaXiaCnAIupJEO5FW2L2icOytePsjN6Vvz5g/0?wx_fmt=jpeg)

GoMLX：不使用 Python 的 Go 机器学习
==========================

原创 a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

如何实现 ML 模型
----------

首先，我们来简单了解一下机器学习模型的底层实现方式\[1\]。模型通常用 Python 编写，使用 TensorFlow、JAX 或 PyTorch 等机器学习框架之一。该框架至少解决了开发人员的 2 个高层次问题：

*   描述模型架构的富有表现力的方式，包括训练的自动区分。
    
*   在常见硬件上有效实现计算原语：CPU、GPU 和 TPU。
    

在这两个问题之间，存在一种标准化的模型定义格式（或几种），可帮助多种工具互操作。虽然这绝不是唯一的解决方案\[2\]，但让我们看看OpenXLA 堆栈作为在不同硬件上运行模型的一种方式：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIWC8rFG3OdoZ2IeGY0k6iaCC03dic4203lG8zvMCoIBtMFEPtG3sDK5zlBZh4TZbF90ukD6uEMNhcg/640?wx_fmt=png&from=appmsg)

*   顶层是提供高级原语来定义 ML 模型的框架，并将它们转换为称为StableHLO的通用交换格式（其中“HLO”代表高级操作）。我在最右边添加了 gopher - 很快就会明白为什么。
    
*   底层是高效执行这些模型的硬件。
    
*   中间是 OpenXLA 系统，它包含两个主要组件：将 HLO 转换为硬件机器代码的 XLA 编译器，以及负责管理硬件设备、在主机 CPU 和这些设备之间移动数据（张量）、执行任务、分片等的_运行时_组件PJRT。
    

该图的底层隐藏着大量的复杂性。针对不同硬件的高效编译和代码生成 - 包括使用固定块和库（如 cuDNN）、运行时管理等。除非有非常非常好的理由，否则不应该尝试重新实现所有这些。最好的部分是_什么_？那里没有 Python - 这是 C 和 C++；Python 仅存在于上层 - 在高级 ML 框架中。

戈麦斯
---

GoMLX是一个相对较新的 Go 机器学习包，值得关注。GoMLX 是其中一个框架，正好位于上图中 Gopher 的位置\[3\]。这绝对是解决问题的正确方法。没有必要重新实现低级原语 - 适用于 TF 和 JAX 的任何东西也适用于 Go！谷歌、NVIDIA、英特尔和其他几家公司在这些系统上投入了大量资源，从这些努力中受益是个好主意。

在这篇文章中，我将展示上一篇文章中一些示例的重新实现，但不会用到 Python。但首先，先简单介绍一下 GoMLX 的作用。

如果您使用过流行的 Python ML 框架之一，那么您应该对 GoMLX 很熟悉。您可以构建一个代表模型的计算图 - 支持常用操作，并且足以实现从线性回归到尖端转换器的任何功能。由于 GoMLX 包装了 XLA，因此它可以访问 TF 和 JAX 使用的所有相同构建块（并且它添加了自己的更高级原语，类似于 Python 框架）。

GoMLX 支持自动微分，以创建训练中更新权重所需的后向传播操作。它还提供了许多用于训练和跟踪进度的助手，以及Jupyter 笔记本支持。

使用 GoMLX 为 CIFAR-10 数据集建立图像模型
-----------------------------

在上一篇文章中，我们使用 Python 中的 TF+Keras 构建了一个 CNN（卷积神经网络）模型，并在我们可以从 Go 控制的 sidecar 进程中运行了它的推理。

在这里，让我们用 Go 构建一个类似的模型，完全不使用 Python；我们将在之前使用的相同CIFAR-10 数据集上对其进行训练。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIWC8rFG3OdoZ2IeGY0k6iaC83JS79Mm3l39e7j24GL0ZXLibI5XSIN95bmSK6HrXPg7Sgm8jXqWEAQ/640?wx_fmt=png&from=appmsg)

此示例的完整代码在此处；它主要基于 GoMLX自己的示例，并进行了一些修改以简化和清晰。以下是定义模型图的代码：

func C10ConvModel(mlxctx \*mlxcontext.Context, spec any, inputs \[\]\*graph.Node) \[\]\*graph.Node {  
  batchedImages := inputs\[0\]  
  g := batchedImages.Graph()  
  dtype := batchedImages.DType()  
  batchSize := batchedImages.Shape().Dimensions\[0\]  
  logits := batchedImages  
  
  layerIdx := 0  
  nextCtx := func(name string) \*mlxcontext.Context {  
    newCtx := mlxctx.Inf("%03d\_%s", layerIdx, name)  
    layerIdx++  
    return newCtx  
  }  
  
  // Convolution / activation layers  
  logits = layers.Convolution(nextCtx("conv"), logits).Filters(32).KernelSize(3).PadSame().Done()  
  logits.AssertDims(batchSize, 32, 32, 32)  
  logits = activations.Relu(logits)  
  logits = layers.Convolution(nextCtx("conv"), logits).Filters(32).KernelSize(3).PadSame().Done()  
  logits = activations.Relu(logits)  
  logits = graph.MaxPool(logits).Window(2).Done()  
  logits = layers.DropoutNormalize(nextCtx("dropout"), logits, graph.Scalar(g, dtype, 0.3), true)  
  logits.AssertDims(batchSize, 16, 16, 32)  
  
  logits = layers.Convolution(nextCtx("conv"), logits).Filters(64).KernelSize(3).PadSame().Done()  
  logits.AssertDims(batchSize, 16, 16, 64)  
  logits = activations.Relu(logits)  
  logits = layers.Convolution(nextCtx("conv"), logits).Filters(64).KernelSize(3).PadSame().Done()  
  logits.AssertDims(batchSize, 16, 16, 64)  
  logits = activations.Relu(logits)  
  logits = graph.MaxPool(logits).Window(2).Done()  
  logits = layers.DropoutNormalize(nextCtx("dropout"), logits, graph.Scalar(g, dtype, 0.5), true)  
  logits.AssertDims(batchSize, 8, 8, 64)  
  
  logits = layers.Convolution(nextCtx("conv"), logits).Filters(128).KernelSize(3).PadSame().Done()  
  logits.AssertDims(batchSize, 8, 8, 128)  
  logits = activations.Relu(logits)  
  logits = layers.Convolution(nextCtx("conv"), logits).Filters(128).KernelSize(3).PadSame().Done()  
  logits.AssertDims(batchSize, 8, 8, 128)  
  logits = activations.Relu(logits)  
  logits = graph.MaxPool(logits).Window(2).Done()  
  logits = layers.DropoutNormalize(nextCtx("dropout"), logits, graph.Scalar(g, dtype, 0.5), true)  
  logits.AssertDims(batchSize, 4, 4, 128)  
  
  // Flatten logits, and apply dense layer  
  logits = graph.Reshape(logits, batchSize, -1)  
  logits = layers.Dense(nextCtx("dense"), logits, true, 128)  
  logits = activations.Relu(logits)  
  logits = layers.DropoutNormalize(nextCtx("dropout"), logits, graph.Scalar(g, dtype, 0.5), true)  
  numClasses := 10  
  logits = layers.Dense(nextCtx("dense"), logits, true, numClasses)  
  return \[\]\*graph.Node{logits}  
}

正如您所料，Go 代码更长、更明确（节点在构建器调用之间明确线程化，而不是神奇地累积）。不难想象在此基础上构建一个类似 Keras 的高级库。

以下是分类器（推理）的片段：

func main() {  
  flagCheckpoint := flag.String("checkpoint", "", "Directory to load checkpoint from")  
  flag.Parse()  
  
  mlxctx := mlxcontext.New()  
  backend := backends.New()  
  
  \_, err := checkpoints.Load(mlxctx).Dir(\*flagCheckpoint).Done()  
  if err != nil {  
    panic(err)  
  }  
  mlxctx = mlxctx.Reuse() // helps sanity check the loaded context  
  exec := mlxcontext.NewExec(backend, mlxctx.In("model"), func(mlxctx \*mlxcontext.Context, image \*graph.Node) \*graph.Node {  
    // Convert our image to a tensor with batch dimension of size 1, and pass  
    // it to the C10ConvModel graph.  
    image = graph.ExpandAxes(image, 0) // Create a batch dimension of size 1.  
    logits := cnnmodel.C10ConvModel(mlxctx, nil, \[\]\*graph.Node{image})\[0\]  
    // Take the class with highest logit value, then remove the batch dimension.  
    choice := graph.ArgMax(logits, -1, dtypes.Int32)  
    return graph.Reshape(choice)  
  })  
  
  // classify takes a 32x32 image and returns a Cifar-10 classification according  
  // to the models. Use C10Labels to convert the returned class to a string  
  // name. The returned class is from 0 to 9.  
  classify := func(img image.Image) int32 {  
    input := images.ToTensor(dtypes.Float32).Single(img)  
    outputs := exec.Call(input)  
    classID := tensors.ToScalar\[int32\](outputs\[0\])  
    return classID  
  }  
  
  // ...

  

现在，classify是一个函数，它获取一个image.Image并通过网络运行它，返回 CIFAR-10 标签列表中最可能的标签的索引。

示例中的README 文件解释了如何在 GPU 上本地运行它；该模型训练并成功运行，结果与我们之前在 Python 中训练的 TF+Keras 模型类似。

Gemma2 与 GoMLX
--------------

对于（更）复杂的例子，GoMLX 具有Gemma2 推理的完整实现。模型实现本身位于transformers 包中。如果您见过其他语言的 transformer 实现，它应该看起来相当熟悉。

该存储库中的官方示例展示了如何使用从 HuggingFace 下载的权重来运行它；因为我已经从 Kaggle 下载了 Gemma2 权重用于上一篇文章，所以这里有一个简单的改编：

var (  
  flagDataDir   = flag.String("data", "", "dir with converted weights")  
  flagVocabFile = flag.String("vocab", "", "tokenizer vocabulary file")  
)  
  
func main() {  
  flag.Parse()  
  ctx := context.New()  
  
  // Load model weights from the checkpoint downloaded from Kaggle.  
  err := kaggle.ReadConvertedWeights(ctx, \*flagDataDir)  
  if err != nil {  
    log.Fatal(err)  
  }  
  
  // Load tokenizer vocabulary.  
  vocab, err := sentencepiece.NewFromPath(\*flagVocabFile)  
  if err != nil {  
    log.Fatal(err)  
  }  
  
  // Create a Gemma sampler and start sampling tokens.  
  sampler, err := samplers.New(backends.New(), ctx, vocab, 256)  
  if err != nil {  
    log.Fatalf("%+v", err)  
  }  
  
  start := time.Now()  
  output, err := sampler.Sample(\[\]string{  
    "Are bees and wasps similar?",  
  })  
  if err != nil {  
    log.Fatalf("%+v", err)  
  }  
  fmt.Printf("\\tElapsed time: %s\\n", time.Since(start))  
  fmt.Printf("Generated text:\\n%s\\n", strings.Join(output, "\\n\\n"))  
}

完整的代码以及安装和设置说明在这里。

gomlx/gemma证明 GoMLX 具有足够先进的功能来运行真正的生产级开放 LLM，而无需使用 Python。

概括
--

上一篇文章讨论了通过最小 Python sidecar 进程将 ML 推理整合到 Go 项目中的一些选项。在这里，我们更进一步，在不使用 Python 的情况下在 Go 中实现 ML 推理。我们通过利用 GoMLX 来实现这一点，它本身依靠 XLA 和 PJRT 来完成繁重的工作。

如果我们将 TensorFlow 这样的框架剥离为它的层，GoMLX 会重用底层（这是大部分魔力所在），并用 Go 变体替换模型构建器库。

由于 GoMLX 仍然是一个相对较新的项目，因此目前用于生产用途可能有点风险。尽管如此，我发现这个方向非常有前景，并将饶有兴趣地关注该项目的发展。

代码
--

本文示例的完整代码位于GitHub 上。(https://github.com/eliben/code-for-blog/tree/main/2024/go-mlx)

* * *

\[1\]

这假设您了解神经网络图的基础知识、它们的训练等。如果不了解，请查看这篇文章和我在机器学习类别中的其他一些文章。

\[2\]

这可能是最常见的生产解决方案，而且几乎是访问 Google TPU 的唯一方法。

\[3\]

它通过包含 XLA 和 PJRT 的 Go 绑定来实现这一点；这些绑定被包装在用户的更高级别的 API 中。