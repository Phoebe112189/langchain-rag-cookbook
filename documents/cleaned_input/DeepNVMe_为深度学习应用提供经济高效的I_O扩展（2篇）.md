---
eid: 1b91cdc241a95cff916f3559127d8a11a5753a34
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
DeepNVMe：为深度学习应用提供经济高效的I/O扩展（2篇）


来源：https://pytorch.org/blog/deepnvme-affordable-i-o-scaling-for-deep-learning-applications/

**引言**

我们在2024年夏天推出了DeepNVMe，作为一套旨在解决深度学习(DL)中I/O瓶颈的优化方案。DeepNVMe利用包括本地NVMe SSD、NVIDIA Magnum IO™ GPUDirect® Storage (GDS)和Linux异步I/O (AIO)在内的存储创新，为I/O受限的DL工作负载带来了显著的速度提升。

在本次更新中，我们很高兴地宣布DeepNVMe在多个方面取得了改进：

(i)将应用覆盖范围扩展到FastPersist模型检查点保存和SGLang推理；

(ii)通过从PCIe Gen4升级到Gen5 NVMe SSD来扩展I/O性能；

(iii)将可用性扩展到纯CPU环境、基于偏移量的I/O操作和tensor数据类型转换。

本文中报告的结果可在DeepSpeed >= 0.17.1版本中获得。

**评估环境**

我们的实验在Azure ND-H200-v5虚拟机上进行。关键的软件配置总结在下表中。

**软件**

**版本**

Ubuntu

24.04.2

PyTorch

2.6.0

CUDA

12.6

SGLang

0.4.4.post4

**解决深度学习的I/O****瓶颈**

我们使用DeepNVMe开发了FastPersist和ZeRO-Inference，分别针对DL训练和推理中的I/O瓶颈。我们的实验使用单个虚拟机进行，在其中我们将可用的NVMe SSD组合成一个单一的RAID-0（即硬盘条带化）卷，以利用聚合的读写带宽。由于DeepNVMe可以使用CPU反弹缓冲区（又名AIO）或NVIDIA GPUDirect Storage（又名GDS）卸载Tensors，我们报告了这两种模式下的结果。

**FastPersist****：更快的模型检查点创建**

尽管将模型检查点保存到持久化存储在模型训练中至关重要，但由于现有方法的效率低下，它也是一个主要的瓶颈。我们开发了FastPersist来应对检查点保存的性能挑战。FastPersist通过三项关键技术使训练期间的检查点保存开销可以忽略不计：(i) DeepNVMe，(ii) 数据并行，以及 (iii) I/O与计算的重叠。

我们在此的目标是，通过单进程微基准测试（可在此处获取）来展示DeepNVMe在FastPersist中的影响，该测试将模型检查点状态从HBM序列化到本地NVMe。我们在实验中使用流行的PyTorch torch.save()作为基线，并将FastPersist集成到torch.save()中，以简化采用和性能比较。

**将PyTorch****模型更快地保存到本地NVMe****存储**

我们测量了将Phi-3-Mini检查点状态从HBM序列化到本地NVMe存储的吞吐量。结果总结在下图中。我们观察到，与基线相比，使用FastPersist的检查点保存速度显著加快。在8xGen5 NVMe的设置中，我们看到了超过20倍的速度提升。我们还观察到，与4xGen5相比，FastPersist的性能随着8xGen5增加的NVMe带宽而扩展。


FastPersist_显著加快了模型到本地NVMe__的检查点保存速度。_

**ZeRO-Inference****：普及生成式AI**

ZeRO-Inference是一项通过降低模型推理的GPU成本来普及对前沿模型访问的技术。ZeRO-Inference通过将模型权重卸载到DRAM和NVMe存储，使得在少至单个GPU上也能对大规模模型（数百亿参数）进行推理计算。ZeRO-Inference专为离线或面向吞吐量的推理场景设计。在本文中，我们分享关于ZeRO-Inference的两项更新。首先，我们将ZeRO-Inference集成到了SGLang中，这是一个前沿的模型服务框架。其次，我们观察到ZeRO-Inference的性能随着最新Azure SKU中更快的NVMe SSD而提升。

**通过ZeRO-Inference****集成普及SGLang**

SGLang是一个用于大型语言模型(LLM)和视觉语言模型(VLM)的前沿服务框架。我们将ZeRO-Inference集成到SGLang中，使预算有限的用户也能使用SGLang，并为现有SGLang用户提供了一个降低成本的方案。我们使用SGLang的离线基准测试工具，测量了在单个H200上通过NVMe卸载（若不卸载，LLAMA3-70B无法装入141GB的VRAM）生成LLAMA3-70B的吞吐量。实验配置为提示长度512，生成长度32，批处理大小128。我们在下图中总结了AIO和GDS卸载的结果。


