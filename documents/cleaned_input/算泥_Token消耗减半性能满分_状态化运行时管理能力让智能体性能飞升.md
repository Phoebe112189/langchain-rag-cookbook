---
eid: c89e5cba4fd5
is_stale: false
matched_chains:
- alibaba
- breakthrough:architecture:DeepSeek.?V3
priority: 10
research_type: T2
source_account: 算泥
strategic_alert: true
triage_date: '2026-02-01 19:48:05'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYrPuULkhrHN805dM7zEx1rAkon9V7RFthiagYZ8NA5AA6C8zwp7axk5yw/0?wx_fmt=jpeg)

Token消耗减半性能满分！状态化运行时管理能力让智能体性能飞升
================================

原创 suani suani [算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

算泥社区是集 “AI 大模型开发服务 + 算法 + 算力” 于一体的开源生态社区，欢迎关注！

  

香港科技大学，新加坡国立大学，香港大学等高校联合发布智能体框架CaveAgent。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYrmcfb6iaicVuM2NjBEAapnOryctiazy3CaZ3REg5SA5ZqrwbUD5ndPjxNw/640?wx_fmt=png&from=appmsg)

CaveAgent赋予了大模型状态化运行时管理能力，通过双流架构将思维与数据解耦，实现了原生Python对象的持久化操作与低成本高精度的复杂任务执行，实现大模型复杂任务性能飞跃。

### **大模型****运行时状态管理**

大语言模型在通用知识获取与类人推理能力上展现出惊人天赋，这种基础能力催生了工具整合推理（Tool-Integrated Reasoning）的繁荣。

智能体通过多轮交互调用外部工具或API，极大地扩展了信息获取边界与解决方案空间。

这一范式正在重塑科学发现、数学解题、Web导航以及机器人控制等前沿领域。

现有的主流方案仍受困于文本中心的交互范式，无论是ReAct模式还是JSON Schema函数调用，都要求模型将复杂的中间状态序列化为文本，再在下一轮交互中重新读取。

这种序列化-反序列化的循环不仅带来了巨大的上下文冗余与延迟，更在处理高维数据（如DataFrame、图结构）时面临信息丢失与幻觉风险。

传统的JSON函数调用协议要求大模型严格遵循预定义的Schema，生成包含精确工具名与参数的结构化JSON对象。

查询股票数据时，模型必须合成严谨的JSON字符串。

这种刚性约束导致了灵活性缺失，代理通常被限制在执行单次调用、序列化结果、回填上下文的单调循环中。

面对需要复杂编排的长程任务，这种方式显得笨拙且效率低下。依靠上下文学习来引导工具调用极易引发幻觉，模型常虚构不存在的参数或违反类型约束。

早期交互中的微小错误会在多轮对话中被放大，导致连锁式失败。

JSON Schema模式甚至需要对模型进行特定的后训练，这不仅消耗大量计算资源，有时反而会损害模型的通用智能水平。

基于代码（Code-based）智能体尝试通过生成可执行代码来突破这一局限，但目前的实践（如CodeAct）仍主要采用过程导向范式。

运行时状态依然是内化且文本绑定的，变量仅能通过文本输出（如打印DataFrame）与外部系统交互。

这种文本化瓶颈从根本上阻断了结构化、可操作对象的直接输入输出，使得处理大规模非文本数据（如视频流、大型数据库）变得异常困难。

CaveAgent首创了智能体中的状态化运行时管理（Stateful Runtime Management）概念。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYrb1pXGDGqa5ic2AyQng0JlVXaT1H08tfanugboLWyAfXApgCnCpwuUaQ/640?wx_fmt=png&from=appmsg)

这标志着函数调用范式从过程导向的函数调用向持久化的对象导向状态操作的根本性转变。

CaveAgent引入了双流上下文架构（Dual-stream Context Architecture），将推理与执行解耦为两条并行的流：用于轻量级推理的语义流和用于状态管理与代码执行的运行时流。

语义流保持轻盈，仅接收函数API与变量的抽象描述；模型利用其固有的编码能力生成代码来操纵运行时流。

运行时流作为状态管理的核心场所，支持将复杂数据结构直接作为持久化对象注入。

这种设计实现了一种全新的上下文工程：代理通过简洁的变量引用来操纵高保真数据，将存储压力从有限的上下文窗口转移到了持久化的运行时环境中。

任何中间结果（如规划树、元数据）都可以存储在新注入的状态变量中，供后续环节或下游应用无损调用。

