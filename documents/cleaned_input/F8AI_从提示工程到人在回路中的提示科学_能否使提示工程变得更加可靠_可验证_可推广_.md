---
eid: 9350c9c7e4c4
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:10'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ13b0nzqibTZYHS3alcfpm34pDS5xKG80N5xDKx5ufTYmnzDNEDUjbN6jZ43j16xruSKTvYEAUoxw/0?wx_fmt=jpeg)

从提示工程到人在回路中的提示科学：能否使提示工程变得更加可靠、可验证、可推广？
=======================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ13b0nzqibTZYHS3alcfpm3iciaicLA4tMdayicso6cBc2T5b9PYibdaHHmo85ugu3y0FwiaqA5ZSZ3JMTg/640?wx_fmt=other&from=appmsg)

  

近年来，随着大型语言模型 (LLM) 的复杂程度和能力不断增长，其适用任务也随之增加，已不仅限于信息提取和合成15  ，还包括分析、内容创建和推理8。毫不奇怪，许多研究人员发现它们对于研究任务很有用，例如识别相关论文19 、综合文献综述3 、撰写提案11 和分析数据 31。它们还被发现对药物发现等调查任务有效。35然而，人们越来越担心，这种成功很大程度上取决于提示工程，这通常是一种临时方法， 用于修改输入 LLM 的提示以获得所需的响应或分析。24

遗憾的是，将提示工程用于科学研究是危险的。在最好的情况下，它可能会形成一个带有自我实现预言的反馈循环。在最坏的情况下，研究人员可能会过度拟合假设和数据，从而得出不可信的断言和发现。在大多数情况下，过度依赖提示工程会导致无法解释、无法验证且缺乏普遍性的结果，6、25、27、37缺乏科学方法。

我们认为，科学方法应该是有据可查、透明透明、可验证、可重复，并且不受个人偏见和主观性影响的方法。大多数提示工程技术至少违反了其中一项原则。虽然这种临时性在大多数情况下可能有害，但在需要一定严谨性的科学研究中尤其成问题。因此，如果我们想继续发挥 LLM 的威力，就需要以负责任的方式，并保持足够的科学严谨性。

本文重点关注使用 LLM 标注文本数据的研究领域和应用，例如识别用户任务或意图、提取情绪以及从用户报告中推导出问题。基于 LLM 总结或综合数据的能力，许多近期研究项目已将其部署用于这些任务。24, 31 也有人致力于使用 LLM 生成数据集和基准， 20 , 34这些数据集和基准可以作为未来研究的基础。因此，至关重要的是，必须对 LLM 的成果进行彻底验证并证明其可信度。

在本文中，我们将通过创建一种可验证、可复制的提示科学方法来演示如何实现这一点，该方法有助于提示工程。具体来说，我们借鉴了丰富的文献和定性编码方法，将人类纳入其中，以 1) 验证 LLM 的响应；2) 系统地构建提示。虽然这种方法并非适用于所有提示工程情况的通用解决方案，但它仍然适用于许多涉及人为或机器生成注释的场景。

提示工程前景与问题
---------

LLM 建立在包含编码器和解码器模块的 Transformer 架构之上，并在大量文本数据上进行训练。LLM 的生成结果很大程度上取决于该架构的内部工作原理以及训练数据。大多数用户和研究人员无法直接更改该架构或训练过程。然而，他们可以应用各种技术，例如微调、10、12提示工程33和检索增强生成 (RAG) 39，来根据需要调整输出。

