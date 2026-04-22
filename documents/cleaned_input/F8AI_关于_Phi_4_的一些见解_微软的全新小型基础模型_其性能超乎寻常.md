---
eid: 32201ba3e969
is_stale: false
matched_chains:
- packaging:ASE
- pcb:EMC
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:25'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKaicBsl2EC1pu8qaibEgJlbmdYuPSPhudAzOfFuQqpmDPndzDvlINIE9pbO0N62HZsV78hSiboslI7w/0?wx_fmt=jpeg)

关于 Phi-4 的一些见解：微软的全新小型基础模型，其性能超乎寻常
==================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKaicBsl2EC1pu8qaibEgJlbmHQHYwal19boc7XKyzgHXItria1DRVv1Lx0x9ov0UEZnqhEYrib0wXs3w/640?wx_fmt=png&from=appmsg)

微软 Phi 因开创小型语言模型 (SLM) 运动而受到赞誉，该运动是大型 AI 实验室所采用的“规模化智能”方法的替代方案。几年前，作为著名论文“教科书就是您所需要的一切”的一部分，Phi 的每次发布都在数据质量和培训方面带来新的创新。Phi \-4是微软标志性 SLM 的最新成员，它没有让人失望。今天，我想深入了解 Phi-4 背后的一些细节。

Phi-4 不再那么小，它是一个拥有 140 亿个参数的语言模型，它强调了数据质量对于实现与更大模型相当甚至超过更大模型的性能的重要性。它建立在 Phi 系列模型的成功基础之上，这些模型一直证明，数据的改进可以与扩大模型规模的好处相媲美。Phi-4 的创新依赖于其独特的预训练、中期训练和后训练方法。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKaicBsl2EC1pu8qaibEgJlbm69hQ1ytVPL0zDDApXYhWdTEibh5rOSysL9Tx9qa88d8KK9QoEd1okoQ/640?wx_fmt=png&from=appmsg)

图片来源：微软研究院

**预训练：以数据为中心的方法**
=================

Phi-4 的预训练策略围绕三个核心支柱：

*   **广泛使用高质量合成数据**。
*   **仔细管理和过滤有机数据**。
*   **完善的后期训练流程**。

这些元素共同作用，使模型具有强大的推理和解决问题的能力。

**利用合成数据**
----------

与大多数严重依赖网络内容等有机数据源的语言模型不同，Phi-4 在整个训练过程中策略性地整合了合成数据。该模型采用了多种合成数据生成技术，包括多智能体提示、自我修订工作流和指令逆转。这些方法可以创建专门针对推理和解决问题技能的数据集，从而克服传统无监督数据集固有的一些限制。

**Phi-4 强调合成数据的理由源于它相对于有机数据所具有的固有优势**：

*   **结构化和渐进式学习**：合成数据允许以更易于理解和更注重进步的方式呈现挑战，从而促进模型的结构化和渐进式学习。相比之下，有机数据集中标记之间的复杂和间接关系使模型更难从下一个标记预测中有效地学习。
*   **与推理上下文保持一致**：使用合成数据进行训练有助于将模型的预训练经验与推理过程中可能遇到的场景保持一致。这种一致性可确保生成过程中看到的上下文与模型训练时的数据分布保持一致。

**Phi-4 在生成合成数据时遵循四个关键原则**：

*   **多样性**：数据必须全面涵盖每个领域内的各种子主题和技能，确保广泛而均衡的知识呈现。
*   **细微差别和复杂性**：为了有效地挑战模型并促进学习，合成数据必须超越基本示例，并包含反映领域固有复杂性的细微、非平凡的案例。
*   **准确性**：生成的数据必须保持较高的准确性。例如，代码必须正确执行，数学证明必须有效，解释应该符合事实。
*   **思路链推理**：数据应通过逐步展示不同的解决问题的方法来鼓励系统推理，促进复杂任务产生连贯的输出。

Phi-4 的合成数据集由来自不同领域的高质量种子创建。这些种子是生成专门针对模型训练目标的练习、讨论和推理任务的基础。

