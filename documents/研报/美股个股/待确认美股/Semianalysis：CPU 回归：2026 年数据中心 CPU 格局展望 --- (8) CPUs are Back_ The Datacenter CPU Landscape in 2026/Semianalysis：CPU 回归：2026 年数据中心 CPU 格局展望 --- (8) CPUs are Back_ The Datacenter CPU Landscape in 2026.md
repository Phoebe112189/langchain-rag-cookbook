# CPUs are Back: The Datacenter CPU Landscape in 2026

# CPU 回归：2026 年数据中心 CPU 格局

RL and Agent Usage, Context Memory Storage, DRAM Pricing Impacts, CPU Interconnect Evolution, AMD Venice, Verano, Florence, Intel Diamond Rapids, Coral Rapids, Arm Phoenix $^ +$ Venom, Graviton 5, Axion

强化学习（RL）与智能体应用、上下文内存存储、DRAM 价格影响、CPU 互连演进、AMD Venice、Verano、Florence、Intel Diamond Rapids、Coral Rapids、ArmPhoenix $^ +$ Venom、Graviton 5、Axion

GERALD WONG AND DYLAN PATEL

GERALD WONG 和 DYLAN PATEL

FEB 10, 2026 2026 年 2 月 10 日 ∙PAID ∙付费内容

![](images/080516d22fb185033e799bf8464c7c47b2cef8e2c6c7e30238845293a25aa478.jpg)

![](images/24b87b1778936abfa2dce0dc7239ec43808e3ba853665df1d48eec7fcee0478f.jpg)

![](images/61d1bc20070e5909620e9f9130443ab70a60d776ba7d94759c7da2d2a739c2e4.jpg)

![](images/180f2e82b35f186603d907d7c7a24bb92b21146886cfc8f82d41d05d9c8b2b08.jpg)

Since 2023, the datacenter story has been simple. GPUs and networking are king. The arrival and subsequent explosion of AI Training and Inference have shifted compute demands away from the CPU. This meant that Intel, the primary supplier of server CPUs, failed to ride the wave of datacenter buildout and spending. Server CPU revenue remained relatively stagnant as hyperscalers and neoclouds focused on GPUs and datacenter infrastructure.

⾃ 2023 年以来，数据中⼼的故事⼀直很简单：GPU和⽹络是核⼼。AI训练与推理的出现及随后的爆发式增⻓，将计算需求从 CPU转移。这意味着服务器 CPU的主要供应商英特尔未能赶上数据中⼼建设和⽀出的浪潮。随着超⼤规模云⼚商（Hyperscalers）和新型云服务商（Neoclouds）将重点转向 GPU 和数据中⼼基础设施，服务器 CPU的营收⼀直处于相对停滞状态。

At the same time, the same hyperscalers have been rolling their own ARM-based datacenter CPUs for their cloud computing services, closing off a significant addressable market for Intel. And within their own x86 turf, Intel’s lackluster execution and uncompetitive performance to rival AMD has further eroded market share. Without a competent AI accelerator offering, Intel was left to tread water while the rest of the industry feasted.

与此同时，这些超⼤规模云⼚商⼀直在为⾃⼰的云计算服务开发基于 ARM 架构的数据中⼼ CPU，从⽽封闭了英特尔的⼀个重要潜在市场。⽽在其⾃⾝的 $\mathbf { \delta X 8 6 }$ 领地内，英特尔乏善可陈的执⾏⼒以及⾯对竞争对⼿ AMD时缺乏竞争⼒的性能，进⼀步侵蚀了其市场份额。由于缺乏有竞争⼒的 AI加速器产品，当⾏业其他公司⼤快朵颐时，英特尔只能在原地踏步。

Over the last 6 months this has changed massively. We have posted multiple reports to Core Research and the Tokenomics Model about soaring CPU demand. The primary drivers we have shown and modeled are reinforcement learning and vibe coding’s incredible demand on CPUs. We have also covered major CPU cloud deals by multiple vendors with AI labs. We also have modeling of how many CPUs of what types are

在过去的 6 个⽉⾥，这种情况发⽣了巨⼤变化。我们已在 Core Research 和Tokenomics 模型中发布了多份关于 CPU 需求飙升的报告。我们展⽰并建模的主要驱动因素是强化学习和“氛围编程（” vibe coding）对 CPU的巨⼤需求。我们还报道了多家供应商与 AI实验室达成的重⼤ CPU 云服务交易。此外，我们还对部署了多少数量、何种类型的 CPU进⾏了建模。

![](images/b70e0725e4fed6569efe54ebcae64b91766cd31330a09af2200a703ff031f3b2.jpg)  
DCAI   
($B)

![](images/1a9e59eab557ba10b573ced1453bd94848430f8f88ef3b49ad5f7dd287fbdeff.jpg)

Segment Revenue

Segment Op Income

Segment OM%

# Strong Sustainable Demand, Working with Customers to Support Needs Beyond 2026

intel.

However, Intel’s recent rallies and changing demand signals in the latter part of 2025 have shown that CPUs are now relevant again. In their latest Q4 earnings, Intel saw an unexpected uptick in datacenter CPU demand in late 2025 and are increasing 2026 capex guidance on foundry tools and prioritizing wafers to server from PC to alleviate supply constraints in serving this new demand. This marks an inflection point in the role of CPUs in the datacenter, with AI model training and inference using CPUs more intensively.

然⽽，英特尔最近的复苏以及 2025 年后期不断变化的需求信号表明，CPU如今再次变得举⾜轻重。在最新的第四季度财报中，英特尔发现 2025 年底数据中⼼ CPU 需求出现意外增⻓，因此正在上调 2026 年代⼯设备的资本⽀出指引，并优先将晶圆供应从PC转向服务器，以缓解满⾜这⼀新需求时的供应限制。这标志着 CPU 在数据中⼼⻆⾊中的转折点，AI 模型的训练和推理正在更密集地使⽤ CPU。

![](images/9fa374372e1b870e60bb49652f7a1e202290a92e49b05bdd698197bf9ca638a2.jpg)  
Datacenter CPU Core Count Trend. Source: SemiAnalysis Estimates

数据中⼼CPU核⼼数趋势。来源：SemiAnalysis估算

2026 is an exciting year for the datacenter CPU, with many new generations launching this year from all vendors amid the boom in demand. As such, this piece serves to paint the CPU landscape in 2026. We lay the groundwork, covering the history of the datacenter CPU and the evolving demand drivers, with deep dives on datacenter CPU

architecture changes from Intel and AMD over the years.

2026 年对数据中⼼ CPU⽽⾔是令⼈兴奋的⼀年，在需求激增的背景下，各⼤⼚商都将于今年推出众多新⼀代产品。因此，本⽂旨在描绘 2026 年的 CPU 市场格局。我们将奠定基础，涵盖数据中⼼ CPU的历史和不断演变的需求驱动因素，并深⼊探讨英特尔和 AMD多年来在数据中⼼ CPU 架构上的变⾰。

We then focus on the 2026 CPUs, with comprehensive breakdowns on Intel’s Clearwater Forest, Diamond Rapids and AMD’s Venice and their interesting convergence (and divergence) in design, discussing the performance differences and previewing our CPU costing analysis.

随后，我们将重点关注 2026 年的 CPU，全⾯解析英特尔的 Clearwater Forest、Diamond Rapids 以及 AMD 的 Venice，探讨它们在设计上有趣的趋同（与分歧），讨论性能差异，并预告我们的 CPU 成本分析。

Next, we detail the ARM competition, including NVIDIA’s Grace and Vera, Amazon’s Graviton line, Microsoft’s Cobalt, Google’s Axion CPU lines, Ampere Computing’s merchant ARM silicon bid and their acquisition by Softbank, ARM’s own Phoenix CPU design and look at Huawei’s home grown Kunpeng CPU efforts.

接下来，我们将详细介绍 ARM 领域的竞争情况，包括 NVIDIA 的 Grace 和 Vera、亚⻢逊的 Graviton 系列、微软的 Cobalt、⾕歌的 Axion CPU 系列、AmpereComputing 的商⽤ ARM 芯⽚⽅案及其被软银收购的情况、ARM ⾃家的 PhoenixCPU设计，并探讨华为⾃主研发的鲲鹏 CPU进展。

For our subscribers, we provide our datacenter CPU roadmap to 2028 and detail the datacenter CPUs beyond 2026 from AMD, Intel, ARM and Qualcomm. We then look ahead to what the future looks like for datacenter CPUs, discuss the effects of the DRAM shortage, what NVIDIA’s Bluefield-4 Context Memory Storage platform means for the future of general purpose CPUs, and the key trends to look out for in the CPU

对于我们的订阅⽤⼾，我们提供了截⾄ 2028 年的数据中⼼ CPU 路线图，并详细介绍了 AMD、英特尔、ARM 和⾼通在 2026 年之后的数据中⼼ CPU 规划。随后，我们将展望数据中⼼ CPU的未来前景，讨论 DRAM短缺的影响，分析 NVIDIA 的Bluefield-4 上下⽂内存存储（Context Memory Storage）平台对通⽤ CPU 未来的意义，以及未来 CPU市场和 CPU设计中值得关注的关键趋势。

# The Role and Evolution of Datacenter CPUs

# 数据中心 CPU 的角色与演进

The PC Era PC 时代

![](images/7c0936fca39fad1c84af21646105aece5fcb7bfcb8c04a667dcba4a3bd22d831.jpg)

Intel Pentium Pro. Source: Intel

英特尔奔腾Pro。来源：英特尔

The modern version of the datacenter CPU can be traced back to the 1990s following the success of Personal Computers in the prior decade, bringing basic computing into the home. As PC processing power grew with Intel’s i386, i486 and Pentium generations, many tasks normally computed by advanced workstation and mainframe computers from the likes of DEC and IBM were instead done on PCs at a fraction of the cost. Responding to this need for higher performance “mainframe replacements”, Intel began to release PC processor variants that had more performance and larger caches for higher prices, starting with the Pentium Pro in 1995 that had multiple L2 cache dies co-packaged with the CPU in a Multi-Chip Module (MCM). The Xeon brand then followed suit in 1998, with the Pentium II Xeons that similarly had multiple L2 cache dies added to the CPU processor slot. While mainframes still continue today in the IBM Z lines used for bank transaction verifications and such, they remain a niche corner of the market that we will not cover in this piece.

现代数据中⼼ CPU的雏形可以追溯到 20 世纪 90 年代。在此之前的⼗年⾥，个⼈电脑（PC）⼤获成功，将基础算⼒带⼊了千家万⼾。随着英特尔 i386、i486 和奔腾（Pentium）系列处理器性能的不断增强，许多原本由 DEC 和 IBM 等公司的先进⼯作站及⼤型机处理的任务，开始转由成本仅为其⼀⼩部分的 PC 来完成。为了响应这种对⾼性能“⼤型机替代品”的需求，英特尔开始发布性能更强、缓存更⼤且价格更⾼的 PC处理器变体。这⼀进程始于 1995 年的 Pentium Pro，它通过多芯⽚模块（MCM）技术将多个 L2 缓存晶圆与 CPU封装在⼀起。随后，⾄强（Xeon）品牌于1998 年问世，当时的 Pentium II Xeon 同样在 CPU 插槽中额外增加了多个 L2 缓存晶圆。虽然⼤型机⾄今仍以 IBMZ系列的形式存在，⽤于银⾏交易验证等领域，但它们已成为市场中极其⼩众的部分，不在本⽂的讨论范围之内。

# The Dot Com Era

# 互联网泡沫时代

The 2000s brought the internet age, with the emergence of Web 2.0, e-mail, ecommerce, Google search, smartphones with 3G broadband data, and the need for datacenter CPUs to serve the world’s internet traffic as everything went online. Datacenter CPUs grew into a multi-billion dollar segment. On the design front, after the GHz wars were over with the end of Dennard scaling, attention shifted to multicore CPUs and increased integration. AMD integrated the memory controller into the CPU silicon, and high-speed IO (PCIe) came directly from the CPU as well. Multi-core

CPUs were especially suited for datacenter workloads, where many tasks could be run in parallel across different cores.

世纪初迎来了互联⽹时代，随着 、电⼦邮件、电⼦商务、⾕歌搜索、具备3G宽带数据功能的智能⼿机的兴起，以及万物互联背景下处理全球互联⽹流量的需求，数据中⼼ CPU发展成为了⼀个价值数⼗亿美元的细分市场。在设计⽅⾯，随着德纳德缩放定律（Dennard scaling）终结导致的主频（GHz）⼤战告⼀段落，注意⼒转向了多核 CPU和更⾼的集成度。AMD将内存控制器集成到了 CPU 芯⽚中，⾼速IO (PCIe) 也开始直接由 CPU 提供。多核 CPU 特别适合数据中⼼的⼯作负载，因为许多任务可以在不同的核⼼上并⾏运⾏。

We will detail the evolution of how these multiple cores are connected in the interconnect section below. Simultaneous Multi-Threading (SMT) was also introduced in this time by both AMD and Intel, partitioning a core into two logical threads that could operate independently while sharing most core resources, further improving performance in parallelizable datacenter workloads. Those looking for more performance would turn to Multi-socket CPU servers, with Intel’s Quick Path Interconnect (QPI) and AMD’s HyperTransport Direct Connect Architecture in their Opteron CPUs providing coherent links between up to eight sockets per server.

我们将在下⽂的互连部分详细阐述这些多核⼼连接⽅式的演变。在此期间，AMD和Intel还引⼊了同步多线程（SMT）技术，将⼀个核⼼划分为两个可以独⽴运⾏的逻辑线程，同时共享⼤部分核⼼资源，从⽽进⼀步提升了可并⾏化数据中⼼⼯作负载的性能。追求更⾼性能的⽤⼾则会转向多插槽 CPU服务器，Intel 的快速通道互连（QPI）和 AMD 在其 Opteron CPU 中采⽤的 HyperTransport 直连架构，为每台服务器多达⼋个插槽提供了缓存⼀致性链路。

# The Virtualization and Cloud Computing Hyperscaler Era

# 虚拟化与云服务超大规模运营商时代

The next major inflection point came with cloud computing in the late 2000s, and was the primary growth driver for datacenter CPU sales throughout the 2010s. Much like how GPU Neoclouds are operating today, computing resources began consolidating toward public cloud providers and hyperscalers such as Amazon’s Web Services (AWS)

as customers traded CapEx for OpEx. Spurred by the effects of the Great Recession, many enterprises could not afford to buy and run their own servers to run their software and services.

下⼀个重⼤转折点出现在 2000 年代后期的云计算领域，这也是整个 2010 年代数据中⼼ CPU销售的主要增⻓动⼒。正如当今 GPU新型云服务商（Neoclouds）的运作模式⼀样，随着客⼾将资本⽀出（CapEx）转为运营⽀出（OpEx），计算资源开始向亚⻢逊⽹络服务（AWS）等公有云提供商和超⼤规模运营商集中。在经济⼤衰退的影响下，许多企业⽆⼒购买和运⾏⾃⼰的服务器来承载其软件和服务。

Cloud computing offered a far more palatable “pay as you use” business model with renting compute instances and running your workloads on 3rd-party hardware, which allowed spending to dynamically adjust with usage that varied over time. This scalability was more favorable than procuring one’s own servers, which needed to be utilized fully at all times to maximize ROI. The Cloud also enabled more streamlined services to emerge, such as serverless computing from the likes of AWS Lambda that automatically allocates software to computing resources, sparing the customer from having to decide on the appropriate number of instances to spin up before running a particular task. With nearly everything handled by them behind the scenes, Clouds turned compute into a commodity.

云计算提供了⼀种更易于接受的“按需付费”商业模式，通过租赁计算实例并在第三⽅硬件上运⾏⼯作负载，使⽀出能够随时间变化的实际⽤量进⾏动态调整。这种可扩展性优于⾃⾏采购服务器，因为⾃有服务器需要时刻保持满负荷运⾏才能实现投资回报率（ROI）的最⼤化。云服务还促使了更精简服务的出现，例如 AWS Lambda 等⽆服务器计算，它能⾃动为软件分配计算资源，让客⼾⽆需在运⾏特定任务前纠结于该开启多少个实例。随着⼏乎所有后台事务都由云⼚商处理，云计算已将算⼒变成了⼀种商品。

![](images/10b8fd3ae5ea2c5c4db4af9d766f20065dfe38aa7c9a55fba5adaee7dfafaadd.jpg)  
Pat Gelsinger, VMware CEO 2012-2021, Intel CEO 2021-2024. Source: X   
@PGelsinger

帕特·基⾟格（Pat Gelsinger），2012-2021 年任 VMware ⾸席执⾏官，2021-2024

年任英特尔⾸席执⾏官。来源：X @PGelsinger

The key feature for a secure and resource efficient Cloud to work at all is CPU hardware virtualization. In essence, virtualization allows a single CPU to run multiple independent and secure instances of Virtual Machines (VMs) orchestrated through hypervisors such as VMware ESXi. Multi-core CPUs could be partitioned such that each VM would be assigned to a single core or logical thread, with the hypervisor able to migrate instances onto different cores, sockets or servers over the network to optimize for CPU utilization while keeping data and instructions secured from other instances operating on the same CPU.

实现安全且资源⾼效的云服务的关键特性是 CPU 硬件虚拟化。从本质上讲，虚拟化允许单个 CPU 通过 VMware ESXi 等虚拟机管理程序（Hypervisor）运⾏多个独⽴且安全的虚拟机（VM）实例。多核 CPU可以进⾏分区，从⽽将每个虚拟机分配给单个核⼼或逻辑线程；虚拟机管理程序能够通过⽹络将实例迁移到不同的核⼼、插槽或服务器上，以优化 CPU利⽤率，同时确保数据和指令与在同⼀ CPU上运⾏的其他实例保持安全隔离。

The need for virtualization for the cloud, combined with CPU designers implementing SMT to boost performance was eventually exploited with the Spectre and Meltdown vulnerabilities in 2018. When two instances ran on threads running on the same physical core, it was possible for an attacker to snoop and piece together data from the other thread using the CPU cores branch prediction functions, a performance boosting technique that guessed, fetched and executed instructions ahead of the running program to keep the CPU busy. With security in the cloud potentially compromised, providers rushed to disable SMT to stop the attack vector. Despite patches and hardware fixes, the performance loss of up to $30 \%$ without SMT would haunt Intel and show up in untimely design decisions down the road which we detail below.

云端对虚拟化的需求，结合 CPU 设计者通过实施 SMT（超线程技术）来提升性能的做法，最终在 2018 年被 Spectre（幽灵）和 Meltdown（熔断）漏洞所利⽤。当两个实例在同⼀个物理核⼼的线程上运⾏时，攻击者可以利⽤ CPU 核⼼的分⽀预测功能来窥探并拼凑来⾃另⼀个线程的数据。分⽀预测是⼀种性能提升技术，它通过预测、获取并提前执⾏指令来保持 CPU忙碌。由于云端安全可能受到威胁，供应商纷纷禁⽤ SMT 以阻断这⼀攻击路径。尽管后来有了补丁和硬件修复，但失去 SMT带来的⾼达 $30 \%$ 的性能损失⼀直困扰着英特尔，并体现在随后⼀系列不合时宜的设计决策中，我们将在下⽂详述。

# The AI GPU and CPU Consolidation Era

# AI GPU 与 CPU 的整合时代

Following the COVID boom that boosted internet traffic with way more Zoom calls, ecommerce and more time spent online, datacenter CPU growth was at an all-time high. In the five years leading up to ChatGPT’s launch in November 2022, Intel shipped over 100 Million Xeon Scalable CPUs to cloud and enterprise datacenters.

在新冠疫情引发的繁荣之后，随着 Zoom会议、电⼦商务以及上⽹时间的激增，互联⽹流量⼤幅增⻓，数据中⼼ CPU 的增⻓也达到了历史最⾼⽔平。在 2022 年 11 ⽉ChatGPT 发布前的五年⾥，英特尔向云端和企业数据中⼼交付了超过 1 亿颗⾄强可扩展（Xeon Scalable）CPU。

From then on, AI model training and inference serving would upend the CPU’s role in the datacenter, causing widespread changes in CPU deployment and design strategies. Computing AI models requires lots of matrix multiplication, an operation that can be easily parallelized and done at massive scales on GPUs which had large arrays of vector units originally used to render 3D graphics for games and visualizations.

从那时起，AI模型的训练和推理服务彻底颠覆了 CPU 在数据中⼼的⻆⾊，导致 CPU的部署和设计策略发⽣了⼴泛变化。计算 AI模型需要⼤量的矩阵乘法，这种操作极易并⾏化，并能在 GPU 上进⾏⼤规模运算。GPU拥有庞⼤的向量单元阵列，最初⽤于为游戏和可视化渲染 3D图形。

While accelerator nodes still used host CPUs, the highly structured and relatively simple compute requirements did not take advantage of the CPU’s ability to run branchy, latency sensitive code. And with tens of vector units compared with thousands on GPUs, performance and efficiency was 100-1000x worse on CPU, especially when AI-specific GPUs added MatMul focused Tensor Cores to the mix. Despite Intel’s efforts to add more vector and matrix support with doubled AVX512 ports and dedicated AMX accelerator engines, the CPU was relegated to a support role in the datacenter. However, the internet still had to be served while power in the datacenter got prioritized to GPU compute. As a result, CPUs evolved with the times

虽然加速器节点仍在使⽤主机 CPU，但⾼度结构化且相对简单的计算需求并未利⽤CPU运⾏分⽀密集、延迟敏感型代码的能⼒。与 GPU拥有的数千个向量单元相⽐，CPU仅有⼏⼗个，这导致其性能和效率要差 100 到 1000 倍，尤其是当针对 AI 优化的GPU加⼊了专注于矩阵乘法（MatMul）的 Tensor Core 之后。尽管英特尔努⼒通过增加双倍 AVX512 端⼝和专⽤ AMX加速引擎来增强向量和矩阵⽀持，但 CPU 在数据中⼼仍被降级为辅助⻆⾊。然⽽，在数据中⼼电⼒优先分配给 GPU 计算的同时，互联⽹服务仍需维持运⾏。因此，CPU 随时代演进，分化为了两⼤类别。

# Head Nodes 头节点

The head node CPU’s role is to manage the attached GPUs and keep them fed with data. High per-core performance with large caches and high bandwidth memory and IO are desired to keep tail latencies as low as possible. Dedicated designs such as NVIIDA’s Grace were made with coherent memory access for GPUs to utilize CPU memory as model context Key Value Cache expansions, requiring extremely high CPU to GPU bandwidth. For head nodes, 1 CPU is usually paired with 2 or 4 GPUs in each compute node. Examples include:

头节点 CPU的作⽤是管理连接的 GPU，并持续为其提供数据。为了尽可能降低尾部延迟，需要具备⼤容量缓存、⾼带宽内存和 IO 的⾼性能单核。像 NVIDIA Grace 这样的专⽤设计旨在实现 GPU的⼀致性内存访问，以便将 CPU 内存⽤作模型上下⽂键值缓存（KV Cache）的扩展，这需要极⾼的 CPU到 GPU带宽。对于头节点，每个计算节点中通常由 1 颗 CPU 搭配 2 或 4 颗 GPU。⽰例包括：

