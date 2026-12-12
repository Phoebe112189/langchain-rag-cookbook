---
eid: 48c315696a01
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:CUDA
- core:H100
- storage:HBM
- storage:HBM3
- storage:GDDR6
- storage:GDDR7
- M7:NVIDIA
- M7:英伟达
- M7:亚马逊
priority: 8
research_type: T3
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:08'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKFDNOIKAlkPsIW2BNb5fCYltBuEZIlrtpoABlqPyH1QARcse01PQXUBuU0ymsbgRyibGA9NVhNl5Q/0?wx_fmt=jpeg)

英伟达芯片成为首批遭受位翻转攻击的GPU——GPUhammer是第一个在板载GPU内存中实现位翻转的软件。但可能不会是最后一个
===============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKFDNOIKAlkPsIW2BNb5fCYpjcobGstcON7zLH57fRrepZzNGkiayUTtFKXo4q3qsxv9m4DwVTMPLA/640?wx_fmt=jpeg&from=appmsg)

Nvidia 建议其某条 GPU 产品线的客户采取缓解措施，将性能降低高达 10%，以保护用户免受黑客攻击，避免其破坏工作项目并可能导致其他危害。

此举是为了回应一组学术研究人员演示的针对英伟达 RTX A6000 的攻击。RTX A6000 是一款广泛用于高性能计算的 GPU，可从许多云服务中获得。研究人员发现的一个漏洞使该 GPU 容易受到 Rowhammer 攻击，Rowhammer 是一种利用存储数据的 DRAM 芯片模块的物理弱点进行攻击的攻击类型。

Rowhammer 允许黑客通过快速反复访问（或敲击）特定物理行的内存单元来更改或破坏内存中存储的数据。通过反复敲击精心选择的行，攻击会导致相邻行发生位翻转，这意味着数字 0 会被转换为 1，反之亦然。到目前为止，Rowhammer 攻击仅针对用于一般计算任务的 CPU 内存芯片进行过演示。

就像灾难性的脑损伤
---------

  

---

上周，随着研究人员公布 GPUhammer 的出现，情况发生了改变。这是首次已知成功的针对独立 GPU 的 Rowhammer 攻击。传统上，GPU 用于渲染图形和破解密码。近年来，GPU 已成为高性能计算、机器学习、神经网络和其他人工智能应用等任务的主力。没有哪家公司比英伟达 (Nvidia) 更能从人工智能和高性能计算 (HPC) 的繁荣中获益，该公司上周成为首家估值达到 4 万亿美元的公司。研究人员表示，虽然研究人员仅演示了针对 A6000 的攻击，但该攻击很可能对英伟达的其他 GPU 也有效。

研究人员的概念验证漏洞能够篡改用于机器学习的深度神经网络模型，这些模型可用于自动驾驶、医疗保健应用以及用于分析核磁共振扫描的医学成像等领域。GPUHammer 会翻转模型权重指数中的一位——例如 y 中的一位，其中浮点数表示为 x 乘以 2 y 。单个位翻转可以将指数值增加 16。结果导致模型权重发生惊人的 2 16次方改变，模型准确率从 80% 降至 0.1%，多伦多大学助理教授、展示此次攻击的学术论文（https://gururaj-s.github.io/assets/pdf/SEC25\_GPUHammer.pdf）合著者 Gururaj Saileshwar 表示。

“这就像在模型中引发灾难性的脑损伤：只需一次比特翻转，准确率就会从 80% 降至 0.1%，使其变得毫无用处，”Saileshwar 在一封电子邮件中写道。“在准确率如此下降的情况下，自动驾驶汽车可能会错误地分类停车标志（将停车标志误认为限速 50 英里/小时的标志），或者无法识别行人。医疗保健模型可能会误诊患者。安全分类器可能无法检测到恶意软件。”

作为回应，Nvidia建议用户实施一项防御措施，该措施可能会使整体性能降低高达 10%。在研究人员研究的机器学习推理工作负载中，性能下降对“3D U-Net ML 模型”的影响最大。该模型用于一系列 HPC 任务，例如医学成像。

性能下降是由于 GPU 和内存模块之间的带宽减少造成的，研究人员估计减少了 12%。此外，无论工作负载如何，整体内存容量也会损失 6.25%。对于访问大量内存的应用程序来说，性能下降幅度最大。

研究人员学术论文中的一张图表提供了所测试工作负载的开销细目。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFDNOIKAlkPsIW2BNb5fCYWVoNfj3k0uYkFXKeWpCe2GuEoCVmnrYFW4CvrNn7dXfpbYL8Micv09Q/640?wx_fmt=png&from=appmsg)

在 A6000 GPU 中启用 ECC 进行 MLPerf 推理和 CUDA 样本基准测试的开销。图片来源：Lin 等人。

  