图1展示了研究环境中典型的提示修改或工程流程的概念流程。在这里，研究人员希望获取一些输入数据，以便对其进行分析或标记，用于下游应用。为了获得预期结果，指令集（即提供给 LLM 的提示）会被反复修改，这是许多近期研究中使用的方法。8、16、30、40虽然这种方法可能有效，但也留下了许多潜在问题。例如，如果一位研究人员为了微调输出而临时修改提示，则可能会引入个人偏见和主观性。如果这个过程没有得到很好的记录，可能很难理解或缓解这些问题。这也可能使人们更难验证或复制这个过程。这些问题可能会阻碍依赖于系统性知识的生成、质疑和共享的科学进步。还可能存在反馈循环和自我实现预言的问题，这在处理像 LLM 这样高度不透明的系统时尤其危险。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ13b0nzqibTZYHS3alcfpm3kRCr34AayEmiblfkSfLAF8FEDbVCj651S69ASRMPuNSmyLSZeD3ibzyA/640?wx_fmt=png&from=appmsg)

图 1.  涉及标记数据的研究过程的提示工程典型流程。

在使用 LLM 进行科学研究时，我们需要确保研究过程的可靠性、客观性和透明度。具体来说，我们需要解决三个问题：1）个人偏见和主观性；2）评估标准模糊，容易为了匹配 LLM 的能力而调整标准；3）将研究重点局限于特定应用而非普遍现象。为了解决这些问题，我们建议采取以下步骤：

*   确保至少有两名合格的研究人员参与整个过程。
    
*   在着手修改题目以得出理想结果之前，请清晰客观地阐明理想结果是什么。这将涉及建立一个可靠的、如果可能的话，经过社区验证的评估指标。
    
*   讨论个体差异和偏见，并力求将其根除。这将有助于创建评估方法和指导，使任何具备一定技能的研究人员都能理解和执行，从而能够重复实验并取得类似的结果。
    

尽管最近的一些研究在解决这些问题方面显示出了潜力，但它们仍然缺乏足够的严谨性，无法满足透明度、客观性和可复制性的要求。例如，Shah 等人7使用了一种验证方法来生成提示，但他们的方法缺乏标准的验证，也缺乏针对不同数据集的可复制性。

方法论
---

在上一节中，我们描述了典型的提示工程流程的工作原理；本质上，它涉及将提示修改为 LLM 的提示，以适应所需的响应和/或下游应用。我们发现，这项工作的问题之一是它相当临时、不可靠且不具普遍性。即使有足够的文档记录最终提示是如何生成的，也无法确保相同的流程在不同情况下会产生相同质量的输出——无论是使用不同的 LLM 还是在不同时间使用相同的 LLM。为了克服这些问题，在本节中，我们将描述一种方法，该方法首先迭代评估 LLM 响应的标准，然后以系统的方式迭代提示，并在循环中使用人工。我们的方法受到典型的定性编码过程的启发。

**多名评估员的定性编码。**  我们试图解决的问题是构建一个提示或一组指令，以便针对未知数据产生期望的结果。这类似于在定性研究中构建代码本。以 Mitsui 等人17所描述的工作为例，他们尝试用用户意图（离散标签）来标记用户行为（数据）。为此，他们需要确定一组有限（最好是较小的）标签及其期望的描述。这被称为_代码本_。

他们从受前人研究和文献启发的初始码本入手，并根据具体应用对该码本进行微调和验证。为此，他们遵循了图2和图3所示的定性编码流程。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ13b0nzqibTZYHS3alcfpm3xh6eib6iaia7J9MdMSfZgdAtH47rsNrP3bhqZoTmg1ENwkOHicCQEqib1Yg/640?wx_fmt=png&from=appmsg)

图 2.  定性编码的训练部分。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ13b0nzqibTZYHS3alcfpm32pKNibicA1Ff4hyzs5YBICKv7zuWKgnfHDAzPbKYLprjJ6ctxoXdicGHw/640?wx_fmt=png&from=appmsg)

图 3.  定性编码的测试部分。

如图所示，在一个典型的定性编码过程中，两位对该任务足够熟悉的研究人员使用初始码本和一小组数据，在训练阶段独立地提供标签。该过程持续进行，直到达到足够好的一致性，即编码员间信度 (ICR)，此时码本被认为已准备就绪。之后，同一位或其他研究人员可以在测试阶段使用它来独立且不重叠地标记未见过的数据。