1 Vera CPU to 2 Rubin GPUs per superchip

每个超级芯⽚包含 1 颗 Vera CPU 和 2 颗 Rubin GPU

1 Venice CPU to 4 MI455X GPUs per compute tray

每个计算托盘包含 1 颗 Venice CPU 和 4 颗 MI455X GPU

1 Graviton5 CPU to 4 Trainium3 per compute tray

每个计算托盘包含 1 颗 Graviton5 CPU 和 4 颗 Trainium3

# Cloud-Native Socket Consolidation

# 云原生插槽整合

As GPUs hogged more datacenter power budgets, the need to serve the rest of the internet as efficiently as possible accelerated the development of “Cloud-Native” CPUs. The goal is maximum throughput and requests served per socket at the best efficiency (throughput per Watt). Instead of adding more, newer CPUs to boost total throughput, old, less efficient servers are decommissioned and replaced with a far smaller number of cloud-native CPUs that met the total throughput requirement while sipping a fraction of the power, lowering operating costs and freeing up power budget for more GPU compute.

随着 GPU占据了更多的数据中⼼功耗预算，以尽可能⾼的效率为互联⽹其他业务提供服务的需求，加速了“云原⽣”CPU 的发展。其⽬标是在最佳效率（每⽡特吞吐量）下，实现单插槽的最⼤吞吐量和请求处理能⼒。与其通过增加更多、更新的 CPU 来提升总吞吐量，不如将陈旧、低效的服务器退役，取⽽代之以数量少得多的云原⽣CPU。这些 CPU在满⾜总吞吐量需求的同时，功耗仅为原来的⼀⼩部分，从⽽降低了运营成本，并为更多的 GPU计算释放了电⼒预算。

![](images/37307d57f160020cc1598b20ce9c612e3321bd7154c37e9ca8aa4e8999f3522c.jpg)

Socket consolidation ratios of 10:1 or greater can be achieved. Millions of Intel Cascade Lake servers bought during the COVID cloud spend are being retired for the latest AMD and Intel CPUs that process at the same performance level but at less than a fifth of the power.

插槽整合率可达到 10:1 或更⾼。在新冠疫情期间云⽀出激增时购买的数百万台英特尔Cascade Lake服务器正被淘汰，取⽽代之的是最新的 AMD 和英特尔 CPU，后者在提供同等性能⽔平的同时，功耗不到前者的五分之⼀。

Design wise, these Cloud-native CPUs target higher core counts with area and power efficient medium-sized cores, and have less cache and IO capabilities compared to traditional CPUs. Intel brought their Atom cores to the datacenter with Sierra Forest. AMD’s Bergamo used a more area and power efficient layout of their Zen4 core. Power efficient ARM-based designs such as AWS Graviton saw great success, while Ampere Computing targeted cloud-native compute with the Altra and AmpereOne lines.

在设计⽅⾯，这些云原⽣ CPU旨在通过⾯积和功耗效率更⾼的中型核⼼来实现更⾼的核⼼数量，且与传统 CPU 相⽐，其缓存和 IO能⼒较弱。英特尔通过 Sierra Forest将其 Atom核⼼引⼊了数据中⼼。AMD的 Bergamo则采⽤了其 Zen4 核⼼在⾯积和功耗上更具效率的布局。基于 ARM的⾼效能设计（如 AWS Graviton）取得了巨⼤成功，⽽ Ampere Computing 则凭借 Altra 和 AmpereOne 系列瞄准了云原⽣计算市场。

# The RL and Agentic Era

# 强化学习与智能体时代

![](images/b2641e04922e5a09ea19ccd5e32c5790aca5adcc65df5fff3d3b2596f8e398e3.jpg)  
November 2025

![](images/eed4cb2580b75a4ebe42ef3bfd395cdce6f9001c4b35b9ed8e6795b0ab9fbe4c.jpg)  
November2025

![](images/7c6df433a812099a01422c054409011fc3e7d8421e3c075ae2444c609c479604.jpg)  
March 2025

Microsoft “Fairwater” GPU and CPU buildings. Source: Google Earth

微软“Fairwater” GPU 与 CPU 建筑群。来源：Google Earth

Now, CPU usage is accelerating again to support AI training and inference beyond head nodes. We can already see evidence of this in Microsoft’s “Fairwater” datacenters for OpenAI. Here, a 48MW CPU and storage building supports the main 295MW GPU cluster. This means tens of thousands of CPUs are now needed to process and manage the Petabytes of data generated by the GPUs, a use case that wouldn’t have otherwise been required without AI.

现在，CPU的使⽤率正再次加速增⻓，以⽀持头节点之外的 AI训练与推理。我们已经在微软为 OpenAI 建设的“Fairwater”数据中⼼中看到了这⼀证据。在那⾥，⼀座功率达 48MW 的 CPU与存储⼤楼为 295MW的主 GPU集群提供⽀持。这意味着现在需要数万颗 CPU来处理和管理由 GPU产⽣的数 PB 级数据，⽽如果没有 AI，这种应⽤场景原本是不需要的。

The evolution of AI computing paradigms has caused this increase in CPU usage intensity. In pretraining and model fine-tuning, CPUs are used to store, shard and index data to be fed to the GPU clusters for matrix multiplication. CPUs are also used for image and video decode in multimodal models, although more fixed function media acceleration is being integrated directly into GPUs.

AI计算范式的演进导致了 CPU使⽤强度的增加。在预训练和模型微调中，CPU ⽤于存储、分⽚和索引数据，以便将其馈送到 GPU集群进⾏矩阵乘法。CPU还⽤于多模态模型中的图像和视频解码，尽管更多的固定功能媒体加速正被直接集成到 GPU中。

![](images/597050aa01c38bb5f2fb39efb4a441dafe62d6025499f487a4a0b6877f43d51c.jpg)

Reinforcement Learning Training Loop. CPUs used in RL Environment (Green). Source: SemiAnalysis

强化学习训练循环。⽤于强化学习环境的 CPU（绿⾊）。来源：SemiAnalysis

Use of Reinforcement Learning techniques for model improvement increases CPU demand further. From our deep dive on Reinforcement Learning, we see that in an RL training loop, the “RL Environment” needs to execute the actions generated by the model and calculate the appropriate reward. To do this in areas such as coding and mathematics, lots of CPUs are needed in parallel to perform code compilation, verification, interpretation, and tool use. CPUs are also heavily involved in complex physics simulations and verifying generated synthetic data at high precision. The growing complexity of RL environments needed to scale models further thus necessitates large high-performance CPU clusters located close to the main GPU clusters to keep them busy and minimize GPU idle time. This increasing reliance on RL and CPUs in the training loop is creating a new bottleneck, as AI accelerators are improving in Performance per Watt at a far greater rate than CPUs, meaning a future GPU generation such as Rubin may require an even higher ratio of CPU to GPU

利⽤强化学习（RL）技术来改进模型进⼀步增加了对 CPU的需求。根据我们对强化学习的深⼊研究，在 RL 训练循环中，“RL环境”需要执⾏模型⽣成的动作并计算相应的奖励。为了在编程和数学等领域实现这⼀点，需要⼤量 CPU 并⾏执⾏代码编译、验证、解释和⼯具调⽤。CPU还⼤量参与复杂的物理模拟以及⾼精度的合成数据验证。随着进⼀步扩展模型规模所需的 RL环境⽇益复杂，必须在主 GPU集群附近部署⼤型⾼性能 CPU集群，以保持 GPU满载运⾏并最⼤限度地减少其闲置时间。这种在训练循环中对 RL和 CPU ⽇益增⻓的依赖正在形成⼀个新的瓶颈，因为 AI加速器的每⽡性能提升速度远⾼于 CPU，这意味着像 Rubin 这样的未来⼀代 GPU，其所需的CPU 与 GPU 功率⽐可能⽐上述 Fairwater 中看到的 1:6 ⽐例还要⾼。

![](images/c038434eb02e498bfdda57705de4e93fb58d4af71f434dd5df35447f5c33a716.jpg)

# Scaling Reinforcement Learning: Environments, Reward Hacking, Agents, Scaling Data

# 扩展强化学习：环境、奖励作弊、智能体、数据扩展

DYLAN PATEL AND AJ KOURABI

DYLAN PATEL 和 AJ KOURABI

· 2025年6月9日

Read full story

阅读全文

![](images/2f739c792bbb2b0927429e01b564434d1b923ac6603e0d53de81e9b132609f41.jpg)

On the inference side, the rise of Retrieval Augmented Generative (RAG) models that search and use the internet along with agentic models that invoke tools and query databases has significantly increased the need for general-purpose CPU compute to service these requests. With the ability to send out API calls to multiple sources, each agent can essentially use the internet far more intensively than a human can by doing simple Google searches. AWS and Azure are doing massive CPU buildouts of their own Graviton and Cobalt lines of CPUs as well as purchasing even more x86 general purpose servers for this stepfold increase in internet traffic.

在推理端，检索增强⽣成（RAG）模型（可搜索并利⽤互联⽹）以及代理模型（可调⽤⼯具和查询数据库）的兴起，显著增加了处理这些请求对通⽤ CPU 计算的需求。由于能够向多个源发送 API调⽤，每个代理对互联⽹的使⽤强度本质上远⾼于⼈类进⾏简单的 Google 搜索。AWS 和 Azure 正在⼤规模扩建其⾃有的 Graviton 和 Cobalt系列 CPU，并采购更多的 $\mathbf { \delta X 8 6 }$ 通⽤服务器，以应对互联⽹流量的这⼀阶梯式增⻓。

As we go through 2026, the demands on datacenter CPU and DRAM are only getting stronger. Frontier AI labs are running out of CPUs for their RL Training needs and are scrambling for CPU allocation by competing directly with the cloud providers for

commodity x86 CPU servers. Intel, facing the unexpected depletion of their CPU inventory, is looking to raise prices across their Xeon line while they ramp additional tools to shore up CPU production. AMD has been increasing their supply capability to grow and take share in a server CPU TAM it believes will grow in the “strong double digits” in 2026. We will discuss how the CPU landscape evolves beyond 2026 for our subscribers below.

步⼊ 2026 年，数据中⼼对 CPU和 DRAM的需求正变得愈发强劲。前沿 AI 实验室的RL（强化学习）训练需求正⾯临 CPU短缺，为了争夺 CPU 配额，他们正与云服务提供商直接竞争通⽤ x86 CPU 服务器资源。⾯对意料之外的 CPU库存枯竭，英特尔正寻求提⾼其⾄强（Xeon）全线产品的价格，同时增加设备投⼊以提升 CPU 产能。AMD则⼀直在增强供应能⼒，以期在 2026 年实现“强劲两位数”增⻓的服务端 CPU市场（TAM）中扩⼤份额。下⽂我们将为订阅者讨论 2026 年之后 CPU格局的演变。

# History of Multi-Core CPU Interconnects

# 多核 CPU 互连技术的历史

To appreciate the design changes and philosophies of the 2026 CPUs, we have to understand how multi-core CPUs work and the evolution of interconnects as core counts grew. With multiple cores comes the need to connect those cores together. Early dual-core designs such as Intel’s Pentium D and Xeon Paxville in 2005 simply consisted of two independent single cores, with core-to-core communication done offpackage via the Front Side Bus (FSB) to a Northbridge chip that also housed the memory controllers. AMD’s Athlon 64 X2, also in 2005, could be considered a true dual-core processor with two cores and an integrated memory controller (IMC) on the same die, allowing the cores to communicate with each other and to memory and IO controllers directly within the silicon through on-die NoC (Network on Chip) data

要领会 2026 年 CPU 的设计变⾰与理念，我们必须理解多核 CPU的⼯作原理，以及互连技术随核⼼数量增⻓⽽演进的过程。随着核⼼数量的增加，将这些核⼼连接在⼀起的需求也随之产⽣。2005 年早期的双核设计（如英特尔的 Pentium D 和 XeonPaxville）仅由两个独⽴的单核⼼组成，核间通信需通过前端总线（FSB）在封装外完成，连接到同样容纳内存控制器的北桥芯⽚。同年推出的 AMD Athlon 64 X2 则可被视为真正的双核处理器，它在同⼀晶圆上集成了两个核⼼和⼀个集成内存控制器（IMC），允许核⼼之间以及核⼼与内存、IO 控制器之间通过⽚上⽹络（NoC）数据总线在硅⽚内部直接通信。

![](images/3d0e500fa2aaa0a5815dcb8ecd1dd0a3df13fdc00b2169c225d8b41f599727e4.jpg)  
Tulsa Die Shot

INTEL Corporation

19 21 Aug O6 The Tulsa Processor JDG

![](images/20eb34c943d8383880fa86d89ffa3a840d2f05152495c62498a96e25dea9a2a9.jpg)

Intel Tulsa Die Shot. Source: Intel, Hot Chips 2006

Intel Tulsa 芯⽚照⽚。来源：Intel，Hot Chips 2006

Intel’s subsequent Tulsa generation included 16MB of L3 cache shared between the two cores and functions as an on-die core to core data fabric. As we will see later, these on-die data fabrics will become a crucial factor in datacenter CPU design as core

counts grow in the hundreds.

英特尔随后的 Tulsa 代处理器包含 16MB 的三级缓存，由两个核⼼共享，并充当⽚上核⼼间数据织⽹（data fabric）。正如我们稍后将看到的，随着核⼼数量增⻓到数百个，这些⽚上数据织⽹将成为数据中⼼ CPU 设计中的关键因素。

# Crossbar Limits 交叉开关限制

As designers tried to increase core counts further, they ran into scaling limits of these early interconnects. As minimal latency and uniformity was desired, crossbar designs were used in an all-to-all fashion, where every core has a discrete link to all other cores on die. However, the number of links increased greatly with more cores, increasing complexity.

随着设计⼈员试图进⼀步增加核⼼数量，他们遇到了这些早期互连技术的扩展瓶颈。由于追求极低的延迟和⼀致性，交叉开关（Crossbar）设计采⽤了全连接⽅式，即每个核⼼都拥有通往芯⽚上所有其他核⼼的独⽴链路。然⽽，随着核⼼数量的增加，链路数量急剧增多，导致复杂度⼤幅提升。

2 cores: 1 connection

2 核：1 条连接

4 cores: 6 connections   4 核：6 条连接   
6 cores: 15 connections   6 核：15 条连接  
8 cores: 28 connections   
8 核⼼：28 个连接

The practical limit for most designs ended at 4 cores, with higher core count processors achieved with multi-chip modules and dual-core modules that shared and L2 cache and data fabric socket between core pairs. The crossbar wiring is usually done in the metal lines above the shared L3 caches, saving area. Intel’s 6-core

⼤多数设计的实际限制⽌步于 4 核⼼，更⾼核⼼数的处理器是通过多芯⽚模块和双核模块实现的，这些模块在核⼼对之间共享⼆级缓存（L2 cache）和数据总线插槽。跨栏式（crossbar）布线通常在共享三级缓存（L3 cache）上⽅的⾦属层中完成，以节省⾯积。英特尔 2008 年推出的 6 核 Dunnington 处理器就采⽤了三个双核模块，并配备了 16MB的共享三级缓存。

![](images/04d704e7647da840e3f98e0ce79ee21188a03e9de558baec61fd541bc360358a.jpg)  
AMD Opteron Istanbul 6-core die. Source: AMD

AMD Opteron Istanbul 6 核芯⽚。来源：AMD

AMD launched their 6-core Istanbul in 2009 with a 6-way crossbar and 6MB L3. Their 12-core Magny-Cours in 2010 used two 6-core dies, with the 16-core Interlagos consisting of two dies each with four Bulldozer dual-core modules.

AMD 在 2009 年推出了拥有 6 个核⼼、采⽤ 6 路交叉开关（crossbar）和 6MB 三级缓存（L3）的 Istanbul 处理器。其 2010 年推出的 12 核 Magny-Cours 采⽤了两颗 6 核芯⽚，⽽ 16 核的 Interlagos则由两颗芯⽚组成，每颗芯⽚包含四个 Bulldozer 双核模块。

# Intel’s Ring Bus Intel 的环形总线（Ring Bus）

# On-die network: Ring Interconnect

· High BW Ring Interconnect

- Two counter rotating rings   
- Average latency / of unidirectional ring   
- 4X the BW of unidirectional ring   
- 4 protocol rings

- Data ring 32Bytes in each direction

· Simple arbitration rules

- Ring advances one stop per clock   
- “rotary rules": traffic on the ring wins arbitration   
- Ring stops shared by core/cache   
- Ring stops tagged as“even"/"odd" polarities   
- Ring stops only sink from a single ring/polaritypercycle   
-Ring trafic injector responsible for polarity match at target polarity

· Scalable fabric

- BW scales with ring stops   
- Simulated >250GB/s of interconnect BW

![](images/150d13a008096fec51dff0e06da305fc3850bf46bdb3cab89fa79fe72681cabe.jpg)

Nehalem-EX Architecture

Hot Chips 2009

![](images/87cb1608b7540624fc2e6f104d61c2984edbf3c9bf296b00bf1691ff54e3c396.jpg)

Intel Nehalem-EX Ring Interconnect. Source: Intel, Hot Chips 2009

Intel Nehalem-EX 环形互连。来源：Intel，Hot Chips 2009

To scale past this limit, Intel implemented a ring bus architecture with their Nehalem-EX (Beckton) Xeons in 2010, bringing 8 cores with integrated memory controllers and inter-socket QPI links into a single die. Implemented in earlier years within ATi Radeon GPUs and the IBM Cell processor, the ring bus arranges all nodes into a loop,

with ring stops integrated into the L3 cache slices and wiring in the metal layers above the cache. Caching and Home agents deal with memory snooping between cores and coherence with the memory controller.

为了突破这⼀限制，英特尔在 2010 年推出的 Nehalem-EX (Beckton) ⾄强处理器中实现了环形总线（ring bus）架构，将 8 个核⼼、集成内存控制器以及插槽间 QPI 链路整合到了单个芯⽚中。环形总线早年曾应⽤于 ATi Radeon GPU 和 IBM Cell 处理器，它将所有节点排列成⼀个环路，环形⽌点（ring stops）集成在 L3 缓存切⽚中，布线则位于缓存上⽅的⾦属层。缓存代理（Caching agents）和主代理（Homeagents）负责处理核⼼间的内存嗅探以及与内存控制器的相⼲性。

Data from each ring stop’s core and L3 cache slice is queued and injected into the ring, with data advancing one stop per clock to its target destination. This means core to core access latency is no longer uniform, with cores on opposite sides of the ring having to wait additional cycles compared to directly adjacent cores. To help with latency and congestion, two counter rotating rings are implemented, with the optimal direction of travel chosen based on address and ring loading. With wiring complexity now moderated, Intel could scale core counts to 8 on Nehalem-EX and 10 for Westmere-EX. However, scaling beyond that with a single ring would lead to problems with coherence and latency as the ring gets too long.

来⾃每个环形站点（ring stop）的核⼼和 L3 缓存切⽚的数据被排队并注⼊环中，数据每时钟周期前进⼀个站点到达⽬标⽬的地。这意味着核⼼到核⼼的访问延迟不再是均等的，与直接相邻的核⼼相⽐，位于环对侧的核⼼必须等待额外的周期。为了缓解延迟和拥塞，系统实现了两个反向旋转的环，并根据地址和环负载选择最佳传输⽅向。随着布线复杂度的降低，英特尔在 Nehalem-EX上将核⼼数量扩展到 8 个，在Westmere-EX 上扩展到 10 个。然⽽，由于环路过⻓会导致⼀致性和延迟问题，使⽤单环结构进⾏更⼤规模的扩展将⾯临困难。

# Ivy Bridge-EX Virtual Rings

# Ivy Bridge-EX 虚拟环

# Scalable On-die Interconnect

# Goal:

Scalable ring performance

Keep latency and area increase in check   
Improve performance

·3 virtual rings

North/South switches dynamically configure the

![](images/8d8ce2a79244bdd23334b01c6d198b6eb29326af8e8d18b2132778d5c1ae4daf.jpg)  
"Clockwise" Outer Ring

![](images/5c0ca8203c8b8aee89ffbc573d18130a01c841e7d117896412be653dbe4b9a28.jpg)

![](images/dfb379706eb5f43083da4b68c43a81a6495a20803c5b65a6d72f860737376569.jpg)  
"Counter-clockwise" Outer Ring

Intel Ivytown Virtual Rings. Source: Intel, Hot Chips 2014

Intel Ivytown 虚拟环。来源：Intel，Hot Chips 2014

To scale core count to 15 for the Ivy Bridge generation, Intel had to get clever with the routing topology. The cores are arranged in three columns of five, with three ‘virtual rings’ looping around the columns. Switches in the ring stops controlled the direction of travel along the half rings, creating a “virtual” triple ring configuration.

为了将 Ivy Bridge世代的核⼼数量扩展到 15 个，英特尔必须在路由拓扑结构上巧⽤⼼思。核⼼被排列成三列，每列五个，并有三个“虚拟环路”绕列循环。环路停靠点（ring stops）中的交换机控制着沿半环⾏进的⽅向，从⽽构建出⼀种“虚拟”三环配置。

# Haswell and Broadwell Dual Rings

# Haswell 和 Broadwell 双环形总线

# Haswell EP Die Configurations

![](images/0a75d560378731ba162abee0a524fc176d3f514a5bb8f44e0498a4e163c8b048.jpg)

![](images/4214d81b0fe5d1c2d2e404f5cf98d5eaa5d8f3937901da4fdb5a3bbcb432ede9.jpg)

<table><tr><td>Chop</td><td>Columns</td><td>Home Agents</td><td>Cores</td><td>Power (W)</td><td>Transitors (B)</td><td>Die Area (mm2)</td></tr><tr><td>HCC</td><td>4</td><td>2</td><td>14-18</td><td>110-145</td><td>5.69</td><td>662</td></tr><tr><td>MCC</td><td>3</td><td>2</td><td>6-12</td><td>65-160</td><td>3.84</td><td>492</td></tr><tr><td>LCC</td><td>2</td><td>1</td><td>4-8</td><td>55-140</td><td>2.60</td><td>354</td></tr></table>

![](images/e689c9cb8f4e686839faa3317bf38ad568fe5b1fbfd397e590fcb7520f1a1961.jpg)

12

Haswell HCC Dual Ring Bus. Source: Intel

Haswell HCC 双环形总线。来源：Intel

In 2014, Intel changed topologies yet again with the 18-core Haswell HCC die featuring dual independent counter rotating ring buses connected with a pair of bidirectional buffered switches. Memory controllers were split amongst the two rings, with the 8-core ring also housing the IO ring stops. The MCC die variant wrapped a single half-ring back on itself. Broadwell HCC, released in 2015, brought core counts up to 24 with dual 12-core ring buses.

2014 年，英特尔再次改变了拓扑结构，推出了拥有 18 核⼼的 Haswell HCC晶圆，其特点是采⽤了两个独⽴的、反向旋转的环形总线，并通过⼀对双向缓冲交换机连接。内存控制器被分配在两个环之间，其中 8 核环还容纳了 IO 环站。MCC 晶圆变体则将单个半环折回⾃⾝。2015 年发布的 Broadwell HCC通过双 12 核环形总线将核⼼数量提升⾄ 24 个。

