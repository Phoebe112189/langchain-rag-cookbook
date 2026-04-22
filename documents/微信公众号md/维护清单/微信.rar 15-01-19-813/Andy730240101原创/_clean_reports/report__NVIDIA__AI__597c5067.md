# 删除报告：NVIDIA副总裁谈_AI代理的推理模型.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/NVIDIA副总裁谈_AI代理的推理模型.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__NVIDIA__AI__597c5067.md

## 统计
- 原始行数: 189
- 正则后行数: 178
- 最终行数: 178
- 正则删除行数(估算): 29
- LLM二次删除行数: 0
- 最终删除行数(估算): 29
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picpUcO5JgtOpqmEqu4RGxuhbHgdjVicQL8iaWaOTc38SjTRcaHibex82ic8EwvEwawIPrw5DRMh4ibRhgw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- *   来源：Interview with NVIDIA VP Jonathan Cohen on Reasoning Models for AI Agents. https://www.youtube.com/watch?v=y7FGo8F5bog
- *   时间：2025年5月6日
- Carter Abdallah：能否简单介绍一下Llama Nemotron Ultra？  
- Jonathan Cohen：Llama Nemotron Ultra是目前最先进的开源权重推理模型，由NVIDIA训练。我们以Llama模型为基础，通过多种方式对其进行优化。我们的目标是打造一个适合企业应用的模型，具备强大推理能力，可作为其他模型的监督者用于优化，并支持生产环境部署。  
- Nader Khalil：NVIDIA发布这个模型的目标是什么？您提到它是目前最强的开源权重模型。  
- Jonathan Cohen：我们的目标是帮助企业轻松构建高效的代理式系统（Agentic Systems）。许多部署的系统使用小型模型，但某些任务需要更智能、功能更强大的模型。Llama Nemotron Ultra旨在成为处理复杂任务的“重量级”模型，同时可作为基础，通过蒸馏（Distillation）或师生训练（Teacher-Student Training）生成更小、成本更低的模型。Llama是一个非常流行的模型平台，Meta提供了多种Llama模型，市场上大约有10万个Llama变体，广泛应用于各种模型托管平台。因此，我们选择Llama作为起点，应用NVIDIA的最佳技术，优化模型规模、推理能力以及长上下文支持等多个方面。  
- Carter Abdallah：能否解释一下Llama与Llama Nemotron的区别？  
- Nader Khalil：您提到了一些最佳技术，Llama Nemotron Ultra在架构上有哪些变化带来了更高的效率？  
- Jonathan Cohen：主要创新是神经架构搜索（Neural Architecture Search），这是一种自动化方法，从初始模型架构出发，优化生成更小、更高效但保持相同精度的模型架构。我们采用了一种称为“拼图块”（Puzzle Piece）的技术，将神经网络分解为多个重复的模块（Block），通过重新排列、优化或压缩这些模块，生成更高效的模型。我们的工具包支持自动化完成这一过程，效果显著，通常可将模型压缩20%至40%，显著提升效率，同时保留原始模型的智能。这项技术尤其有吸引力，因为它可以将原本无法在单节点或单GPU上运行的模型压缩到适配。例如，与DeepSeek相比，DeepSeek无法在8个H100系统上运行，而Llama Nemotron Ultra可以。如果能在单节点H100上实现与DeepSeek相似的推理性能，部署成本和复杂度将大幅降低。特别是在推理模型时代，模型在推理时需要大量“思考”，推理成本至关重要。压缩模型、提升推理效率对推理模型尤为关键，这也是Llama Nemotron Ultra的重点。  
- Carter Abdallah：听起来你们在不牺牲性能的情况下实现了很高的效率，能在单节点上运行。开发这样的模型面临哪些最棘手的技术挑战？  
- Jonathan Cohen：一个挑战是训练规模。这是一个大型模型，训练耗时长。训练推理模型需要生成非常长的推理轨迹（Reasoning Traces），这是强化学习（Reinforcement Learning）的一部分，模型需要“自言自语”生成长达3.2万个Token的内容，计算成本很高。此外，我们尝试了多种优化技术，如支持长上下文、压缩模型规模、添加推理能力，这些技术之间存在复杂的相互作用，难以简单叠加。我们进行了大量实验，系统化地探索如何组合这些技术以获得最佳模型。  
- Nader Khalil：您提到优化之间并非简单叠加，有没有一个优化会复杂化另一个的例子？ 
- Carter Abdallah：团队在短时间内完成如此多的技术工作令人印象深刻。您能否谈谈如何保持专注并在如此短的时间内实现这些成果？  
- Jonathan Cohen：Llama Nemotron的开发非常迅速，大概只用了1到2个月。原因有几个。首先，NVIDIA没有专门的Llama Nemotron团队。当我们需要做新项目时，会通过“蜂群”（Swarm）模式，跨部门、跨团队调集资源。每个团队的负责人会评估新项目的重要性，决定是否贡献人员。Llama Nemotron是跨部门协作的成果，很多人做出了牺牲，展现了无私的决策和卓越的领导力。此外，我们的文化强调效率，这源于我们作为芯片公司的传统。芯片设计关注速度、性能和资源利用，类似地，我们在公司流程中也追求效率，思考如何减少浪费、优化人员分配。还有一点，多个团队让出GPU计算资源支持Llama Nemotron的训练。在AI研究中，GPU资源是宝贵的，研究人员无私贡献资源，确保了项目快速推进。  
- Nader Khalil：这真是“一队”（One-team）哲学的体现。我最喜欢NVIDIA的文化之一是SOL（Speed of Light，光速）理念。光速代表理论极限，如果进程比光速慢，说明存在阻碍。我们会努力移除这些阻碍。这种文化让一家如此规模的公司仍能保持高速运转，令人兴奋。  
- Carter Abdallah：Ultra模型是最好的开源权重模型，采用了哪些后训练技术实现这一目标？  
- Nader Khalil：您提到训练模型涉及多个新技术的叠加。人们常认为新技术的出现会淘汰旧技术，但听起来合成数据（Synthetic Data）、人类反馈和监督微调各有作用，共同打造顶级模型。  
- Carter Abdallah：推理模型因其在代理（Agentic Workflows）中的作用备受关注，这些系统能自主执行任务。开发者如何利用Llama Nemotron Ultra构建代理式系统？  
- Nader Khalil：随着代理AI和自主系统的发展，您对Llama Nemotron的未来开发或增强有何计划？  
- Carter Abdallah：对于想尝试Llama Nemotron Ultra的开发者，最佳途径是什么？它是开源权重的，但应该也有一些可用的端点。  
- Jonathan Cohen：在build.nvidia.com上，我们提供了一个模型目录，Llama Nemotron Ultra包含在内，界面友好，可直接交互或下载模型。我们提供NIM（NVIDIA Inference Microservice），一个包含模型和推理引擎的容器化服务，支持通过Docker拉取和运行。此外，模型权重可在Hugging Face下载，NeMo工具包支持模型训练，包含训练Llama Nemotron Ultra的部分数据集和代码。对于企业部署，我们提供NeMo微服务，包括定制、微调、防护栏（Guardrails）和模型评估等功能，所有这些都由NVIDIA AI Enterprise许可证支持，适用于商业用途。  
- Nader Khalil：NVIDIA不仅发布模型权重，还公开数据集和代码，这非常独特。  
- Jonathan Cohen：我们的目标是推动全球AI发展。如果我们发现了提升AI的方法，没有理由保密，而是希望分享。我们发布数据集、开源训练代码、发表论文，尽可能帮助社区重现我们的成果。这也是在NVIDIA工作的乐趣之一：既能为公司做出贡献，又能与全球分享成果。  
- Carter Abdallah：完全同意。您提到合成数据时，强调使用最适合的工具，不追求“赢者通吃”。就像学生各有所长，模型也有不同专长，协作才能发挥最大价值。 
- ![Image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9wUk74xE9KwibeJE5CGWxyYtOcXJprXZZhG9D8hV0vAwr78jj3FwmyHibPea1fHJzTmWcUfd8HQ2SA/640?wx_fmt=jpeg&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picpUcO5JgtOpqmEqu4RGxuhbHgdjVicQL8iaWaOTc38SjTRcaHibex82ic8EwvEwawIPrw5DRMh4ibRhgw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- *   来源：Interview with NVIDIA VP Jonathan Cohen on Reasoning Models for AI Agents. https://www.youtube.com/watch?v=y7FGo8F5bog
- *   时间：2025年5月6日
- Carter Abdallah：能否简单介绍一下Llama Nemotron Ultra？  
- Jonathan Cohen：Llama Nemotron Ultra是目前最先进的开源权重推理模型，由NVIDIA训练。我们以Llama模型为基础，通过多种方式对其进行优化。我们的目标是打造一个适合企业应用的模型，具备强大推理能力，可作为其他模型的监督者用于优化，并支持生产环境部署。  
- Nader Khalil：NVIDIA发布这个模型的目标是什么？您提到它是目前最强的开源权重模型。  
- Jonathan Cohen：我们的目标是帮助企业轻松构建高效的代理式系统（Agentic Systems）。许多部署的系统使用小型模型，但某些任务需要更智能、功能更强大的模型。Llama Nemotron Ultra旨在成为处理复杂任务的“重量级”模型，同时可作为基础，通过蒸馏（Distillation）或师生训练（Teacher-Student Training）生成更小、成本更低的模型。Llama是一个非常流行的模型平台，Meta提供了多种Llama模型，市场上大约有10万个Llama变体，广泛应用于各种模型托管平台。因此，我们选择Llama作为起点，应用NVIDIA的最佳技术，优化模型规模、推理能力以及长上下文支持等多个方面。  
- Carter Abdallah：能否解释一下Llama与Llama Nemotron的区别？  
- Nader Khalil：您提到了一些最佳技术，Llama Nemotron Ultra在架构上有哪些变化带来了更高的效率？  
- Jonathan Cohen：主要创新是神经架构搜索（Neural Architecture Search），这是一种自动化方法，从初始模型架构出发，优化生成更小、更高效但保持相同精度的模型架构。我们采用了一种称为“拼图块”（Puzzle Piece）的技术，将神经网络分解为多个重复的模块（Block），通过重新排列、优化或压缩这些模块，生成更高效的模型。我们的工具包支持自动化完成这一过程，效果显著，通常可将模型压缩20%至40%，显著提升效率，同时保留原始模型的智能。这项技术尤其有吸引力，因为它可以将原本无法在单节点或单GPU上运行的模型压缩到适配。例如，与DeepSeek相比，DeepSeek无法在8个H100系统上运行，而Llama Nemotron Ultra可以。如果能在单节点H100上实现与DeepSeek相似的推理性能，部署成本和复杂度将大幅降低。特别是在推理模型时代，模型在推理时需要大量“思考”，推理成本至关重要。压缩模型、提升推理效率对推理模型尤为关键，这也是Llama Nemotron Ultra的重点。  
- Carter Abdallah：听起来你们在不牺牲性能的情况下实现了很高的效率，能在单节点上运行。开发这样的模型面临哪些最棘手的技术挑战？  
- Jonathan Cohen：一个挑战是训练规模。这是一个大型模型，训练耗时长。训练推理模型需要生成非常长的推理轨迹（Reasoning Traces），这是强化学习（Reinforcement Learning）的一部分，模型需要“自言自语”生成长达3.2万个Token的内容，计算成本很高。此外，我们尝试了多种优化技术，如支持长上下文、压缩模型规模、添加推理能力，这些技术之间存在复杂的相互作用，难以简单叠加。我们进行了大量实验，系统化地探索如何组合这些技术以获得最佳模型。  
- Nader Khalil：您提到优化之间并非简单叠加，有没有一个优化会复杂化另一个的例子？ 
- Carter Abdallah：团队在短时间内完成如此多的技术工作令人印象深刻。您能否谈谈如何保持专注并在如此短的时间内实现这些成果？  
- Jonathan Cohen：Llama Nemotron的开发非常迅速，大概只用了1到2个月。原因有几个。首先，NVIDIA没有专门的Llama Nemotron团队。当我们需要做新项目时，会通过“蜂群”（Swarm）模式，跨部门、跨团队调集资源。每个团队的负责人会评估新项目的重要性，决定是否贡献人员。Llama Nemotron是跨部门协作的成果，很多人做出了牺牲，展现了无私的决策和卓越的领导力。此外，我们的文化强调效率，这源于我们作为芯片公司的传统。芯片设计关注速度、性能和资源利用，类似地，我们在公司流程中也追求效率，思考如何减少浪费、优化人员分配。还有一点，多个团队让出GPU计算资源支持Llama Nemotron的训练。在AI研究中，GPU资源是宝贵的，研究人员无私贡献资源，确保了项目快速推进。  
- Nader Khalil：这真是“一队”（One-team）哲学的体现。我最喜欢NVIDIA的文化之一是SOL（Speed of Light，光速）理念。光速代表理论极限，如果进程比光速慢，说明存在阻碍。我们会努力移除这些阻碍。这种文化让一家如此规模的公司仍能保持高速运转，令人兴奋。  
- Carter Abdallah：Ultra模型是最好的开源权重模型，采用了哪些后训练技术实现这一目标？  
- Nader Khalil：您提到训练模型涉及多个新技术的叠加。人们常认为新技术的出现会淘汰旧技术，但听起来合成数据（Synthetic Data）、人类反馈和监督微调各有作用，共同打造顶级模型。  
- Carter Abdallah：推理模型因其在代理（Agentic Workflows）中的作用备受关注，这些系统能自主执行任务。开发者如何利用Llama Nemotron Ultra构建代理式系统？  
- Nader Khalil：随着代理AI和自主系统的发展，您对Llama Nemotron的未来开发或增强有何计划？  
- Carter Abdallah：对于想尝试Llama Nemotron Ultra的开发者，最佳途径是什么？它是开源权重的，但应该也有一些可用的端点。  
- Jonathan Cohen：在build.nvidia.com上，我们提供了一个模型目录，Llama Nemotron Ultra包含在内，界面友好，可直接交互或下载模型。我们提供NIM（NVIDIA Inference Microservice），一个包含模型和推理引擎的容器化服务，支持通过Docker拉取和运行。此外，模型权重可在Hugging Face下载，NeMo工具包支持模型训练，包含训练Llama Nemotron Ultra的部分数据集和代码。对于企业部署，我们提供NeMo微服务，包括定制、微调、防护栏（Guardrails）和模型评估等功能，所有这些都由NVIDIA AI Enterprise许可证支持，适用于商业用途。  
- Nader Khalil：NVIDIA不仅发布模型权重，还公开数据集和代码，这非常独特。  
- Jonathan Cohen：我们的目标是推动全球AI发展。如果我们发现了提升AI的方法，没有理由保密，而是希望分享。我们发布数据集、开源训练代码、发表论文，尽可能帮助社区重现我们的成果。这也是在NVIDIA工作的乐趣之一：既能为公司做出贡献，又能与全球分享成果。  
- Carter Abdallah：完全同意。您提到合成数据时，强调使用最适合的工具，不追求“赢者通吃”。就像学生各有所长，模型也有不同专长，协作才能发挥最大价值。 
- ![Image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9wUk74xE9KwibeJE5CGWxyYtOcXJprXZZhG9D8hV0vAwr78jj3FwmyHibPea1fHJzTmWcUfd8HQ2SA/640?wx_fmt=jpeg&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp)
- [阅读原文](javascript:;)