ZeRO-Inference_通过NVMe__卸载改进SGLang__推理，以降低硬件成本。_

**使用更快的NVMe SSD****扩展HF Transformer****生成性能**

ZeRO-Inference通过高效地将模型卸载到DRAM或NVMe来增强HF Transformer的推理能力。我们之前在Azure NC\_A100\_v4虚拟机的单个GPU和四个Gen4 NVMe上评估了通过NVMe卸载的LLAMA-3-70B生成性能。我们测量了提示为512个token、输出为32个token、批处理大小为96时的生成速度。由于NVMe带宽是主要瓶颈，我们在提供Gen5 NVMe的Azure ND-H200-v5上重复了这些实验。下图中总结的结果显示，ZeRO-Inference利用增加的NVMe带宽提高了生成速度。例如，使用GDS时，生成速度从使用四个Gen4 NVMe的7 tokens/sec提高到使用四个Gen5 NVMe的17 tokens/sec，并进一步提高到使用八个Gen5 NVMe的26 tokens/sec。在不使用GDS的情况下，我们也观察到了类似的提升。这些结果表明，通过增加NVMe带宽，可以以成本效益高的方式提高ZeRO-Inference的性能。


ZeRO-Inference利用可用的NVMe带宽来扩展LLAMA-3-70B的生成性能。

**I/O****性能扩展**

我们使用ds\_io基准测试工具来证明DeepNVMe能够随可用NVMe带宽按比例扩展I/O性能。这使用户能够以适度的成本，通过使用更多或更快的NVMe SSD来加速I/O受限的DL应用。在我们的实验中，我们测量了在HBM和NVMe之间传输1GB数据所实现的读写带宽。我们评估了将NVMe从PCIe Gen4扩展到Gen5，以及从4个SSD横向扩展到8个SSD。这些SSD被组合成一个单一的RAID-0（硬盘条带化）卷。我们在下图中总结了结果，结果表明DeepNVMe在两个维度上都能扩展I/O性能。从4xGen4 SSD扩展到4xGen5 SSD，读取速度从10GB/sec提高到27GB/sec，写入速度从5GB/sec提高到11GB/sec。从4xGen5横向扩展到8xGen5，读取速度进一步提高到48GB/sec，写入速度提高到26GB/sec。


微基准测试表明DeepNVMe的I/O性能随可用NVMe带宽扩展

**拓宽可用性**

我们通过消除关于硬件环境和I/O操作的限制，增加了DeepNVMe的使用场景，具体如下所述。

**纯CPU****环境**

尽管GPU（及类似加速器）在DL领域占据主导地位，但CPU仍在重要的机器学习(ML)工作负载（如推荐系统）中使用。然而，DeepNVMe以前在纯CPU环境中无法使用。这是因为DeepNVMe依赖torch.pin\_memory()来处理页锁定的CPU tensor，而torch.pin\_memory()在CPU版本的torch中不起作用，如下所示。

    >>> import torch

我们通过添加分配（new\_cpu\_locked\_tensor()）和释放（free\_cpu\_locked\_tensor()）页锁定的CPU tensor的机制，使DeepNVMe在CPU环境中变得可用。下面的代码片段演示了如何分配一个锁页的CPU tensor (x)。

    >> import torch

基于偏移量的I/O**操作**

以前，DeepNVMe的功能仅限于读取或写入文件的全部内容。我们现在改进了DeepNVMe，使其能够从给定偏移量读取或写入用户指定的文件内容部分。具体来说，我们扩展了现有的读/写API，以接受用户指定的文件偏移量参数（默认值为0），如下所示：

    >> from deepspeed.ops.op_builder import AsyncIOBuilder

Tensor**数据类型转换**

在开发FastPersist时，我们需要以字节格式操作模型tensors（通常是浮点数据类型），以实现I/O操作的性能和便利性。然而，我们找不到一个零拷贝机制来将tensors从任意数据类型转换为字节数据类型（即torch.uint8），因此我们决定创建一个。该功能通过UtilsBuilder操作提供，如下例所示。在该示例中，我们将一个torch.bfloat16 tensor转换为torch.uint8。请注意，由于该功能的零拷贝特性，bf16\_tensor和byte\_tensor是别名。

    >>> import torch

总结

