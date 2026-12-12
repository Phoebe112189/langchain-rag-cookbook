# 删除报告：从DeepSeek_V3到V3_2架构_稀疏注意力机制和强化学习更新__了解_DeepSeek_旗舰级开放权重模型的演变历程.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/从DeepSeek_V3到V3_2架构_稀疏注意力机制和强化学习更新__了解_DeepSeek_旗舰级开放权重模型的演变历程.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__DeepSeek_V3_V3_2_______DeepSeek__4e2c7a30.md

## 统计
- 原始行数: 494
- 正则后行数: 373
- 最终行数: 373
- 正则删除行数(估算): 26
- LLM二次删除行数: 0
- 最终删除行数(估算): 26
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2fM9ccicGKPPRS2zefS6XQ9lgTEEdYmIfA0jRaeibmdarsG47kQJS9ebQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq24oQAYjib05wI3MUngrU2UTZhz4IuKOIjY3LWv4gBiaqAe4Ewaq3YOYJw/640?wx_fmt=jpeg&from=appmsg)图1：DeepSeek V3.2与各厂商旗舰型号的基准测试对比。此图摘自DeepSeek V3.2报告，并附有注释。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2LUARQoQaXgAhYic8cibvTvo55koZTuWsC0MqzEDvia24JiaOwa3PPIg4rg/640?wx_fmt=jpeg&from=appmsg)图 2：DeepSeek V3/R1 架构（2024 年 12 月）。我们将在后面的章节中重新审视并讨论架构细节。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2afGF6Itf0UFB4P6viawNpa1TkqygpIAvynQYkPzpD6mR6juxSvWxQNQ/640?wx_fmt=jpeg&from=appmsg)图 3：DeepSeek 自去年以来发布的产品。主要型号以红色标出。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2l4ksa5nMHBKHxHsO9dzjqus6l6ysPebhgwmrBFeH5uicRJ79tPo9ynQ/640?wx_fmt=jpeg&from=appmsg)图 4：DeepSeek R1 训练流程概览。此图出自我的详细文章《理解推理LLM》。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2xjAjcA3IiaPBL1e64paSmEynBwZmiaF7tken2ehOtVF3jJbv2qtH9AJg/640?wx_fmt=jpeg&from=appmsg)图 5：今年发布的一些推理和混合模型的时间表。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq21ibib4tmv6ibFiaANKz9cNpy7gzasN7Bf7xnQzicmRBSYtuyB0CHvpJNoUA/640?wx_fmt=jpeg&from=appmsg)图 6：DeepSeek V3/R1 中的多头潜在注意力机制 (MLA)。（为简洁起见，未显示查询向量的压缩空间。）
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2GjANqfZBhleicqxDe547I5bia1eJxBdkWVvDJQcYAZrH3uvQcJX5xH4Q/640?wx_fmt=jpeg&from=appmsg)图 7：可验证任务的示例。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2SanNrd152hHxz5rGWTUa4y4yRR2k1ZJiavVp7jicns0b5TpTNQWTv5ibA/640?wx_fmt=jpeg&from=appmsg)图 8：_LLM 训练中强化学习设置的比较。传统的基于 PPO 的 RLHF 同时使用奖励模型（基于人类偏好训练）和评价模型（价值模型）来指导学习。GRPO 则消除了评价模型。基于 GRPO 的 RLVR 更进一步，移除了奖励模型，转而依赖于来自计算器或编译器等符号工具的可验证奖励。_
- > DeepSeek-V3.2-Exp 是一个实验性的稀疏注意力模型，它  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2au92D8UkYvLhgfyB8YfMHHZQiaoUYqX2leibIE9a6OtVaraqMOViauHQg/640?wx_fmt=jpeg&from=appmsg)图 9：在滑动窗口注意力机制中，当前查询标记不会关注所有先前的标记，而只会关注其中的一个子集。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2ic8WdvkyBh130w1Bw3XP2nU7D0wCdpp5nUZjMBtEtXtqic4MrSuicbIWw/640?wx_fmt=jpeg&from=appmsg)图 10：在 DSA 中，当前标记可以关注过去选定数量的标记（而不是像常规因果注意力那样关注所有标记）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2JgibkWHJaXeKe0q55ibuO1jWc8LzXmH2I6TKLGW9dZymcuQibKSiadN5Gw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2mJd8jMIoj1O8woglNwgMh6AqLFSEHmr3jHO1D67CpeOXq7KQSW4XjQ/640?wx_fmt=jpeg&from=appmsg)图 11：DeepSeek V3.2 稀疏注意力机制的可视化总结。
- > 
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2BmMG694sWcf8MmEA2rlDPiabut5L4Joo3gFT43hyqH2R0Dk6aic3tmMA/640?wx_fmt=jpeg&from=appmsg)图 12：通用数学证明生成器（LLM 1）和验证器（LLM 2）设置。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2gLll4NfUM4Vhl3dkPgTyUosqlcNEH5Nmkn46EAdsR9edoQJNTL8bUQ/640?wx_fmt=jpeg&from=appmsg)图 13：元验证器（LLM 3）检查验证器（LLM 2）是否正确验证生成器（LLM 1）。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2A5Yh8C1CyK0x4WpuUchibY0gdBTY8Zjxkh4yICAFdQ51nb3t7fF0EcQ/640?wx_fmt=jpeg&from=appmsg)图 14：一个经典的自改进迭代，其中我们使用相同的 LLM 来生成初始响应（输出 1）、评估（Eval）和改进后的答案（输出 2）。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2UTQzYrNCZYLkqsg3Eu6crS2BYBpmqLV8wSG4szqpFup8ZTlGpl8ytg/640?wx_fmt=jpeg&from=appmsg)图 15：使用单独的验证器 LLM（LLM 2）进行自改进。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2sfbkdwFVlKtCeU4QiavngnW4icLSibRlJPZgWTR8YZjN0HhGlBiay6XL4g/640?wx_fmt=jpeg&from=appmsg)图 16：额外的自改进迭代提高了准确率。此图出自DeepSeekMath V2 论文。Best@32 准确率多数投票法也称为“自洽性”，在我的著作《从零开始构建推理模型》的第四章中有详细介绍。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq24oQAYjib05wI3MUngrU2UTZhz4IuKOIjY3LWv4gBiaqAe4Ewaq3YOYJw/640?wx_fmt=jpeg&from=appmsg)图 17：DeepSeek V3.2 与各厂商旗舰型号的基准测试对比。此图摘自DeepSeek V3.2 报告，并附有注释。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2VZfyLIII9JNGp0Es8ibEjf5PWObq8NEC2njaBqbIkrVW5reIV2bu3Mg/640?wx_fmt=jpeg&from=appmsg)图 18：DeepSeek V3.2 架构。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2gr13lhqNAXzFmmk3aSQWGQL6fKcrur1Phw3cibvqBA7aXe086HukcvA/640?wx_fmt=jpeg&from=appmsg)图 19：得益于 DeepSeek 稀疏注意力机制 (DSA) 的推理成本节省。图摘自DeepSeek V3.2 报告。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq24FFgXIgw7RF4T7bMU6qewnKybdytR4BDY7wFk1GTicxJHXyAfOH5OUg/640?wx_fmt=jpeg&from=appmsg)图 20：“扩展思维”Speciale 模型实现了更高的准确率，但也生成了更多的标记。

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2fM9ccicGKPPRS2zefS6XQ9lgTEEdYmIfA0jRaeibmdarsG47kQJS9ebQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq24oQAYjib05wI3MUngrU2UTZhz4IuKOIjY3LWv4gBiaqAe4Ewaq3YOYJw/640?wx_fmt=jpeg&from=appmsg)图1：DeepSeek V3.2与各厂商旗舰型号的基准测试对比。此图摘自DeepSeek V3.2报告，并附有注释。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2LUARQoQaXgAhYic8cibvTvo55koZTuWsC0MqzEDvia24JiaOwa3PPIg4rg/640?wx_fmt=jpeg&from=appmsg)图 2：DeepSeek V3/R1 架构（2024 年 12 月）。我们将在后面的章节中重新审视并讨论架构细节。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2afGF6Itf0UFB4P6viawNpa1TkqygpIAvynQYkPzpD6mR6juxSvWxQNQ/640?wx_fmt=jpeg&from=appmsg)图 3：DeepSeek 自去年以来发布的产品。主要型号以红色标出。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2l4ksa5nMHBKHxHsO9dzjqus6l6ysPebhgwmrBFeH5uicRJ79tPo9ynQ/640?wx_fmt=jpeg&from=appmsg)图 4：DeepSeek R1 训练流程概览。此图出自我的详细文章《理解推理LLM》。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2xjAjcA3IiaPBL1e64paSmEynBwZmiaF7tken2ehOtVF3jJbv2qtH9AJg/640?wx_fmt=jpeg&from=appmsg)图 5：今年发布的一些推理和混合模型的时间表。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq21ibib4tmv6ibFiaANKz9cNpy7gzasN7Bf7xnQzicmRBSYtuyB0CHvpJNoUA/640?wx_fmt=jpeg&from=appmsg)图 6：DeepSeek V3/R1 中的多头潜在注意力机制 (MLA)。（为简洁起见，未显示查询向量的压缩空间。）
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2GjANqfZBhleicqxDe547I5bia1eJxBdkWVvDJQcYAZrH3uvQcJX5xH4Q/640?wx_fmt=jpeg&from=appmsg)图 7：可验证任务的示例。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2SanNrd152hHxz5rGWTUa4y4yRR2k1ZJiavVp7jicns0b5TpTNQWTv5ibA/640?wx_fmt=jpeg&from=appmsg)图 8：_LLM 训练中强化学习设置的比较。传统的基于 PPO 的 RLHF 同时使用奖励模型（基于人类偏好训练）和评价模型（价值模型）来指导学习。GRPO 则消除了评价模型。基于 GRPO 的 RLVR 更进一步，移除了奖励模型，转而依赖于来自计算器或编译器等符号工具的可验证奖励。_
- > DeepSeek-V3.2-Exp 是一个实验性的稀疏注意力模型，它  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2au92D8UkYvLhgfyB8YfMHHZQiaoUYqX2leibIE9a6OtVaraqMOViauHQg/640?wx_fmt=jpeg&from=appmsg)图 9：在滑动窗口注意力机制中，当前查询标记不会关注所有先前的标记，而只会关注其中的一个子集。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2ic8WdvkyBh130w1Bw3XP2nU7D0wCdpp5nUZjMBtEtXtqic4MrSuicbIWw/640?wx_fmt=jpeg&from=appmsg)图 10：在 DSA 中，当前标记可以关注过去选定数量的标记（而不是像常规因果注意力那样关注所有标记）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2JgibkWHJaXeKe0q55ibuO1jWc8LzXmH2I6TKLGW9dZymcuQibKSiadN5Gw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2mJd8jMIoj1O8woglNwgMh6AqLFSEHmr3jHO1D67CpeOXq7KQSW4XjQ/640?wx_fmt=jpeg&from=appmsg)图 11：DeepSeek V3.2 稀疏注意力机制的可视化总结。
- > 
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2BmMG694sWcf8MmEA2rlDPiabut5L4Joo3gFT43hyqH2R0Dk6aic3tmMA/640?wx_fmt=jpeg&from=appmsg)图 12：通用数学证明生成器（LLM 1）和验证器（LLM 2）设置。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2gLll4NfUM4Vhl3dkPgTyUosqlcNEH5Nmkn46EAdsR9edoQJNTL8bUQ/640?wx_fmt=jpeg&from=appmsg)图 13：元验证器（LLM 3）检查验证器（LLM 2）是否正确验证生成器（LLM 1）。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2A5Yh8C1CyK0x4WpuUchibY0gdBTY8Zjxkh4yICAFdQ51nb3t7fF0EcQ/640?wx_fmt=jpeg&from=appmsg)图 14：一个经典的自改进迭代，其中我们使用相同的 LLM 来生成初始响应（输出 1）、评估（Eval）和改进后的答案（输出 2）。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2UTQzYrNCZYLkqsg3Eu6crS2BYBpmqLV8wSG4szqpFup8ZTlGpl8ytg/640?wx_fmt=jpeg&from=appmsg)图 15：使用单独的验证器 LLM（LLM 2）进行自改进。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2sfbkdwFVlKtCeU4QiavngnW4icLSibRlJPZgWTR8YZjN0HhGlBiay6XL4g/640?wx_fmt=jpeg&from=appmsg)图 16：额外的自改进迭代提高了准确率。此图出自DeepSeekMath V2 论文。Best@32 准确率多数投票法也称为“自洽性”，在我的著作《从零开始构建推理模型》的第四章中有详细介绍。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq24oQAYjib05wI3MUngrU2UTZhz4IuKOIjY3LWv4gBiaqAe4Ewaq3YOYJw/640?wx_fmt=jpeg&from=appmsg)图 17：DeepSeek V3.2 与各厂商旗舰型号的基准测试对比。此图摘自DeepSeek V3.2 报告，并附有注释。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2VZfyLIII9JNGp0Es8ibEjf5PWObq8NEC2njaBqbIkrVW5reIV2bu3Mg/640?wx_fmt=jpeg&from=appmsg)图 18：DeepSeek V3.2 架构。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2gr13lhqNAXzFmmk3aSQWGQL6fKcrur1Phw3cibvqBA7aXe086HukcvA/640?wx_fmt=jpeg&from=appmsg)图 19：得益于 DeepSeek 稀疏注意力机制 (DSA) 的推理成本节省。图摘自DeepSeek V3.2 报告。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq24FFgXIgw7RF4T7bMU6qewnKybdytR4BDY7wFk1GTicxJHXyAfOH5OUg/640?wx_fmt=jpeg&from=appmsg)图 20：“扩展思维”Speciale 模型实现了更高的准确率，但也生成了更多的标记。