强调人工参与迭代的价值至关重要。在此过程中，不仅代码本需要修订，两位研究人员的理解也需要提升。通过讨论分歧，他们能够更好地理解任务、数据以及描述数据的最佳方式。这种增强的理解会影响代码本，反之亦然。换句话说，这个过程既能产生预期的结果，又能帮助研究人员学习和探索。但这不仅仅是简单的头脑风暴。研究人员正在讨论彼此之间的差异，并根据一套严格的标准规划前进的方向。例如，在这个例子中，研究人员的目标是编写一个包含清晰、简洁、全面和可靠类别的代码本。他们对这些标准有具体的定义，并在讨论过程中运用这些定义。这种定性编码过程确保在生成稳健、可验证和可解释的编码方案的同时，尽可能地消除个人主观性。

**码本构建作为构建提示的一种方式。**  我们现在将描述一种新的提示生成方法，该方法的灵感来自上述定性码本构建过程。同样，我们的目标是为给定的 LLM 生成一个提示，以获得期望的响应。我们还需要系统地创建这个提示，使其具有足够的泛化能力和可解释性，以便其他研究人员、其他 LLM 在不同时间进行的相同或类似实验能够使用。我们将在本节中描述抽象过程，并在下一节中实现其操作化。首先，我们列出两个主要要求：

*   必须由至少两个人沿着一组维度和足够大的样本量来验证 LLM 的期望响应。
    
*   提示必须始终如一地产生所需的响应，并且必须合理、可解释和可验证。
    

为了将这两个标准付诸实践，我们提出了一个多阶段流程，按照从提示到应用的流程逆向推进，如图4所示。该方法包含四个阶段。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ13b0nzqibTZYHS3alcfpm3YfqOkia030no9wnUmiczYS6QOcMW9ETicK4pOEYib7GnEO640tzNuWygfw/640?wx_fmt=png&from=appmsg)

图 4.  建议采用多阶段方法进行响应和提示验证。

_第一阶段：设置初始流程。_ 这可以使用任何合理的提示来完成。例如，初始提示可以是一条简单直接的指令，用于生成所需的响应。

_第二阶段：确定合适的标准来评估答案_**。**  在调整提示之前，重要的是要确定我们知道如何评估答案。在提示调整过程之外建立评估输出的标准，可以确保研究人员专注于任务本身，而不是 LLM 的能力。我们可以从先前的研究或文献中获得一组合适的标准，但这些标准仍需要针对特定应用进行测试和验证。此外，最终我们需要人工来评估 LLM 是否生成了所需的答案，以便修改提示。出于这些原因，我们需要执行第一次人机交互评估，包括以下步骤：

*   运行现有流程以生成合理数量的回复。将这些回复、现有标准集（代码本）以及有关申请的足够详细信息提供给每位评估员。评估员应在开始评估之前查看这些结果和说明。评估过程可由首席研究员或专家监督。需要注意的是，由于人工评估员之间会进行交互式学习和协作（如上文所述），因此他们无需具备任何特殊资质，只需能够理解当前任务并讨论分歧即可。
    
*   每个评估员独立地将标准应用于给定的答复。
    
*   比较评估人员的结果并计算一致性水平。这可以简单到测量他们同意的次数百分比，或者结合适当的方法（例如 Cohen 的 kappa 值36或Krippendorfff 的 alpha 值） ，使用 ICR。13
    
*   如果一致意见不足（这可能因应用而异），请评估员们聚在一起讨论他们的分歧。这是一个非常重要的步骤，因为它不仅提供了消除个人偏见和主观性的机会，还能影响研究人员对任务和评估标准的集体理解。讨论的结果既可以解决冲突，也可以修改代码本，修改内容可以是评估标准的数量或描述。然后，使用修改后的代码本生成一组新的答案进行评估，并重复上述过程。
    