The downside to stitching multiple rings together is the increased variability in core to core and memory access latency, especially so when cores on one ring are accessing the memory of the other ring. This Non Uniform Memory Access (NUMA) was detrimental to system performance for programs that are latency sensitive with high

core to core interactivity.

将多个环形总线缝合在⼀起的缺点是，核⼼与核⼼之间以及内存访问的延迟波动性增加，尤其是当⼀个环上的核⼼访问另⼀个环上的内存时。这种⾮统⼀内存访问（NUMA）对于那些对延迟敏感且核⼼间交互频繁的程序来说，会严重损害系统性能。

To help with this, Intel offered a “Cluster on Die” configuration option in the BIOS that treated the two rings as independent processors. The operating system would show the CPU being split into two NUMA nodes, each with direct access to half the local memory and L3 cache. Testing in CoD mode showed that latency within each ring stayed under 50ns while access to the other ring took over 100ns, illustrating the latency penalty of going through the buffered switches.

为了解决这⼀问题，英特尔在 BIOS中提供了⼀个名为“簇内分区（” Cluster on Die，简称 CoD）的配置选项，将这两个环形总线视为独⽴的处理器。操作系统会将该CPU显⽰为两个 NUMA 节点，每个节点都可以直接访问⼀半的本地内存和 L3 缓存。在 CoD模式下的测试表明，每个环内部的延迟保持在 50ns以下，⽽访问另⼀个环则需要超过 100ns，这说明了通过缓冲交换机所带来的延迟惩罚。

While these methods helped Intel increase core counts to 24, it was not an elegant nor scalable solution. Adding a third ring and two more sets of buffered switches would be too complicated and impractical, creating many NUMA clusters. A new interconnect architecture was required for more cores.

虽然这些⽅法帮助英特尔将核⼼数量增加到了 24 个，但这既不优雅，也不具备可扩展性。增加第三个环路和另外两组缓冲交换机将变得过于复杂且不切实际，并会产⽣许多 NUMA 集群。为了容纳更多核⼼，需要⼀种全新的互连架构。

# Intel’s Mesh Architecture

# Intel 的网格架构（Mesh Architecture）

# KNL Mesh Interconnect

![](images/ab6ee49042ab15d2c3171be047d7fe36d5ccbbcb46d32bf3dfcedb7bc86544ce.jpg)

# Mesh of Rings

Every row and column is a (half) ring   
YX routing: Go in Y → Turn → Go in X   
Messages arbitrate at injection and on turn

# Cache Coherent Interconnect

MESIF protocol $\digamma =$ Forward)   
Distributed directory to filter snoops

# Three Cluster Modes

is(1) All-to-All (2) Quadrant (3) Sub-NUMA Clustering

Intel Knights Landing Mesh Interconnect. Source: Intel, Hot Chips 2016

Intel Knights Landing ⽹格互连。来源：Intel，Hot Chips 2016

To solve the scalability problem, Intel adopted the mesh interconnect architecture used in their 2016 Xeon Phi “Knights Landing” processor for their mainline Skylake-X Xeon Scalable CPUs in 2017, bringing 28 cores in the XCC die. While core counts did not increase much over Broadwell, the design would form the base that would scale core counts over the next decade.

为了解决可扩展性问题，英特尔在其 2017 年推出的主流 Skylake-X Xeon 可扩展处理器中，采⽤了曾⽤于 2016 年 Xeon Phi “Knights Landing” 处理器的⽹格互连（meshinterconnect）架构，从⽽在 XCC芯⽚中实现了 28 个核⼼。尽管核⼼数量较Broadwell时代并没有⼤幅增加，但这⼀设计奠定了未来⼗年核⼼数量持续扩展的基础。

In a mesh architecture, cores are arranged in a grid, with each column and row connected with half rings, forming a 2D mesh array. Each mesh stop can house cores and L3 cache slices, PCIe IO, the IMC, and accelerators. Routing between cores is done in a circular manner, with data travelling in the vertical direction before moving horizontally across. The caching and home agents are now distributed across all the

ring stops along with their snoop filters for memory coherence across the network.

在⽹格（Mesh）架构中，核⼼排列成⽹格状，每⼀列和每⼀⾏都通过半环连接，形成⼀个⼆维⽹格阵列。每个⽹格节点（Mesh Stop）可以容纳核⼼与 L3 缓存切⽚、PCIeIO、内存控制器（IMC）以及加速器。核⼼之间的路由以循环⽅式进⾏，数据先在垂直⽅向传输，然后再⽔平移动。缓存代理（Caching Agent）和主代理（HomeAgent）连同⽤于维持全⽹内存⼀致性的监听过滤器（Snoop Filter），现在都分布在所有的环路节点上。

With a mesh network and multiple memory controllers on opposite sides of the die, memory access and core to core latency would vary significantly with large meshes. As with the earlier Cluster on Die approach, several clustering modes were offered that split the mesh into quadrants for Sub-NUMA Clustering (SNC), reducing average latencies at the expense of treating each processor as multiple sockets with smaller L3 and memory access pools for each NUMA node.

由于采⽤了⽹格⽹络（mesh network）且多个内存控制器分布在芯⽚相对的两侧，在⼤型⽹格结构中，内存访问和核⼼间延迟会产⽣显著差异。与早期的“⽚上集群”（Cluster on Die）⽅法类似，英特尔提供了多种集群模式，通过次 NUMA 集群（Sub-NUMA Clustering, SNC）将⽹格划分为四个象限，从⽽降低平均延迟。但这种做法的代价是将每个处理器视为多个插槽，导致每个 NUMA 节点的 L3 缓存和内存访问池变⼩。

In Knights Landing, each mesh stop housed two cores with a shared L2 cache. The mesh grid is 6 columns by 9 rows in size, with top and bottom rows more IO and MCDRAM. The mesh network runs on it’s own clock, and can dynamically adjust mesh clocks to save power. On Knights Landing, the mesh ran at 1.6GHz.

在 Knights Landing 中，每个⽹格节点（mesh stop）容纳两个核⼼，并共享⼆级缓存。⽹格阵列的⼤⼩为 6 列乘 9 ⾏，其中顶部和底部⾏更多地⽤于 IO 和MCDRAM。⽹格⽹络运⾏在独⽴的时钟频率上，并可以动态调整⽹格频率以节省功耗。在 Knights Landing 上，⽹格运⾏频率为 1.6GHz。

# Skylake-SP 28-core die

![](images/62f25de57e2f19f7e0b2772e586dc27efb6bb68cd531c6bae0a353636f02ab65.jpg)  
CHA-Caching and Home Agent;SF-SnoopFilter;LLC-Last Level Cache; SKXCore-SkylakeServer Core;UPl-IntelUltraPath Interconnect

Skylake-SP Mesh Diagram. Source: Intel

Skylake-SP ⽹格架构图。来源：Intel

With Skylake-X, the 28 cores are arranged in a 6x6 mesh with a north IO cap and 2 spots for the IMC on the sides. The mesh array is smaller due to the size of the cores, which added more L2 cache and an AVX-512 extension to the core for increased floating point performance. The die size would exceed the $2 6 \times 3 3 ~ \mathrm { { m m } }$ reticle limit if another row or column were to be added. With a smaller mesh and higher CPU frequencies of up to 4.5GHz, the mesh clock was increased to 2.4GHz, allowing similar

在 Skylake-X 中，28 个核⼼排列在 6x6 的⽹格（mesh）中，顶部设有北向 IO 盖板，两侧各有两个内存控制器（IMC）插槽。由于核⼼尺⼨的增⼤，⽹格阵列变得更⼩，这些核⼼增加了更多的 L2 缓存和 AVX-512 扩展，以提升浮点性能。如果再增加⼀⾏或⼀列，芯⽚尺⼨将超过 $2 6 \times 3 3 ~ \mathrm { { m m } }$ 的光刻掩模版（reticle）限制。凭借更⼩的⽹格和⾼达 4.5GHz的 CPU频率，⽹格时钟频率提升⾄ 2.4GHz，从⽽实现了与Broadwell 双环形总线（dual rings）相近的平均延迟。

The subsequent Cascade Lake and Cooper Lake processors brought minor changes with the same 28-core layout. As a side node, Intel made a 56-core dual die MCM in Cascade Lake-AP and cancelled a similar version for Cooper Lake CPX-4 in response to AMD’s datacenter return with EPYC.

随后的 Cascade Lake 和 Cooper Lake 处理器在保持相同的 28 核⼼布局基础上仅进⾏了微调。顺便提⼀下，为了应对 AMD 凭借 EPYC 重返数据中⼼市场，英特尔在Cascade Lake-AP 中推出了 56 核⼼的双芯⽚ MCM 封装版本，但随后取消了针对Cooper Lake CPX-4 的类似版本。

![](images/57bc93f016090de122fcb8553d9fd086112e4ee3a71cfa27b196a5529086cdb5.jpg)

The next Ice Lake generation benefited from a node shrink from 14nm to $1 0 \mathrm { n m }$ , allowing core counts to increase to 40 cores in a 8x7 mesh, the maximum within the reticle limit. However, the next generation Sapphire Rapids was still going to be on the same node and with more features. That placed Intel in a pickle with how to increase core counts again.

接下来的 Ice Lake 代际受益于从 14nm 到 $1 0 \mathrm { n m }$ 的制程缩减，使得核⼼数量增加到8x7 ⽹格结构下的 40 核，这已达到光刻掩模版极限（reticle limit）内的最⼤值。然⽽，再下⼀代的 Sapphire Rapids 仍将采⽤相同的制程节点，且具备更多功能。这让英特尔在如何再次提升核⼼数量的问题上陷⼊了困境。

# Disaggregated Mesh Across EMIB

# 跨 EMIB 的解构式网格

# Intel's Disaggregation Journey

![](images/b65e9a32060da4f36daff9625669134b2996940dcbcde3eea78be7477cc724ec.jpg)

![](images/edc4059aff1fd9dfd3a0c8466ecb305c023a326f1745a0ffa9f991ce1a1faafe.jpg)

![](images/35ea774abf8edb8bfaaa7ca85bacf7f7d1e960f10288b99179c6e97436c5e235.jpg)

![](images/79572a09bd013e7eea1bcb4bc5406bdd110c880969f3aea6542ba04184ae9966.jpg)

intel

Intel Xeon’s Disaggregation Journey to Chiplets. Source: Intel

Intel⾄强处理器向⼩芯⽚（Chiplets）演进的解构之路。来源：Intel

![](images/0936cabda34c3f78c41bbe593dc2f3a1547342f5d7b2273ff9d556153639017d.jpg)  
Sapphire Rapids XCC Topology. Source: Intel

Sapphire Rapids XCC 拓扑结构。来源：Intel

Sapphire Rapids added Advanced Matrix Extension (AMX) engines for matrix multiplication and AI, further increasing core area. That meant a single monolithic die would only fit 34 cores, a regression from Ice Lake. To increase core counts to 60, Intel had no choice but to split the cores across multiple dies again. However, they wanted to keep the silicon “logically monolithic”, such that the processor would appear and perform identically to a single die.

Sapphire Rapids增加了⽤于矩阵乘法和⼈⼯智能的加速矩阵扩展（AMX）引擎，进⼀步增⼤了核⼼⾯积。这意味着单个单体芯⽚只能容纳 34 个核⼼，较 Ice Lake 有所倒退。为了将核⼼数量提升⾄ 60 个，英特尔别⽆选择，只能再次将核⼼分散到多个芯⽚上。然⽽，他们希望保持芯⽚在“逻辑上是单体的”，从⽽使处理器的外观和性能表现都与单体芯⽚完全⼀致。

Thus, Sapphire Rapids debuted Intel’s EMIB advanced packaging technology to carry the mesh architecture across dies. Two pairs of mirrored 15-core dies were stitched together with a Modular Die Fabric, creating a much larger 8x12 mesh across four quadrants and nearly $1 6 0 0 ~ \mathrm { { m m } } 2$ of silicon. A double row of mesh stops were required for the IO to facilitate the increased data traffic between the doubled throughput of PCIe 5.0 and the new data accelerator blocks.

因此，Sapphire Rapids ⾸次采⽤了英特尔的 EMIB 先进封装技术，将 Mesh 架构跨芯⽚延伸。两对镜像的 15 核⼼芯⽚通过模块化芯⽚织⽹（Modular Die Fabric）缝合在⼀起，在四个象限内构建了⼀个更⼤的 $8 \mathrm { x } 1 2 \mathrm { M e s h }$ ⽹络，硅⽚总⾯积接近 1600$\mathrm { m m } ^ { 2 }$ 。为了应对 PCIe 5.0 翻倍的吞吐量以及新增数据加速器模块带来的巨⼤数据流量，IO 部分需要采⽤双排 Mesh 节点（Mesh Stops）。

With a much larger mesh spanning multiple dies, average core to core latencies deteriorated to 59ns from Skylake’s 47ns. To avoid using the mesh network as much as possible, Intel increased the private L2 cache for each core to 2MB, resulting in more L2 cache on die than L3 cache (120MB vs 112.5MB). Sub-NUMA Clustering (SNC) was also recommended more with each die treated as its own quadrant.

由于采⽤了跨越多个晶圆的更⼤⽹格结构，平均核⼼间延迟从 Skylake 的 47ns 恶化⾄59ns。为了尽可能减少对⽹格⽹络的使⽤，英特尔将每个核⼼的私有⼆级缓存（L2cache）增加到了 2MB，导致晶圆上的⼆级缓存总量超过了三级缓存（120MB 对⽐112.5MB）。此外，⼦ NUMA 集群（SNC）也得到了更⼴泛的推荐，每个晶圆都被视为⼀个独⽴的象限。

While a first for Intel in going to chiplets, Sapphire Rapids was infamous for its multiyear delay and numerous revisions. Perhaps due to performance problems getting the mesh to function across EMIB or from other execution issues, the final version made it all the way to stepping E5 before release in early 2023. Original roadmaps slated it for 2021.

虽然 Sapphire Rapids是英特尔⾸次采⽤⼩芯⽚（chiplet）设计，但它却因⻓达数年的延期和⽆数次的修订⽽臭名昭著。或许是由于⽹格架构（mesh）在跨 EMIB连接时存在性能问题，或是其他执⾏层⾯的失误，最终版本在 2023 年初发布前，步进（stepping）⼀路改到了 E5。⽽最初的路线图曾计划在 2021 年发布。

The subsequent Emerald Rapids update in late 2023 kept the same core architecture and node, but reduced the die count to 2. With less silicon area spent on the EMIB die to die links, Intel were able to increase core counts from 60 to 66 (up to 64 enabled for yield) while also nearly tripling L3 cache to 320MB. We wrote more about the design decisions here.

随后的 Emerald Rapids 更新于 2023 年底发布，保留了相同的核⼼架构和制程节点，但将芯⽚数量减少到 2 个。由于在 EMIB芯⽚间互连上消耗的硅⾯积减少，英特尔得以将核⼼数量从 60 个增加到 66 个（出于良率考虑，最多启⽤ 64 个），同时将 L3 缓存增加了近三倍，达到 320MB。我们在这⾥撰写了更多关于该设计决策的内容。

![](images/f6bb04d5403dac7e8052c09cf4e5102a4af8e8dbdbdca465639ec158b14c9480.jpg)

# Intel Emerald Rapids Backtracks on Chiplets – Design, Performance & Cost

# Intel Emerald Rapids 在 Chiplet 路径上的倒退— 设计、性能与成本

DYLAN PATEL, GERALD WONG, AND 3 OTHERS

DYLAN PATEL, GERALD WONG 以及其他 3 位作者

· 2023年5月3日

Read full story

阅读全文

![](images/564fd90fc076603a729e9f9dcb7b40e45665256858a6d80675c28cc111e19cf6.jpg)

# Heterogeneous Disaggregation on Xeon 6

# Xeon 6 上的异构解耦

Intel° Xeon? 6 Processors | 6700 and 6900 Platform Series

Shared underlying platform delivering new levels of hardware optimization

![](images/59d9c54af9c433180667bd91d552e18da72e74aa5bab6e9b9f2275e68715323a.jpg)  
Intel@ Xeon@ 6700-series

![](images/ef58779484c49f6114861b48938cec10ec4f403cd176ea12171e9dba594d0695.jpg)

![](images/953504d0a3cee41eb20e5c0e87713000458707b972e3e11d9d4c98cc1c2f3a5c.jpg)  
Intel@ Xeon@ 6900-series

![](images/7e0c4e7e4b55ec4325cdb746347ff106a4963cfc48e1ecdaf4efbe48c5452b54.jpg)

![](images/5da4e548f9e1e6e9c02e078514b7299d1226671fcc2c8b5dc84af212eb8320d3.jpg)  
Xeon 6 Compute and I/O Die Diagrams. Source: Intel

⾄强6计算与I/O芯⽚图⽰。来源：英特尔

Another benefit going to a multi-die chiplet design beyond going past the reticle limit is being able to mix and match dies and share designs across different variants and configurations. For the next Xeon 6 platform in 2024, Intel went for heterogeneous disaggregation by partitioning the $\mathrm { I } / \mathrm { O }$ away from the core and memory. Doing this allows the $\mathrm { I } / \mathrm { O }$ dies to stay on the older Intel 7 node while the compute dies moved to Intel 3. Intel could thus reuse the I/O IP developed from Sapphire Rapids while saving cost as I/O does not benefit as much from moving to more advanced nodes. At the same time, the compute dies can be mixed and matched with both P-core Granite Rapids and E-core Sierra Forest configurations with up to 3 compute dies on the top Granite Rapids-AP Xeon 6900P series, creating a large 10x19 mesh over 5 dies,

除了突破光刻掩模尺⼨限制外，采⽤多芯⽚芯粒（chiplet）设计的另⼀个好处是能够混合搭配芯粒，并在不同的变体和配置中共享设计。对于 2024 年推出的下⼀代⾄强 6（Xeon 6）平台，英特尔通过将 I/O 与核⼼及内存分离，实现了异构解耦。这样做可以让 I/O芯粒留在较旧的 Intel 7 ⼯艺节点上，⽽计算芯粒则迁移到 Intel 3。英特尔因此可以复⽤从 Sapphire Rapids 开发的 I/O IP，同时节省成本，因为 I/O 从迁移到更先进节点中获得的收益并不明显。与此同时，计算芯粒可以灵活搭配 P 核 GraniteRapids 和 E 核 Sierra Forest 配置，在顶级的 Granite Rapids-AP ⾄强 6900P 系列上最多可搭载 3 个计算芯粒，从⽽在 5 个芯粒上构建出⼀个巨⼤的 $1 0 \mathrm { x } 1 9$ ⽹格（mesh），连接 132 个核⼼，为了保证良率，其中最多启⽤ 128 个核⼼。

![](images/7d4a6c1d960f7768e425f3f3852ca07d582d05ea832ea8e133e71d7bd1d9dbe5.jpg)  
Xeon 6 Compute Die Mosaic. Clockwise from Top Left: UCC 44c, HCC 50c, HDCC 152c, LCC 20c. Source: Intel, SemiAnalysis Estimates

⾄强6计算芯⽚拼图。顺时针⽅向从左上起：UCC44核、HCC50核、HDCC152 核、LCC 20 核。来源：英特尔，SemiAnalysis 估算

On the 144-core Sierra Forest, the E-cores are grouped into 4-core clusters that share a common mesh stop, arranged in an 8x6 mesh with 152 cores printed and up to 144

cores active. Although Sierra Forest was made on a request from hyperscalers for a “cloud-native” CPU with lower TCO per core, Intel has admitted that adoption has been limited, with hyperscalers already adopting AMD and designing their own ARMbased CPUs, while Intel’s traditional enterprise customers were not interested in it. As a result, the dual-die 288-core Sierra Forest-AP (Xeon 6900E) SKUs did not make it to general availability, surviving as low volume off-roadmap parts to serve the few hyperscale customers that ordered it.

在拥有 144 个核⼼的 Sierra Forest上，E核被分为 4 核集群并共享⼀个⽹格停靠点（mesh stop），采⽤ 8x6 的⽹格布局，实际蚀刻核⼼数为 152 个，其中最多 144 个核⼼处于活跃状态。尽管 Sierra Forest 是应超⼤规模云⼚商（hyperscalers）的要求⽽开发的，旨在提供单核总拥有成本（TCO）更低的“云原⽣”CPU，但英特尔承认其采⽤率有限。超⼤规模云⼚商已经采⽤了 AMD的⽅案并开始设计⾃研的 ARM 架构CPU，⽽英特尔的传统企业级客⼾对其并不感兴趣。因此，双芯⽚封装、拥有 288 个核⼼的 Sierra Forest-AP (Xeon 6900E) 型号未能进⼊⼤规模通⽤市场，仅作为⾮路线图的⼩众产品，供应给少数订购了该产品的超⼤规模云客⼾。

# Clearwater Forest FailureClearwater Forest 的失败

![](images/0c99c3fc8b8c2644302219cb86ee9629a9bf1c5c7e17ab74ca4d92406c4a52cc.jpg)  
Twelve 24-core Clearwater Forest Compute Dies on 18A. Source: Intel, SemiAnalysis

基于 18A ⼯艺的 12 个 24 核 Clearwater Forest 计算芯⽚。来源：Intel，SemiAnalysis

The $\mathrm { I } / \mathrm { O }$ dies are also being reused in the upcoming Xeon $^ { 6 + }$ Clearwater Forest-AP Ecore processors. The compute dies debut Intel’s Foveros Direct hybrid bonding technology, stacking 18A core dies atop base dies containing the mesh, L3 cache and memory interface, bringing core counts up to 288. Vertical disaggregation allows the compute cores to move to the latest 18A logic process while keeping the mesh, cache

这些 I/O裸⽚也将被复⽤于即将推出的 Xeon $^ { 6 + }$ Clearwater Forest-AP E 核处理器。其计算裸⽚⾸次采⽤了英特尔的 Foveros Direct 混合键合技术，将 18A 制程的核⼼裸⽚堆叠在包含 Mesh⽹络、L3 缓存和内存接⼝的基础裸⽚之上，使核⼼数量提升⾄288 个。垂直解耦技术使得计算核⼼能够迁移⾄最新的 18A 逻辑⼯艺，同时将缩放效果较差的 Mesh、缓存和 I/O 保留在较旧的 Intel 3 节点上。

![](images/2cf4400304da61c262bbda6cee5529a73a72ff82934fe11a415cd86abfabf4b7.jpg)  
Clearwater Forest Performance Projections. Source: Intel

Clearwater Forest 性能预测。来源：Intel

However, Intel’s execution issues surface again with Clearwater Forest, delaying availability from $_ { \mathrm { H 2 } } \cdot _ { 2 5 }$ to $_ { \textrm { H 1 } 2 6 }$ . Intel blamed the delay on their Foveros Direct integration challenges, which is not surprising with such a complex server chip being the lead vehicle as Intel tries to figure out hybrid bonding. Perhaps as a result of this, the vertically disaggregated interconnect has a relatively low bandwidth at only 35GB/s per 4-core cluster in accessing the base die’s L3 and mesh network.

