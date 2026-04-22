---
eid: d2b86107693b
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- storage:GDDR6
- packaging:台积电
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJicLfAWbyU8C5RVBLed7siaXORib23DyW92ASclyZTWytp0cFVA9HNeNH8TZsbFYwLDWFLHBibicyk3yw/0?wx_fmt=jpeg)

中国凭借自主研发的6nm GPU迈向技术独立 —— 砺算7G106在综合基准测试中与RTX 4060匹敌
====================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![Lisuan Tech 的 7G105 和 7G106 GPU](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJicLfAWbyU8C5RVBLed7siaXDQK0tDHZjfw2jculuEf5ibiaia9hHkbIkAQc7mtRrqdyLRnRAmIBfvH8g/640?wx_fmt=other&from=appmsg)

（图片来源：Lisuan Tech/TechPowerUp）

据ITHome报道，中国正凭借砺算科技首款消费级和专业级显卡7G106和7G105，将国产GPU推向未知领域。

7G106 和 7G105 采用台积电 6nm N6 工艺制程，搭载公司自主研发的 TrueGPU 架构，旨在与英伟达和 AMD 的中端产品直接竞争。虽然游戏性能是其关注的重点，但 Lisuan 将这些芯片定位为适用于 AI、云渲染甚至元宇宙应用的多用途加速器。

面向消费者的 7G106 显卡配备 12 GB GDDR6 显存（192 位总线）、192 个纹理单元、96 个 ROP 单元，FP32 吞吐量高达 24 TFLOP/s。它配备四个 DisplayPort 1.4 输出，支持 DSC 1.2b 压缩，并支持DirectX 12（不支持光线追踪）、Vulkan 1.3、OpenGL 4.6 和 OpenCL 3.0。其单个 8 针 PCIe 接口也表明其 TDP 约为 225W。

另一方面，专业版 7G105 将内存容量翻倍至 24 GB，并支持 ECC，提供高达 192 GB/s 的像素填充率、384 GB/s 的纹理填充率以及相同的 24 TFLOP/s 计算能力上限。这两款显卡均支持硬件加速的 AV1 和 HEVC 解码，最高可达 8K60 帧/秒，并支持 HEVC 8K30 帧/秒和 AV1 4K30 帧/秒的编码能力。

Lisuan 7G106 和 7G105 规格
-----------------------

规格

Lisuan 7G106（游戏）

Lisuan 7G105（专业版/AI）

GPU架构

TrueGPU (G100)

TrueGPU (G100)

进程节点

台积电 N6（6nm DUV）

台积电 N6（6nm DUV）

计算性能

高达 24 TFLOP (FP32)，支持 INT8

高达 24 TFLOP (FP32)，支持 INT8

纹理单元（TMU）

192

192

光栅单元（ROP）

96

96

记忆

12 GB GDDR6

24 GB GDDR6（ECC）

内存总线

192位

192位

内存带宽

待定（取决于最终时钟）

待定（取决于最终时钟）

视频编码

AV1（4K @ 30 FPS）、HEVC（8K @ 30 FPS）

AV1（4K @ 30 FPS）、HEVC（8K @ 30 FPS）

视频解码

AV1 和 HEVC（最高 8K @ 60 FPS）

AV1 和 HEVC（最高 8K @ 60 FPS）

API 支持

DirectX 12、Vulkan 1.3、OpenGL 4.6、OpenCL 3.0

DirectX 12、Vulkan 1.3、OpenGL 4.6、OpenCL 3.0

PCIe接口

PCIe 4.0 x16

PCIe 4.0 x16

显示输出

4 × DisplayPort 1.4（DSC 1.2b，最高支持 8K60）

4 × DisplayPort 1.4（DSC 1.2b，最高支持 8K60）

电源连接器

1 × 8 针（最大隐含 225 W）

1 × 8 针（最大隐含 225 W）

vGPU / SR-IOV 支持

最多 16 个虚拟 GPU

最多 16 个虚拟 GPU

砺算与以往国产 GPU 的不同之处在于，它声称从零开始构建了 TrueGPU 架构，包括指令集、计算核心和软件堆栈。该公司宣称其拥有“智能多任务处理”功能，最多可并发 48 个任务，乱序三角形渲染可在某些场景下将效率提高 50%，以及双 FP32/INT32 指令发射。