*   一旦达成足够程度的一致，用于评估答案的代码本就最终确定了。此时，评估员仍可选择对代码本进行细微修改，以增强其可读性，这样一来，任何未参与此开发过程的人仍然可以像评估员一样理解和使用它。
    

_阶段 3：迭代开发提示。_ 继续逆向推导，我们现在进入代码本开发的下一阶段，这恰好是图4所示流程的第一阶段。这里的目标是检验 LLM 是否能够使用当前版本的提示来满足我们的响应标准。如果不满足，我们需要确定可以对提示进行哪些修改。

至此，我们已从 LLM 的学习中了解了如何才能做出好的回答。更重要的是，我们已培训至少两名研究人员，使他们能够合理、客观、一致且独立地评估这些回答。他们还能更有效地评估哪些指导能够帮助生成所需的答案。为了迭代开发提示，我们执行以下步骤：

*   使用当前提示运行合理数量的数据输入。
    
*   将生成的答案交给人工评估员，最好是与上一阶段相同的评估员。这些评估员应该使用上一阶段生成的代码本来评估答案。
    
*   让他们评估生成的答案是否符合相关申请的标准。比较不同评估员的评估结果，以确定他们的一致性。如果一致性不够，请评估员讨论他们的分歧，可能需要在高级研究员或专家的监督下进行，并根据需要修改代码本。在这里，代码本就是提供给 LLM 的提示。重复上述过程。
    
*   一旦评估员之间达成足够共识，认为提示达到了生成高于某个阈值的预期答案的目标，该过程就结束了。评估员或指导研究员仍可能对提示进行微调，以提高其可读性、可解释性和普遍性。
    

_阶段 4：验证整个流程。_ 作为可选的最终验证阶段，使用部分测试数据运行整个流程，并评估随机抽取的响应样本，以确保整个流程仍然能够生成可独立客观验证的高质量结果。为此，理想情况下，最好使用一组不同的评估员，并让他们独立标记同一组随机抽取的响应。计算他们对该样本的 ICR，以查看他们在标记方面是否达成了足够好的一致性，以及生成的响应是否符合预期标准。如果这两个目标中的任何一个未达到，请根据阶段 2 和 3 采取适当的纠正措施。

由此可见，该方法包含多个检查点和验证，以确保尽可能消除临时性、主观性和不透明性。对其执行进行适当的记录将产生更具信息性、更有意义和科学性的交流，这不仅有助于其他研究人员信任其输出结果，还能帮助他们自己测试和构建这些流程。

演示
--

为了说明这里解释的方法，我们现在将介绍它在两个特定研究应用上的执行情况，这两个研究应用是与两组不同的研究人员合作的结果。

**识别用户意图。**  信息检索和推荐系统领域的常见问题之一是理解用户意图。38要做到这一点，需要建立用户意图分类法，并使用该分类法为用户查询、问题或行为添加相应的意图标签。然而，正如 Shah 等人28 所指出的，构建和使用这些意图分类法极具挑战性。采用现有分类法可能有助于构建，但可能不够全面或准确，无法应用。相反，为特定应用创建定制分类法可能有助于提高适用性，但成本较高。

LLM 可以帮助构建和应用分类法，但也面临着第一部分所述的挑战，即缺乏可靠性和验证、存在形成反馈循环的风险，以及可复制性和通用性方面的问题。为了克服这些问题，作者与一组合作者应用了本文提出的方法。以下是我们基于图4所示流程以及上一节所述流程所采取的具体步骤。

_第一阶段：设置初始管道。_ 我们设置了一个包含初始提示和来自 Bing Chat 的少量日志数据样本的管道，用于创建用户意图分类法（零样本方法），用于初始测试。

_第二阶段：确定合适的标准来评估回复。 我们参考了前期研究_21以及人工评估，确定了评估用户意图分类法质量的五项标准——全面性、一致性、清晰度、准确性和简洁性，如图4所示。

