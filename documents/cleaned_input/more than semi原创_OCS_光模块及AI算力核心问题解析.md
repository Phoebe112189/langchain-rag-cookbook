---
eid: 962bd8ebf916
is_stale: false
matched_chains:
- core:英伟达
- optical:800G
- optical:光模块
- optical:LPO
- asic:TPU
priority: 8
research_type: T2
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:52'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1e9JcCXIs5XZB7nVsaVODljYIUTAImBibS2moXOdZfEEJiaQNqPCq5E5UYnaGbILeTt40RpSibLGR9BJg/0?wx_fmt=jpeg)

OCS、光模块及AI算力核心问题解析
==================

原创 Nico Nico [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

整理了OCS、硅光、光模块等关键技术的市场现状、适用场景，以及谷歌、英伟达等头部企业的技术布局。
================================================

一、谷歌 vs 英伟达
-----------

先看谷歌，它在TPU架构训练集群的光模块及交换机运用上，有几个很明确的特点。

第一是柜内连接介质从电向光迁移，目前柜内16块主板间64颗芯片互联用的是680根AEC线缆，预计2025年AOC出货占比会达到15%-30%（处于试运行阶段），到2027年就会大规模替换AEC，采用AOC+LPO的方式，核心是解决成本及技术泄露问题。

第二是前端TPU端口的互联设计，TPU的16个网口中，有6个200G端口与三组OCS交换机群形成冗余环，这是一种容错机制；另外6个端口连接柜内2台800G交换机，这些交换机有128个800G端口，16块主板用掉96个后，剩下的32个用于跨pod连接。

第三是数据中心内部及互联的光模块替代趋势，数据中心内部会用AOC替换传统光模块加多条/单模光纤的组合，AOC适用于多模环境，单模环境则会用空芯光纤去掉两端的光模块；数据中心互联也会用空芯光纤替换传统方式。核心逻辑就是“去传统光模块化”，通过AOC+LPO、空芯光纤等方式，实现综合成本降低至少30%，同时减少故障点、能耗和散热压力。