本文更新了我们持续开发DeepNVMe的进展，这是一种用于加速DL应用的I/O优化技术。我们宣布了DeepNVMe在多个方面的改进，包括应用覆盖范围、I/O性能扩展和可用性。


DeepNVMe介绍

来源：https://www.deepspeed.ai/tutorials/deepnvme/

本文将展示如何使用DeepNVMe在持久化存储与位于主机或设备内存中的tensors之间进行数据传输。DeepNVMe通过基于非易失性存储器表达（NVMe）固态硬盘（SSD）、Linux异步I/O（libaio）和NVIDIA Magnum IO™ GPUDirect® Storage（GDS）的强大优化，提升了深度学习（Deep Learning）应用中I/O操作的性能和效率。

要求

确保境已正确配置以使用DeepNVMe。首先，需要安装DeepSpeed版本 >= 0.15.0。接下来，确保DeepNVMe算子在DeepSpeed安装中可用。async\_io算子是任何DeepNVMe功能所必需的，而gds算子仅GDS功能需要。您可以通过检查ds\_report的输出来确认每个算子的可用性，检查其compatible状态是否为\[OKAY\]。以下是ds\_report输出的片段，确认了async\_io和gds算子均可用。


如果async\_io算子不可用，需要为Linux发行版安装相应的libaio库二进制文件。例如，Ubuntu用户需要运行apt install libaio-dev。通常，应仔细检查ds\_report的输出以获取有用的提示，例如：

    [WARNING]  async_io requires the dev libaio .so object and headers but these were not found.

要启用gds算子，需要参考相应的裸金属系统指南或Azure VMs指南来安装NVIDIA GDS。

创建DeepNVMe句柄

DeepNVMe功能可以通过两个抽象来访问：aio\_handle和gds\_handle。aio\_handle可用于主机和设备tensors，而gds\_handle仅适用于CUDA tensors，但效率更高。使用DeepNVMe的第一步是创建所需的句柄。aio\_handle需要async\_io算子，而gds\_handle则同时需要async\_io和gds算子。以下代码片段分别演示了aio\_handle和gds\_handle的创建。

    ### Create aio_handle

    ### Create gds_handle

为简单起见，以上示例演示了使用默认参数创建句柄。我们期望使用默认参数创建的句柄在大多数环境中都能提供良好的性能。不过，可以参考下文了解高级句柄创建。

使用DeepNVMe句柄

aio\_handle和gds\_handle为将tensors存储到文件或从文件加载tensors提供了相同的API。这些API的一个共同特点是，它们都接受一个tensor和一个文件路径作为所需I/O操作的参数。为获得最佳性能，应使用锁页（pinned）的设备或主机tensors进行I/O操作。为简洁起见，本文将使用aio\_handle进行说明，但请记住gds\_handle的工作方式类似。

可以在Python shell中通过对aio\_handle对象使用tab补全来查看可用的API。下面通过对h.使用tab补全进行了演示。

    >python

用于执行I/O操作的相关API是那些名称中带有pread和pwrite子字符串的API。为简洁起见，我们将重点关注文件写入API，即sync\_pwrite、async\_pwrite和pwrite。我们下面将只讨论sync\_pwrite和async\_pwrite，因为它们是pwrite的特化。

阻塞式文件写入

sync\_pwrite提供了标准的Python文件写入阻塞语义。下面的示例演示了如何使用sync\_pwrite将一个1GB的CUDA tensor存储到本地NVMe文件中。

    >>> import os

非阻塞式文件写入

DeepNVMe的一项重要优化是非阻塞I/O语义，它使Python线程能够将计算与I/O操作重叠。async\_pwrite为文件写入提供了非阻塞语义。Python线程稍后可以使用wait()与I/O操作同步。async\_write也可以用于提交多个连续的非阻塞I/O操作，之后可以使用单个wait()来等待所有操作完成。下面的示例演示了如何使用async\_pwrite将一个1GB的CUDA tensor存储到本地NVMe文件中。

    >>> import os

关于非阻塞I/O操作的警告：为避免数据竞争和损坏，必须谨慎使用.wait()来序列化源tensors的写入和目标tensors的读取。例如，在非阻塞文件写入期间对t进行以下更新是不安全的，可能会损坏/local\_nvme/test\_1GB.pt。

    >>> t=torch.empty(1024**3, dtype=torch.uint8).cuda()

类似的安全问题也适用于在没有.wait()同步的情况下读取非阻塞文件读取的目标tensor。

并行文件写入