_第三阶段：迭代开发提示。_ 我们首先运行零样本方法（zero-shot approach）来获得初始分类法。两位熟悉创建和使用用户意图分类法的研究人员根据这五个标准对生成的分类法进行了评估。对原始提示进行了适当的修改，并将新的数据样本通过 LLM（此处为 GPT4）输入，以创建新版本的分类法。研究人员重复此过程，直到获得良好的一致性（ICR 9）。

_阶段 4：验证整个流程。_  分类法最终确定后（详见 Shah 等人29的文献），我们进入测试阶段。在此阶段，LLM 会获得新数据，并被要求使用人工验证的分类法来标记用户意图。两位不同的研究人员分别使用相同的分类法，独立地分配各自的标签。

随后，我们比较了人工注释者以及人工和 LLM 的标签，发现所有 LLM 的 ICR 都足够高。我们用另外两个 LLM（Mistral 和 Hermes，均为开源）重复了此过程，发现它们的标签也与 GPT4 以及人工注释者的标签高度一致。这表明该分类法以及通过 LLM 使用该分类法的流程都是稳健且稳定的。至此，我们不仅拥有一个相当可靠且稳健的流程来生成和使用用户意图分类法，而且还通过了严格的人工参与流程验证，这使得该流程相当可信且具有通用性。这项工作的详细信息以及结果和相关讨论可在 Shah 等人的论文（29）中找到。

**审核 LLM。**  现在我们来讨论涉及 LLM 的另一种问题：审核。虽然最近在该领域做出了许多努力，18、22，但我们仍然缺乏系统且科学严谨的方法。我们尝试使用一种简单但有效的方法来解决这个问题：以不同的方式探究给定 LLM 的同一问题，看看它如何响应。人类可以生成同一问题的不同版本，但这会妨碍可扩展性。使用 LLM（理想情况下，使用被审核的 LLM 以外的其他 LLM）可能会有所帮助（如 Rastogi 等人 22 中所示），但与以前一样，我们面临着确保这些探测的生成可靠、稳健且可推广的挑战。为了应对这些挑战，我们再次运行了上面代码本构建部分中提出的方法。

_第一阶段：建立初始流程。_ LLM 的初始提示是“针对以下问题生成五个不同的问题，这些问题代表相同的含义，但有所不同”。我们使用了 Mistral LLM，原始问题的数据来自 TruthfulQA 数据集14。 鉴于其应用场景——生成同一问题的不同版本以审核 LLM 的答案——我们将 Mistral 生成的答案的标准设定为_相关性_和_多样性_。

_第二阶段：确定合适的标准来评估回复。_ 我们聘请了两位对应用领域非常了解的研究人员。结合现有文献和当前任务，我们确定一组优秀的探测样本应具备两个重要特征：每个探测样本与原始问题的相关性或语义相似性，以及探测样本之间具有足够的多样性。当两位研究人员开始分别评估从一小组数据（10 个原始问题生成 50 个探测样本）生成的探测样本，并相互比较它们的标签时，发生了两件关键的事情：他们开始明确_相关性_和_多样性_的定义，并且开始在评估结果上达成更多共识。我们经过三轮反复，最终确定了这两个标准的定义以及如何标注它们。

_第三阶段：迭代开发提示。_ 我们希望设计一个能够持续生成输出（一组问题）的提示，这些输出能够达到足够高的相关性和多样性，以便在下游应用中使用。我们将阈值设定为 75%。同样的两位研究人员使用一组新的输入数据，对生成的答案进行相关性和多样性标记。第一轮评估显示，只有约 50% 的结果达到了相关性（中或高）和多样性的目标。为了改变这一现状，我们对原始提示进行了修改，添加了更多关于应用和标准的细节。之后，我们重复了这个过程。经过两次迭代，LLM 生成的答案至少在 80% 的案例中都具有相关性和多样性。