然⽽，英特尔的执⾏问题在 Clearwater Forest上再次显现，将其上市时间从 2025 年下半年推迟到了 2026 年上半年。英特尔将延迟归咎于其 Foveros Direct 封装技术的集成挑战，考虑到英特尔在尝试攻克混合键合（hybrid bonding）技术时，采⽤了如此复杂的服务器芯⽚作为先导产品，这⼀结果并不令⼈意外。或许正因如此，这种垂直解构的互连带宽相对较低，每个 4 核集群在访问底层基⽚（base die）的 L3 缓存和⽹格⽹络时，带宽仅为 35GB/s。

Despite a two-year gap with new core micro-architecture, new node, new advanced packaging and higher cost, Intel showed Clearwater Forest as being only $1 7 \%$ faster than Sierra Forest at the same core counts. With such limited performance gains despite much higher costs from low hybrid bonding yields, it is no wonder that Intel barely mentioned Clearwater Forest in their latest $\mathrm { Q } 4 ~ 2 5$ earnings. Our take is that Intel does not want to produce these chips in high volumes which hurt margins and would rather keep this as a yield learning vehicle for Foveros Direct.

尽管跨越了两年的时间，并采⽤了全新的核⼼微架构、新制程节点、先进封装以及更⾼的成本，英特尔展⽰的 Clearwater Forest 在同核⼼数量下仅⽐ Sierra Forest 快$1 7 \%$ 。考虑到混合键合（hybrid bonding）良率较低导致的成本⼤幅攀升，⽽性能提升却如此有限，也难怪英特尔在最近的 2025 年第四季度财报会议上⼏乎没有提及Clearwater Forest。我们的看法是，英特尔并不希望⼤规模量产这些会损害利润率的芯⽚，⽽更倾向于将其作为 Foveros Direct技术提升良率的试验⼯具。

# AMD’s Zen Interconnect Architecture

# AMD 的 Zen 互连架构

![](images/858d93797481a7d924d74ec535aed0f53182be1a056e4a7635129f276f873078.jpg)

# Intel® Xeon? Scalable Processor Family: Architected for the Data Center Implementation Matters

![](images/3494d1827d971afd7603e606e23ff0702e360d15ff6ab9521c200bd41f4232b7.jpg)

![](images/50233e10a520979ab8a80531405cdaefcf88e0201977c56817e60d90a23536db.jpg)  
Intel° Xeon? Scalable Processor Family Architected for the Data Center

■Single die implementation maximizes performance   
Optimized fordata sharingbetweenall threads ina socket   
Mesh architecture enables lowand consistent latencies   
Data center-specific features:

Upto8-socket support,AVX-512,QuickAssistTechnology,Trusted ExecutionTechnology，RAS,Innovation Engine

![](images/d6cf1f540c96c5bbbf9ff983186431880262b6e7b22108b1f1620909caa9e961.jpg)  
AMD Naplesnalysis Repurposed Desktop Dies for Server

■4 glued-together desktop dies   
Inconsistent performance and higher latencies due to dieto-die interconnect

Intel Press Workshops-June 2017

![](images/1ac4aa9afc1c98a3666700c22edcf125012095244d3a7528a2c0424ee8a3a554.jpg)

Intel Criticizing AMD’s Naples. Source: Intel

Intel 批评 AMD 的 Naples 架构。来源：Intel

AMD’s return to the datacenter CPU market with their EPYC Naples 7001 series in 2017 caused quite a stir, with Intel mocking the design as “Four glued-together desktop die” with inconsistent performance. In reality, the small design team at AMD had to be resourceful, and could only afford to tape out a single die that had to be used for both desktop PCs, server and even embedded with integrated 10Gbit Ethernet on the same die.

AMD 在 2017 年凭借 EPYC Naples 7001 系列重返数据中⼼ CPU 市场，这引起了不⼩的轰动，英特尔当时嘲讽该设计是“四个胶⽔粘在⼀起的桌⾯级模具”，性能表现不稳。⽽事实上，AMD当时规模较⼩的设计团队必须资源利⽤最⼤化，他们只负担得起设计并流⽚⼀款单⼀模具，且该模具必须同时兼顾台式机、服务器，甚⾄还要在同⼀芯⽚上集成 10Gbit以太⽹以⽤于嵌⼊式领域。

# An SoC for Multi-chip Architectures

![](images/1b3dbc61695e55bf3ed204ec2f88e2f8006127c18f3ddf09ee3dff60738043ea.jpg)

AMD Zeppelin SoC Architecture. Source: AMD, ISSCC 2018

AMD Zeppelin SoC 架构。来源：AMD，ISSCC 2018

Naples implemented a 4-die MCM with each “Zeppelin” die containing 8 cores, allowing AMD to exceed Intel’s 28 cores with 32. Each die holds 2 Core Complexes (CCX), with 4 cores and 8MB of L3 connected with a crossbar. An on-die Scalable Data Fabric enables inter-CCX communication. Infinity Fabric on Package (IFOP) links connected each die to the other 3 in the package, while Infinity Fabric Inter Socket (IFIS) links enabled dual-socket designs. Infinity Fabric enabled coherent memory sharing between dies, and was derived from their old HyperTransport technology.

Naples 采⽤了 4 芯⽚ MCM 架构，每个“Zeppelin”芯⽚包含 8 个核⼼，这使得 AMD能够以 32 核⼼超越英特尔的 28 核⼼。每个芯⽚包含 2 个核⼼复合物（CCX），每个CCX 拥有 4 个核⼼和 8MB 三级缓存，并通过交叉开关连接。芯⽚上的可扩展数据总线（Scalable Data Fabric）实现了 CCX 间的通信。封装内 Infinity Fabric（IFOP）链路将每个芯⽚与封装内的其他 3 个芯⽚相连，⽽插槽间 Infinity Fabric（IFIS）链路则⽀持双路设计。Infinity Fabric 实现了芯⽚间的内存⼀致性共享，该技术源⾃其早期的 HyperTransport 技术。

This architecture meant that there was no unified L3 cache and core-to-core latencies varied greatly, with multiple hops required to go from a core in a CCX on one die to a core in another die. A typical dual socket server ended having four NUMA domains.

Intra-CCX, Inter-CCX, Die-to-die MCM, Inter-Socket. Performance reflected this, as highly parallelizable tasks with minimal core to core and memory access such as rendering performed well, while memory and latency sensitive tasks that relied more on inter-core communication did poorly. As most software was also not NUMA aware, this gave Intel’s criticism a point for “inconsistent performance”.

这种架构意味着没有统⼀的 L3 缓存，且核⼼到核⼼的延迟差异巨⼤，从⼀个芯⽚（die）上 CCX ⾥的核⼼访问另⼀个芯⽚上的核⼼需要经过多次跳转。典型的双路服务器最终会产⽣四个 NUMA 节点：CCX内部、CCX 之间、芯⽚间 MCM 以及插槽之间。性能表现也反映了这⼀点：渲染等核⼼间通信和内存访问极少、且⾼度可并⾏的任务表现良好；⽽依赖核⼼间通信、对内存和延迟敏感的任务则表现不佳。由于当时⼤多数软件也不具备 NUMA 感知能⼒，这让英特尔对其“性能不稳定”的批评显得不⽆道理。

# EPYC Rome’s Centralized IOEPYC Rome 的集中式 IO

![](images/45140730caa7dab8655ecf3e3cf31f6d33bb1b3259feb58d1734c635fdf929a7.jpg)

Rome and Milan SoC Architecture. Source: AMD

Rome 和 Milan 的 SoC 架构。来源：AMD

The 2019 Rome generation saw a complete rethink of the die layout, taking advantage of heterogeneous disaggregation to create a 64-core part that far outstripped Intel who were still stuck at 28. Eight 8-core Core Compute Dies (CCD) surrounded a central $\mathrm { I } / \mathrm { O }$ die containing the memory and PCIe interfaces, with the CCDs moving to the latest TSMC N7 process while the I/O die stayed on GlobalFoundries’ $1 2 \mathrm { n m }$ . The CCDs still consisted of two 4-core CCXs, but now have no direct communication with each other. Instead, all inter-CCX traffic is routed through the $\mathrm { I } / \mathrm { O }$ die, where signals travel across the substrate over Global Memory Interconnect (GMI) links. This meant that Rome functionally appeared as sixteen 4-core NUMA nodes with only 2 NUMA domains.

2019 年的 Rome世代⻅证了芯⽚布局的彻底重构，利⽤异构解耦设计打造出了 64 核产品，远超当时仍停留在 28 核的 Intel。⼋个 8 核核⼼计算芯⽚（CCD）围绕着⼀个包含内存和 PCIe 接⼝的中央 I/O 芯⽚，其中 CCD采⽤了台积电最新的 N7 ⼯艺，⽽I/O 芯⽚则留在格芯（GlobalFoundries）的 $1 2 \mathrm { n m }$ ⼯艺。CCD 仍由两个 4 核 CCX 组成，但彼此之间不再直接通信。相反，所有 CCX间的流量都通过 I/O 芯⽚路由，信号通过全局内存互连（GMI）链路在基板上传输。这意味着 Rome 在功能上表现为⼗六个 4 核 NUMA 节点，但仅包含 2 个 NUMA 域。

VMs spun up on Rome had to be kept to 4 cores to avoid performance loss from crossdie communications, much like the prior Naples. This was addressed with the Milan generation in 2021 that increased CCX size to 8 cores by moving to a ring bus architecture, while reusing the same I/O die as Rome.

在 Rome架构上创建的虚拟机必须限制在 4 个核⼼以内，以避免跨芯⽚通信带来的性能损失，这与之前的 Naples架构⾮常相似。这⼀问题在 2021 年的 Milan世代得到了解决，该世代通过转向环形总线架构将 CCX规模扩⼤到 8 个核⼼，同时沿⽤了与Rome 相同的 I/O 芯⽚。

![](images/273be962aaae2973f28aa49bd178e73def1b31142f749b4faac3e22b34ea99fa.jpg)

# Scale-Out

Up to

12 “Zen 5c" CCDs

192 Cores ·384 Threads

AMD Turin-Dense. Source: AMD

AMD Turin-Dense。来源：AMD

Despite initial plans to adopt advanced packaging, AMD stuck to this familiar design for the next 2 generations as well, with 2022 Genoa moving to 12 CCDs and 2024 Turin with up to 16 CCDs on the 128-core EPYC 9755, all surrounding a central I/O die with upgraded DDR5 and PCIe5 interfaces.

尽管最初计划采⽤先进封装，但 AMD 在接下来的两代产品中仍坚持使⽤这⼀熟悉的设计：2022 年的 Genoa 增加到 12 个 CCD，⽽ 2024 年的 Turin 在 128 核的 EPYC9755 上拥有多达 16 个 CCD，所有这些都围绕着⼀个集成了升级版 DDR5 和 PCIe5接⼝的中央 I/O芯⽚。

The key benefit of this chiplet design is the scalability of core counts with just a single silicon tapeout. AMD only needs to design a single CCD to offer the full gamut of core counts across the SKU stack by including different numbers of CCDs. The small die area of each CCD also helps with yields and achieving earlier time to market when moving to a new process node. This contrasts with a mesh design that uses large reticle sized dies and requires multiple tapeouts for each core count offering with smaller meshes. Different CCD designs can also be swapped in while sharing the same IO die and socket platform, with AMD creating additional variants using the compact Zen 4c cores in Bergamo and Zen 5c cores for the 192-core Turin variant. We wrote about this new core variant for efficient cloud computing here. Disaggregation also allows smaller versions to be made with EPYC 8004 Siena processors using just 4 Zen

这种⼩芯⽚（chiplet）设计的核⼼优势在于，仅需⼀次芯⽚流⽚（tapeout）即可实现核⼼数量的可扩展性。AMD只需设计单个 CCD，通过集成不同数量的 CCD，即可在整个产品线中提供各种核⼼数量的 SKU。每个 CCD 较⼩的芯⽚⾯积也有助于提⾼良率，并在转向新⼯艺节点时缩短上市时间。这与采⽤⼤⾯积光罩尺⼨（reticlesized）芯⽚的⽹格（mesh）设计形成鲜明对⽐，后者需要为不同核⼼数量的⼩型⽹格进⾏多次流⽚。在共享相同 IO 芯⽚和插槽平台的前提下，还可以更换不同的 CCD设计，例如 AMD 利⽤紧凑型 Zen 4c 核⼼打造了 Bergamo，以及为 192 核 Turin 变体打造了 Zen 5c 核⼼。我们曾在此撰⽂介绍过这种⽤于⾼效云计算的新型核⼼变体。解耦设计还允许制造更⼩型的版本，例如 EPYC 8004 Siena处理器，它在 6 通道内存平台上仅使⽤了 4 个 Zen 4c CCD。

![](images/f91bd22b1560c85e1ce6ac51d814165509ebc04a1a76595e6a1c9ec47b432d3f.jpg)

Zen 4c: AMD’s Response to Hyperscale ARM & Intel Atom

Zen 4c：AMD 对超大规模 ARM 和英特尔 Atom 的回应

DYLAN PATEL AND GERALD WONG

DYLAN PATEL 和 GERALD WONG

· 2023年6月5日

Read full story 阅读全文

# Intel Diamond Rapids Architecture Changes

# Intel Diamond Rapids 架构变化

Targetedfor2026   
New platform called 《Oak Stream》

Two variants:8-ch and 16-ch   
PCIe Gen6

New SoC called 《Diamond Rapids)

Built on Intel 18A node   
Up to 4 compute tiles per CPU, 192 cores max   
500WTDP   
1S,2S,4S configuration   
Increased efficiency ofAMX

Native TF32,FP8 support

![](images/c8194a91356c04ab7039ceed9ce55d8f02839c9c4ea6c1bd7d26773f9463a705.jpg)

HEPiX TechWatch WG:CPU/GPU/AI

Diamond Rapids Overview. Source: HEPiX via @InstLatX64

Diamond Rapids 概览。来源：HEPiX，经由 @InstLatX64

At first glance, Diamond Rapids almost looks like a copy of AMD’s designs, with compute dies surrounding a central $\mathrm { I } / \mathrm { O }$ die. It seems that it was too difficult to grow a single mesh network beyond the 10x19 on Granite Rapids to further increase core count, meaning Intel finally succumbs to having multiple NUMA nodes and L3 domains. Four Core Building Block (CBB) dies flank two I/O and Memory Hub (IMH) dies in the middle.

乍⼀看，Diamond Rapids⼏乎像是 AMD 设计的翻版，计算芯⽚围绕着中央 I/O 芯⽚。看来，要在 Granite Rapids 的 $1 0 \mathrm { x } 1 9$ 规模之上进⼀步扩展单⼀⽹格⽹络（meshnetwork）以增加核⼼数量实在太难了，这意味着英特尔最终还是屈服于采⽤多个NUMA 节点和 L3 域的设计。四个核⼼构建模块（CBB）芯⽚侧⽴于中间的两个 I/O与内存枢纽（IMH）芯⽚两旁。

Within each CBB, 32 Dual Core Modules (DCM) on Intel 18A-P are hybrid bonded onto a base Intel 3-PT die containing the L3 cache and local mesh interconnect. To reduce the number of mesh stops and reduce network traffic, two cores now share a common L2 cache in each DCM, a design reminiscent of the Dunnington generation from 2008. While this means Diamond Rapids has 256 cores in total, it seems only up to 192 cores will be enabled for the mainline SKUs, with higher core counts

presumably reserved for off-roadmap orders due to lower yields.

在每个 CBB（计算构建模块）内部，基于 Intel 18A-P ⼯艺的 32 个双核模块（DCM）通过混合键合技术堆叠在包含 L3 缓存和本地 Mesh 互连的 Intel 3-PT 基础底层芯⽚上。为了减少 Mesh节点数量并降低⽹络流量，每个 DCM 中的两个核⼼现在共享⼀个公共 L2 缓存，这种设计让⼈联想起 2008 年的 Dunnington世代。虽然这意味着Diamond Rapids总共拥有 256 个核⼼，但主流型号似乎最多仅启⽤ 192 个核⼼，更⾼核⼼数的版本推测是由于良率较低⽽为路线图外的订单预留的。

The IMH dies contain the 16-channel DDR5 memory interfaces, PCIe6 with CXL3 support, and Intel datapath Accelerators (QAT, DLB, IAA, DSA).

IMH 晶⽚包含 16 通道 DDR5 内存接⼝、⽀持 CXL3 的 PCIe6 以及英特尔数据路径加速器（QAT、DLB、IAA、DSA）。

Interestingly, it seems that the die to die interconnect no longer requires EMIB advanced packaging, with long traces across the package substrate connecting each CBB die to both IMH dies, allowing each CBB direct access to the entire memory and IO interface without needing a second extra hop to the other IMH. This also ensures that only 2 cross-die hops are needed for any inter-CBB communication. As a result of moving away from advanced packaging and splitting the cores across 4 dies, we expect cross-CBB latencies to be appreciably worse off, with a large difference in latency compared to staying within the same die.

有趣的是，晶⽚间互连似乎不再需要 EMIB先进封装，⽽是通过跨越封装基板的⻓⾛线将每个 CBB晶⽚连接到两个 IMH 晶⽚，从⽽允许每个 CBB 直接访问整个内存和IO接⼝，⽽⽆需经过第⼆次额外跳转到另⼀个 IMH。这也确保了任何 CBB 间的通信仅需 2 次跨晶⽚跳转。由于放弃了先进封装并将核⼼分散在 4 个晶⽚上，我们预计跨CBB延迟将明显恶化，与留在同⼀晶⽚内相⽐，延迟差异巨⼤。

![](images/7bf94a5c7d4fe2f8f2b3c8760babe371a0ca4c9d02d38d83f41773bd16bd8e61.jpg)

Intel removes SMT on their P-cores. Source: Intel

英特尔在其 核上取消了超线程（ ）。来源：英特尔

Though worse latencies are problematic, the worst issue with Diamond Rapids is the lack of SMT. Spooked by the Spectre and Meltdown vulnerabilities that fundamentally affected Intel more than AMD, their core design team began designing P-cores without it, starting with Lion Cove in the 2024 client PC. Intel rationalized it at the time by claiming the area saved by removing SMT functionality would give better efficiency at the expense of raw throughput. This was fine for PC designs as they had integrated E-cores alongside that would help bolster multi-threaded performance.

尽管延迟变差是个问题，但 Diamond Rapids最严重的问题在于缺乏超线程（SMT）技术。受 Spectre和 Meltdown漏洞的影响（这些漏洞对英特尔的打击从根本上超过了 AMD），其核⼼设计团队开始设计不带超线程的 P 核，并从 2024 年客⼾端 PC 上的 Lion Cove架构开始实施。英特尔当时给出的理由是，移除 SMT功能所节省的⾯积将以牺牲原始吞吐量为代价换取更⾼的效率。这对于 PC设计来说尚可接受，因为它们集成了 E 核，可以帮助增强多线程性能。

However, maximum throughput matters for datacenter CPUs, severely handicapping Diamond Rapids. Compared to the current 128 core, 256 thread Granite Rapids, we expect the main 192 core, 192 thread Diamond Rapids to be only around $40 \%$ faster,

exposing Intel for another generation with lower performance than AMD.

然⽽，最⼤吞吐量对于数据中⼼ CPU⾄关重要，这严重限制了 Diamond Rapids 的竞争⼒。与⽬前拥有 128 核 256 线程的 Granite Rapids 相⽐，我们预计主流的 192 核192 线程 Diamond Rapids 性能提升仅在 $40 \%$ 左右，这将使英特尔在⼜⼀个世代中处于性能低于 AMD的境地。

In a late move, Intel has cancelled the mainstream 8-channel Diamond Rapids-SP platform entirely, leaving their highest volume core market without a new generation into at least 2028. While this helps streamline Intel’s bloated SKU stack, we feel this is the wrong move as general purpose compute for AI tool use and context storage uses more mainstream CPUs with good connectivity as opposed to massive performance per socket options.

英特尔在近期采取了⼀项出⼈意料的举措，完全取消了主流的 8 通道 DiamondRapids-SP平台，这导致其出货量最⼤的核⼼市场在⾄少 2028 年之前都将缺乏新⼀代产品。虽然此举有助于精简英特尔臃肿的 SKU堆栈，但我们认为这是⼀个错误的决定，因为⽤于 AI⼯具调⽤和上下⽂存储的通⽤计算更倾向于使⽤具备良好连接性的主流 CPU，⽽⾮追求单插槽极致性能的⽅案。

# AMD Venice Architecture Changes

# AMD Venice 架构变化

![](images/a3b1ee0c4fac1aa58617080ae487f71a43f58ba3160c9bade5de0770159d49f0.jpg)

AMD Venice die layout. Source: @HighYieldYT

AMD Venice 芯⽚布局。来源：@HighYieldYT

While Intel went away from EMIB, AMD finally adopts the equivalent advanced packaging technology for Venice, with high-speed short reach links connecting the CCDs to the $\mathrm { I } / \mathrm { O }$ die. We have the volumes for this in our Accelerator, HBM, and

在英特尔放弃 EMIB 的同时，AMD终于在 Venice处理器上采⽤了同等的先进封装技术，通过⾼速短距链路将 CCD 连接到 I/O芯⽚。我们在“加速器、HBM 及先进封装模型”中对这⼀出货量进⾏了估算。

The additional shoreline required for the CCD links takes up additional width, necessitating the central $\mathrm { I } / \mathrm { O }$ hub to be split into 2 dies. This creates another die to die hop to cross the different halves of the chip, forming another NUMA domain that Intel’s solution avoids. The $\mathrm { I } / \mathrm { O }$ dies now feature 16 memory channels in total, up from 12 in 2022’s Genoa. AMD also catches up to Intel in finally supporting Multiplexed memory for higher bandwidth, where 16-channel MRDIMM-12800 gives 1.64TB/s, $2 . 6 7 \mathrm { x }$ Turin.

由于 CCD链路需要额外的边缘空间（shoreline），这占⽤了更多的宽度，导致中央I/O枢纽必须拆分为 2 个裸⽚（die）。这使得跨越芯⽚不同区域时增加了另⼀个裸⽚间跳转（die to die hop），从⽽形成了英特尔⽅案所避免的另⼀个 NUMA 域。现在的I/O 裸⽚总共拥有 16 个内存通道，⾼于 2022 年 Genoa 的 12 个。AMD 终于也赶上了英特尔，开始⽀持多路复⽤内存（Multiplexed memory）以获得更⾼带宽，其中 16通道 MRDIMM-12800 可提供 1.64TB/s 的带宽，是 Turin 的 2.67 倍。

AMD has also moved to a mesh network within the CCD, with 32 Zen6c cores in a 4x8 grid, although there may be an additional spare core included for yield recovery. Eight TSMC N2 CCDs bring core counts to 256, a one-third increase from the 192-core Turin-Dense 3nm EPYC 9965. Zen6c receives the full 4MB L3 cache per core that was previously halved on Zen5c, creating large 128MB cache regions per CCD.

AMD 在 CCD 内部也改⽤了⽹格⽹络（mesh network），将 32 个 Zen6c 核⼼排列在4x8 的⽹格中，不过为了提⾼良率，可能还会额外包含⼀个备⽤核⼼。⼋个台积电 N2⼯艺的 CCD 使核⼼总数达到 256 个，相⽐ 192 核⼼的 3nm Turin-Dense EPYC 9965增加了三分之⼀。Zen6c每个核⼼都配备了完整的 4MB L3 缓存（此前在 Zen5c 上减半），从⽽在每个 CCD上形成了 128MB的超⼤缓存区域。

