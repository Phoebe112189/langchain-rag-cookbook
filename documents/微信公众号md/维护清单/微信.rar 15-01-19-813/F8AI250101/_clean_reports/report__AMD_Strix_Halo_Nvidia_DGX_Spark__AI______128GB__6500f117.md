# 删除报告：AMD_Strix_Halo对比Nvidia_DGX_Spark_哪款AI工作站更胜一筹____每个128GB_但性能却截然不同.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/AMD_Strix_Halo对比Nvidia_DGX_Spark_哪款AI工作站更胜一筹____每个128GB_但性能却截然不同.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__AMD_Strix_Halo_Nvidia_DGX_Spark__AI______128GB__6500f117.md

## 统计
- 原始行数: 459
- 正则后行数: 431
- 最终行数: 431
- 正则删除行数(估算): 19
- LLM二次删除行数: 0
- 最终删除行数(估算): 19
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8qAuapIhMp0DG2RhWBDVOUrMaZAmmLibmogVTr9mibHr6LDM96Y4VC8Kw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- 直到最近，这还需要高端的多GPU工作站，价格通常高达数万美元。随着Nvidia在10月份推出基于GB10核心的DGX Spark，这一现状得以改变。虽然性能远不及后者，但凭借128GB的显存，该系统本质上是一个内置的AI实验室，几乎可以运行任何AI工作负载。
- ![与 Spark 相比，HP Z2 Mini G1a 的体积要大得多，部分原因是其集成了电源和更大的散热解决方案。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8HlO2A5H0wtCXIG1BtpedC2CBqshZfBkibJEibNNJvzvjsdFXR8hia24PA/640?wx_fmt=jpeg&from=appmsg "与 Spark 相比，HP Z2 Mini G1a 的体积要大得多，部分原因是其集成了电源和更大的散热解决方案。")
- ![惠普的设计比Spark更容易维护，它的顶盖只需按一下按钮即可取下。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8FGdgTMwcAGjf7QicePtFwj59j5PfMeFPuib8k13ZQvDamIbMLc5mqXrg/640?wx_fmt=jpeg&from=appmsg "惠普的设计比Spark更容易维护，它的顶盖只需按一下按钮即可取下。")
- ![虽然 Spark 优先考虑高速网络连接，但 HP G1a 的 I/O 接口则显得平庸得多。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8Xe07jqQe0AyyOiabWv3u7zyYMicL1PIdll8hCetcJ2oNvZ3lfibH4fgKw/640?wx_fmt=jpeg&from=appmsg "虽然 Spark 优先考虑高速网络连接，但 HP G1a 的 I/O 接口则显得平庸得多。")
- 需要说明的是，这两款系统都不是各自芯片组中最便宜的选择。DGX Spark 的零售价为 3,999 美元，而惠普 Z2 Mini G1a 的配置价格目前约为 2,950 美元。
- 惠普、华硕和其他一些厂商都有Spark的OEM版本，1TB存储容量的起价约为3000美元。我们也见过售价略高于2000美元的128GB Strix Halo系统，不过内存短缺似乎推高了价格，而且你也会错过一些企业级功能，例如“Pro”版本芯片提供的远程管理或内存加密。
- 但由于该 GPU 基于 AMD 较旧的 RDNA 3.5 架构，因此它不支持 Spark 提供的低精度数据类型。 
- ![在单批次推理中，AMD 的 Strix Halo APU 在代币生成方面与 Spark 不分伯仲，但在首次生成代币的时间上远远落后。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8ia2UQsJLcn63RG0b0Q7qdjZdVuvglctJE49pZ7W93nlOH3qYamQY0Pg/640?wx_fmt=png&from=appmsg "在单批次推理中，AMD 的 Strix Halo APU 在代币生成方面与 Spark 不分伯仲，但在首次生成代币的时间上远远落后。")
- ![该图表绘制了不同批处理大小（1-64）下，总吞吐量（tok/s）与端到端延迟的关系。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8bVLpmXB6ftoUFwy63Z9T0WT203hqnQWNKRO9eibdt3oJqGx2VYfuTsg/640?wx_fmt=png&from=appmsg "该图表绘制了不同批处理大小（1-64）下，总吞吐量（tok/s）与端到端延迟的关系。")
- ![在全面微调方面，GB10 的表现远超 AMD 的 Strix Halo，但甚至不及上一代工作站显卡，例如 W7900 或 RTX 6000 Ada。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8cobGwDfK7A4C1pg2wA32g5ctUPTIKgTDicYNxmX6Gkf4mlgI69abhNQ/640?wx_fmt=png&from=appmsg "在全面微调方面，GB10 的表现远超 AMD 的 Strix Halo，但甚至不及上一代工作站显卡，例如 W7900 或 RTX 6000 Ada。")
- ![升级到更大的 70B 参数以及 GB10 更快的 GPU 使其在 QLoRA 微调方面更具优势。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8crlSSNGvq6Csqib7SGiaoRptFWSW1WswL0wEEicViaPYXJ4icBCElyMYANA/640?wx_fmt=png&from=appmsg "升级到更大的 70B 参数以及 GB10 更快的 GPU 使其在 QLoRA 微调方面更具优势。")
- ![如果您计划使用 ComfyUI 生成图像或视频，Nvidia GPU 仍然是您的最佳选择。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8Rml8F0d6DpSudexp1XgEBd7UbYpzic0e0ZwYrE71u3XACoUdky9Ua8w/640?wx_fmt=png&from=appmsg "如果您计划使用 ComfyUI 生成图像或视频，Nvidia GPU 仍然是您的最佳选择。")
- ![这里我们看到 Amuse 在 Strix Halo 中使用 XDNA 2 NPU，通过稳定扩散 3 生成图像。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8qYBFO6M1ZhrOGfKlgjq4x1v7F2peYbX1yaadicjpMFFMBmSn9PfEy2w/640?wx_fmt=jpeg&from=appmsg "这里我们看到 Amuse 在 Strix Halo 中使用 XDNA 2 NPU，通过稳定扩散 3 生成图像。")
- 在 NPU 上运行，Amuse 能够在短短一分多钟内用 20 个步骤生成 1,024 x 1,024 的图像，而在 GPU 上运行同样的测试则需要大约两倍的时间。 
- ![是的，DGX Spark 的确可以运行《孤岛危机》。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U885fDkYVNic8ylCBu1Yggaic2xDwdLOpElEow0Qj86FG1GektvJbnJGtw/640?wx_fmt=jpeg&from=appmsg "是的，DGX Spark 的确可以运行《孤岛危机》。")
- ![哪个系统更适合你，实际上取决于你对全人类人工智能的关注程度。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8pZSHmiat0v8hVAia3XM2IBvUfL9j4xNCbjF1WBicW5VQicCia3obgeZO0OA/640?wx_fmt=jpeg&from=appmsg "哪个系统更适合你，实际上取决于你对全人类人工智能的关注程度。")

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8qAuapIhMp0DG2RhWBDVOUrMaZAmmLibmogVTr9mibHr6LDM96Y4VC8Kw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- 直到最近，这还需要高端的多GPU工作站，价格通常高达数万美元。随着Nvidia在10月份推出基于GB10核心的DGX Spark，这一现状得以改变。虽然性能远不及后者，但凭借128GB的显存，该系统本质上是一个内置的AI实验室，几乎可以运行任何AI工作负载。
- ![与 Spark 相比，HP Z2 Mini G1a 的体积要大得多，部分原因是其集成了电源和更大的散热解决方案。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8HlO2A5H0wtCXIG1BtpedC2CBqshZfBkibJEibNNJvzvjsdFXR8hia24PA/640?wx_fmt=jpeg&from=appmsg "与 Spark 相比，HP Z2 Mini G1a 的体积要大得多，部分原因是其集成了电源和更大的散热解决方案。")
- ![惠普的设计比Spark更容易维护，它的顶盖只需按一下按钮即可取下。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8FGdgTMwcAGjf7QicePtFwj59j5PfMeFPuib8k13ZQvDamIbMLc5mqXrg/640?wx_fmt=jpeg&from=appmsg "惠普的设计比Spark更容易维护，它的顶盖只需按一下按钮即可取下。")
- ![虽然 Spark 优先考虑高速网络连接，但 HP G1a 的 I/O 接口则显得平庸得多。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8Xe07jqQe0AyyOiabWv3u7zyYMicL1PIdll8hCetcJ2oNvZ3lfibH4fgKw/640?wx_fmt=jpeg&from=appmsg "虽然 Spark 优先考虑高速网络连接，但 HP G1a 的 I/O 接口则显得平庸得多。")
- 需要说明的是，这两款系统都不是各自芯片组中最便宜的选择。DGX Spark 的零售价为 3,999 美元，而惠普 Z2 Mini G1a 的配置价格目前约为 2,950 美元。
- 惠普、华硕和其他一些厂商都有Spark的OEM版本，1TB存储容量的起价约为3000美元。我们也见过售价略高于2000美元的128GB Strix Halo系统，不过内存短缺似乎推高了价格，而且你也会错过一些企业级功能，例如“Pro”版本芯片提供的远程管理或内存加密。
- 但由于该 GPU 基于 AMD 较旧的 RDNA 3.5 架构，因此它不支持 Spark 提供的低精度数据类型。 
- ![在单批次推理中，AMD 的 Strix Halo APU 在代币生成方面与 Spark 不分伯仲，但在首次生成代币的时间上远远落后。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8ia2UQsJLcn63RG0b0Q7qdjZdVuvglctJE49pZ7W93nlOH3qYamQY0Pg/640?wx_fmt=png&from=appmsg "在单批次推理中，AMD 的 Strix Halo APU 在代币生成方面与 Spark 不分伯仲，但在首次生成代币的时间上远远落后。")
- ![该图表绘制了不同批处理大小（1-64）下，总吞吐量（tok/s）与端到端延迟的关系。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8bVLpmXB6ftoUFwy63Z9T0WT203hqnQWNKRO9eibdt3oJqGx2VYfuTsg/640?wx_fmt=png&from=appmsg "该图表绘制了不同批处理大小（1-64）下，总吞吐量（tok/s）与端到端延迟的关系。")
- ![在全面微调方面，GB10 的表现远超 AMD 的 Strix Halo，但甚至不及上一代工作站显卡，例如 W7900 或 RTX 6000 Ada。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8cobGwDfK7A4C1pg2wA32g5ctUPTIKgTDicYNxmX6Gkf4mlgI69abhNQ/640?wx_fmt=png&from=appmsg "在全面微调方面，GB10 的表现远超 AMD 的 Strix Halo，但甚至不及上一代工作站显卡，例如 W7900 或 RTX 6000 Ada。")
- ![升级到更大的 70B 参数以及 GB10 更快的 GPU 使其在 QLoRA 微调方面更具优势。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8crlSSNGvq6Csqib7SGiaoRptFWSW1WswL0wEEicViaPYXJ4icBCElyMYANA/640?wx_fmt=png&from=appmsg "升级到更大的 70B 参数以及 GB10 更快的 GPU 使其在 QLoRA 微调方面更具优势。")
- ![如果您计划使用 ComfyUI 生成图像或视频，Nvidia GPU 仍然是您的最佳选择。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8Rml8F0d6DpSudexp1XgEBd7UbYpzic0e0ZwYrE71u3XACoUdky9Ua8w/640?wx_fmt=png&from=appmsg "如果您计划使用 ComfyUI 生成图像或视频，Nvidia GPU 仍然是您的最佳选择。")
- ![这里我们看到 Amuse 在 Strix Halo 中使用 XDNA 2 NPU，通过稳定扩散 3 生成图像。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8qYBFO6M1ZhrOGfKlgjq4x1v7F2peYbX1yaadicjpMFFMBmSn9PfEy2w/640?wx_fmt=jpeg&from=appmsg "这里我们看到 Amuse 在 Strix Halo 中使用 XDNA 2 NPU，通过稳定扩散 3 生成图像。")
- 在 NPU 上运行，Amuse 能够在短短一分多钟内用 20 个步骤生成 1,024 x 1,024 的图像，而在 GPU 上运行同样的测试则需要大约两倍的时间。 
- ![是的，DGX Spark 的确可以运行《孤岛危机》。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U885fDkYVNic8ylCBu1Yggaic2xDwdLOpElEow0Qj86FG1GektvJbnJGtw/640?wx_fmt=jpeg&from=appmsg "是的，DGX Spark 的确可以运行《孤岛危机》。")
- ![哪个系统更适合你，实际上取决于你对全人类人工智能的关注程度。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8pZSHmiat0v8hVAia3XM2IBvUfL9j4xNCbjF1WBicW5VQicCia3obgeZO0OA/640?wx_fmt=jpeg&from=appmsg "哪个系统更适合你，实际上取决于你对全人类人工智能的关注程度。")