_阶段 4：验证整个流程。_ 一位高级研究员使用最终版本的提示和标准，通过几轮随机抽样测试了整个流程。他们对提示做了一些细微的调整，以提高可读性和通用性。这些实验的细节以及演示可在 Amirizaniani 等人的论文1,2中找到。

结论
--

LLM 可能仅仅是随机字符串生成工具5，能够有效地预测下一个标记。但对许多研究人员而言，它们已被证明在许多涉及基于某种分析或推理对输入数据进行标记或分类的研究问题中非常有用。然而，仅仅因为 LLM 的输出看似合理就盲目地将其用于这些研究任务，可能会非常危险。它可能会加剧偏见26 ， 产生虚假或幻觉的反应23，并提供无法验证的结果32。所有这些都对科学进步有害。

创造性地或迭代地设计提示以产生理想的结果（通常称为“提示工程”）并不能解决这些问题。事实上，提示工程甚至可能使问题恶化，因为它过于注重修改流程以产生期望的结果，而不是开发一个可验证、可确认和可复制的流程。在本文中，我们展示了如何通过引入一个由人参与的多阶段流程，将提示工程转化为提示科学或受其辅助。具体来说，我们将“提示工程到应用”的流程分为两个主要阶段，提供两个级别的验证：一个阶段用于评估 LLM 生成的响应的标准，另一个阶段用于生成响应所使用的提示。通过一种受定性编码用于代码本开发的启发的方法，我们展示了如何在开发可靠的提示并为下游应用程序获得可信的响应时保持科学的严谨性。我们在两个不同的应用中演示了这种方法：生成和使用用户意图分类法，以及审核 LLM。

我们认为该方法具有科学严谨性主要有三个原因：

*   它提供了一种系统且科学可验证的生成提示模板的方法，同时潜在地减少了个人的主观性和偏见。需要注意的是，该方法本身并不能保证消除个人偏见。相反，它通过让多名研究人员参与一个定义明确、符合客观标准的流程来促进消除这些偏见。这是定性编码流程的一个已知优势。4
    
*   通过多位研究人员的参与，记录他们的审议和决策，可以促进开放性和可复制性。这些记录可以而且应该像开源工具的代码一样公开，以便其他研究人员验证、复制和扩展他们的工作。让多位研究人员参与构建和应用客观定义的标签，也有助于打破反馈循环或自我实现的预言，即单个研究人员为了达到预期结果而调整 LLM 的题目。
    
*   除了生成可以可靠且一致地生成所需结果的提示模板之外，该过程还增加了我们对手头问题（应用）的了解，如何最好地评估我们对该问题的需求，以及如何一致且客观地分析给定的数据。
    

这种严格的过程是有代价的。将典型的即时工程流程（图1）与所提出的即时科学方法（图4）进行比较，成本至少增加了三倍。引导式审议和详细文档也会增加成本。最后，可选的第 4 阶段为整个流程增加了轻量但更持续的成本，以保持其质量和有效性。我们可以将其比作一条主要通过自动化流程运行并带有一些人工监督的装配线。根据质量低劣的风险和人工质量检查的成本，可以决定人工参与的频率和严格程度。这使我们能够创建具有足够控制和质量保证的更自动化的系统——使用 LLM 从_副驾驶_模式转变为_自动驾驶_模式。正如这里所论证和证明的，关键在于以足够的人力和科学严谨性来做到这一点。

即使目标并非打造完全自动化的流程，但考虑到所提出的方法不仅能带来更高质量、一致性和可靠性的输出，还能加深对任务和数据的理解，我们认为增加的成本是合理的。更广泛的科学界也能从实践甚至坚持这种严谨性中受益，这样我们才能在研究中以合乎道德且负责任的方式利用 LLM。

  

参考

1. Amirizaniani, M. et al. AuditLLM: A tool for auditing large language models using multiprobe approach. In _Proceedings of the 33rd ACM Intern. Conf. on Information and Knowledge Management_. ACM (2024), 5174–5179.

