---
eid: ba932f0839a0fef9e21182882c50bdd097bc1448
research_type: T2
priority: 10
is_stale: false
strategic_alert: true
topic_tags: ["ai_supplychain"]
---
NVIDIA副总裁谈：AI代理的推理模型


*   来源：Interview with NVIDIA VP Jonathan Cohen on Reasoning Models for AI Agents. https://www.youtube.com/watch?v=y7FGo8F5bog

*   时间：2025年5月6日


主要内容

一、LLM代理（Agent）概述

LLM代理（Agent）是一个利用大型语言模型（LLM）进行推理（Reasoning）、制定计划并通过工具或API完成复杂任务的系统，区别于仅生成预测的单次推理（Inference）。LLM代理适用于生成式AI场景，如智能聊天机器人、自动化代码生成和工作流自动化，属于AI代理生态的一部分，还包括基于计算机视觉、语音模型和强化学习的代理。

应用场景

*   工作流：增强传统机器人流程自动化（RPA），通过灵活决策处理非结构化数据，如保险和医疗领域的理赔处理，支持动态工作流、欺诈检测和法规适配。

*   聊天机器人：


*   探索型代理（Exploratory Agent）：处理复杂多步骤任务，允许较高延迟，如Perplexity的深度研究。


*   辅助型代理（Assistive Agent）：支持人机协作，处理低延迟简单任务，如文档撰写助手。


二、LLM推理（Reasoning）

LLM推理（Reasoning）指模型以逻辑、系统化方式分析问题、权衡选项并作出决策的能力，区别于单次推理（Inference，指模型生成预测或输出的过程）。推理驱动智能客服、供应链优化、医疗诊断等应用，分为三类：

*   长时思考（Long Thinking）：如链式思考（Chain of Thought, CoT），模型逐步推理；ReAct结合推理与行动；自我反思（Self-reflection）引入反馈循环。DeepSeek-R1通过强化学习优化CoT一致性。

*   搜索最优解（Searching for Best Solution）：如树状思考（Tree-of-Thought）或图状思考（Graph-of-Thought），生成多方案并通过验证（如代码测试或奖励模型）选择最佳解。

*   思考-批评-改进（Think-Critique-Improve）：生成样本、反馈、编辑并选择最佳方案，适合开放性问题，如Llama Nemotron的测试时扩展。


推理（Reasoning）可通过系统提示开关，简单查询使用单次推理（Inference），复杂任务启用多步骤推理（Reasoning），计算量可达单次推理的100倍。

三、测试时扩展（Test-Time Scaling）

测试时扩展（Test-Time Scaling）通过在推理（Inference）时增加计算资源，探索更多可能性以提升响应质量，适用于复杂任务。方法包括：

*   长时推理（Reasoning）：如CoT或ReAct，生成更多Token。

*   多方案验证：如Best-of-N，生成多响应并选择最佳。

*   迭代改进：如Llama Nemotron，通过生成、反馈和编辑模拟人类协作。


测试时扩展需强大计算支持，复杂任务可能耗时数分钟甚至数小时。

四、主要推理模型

*   DeepSeek-R1：671B参数的混合专家模型（Mixture of Experts, MoE），通过强化学习和监督微调优化逻辑推理（Reasoning）和多步骤问题解决，适用于数学、代码和科学任务。缺点是推理时间较长，限制实时部署。支持NIM微服务。

*   NVIDIA Llama Nemotron：基于Meta Llama模型的后训练系列，分为Nano（8B）、Super（49B）、Ultra（253B），优化多步骤数学、代码和决策任务：

*   后训练流程：包括神经架构搜索（Neural Architecture Search, NAS）、知识蒸馏（压缩20-40%）、监督微调（600亿Token合成数据）和强化学习（RLHF，基于HelpSteer2）。


*   特性：支持推理（Reasoning）开关，兼顾推理和非推理任务；Ultra在8 H100系统上运行，优于DeepSeek-R1的吞吐量。

*   数据集：公开约3000万样本，涵盖数学、代码、指令遵循等。