这不仅避免了灾难性遗忘，实现了高效的上下文压缩，还为长时记忆提供了一个无错的外部记忆字典。

持久化环境允许代理利用代码直接解决复杂的逻辑依赖，如在几轮交互内完成数据过滤与分析的组合操作，规避了多轮函数调用带来的潜在错误与不稳定性。

运行时流的透明性使得代理行为完全可验证，支持对中间程序状态与最终输出对象的检查。这为未来基于验证奖励的强化学习（RL）研究奠定了严谨基础，无需依赖主观的人工标注。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYro2Gp2MFTtJu8HoWZRV6aeo52MD0qiaN9ziaDoJzGxHlAjk79DxrFHGWw/640?wx_fmt=png&from=appmsg)

从交互演进的视角来看，ReAct范式中的推理与行动是混合在自然语言流中的，行动需要通过启发式解析器提取，极易受格式错误影响。

JSON Schema虽然引入了结构化约束，但本质上仍是基于文本的序列化循环。

CodeAct虽然执行代码，但仍未摆脱文本输入输出的限制。

CaveAgent则完全贯彻Python一切皆对象的哲学，维护两个并行的上下文流，将上下文管理委托给持久化的Python运行时流。

在CaveAgent的设计哲学中，智能体任务被建模为一个时间跨度为T的序列决策过程。

每一轮交互中，系统不再将整个状态重新序列化到上下文中，而是引入了一个潜在的运行时状态（In-runtime Context）。

语义流负责追踪意图与轻量级推理，生成可执行代码；运行时流则通过这些代码维护所有关键数据与执行状态。

核心引擎是一个持久化的Python内核（IPython交互式Shell），每一轮交互不再是孤立的API调用，而是虚拟Jupyter Notebook中的一个单元格执行。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYrTOC3vjclMABS2PN6Kuo8iaaReO3icUYELc0pXicGuyRGTX4ksHjAcq4eQ/640?wx_fmt=png&from=appmsg)

持久化命名空间容纳了全局变量、函数与导入模块。

当代理执行代码修改变量时，这种改变会直接保留到下一轮，无需模型记忆或重新输出。

工具不仅以文本形式描述，更作为活生生的Python对象被注入。代理通过调用修改对象内部状态的方法来与有状态对象交互。

运行时流可以在交互过程中为新变量赋值并将其注入持久化命名空间。

这种机制允许大型DataFrame或其他复杂数据结构完全由Python运行时作为状态变量管理，其值原生保存在内存中，无需反复序列化为文本，从而根除了因有损文本表示引发的幻觉风险。

程序化的状态检索支持将操作后的Python对象直接提取用于下游任务，如UI渲染、可视化与结构化验证。

运行时状态可以轻松序列化与重新加载，为跨会话保存代理完整状态提供了简单而强大的机制，实现了真正的长时记忆与任务连续性。

这彻底将大模型从孤立的文本生成器转变为可互操作计算实体的操作者，使其能无缝嵌入复杂的软件生态系统与自动化决策框架中。

### **高效精准的逻辑推理与执行**

双流设计的精妙之处在于解决了上下文爆炸难题。

海量数据留存在运行时流中，仅有高层推理与必要的摘要流经语义流。

大模型实际上是在操作一个遥控器（代码）来控制复杂的运行时环境，而无需将整个环境状态装入工作记忆。

相比传统JSON函数调用在处理工具间依赖时的捉襟见肘，CaveAgent支持依赖感知并行，允许代理通过可执行代码在几轮内分发复杂的相互依赖工具链，同时保证效率与正确性。

相比采用内化运行时的传统基于代码方法，CaveAgent将运行时开放为双向接口，允许开发者随时直接注入任意变量并检索结构化、可操作的对象，实现了真正的状态互操作性。

为了弥合大语言模型与可执行环境的鸿沟，CaveAgent引入了变量与函数注入的统一抽象。

Python对象与函数被视为运行时环境的一等公民。对于函数，系统自动提取签名、类型提示与文档字符串；对于变量，提取名称、类型与可选描述。

这些元数据被聚合注入系统提示词，为模型提供清晰的API参考，而不暴露实现细节或原始值。注入不仅仅是描述，更是实实在在的命名空间映射。一旦注入，对象立即成为执行环境中的全局符号。模型可以直接在有状态对象上调用方法（如 `processor.process(data)`），这极大地增强了可组合性，允许模型自然地链接方法调用与操作对象属性，镜像了标准编程实践。

虽然双流架构解耦了推理与存储，但在两者间建立受控的信息流至关重要。

