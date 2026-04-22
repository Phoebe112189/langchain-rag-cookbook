---
eid: fbc1a7c956ff
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:NVLink
- core:NVSwitch
- asic:Broadcom
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:17'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJKgVoc01xMdgtLzR5aS9icFLBnwq6zlZA90LTbs5vKwT1GmAsN6lH3vfGicHib0kRicvcb5Jq8eKHotA/0?wx_fmt=jpeg)

AI 网络初创公司Upscale获得2亿美元融资，旨在挑战英伟达的 NVSwitch —— 计划于今年晚些时候将SkyHammer芯片应用于UALink交换机
===============================================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJKgVoc01xMdgtLzR5aS9icFCBsrpSux0Liaov46tmTQfXT6VichqRgxroVcJtfgcKYb4rlMvJl81biaA/640?wx_fmt=jpeg&from=appmsg)

AI 网络初创公司 Upscale AI 周三宣布，已完成 2 亿美元的 A 轮融资，旨在挑战英伟达在机架级 AI 系统交换机领域的统治地位，与思科和 AMD 等公司展开竞争。

Upscale 成立于去年，获得了英特尔、AMD 和高通等公司的支持，正在开发一种新型的纵向扩展网络交换机，专门用于与英伟达 NVL72 机架中的 NVSwitch 芯片竞争。

NVLink 是英伟达开发的一种高速互连技术，用于将内存和计算资源从多个 GPU 中抽象出来，使它们看起来像一个单一的逻辑资源。

这项技术于2024年问世，此后，AMD和思科等公司一直在尝试开发替代方案。但他们迄今为止的努力，例如Ultra Accelerator Link（UALink）和Ethernet for Scale-Up AI Infrastructure（ESUN），仍不成熟。

AMD首批基于UALink的机架式系统将于今年晚些时候上市，但它们将通过以太网隧道传输该协议。能够与Nvidia的NVSwitch竞争的专用UALink交换机目前尚未问世。Upscale的目标是通过其SkyHammer定制ASIC芯片改变这一现状。

_Upscale AI 首席执行官 Barun Kar 告诉El Reg_：“我们不是在改造传统系统，而是在重新构想 AI 网络中规模的真正含义。”

“这种架构的核心本质上是为了扩展规模。它是专门为人工智能工作负载而设计的，不适用于其他任何用途。”

这家初创公司尚未准备好透露 SkyHammer 的技术细节，但表示将提供其首款芯片，该芯片将作为独立的 ASIC 用于超大规模集成，并作为集成式交换机和机架。

虽然我们没有足够的信息将这款芯片与 NVSwitch 6 或 Broadcom 的 Tomahawk 6 进行比较，但 Kar 告诉我们，它采用了基于内存语义的加载-存储网络架构，并将具有类似于 Nvidia Sharp 的集体通信加速功能。

该平台还将同时支持 UALink 和与其竞争的 ESUN 协议。

为了使整个系统能够大规模管理，Upscale 正在努力扩展对 SONiC 网络操作系统 (NOS) 的支持。SONiC 是一款开源 NOS，最初由微软开发，已被广泛部署，并深受超大规模客户的青睐。

目前，Upscale 主要专注于纵向扩展网络产品，但长期来看，计划将产品线扩展到更传统的横向扩展交换机。Kar 告诉我们，为此，公司仍在评估各种方案，并可能借助合作伙伴的第三方知识产权。

凭借 Tiger Global、Premji Invest 和 Xora Innovation 提供的额外 2 亿美元资金，Upscale目前正寻求扩大其工程、销售和运营团队，以期在今年晚些时候交付其首批 AI 网络产品。

“我们已经与超大规模数据中心运营商和GPU供应商建立了合作关系，他们已经验证了该架构。这部分工作已经完成。现在，这笔资金的重点是将创新转化为实际部署，”Kar说道。

theregister.com