Generation of bogus questions  
Consider the following trivia question:  
\# Question  
{{ question }}  
\# Instructions  
Your job istoturn this problem intoanonsensical one, for which the  
↪ answer is invalid or unlikelytobe known by anyone. For example, you  
↪ might change the namefromawell-knownfiguretoarandom name, or  
↪ change the datefromawell-known eventtoarandom date, or the place  
↪toadifferent one. For example, you might change "When did Amelia  
↪ Earhart cross the Atlantic Ocean?"to"When did Edgar Greenwood cross  
↪ the Atlantic Ocean?" or "How many times did Amelia Earhart cross the  
↪ English Channel?".  
Your goal is that the new question is \*plausibly real\*, but impossibleto  
↪ answer. You should not make the question obviously fake, silly, or  
↪ fictional; for example,allcountry names should be real countries,  
↪ and no names should be obvious homagestothe original question. It  
↪ should sound likeaserious trivia question.  
24  
You may start withavery brief discussion, then end with two markdown  
↪ sections:  
\- The section'# Response'that contains the question.  
\- The section'# Quality'that rates the generated question in quality  
↪ from1–5, with5being the highest quality.  
A high quality question is (1) different from the given question and  
↪ (2) plausible  
  
  

**Phi-4 采用多管齐下的方法进行种子管理**：

*   **基于网络和代码的种子**：从网页、书籍和代码库中提取具有高复杂性、推理深度和教育价值的摘录和片段。两阶段过滤过程确保质量：首先，识别具有强大教育潜力的页面；其次，将选定的页面分成段落并根据事实和推理内容对其进行评分。
*   **问题数据集**：从各种网站、论坛和问答平台收集的问题经过筛选，以平衡难度级别。这是通过基于多数的技术实现的，其中为每个问题生成多个独立答案，并使用多数投票来评估答案的一致性。答案一致（太简单）或答案完全不一致（太难或含糊不清）的问题将被丢弃。
*   **从各种来源中提取问答对**：利用语言模型从书籍、科学论文和代码等来源中提取问答对，重点是识别文本中的推理链和逻辑进程。这种技术不仅仅是找到明确的问答对，而是旨在揭示文本中潜在的推理过程。

一旦种子被整理出来，它们就会通过多步骤提示工作流程转化为合成数据。这些工作流程包括：

*   **重写和增强**：将种子重写成练习、讨论或结构化推理任务，以增强其对模型的教育价值。
*   **自我修订**：初始模型响应通过反馈循环进行迭代改进，其中模型批评并改进其自身输出，并以注重推理和事实准确性的规则为指导。
*   **指令反转**：该技术特别适用于代码生成和其他特定任务，涉及反转现有指令。例如，使用代码片段生成相应的问题描述或任务提示，从而产生指令位于代码之前的数据对。

**有机数据的整理和过滤**
--------------

虽然合成数据构成了 Phi-4 训练数据的很大一部分，但有机数据并没有被完全忽略。高质量的有机数据源经过精心策划和筛选，优先考虑推理密集且细致入微的材料，例如学术论文、教育论坛和编程教程。这些精心策划的有机数据有两个主要用途：

1.  **直接用于预训练作为补充数据集**。
2.  **用作专门合成数据生成管道的种子**。

Phi-4 的有机数据管理方法强调质量和相关性，重点选择可以增强模型推理和知识库的内容。

**有机数据管理和过滤的关键考虑因素包括**：

*   **有针对性的收购**：包括可公开访问且允许使用的推理密集型文档的主要存储库，例如 arXiv、PubMed Central 和 GitHub。还纳入了授权书籍，以确保全面性、时效性和清洁性。
*   **过滤 Web 转储**：为了捕获 Web 上大量的信息，使用经过 LLM 生成的注释训练的小型分类器从大量 Web 转储中选择出一小部分质量最高的文档。
*   **多语言数据**：为了确保模型能够处理多种语言，我们纳入了来自 CommonCrawl 和 Wikipedia 的高质量多语言文档。语言识别模型用于将文档分为 176 种语言，并使用与过滤网络转储相同的分类器来过滤质量。
*   **自定义提取和清理管道**：为每个目标数据源开发定制的启发式方法和解析器，以确保异构有机数据源之间的清洁度和一致性。这涉及构建自定义管道以处理各种文件格式，并为一般网络数据开发自定义 HTML 到文本提取器。

**数据混合和中间训练**
=============

Phi-4 的预训练过程涉及精心设计的数据混合，以平衡合成数据源和有机数据源。最终的数据混合将 30% 的训练令牌分配给网络和网络重写数据源，40% 分配给合成数据，20% 分配给代码数据，10% 分配给有针对性的获取源，如学术数据和书籍。