Rowhammer 攻击会对家庭或办公室中典型的笔记本电脑或台式电脑的内存构成威胁，但近年来大多数 Rowhammer 研究都集中在云环境中的威胁。这是因为这些环境通常会将同一个物理 CPU 或 GPU 分配给多个用户。恶意攻击者可以在云实例上运行 Rowhammer 代码，从而有可能篡改 CPU 或 GPU 代表其他云客户处理的数据。Saileshwar 表示，亚马逊网络服务 (AWS) 以及 Runpod 和 Lambda Cloud 等小型提供商都提供 A6000s 实例。（他补充说，AWS 启用了一项防御措施，可以阻止 GPUhammer 运行。）

不是你父母的 Rowhammer
----------------

  

---

Rowhammer 攻击难以实施，原因有很多。首先，GPU 访问的是位于 GPU 板上的 GDDR（图形双倍数据速率）数据，而不是独立于访问它们的 CPU 的 DDR（双倍数据速率）模块。典型的 GDDR 板内数千个存储体的专有物理映射与 DDR 存储体完全不同。这意味着成功攻击所需的锤击模式也完全不同。进一步使攻击复杂化的是，GPU 的物理地址不会暴露，即使是特权用户也无法获取，这使得逆向工程更加困难。

GDDR 模块还具有高达四倍的内存延迟和更快的刷新率。Rowhammer 利用的物理特性之一是，对 DRAM 行的访问频率增加会干扰相邻行的电荷，从而导致相邻行发生位翻转。延迟越高，位翻转就越难引发。GDDR 模块还包含专有的缓解措施，可以进一步阻止 Rowhammer 攻击。

为了回应 GPUhammer 的攻击，Nvidia 上周发布了一份安全通知，提醒用户注意一项名为系统级纠错码 (ECC) 的保护措施。ECC 的工作原理是使用所谓的内存字，在内存芯片内的数据位旁边存储冗余控制位。CPU 和 GPU 使用这些内存字来快速检测和纠正翻转的位。

基于 Nvidia Hopper 和 Blackwell 架构的 GPU 已启用 ECC。其他架构的 GPU 默认未启用 ECC。启用防御机制的方式因架构而异。对于数据中心专用的 Nvidia GPU，可以通过带外方式检查设置，使用系统的 BMC（基板管理控制器）和 Redfish 等软件来检查“ECCModeEnabled”状态。也可以使用带内方式检查 ECC 状态，即使用系统 CPU 探测 GPU。

但这种保护也有其局限性，正如 Saileshwar 在一封电子邮件中解释的那样：

> 在 A6000 等 NVIDIA GPU 上，ECC 通常使用 SECDED（单比特错误校正，双比特错误检测）代码。这意味着单位错误会在硬件中自动纠正，而双比特错误会被检测并标记，但不会被纠正。到目前为止，我们检测到的所有 Rowhammer 位翻转都是单位错误，因此 ECC 足以起到缓解作用。但是，如果 Rowhammer 在 ECC 代码字中引发 3 个或更多位翻转，ECC 可能无法检测到，甚至可能导致误纠和静默数据损坏。因此，使用 ECC 作为缓解措施就像一把双刃剑。

Saileshwar 表示，其他 Nvidia 芯片也可能容易受到同样的攻击。他特别提到了 Nvidia Ampere 系列中基于 GDDR6 的 GPU，这些 GPU 用于机器学习和游戏。较新的 GPU，例如 H100（配备 HBM3）或 RTX 5090（配备 GDDR7），都具有片上 ECC 功能，这意味着错误检测功能直接内置于内存芯片中。

“这可能能够更好地抵御位翻转，”Saileshwar 说道。“然而，这些保护措施尚未针对有针对性的 Rowhammer 攻击进行彻底测试，因此，虽然它们可能更具弹性，但尚不能排除存在漏洞的可能性。”

自Rowhammer 被发现以来的十年间，GPUhammer 是第一个能够翻转独立 GPU 内部位的变种，也是第一个攻击 GDDR6 GPU 内存模块的变种。GPUhammer 之前的所有攻击都针对 CPU 内存芯片，例如 DDR3/4 或 LPDDR3/4。

其中包括这款 2018 年的 Rowhammer 变体。虽然它使用 GPU 作为攻击目标，但目标内存仍然是 LPDDR3/4 内存芯片。GDDR 内存的规格有所不同。它遵循不同的标准，并焊接在 GPU 板上，而 LPDDR 则位于独立于 CPU 的硬件芯片中。

除了Saileshwar之外，GPUhammer背后的研究人员还包括多伦多大学的Chris S. Lin和Joyce Qu。他们将于下个月在2025年Usenix安全会议上展示他们的研究成果。

Dan Goodin