五、NVIDIA工具与生态

*   NVIDIA NIM微服务：支持标准API，优化吞吐量和延迟，DeepSeek-R1和Llama Nemotron以NIM形式提供。

*   NVIDIA AI Blueprints：提供生成式AI工作流模板，如PDF转播客（结合DeepSeek-R1等）和AI-Q（多模态数据提取）。

*   NVIDIA Agent Intelligence Toolkit：开源工具，支持多代理系统优化和性能分析。

*   NVIDIA NeMo：支持Llama Nemotron后训练和数据飞轮，助力企业级定制。


六、企业应用

推理代理（Agent）应用于多行业复杂问题解决：

*   医疗：优化诊断和治疗规划。

*   客服：Amdocs利用Llama Nemotron处理复杂客户交互。

*   金融：分析市场数据、检测欺诈。

*   物流：优化配送路线，模拟风险场景。

*   机器人：支持仓库机器人和自动驾驶导航。

*   税务：EY通过推理代理提升税务查询质量（86%改进）。

*   企业数据：SAP、ServiceNow等利用Llama Nemotron增强数据处理和决策。


Llama Nemotron Ultra概述

Carter Abdallah：能否简单介绍一下Llama Nemotron Ultra？

Jonathan Cohen：Llama Nemotron Ultra是目前最先进的开源权重推理模型，由NVIDIA训练。我们以Llama模型为基础，通过多种方式对其进行优化。我们的目标是打造一个适合企业应用的模型，具备强大推理能力，可作为其他模型的监督者用于优化，并支持生产环境部署。

Nader Khalil：NVIDIA发布这个模型的目标是什么？您提到它是目前最强的开源权重模型。

Jonathan Cohen：我们的目标是帮助企业轻松构建高效的代理式系统（Agentic Systems）。许多部署的系统使用小型模型，但某些任务需要更智能、功能更强大的模型。Llama Nemotron Ultra旨在成为处理复杂任务的“重量级”模型，同时可作为基础，通过蒸馏（Distillation）或师生训练（Teacher-Student Training）生成更小、成本更低的模型。Llama是一个非常流行的模型平台，Meta提供了多种Llama模型，市场上大约有10万个Llama变体，广泛应用于各种模型托管平台。因此，我们选择Llama作为起点，应用NVIDIA的最佳技术，优化模型规模、推理能力以及长上下文支持等多个方面。

Carter Abdallah：能否解释一下Llama与Llama Nemotron的区别？

Jonathan Cohen：Llama是由Meta训练的模型，最新版本是Llama 4，Meta似乎致力于持续改进并发布高质量的开源权重模型。Nemotron是NVIDIA的模型训练项目品牌，过去几年我们也发布了多个Nemotron模型，用于展示我们在预训练、模型对齐以及混合模型（Hybrid Models）方面的最佳技术。Llama Nemotron是将两者结合：我们从最优质的Llama模型入手，应用NVIDIA开发的先进优化技术，融合Meta与NVIDIA的最佳成果。

架构创新与权衡

Nader Khalil：您提到了一些最佳技术，Llama Nemotron Ultra在架构上有哪些变化带来了更高的效率？

Jonathan Cohen：主要创新是神经架构搜索（Neural Architecture Search），这是一种自动化方法，从初始模型架构出发，优化生成更小、更高效但保持相同精度的模型架构。我们采用了一种称为“拼图块”（Puzzle Piece）的技术，将神经网络分解为多个重复的模块（Block），通过重新排列、优化或压缩这些模块，生成更高效的模型。我们的工具包支持自动化完成这一过程，效果显著，通常可将模型压缩20%至40%，显著提升效率，同时保留原始模型的智能。这项技术尤其有吸引力，因为它可以将原本无法在单节点或单GPU上运行的模型压缩到适配。例如，与DeepSeek相比，DeepSeek无法在8个H100系统上运行，而Llama Nemotron Ultra可以。如果能在单节点H100上实现与DeepSeek相似的推理性能，部署成本和复杂度将大幅降低。特别是在推理模型时代，模型在推理时需要大量“思考”，推理成本至关重要。压缩模型、提升推理效率对推理模型尤为关键，这也是Llama Nemotron Ultra的重点。

