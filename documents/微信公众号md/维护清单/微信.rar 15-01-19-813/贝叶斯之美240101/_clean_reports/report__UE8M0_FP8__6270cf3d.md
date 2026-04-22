# 删除报告：重磅深度_引爆国产算力芯片的UE8M0_FP8是什么_.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/贝叶斯之美240101/重磅深度_引爆国产算力芯片的UE8M0_FP8是什么_.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/贝叶斯之美240101/_clean_reports/report__UE8M0_FP8__6270cf3d.md

## 统计
- 原始行数: 280
- 正则后行数: 268
- 最终行数: 268
- 正则删除行数(估算): 12
- LLM二次删除行数: 0
- 最终删除行数(估算): 12
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRCzdCKoXVRicX8WVTrcaa2sCZW1NFGoWIeKXo8aiceqaARicsAagiaYGv5IkEkKibtMBicRatpFGJYABUg/0?wx_fmt=jpeg)
- 原创 BayesCrest BayesCrest [贝叶斯之美](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- UE8M0/FP8（MX）不是新概念，早在2023 年 OCP 就发布了 
- **Microscaling（MX）v1.0**（块大小 K=32、共享尺度 **UE8M0** 等），把“块级缩放 + 窄位宽浮点”写成了行业规范。而到了2025 年，AI芯片之王NVIDIA 
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpRCzdCKoXVRicX8WVTrcaa2spyaJt8xcJyvB86VTwSm1Zaia5fBHMrX00fFyHNiaBib0RCzN5AHJCdfiaw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpRCzdCKoXVRicX8WVTrcaa2s8knyndh2jFfRz5KEqr4iawWsI2mg1Kic383VPf3uJhtaWtElhCxvawNA/640?wx_fmt=png&from=appmsg)
- 一个 MX 格式由：**块大小 K**、**每块共享的缩放因子 X**、**块内元素的数据类型**共同指定。K=32（适用于所有 MX 类型）。**X 的类型是 UE8M0**（8 位指数、无尾数、无符号），表示 NaN 或 **2 的幂**（范围 2^(−127) 到 2^127）。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpRCzdCKoXVRicX8WVTrcaa2s9YR2Ioh6zXlvHQBcDYkyGkJ4MZJkGkap1MxRibk5DTUcMVIjOlKaGIA/640?wx_fmt=png&from=appmsg)
- *   MXFP4：E2M1（~4× 吞吐）。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpRCzdCKoXVRicX8WVTrcaa2sVFcO5ega64Tq0n5717RLXzFNH8053E4IQ2ChcVzN3qMXzGPjxkxTSg/640?wx_fmt=png&from=appmsg)
- **框架 dtype 与编译工具支持未完全成熟**：PyTorch 核心层面对 MX 的基础类型（比如 E8M0、FP4）仍在推进中；Triton 也有“如何在语言里暴露 MX/转置模式”的开放问题。**没有一线框架的原生一等支持，通用性就会打折。**  

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRCzdCKoXVRicX8WVTrcaa2sCZW1NFGoWIeKXo8aiceqaARicsAagiaYGv5IkEkKibtMBicRatpFGJYABUg/0?wx_fmt=jpeg)
- 原创 BayesCrest BayesCrest [贝叶斯之美](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- UE8M0/FP8（MX）不是新概念，早在2023 年 OCP 就发布了 
- **Microscaling（MX）v1.0**（块大小 K=32、共享尺度 **UE8M0** 等），把“块级缩放 + 窄位宽浮点”写成了行业规范。而到了2025 年，AI芯片之王NVIDIA 
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpRCzdCKoXVRicX8WVTrcaa2spyaJt8xcJyvB86VTwSm1Zaia5fBHMrX00fFyHNiaBib0RCzN5AHJCdfiaw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpRCzdCKoXVRicX8WVTrcaa2s8knyndh2jFfRz5KEqr4iawWsI2mg1Kic383VPf3uJhtaWtElhCxvawNA/640?wx_fmt=png&from=appmsg)
- 一个 MX 格式由：**块大小 K**、**每块共享的缩放因子 X**、**块内元素的数据类型**共同指定。K=32（适用于所有 MX 类型）。**X 的类型是 UE8M0**（8 位指数、无尾数、无符号），表示 NaN 或 **2 的幂**（范围 2^(−127) 到 2^127）。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpRCzdCKoXVRicX8WVTrcaa2s9YR2Ioh6zXlvHQBcDYkyGkJ4MZJkGkap1MxRibk5DTUcMVIjOlKaGIA/640?wx_fmt=png&from=appmsg)
- *   MXFP4：E2M1（~4× 吞吐）。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpRCzdCKoXVRicX8WVTrcaa2sVFcO5ega64Tq0n5717RLXzFNH8053E4IQ2ChcVzN3qMXzGPjxkxTSg/640?wx_fmt=png&from=appmsg)
- **框架 dtype 与编译工具支持未完全成熟**：PyTorch 核心层面对 MX 的基础类型（比如 E8M0、FP4）仍在推进中；Triton 也有“如何在语言里暴露 MX/转置模式”的开放问题。**没有一线框架的原生一等支持，通用性就会打折。**  
