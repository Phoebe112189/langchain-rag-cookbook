---
eid: fa9908f1691fd7957e9de7d3e6b2d14f9bbc09cb
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
高带宽闪存（HBF）内存技术的发展
=================


高带宽闪存（HBF）内存技术采用堆叠配置的NAND闪存，为AI推理工作负载提供高带宽和高容量，作为基于DRAM的高带宽内存（HBM）的扩展。SanDisk主导该技术的开发，旨在将HBF集成到AI加速器、数据中心和边缘设备中。本文基于截至2025年8月的更新，详细阐述其架构、规格、进展、合作伙伴关系、时间线和影响，并根据参考来源进行了准确性和清晰度的修订。


架构与技术规格

HBF在每个封装中堆叠多达16个NAND芯片，使用SanDisk的BiCS NAND和芯片到晶圆键合（chip-to-wafer bonding）实现密集互连。这支持对多个NAND阵列的并行访问，实现每个堆叠1.6TB/s至3.2TB/s的带宽，与HBM3相当。容量可达每个堆叠512GB，在纯HBF GPU配置中支持高达4TB，或在与HBM的混合设置中支持3TB。接口与HBM兼容，仅需少量修改，便于集成到现有系统中。

NAND的非易失性降低了数据保留的功耗，与DRAM相比，但写入延迟较高，且耐久性限制在每个单元约10^5个周期。HBF通过优化读密集型AI推理工作负载来应对此问题，其中随机读取性能至关重要。原型采用BiCS 9 NAND，未来版本预计采用先进节点（如BiCS 10）以提升效率和密度。


开发历程与最新进展

SanDisk于2025年2月的Future FWD 2025活动中推出HBF，展示了针对AI GPU的原型。2025年7月，成立了技术顾问委员会，包括David Patterson（RISC和RAID共同发明者）和Raja Koduri（前AMD/Intel GPU架构师），以指导架构优化并解决制造挑战，如芯片应力和良率优化。

在2025年8月的FMS 2025大会上，HBF原型因创新技术而获奖，突出了BiCS NAND的集成。业界讨论强调了HBF在缓解HBM供应短缺方面的潜力，通过支持混合内存配置，其中HBF处理AI推理的大型模型参数。


协作与标准制定

2025年8月6日，SanDisk与SK hynix签署谅解备忘录（MoU），以标准化HBF规格并培养采用生态系统。SK hynix作为领先HBM供应商，提供制造专长，可能利用其先进节点生产HBF。该合作伙伴关系强调开放标准，确保与AMD、Intel和NVIDIA GPU的兼容性，避免专有锁定。

业界关注对Kioxia和Micron等竞争对手的影响。HBF与内存结构（如Enfabrica的AI内存系统）的集成，支持每个节点高达18TB CXL连接的DDR5，提升AI工作负载的可扩展性。技术顾问委员会在促进互操作性和生态系统发展中发挥关键作用。


时间规划与未来展望

工程样品计划于2026年下半年发布，使用BiCS 9或更高世代的NAND，商用AI设备预计于2027年初推出。未来HBF迭代旨在通过采用折叠存储体架构（folded memory bank architectures）等技术，实现3.2TB/s带宽，以提升随机访问性能。挑战包括改善混合工作负载的写入耐久性，并确保与Compute Express Link（CXL）标准的协议兼容性。

HBF预计启用混合内存层次结构，在向量数据库和AI代理（Agentic AI）中补充HBM。通过在推理任务中优先考虑内存容量而非计算，HBF可能降低成本并实现大型语言模型的更高效扩展。


优势与潜在影响

HBF提供比HBM高8-16倍的容量，且具有显著的成本效益，由于NAND的非易失性而功耗更低，适用于边缘AI和数据中心应用。它支持更大AI模型，而无需比例增加硬件，尽管写入延迟较高限制其仅用于推理而非训练。

该技术可能减少对HBM的依赖，在定制AI加速器（ASIC）中扩大采用，并推动AI架构向以内存为中心的设计转变。成功取决于标准化和供应商采用，正在进行的努力旨在将HBF与CXL和HBM接口等行业标准对齐。

参考文献

*   \[0\] SanDisk新闻发布，2025年8月6日：https://www.sandisk.com/company/newsroom/press-releases/2025/2025-08-06-sandisk-to-collaborate-with-sk-hynix-to-drive-standardization-of-high-bandwidth-flash-memory-technology

*   \[1\] Tom’s Hardware，2025年8月6日：https://www.tomshardware.com/tech-industry/sandisk-and-sk-hynix-join-forces-to-standardize-high-bandwidth-flash-memory-a-nand-based-alternative-to-hbm-for-ai-gpus-move-could-enable-8-16x-higher-capacity-compared-to-dram

*   \[2\] EE News Europe，2025年8月：https://www.eenewseurope.com/en/sandisk-sk-hynix-team-for-hbf-high-bandwidth-flash/

*   \[3\] Forbes，2025年8月6日：https://www.forbes.com/sites/tomcoughlin/2025/08/06/sandisk-and-sk-hynix-agreement-enables-fast-nand-flash-to-dram-in-hbm-packages/

*   \[5\] Blocks and Files，2025年7月25日：https://blocksandfiles.com/2025/07/25/tech-advisory-board-to-plot-way-forward-for-sandisks-high-bandwidth-flash/

*   \[8\] TechRadar，2025年7月：https://www.techradar.com/pro/sandisk-recruits-risc-cofounder-amd-graphics-legend-to-spearhead-cheaper-rival-to-hbm-high-bandwidth-flash-could-bring-ssd-capacities-to-ai-gpus-without-the-cost

*   \[9\] Reddit LocalLLM讨论，2025年8月：https://www.reddit.com/r/LocalLLaMA/comments/1iqljmt/sandisks\_high\_bandwidth\_flash\_might\_help\_local\_llm/

*   \[12\] Yahoo Finance，2025年7月：https://finance.yahoo.com/news/sandisk-forms-hbf-technical-advisory-120000629.html

*   \[14\] Additional Knowledge，2025年7月28日：https://additionalknowledge.com/2025/07/28/sandisks-high-bandwidth-flash-future-tech-revolution-in-ai/


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