CaveAgent实施了动态上下文同步机制。默认情况下，语义流对运行时流是盲的。可见性必须通过执行输出来显式获得。

要检查运行时状态，代理必须生成代码打印摘要（如 `print(df.head())`）。这强制执行了一种主动注意力机制：代理有意识地选择运行时状态的哪一部分与当前推理步骤相关，仅将该切片拉入Token上下文。

为了防止意外的冗长输出（如打印百万行列表）导致上下文溢出，系统引入了观察整形（Observation Shaping）层。

运行时捕获标准输出并施加长度约束函数。当输出超出限制时，系统不进行静默截断，而是注入特定的元指令，提示代理修改代码使用摘要方法。

这种反馈循环教会代理高效地与持久化状态交互，优先选择简洁且最相关的信息。

安全性是通过基于抽象语法树（AST）的静态分析来保障的。

系统将生成的代码解析为树结构，并依据模块化规则集进行验证。

导入规则（ImportRule）封锁未授权模块（如 `os`, `subprocess`），函数规则（FunctionRule）禁止危险调用（如 `eval()`, `exec()`），属性规则（AttributeRule）防止通过内部属性（如 `__builtins__`）绕过沙箱。

违规操作会触发结构化的错误反馈而非系统崩溃，例如将 `SecurityError` 返回给语义流，使代理能够自我修正，确保交互的连续性。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYr7aZViaYBQZV57ROJYF8NtxhUn2eHm9cJJWiaMUhP8aiasf2GUOJB2o6ibA/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYrTw56H8xXH7pnPFDeRU8ibb5MfOj9Ida8lFoib61amXeNaChCWTKsMcJg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYricXmlvcfhPGIO7SJhjygjGCic4QHqKMCYJIYL9gicxAsXVWicKmfLO5lLQ/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYrC7wcqdaT3gB6QxZBSMibr92O5ojKhv3exU72alibDDd7U6frq3017bSA/640?wx_fmt=png&from=appmsg)

这种架构不仅适用于单智能体，更开辟了运行时中介的多智能体协作新路径。

不同于传统框架中代理通过有损、高延迟的文本消息传递进行协调，CaveAgent允许代理通过直接状态操作进行交互。

监督代理可以通过编程方式向子代理的运行时注入变量，动态改变其环境或任务上下文，从而精确控制行为。

多个代理可以在统一的共享运行时上操作，实现隐式同步：当一个代理修改共享对象（如城镇模拟中的全局天气实体）时，该变化即刻被所有对等体感知。

这多智能体协作从复杂的序列化对话网络转变为精确、可验证的状态流。

### **状态化管理的卓越性能优势**

在广泛的基准测试中，CaveAgent展现了压倒性的性能优势。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYrFQtNx7FSAN2aDK99x38WOYMcNxVth4ZhPrabAEHBS8Xnl6sV6ThOcQ/640?wx_fmt=png&from=appmsg)

在Tau-bench这一涵盖零售与航空领域的动态多轮对话基准上，CaveAgent在12个实验设置中的11个里超越了标准JSON函数调用范式，涵盖了从30B到1000B参数的各类开源与闭源模型。

DeepSeek-V3.2与Gemini 3 Pro等SOTA模型平均提升了5.3%与6.1%，证明该框架通过将状态管理卸载到确定性代码运行时，打破了即便是最强语义推理者的性能天花板。

这种优势在状态密集型的零售领域尤为显著。

Tau-bench的零售任务涉及复杂的交易修改与政策检查，要求跨多轮保持高保真的状态一致性。

标准范式在此受困于序列化开销，导致幻觉频发。

CaveAgent在Qwen3与Kimi K2等模型上实现了两位数的增长。这验证了状态化运行时管理有效消除了因重复文本序列化复杂数据对象（如购物车或退款政策）而引发的错误。

更令人瞩目是，较小的代码专用模型Qwen3-Coder（30B）在零售任务中展现了最大的相对提升（+13.5%），使其能够匹敌大得多的通用模型。

这确认了CaveAgent有效利用了LLM固有的编码能力，让代码中心模型专注于逻辑生成而非纠缠于冗长的上下文追踪。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYr8559Zq2UPg7sbrYdlEW1gpseUpzXzQpcln0ZfvBM15jnWy6dYdVT2g/640?wx_fmt=png&from=appmsg)

在评估原子函数执行精度的伯克利函数调用排行榜（BFCL）上，CaveAgent同样表现出色。

DeepSeek-V3.2在标准JSON范式下难以处理并行调用场景（准确率仅53.1%），因为其训练偏差倾向于顺序执行。