Carter Abdallah：听起来你们在不牺牲性能的情况下实现了很高的效率，能在单节点上运行。开发这样的模型面临哪些最棘手的技术挑战？

Jonathan Cohen：一个挑战是训练规模。这是一个大型模型，训练耗时长。训练推理模型需要生成非常长的推理轨迹（Reasoning Traces），这是强化学习（Reinforcement Learning）的一部分，模型需要“自言自语”生成长达3.2万个Token的内容，计算成本很高。此外，我们尝试了多种优化技术，如支持长上下文、压缩模型规模、添加推理能力，这些技术之间存在复杂的相互作用，难以简单叠加。我们进行了大量实验，系统化地探索如何组合这些技术以获得最佳模型。

Nader Khalil：您提到优化之间并非简单叠加，有没有一个优化会复杂化另一个的例子？

Jonathan Cohen：一个典型例子是模型压缩。压缩可能导致模型学习能力下降。例如，压缩后的模型在某些指标上与原始模型相似，但在学习新技能（如推理或长上下文处理）时，可能因容量不足而表现不佳。此外，神经网络训练中常见的问题是灾难性遗忘（Catastrophic Forgetting），即模型在学习新技能时遗忘先前知识。平衡这些因素需要大量实验、深思熟虑和系统化的方法。

NVIDIA的快速创新文化

Carter Abdallah：团队在短时间内完成如此多的技术工作令人印象深刻。您能否谈谈如何保持专注并在如此短的时间内实现这些成果？

Jonathan Cohen：Llama Nemotron的开发非常迅速，大概只用了1到2个月。原因有几个。首先，NVIDIA没有专门的Llama Nemotron团队。当我们需要做新项目时，会通过“蜂群”（Swarm）模式，跨部门、跨团队调集资源。每个团队的负责人会评估新项目的重要性，决定是否贡献人员。Llama Nemotron是跨部门协作的成果，很多人做出了牺牲，展现了无私的决策和卓越的领导力。此外，我们的文化强调效率，这源于我们作为芯片公司的传统。芯片设计关注速度、性能和资源利用，类似地，我们在公司流程中也追求效率，思考如何减少浪费、优化人员分配。还有一点，多个团队让出GPU计算资源支持Llama Nemotron的训练。在AI研究中，GPU资源是宝贵的，研究人员无私贡献资源，确保了项目快速推进。

Nader Khalil：这真是“一队”（One-team）哲学的体现。我最喜欢NVIDIA的文化之一是SOL（Speed of Light，光速）理念。光速代表理论极限，如果进程比光速慢，说明存在阻碍。我们会努力移除这些阻碍。这种文化让一家如此规模的公司仍能保持高速运转，令人兴奋。

Jonathan Cohen：确实，很多业务流程是自然演变的，往往不够优化。团队可能会说“一直是这样做的”或“需要先提交文件”。我们不断追问：“理论最优是什么？如果没有历史包袱，最快能多快？”这就是光速理念：以物理极限为基准，衡量我们的效率，驱动持续改进。

推理能力的后训练

Carter Abdallah：Ultra模型是最好的开源权重模型，采用了哪些后训练技术实现这一目标？

Jonathan Cohen：我们使用了多种技术。首先是持续预训练（Continuous Pre-training），在大量无监督数据上继续训练模型。推理能力通过监督微调（Supervised Fine-Tuning, SFT）实现，我们支持开启或关闭推理模式的SFT，让模型在不同场景下表现出不同思考方式。我们利用DeepSeek R1等顶级开源模型生成大量数据，通过复杂的过滤流程确保数据质量，并根据每个模型的特长限制生成数据的领域，例如DeepSeek主要用于数学和物理。我们精心设计和筛选提示（Prompt），确保生成数据安全、无偏。此外，强化学习（Reinforcement Learning）是关键步骤，通过提示生成响应、评分并更新权重。我们在强化学习中使用FP8（8位浮点格式）加速推理，大幅提升训练效率。对于大型模型如Ultra，这尤为重要。我们还广泛应用RLHF（Reinforcement Learning from Human Feedback，基于人类反馈的强化学习），结合优质奖励模型（Reward Models）提升模型的指令遵循能力、帮助性和安全性。这些技术共同构成了复杂的训练流水线。