它还采用了独特的矩阵内存布局，旨在将内存效率提高 40%，并具有动态负载平衡功能，可实时跨核心分配渲染和计算任务。Lisuan 甚至宣称其拥有专有的渲染质量优化系统 NRSS，旨在与 Nvidia DLSS 和 AMD FSR 相媲美。

基准测试结果喜忧参半，但前景光明。在综合测试中，7G106 在 3DMark Fire Strike 中得分 26800 分，在 Steel Nomad 中得分 2256 分，与 Nvidia 的RTX 4060在 Fire Strike 中的得分大致相当。在 Geekbench 6 OpenCL 测试中，它获得了 111290 分，比 RTX 4060 高出约 10%。

游戏演示同样引人注目：_《黑神话：悟空》_和_《武昌：羽翼未丰》_在 4K 高画质设置下均超过 70 FPS，而_《古墓丽影：暗影》_在类似条件下则超过 80 FPS。这些高调的游戏在尚处于起步阶段的 GPU 架构上运行，比原始性能数据更能体现平台的稳定性。

![7G106 和 7G105](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJicLfAWbyU8C5RVBLed7siaXIibDgHSTQVE7Bwst2GAa2r21waTx6PrpftpmoEJHFY4zf287LGu1BHw/640?wx_fmt=jpeg&from=appmsg)

（图片来源：砺算科技）

  

![7G106 和 7G105](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJicLfAWbyU8C5RVBLed7siaXicXjOJEhia2xapKPJ8KnXnowulSXXvC8icb6fTgHRHyxzSjQTKRfMccXA/640?wx_fmt=jpeg&from=appmsg)

（图片来源：砺算科技）

  

![7G106 和 7G105](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJicLfAWbyU8C5RVBLed7siaXiaLk8GCbVJVicyeuYl8dtyic7ZC5ibz08Sic9RB2qlWUzT5FobHrsNhOJTw/640?wx_fmt=jpeg&from=appmsg)

（图片来源：砺算科技）

  

![7G106 和 7G105](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJicLfAWbyU8C5RVBLed7siaXRGhcicnibQH7XicO4O7hGQPLuIGib2vKXzwNyDa6siciabl5Ksb19Z0IDtQA/640?wx_fmt=jpeg&from=appmsg)

（图片来源：砺算科技）

  

![7G106 和 7G105](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJicLfAWbyU8C5RVBLed7siaXXZhrP5hmNpic4yibl5h7SHL7ehuy1ticVYIaLhicqumoXNZvIOtSXQticsQ/640?wx_fmt=jpeg&from=appmsg)

（图片来源：砺算科技）

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJicLfAWbyU8C5RVBLed7siaXaETKP2k3Shkm6NY1A8G2TvaCWBMvUucwoeFbnp29dfROgicyPEFb7EQ/640?wx_fmt=png&from=appmsg)

（图片来源：砺算科技）

7G105 专业版主要面向 AI 和企业市场，支持最多 16 个容器的 SR-IOV 虚拟化。Lisuan 强调了其在云游戏、数字孪生、虚拟现实甚至机器人领域的应用。该公司声称，其 eXtreme 系列显卡已准备好处理 DeepSeek 和 Wenshengtu 等大型 AI 模型，从而将其应用范围扩展到传统 PC 游戏之外。

砺算的公告标志着中国国产GPU雄心迈入新阶段。尽管兆芯的集成解决方案和摩尔线程的早期独立GPU等以往产品难以打入主流市场，但砺算的6纳米设计代表着其为缩小与全球厂商差距而做出的大胆尝试。如果其宣称的架构独立性和性能对等性在独立测试中得到证实，这可能是中国GPU制造商首次在独立GPU领域真正与AMD和英伟达展开竞争。

Lisuan 7G106 和 7G105 预计将于 2025 年 9 月开始量产，此前已于 8 月开始提供样品。价格和最终主频尚未公布。尽管如此，Lisuan 的国内优先战略可能会使这些显卡成为中国游戏玩家和企业应对成本上涨和出口限制的可行替代方案。

tomshardware.com