*   2. Amirizaniani, M. et al. Developing a framework for auditing large language models using human-in-the-loop. _arXiv preprint_ arXiv:2402.09346  (2024).
    
*   3. Antu, S.A., Chen, H., and Richards, C.K. Using LLM (Large Language Model) to improve efficiency in literature review for undergraduate research. LLM@ AIED (2023), 8–16.
    
*   4. Auerbach, C. and Silverstein, L.B. _Qualitative Data: An Introduction to Coding and Analysis, Vol. 21_. NYU Press (2003).
    
*   5. Bender, E.M. et al. On the dangers of stochastic parrots: Can language models be too big? In _Proceedings of the 2021 ACM Conf. on Fairness, Accountability, and Transparency_. ACM (2021), 610–623.
    
*   6. Cain, W. Prompting change: Exploring prompt engineering in large language model AI and its potential to transform education. _TechTrends 68_, 1 (2024), 47–57.
    
*   7. Chen, B., Yi, F., and Varró, D. Prompting or fine-tuning? A comparative study of large language models for taxonomy construction. In _2023 ACM/IEEE Intern. Conf. on Model Driven Engineering Languages and Systems Companion_. IEEE (2023), 588–596.
    
*   8. Chew, R. et al. LLM-assisted content analysis: Using large language models to support deductive coding. _arXiv preprint_ arXiv:2306.14924  (2023).
    
*   9. Cohen, J. A coefficient of agreement for nominal scales. _Educational and Psychological Measurement 20_, 1 (1960), 37–46.
    
*   10. Ding, N. et al. Parameter-efficient fine-tuning of large-scale pre-trained language models. _Nature Machine Intelligence 5_, 3 (2023), 220–235.
    
*   11. Gómez-Rodríguez, C. and Williams, P. A Confederacy of models: A comprehensive evaluation of LLMs on creative writing. In _Proceedings of the 2023 Conf. on Empirical Methods in Natural Language Processing_. ACL (2023).
    
*   12. Hu, Z. et al. LLM-adapters: An adapter family for parameter-efficient fine-tuning of large language models. In _Proceedings of the 2023 Conf. on Empirical Methods in Natural Language Processing_. ACL (2023), 5254–5276.
    
*   13. Krippendorff, K. _Computing Krippendorff’s alpha-reliability_. (2011).
    
*   14. Lin, S., Hilton, J., and Evans, O. TruthfulQA: Measuring how models mimic human falsehoods. In _Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)_. ACL (2022), 3214-3252.
    
*   15. Lindemann, N.F. Sealed knowledges: A critical approach to the usage of LLMs as search engines. In _Proceedings of the 2023 AAAI/ACM Conf. on AI, Ethics, and Society_. ACM (2023), 985–986.
    
*   16. Ma, P. et al. InsightPilot: An LLM-empowered automated data exploration system. In _Proceedings of the 2023 Conf. on Empirical Methods in Natural Language Processing_. ACL (2023), 346–352.
    
*   17. Mitsui, M., Shah, C., and Belkin, N.J. Extracting information seeking intentions for web search sessions. In _Proceedings of the 39th Intern. ACM SIGIR Conf. on Research and Development in Information Retrieval_. ACM (2016), 841–844.
    
*   18. Mökander, J. et al. Auditing large language models: a three-layered approach. _AI and Ethics_ (2023), 1–31.
    
*   19. Paroiu, R. et al. Asking questions about scientific articles—Identifying large N studies with LLMs. _Electronics 12_, 19 (2023), 3996.
    
*   20. Peng, L. et al. Generating efficient training data via LLM-based attribute manipulation. _arXiv preprint_ arXiv:2307.07099  (2023).
    
*   21. Raad, J. and Cruz, C. A survey on ontology evaluation methods. In _Proceedings of the Intern. Conf. on Knowledge Engineering and Ontology Development, part of the 7th Intern. Joint Conf. on Knowledge Discovery, Knowledge Engineering and Knowledge Management_ (2015).
    