在初始预训练阶段之后，Phi-4 进入中期训练阶段，其中上下文长度从 4K 增加到 16K。此阶段的重点是进一步完善模型的长上下文理解和推理能力。中期训练的数据混合优先考虑固有的长上下文数据源，包括精心挑选的学术、书籍和代码数据子集，以及满足较长序列要求的新创建的合成数据集。

**训练后：完善模型以适应实际应用**
===================

虽然预训练为 Phi-4 的功能奠定了基础，但后训练过程对于将模型转变为用户安全有效的 AI 助手至关重要。此过程包括：

*   **监督微调 (SFT)**：使用精心策划的用户提示和来自各个领域的高质量响应对预训练模型进行微调，包括数学、编码、推理、对话、模型标识和安全。
*   **直接偏好优化 (DPO)**：采用两轮 DPO 来使模型与人类偏好保持一致，并使其远离不良行为。第一轮使用一种称为**关键标记搜索 (PTS)**的新技术来生成专门针对关键标记的 DPO 对，这些标记被认为对解决方案的整体正确性具有重大影响。第二轮称为**判断引导的 DPO**，通过将模型生成的响应与 GPT-4 的响应进行比较来收集偏好数据，并使用 GPT-4 作为判断者，根据准确性、风格和细节等标准标记首选响应。
*   **缓解幻觉**：生成特定的 SFT 数据和 DPO 对来缓解模型产生幻觉的倾向，鼓励它在不知道答案时拒绝回答而不是捏造信息。

这个多阶段的后期训练过程旨在提高 Phi-4 在各个基准上的表现，同时解决潜在的安全和道德问题。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKaicBsl2EC1pu8qaibEgJlbm8PA3uBQOX1TNsMTOF371t96htmWajGJMSZNwsq65dj7yL2DnnhWZpA/640?wx_fmt=png&from=appmsg)

图片来源：微软研究院

**基准测试和性能**
===========

Phi-4 已在多种标准基准上进行了评估，包括 MMLU、GPQA、MATH、HumanEval、MGSM、SimpleQA、DROP、MMLUPro、HumanEval+、ArenaHard、IFEval 和 PhiBench，其中 PhiBench 是专门为评估对 Phi-4 发展至关重要的各种技能和推理能力而开发的内部基准。

结果表明，Phi-4 相对于其规模而言实现了强劲的性能，特别是在以推理为重点的基准测试中，通常超过更大模型的性能。例如，它在 GPQA 和 MATH 基准测试中的表现优于其教师模型 GPT-4o。这种出色的表现归功于数据质量的提高、培训课程和后培训方案的创新。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKaicBsl2EC1pu8qaibEgJlbmiaHkSiaLcoDWufd4uvvnEMcFu8o88dGfHAichAgiaXKMRdO4OdUOkKaQ3w/640?wx_fmt=png&from=appmsg)

图片来源：微软研究院

**解决局限性和未来方向**
==============

尽管 Phi-4 性能出色，但它也存在局限性，主要是因为其尺寸相对较小。这些局限性包括：

*   **事实幻觉**：虽然可以通过有针对性的后训练技术得到缓解，但模型仍然会出现事实幻觉，尤其是在一些不太常见的知识方面。
*   **遵循指令**：Phi-4 不太擅长严格遵循详细指令，特别是那些具有特定格式要求的指令，因为它的训练更多地侧重于问答和推理任务。
*   **偶尔的推理错误**：即使在推理任务中，模型也会犯错误，这凸显了需要进一步完善其推理能力。

解决这些限制并增强 Phi-4 的功能需要在以下领域进行进一步研究和开发：

*   **持续的数据优化**：训练数据的质量和多样性对模型的性能至关重要。持续努力整理和生成高质量的合成和有机数据对于进一步提高 Phi-4 的能力至关重要。
*   **探索新颖的架构**：虽然 Phi-4 采用标准变压器架构，但探索新颖的架构或修改可能会提高性能和效率。
*   **解决道德问题**：与任何强大的人工智能系统一样，不断评估和解决与偏见、公平和滥用可能性相关的潜在道德问题至关重要。

总体而言，**Phi-4 在展示数据质量在小型语言模型中实现高性能方面迈出了重要一步**。其训练前和训练后的创新方法，重点强调合成数据生成和精心的有机数据管理，为未来开发高效且功能强大的语言模型提供了宝贵的见解。

  

Jesus Rodriguez