维护模型知识完整性

Nader Khalil：您提到训练模型涉及多个新技术的叠加。人们常认为新技术的出现会淘汰旧技术，但听起来合成数据（Synthetic Data）、人类反馈和监督微调各有作用，共同打造顶级模型。

Jonathan Cohen：确实如此。新技术通常为模型增加新能力，但我们不希望因此丢失原有能力。例如，模型原本能拒绝不当请求，我们不希望因新增推理能力而削弱这一特性。训练模型如今是一个多阶段的复杂流水线，我们更多是在增加新阶段，而非移除旧阶段。

推理在代理式系统中的重要性

Carter Abdallah：推理模型因其在代理（Agentic Workflows）中的作用备受关注，这些系统能自主执行任务。开发者如何利用Llama Nemotron Ultra构建代理式系统？

Jonathan Cohen：推理在代理的规划和决策阶段至关重要。与单一大型语言模型（LLM）仅生成输出的模式不同，代理式系统通常具有层次结构：理解任务、制定行动计划、逐步执行。每个阶段可能由LLM实现，但某些阶段（如制定计划）需要更强的推理能力。Llama Nemotron Ultra擅长这些需要深度思考的任务。在代理式系统中，部分阶段使用Ultra是必要的，而其他阶段可能用更轻量模型即可。企业已在应用，例如CrowdStrike利用推理减少网络安全误报，让用户聚焦真实威胁；SAP的Joule代理通过推理回答企业知识库问题。这些场景需要模型推理证据或问题。随着代理式系统复杂性增加，推理模型如Llama Nemotron Ultra将越发重要。

推理模型的企业应用

Nader Khalil：随着代理AI和自主系统的发展，您对Llama Nemotron的未来开发或增强有何计划？

Jonathan Cohen：Llama Nemotron的愿景是结合Meta的Llama与NVIDIA的最佳技术。Meta在Llama上表现出色，最新发布Llama 4，并有明确的改进路线图。NVIDIA也在开发深厚的技术储备，包括推理优化、模型压缩、长上下文处理等。我们将继续针对当前LLM的局限性，探索突破方向，并将这些技术应用于未来的Meta Llama模型。

访问Llama Nemotron Ultra

Carter Abdallah：对于想尝试Llama Nemotron Ultra的开发者，最佳途径是什么？它是开源权重的，但应该也有一些可用的端点。

Jonathan Cohen：在build.nvidia.com上，我们提供了一个模型目录，Llama Nemotron Ultra包含在内，界面友好，可直接交互或下载模型。我们提供NIM（NVIDIA Inference Microservice），一个包含模型和推理引擎的容器化服务，支持通过Docker拉取和运行。此外，模型权重可在Hugging Face下载，NeMo工具包支持模型训练，包含训练Llama Nemotron Ultra的部分数据集和代码。对于企业部署，我们提供NeMo微服务，包括定制、微调、防护栏（Guardrails）和模型评估等功能，所有这些都由NVIDIA AI Enterprise许可证支持，适用于商业用途。

Nader Khalil：NVIDIA不仅发布模型权重，还公开数据集和代码，这非常独特。

Jonathan Cohen：我们的目标是推动全球AI发展。如果我们发现了提升AI的方法，没有理由保密，而是希望分享。我们发布数据集、开源训练代码、发表论文，尽可能帮助社区重现我们的成果。这也是在NVIDIA工作的乐趣之一：既能为公司做出贡献，又能与全球分享成果。

Carter Abdallah：完全同意。您提到合成数据时，强调使用最适合的工具，不追求“赢者通吃”。就像学生各有所长，模型也有不同专长，协作才能发挥最大价值。


\---【本文完】\---


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