Lower core count and frequency optimized “-F” SKUs for AI head nodes will employ the same 12-core Zen6 CCD design used in their consumer desktop and mobile PC line for up to 96 cores across 8 CCDs. While this is a regression from the 128-core Turin-Classic 4nm EPYC 9755, it does bring $50 \%$ more cores than the high frequency

针对 AI头节点的低核⼼数和频率优化型“-F”系列 SKU，将采⽤与其消费级桌⾯和移动 PC 产品线相同的 12 核⼼ Zen6 CCD 设计，通过 8 个 CCD 实现最⾼ 96 核⼼。虽然这相⽐ 128 核⼼的 Turin-Classic 4nm EPYC 9755 有所倒退，但与⾼频 64 核⼼的EPYC 9575F 相⽐，其核⼼数增加了 $50 \text{‰}$

Lastly, 8 small dies can be seen beside the $\mathrm { I } / \mathrm { O }$ dies next to where the DDR5 interface exits. These are Integrated Passive Devices (IPD) that help smooth power delivery to the chip in the heavily $\mathrm { I } / \mathrm { O }$ dense area, where the SP7 package routing is saturated with memory channel fanout.

最后，在 DDR5 接⼝引出的 $\mathrm { I } / \mathrm { O }$ 芯⽚旁可以看到 8 个⼩裸⽚。这些是集成⽆源器件（IPD），旨在为 I/O密集区域提供平稳的供电，因为该区域的 SP7 封装布线已因内存通道扇出⽽趋于饱和。

![](images/bc4c40749b7585e3714dd882977b3ce7dc9b9a26db2e53eb1895bed932cc575d.jpg)  
AMD Venice Performance Claims. Source: AMD

AMD Venice 性能声明。来源：AMD

On the performance front, AMD claims the top 256-core variant is over $1 . 7 \mathrm { x }$ better in performance per watt than the top 192-core Turin in SPECrate $^ { \textregistered } 2 0 1 7 .$ _int_base, meaning an even higher performance per core thanks to the new Zen 6 core microarchitecture with higher Instructions per Clock (IPC). Zen 6 also introduces new

instructions for AI datatypes including AVX512_FP16, AVX_VVNI_INT8 and a new AVX512_BMM instruction for Bit Matrix Multiplication and bit reversal operations on the CPU’s floating point unit.

在性能⽅⾯，AMD 声称其顶配的 256 核型号在 SPECrate®2017_int_base 测试中的能效⽐（每⽡性能）是顶配 192 核 Turin 的 1.7 倍以上。得益于具有更⾼每时钟指令数（IPC）的新型 Zen 6 核⼼微架构，这意味着其单核性能也将进⼀步提升。Zen 6 还引⼊了针对 AI 数据类型的新指令，包括 AVX512_FP16、AVX_VVNI_INT8，以及⼀种⽤于在 CPU浮点单元上执⾏位矩阵乘法和位反转操作的新型 AVX512_BMM指令。

For BMM, the FPU registers store 16x16 binary matrices and computes BMM accumulates using OR and XOR operations. Binary matrices are far easier to compute than floating point matrices, and could offer large efficiency gains for software that can make use of it such as Verilog simulations. However, BMMs do not have sufficient precision for LLMs, and so we believe adoption of this instruction will be limited.

对于 BMM（⼆进制矩阵乘法），FPU 寄存器存储 16x16 的⼆进制矩阵，并使⽤ OR和 XOR操作计算 BMM累加。⼆进制矩阵⽐浮点矩阵更容易计算，并能为可以利⽤它的软件（如 Verilog仿真）提供巨⼤的效率提升。然⽽，BMM的精度不⾜以⽀持LLMs，因此我们认为该指令的应⽤范围将⽐较有限。

As AMD already enjoys significantly higher performance per core than Intel (96c Turin matches 128c Granite Rapids), the performance gap between AMD Venice and Intel Diamond Rapids will widen even more in the 2026 to 2028 generation of datacenter CPUs. Core to core latency on Venice should improve over Turin thanks to the new die to die interconnect and larger core domains.

由于 AMD 的单核性能已经显著⾼于英特尔（96 核的 Turin 与 128 核的 GraniteRapids 性能相当），在 2026 年⾄ 2028 年这⼀代数据中⼼ CPU 中，AMD Venice 与英特尔 Diamond Rapids之间的性能差距将进⼀步扩⼤。得益于全新的⽚间互连技术和更⼤的核⼼域，Venice的核间延迟相较于 Turin 预计将有所改善。

AMD is also doubling down where Intel is pulling out. While Intel cancels its 8- channel processor, AMD will introduce a new 8-channel Venice SP8 platform as a successor to the EPYC 8004 Siena line of low power, smaller socket offerings, while still bringing up to 128 dense Zen 6c cores to the table. With this, AMD will see large

AMD也在英特尔撤退的领域加倍下注。在英特尔取消其 8 通道处理器的同时，AMD将推出全新的 8 通道 Venice SP8 平台，作为 EPYC 8004 Siena 系列低功耗、⼩插槽产品的继任者，并依然能提供⾼达 128 个 Zen 6c密集型核⼼。凭借这⼀点，AMD将在英特尔的传统阵地——企业级市场获得⼤幅的市场份额增⻓。

# 2026 CPU Costing Analysis

# 2026 年 CPU 成本分析

AMD Venice Costing   

<table><tr><td>Variant</td><td>SP7-D</td><td>SP7-C</td><td>SP8-D</td><td>SP8-C</td></tr><tr><td>Compute Die Dense CCD32</td><td>8</td><td>0</td><td>4</td><td>0</td></tr><tr><td>Compute Die Classic CCD12</td><td>0</td><td>8</td><td>0</td><td>8</td></tr><tr><td>IO Die SP7</td><td>2</td><td>2</td><td>0</td><td>0</td></tr><tr><td>IO Die SP8</td><td>0</td><td>0</td><td>2</td><td>2</td></tr><tr><td>Active Silicon Cost</td><td colspan="4"></td></tr><tr><td>Advanced Packaging Cost</td><td colspan="4"></td></tr><tr><td>Advanced Packaging Yield</td><td colspan="4"></td></tr><tr><td></td><td colspan="4"></td></tr><tr><td>Testing Cost (ATE/SLT)</td><td colspan="4"></td></tr><tr><td>Test Pass Rate</td><td colspan="4"></td></tr><tr><td>Total Unit Cost</td><td colspan="4"></td></tr></table>

Active Silicon Cost   

<table><tr><td>Die</td><td>CCD32</td><td>CCD12</td><td>IO SP7</td><td>IO SP8</td></tr><tr><td>Node</td><td>N2</td><td>N2</td><td>N6</td><td>N6</td></tr><tr><td>Wafer Cost (Wfr+bump+sort)</td><td colspan="4"></td></tr><tr><td>Length</td><td colspan="4"></td></tr><tr><td>Width</td><td colspan="4"></td></tr><tr><td></td><td colspan="4"></td></tr><tr><td>GDPW</td><td colspan="4"></td></tr><tr><td>Sort Yield</td><td colspan="4"></td></tr><tr><td>Cost per Die</td><td colspan="4"></td></tr></table>

Advanced Packaging Cost   

<table><tr><td>Description</td><td>Cost</td></tr><tr><td>CoWoS-L Wafer Cost</td><td></td></tr><tr><td>Interposers Per Wafer</td><td></td></tr><tr><td>Silicon Bridges Per Interposer</td><td></td></tr><tr><td>Advanced Packaging Unit Cost</td><td></td></tr></table>

Packaging Cost   

<table><tr><td>Description</td><td>SP7</td><td>SP8</td></tr></table>

Total Packaging Unit Cost

AMD Venice BoM Costing. Source: SemiAnalysis Estimates sales@semianalysis.com

AMD Venice 物料清单（BoM）成本。来源：SemiAnalysis 估算

sales@semianalysis.com

SemiAnalysis offers detailed Bill of Materials costing based on our extensive knowledge of the supply chain. To understand exact die sizes, configurations, topologies, performance estimates and competitiveness with Hyperscaler ARM CPUs, please contact us at

Sales@SemiAnalysis.com for bespoke consulting and competitive analysis services. We have detailed costing and breakdowns of AMD Turin, Venice, Intel Granite Rapids, Diamond Rapids, NVIDIA Grace, Vera and hyperscale ARM CPUs from AWS, Microsoft, Google and more.

