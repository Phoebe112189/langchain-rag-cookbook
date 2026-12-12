# 删除报告：_论文_机器学习应用中的高性能计算系统I_O_360度调研.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_论文_机器学习应用中的高性能计算系统I_O_360度调研.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__I_O_360__ae2f055c.md

## 统计
- 原始行数: 342
- 正则后行数: 314
- 最终行数: 314
- 正则删除行数(估算): 19
- LLM二次删除行数: 0
- 最终删除行数(估算): 19
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWoWQTznobApFyUSJJiaxlzuUFHZP7t1Ous66ckjDogn4m4Gv1GhZAPNw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWhzrufPviaeAic5Tqbt6O7cVLNSDn9FTrPcFJ42mFDdYxQib2fXrCSPP9w/640?wx_fmt=png&from=appmsg)图1. 传统高性能计算I/O栈与演变中的机器学习高性能计算I/O栈的对比（改编自\[103\]）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWz721NbMJ2qXicUibGLjjCL90UzSXJkAZicGXKmudeeeusYhnwUtz0dvmw/640?wx_fmt=png&from=appmsg)表1. 调查中讨论的与I/O相关的主题。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibW1aEEDNMRrDU6RjAMnQtWricPwpTlc7pgMHjEib0K9tjAHTp65icyibDexw/640?wx_fmt=png&from=appmsg)图2. 机器学习生命周期中的数据管理分类：数据生成、数据集准备、训练和推理。在数据生成阶段，展示数据收集的不同方式及应用领域中使用的各种数据/文件模型。在数据集准备阶段，分类各种对数据进行的操作以提高其质量。在训练和推理阶段，分类常用的数据访问模式和I/O优化。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWfPmm2x8yG6o50s1stXhxu3A4HeBV46aF7RoRQxOHib4eUKsLEepwjRA/640?wx_fmt=png&from=appmsg)表2. 人工智能中常用文件格式的比较。部分解压属性指示文件格式库透明地执行解压操作，可能在启用或禁用后进行。（1 TFRecords使用protobuf进行读写，需要架构。2 .h5和.hdf5虽然常用，但HDF5允许任何文件扩展名。）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWgFsd1Ria5mmnoibpo4u6kVku8ibES0rYf8v3mYic0YhVzn25nP7YcofYQQ/640?wx_fmt=png&from=appmsg)表3. 不同机器学习数据集模态的比较
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWA3aGwMLDVWHIDIGWuAhx1ic2sRL6azwx3s0oBickibYwHwicUPyTz5QtvQ/640?wx_fmt=png&from=appmsg)图3. 图的左侧显示机器学习训练循环，其中数据集准备和训练运行𝑁次迭代，直到达到期望的准确性。图的右侧显示推理过程中经历的步骤。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWoQXW4p3T8mJGGO7h0h14w1omCYp8P9zocrl3ZtufCTXPNPWibEc0mxA/640?wx_fmt=png&from=appmsg)图4. 数据并行性，其中数据集被划分为𝑁个部分。每个部分被送入𝑁个进程进行模型训练。评估后，所有进程必须相互同步。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWia87IdI25V0UiabeYnLtHQE8pjibC1RCffDhwSHh16AZ3OOPjTYxzfzHg/640?wx_fmt=png&from=appmsg)图5. 模型并行性，其中模型被划分为𝑁个部分。经过训练和评估后，进程对同步。每个模型部分在每个训练epoch内都针对整个数据集进行训练。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWMQkK6gt8cT3U3B0dIY89Y4IkKpensRR5hexb1jhvZTdcpJQAIYzEaw/640?wx_fmt=png&from=appmsg)图6. 样本在文件中的常见组织方式的进程级访问
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWjQ3PNmfsYkyQh022VYWK9WoECNps0uh3JL6JHqbbfkOWibGxeGAdx5g/640?wx_fmt=png&from=appmsg)图7. 在Unet3d工作负载中DLIO TensorFlow读取的个体文件视图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibW8HGIXMZvn7BIADG8aTCbEgKx8RN3icNY86Bae76nsrLUOMpzodrhic0g/640?wx_fmt=png&from=appmsg)图8. 在Bert工作负载中DLIO TensorFlow读取的个体文件视图
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWSKvkEZFN7Ml1Thr4hAiaoCvDelcG2mictfwE1fC4yGmqXkokhX1smUibg/640?wx_fmt=png&from=appmsg)图9. 在BERT工作负载中，缩放至图8的第二个epoch的读取。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibW9y5FbKlegypfWhf2uc4cDdf5SticSn2p1mI80unuzGa8QezdTayOq3A/640?wx_fmt=png&from=appmsg)图10. 在BERT工作负载中，缩放至第二个epoch，其中批量大小加倍至96个样本。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWMNiaPeHMCmYFLpu14XhRgVMRhbiaicXRKeDptQqxfPkMQ2XMu8Ch1WWVQ/640?wx_fmt=png&from=appmsg)表4. 流行机器学习框架的I/O特性。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWoWQTznobApFyUSJJiaxlzuUFHZP7t1Ous66ckjDogn4m4Gv1GhZAPNw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWhzrufPviaeAic5Tqbt6O7cVLNSDn9FTrPcFJ42mFDdYxQib2fXrCSPP9w/640?wx_fmt=png&from=appmsg)图1. 传统高性能计算I/O栈与演变中的机器学习高性能计算I/O栈的对比（改编自\[103\]）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWz721NbMJ2qXicUibGLjjCL90UzSXJkAZicGXKmudeeeusYhnwUtz0dvmw/640?wx_fmt=png&from=appmsg)表1. 调查中讨论的与I/O相关的主题。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibW1aEEDNMRrDU6RjAMnQtWricPwpTlc7pgMHjEib0K9tjAHTp65icyibDexw/640?wx_fmt=png&from=appmsg)图2. 机器学习生命周期中的数据管理分类：数据生成、数据集准备、训练和推理。在数据生成阶段，展示数据收集的不同方式及应用领域中使用的各种数据/文件模型。在数据集准备阶段，分类各种对数据进行的操作以提高其质量。在训练和推理阶段，分类常用的数据访问模式和I/O优化。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWfPmm2x8yG6o50s1stXhxu3A4HeBV46aF7RoRQxOHib4eUKsLEepwjRA/640?wx_fmt=png&from=appmsg)表2. 人工智能中常用文件格式的比较。部分解压属性指示文件格式库透明地执行解压操作，可能在启用或禁用后进行。（1 TFRecords使用protobuf进行读写，需要架构。2 .h5和.hdf5虽然常用，但HDF5允许任何文件扩展名。）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWgFsd1Ria5mmnoibpo4u6kVku8ibES0rYf8v3mYic0YhVzn25nP7YcofYQQ/640?wx_fmt=png&from=appmsg)表3. 不同机器学习数据集模态的比较
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWA3aGwMLDVWHIDIGWuAhx1ic2sRL6azwx3s0oBickibYwHwicUPyTz5QtvQ/640?wx_fmt=png&from=appmsg)图3. 图的左侧显示机器学习训练循环，其中数据集准备和训练运行𝑁次迭代，直到达到期望的准确性。图的右侧显示推理过程中经历的步骤。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWoQXW4p3T8mJGGO7h0h14w1omCYp8P9zocrl3ZtufCTXPNPWibEc0mxA/640?wx_fmt=png&from=appmsg)图4. 数据并行性，其中数据集被划分为𝑁个部分。每个部分被送入𝑁个进程进行模型训练。评估后，所有进程必须相互同步。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWia87IdI25V0UiabeYnLtHQE8pjibC1RCffDhwSHh16AZ3OOPjTYxzfzHg/640?wx_fmt=png&from=appmsg)图5. 模型并行性，其中模型被划分为𝑁个部分。经过训练和评估后，进程对同步。每个模型部分在每个训练epoch内都针对整个数据集进行训练。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWMQkK6gt8cT3U3B0dIY89Y4IkKpensRR5hexb1jhvZTdcpJQAIYzEaw/640?wx_fmt=png&from=appmsg)图6. 样本在文件中的常见组织方式的进程级访问
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWjQ3PNmfsYkyQh022VYWK9WoECNps0uh3JL6JHqbbfkOWibGxeGAdx5g/640?wx_fmt=png&from=appmsg)图7. 在Unet3d工作负载中DLIO TensorFlow读取的个体文件视图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibW8HGIXMZvn7BIADG8aTCbEgKx8RN3icNY86Bae76nsrLUOMpzodrhic0g/640?wx_fmt=png&from=appmsg)图8. 在Bert工作负载中DLIO TensorFlow读取的个体文件视图
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWSKvkEZFN7Ml1Thr4hAiaoCvDelcG2mictfwE1fC4yGmqXkokhX1smUibg/640?wx_fmt=png&from=appmsg)图9. 在BERT工作负载中，缩放至图8的第二个epoch的读取。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibW9y5FbKlegypfWhf2uc4cDdf5SticSn2p1mI80unuzGa8QezdTayOq3A/640?wx_fmt=png&from=appmsg)图10. 在BERT工作负载中，缩放至第二个epoch，其中批量大小加倍至96个样本。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9RLJibut8qWxBTaFcsoMtibWMNiaPeHMCmYFLpu14XhRgVMRhbiaicXRKeDptQqxfPkMQ2XMu8Ch1WWVQ/640?wx_fmt=png&from=appmsg)表4. 流行机器学习框架的I/O特性。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