而在CaveAgent框架下，无需任何提示干预，其性能提升了约41%，直接跃升至94.0%。

通过利用Python代码，CaveAgent天然支持并行执行，同时保留推理工具间依赖的能力，解决了JSON方法在推理深度与执行并行性之间的冲突。

30B参数的Qwen3-Coder在装备该框架后，取得了94.4%的平均分，击败了庞大的GPT-5.1并追平了Claude Sonnet 4.5。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYr4vGVOFHFjibkHAJuFFtrLhqWicCENlxkpPXV1qNmeCic7ysy0cuPs20KQ/640?wx_fmt=png&from=appmsg)

针对状态化管理的深度评估通过三个维度展开：Python类型熟练度、多变量操作能力以及多轮长程交互的鲁棒性。

在类型熟练度测试中，模型对简单类型、对象类型及科学类型（DataFrame、ndarray）的操作准确率均达到了96.5%至100%，验证了基于代码操作复杂数据的可行性。

在多变量测试中，即便并发变量数扩展至25个，顶尖模型仍保持了100%的准确率，显示出CaveAgent架构在工作记忆容量上的优越扩展性。

在跨度达40轮的智能家居与金融账户长程场景中，DeepSeek-V3.2保持了完美准确度，证明了通过持久化运行时代码交互实现可靠、可验证代理行为的潜力。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYrV3HXOec9Szu9FCnDia73ibxriapuGPSAErwmqMMiat7SOEoQC7kdtF5cLQ/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYrsfRxiaxibduJpI7wqR8iaGJ5aySkhDEpCb0t2ahUX6pe5DkyKQsc61Sjg/640?wx_fmt=png&from=appmsg)

Token效率研究进一步量化了CaveAgent的经济性。

在物联网控制、金融分析与电商操作等领域，CaveAgent将总Token消耗降低了28.4%，同时将任务成功率从94.6%提升至100%。

这种效率收益源于交互轮次的减少。传统函数调用需要为每个依赖操作进行单独的请求-响应循环，导致提示词Token随对话历史迅速积累。

CaveAgent生成Python代码在单次执行中解决多重依赖，将总步骤数从236缩减至145，进而减少了32.7%的提示词Token。更重要的是，通过变量引用而非反复序列化全量数据状态，CaveAgent自然降低了多轮交互的Token开销。

在数据密集型场景的案例研究中，优势更加惊人。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoyHicCuKnQmZib2iaFZrJ8GUYrR4MBGxia3NtYunibeFkt3pVopYvwcEMxajNShpAdfEFyKXicxgIe0FKYw/640?wx_fmt=png&from=appmsg)

对于包含数据查询、统计分析与可视化的30个任务，CaveAgent在数据查询任务上实现了100%的准确率，仅消耗123K Token，通过直接将查询结果存储在运行时变量中规避了上下文积累。

相比之下，JSON函数调用与CodeAct风格均因试图将完整数据集序列化到对话历史中而导致上下文溢出失败。

在可视化任务中，CaveAgent保持了90%的准确率，仅消耗405K Token，而CodeAct风格虽然有代码执行能力，但因需打印输出以提取结果，消耗了约100万Token且仅获40%准确率。

直接变量存储与检索在数据密集型任务上将Token消耗降低了59%，使CaveAgent能够处理那些会导致其他架构完全崩溃的大规模数据任务。

这一系列实验无可辩驳地证明，持久化运行时环境是构建能够处理现实世界数据处理工作负载的鲁棒智能体系统的关键方向。

从零售退款的复杂逻辑到金融数据的高频分析，CaveAgent通过代码即行动与状态即对象的深度融合，为大语言模型装上了真正的手与海马体，使其从单纯的文本生成者进化为具备连续性、逻辑性与可操作性的运行时算子。

参考资料：

https://arxiv.org/abs/2601.01569

https://github.com/acodercat/cave-agent

  

END

‍‍

[![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozz7fwicJ1vuRVkBsUqFp9AoxCQzIyECeCK50mcyicW1MY6JONjrSGYQ2P8wTQS9L7OA3U3EhlFNQPA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247487173&idx=1&sn=8860cb7487215f5869c13e134821dc2a&scene=21#wechat_redirect)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4Lct0eC9OInUTV3Zd1Ld4Y7TZ9PpxUkp0ibH7PxHls5xuBEBKwpDZ2cvBw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4LcYy0gSUDfBojibibCKNJ0TyoiccdVs3hFTGGTLpp89vCoRJ3sedDZV6WMg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)