SemiAnalysis基于我们对供应链的⼴泛了解 提供详细的物料清单 （BOM） 成本分析。如需了解具体的芯片尺寸、配置、拓扑结构、性能估算，以及与超大规模云厂商(Hyperscaler）ARMCPU的竞争力对比，请通过Sales@SemiAnalysis.com联系我们,获取定制化咨询和竞争分析服务。我们拥有关于AMDTurin、Venice，IntelGraniteRapids、 Diamond Rapids NVIDIA Grace、 Vera 以及来⾃ AWS、 微软、 ⾕歌等公司的超大规模ARMCPU的详细成本核算与拆解资料。

![](images/c4cc4544ebd624f904061441229529e3775f2d6071d39e25f2ea5884371924a7.jpg)

Nvidia’s Grace CPU connections. Source: NVIDIA

Nvidia Grace CPU 连接⽰意图。来源：NVIDIA

![](images/eb8096a346cd62b7f2044a3ba3306accbb7794c29fde9bc676c1a119ce40b72c.jpg)

Nvidia Grace Scalable Coherency Fabric. Source: NVIDIA

Nvidia Grace 可扩展⼀致性架构。来源：NVIDIA

Unlike most of the general purpose CPUs covered in this article, Nvidia’s CPUs are designed with head nodes and Extended GPU Memory in mind, with NVLink-C2C as its party trick. This 900GB/s (bi-directional) high speed link allows the connected

Hopper or Blackwell GPU to access the CPU’s memory at full bandwidth, alleviating the low memory capacity limits of HBM with up to 480GB memory per Grace CPU. Grace also adopts mobile-class LPDDR5X memory to keep non-GPU power down while maintaining high bandwidths of 500GB/s on a 512-bit wide memory bus. The initial Grace Hopper superchips attached 1 Grace for each GPU, while the later Grace Blackwell generations shared the CPU across 2 GPUs. NVIDIA also offered a dual-Grace superchip CPU for HPC customers that require high memory bandwidth.

与本⽂涵盖的⼤多数通⽤ CPU 不同，Nvidia的 CPU在设计时就考虑到了头节点和扩展 GPU显存，⽽ NVLink-C2C则是其拿⼿好戏。这种 900GB/s（双向）的⾼速链路允许连接的 Hopper 或 Blackwell GPU 以全带宽访问 CPU 内存，通过每颗 GraceCPU⾼达 480GB的内存容量，缓解了 HBM内存容量低的限制。Grace还采⽤了移动级 LPDDR5X内存，在 512 位宽内存总线上保持 500GB/s⾼带宽的同时，降低了⾮GPU 部分的功耗。最初的 Grace Hopper 超级芯⽚为每个 GPU 配备了 1 颗 Grace，⽽后的 Grace Blackwell 世代则由 2 颗 GPU 共享 1 颗 CPU。此外，NVIDIA 还为需要⾼内存带宽的 HPC客⼾提供双 Grace 超级芯⽚ CPU。

Regarding the CPU cores, NVIDIA uses the high performance ARM Neoverse V2 design with 1MB of private L2 cache on a 6x7 mesh network housing 76 cores and 117MB of L3 cache, with up to 72 cores enabled for yield. Each Cache Switch Node (CSN) on the mesh stop connects up to 2 cores and L3 slices. NVIDIA emphasizes the high 3.2TB/s bisection bandwidth of the mesh network, showing Grace’s specialized focus on data flow rather than raw CPU performance.

在 CPU 核⼼⽅⾯，英伟达采⽤了⾼性能的 ARM Neoverse V2 设计，配备 1MB 专⽤⼆级缓存（L2 cache）。其 6x7 的⽹格⽹络（mesh network）容纳了 76 个核⼼和117MB三级缓存（L3 cache），为了保证良率，实际启⽤了最多 72 个核⼼。⽹格节点上的每个缓存交换节点（CSN）最多连接 2 个核⼼和三级缓存切⽚。英伟达强调了该⽹格⽹络⾼达 3.2TB/s的对分带宽，这表明 Grace更加专注于数据流，⽽⾮单纯的CPU原始性能。

On the performance side, Grace has a quirky microarchitectural bottleneck from the Neoverse V2 cores that makes it slow for unoptimized HPC code. From Nvidia’s Grace Performance Tuning Guide, optimizing large applications for better code locality can result in $50 \%$ speedups. This is due to limitations in the core branch prediction engine in storing and fetching instructions ahead of use. On Grace, instructions are organized

在性能⽅⾯，Grace 存在⼀个源⾃ Neoverse V2 核⼼的奇特微架构瓶颈，这导致其在运⾏未优化的 HPC 代码时速度较慢。根据英伟达的《Grace 性能调优指南》，针对更好的代码局部性优化⼤型应⽤程序可带来 $50 \%$ 的速度提升。这是由于核⼼分⽀预测引擎在预先存储和获取指令⽅⾯存在限制。在 Grace 上，指令被组织在 32 个 2MB的虚拟地址空间中。

Performance starts to drop off massively when this Branch Target Buffer fills beyond 24 regions as hot code hogs the buffer and increases instruction churn, causing more branch prediction mispredicts. If the program exceeds 32 regions, the entire 64MB buffer gets flushed, with the branch predictor forgetting all previous branch instructions to accommodate new incoming ones. Without a functioning branch predictor, the CPU core’s front end bottlenecks the whole operating as ALUs sit idle awaiting instructions to execute.

当分⽀⽬标缓冲器（Branch Target Buffer）填充超过 24 个区域时，性能开始⼤幅下降，因为热点代码会霸占缓冲器并增加指令更替，导致更多的分⽀预测错误。如果程序超过 32 个区域，整个 64MB的缓冲器将被清空，分⽀预测器会遗忘所有之前的分⽀指令，以容纳新进⼊的指令。由于失去了有效运⾏的分⽀预测器，CPU核⼼的前端将成为整个运⾏过程的瓶颈，导致算术逻辑单元（ALU）因等待指令执⾏⽽处于闲置状态。

This is why AI workloads are currently being slowed by the Grace CPUs in GB200 and GB300.

这就是为什么 AI ⼯作负载⽬前正受到 GB200 和 GB300 中 Grace CPU 拖累的原因。

# Nvidia Vera

Vera takes things further in 2026 for the Rubin platform, doubling C2C bandwidth to 1.8TB/s and doubling the memory width with eight 128bit wide SOCAMM 192GB modules for 1.5TB of memory at 1.2TB/s of bandwidth. The mesh design remains, with a 7x13 grid that houses 91 cores, with up to 88 active. L3 cache increases to 162MB. NVIDIA now disaggregates the perimeter memory and $\mathrm { I } / \mathrm { O }$ regions into separate chiplets, totaling 6 dies packaged with CoWoS-R (1 reticle-sized compute die on 3nm

Vera 在 2026 年为 Rubin 平台带来了更进⼀步的提升，将 C2C 带宽翻倍⾄ 1.8TB/s，并通过 8 个 128 位宽的 SOCAMM 192GB 模块将内存位宽翻倍，从⽽在 1.2TB/s 的带宽下实现 1.5TB 的内存容量。Mesh设计得以保留，采⽤ 7x13 的⽹格容纳 91 个核⼼，其中最多 88 个核⼼处于活跃状态。L3 缓存增加⾄ 162MB。NVIDIA 现将外围内存和 I/O区域解构为独⽴的芯粒（chiplet），总共包含 6 个采⽤ CoWoS-R封装的晶圆（1 个基于 3nm ⼯艺、具备 NVLink-C2C 的光罩尺⼨计算晶圆，4 个 LPDDR5 内存晶圆和 1 个 PCIe6/CXL3 IO 晶圆）。

NVIDIA Vera Rubin   
![](images/a26fd4cb99d3be74f27a13d133d355fbfb6198038f1e8ddb33e47845ba4d737d.jpg)  
Vera Rubin NVLink C2C Diagram. Source: NVIDIA   
Vera Rubin NVLink C2C 架构图。来源：NVIDIA

# NVIDIA Vera CPU

Built for data movement and agentic processing

![](images/d99ba905fca372e5187386f496031c5f4d8281a03e531ecf81d106375e34abf2.jpg)  
2X Data Processing

![](images/1c9bcd5182ac99e8b13bdf4226fd60883983bfdf5681690946e05b0b8982b890.jpg)  
semianalysis

·88 NVIDIA custom Olympus cores   
·176 threads with NVIDlA Spatial Multi-threading   
: 1.8 TB/s NVLink-C2C enabling CPU:GPU coherent memory   
1.5 TB system memory (3X Grace)   
·1.2 TB/s memory bandwidth with SOCAMM LPDDR5X   
·Rack-scale confidential compute

2X Compression

2X CI/CD

Vera CPU Specifications. Source: NVIDIA

Vera CPU 规格。来源：NVIDIA

![](images/e048448fc2304dfea4778e07efe22d2980d1c926451ede74245447329ba3c307.jpg)  
Vera Floorplan Annotated. Source: NVIDIA, SemiAnalysis Estimates

Vera 布局图注释。来源：NVIDIA，SemiAnalysis 估算

Perhaps burned by the performance bottlenecks of ARM’s Neoverse cores, NVIDIA has brought back their custom ARM core design team with a new Olympus core that supports SMT, enabling 88 cores with 176 threads. The last NVIDIA custom core was 8 years ago in the Tegra Xavier SoC with 10-wide Carmel cores. The ARMv9.2 Olympus core increases the width of the floating point unit to 6x 128b-wide ports vs 4 on Neoverse V2, now supporting ARM’s SVE2 FP8 operations. 2MB of private L2 cache supports each core, doubled from Grace. In total, Nvidia claims a 2x

或许是由于受到 ARM Neoverse 核⼼性能瓶颈的影响，英伟达（NVIDIA）重新启⽤了其定制 ARM核⼼设计团队，推出了⽀持超线程（SMT）的新型 Olympus 核⼼，实现了 88 核 176 线程的配置。英伟达上⼀次推出定制核⼼还是 8 年前 Tegra Xavier SoC中采⽤的 10 宽发射 Carmel 核⼼。这款 ARMv9.2 架构的 Olympus 核⼼将浮点单元的宽度从 Neoverse V2 的 4 个 128b 端⼝增加到了 6 个，现已⽀持 ARM 的 SVE2 FP8 操作。每个核⼼配有 2MB 私有⼆级缓存（L2 cache），较 Grace翻了⼀番。英伟达宣称，升级⾄ Vera 架构后性能将提升 2 倍。

# AWS Graviton5

![](images/137a57882033874f336c78bf4f5e71f5655e4d60db084dfade0a2e7d70c6c7f8.jpg)

Graviton CPU History. Source: AWS

Graviton CPU 历史。来源：AWS

Amazon Web Services (AWS) was the first hyperscaler to successfully develop and deploy their own CPUs for the cloud. Thanks to the acquisition of the Annapurna Labs chip design team and ARM’s Neoverse Compute Subsystem (CSS) reference designs, AWS could now offer their EC2 cloud instances at lower prices thanks to a better margin profile by going directly to TSMC and OSAT partners for chip

production as opposed to buying Intel Xeons.

亚⻢逊云科技（AWS）是⾸家成功为云端开发并部署⾃研 CPU 的超⼤规模云服务商。得益于对 Annapurna Labs 芯⽚设计团队的收购以及 ARM Neoverse 计算⼦系统（CSS）参考设计的助⼒，AWS现在能够以更低的价格提供其 EC2 云实例。这是因为通过直接与台积电（TSMC）及外包封测（OSAT）伙伴合作⽣产芯⽚，相⽐购买英特尔⾄强（Xeon）处理器，AWS 获得了更优的利润空间。

The Graviton push started in earnest during the COVID boom with the Graviton2 generation, when AWS offered heavy discounting to entice cloud customers to port their programs over to the ARM ecosystem from x86. While not as performant on a per core basis compared to Intel’s Cascade Lake generation, Graviton2 brought 64 Neoverse N1 cores at a fraction of the price with significantly higher performance per dollar.

Graviton的推⼴在新冠疫情期间随着 Graviton2 代产品的推出⽽正式拉开序幕，当时AWS提供了⼤幅折扣，以诱导云客⼾将其程序从 $\mathbf { \Delta } _ { \mathbf { X } } \mathbf { 8 6 }$ 迁移到 ARM ⽣态系统。虽然在单核性能上不及英特尔的 Cascade Lake 系列，但 Graviton2 以极低的价格提供了 64个 Neoverse N1 核⼼，其性价⽐显著更⾼。

Graviton3’s preview in late 2021 brought several changes that focused on elevating per core performance to competitive levels. AWS moved to ARM’s Neoverse V1, a much larger CPU core with twice the floating point performance as N1, while keeping core counts at 64. A 10x7 Core Mesh Network (CMN) was employed with 65 cores printed on die, leaving room for 1 core to be disabled for binning. AWS also disaggregated the design into chiplets, with four DDR5 memory and two PCIe5 I/O chiplets surrounding the central compute die on TSMC N5, all connected with Intel’s EMIB advanced packaging. With the delays to Intel’s Sapphire Rapids, Graviton3 became one of the first datacenter CPUs to deploy DDR5 and PCIe5, a full year ahead of AMD and Intel,

Graviton3 在 2021 年底的预览版带来了⼀系列变⾰，重点是将单核性能提升⾄具有竞争⼒的⽔平。AWS 转向了 ARM 的 Neoverse V1 架构，这是⼀种规模⼤得多的 CPU核⼼，其浮点性能是 N1 的两倍，同时核⼼数量保持在 64 个。该芯⽚采⽤了 $1 0 \mathrm { x } 7$ 的核⼼⽹格⽹络（CMN），晶圆上共刻蚀了 65 个核⼼，预留出 1 个核⼼可因分级（binning）⽽禁⽤。AWS还将设计拆分为⼩芯⽚（chiplets），由四个 DDR5 内存和两个 PCIe5 I/O⼩芯⽚围绕着采⽤台积电 N5 ⼯艺的中央计算核⼼，全部通过英特尔的 EMIB 先进封装技术连接。由于英特尔 Sapphire Rapids 的推迟，Graviton3 成为⾸批部署 DDR5 和 PCIe5 的数据中⼼ CPU 之⼀，⽐ AMD和英特尔领先了整整⼀年，我们曾在此对此进⾏过报道。

![](images/6459c8b241719344999348ee99cbfd4e1d065cb8bb834317f843cc51532fff4c.jpg)

# Amazon Graviton 3 Uses Chiplets & Advanced Packaging To Commoditize High Performance CPUs | The First PCIe 5.0 And DDR5 Server CPU

Amazon Graviton 3 利用小芯片（Chiplets）和先进封装技术使高性能CPU 平民化 | 首款支持 PCIe 5.0 和 DDR5 的服务器 CPU

DYLAN PATEL · 2021年12月2日

Read full story 阅读全文

Graviton4 continued scaling, adopting the updated Neoverse V2 core and increasing core counts and memory channels by $50 \%$ to 96 and 12-channels respectively, bringing $30 \%$ speedups over the previous generation. PCIe5 lane counts tripled from 32 to 96 lanes for much greater connectivity to networking and storage. Graviton4 also brought support for dual-socket configurations for even higher instance core counts.

Graviton4 继续扩⼤规模，采⽤了更新的 Neoverse V2 核⼼，并将核⼼数量和内存通道数分别增加了 $50 \%$ ，达到 96 核和 12 通道，相⽐上⼀代带来了 $30 \%$ 的速度提升。PCIe 5.0 通道数量从 32 条增加到 96 条，翻了三倍，极⼤地增强了与⽹络和存储的连接性。此外，Graviton4 还⽀持双路配置，以提供更⾼核⼼数量的实例。

![](images/c87f82fe10aac14fc432ca8dec433257f438ee720fdb89f8b018470e2b07ac71.jpg)

Graviton5 core diagram. Source: AWS

Graviton5 核⼼图⽰。来源：AWS

In preview since December 2025, Graviton5 features another huge jump in performance with 192 Neoverse V3 cores, double that of the previous generation, with 172 Billion transistors on TSMC’s 3nm process. While L2 cache per core remains at 2MB, the shared L3 cache increases from a paltry 36MB on Graviton4 to a more respectable 192MB on Graviton5, with the extra cache acting as a buffer as memory bandwidth only went up by $57 \%$ (12-channel DDR5-8800) despite doubling core counts.

Graviton5 ⾃ 2025 年 12 ⽉开始预览，其性能再次实现巨⼤⻜跃，拥有 192 个Neoverse V3 核⼼，是上⼀代产品的两倍，并在台积电 3nm⼯艺上集成了 1720 亿个晶体管。虽然每个核⼼的 L2 缓存仍保持在 2MB，但共享 L3 缓存从 Graviton4 微不⾜道的 36MB增加到了 Graviton5更为体⾯的 192MB；由于内存带宽在核⼼数量翻倍的情况下仅增⻓了 $57 \%$ （12 通道 DDR5-8800），额外的缓存起到了缓冲作⽤。

The packaging of Graviton 5 is very unique as we discussed on Core Research and has large implications of a few vendors in the supply chain.

正如我们在 Core Research 中讨论过的，Graviton 5 的封装⾮常独特，这对供应链中的⼏家供应商有着重⼤影响。

Interestingly, while the PCIe lanes were upgraded to Gen6, lane counts regressed from 96 lanes on Graviton4 to 64 on Graviton5, as apparently AWS was generally not deploying configurations using all PCIe lanes. This cost optimization saves Amazon alot on TCO while not impacting performance.

有趣的是，虽然 PCIe 通道升级到了 Gen6，但通道数量却从 Graviton4 的 96 条缩减到了 Graviton5 的 64 条，这显然是因为 AWS发现通常情况下并不会部署使⽤全部PCIe通道的配置。这种成本优化在不影响性能的同时，为亚⻢逊节省了⼤量的总体拥有成本（TCO）。

Graviton5 employs an evolved chiplet architecture and interconnect, with 2 cores now sharing the same mesh stop, arranged in an 8x12 mesh. While AWS did not show the packaging and die configurations this time, they ensured that Graviton5 does employ a novel packaging strategy, and that the CPU core mesh is split over multiple compute dies.

Graviton5 采⽤了进化的芯粒（chiplet）架构和互连技术，⽬前每 2 个核⼼共享⼀个⽹格节点（mesh stop），排列为 $8 \mathrm { x } 1 2$ 的⽹格。虽然 AWS此次并未展⽰封装和晶圆配置，但他们明确表⽰ Graviton5 确实采⽤了全新的封装策略，且 CPU核⼼⽹格被分散在多个计算晶圆上。

![](images/7663a37ce1e492b9543290295e2b47bdf89e68bed6c74b6ab0e1ea2bf93c06c4.jpg)  
Graviton Pre-Silicon Design. Source: AWS

Graviton 硅前设计。来源：AWS

In terms of CPU usage, AWS was proud to mention that they have been using thousands of Graviton CPUs internally in their CI/CD design integration flows and to

run EDA tools to design and verify future Graviton, Trainium and Nitro silicon, creating an internal dogfooding cycle where Gravitons design Gravitons. AWS also announced that their Trainium3 accelerators will now use Graviton CPUs as head nodes, with 1 CPU to 4 XPUs. While the initial versions run with Graviton4, future Trainium3 clusters will be powered by Graviton5.

在 CPU使⽤⽅⾯，AWS⾃豪地提到，他们已在内部 CI/CD设计集成流程中使⽤了数千颗 Graviton CPU，并利⽤ EDA ⼯具来设计和验证未来的 Graviton、Trainium 和Nitro 芯⽚，从⽽形成了⼀个“Graviton 设计 Graviton”的内部“吃⾃家狗粮（dogfooding）”循环。AWS 还宣布，其 Trainium3 加速器现在将使⽤ Graviton CPU作为头节点，配⽐为 1 颗 CPU 对应 4 颗 XPU。虽然初始版本运⾏在 Graviton4 上，但未来的 Trainium3 集群将由 Graviton5 提供动⼒。

# Microsoft Cobalt 200 微软 Cobalt 200

![](images/ecfbeaa89f46c7946feec4cf96a2c2f05160ba8443e6cecc05e3d01ea6fa557b.jpg)

Microsoft Cobalt 200 Server. Source: Microsoft

微软Cobalt200服务器。来源：微软

![](images/0d481b8985a35dcd463e2010ad1f84c35264c7e1016e4a532c67699a91c2c2d3.jpg)

Cobalt 200 SoC Layout. Source: Microsoft

Cobalt 200 SoC 布局图。来源：微软

![](images/b282405744b3f3832b676e93b2f9323c8f2ff374d8bbcc218510c5006c133549.jpg)

# Microsoft Infrastructure - AI & CPU Custom Silicon Maia 100, Athena, Cobalt 100

# 微软基础设施 - AI 与 CPU 定制芯片 Maia 100, Athena, Cobalt 100

DYLAN PATEL AND MYRON XIE

DYLAN PATEL 和 MYRON XIE

· 2023年11月16日

Read full story

阅读全文

![](images/afaabf8ed8856809c84237d8188266f520f04345ae76b765cd00ee64d884e812.jpg)

Following on from Microsoft’s first Cobalt 100 CPU in 2023 which we covered above, Cobalt 200 was launched in late 2025 with several upgrades. While core count did not increase much, going from 128 to 132, each core is now much more powerful with the Neoverse V3 design compared to the Neoverse N2 in the prior generation. Each core has a very large 3MB L2 cache, and are connected with the standard ARM Neoverse CMN S3 mesh network across two TSMC 3nm compute dies with a custom highbandwidth interconnect between dies. From the diagram, each die has an 8x8 mesh with 6 DDR5 channels and 64 lanes of PCIe6 lanes with CXL support. 2 cores share each mesh stop, totaling 72 cores printed on each die with 66 enabled for yield. 192MB of shared L3 cache is also spread across the mesh. With these upgrades, Cobalt 200

继我们在上⽂提到的微软于 2023 年推出的⾸款 Cobalt 100 CPU 之后，Cobalt 200 于2025 年底发布，并进⾏了多项升级。虽然核⼼数量增加不多（从 128 个增加到 132个），但由于采⽤了 Neoverse V3 设计（上⼀代为 Neoverse N2），每个核⼼的性能都⼤幅提升。每个核⼼拥有极⼤的 3MB L2 缓存，并通过标准的 ARM Neoverse CMNS3 ⽚上⽹络连接，跨越两个台积电 3nm 计算芯⽚（compute dies），芯⽚间采⽤定制的⾼带宽互连。从架构图来看，每个芯⽚拥有 8x8 的⽹格结构、6 个 DDR5 通道以及⽀持 CXL的 64 通道 PCIe 6.0。每个⽹格节点共享 2 个核⼼，即每个芯⽚上印制了 72个核⼼，其中 66 个核⼼为保证良率⽽启⽤。192MB的共享 L3 缓存也分布在⽹格中。凭借这些升级，Cobalt 200 的速度⽐ Cobalt 100 提升了 $50 \text{‰}$

Unlike Graviton5, Cobalt 200 will only be featured in Azure’s general purpose CPU compute services and will not be used as AI head nodes. Microsoft’s Maia 200 rackscale system deploys Intel’s Granite Rapids CPUs instead.

与 Graviton5 不同，Cobalt 200 将仅⽤于 Azure 的通⽤ CPU 计算服务，⽽不会被⽤作 AI 头节点。微软的 Maia 200 机架级系统转⽽采⽤了英特尔的 Granite RapidsCPU。

# Google Axion C4A, N4A

![](images/5bae43f53182fe3b54abe77e08447d3f4637d2906e8cf200c82550d617b28fc1.jpg)

![](images/cf3820d8fe45f36de26c19d16132fc7b7225b1f37062715fe7e6ba5f6b5730f8.jpg)

![](images/6b4455300909ec1e1603887c4dafb8175de4661b8a7996d47083b8ec86bd3bd5.jpg)  
Axion N4A CPU. Source: Google

Axion N4A CPU。来源：Google

Announced in 2024 and generally available in 2025, The Axion line signaled Google’s entry into custom silicon CPUs for their GCP cloud services. Axion C4A instances have up to 72 Neoverse V2 cores on a standard mesh network, with 8 channels of DDR5 and PCIe5 connectivity on a large monolithic 5nm die. Based on close-up images of the Axion wafer presented at Google Cloud Next 2024, the die appears to have 81 cores printed in a 9x9 mesh, leaving room for 9 cores to be disabled for yield.

Therefore, we believe a new 3nm die was designed for the 96-core C4A bare metal instances that went into preview late in 2025.

Axion 系列于 2024 年发布并于 2025 年全⾯上市，标志着⾕歌正式进军为其 GCP 云服务定制的硅芯⽚ CPU领域。Axion C4A 实例在标准⽹格⽹络上拥有多达 72 个Neoverse V2 核⼼，在⼤型单体 5nm 晶圆上配备了 8 通道 DDR5 和 PCIe5 连接。根据 Google Cloud Next 2024 上展⽰的 Axion 晶圆近距离图像，该晶圆似乎在 $9 \mathrm { { x } } 9$ ⽹格中印有 81 个核⼼，留出了 9 个核⼼的空间以备因良率问题⽽禁⽤。因此，我们认为⾕歌为 2025 年底进⼊预览阶段的 96 核 C4A 裸⾦属实例设计了⼀款全新的 $3 \mathrm { n m }$ 晶圆。

For more cost-effective scale-out web and microservices, Google’s Axion N4A instances are now in preview, coming with 64 lower performance Neoverse N3 cores on a much smaller die, allowing significant volume ramps through 2026. The Axion N4A silicon is a full custom design made by Google on TSMC’s 3nm process. As Google transitions their internal infrastructure over to ARM, Gmail, YouTube, Google Play and other services will run on Axion alongside x86. In the future, Google will design Axion CPUs for use as head nodes in their TPU clusters powering Gemini.

为了提供更具成本效益的横向扩展 Web 和微服务，Google 的 Axion N4A 实例现已进⼊预览阶段。该实例配备了 64 个性能较低的 Neoverse N3 核⼼，且芯⽚尺⼨更⼩，从⽽能够在 2026 年前实现⼤规模量产。Axion N4A 芯⽚是由 Google 基于台积电 3nm⼯艺打造的全定制设计。随着 Google将其内部基础设施向 ARM 架构迁移，Gmail、YouTube、Google Play 等服务将与 $\mathbf { \delta X 8 6 }$ 架构并⾏运⾏在 Axion 之上。未来，Google还将设计 Axion CPU，将其⽤作驱动 Gemini 的 TPU 集群中的头节点。

# AmpereOne & SoftBank Acquisition

# AmpereOne 与软银收购

# The Ampere Roadmap: Powerful Roadmap with Rapid Innovation

Continued Commitment to Leadership Performance Per Rack for Al Compute in Air Cooled Environments

# AmpereOne@ Family

![](images/142214af0a0fa38ed03ace6bdbf84f8324bb4f35ddc0a5a5531a6e7fef9553c9.jpg)

AmpereOne@

Shipping Now

# Ampere@ Altra@ Family

![](images/254fe2f59166a7b381cceb899d102c3fe190744eb3b86c5d843d88b8afeef41c.jpg)

Up to 80 Cores 7nm8ChDDR4

![](images/827a3dc78e86e0f255ae966ec53bb50d24d93c9e95ebcf7280c5c8cfea04b78b.jpg)

Up to128Cores7nm8ChDDR4

![](images/ed267e7c4880187250e207f10303857d1c1bd63da8dccc26f9fee5af17c4ff49.jpg)

Up to 192Cores 5nm 12ChDDR5

AmpereOne@“M"

![](images/55f61bbc5d7cb731396491076fd0bd700e13b84e18ff53b986410c56a09d0997.jpg)

Up to 256Cores 3nm 12ChDDR5

AmpereOne@“MX"

In Fabrication

![](images/c632ea9d9898b13353d2db67d7ad4c03d686ff054ccdc376a4692db85423a411.jpg)

Up to 512Cores IntegratedAlSilicon Trainingand Inference AirCooled

AmpereOne Aurora

Next Design Product

![](images/b3b51d2ee2b38b1f427e9575bb27c1766138a1b20f5588b1fad5a2f86a5ebcd7.jpg)

AmpereOne 2024 Roadmap. Source: Ampere Computing

AmpereOne 2024 路线图。来源：Ampere Computing

![](images/db564058cfc3b788586293dfbeac12c70824cb631ec5479ed953b97540044e90.jpg)

![](images/ec10a0f881f47edd060605cd4c36f2923232391396c24957c6e4e5a384a8f000.jpg)

Ampere Altra Max (Left) and Altra (Right). Source: Ampere Computing

Ampere Altra Max（左）和 Altra（右）。来源：Ampere Computing

![](images/09af65d5e27284c81e2e97bc4c2612e62d8057e6cd5e60ba929f54c3771e6a0c.jpg)  
Delidded AmpereOne CPU. Source: Brendan Crain, Wikimedia

开盖后的 AmpereOne CPU。来源：Brendan Crain，Wikimedia

# AmpereOne Com

·TSMC 5nm   
·Fully connected 8x9 mes   
·Up to 5.7TB/s cross-s   
·192 Ampere@ custom CF   
·Arranged in 6 columns   
·2 MB private L2 cache   
·64 distributed coherency   
·1MB of system level ca   
·Snoop filter tracking

![](images/04372c27b4b14ef160e02236d99281f8239a573442087514f6c99cc5069c5f92.jpg)  
AmpereOne Mesh Architecture. Source: Ampere Computing, Hot Chips 2024

AmpereOne ⽹格架构。来源：Ampere Computing，Hot Chips 2024

Ampere Computing was the original champion for merchant ARM silicon, competing directly with AMD and Intel as a 3rd silicon provider for OEM server builds. With a strong partnership with Oracle, Ampere delivered their 80-core Altra and 128-core Altra Max line of CPUs with great fanfare, promising to disrupt the x86 CPU duopoly with cost effective ARM CPUs. Ampere Altra employed the Neoverse N1 core with their own mesh interconnect with cores grouped into 4-core clusters. Accompanying the cores are 8-channels of DDR4 and 128 PCIe4 lanes on a single TSMC 7nm die.

Ampere Computing是商⽤ ARM芯⽚最初的倡导者，作为第三家芯⽚供应商直接与AMD和 Intel 在 OEM服务器构建领域展开竞争。凭借与 Oracle的紧密合作，Ampere ⼤张旗⿎地推出了拥有 80 核的 Altra 和 128 核的 Altra Max 系列 CPU，承诺以⾼性价⽐的 ARM CPU 打破 x86 CPU 的双头垄断。Ampere Altra 采⽤了 NeoverseN1 核⼼，并配合其⾃研的⽹格互连技术，将核⼼以 4 核集群的形式进⾏分组。在单颗台积电 $7 \mathrm { n m }$ 晶圆上，除了核⼼之外，还配备了 8 通道 DDR4 内存和 128 条 PCIe4 通道。

The next generation AmpereOne CPUs brought core counts up to 192, thanks to a move to a 5nm process and a novel chiplet design that disaggregates the IO into separate DDR5 and PCIe dies in an MCM configuration that does not require use of an interposer. Ampere also moved to a custom ARM core, designed for core density

rather than outright performance, paired with an oversized 2MB L2 cache to minimize performance penalties from noisy neighbors where other VMs running on adjacent cores hog traffic on the shared mesh interconnect. A similar 4-core cluster is implemented on a 9x8 mesh network. In total, integer performance was doubled over Altra Max.

下⼀代 AmpereOne CPU将核⼼数量提升⾄ 192 个，这得益于转向 5nm ⼯艺以及⼀种新颖的⼩芯⽚（chiplet）设计。该设计通过 MCM 封装将 IO 分离到独⽴的 DDR5和 PCIe 裸⽚中，且⽆需使⽤中介层（interposer）。Ampere 还转向了定制的 ARM 核⼼，旨在追求核⼼密度⽽⾮极致性能，并配以超⼤的 2MB L2 缓存，以最⼤限度地减少“嘈杂邻居”带来的性能损失——即防⽌运⾏在相邻核⼼上的其他虚拟机占⽤共享Mesh互连⽹络上的流量。其 9x8 Mesh ⽹络中实现了⼀个类似的 4 核⼼集群。总的来看，其整数性能较 Altra Max 翻了⼀番。

The chiplet design allows the same compute die to be reused in other variants, with the 12-channel AmpereOne-M adding 2 more memory controller dies. The future AmpereOne-MX reuses the same $\mathrm { I } / \mathrm { O }$ chiplets but swaps in a 3nm compute die with 256 cores. Their 2024 roadmap also detailed a future AmpereOne Aurora chip with 512 cores and AI Training and Inference capabilities.

⼩芯⽚（chiplet）设计允许相同的计算芯⽚在其他变体中重复使⽤，例如 12 通道的AmpereOne-M 增加了 2 个内存控制器芯⽚。未来的 AmpereOne-MX 将沿⽤相同的I/O⼩芯⽚，但换成了拥有 256 个核⼼的 3nm计算芯⽚。他们 2024 年的路线图还详细介绍了⼀款未来的 AmpereOne Aurora 芯⽚，该芯⽚拥有 512 个核⼼，并具备 AI训练和推理能⼒。

However, this roadmap is no longer valid once Ampere Computing was acquired by SoftBank in 2025 for $\$ 6.5$ Billion. While true that Masayoshi Son wanted Ampere’s CPU design talent to shore up their CPU designs for the Stargate venture, the acquisition was also spurred by Oracle wanting to divest itself from a poorly performing business. Ampere’s CPUs never ramped into significantly high enough volumes due to timing and execution issues.

然⽽，随着 Ampere Computing 在 2025 年被软银以 65 亿美元收购，这⼀路线图已不再有效。虽然孙正义确实希望利⽤ Ampere的 CPU 设计⼈才来加强其 Stargate 项⽬的 CPU设计，但此次收购的另⼀诱因是甲⻣⽂公司希望剥离这项业绩不佳的业务。由于时机和执⾏层⾯的问题，Ampere 的 CPU 出货量从未达到⾜够⾼的规模。

The Altra generation was their first major market entry, but arrived too early for mass adoption as most software was not ARM-native at the time. Unlike hyperscalers who could quickly adapt their internal workloads for their own ARM silicon, the general purpose and enterprise CPU markets are much slower to move. Following that, the AmpereOne generation faced many delays, with Oracle Cloud A2 and CPU availability arriving in the second half of 2024. By then, the hyperscaler ARM CPU projects are in full swing, and AMD could match Ampere’s 192 cores but with 3-4 times higher per core performance. Despite Oracle promoting Ampere instances with halved per-core licensing costs, the CPUs were not popular enough, and the order book dried up. Oracle never used up their full pre-payment for Ampere CPUs, with their Ampere CPU purchases dwindling from $\$ 48 M$ in fiscal 2023 to $\$ 3 M$ in 2024 and $\$ 3.7 M$ in 2025.

Altra 系列是他们⾸次⼤规模进⼊市场的尝试，但由于当时⼤多数软件尚未原⽣⽀持ARM 架构，其问世时机过早，未能实现⼤规模普及。与能够迅速针对⾃家 ARM芯⽚调整内部⼯作负载的超⼤规模云⼚商不同，通⽤和企业级 CPU 市场的转型速度要慢得多。随后，AmpereOne 系列⼜遭遇了多次延迟，甲⻣⽂云（Oracle Cloud）的 A2实例及 CPU直到 2024 年下半年才⾯世。届时，各⼤云⼚商的⾃研 ARM CPU 项⽬已如⽕如荼，⽽ AMD 也能提供与 Ampere相当的 192 核产品，且单核性能⾼出 3 到 4倍。尽管甲⻣⽂通过将单核授权成本减半来推⼴ Ampere实例，但这些 CPU依然不够受欢迎，订单也随之枯竭。甲⻣⽂从未⽤完对 Ampere CPU 的全部预付款，其采购额从 2023 财年的 4800 万美元萎缩⾄ 2024 年的 300 万美元和 2025 年的 370 万美元。

Ampere is now working on AI chips as well as CPUs under the Softbank umbrella.

Ampere ⽬前正在软银旗下研发 AI芯⽚以及 CPU。

# ARM Phoenix

![](images/6227ddce15a97c4a7b9ae1fbb14411f80991aed0a4107f343df06485848595f2.jpg)  
  
armNEOVERSE

ARM’s CSS Offerings Balance Customization with Development Cost. Source: ARM

ARM的CSS产品在定制化与开发成本之间取得了平衡。来源：ARM

ARM’s core IP licensing business has been very successful in the datacenter market, with nearly every hyperscaler adopting their Neoverse CSS designs for their custom CPUs. To date, over 1 Billion Neoverse cores have been deployed across datacenter CPUs and DPUs, with 21 CSS licenses signed across 12 companies. With increasing core counts and hyperscale ARM CPU ramps, datacenter royalty revenue more than doubled Year-over-Year, and they are projecting CSS to represent over $50 \%$ of royalty revenue in the next couple of years. Read our article here to learn more about ARM’s business model and how CSS extracts more value.

ARM的核⼼ IP授权业务在数据中⼼市场取得了巨⼤成功，⼏乎每家超⼤规模云⼚商都采⽤了其 设计来打造定制 。迄今为⽌，已有超过 亿个Neoverse 核⼼部署在数据中⼼ CPU 和 DPU 中，共有 12 家公司签署了 21 份 CSS 授权协议。随着核⼼数量的增加和超⼤规模 ARM CPU的普及，数据中⼼版税收⼊同⽐增⻓了⼀倍多，他们预计 CSS 在未来⼏年将占到版税收⼊的 $50 \%$ 以上。阅读我们的⽂章，了解更多关于 ARM商业模式以及 CSS 如何挖掘更多价值的信息。

![](images/7fd7231deaf2e618261f7413b0a8008280ccfafdbcb9468d07a1f830cd7184f0.jpg)

Arm and a Leg: Arm's Quest To Extract Their True Value

天价授权费：Arm 榨取其真实价值的征途

However, ARM is taking things further in 2026 and will be offering full datacenter CPU designs, with Meta as its first customer. This CPU, codenamed Phoenix, changes the business model by becoming a chip vendor, designing the entire chip from cores to packaging. This means that ARM will now compete directly with its customers who license the Neoverse CSS architecture. ARM, who are majority owned by SoftBank, are also designing custom CPUs for OpenAI as part of the Stargate OpenAI Softbank venture. Cloudflare is also looking to be a customer for Phoenix. We have detailed COGS, margin, and revenue in Core Research.

然⽽，ARM在 2026 年将更进⼀步，开始提供完整的数据库 CPU设计，Meta是其⾸位客⼾。这款代号为 Phoenix 的 CPU改变了商业模式，使 ARM转型为芯⽚供应商，负责从核⼼到封装的整个芯⽚设计。这意味着 ARM 现在将与其授权 NeoverseCSS 架构的客⼾展开直接竞争。由软银控股的 ARM 还在为 OpenAI 设计定制 CPU，这是 Stargate OpenAI 软银合资项⽬的⼀部分。Cloudflare 也有意成为 Phoenix 的客⼾。我们在 Core Research 中详细列出了销售成本（COGS）、利润率和营收数据。

Phoenix has a standard Neoverse CSS design and layout that is similar to Microsoft’s Cobalt 200. 128 Neoverse V3 cores are connected with ARM’s CMN mesh network across two half-reticle size dies made on TSMC’s 3nm process. On the memory and I/O front, Phoenix features 12 channels of DDR5 at 8400 MT/s and 96 lanes of PCIe Gen 6. Power efficiency is competitive, with a configurable CPU TDP of 250W to 350W.

Phoenix 采⽤了标准的 Neoverse CSS 设计和布局，与微软的 Cobalt 200 类似。128 个Neoverse V3 核⼼通过 ARM的 CMN ⽹格⽹络连接，分布在两个采⽤台积电 $3 \mathrm { n m }$ ⼯艺制造的半掩模版尺⼨（half-reticle size）⼩芯⽚上。在内存和 I/O ⽅⾯，Phoenix配备了 12 通道的 DDR5 内存（速率达 $8 4 0 0 ~ \mathrm { M T / s } ,$ ）以及 96 通道的 PCIe Gen 6。其能效表现极具竞争⼒，CPU热设计功耗（TDP）可在 250W ⾄ 350W 之间配置。

With this, Meta now has their own ARM CPU to match the likes of Microsoft, Google and AWS. As an AI head node, Phoenix enables coherent shared memory to attached XPUs over PCIe6 via an Accelerator Enablement Kit. We will detail the next generation ARM “Venom” CPU design for our subscribers below, including a

凭借这款产品，Meta 如今拥有了属于⾃⼰的 ARM CPU，⾜以与微软、⾕歌和亚⻢逊（AWS）等巨头并驾⻬驱。作为 AI头节点，Phoenix能够通过加速器启⽤套件（Accelerator Enablement Kit），经由 PCIe6 实现与所连接 XPU 的⼀致性共享内存。我们将在下⽂中为订阅者详细介绍下⼀代 ARM “Venom” CPU的设计，其中包括⼀项重⼤的内存变⾰。

# Huawei Kunpeng 华为鲲鹏

China’s home grown CPU efforts are continuing apace, with both Loongson and Alibaba’s Yitian line offering locally designed options. However, the biggest player in the market is Huawei, who have refocused their datacenter CPU roadmap with their Kunpeng processor series. Huawei has some of the most capable design engineers from their HiSilicon team, with custom TaiShan CPU cores and data fabrics that are worth keeping an eye on.

中国本⼟ CPU的研发⼯作正稳步推进，⻰芯和阿⾥巴巴的倚天系列都提供了本⼟设计的⽅案。然⽽，市场上最⼤的参与者是华为，他们通过鲲鹏处理器系列重新调整了数据中⼼ CPU的路线图。华为海思团队拥有顶尖的设计⼯程师，其定制的泰⼭（TaiShan）CPU 核⼼和数据架构⾮常值得关注。

Huawei’s first few generations of datacenter CPUs used the standard mobile ARM Cortex cores. The 2015 Hi1610 featured 16 A57 cores. 2016’s Hi1612 doubled core counts to 32, while the Kunpeng 916 in 2017 updated the core architecture to Cortex-A72. All three generations were fabbed on TSMC 16nm.

华为的前⼏代数据中⼼ CPU 使⽤了标准的移动端 ARM Cortex核⼼。2015 年推出的Hi1610 拥有 16 个 A57 核⼼。2016 年的 Hi1612 将核⼼数量翻倍⾄ 32 个，⽽ 2017 年的鲲鹏 916 则将核⼼架构更新为 Cortex-A72。这三代产品均采⽤台积电 16nm⼯艺制造。

![](images/5a49bcbb0b3e8df557d0a023800cf1402fe26b7923cd72bed6d81bc883afe195.jpg)

The Kunpeng 920 arrived in 2019 with an ambitious multi-chiplet design and 64 custom cores. Two compute dies on TSMC 7nm each contained 8 clusters of 4 TaiShan V110 cores running on the ARM v8.2 ISA. The clusters are connected with a ring bus to four channels of DDR4 on the same die totaling 8-channels across the two compute dies. Kunpeng 920 was the first CPU to adopt TSMC’s CoWoS-S advanced packaging, with a large silicon interposer connecting 2 compute dies to an $\mathrm { I } / \mathrm { O }$ die with 40 PCIe Gen 4 lanes and dual integrated 100 Gigabit Ethernet controllers using a custom die to die interface. While Kunpeng 920 integrated many novel technologies, the US sanction on Huawei which curtailed their supply of TSMC had disrupted their CPU roadmap, as the next Kunpeng 930 generation failed to release in 2021.

鲲鹏 920 于 2019 年问世，采⽤了极具野⼼的多⼩芯⽚（multi-chiplet）设计和 64 个定制核⼼。两个基于台积电 $7 \mathrm { n m }$ ⼯艺的计算裸⽚各包含 8 个集群，每个集群由 4 个运⾏在 ARM v8.2 指令集架构上的泰⼭ V110 核⼼组成。这些集群通过环形总线连接到同裸⽚上的四个 DDR4 通道，两个计算裸⽚总计提供 8 通道内存。鲲鹏 920 是⾸款采⽤台积电 CoWoS-S 先进封装技术的 CPU，通过⼤型硅中介层将 2 个计算裸⽚连接到⼀个 I/O裸⽚，该 I/O 裸⽚通过定制的裸⽚间接⼝提供 40 条 PCIe Gen 4 通道和双集成 100G以太⽹控制器。尽管鲲鹏 920 集成了许多创新技术，但美国对华为的制裁削减了其台积电产能供应，打乱了其 CPU 路线图，导致下⼀代鲲鹏 930 未能按计划在2021 年发布。

![](images/588ff18a29ea6f9a9d4b0ddb6332dc3b944fc760a4a63f09dea4e7b32b1406a1.jpg)

Kunpeng 920B Die Shots. Source: Kurnal

鲲鹏 920B 裸⽚图。来源：Kurnal

Instead, an updated Kunpeng 920B was quietly released in 2024 with several upgrades. The TaiShan V120 cores now support SMT, with 10 clusters of 4 on each of the two compute dies for 80 cores and 160 threads. Core interconnect and layout remained similar to the Kunpeng 920 with 8 channels of DDR5 on the compute dies. The $\mathrm { I } / \mathrm { O }$ die is now split into halves with the compute dies in the middle. We believe the 5 year gap between CPU generations were the result of US sanctions and having to redesign the chip for the SMIC $\Nu { + 2 }$ process.

相反，更新后的鲲鹏 920B 已于 2024 年低调发布，并进⾏了多项升级。TaiShan V120核⼼现在⽀持 SMT（超线程），两个计算芯⽚（compute die）上各有 10 个 4 核⼼集群，总计 80 核⼼ 160 线程。核⼼互连和布局与鲲鹏 920 保持相似，计算芯⽚上配有 8通道 DDR5。I/O芯⽚现在被分成两半，计算芯⽚位于中间。我们认为，两代 CPU 之间⻓达 5 年的间隔是美国制裁以及必须针对中芯国际 $_ { \mathsf { N } + 2 }$ ⼯艺重新设计芯⽚的结果。

![](images/a00f4e5c4f215365f8ba6c3b6acd54ea7a44fe1f8db4db6d5c50218fe5e0d698.jpg)  
Huawei Kunpeng CPU Roadmap. Source: Huawei

华为鲲鹏CPU路线图。来源：华为

![](images/863fefd74a0431e2e4fdb8ab01a69451729a90a82e7194187ac75cecba0ca9b7.jpg)  
Huawei TaiShan 950 SuperPoD. Source: Huawei

华为 TaiShan 950 SuperPoD。来源：华为

For 2026, Huawei is updating its CPU line again with the Kunpeng 950 and configuring them in TaiShan 950 SuperPoD racks for general purpose compute. Kunpeng 950 promises a $2 . 9 \mathrm { x }$ speedup on OLTP database performance over the Kunpeng 920B using their proprietary GaussDB Multi-Write distributed database architecture. To achieve this, core counts more than doubled to 192 using a new LinxiCore that retains SMT support. A smaller 96 core version will also be produced. 16 dual-socket servers go into each TaiShan 950 SuperPoD rack with up to 48TB of DDR5 memory, indicating a 12-channel memory design. These racks also integrate storage and networking, and will be adopted by Oracle’s Exadata database servers and used by China’s finance sector. The design will likely be produced on SMIC’s $\Nu { + } 3$ process that recently debuted in the Kirin 9030 smartphone chip.

2026 年，华为将再次更新其 CPU 产品线，推出鲲鹏 950，并将其配置在 TaiShan 950SuperPoD 机架中⽤于通⽤计算。凭借其专有的 GaussDB 多写（Multi-Write）分布式数据库架构，鲲鹏 950 在 OLTP数据库性能上预计⽐鲲鹏 920B 提升 2.9 倍。为了实现这⼀⽬标，通过采⽤⽀持 SMT（超线程）的新型麟犀核⼼（LinxiCore），核⼼数量翻倍⾄ 192 个。此外，华为还将⽣产⼀款较⼩的 96 核版本。每个 TaiShan 950SuperPoD机架包含 16 台双路服务器，配备⾼达 48TB 的 DDR5 内存，这表明其采⽤了 12 通道内存设计。这些机架还集成了存储和⽹络功能，将被甲⻣⽂（Oracle）的Exadata数据库服务器采⽤，并⼴泛应⽤于中国⾦融领域。该设计很可能采⽤中芯国际（SMIC）的 $_ { \mathsf { N } + 3 }$ ⼯艺⽣产，该⼯艺近期已在麒麟 9030 智能⼿机芯⽚中⾸次亮相。

Huawei’s roadmap continues into 2028 with the Kunpeng 960 series. This generation follows the trend of splitting the design into two variants. A 96 core, 192 thread high performance version will be made for AI head nodes and databases that promises a $50 \text{‰}$ improvement in per core performance, while a high-density model for virtualization and cloud compute will increase core counts to 256 and possibly beyond. By then, we expect Huawei to take significant share in Chinese hyperscaler CPU deployments.

华为的路线图通过鲲鹏 960 系列延续到了 2028 年。这⼀代产品遵循了将设计拆分为两个变体的趋势。其中，拥有 96 核 192 线程的⾼性能版本将专为 AI头节点和数据库打造，承诺单核性能提升 $50 \%$ 以上；⽽⽤于虚拟化和云计算的⾼密度型号将把核⼼数量增加到 256 核，甚⾄可能更多。届时，我们预计华为将在中国超⼤规模云服务商的CPU部署中占据显著份额。

Below we present our CPU roadmap to 2028, and detail the key features and architectural changes of the datacenter CPUs beyond 2026, including AMD’s Verano and Florence, Intel’s Coral Rapids and cancelled CPU lines, ARM’s Venom specifications, Qualcomm’s return to the datacenter CPU market with SD2, and include NVIDIA’s Bluefield-4 as a sign of how CPU deployments are evolving going forward. We then discuss the impacts of the DRAM shortage on each datacenter CPU segment and look at future CPU trends, highlighting crucial design aspects that will shape CPUs in the next decade.

下⾯我们将展⽰截⾄ 2028 年的 CPU 路线图，并详细介绍 2026 年以后数据中⼼ CPU的关键特性和架构变化，包括 AMD 的 Verano 和 Florence、英特尔的 Coral Rapids及已取消的 CPU产品线、ARM 的 Venom规格、⾼通凭借 SD2 重返数据中⼼ CPU市场，以及将英伟达的 Bluefield-4 作为 CPU部署未来演进的标志。随后，我们将讨论 DRAM短缺对各数据中⼼ CPU细分市场的影响，并展望未来的 CPU 趋势，重点阐述将在未来⼗年塑造 CPU 形态的关键设计⽅向。

# CPU Roadmap CPU 路线图

![](images/e88ca7d715af758e50af70aee7f8fd5292e82bd6354fd06ab71b422304226e71.jpg)  
SemiAnalysis CPU Roadmap 2017-2028. Source: SemiAnalysis Estimates

SemiAnalysis 2017-2028 年 CPU 路线图。来源：SemiAnalysis 估算

Our datacenter CPU roadmap features 9 companies over 12 years from 2017 to 2028 including AMD, Intel, Nvidia, Ampere, AWS, Google, Microsoft, ARM and Huawei. The roadmap for clients also feature Qualcomm’s datacenter CPUs. With the acquisition, Ampere Computing’s lineup will be changed to try to intersect with

我们的数据中⼼ CPU路线图涵盖了从 2017 年到 2028 年这 12 年间的 9 家公司，包括AMD、Intel、Nvidia、Ampere、AWS、Google、Microsoft、ARM 和华为。针对客⼾的路线图还包含了⾼通的数据中⼼ CPU。随着此次收购，Ampere Computing 的产品线将进⾏调整，以尝试与 OpenAI 的需求接轨。

# AMD EPYC Verano & Florence

![](images/8b00552cfce7d0fd1950c7aff0bca386265647632d59f1a22224c76720d623ce.jpg)  
AMD Rackscale AI Infrastructure Roadmap. Source: AMD

AMD机架级AI基础设施路线图。来源：AMD

AMD’s next generation MI500 AI racks are set to launch in 2027 with a new EPYC Verano CPU, just 1 year after Venice. To our knowledge, the Zen 7 CPU core architecture will not be ready for Verano, as the cores team works on a roughly twoyear cadence. We believe Verano will therefore be a variant of Venice, still using Zen 6 cores, and likely with the same 256-core count. The difference with Verano should be a new $\mathrm { I } / \mathrm { O }$ die on 3nm with PCIe Gen7 support and 200G Ethernet SerDes for a much

AMD 的下⼀代 MI500 AI 机架计划于 2027 年发布，搭载全新的 EPYC VeranoCPU，距离 Venice 发布仅隔⼀年。据我们所知，由于核⼼团队的⼯作周期⼤约为两年，Zen 7 CPU 核⼼架构将⽆法赶上 Verano。因此，我们认为 Verano 将是 Venice的⼀个变体，仍采⽤ Zen 6 核⼼，且核⼼数可能保持在 256 个。Verano的不同之处在于将采⽤ 3nm ⼯艺的新型 I/O 芯⽚，⽀持 PCIe Gen7 和 200G 以太⽹ SerDes，从⽽为 MI500 GPU 提供更⾼速的 Infinity Fabric 连接。这将⽀持 UALoE。

A true next generation Zen 7 EPYC, codenamed Florence, should debut in 2028 on TSMC’s A16 process with backside power. Alternatively, if AMD could do without backside power, they could wait for TSMC’s A14 process to be ready for 2029 products. We estimate core count to increase to around 320 or so.

真正的下⼀代 Zen 7 EPYC（代号为 Florence）预计将于 2028 年⾸次亮相，采⽤台积电带有背⾯供电技术的 A16 ⼯艺。或者，如果 AMD可以在没有背⾯供电的情况下完成设计，他们也可以等待台积电的 A14 ⼯艺，⽤于 2029 年的产品。我们估计其核⼼数量将增加到 320 个左右。

![](images/7b1c8272e1f57d8d51de9e34b9b3c9aee4f6228332078682e7fda837f0a6eaba.jpg)

On the core microarchitecture, AMD CTO Mark Papermaster confirmed that Zen7 introduces a new dedicated Matrix Multiplication engine for local AI computation that is known as ACE in the x86 Advisory Group. This is much like the AMX engines Intel added with Sapphire Rapids in 2023. Zen7 also adopts AVX10, the evolution of AVX512 with more features and instruction flexibility with smaller bit widths. A new interrupt model in FRED (Flexible Return and Event Delivery) and ChkTag memory tagging also debut on Zen7. All these features will have debuted earlier on Intel Diamond Rapids. Additionally, Diamond Rapids also support Advanced Performance Extensions (APX), an instruction set extension that adds access to more registers and improves general purpose performance. This does not seem to be present on Zen7.

在核⼼微架构⽅⾯，AMD ⾸席技术官 Mark Papermaster 确认 Zen7 将引⼊⼀个全新的专⽤矩阵乘法引擎，⽤于本地 AI计算，该引擎在 x86 顾问⼩组中被称为 ACE。这与英特尔在 2023 年随 Sapphire Rapids 增加的 AMX 引擎⾮常相似。Zen7 还采⽤了AVX10，这是 AVX512 的演进版本，具有更多特性，并在较⼩位宽下具备指令灵活性。FRED（灵活返回与事件交付）这⼀新中断模型以及 ChkTag 内存标记技术也将在 Zen7 上⾸次亮相。所有这些特性都将先于英特尔的 Diamond Rapids 问世。此外，Diamond Rapids 还⽀持⾼级性能扩展（APX），这是⼀种指令集扩展，可增加对更多寄存器的访问并提升通⽤计算性能。这⼀特性似乎并未出现在 Zen7 上。

# Intel Xeon Coral Rapids

With the arrival of Lip-Bu Tan and the cancellation of the 8-channel Diamond Rapids-SP, Intel hopes to accelerate the development of Coral Rapids and bring it to market earlier. Before this, Intel will release their custom Xeon CPU with an NVLink-C2C chiplet to provide an x86 alternative to NVIDIA rackscale GPU designs. Other than that, there is another victim of Lip-Bu’s streamlining. Intel’s Clearwater Forest successor is dead. The E-core Xeon line was already treading water as we detailed above, and the series will end with just 2 generations. Originally codenamed Rouge River Forest, then DMR-HD (Diamond Rapids High Density), the design reused the IMH dies on Diamond Rapids with new CBB dies each with 128 E-cores, enabling 512

随着陈⽴武（Lip-Bu Tan）的加⼊以及 8 通道 Diamond Rapids-SP 的取消，英特尔希望加速 Coral Rapids的开发并使其尽早上市。在此之前，英特尔将发布其带有NVLink-C2C ⼩芯⽚的定制⾄强（Xeon）CPU，以为英伟达（NVIDIA）机架级GPU设计提供 x86 替代⽅案。除此之外，陈⽴武的精简计划还有另⼀个牺牲品：英特尔 Clearwater Forest 的继任者已宣告夭折。正如我们上⽂详述的那样，E 核⾄强产品线本就处于停滞状态，该系列将在仅推出两代后终结。该设计最初代号为 RougeRiver Forest，后更名为 DMR-HD（Diamond Rapids High Density），它原计划复⽤Diamond Rapids 的 IMH 裸⽚，并搭配每个包含 128 个 E 核的新型 CBB 裸⽚，从⽽实现单插槽 512 核。

![](images/b78210d0798fccfbe4ed4741d2b7bbe3bfb939e06529f0dd6dc48f2b302c6304.jpg)

Intel 18A-Ultra and 14A-P. Source: Intel

Intel 18A-Ultra 和 14A-P。来源：Intel

For Coral Rapids, Intel has realized their mistake and returns SMT back to their Pcore architecture. We believe it was originally designed for Intel’s 14A process (P1280), which would only be entering risk production in 2027, meaning a product launch in late 2028 at the earliest, if not early 2029. For Intel to accelerate and bring Coral

对于 Coral Rapids，英特尔已经意识到其错误，并在其 P 核架构中重新引⼊了 SMT（超线程）。我们认为该产品最初是为英特尔的 14A ⼯艺（P1280）设计的，⽽该⼯艺要到 2027 年才会进⼊⻛险⽣产阶段，这意味着产品最早也要到 2028 年底甚⾄ 2029 年初才能发布。为了加快进度并让 Coral Rapids尽早上市，英特尔可能不得不将该设计移植到改进后的 18A-Ultra 节点上。

# ARM Venom

ARM’s successor to Phoenix, codenamed Venom, will debut in 2027. The CPU contains 228 future Neoverse V4 cores, likely derived from ARM’s C1 Ultra mobile core. The cores will be fabricated on TSMC’s N2, with all cores on a single reticlesized compute die surrounded by multiple memory and PCIe Gen 7 I/O dies in a layout similar to Nvidia’s Vera CPU. Socionext has some involvement in the design, who in 2023 designed a 32-core CPU chiplet on N2 in collaboration with ARM and TSMC.

ARM 继 Phoenix 之后的继任者，代号为 Venom，将于 2027 年⾸次亮相。该 CPU 包含 228 个未来的 Neoverse V4 核⼼，可能衍⽣⾃ ARM 的 C1 Ultra 移动核⼼。这些核⼼将采⽤台积电的 N2 ⼯艺制造，所有核⼼都位于⼀个光罩尺⼨（reticle-sized）的计算计算芯⽚上，周围环绕着多个内存和 PCIe Gen 7 I/O 芯⽚，其布局类似于英伟达（Nvidia）的 Vera CPU。索喜科技（Socionext）参与了部分设计⼯作，该公司曾于2023 年与 ARM 和台积电合作设计了⼀款基于 N2 ⼯艺的 32 核 CPU⼩芯⽚。

Interestingly, the biggest change is the move to LPDDR6 memory from traditional DDR5 DIMMs, again following Nvidia’s design choices. This move would help with package density and tighter integration with AI XPUs. A next generation Accelerator Enablement Kit, AEK over PCIe7 is used for XPU attach with coherent memory expansion.

有趣的是，最⼤的变化是从传统的 DDR5 DIMM转向 LPDDR6 内存，这再次遵循了Nvidia 的设计选择。此举将有助于提⾼封装密度，并实现与 AI XPU 更紧密的集成。下⼀代加速器启⽤套件（即基于 PCIe7 的 AEK）将⽤于 XPU 连接，并实现⼀致性内存扩展。

# Qualcomm expansion into data center

The next step in our diversification

![](images/b70e9918918d891ceb2d849ead91f8d13d0aa9a246f59459da5583f8a0532680.jpg)

![](images/0efec7a9f89c1b3a91ebeab651d9c065029ccb02b4e405b886851df667f1f38a.jpg)

Qualcomm Datacenter CPU Announcement. Source: Qualcomm, ServeTheHome

⾼通数据中⼼CPU发布。来源：⾼通，ServeTheHome

Qualcomm re-enters the Datacenter CPU Market from 2027 as they look to diversify from their mobile and modem business with datacenter CPUs and AI processors. Qualcomm did have an initial foray in 2017 with their Centriq 2400 CPU that had 48 Falkor ARMv8 cores paired with 6 channels of DDR4. However, this arrived too early, before workloads were ported over to ARM’s ISA from x86, limiting popularity and resulting in the end of the project.

⾼通计划从 2027 年起重新进⼊数据中⼼ CPU市场，旨在通过数据中⼼ CPU和 AI处理器实现业务多元化，减少对移动和调制解调器业务的依赖。⾼通曾在 2017 年进⾏过初步尝试，推出了 Centriq 2400 CPU，该处理器拥有 48 个 Falkor ARMv8 核⼼并搭配 6 通道 DDR4 内存。然⽽，这⼀产品的问世时机过早，当时⼯作负载尚未从 x86 迁移到 ARM指令集架构（ISA），导致其普及程度受限，该项⽬最终宣告终结。

Qualcomm acquired NUVIA in 2021, taking Gerard Williams III and Apple’s CPU design talents, and immediately began developing a datacenter CPU codenamed SD1. While this was never productized, we do know the specifications. SD1 contained 80 Oryon cores (that are now in the Snapdragon X Elite and 8 Elite mobile processors) on TSMC N5, 16 channels of DDR5-5600 and 70 lanes of PCIe Gen 5 on a massive $9 8 \mathrm { ~ x ~ }$ 95mm LGA9470 socket with dual-socket support. This CPU might not have launched

⾼通于 2021 年收购了 NUVIA，将 Gerard Williams III 和苹果的 CPU 设计⼈才招致麾下，并⽴即开始研发代号为 SD1 的数据中⼼ CPU。虽然该产品从未正式上市，但我们已知其规格。SD1 在台积电 N5 ⼯艺上集成了 80 个 Oryon核⼼（即⽬前骁⻰ XElite 和 8 Elite 移动处理器所采⽤的核⼼），拥有 16 通道 DDR5-5600 内存和 70 条PCIe Gen 5 通道，采⽤巨⼤的 98 x 95mm LGA9470 插槽，并⽀持双路配置。这款CPU未能发布，可能归因于 2022 年 ARM与⾼通之间的法律诉讼。

In 2025, Qualcomm officially announced their return to the datacenter CPU market in an announcement to develop and supply Saudi Arabia’s HUMAIN AI project with their own CPUs. We shall use “SD2” as the working name for this CPU generation. Qualcomm was featured in Nvidia’s NVLink Fusion release and confirmed that SD2 will support NVLink Fusion as a high-speed coherent interconnect to AI GPUs. Qualcomm’s acquisition of Alphawave Semi in 2025 will also shore up their high-speed SerDes and chiplet interconnect capabilities. In their latest Q4 2025 earnings call, Qualcomm confirmed that SD2 will ship for revenue in 2027, and called the datacenter CPU market a multi-billion dollar opportunity.

2025 年，⾼通正式宣布重返数据中⼼ CPU 市场，并宣布将为沙特阿拉伯的HUMAIN AI 项⽬开发并供应其⾃主研发的 CPU。我们将这⼀代 CPU 的代号暂定为“SD2”。⾼通出现在了英伟达（Nvidia）的 NVLink Fusion 发布名单中，并确认 SD2将⽀持 NVLink Fusion，作为连接 AI GPU 的⾼速⼀致性互连技术。⾼通在 2025 年对 Alphawave Semi 的收购也将增强其在⾼速 SerDes 和芯粒（chiplet）互连⽅⾯的能⼒。在 2025 年第四季度的最新财报电话会议上，⾼通确认 SD2 将于 2027 年开始贡献营收，并称数据中⼼ CPU市场是⼀个价值数⼗亿美元的机遇。

However, Gerard Williams III and others from the original Nuvia team decided to leave Qualcomm in January 2026, casting a shadow over the future of their CPU program. We believe the impact will be limited until beyond 2028 as the core design team has been fully integrated. Qualcomm’s complete victory over ARM’s lawsuit also means their ARM license will be maintained, and they can continue to develop their

然⽽，Gerard Williams III 及原 Nuvia 团队的其他成员决定于 2026 年 1 ⽉离开⾼通，这为其 CPU项⽬的前景蒙上了⼀层阴影。我们认为，由于核⼼设计团队已经完全整合，其影响在 2028 年之前将⾮常有限。⾼通在与 ARM的诉讼中获得全⾯胜利，也意味着其 ARM 授权将得以维持，并可以继续开发其定制 CPU 核⼼架构。

# Bluefield-4 Context Memory Storage Platform

# Bluefield-4 上下文内存存储平台

![](images/c22aad56a610825ba7954d440f67c15a2bf0c0d8b71997e04e7eb40a9e341575.jpg)

Bluefield-4 NVIDIA Context Memory Storage Platform. Source: NVIDIA CES 2026

Bluefield-4 NVIDIA 上下⽂存储平台。来源：NVIDIA CES 2026

![](images/ab73049b3bfdd34439811bdd0916167d18a2c52f4f8b0bb9cd1aff20fee8ade2.jpg)  
Bluefield-4 Package Rendering. Source: NVIDIA, SemiAnalysis Estimates

Bluefield-4 封装渲染图。来源：NVIDIA，SemiAnalysis 估算

CPUs are now featuring more in the networking stack. While previous SmartNICs and Data Processing Units (DPUs) added some ARM cores to the Ethernet controllers to perform in-network offloads and accelerations, NVIDIA takes this to the next level with their latest DPU. They are now co-packaging an entire Grace CPU alongside a ConnectX-9 chip for the Bluefield-4 DPU, used in each Rubin compute tray for the frontend NIC as well as putting four BF4s in their Context Memory Storage Platform for KV-Cache offload to high-speed NAND.

CPU如今在⽹络栈中发挥着更重要的作⽤。虽然早期的智能⽹卡（SmartNIC）和数据处理单元（DPU）是在以太⽹控制器中加⼊⼀些 ARM核⼼来执⾏⽹络内卸载和加速，但 NVIDIA 在其最新的 DPU中将这⼀理念提升到了新的⾼度。他们现在为Bluefield-4 DPU 封装了⼀颗完整的 Grace CPU 以及⼀颗 ConnectX-9 芯⽚，该 DPU被⽤于每个 Rubin计算托盘的前端⽹卡；此外，他们还在其上下⽂内存存储平台（Context Memory Storage Platform）中放置了四个 BF4，⽤于将 KV-Cache 卸载到⾼速 NAND 中。

The huge computational power of the 64 enabled Grace cores backed up by 128GB of LPDDR5 memory shows the CPU’s increasing involvement in data management for AI. Model KV-Cache offload and storage represents a third network being added to the current AI network topology of East-West (Scale-out GPU cluster scaling) and North-South (connection to storage, external resources and the Internet). With Bluefield-4, the line between a NIC with CPU compute and a CPU with networking acceleration (such as Xeon 6 SoC Granite Rapids-D) blurs even more.

拥有 128GB LPDDR5 内存⽀持的 64 个 Grace 核⼼展现出的强⼤计算能⼒，表明了CPU在 AI 数据管理中的参与度正⽇益提⾼。模型 KV-Cache 的卸载与存储代表了在现有 AI⽹络拓扑——东西向（GPU集群横向扩展）和南北向（连接存储、外部资源及互联⽹）之外增加的第三个⽹络。随着 Bluefield-4 的出现，带有 CPU 计算能⼒的⽹卡（NIC）与带有⽹络加速功能的 CPU（如 Xeon 6 SoC Granite Rapids-D）之间的界限变得更加模糊。

# DRAM Constraints on CPU Market

# DRAM 对 CPU 市场的限制

At this point in 2026, the supply chain is experiencing significant shortages in both server CPU availability and commodity DDR5 memory. Server CPU allocation will be prioritized to those who can prove to have a secure and available memory supply. This would accelerate consolidation toward the large players who have high volumes and negotiating power for DRAM such as OpenAI, Coreweave and the Cloud Hyperscalers. The incoming price hikes for CPUs across the board, combined with high memory prices, will affect each segment of the datacenter CPU market differently.

到 2026 年的这个时间点，供应链正⾯临服务器 CPU供应和通⽤ DDR5 内存的严重短缺。服务器 CPU的配额将优先分配给那些能够证明拥有稳定且可⽤内存供应的客⼾。这将加速⾏业向拥有⼤规模采购能⼒和 DRAM议价能⼒的⼤型玩家整合，如OpenAI、Coreweave 以及云端超⼤规模计算商（Hyperscalers）。随之⽽来的 CPU全线涨价，结合⾼昂的内存价格，将对数据中⼼ CPU市场的各个细分领域产⽣不同程度的影响。

For AI head nodes which come equipped with 512GB to 1TB of memory per socket, the cost and supply of memory far outweighs the cost of the CPU and the rest of the server chassis. This segment may be hit most in the future in the case where CPU supply improves while memory remains tight, still gobbled up by high margin AI accelerators. CPU vendors are fearful of memory double ordering that exacerbates the perceived memory shortage and are carefully monitoring and predicting inventory levels to manage near-term CPU demand with ongoing memory pressure.

对于每个插槽配备 512GB ⾄ 1TB内存的 AI头节点（head nodes）⽽⾔，内存的成本和供应压⼒远超 CPU及服务器机箱的其他部分。如果未来 CPU供应有所改善，⽽内存依然紧缺（仍被⾼利润的 AI加速器⼤量占据），该细分领域受到的冲击可能最为严重。CPU⼚商担⼼内存的重复下单会加剧感知上的内存短缺，因此正在严密监控并预测库存⽔平，以便在持续的内存压⼒下管理短期 CPU需求。

For CPUs used in the Cloud and virtualization markets, throughput and power efficiency are prioritized, with higher rental pricing for larger memory instances. This segment would not be affected as much by memory pricing as the percentage of spending on memory is lower. For storage and edge servers, which typically use lower tier CPUs with low core counts, CPU ASP is only a minor part of system cost. CPU supply may be diverted away from the lower end segments in the near term as CPU makers prioritise high-end, higher margin SKUs to maximise revenue in a supply constrained environment.

对于云和虚拟化市场所使⽤的 CPU，吞吐量和能效⽐被优先考虑，且⼤内存实例的租赁价格更⾼。由于内存⽀出占⽐相对较低，该细分市场受内存价格波动的影响较⼩。对于通常使⽤低核⼼数、低端 CPU 的存储和边缘服务器⽽⾔，CPU的平均售价（ASP）仅占系统成本的⼀⼩部分。在供应受限的环境下，由于 CPU制造商会优先⽣产⾼端、⾼利润的 SKU以实现收⼊最⼤化，短期内 CPU 供应可能会从低端细分市场流出。

# Future CPU Trends 未来 CPU 趋势

The humble CPU will continue to evolve throughout the next decade as computing needs change over time. The current RL training and Agentic tool use era is accelerating CPU demand like never before, with CPU designs beginning to diverge to

fit three use cases.

随着计算需求随时间不断变化，平凡的 CPU 在未来⼗年将继续进化。当前的强化学习（RL）训练和智能体（Agentic）⼯具应⽤时代正以前所未有地速度推⾼ CPU 需求，CPU设计也开始分化，以适配三种不同的使⽤场景。

High core density efficient CPUs with high throughput for cloud and general purpose compute such as Graviton5

具备⾼核⼼密度、⾼能效且拥有⾼吞吐量的 CPU，适⽤于云端及通⽤计算，例如Graviton5

High performance per core CPUs with high memory bandwidth and tight integration with AI accelerators for coherent memory expansion such as Vera

具有⾼性能单核性能、⾼内存带宽，并与 AI加速器紧密集成以实现⼀致性内存扩展（如 Vera）的 CPU。

Data processing and networking capable CPUs and DPUs to deal with the massive data requirements of AI clusters and model context offloads such as Bluefield-4

具备数据处理和⽹络能⼒的 CPU 及 DPU，⽤于应对 AI 集群的海量数据需求和模型上下⽂卸载（如 Bluefield-4）。

Going forward, we are likely to see even more specialization. In all cases, CPU sockets and core counts are getting larger with higher memory and $\mathrm { I } / \mathrm { O }$ speeds and widths, placing greater pressure on CPU interconnects and data fabrics. NoC designers will be relied on even more to create designs with very high bisection bandwidths across thousands of square millimetres of silicon and multiple chiplet crossings while maintaining full coherency with external devices and requiring much lower latencies than GPU fabrics.

展望未来，我们可能会看到更加专业化的趋势。在所有情况下，CPU插槽和核⼼数量都在不断增加，伴随着更⾼的内存与 I/O 速度及位宽，这给 CPU互连和数据织⽹（Data Fabric）带来了巨⼤压⼒。NoC设计师将更加受到倚重，他们需要设计出在数千平⽅毫⽶硅⽚上、跨越多个⼩芯⽚（Chiplet）连接，且具备极⾼对分带宽的⽅案，同时还要保持与外部设备的完全⼀致性，并满⾜远低于 GPU织⽹的延迟要求。

The adoption of LPDDR in the datacenter will continue, with PCB layer count and complexity already pushed to the limit for the large 16-channel memory designs. LPDDR6 SOCAMM modules enable far higher bandwidth density while maintaining higher capacities than on-package memory.

LPDDR在数据中⼼的应⽤将持续扩⼤，因为⼤型 16 通道内存设计已将 PCB层数和复杂度推向极限。LPDDR6 SOCAMM 模块能够实现极⾼的带宽密度，同时保持⽐封装内内存（on-package memory）更⾼的容量。

The winning design will come from the one that has the best data fabric. Some designs will employ Gigabytes of cache to hide latencies and improve memory-bound performance, while others will go to town with CXL memory expanders. We may yet see the return of HBM on CPUs, last seen in Sapphire Rapids Xeon Max and AMD’s MI300C.

获胜的设计将源于那些拥有最佳数据总线（data fabric）的设计。⼀些设计将采⽤数GB的缓存来掩盖延迟并提升受内存限制的性能，⽽另⼀些设计则会⼤规模应⽤ CXL内存扩展器。我们可能还会看到 HBM 重新回归 CPU，这种设计上次出现是在Sapphire Rapids Xeon Max 和 AMD 的 MI300C 上。

Looking even further out, will the datacenter CPU as we know it today still exist? The next era of compute demand may see the move to APU designs pioneered with AMD’s MI300A with integrated CPU cores, removing the need for CPU head nodes. APUs may also be an option for RL Training specific accelerators that can run the RL Environment locally with unified memory, shortening the round trip time of going to general purpose CPU clusters for RL. Co-Packaged Optics with memory disaggregation and pooling in JBOM “Just a Bunch of HBM” concepts and Credo’s Omniconnect memory gearboxes may reduce the need for memory expander CPUs and lower CPU attach ratios (such as 1 CPU per rack of accelerators). We also see a future where the CPU ends up integrated as the core of a massive ${ > } 4 0 0 \mathrm { T }$ switch. In any case,

展望更远的未来，我们今天所熟知的中⼼ CPU是否还会继续存在？下⼀阶段的算⼒需求可能会转向以 AMD MI300A 为先驱的 APU设计，这种设计集成了 CPU核⼼，从⽽消除了对独⽴ CPU头节点的需求。对于强化学习（RL）训练专⽤加速器⽽⾔，APU也是⼀种选择，它可以在统⼀内存下本地运⾏ RL环境，从⽽缩短前往通⽤CPU集群进⾏ RL计算的往返时间。此外，随着共封装光学（CPO）技术的发展，以及 JBOM（Just a Bunch of HBM）概念下的内存解耦与池化，再加上 Credo 的Omniconnect 内存变速箱（gearboxes），可能会减少对内存扩展 CPU 的需求，并降低 CPU的配⽐（例如每机架加速器仅配备 1 颗 CPU）。我们还预⻅到⼀种未来，CPU最终会被集成到容量超过 400T 的巨型交换机核⼼之中。⽆论如何，CPU 将作为计算机最基础的核⼼继续存在。

Contact us at sales@semianalysis.com for the following data.

请通过 sales@semianalysis.com 联系我们以获取以下数据。

Bill of Materials (BOM) Costing

物料清单 (BOM) 成本核算

Provide a table that breaks down the cost of production of 2026 x86 Datacenter CPUs. For each processor family, costing of different product tiers in the SKU stack will be provided.

请提供⼀份表格，详细列出 2026 年 $\mathbf { \delta X 8 6 }$ 数据中⼼ CPU 的⽣产成本。针对每个处理器系列，将提供其 SKU堆栈中不同产品层级的成本估算。

Variants include AMD Venice SP7 and SP8 in both Classic and Dense CCD configurations, Intel Diamond Rapids-AP UCC 16-channel and Diamond Rapids-SP HCC and LCC 8-channel.

变体包括采⽤经典（Classic）和密集（Dense）CCD 配置的 AMDVenice SP7 和 SP8，以及 Intel Diamond Rapids-AP UCC 16 通道、Diamond Rapids-SP HCC 和 LCC 8 通道版本。

Include BOM costing of NVIDIA Grace and Vera ARM CPUs as well as other discussed ARM CPUs as a means of comparison to the x86 CPUs

listed above.

包含 NVIDIA Grace 和 Vera ARM CPU 以及其他讨论过的 ARM CPU 的物料清单（BOM）成本，作为与上述 x86 CPU的对⽐⼿段。

Cost breakdown into active silicon (including CPU, SoC, and I/O), advanced packaging (2.5D and hybrid bonding), traditional packaging cost including yield impact and product testing costs.

成本细分为：主动硅⽚（包括 CPU、SoC和 I/O）、先进封装（2.5D和混合键合）、传统封装成本（包括良率影响和产品测试成本）。

Active Silicon factors in all die sizes, process technology and metal layers, yielded dies per wafer, wafer cost, and number of dies per package. For example, active silicon cost of the top-end 256-core AMD Venice SP7 will be computed from TSMC N2 wafer cost with 8 compute dies and TSMC N6 wafer cost with 2 IO dies.

主动硅⽚成本考虑了所有芯⽚尺⼨、⼯艺技术和⾦属层、每⽚晶圆的合格芯⽚数、晶圆成本以及每个封装中的芯⽚数量。例如，顶配 256 核 AMD VeniceSP7 的主动硅⽚成本将根据 TSMC N2 晶圆成本（含 8 个计算芯⽚）和 TSMCN6 晶圆成本（含 2 个 IO 芯⽚）计算得出。

Advanced packaging cost factors in type (e.g., CoWoS-L for AMD Venice, EMIB and Foveros Direct 3D for Intel Diamond Rapids), area of interposer and Hybrid bond size, number of die to-die links and Known Good Die testing. Yield loss from the advanced packaging process will be accrued as additional active silicon cost due to wasting good dies on faulty assemblies.

先进封装的成本因素包括封装类型（例如 AMD Venice 采⽤的 CoWoS-L，Intel Diamond Rapids 采⽤的 EMIB 和 Foveros Direct 3D）、中介层⾯积和混合键合尺⼨、芯⽚间互连链路数量以及已知合格芯⽚（KGD）测试。先进封装⼯艺产⽣的良率损失将计⼊额外的活性硅成本，因为故障组装会浪费掉合格的芯⽚。

Traditional packaging cost includes substrate cost that factors in material, layer count, and area, as well as integrated passive devices, TIM and lid costs

传统封装成本包括基板成本（计⼊材料、层数和⾯积），以及集成⽆源器件、热界⾯材料（TIM）和顶盖成本。

Testing costs include ATE/SLT and Burn-in cost on the package level. Losses from device binning will increase the average per package BOM cost.

测试成本包括封装级的 ATE/SLT 和⽼化测试成本。设备分级（Binning）产⽣的损失将增加每个封装的平均物料清单（BOM）成本。

# Architectural Design and Performance Analysis

# 架构设计与性能分析

List the full specifications of AMD Venice and Intel Diamond Rapids, including but not limited to: core counts, TDP, cache sizes, memory bandwidth, PCIe and CXL IO lane counts, multi socket interconnect specifications (AMD XGMI and Intel UPI).

列出 AMD Venice 和 Intel Diamond Rapids 的完整规格，包括但不限于：核⼼数量、TDP、缓存⼤⼩、内存带宽、PCIe和 CXL IO通道数、多插槽互连规格（AMD XGMI 和 Intel UPI）。

Provide diagrams of CPU floorplan layout and topology, including core and Last Level Cache placement, mesh interconnect sizes, die-to-die PHYs and IO PHYs.

提供 CPU布局图（Floorplan）和拓扑结构图，包括核⼼与末级缓存（LLC）的布局、Mesh 互连尺⼨、Die-to-Die PHY 以及 IO PHY。

Analysis of floorplan layout and topology and the changes across CPU generations, with commentary on the difficulty of scaling a mesh architecture to large sizes.

分析布局图和拓扑结构及其跨代演进，并对将 Mesh架构扩展⾄⼤规模尺⼨的难度进⾏评论。

Comparison of layout between AMD, Intel, ARM and its impact on NUMA domains and core clustering with multiple Last Level Cache domains

对⽐ AMD、Intel、ARM 的布局差异，及其对 NUMA 域、核⼼集群以及多个末级缓存域的影响。

Provide integration schematics of advanced packaging, including layout of chiplets, interposer sizes, and pitches.

提供先进封装的集成⽰意图，包括芯粒（chiplets）布局、中介层尺⼨以及间距。

Discussion of advanced packaging technology selection(CoWoS-L (AMD Venice), CoWoS-R (NVIDIA Vera), and EMIB/Foveros Direct 3D (Intel Clearwater Forest)) and its impact on cost, power, and performance

探讨先进封装技术的选择（CoWoS-L (AMD Venice)、CoWoS-R (NVIDIAVera) 以及 EMIB/Foveros Direct 3D (Intel Clearwater Forest)），及其对成本、功耗和性能的影响。

Detail scalability challenges on high core count CPU designs and the impact to inter-core latency, memory access uniformity and latency

详述⾼核⼼数 CPU设计中的可扩展性挑战，以及对核间延迟、内存访问均匀性和延迟的影响。

Provide internal performance estimates (e.g. SPECint2017) for AMD Venice and Intel Diamond Rapids with analysis on performance scalability with respect to core count and chip cost

提供 AMD Venice 和 Intel Diamond Rapids 的内部性能预估（如SPECint2017），并分析性能可扩展性与核⼼数量及芯⽚成本的关系。

![](images/89ef49d5ab8203674c163c3d9f59988e3702d6ccd23bdbbecd1f627aaa76642e.jpg)

# Recommend SemiAnalysis to your readers

# 向您的读者推荐 SemiAnalysis

Bridging the gap between the world's most important industry, semiconductors, and business.

![](images/55122ba13ed807b9c61ed77edc6d46f07db9c039c22854272b3e1f4322f0f9c3.jpg)

91 Likes 91 赞 ∙ 3 Restacks 3 转推

![](images/025d71f15d8095c4915af53daac776079e9cce6c33dc968e3363126ca0d0311d.jpg)

Previous

![](images/45f89bbc654b69bc0869320d28d6df1a52f0a79545bf1f46e12e717ebc2bd814.jpg)

# Discussion about this post

# 关于本文的讨论

Comments

![](images/afabc320b4f94dcfdb45c7e5048a612a75d47afd12dec06f4a3ffbfd41362b6d.jpg)

Restacks

转推

![](images/46fb7cda84d08957a99e89ed9726a2b9bbab8ebbaa1d5a2bfc97a091667b7d6f.jpg)

Write a comment...