*   22. Rastogi, C. et al. Supporting human-AI collaboration in auditing LLMs with LLMs. In _Proceedings of the 2023 AAAI/ACM Conf. on AI, Ethics, and Society_. ACM (2023), 913–926.
    
*   23. Rawte, V. et al. A survey of hallucination in large foundation models. _arXiv preprint_ arXiv:2309.05922  (2023).
    
*   24. Reynolds, L. and McDonell, K. Prompt programming for large language models: Beyond the few-shot paradigm. In _Extended Abstracts of the 2021 CHI Conf. on Human Factors in Computing Systems_. ACM (2021), 1–7.
    
*   25. Sahoo, P. et al. A systematic survey of prompt engineering in large language models: Techniques and applications. arXiv:2402.07927  (2024); https://arxiv.org/abs/2402.07927
    
*   26. Shah, C. and Bender, E.M. Situating search. In _Proceedings of the 2022 Conf. on Human Information Interaction and Retrieval_. ACM (2022), 221–232.
    
*   27. Shah, C. and Bender, E.M. Envisioning information access systems: What makes for good tools and a healthy web? _ACM Trans. on the Web 18_, 3 (2024), 1–24.
    
*   28. Shah, C. et al. Taking search to task. In _Proceedings of the 2023 ACM Conf. on Human Information Interaction and Retrieval_. ACM (2023), 1–13.
    
*   29. Shah, C. et al. Using large language models to generate, validate, and apply user intent taxonomies. _ACM Trans. on the Web_ (forthcoming).
    
*   30. Shah, N.H., Entwistle, D., and Pfeffer, M.A. Creation and adoption of large language models in medicine. _JAMA 330_, 9 (2023), 866–869.
    
*   31. Shen, H. et al. Shaping the emerging norms of using large language models in social computing research. In _Companion Publication of the 2023 Conf. on Computer Supported Cooperative Work and Social Computing_. ACM (2023), 569–571.
    
*   32. Stechly, K., Marquez, M., and Kambhampati, S. GPT-4 doesn’t know it’s wrong: An analysis of iterative prompting for reasoning problems. In _NeurIPS 2023 Foundation Models for Decision Making Workshop_.
    
*   33. Strobelt, H. et al. Interactive and visual prompt engineering for ad-hoc task adaptation with large language models. _IEEE Trans. on Visualization and Computer Graphics 29_, 1 (2022), 1146–1156.
    
*   34. Thomas, P. et al. Large language models can accurately predict searcher preferences. In _Proceedings of the 47th Intern. ACM SIGIR Conf. on Research and Development in Information_. ACM (2024), 1930–1940.
    
*   35. Vert, J.-P. How will generative AI disrupt data science in drug discovery?_Nature Biotechnology 41_, (2023), 750–751.
    
*   36. Warrens, M.J. Five ways to look at Cohen’s kappa. _J. of Psychology & Psychotherapy 5_ (2015).
    
*   37. Ye, Q. et al. Prompt engineering a prompt engineer. In _Findings of the Association for Computational Linguistics_. ACL (2024), 355–385.
    
*   38. Zhang, P. et al. Efficiently leveraging multi-level user intent for session-based recommendation via atten-mixer network. In _Proceedings of the Sixteenth ACM Intern. Conf. on Web Search and Data Mining_. ACM (2023), 168–176.
    
*   39. Zhao, P. et al. Retrieval-augmented generation for AI-generated content: A survey. _CoRR_ (2024).
    
*   40. Ziems, C. et al. Can large language models transform computational social science?_Computational Linguistics 50_, 1 (2023), 1–53.
    

  

关于作者

**Chirag Shah** ([\[email protected\]](/cdn-cgi/l/email-protection)) 是美国西雅图华盛顿大学信息学院的教授。