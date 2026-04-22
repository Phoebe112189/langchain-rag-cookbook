# 删除报告：掌握大语言模型技术_推理优化.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101转载/掌握大语言模型技术_推理优化.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101转载/_clean_reports/report__doc__9b26ac94.md

## 统计
- 原始行数: 302
- 正则后行数: 279
- 最终行数: 279
- 正则删除行数(估算): 17
- LLM二次删除行数: 0
- 最终删除行数(估算): 17
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvheXkFYh5MtBNXbDlZ6ic7rpZrG0iakZr5QS8MQVzqHY0Hlpqq030b6CA/0?wx_fmt=jpeg)
- 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvfSmyq0pNdZic6gClZzVr9tZ11bBaCWRlnd8IlxDrST0gcfeXdJkx6WQ/640?wx_fmt=png&from=appmsg)图1：键值缓存机制示意图
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zv5ESwxeSj9EVwWcqR6FCibA38WXsA5WXLiaRTpoqVnocIhf7AJJ6bicqXg/640?wx_fmt=png&from=appmsg)图2：四路管道并行的示意图。来源：GPipe: Easy Scaling with Micro-Batch Pipeline Parallelism
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvO1k5TorxIS36QsicOjZ0MYhPvic1EfiaHDiaKicql6coBiaic59L6LxOic2VWA/640?wx_fmt=png&from=appmsg)图3：多层感知机（MLP）和自注意力层中的张量并行示意图。来源：Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvbVo6gic5Dx1Q41JiaPN1QYucMYPia0rSM5QC4gHWeKsZVMHv3sUOQaibrQ/640?wx_fmt=png&from=appmsg)图4：同时包含张量并行和序列并行的Transformer层示意图。来源：Reducing Activation Recomputation in Large Transformer Models
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvO50AQPYqeGib99H2yAW76mAxjrrftUeQqNo2ibN1NEvSjMDF7ZqVD3fQ/640?wx_fmt=png&from=appmsg)图5：缩放点积注意力（左）和多头注意力（右）的示意图，右图为多个SDPA头并行操作。来源：Attention Is All You Need
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvUbkvdC4AZN0od6NGibGVdicWib9NSENrDdSBz1JLZGGwCJPnzvubRAAKw/640?wx_fmt=png&from=appmsg)图6：不同注意力机制的对比。左：多头注意力有多个键-值头。右：多查询注意力有一个键-值头，减少内存需求。中：分组查询注意力有几个键-值头，平衡内存和模型质量。来源：GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zv714DFmic2WPa41ddWtD5Z5px5n6YLAZEklhoicDiazVNpbJToRibURkegA/640?wx_fmt=png&from=appmsg)图7：展示了内存层级和FlashAttention计算模式。来源：FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zv3XhnML12xG9t6bEaeOjibJma9yLBYyHHibH8l0icibhDQibLQygMNY2VgJA/640?wx_fmt=png&from=appmsg)图8：展示了由于过度配置和KV缓存管理不善导致的内存浪费和碎片化。来源：Efficient Memory Management for Large Language Model Serving with PagedAttention
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvIGbxqeF0CLA9KxgyHzN14vj45Yibr1YboJDbxV529cKIvGQGkCib3gEQ/640?wx_fmt=png&from=appmsg)图9：一种可能的量化方法前后的值分布
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvG78glQhfBOqKHAn2aXvv9Uia4DnIBZ4Pp25zc9zxOnEZRTFsZv5s78Q/640?wx_fmt=png&from=appmsg)图10：以压缩格式表示的稀疏矩阵，包括非零数据值及其对应的两个比特索引。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvGgsFDia5hpYmuFUwbKOUPXqb0sWszchqdYYYXVexfR7CrKhDam39Vhg/640?wx_fmt=png&from=appmsg)图11：使用蒸馏损失对教师和学生模型的logits进行知识蒸馏的通用框架。来源：Knowledge Distillation: A Survey
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvljVcvyxPsxfqLur19hjicJCBmLCqyz6SBZZQseqnHjetkZ5aPxD8zpQ/640?wx_fmt=png&from=appmsg)图12：推测性推理的示例。来源：Blockwise Parallel Decoding for Deep Autoregressive Models
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvheXkFYh5MtBNXbDlZ6ic7rpZrG0iakZr5QS8MQVzqHY0Hlpqq030b6CA/0?wx_fmt=jpeg)
- 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvfSmyq0pNdZic6gClZzVr9tZ11bBaCWRlnd8IlxDrST0gcfeXdJkx6WQ/640?wx_fmt=png&from=appmsg)图1：键值缓存机制示意图
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zv5ESwxeSj9EVwWcqR6FCibA38WXsA5WXLiaRTpoqVnocIhf7AJJ6bicqXg/640?wx_fmt=png&from=appmsg)图2：四路管道并行的示意图。来源：GPipe: Easy Scaling with Micro-Batch Pipeline Parallelism
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvO1k5TorxIS36QsicOjZ0MYhPvic1EfiaHDiaKicql6coBiaic59L6LxOic2VWA/640?wx_fmt=png&from=appmsg)图3：多层感知机（MLP）和自注意力层中的张量并行示意图。来源：Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvbVo6gic5Dx1Q41JiaPN1QYucMYPia0rSM5QC4gHWeKsZVMHv3sUOQaibrQ/640?wx_fmt=png&from=appmsg)图4：同时包含张量并行和序列并行的Transformer层示意图。来源：Reducing Activation Recomputation in Large Transformer Models
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvO50AQPYqeGib99H2yAW76mAxjrrftUeQqNo2ibN1NEvSjMDF7ZqVD3fQ/640?wx_fmt=png&from=appmsg)图5：缩放点积注意力（左）和多头注意力（右）的示意图，右图为多个SDPA头并行操作。来源：Attention Is All You Need
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvUbkvdC4AZN0od6NGibGVdicWib9NSENrDdSBz1JLZGGwCJPnzvubRAAKw/640?wx_fmt=png&from=appmsg)图6：不同注意力机制的对比。左：多头注意力有多个键-值头。右：多查询注意力有一个键-值头，减少内存需求。中：分组查询注意力有几个键-值头，平衡内存和模型质量。来源：GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zv714DFmic2WPa41ddWtD5Z5px5n6YLAZEklhoicDiazVNpbJToRibURkegA/640?wx_fmt=png&from=appmsg)图7：展示了内存层级和FlashAttention计算模式。来源：FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zv3XhnML12xG9t6bEaeOjibJma9yLBYyHHibH8l0icibhDQibLQygMNY2VgJA/640?wx_fmt=png&from=appmsg)图8：展示了由于过度配置和KV缓存管理不善导致的内存浪费和碎片化。来源：Efficient Memory Management for Large Language Model Serving with PagedAttention
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvIGbxqeF0CLA9KxgyHzN14vj45Yibr1YboJDbxV529cKIvGQGkCib3gEQ/640?wx_fmt=png&from=appmsg)图9：一种可能的量化方法前后的值分布
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvG78glQhfBOqKHAn2aXvv9Uia4DnIBZ4Pp25zc9zxOnEZRTFsZv5s78Q/640?wx_fmt=png&from=appmsg)图10：以压缩格式表示的稀疏矩阵，包括非零数据值及其对应的两个比特索引。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvGgsFDia5hpYmuFUwbKOUPXqb0sWszchqdYYYXVexfR7CrKhDam39Vhg/640?wx_fmt=png&from=appmsg)图11：使用蒸馏损失对教师和学生模型的logits进行知识蒸馏的通用框架。来源：Knowledge Distillation: A Survey
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8tuDhwwYm73wHiaHWYUk5zvljVcvyxPsxfqLur19hjicJCBmLCqyz6SBZZQseqnHjetkZ5aPxD8zpQ/640?wx_fmt=png&from=appmsg)图12：推测性推理的示例。来源：Blockwise Parallel Decoding for Deep Autoregressive Models
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