DeepNVMe的一项重要优化是能够并行化单个I/O操作。此优化通过在构造DeepNVMe句柄时指定所需的并行度来启用。后续使用该句柄的I/O操作会根据请求的主机或设备线程数量自动并行化。I/O并行性可以与阻塞或非阻塞I/O API组合使用。下面的示例演示了使用async\_pwrite对文件写入进行4路并行。请注意，在句柄创建中使用了intra\_op\_parallelism参数来指定所需的并行度。

    >>> import os

锁页Tensors

DeepNVMe优化的一个关键部分是使用直接内存访问（DMA）进行I/O操作，这要求主机或设备tensor是锁页的。要锁定主机tensors，可以使用PyTorch或DeepSpeed Accelerators提供的机制。以下示例演示了将一个锁页的CPU tensor写入本地NVMe文件。

    >>> import os

另一方面，gds\_handle提供了new\_pinned\_device\_tensor()和pin\_device\_tensor()函数来锁定CUDA tensors。以下示例演示了将一个锁页的CUDA tensor写入本地NVMe文件。

    >>> import os

附录

高级句柄创建

使用DeepNVMe实现峰值I/O性能需要仔细配置句柄创建。特别是，aio\_handle和gds\_handle构造函数的参数对性能至关重要，因为它们决定了DeepNVMe与底层存储子系统（即libaio、GDS、PCIe和SSD）交互的效率。为方便起见，我们允许使用默认参数值创建句柄，这在大多数情况下会提供不错的性能。然而，要在您的环境中压榨出所有可用性能，可能需要调整构造函数参数，即block\_size、queue\_depth、single\_submit、overlap\_events和intra\_op\_parallelism。aio\_handle构造函数的参数和默认值如下所示：

    >>> from deepspeed.ops.op_builder import AsyncIOBuilder

性能调优

如前所述，为目标工作负载或环境实现DeepNVMe峰值性能需要使用优化配置的aio\_handle或gds\_handle句柄。为方便配置，我们提供了一个名为ds\_nvme\_tune的实用工具来自动发现最佳的DeepNVMe配置。ds\_nvme\_tune会自动探索用户指定或默认的配置空间，并推荐提供最佳读写性能的方案。以下是使用ds\_nvme\_tune来调优GPU内存和挂载在/local\_nvme上的本地NVMe SSD之间aio\_handle数据传输的示例。此示例使用了ds\_nvme\_tune的默认配置空间进行调优。

    $ ds_nvme_tune --nvme_dir /local_nvme --gpu

上述调优在一台Lambda工作站上执行，该工作站配备了两块NVIDIA A6000-48GB GPU、252GB的DRAM和一块峰值读写速度分别为5.6 GB/s和4.3 GB/s的CS3040 NVMe 2TB SDD。调优耗时约四分半钟。根据结果，通过使用如下配置的aio\_handle，可以预期实现3.69 GB/sec的读取和3.18 GB/sec的写入传输速度。

    >>> from deepspeed.ops.op_builder import AsyncIOBuilder

\`\`\`ds\_nvme\_tune\`的完整命令行选项可以通过常规的\`-h\`或\`--help\`获取。

    usage: ds_nvme_tune [-h] --nvme_dir NVME_DIR [NVME_DIR ...] [--sweep_config SWEEP_CONFIG] [--no_read] [--no_write] [--io_size IO_SIZE] [--gpu] [--gds] [--flush_page_cache] [--log_dir LOG_DIR] [--loops LOOPS] [--verbose]

DeepNVMe API

为方便起见，我们提供了DeepNVMe API的列表和简要说明。

通用I/O APIs

以下函数用于aio\_handle和gds\_handle的I/O操作。

函数

描述

async\_pread

非阻塞地将文件读入tensor

sync\_pread

阻塞地将文件读入tensor

pread

带有阻塞和非阻塞选项的文件读取

async\_pwrite

非阻塞地从tensor写入文件

sync\_pwrite

阻塞地从tensor写入文件

pwrite

带有阻塞和非阻塞选项的文件写入

wait

等待非阻塞I/O操作完成

GDS特定APIs

以下函数仅适用于gds\_handle。

函数

描述

new\_pinned\_device\_tensor

分配并锁定一个设备tensor

free\_pinned\_device\_tensor

解锁并释放一个设备tensor

pin\_device\_tensor

锁定一个设备tensor

unpin\_device\_tensor

解锁一个设备tensor

句柄设置APIs

以下API可用于探测句柄配置。

函数

描述

get\_queue\_depth

返回队列深度设置

get\_single\_submit

返回single\_submit是否启用

get\_intra\_op\_parallelism

返回I/O并行度

get\_block\_size

返回I/O块大小设置

get\_overlap\_events

返回overlap\_event是否启用


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
