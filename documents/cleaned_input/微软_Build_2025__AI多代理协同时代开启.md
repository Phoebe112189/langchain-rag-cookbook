---
eid: 96468d3156e2f63d85882d66f73d16d0bed33c21
research_type: T3
priority: 7
is_stale: true
strategic_alert: false
topic_tags: ["us_macro"]
---
微软 Build 2025 ：AI多代理协同时代开启


**微软近期举办了2025年的build大会，微软宣布将把“生成式 AI + 代理”重构为一条端到端的平台战线，这既是微软新护城河，也是开发者的新赛道。**


Build 2025 聚焦“开放代理生态”。微软以云-端-浏览器-OS-Web五层，推出 Foundry(云/本地)、Edge SLM、MCP 协议，统一模型接口；Copilot 升级多代理编排，自主管理工作流；NLWeb 让网页秒变对话；Entra Agent ID 把 Zero Trust 扩至数字代理。核心趋势：多模型×多代理协同、端侧低成本推理、统一身份治理与可观测性，推动 AI 大规模落地。

> “These agents … will operate seamlessly across individual, organizational and business contexts—this is the open agentic web.”
>
> —Satya Nadella Keynote

> “Multi-agent workflows provide a stateful layer to manage context, handle errors, and maintain long-running processes.”
>
> —Azure AI Foundry

> “Our goal is simple: bring the same protections you rely on for workforce identities to AI agents—your new digital teammates.”
>
> —Microsoft Entra 团队

* * *

### “代理时代”正式开启，Satya Nadella 把 2025 年定位为 _Agentic Web_ 元年，宣布微软将在云、操作系统、浏览器和生产力套件里，全面支持可协作、可托管、可治理的 AI 代理。

### 协议的打通也很关键，具体参见前期文章[必争双重护城河：AI-Agent 协议时代的“下一站赢家”是？](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247485726&idx=1&sn=f9b534090c325144442a854eca63ca26&scene=21#wechat_redirect)，协议打通、API降价、大模型越来越强都直接导向一个行业的新阶段。

### 行业正式，从“大模型”进入到“多代理”

**爆发式采用，Kevin Scott 在大会上披露，过去 12 个月 Copilot 与定制 AI 代理的调用量** **翻了一倍以上**，显示“代理”正成为继云计算之后的新工作负载类型。

**“开放代理 Web” 愿景，Satya Nadella 把 MCP（Model Context Protocol）比作 “AI 应用的 USB-C”，宣布 Windows、Edge、M365 将原生支持该协议，让本地与云端代理互联互操作。**

**多代理编排成为默认范式，Copilot Studio 的** _Multi-agent Orchestration_ 预览版引入状态管理、错误恢复与长任务调度，HR、IT、Finance 等领域可用专职代理在同一对话流内协作。

* * *

### 微软build大会展示的AI 业务矩阵与落地示例

云与平台 Azure AI Foundry，多代理工作流（A2A/MCP），Agentic Retrieval，Foundry Observability等成为重点推进对象。以Stanford Medicine 肿瘤多学科会诊为例：10+ 专科代理自动汇总病历、影像、临床试验，EHR 摘要时间从 3 小时降至 分钟级，打通 Teams 与 EHR 系统；

操作系统 Windows AI Foundry，统一推理 Runtime，Foundry Local（Ollama / NIMs），Perplexity 桌面版用 MCP 语义检索本地文档，离线运行 Phi-4-mini，本地 NPU + 小模型，推理成本≈ 1/25 云端；

身份与安全 Entra Agent ID，代理统一目录，条件访问 / 最小权限，ServiceNow、Workday 将原生对接，代理自动入库、审计，把 Zero Trust 从员工扩展到“数字同事"；

开发者工具 GitHub Copilot，Coding Agent GA，Agentic DevOps 流水线，Azure SRE Agent 可自修复管道、提交 PR，释放>30 % 开发/运维人时；

Web 体验 NLWeb，HTML 属性 + JS API 即可接入 LLM，对话即导航，电商站点“找 $50 以下婚礼礼服”即时过滤，降低前端复杂度，语义搜索转化率↑；

行业场景，Met Office、Azure 超算，每日 50 Bn 观测值推理，预测期限翻倍，AISIN 助听、NFL Combine 体测、秘鲁教育等，说明推理已渗透到气象、制造、教育、体育等高价值场景。

### 可以看到，微软AI 时代的关键战略依然是围绕基础工具与使用场景平台化作为根本目标

**① 平台化 vs. 单点模型**

微软选择 _层层向下渗透_（云 → OS → 浏览器 → 工具链），用 MCP + Entra 统一安全与调用语义，避免“模型孤岛”。对开发者意味着：写一次代理，可横跨 Edge、Windows、Teams、Azure。

**② 成本与可治理**

小模型 (_Phi-4-mini_) + Foundry Local 把推理 TCO 降至云端不足 5 %，同时借 Observability 与 Red Team Agent 做质量/安全闭环。可预见资本开支从“训练 GPU”转向“推理 NPU + 监控”。

**③ 信任与合规**

Entra Agent ID 与 Agent Evaluators 让企业首次有手段对代理做 _身份＋行为_ 双重审计，为金融、医疗等高敏领域铺路。

**④ 多模型生态**

Azure Model Catalog 开放 xAI Grok、Anthropic Claude 等；“多模型×多代理”削弱单一供应商锁定，利好第三方模型厂商与垂直 SaaS。

###

### 通过这种协同，微软将构建坚实的端到端协同的“护城河”

*   **同一协议栈 (MCP)把云-端-浏览器-网页缝成一体，降低开发者多端移植成本；**

*   **身份与安全统一：Entra Agent ID 为代理发证书，Zero Trust 延伸到“数字同事”，解决企业落地顾虑；**

*   **成本递减阶梯：云大模型 → Windows NPU 小模型 → Edge SLM，把推理成本切成三段，可覆盖从高价值工作流到轻量消费的全光谱场景。**


对于行业来说，微软大会正式宣告行业从 POC快速到推理放量的阶段：

1.  ### 2023-24 POC，单代理、有限场景试点，Copilot 初代，90 % Fortune 500 已尝试，开发者主要在测试/原型；

2.  ### 2025 生产化，多代理协作、Observability、身份治理，Foundry Observability, Agent ID, Multi-agent Orchestration，Stanford、Met Office 已在核心流程上线；

3.  ### 2026+ 放量，成本最优（小模型/NPU）+ 行业套件，Windows AI Foundry、Phi-4、小模型边缘推理，Edge-side inference 请求占比快速攀升（预估 CAGR > 150 %）。


**所以，结合微软本季度的财报[证明自己，云与AI应用皆提速：微软与Meta不惧关税](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247485745&idx=1&sn=d38a9e47ba06102afea1de5f799b191a&scene=21#wechat_redirect)以及build大会**：2025 年，整个AI应用已进入 **“批量上线 + 推理成本优化”** 的拐点；决策重点从“能不能做”转向“做得稳、做得廉、做得安全”。

对产业链意味着：

**算力结构：训练增速放缓，推理 / NPU 渗透加速。**

**软件栈：Observability、RAG 管理、身份治理将成为新投资热点。**

**所以优先关注**_推理收入耦合度高_、_治理工具链强_、_多模型扩展快_ 的平台型公司。

开放协议 + 多代理协作 + 端云一体，是微软押注的护城河，也是 AI 行业迈向规模化推理的分水岭；未来 12-18 个月，谁能在成本、治理、生态 三点成势，谁就能坐上“代理时代”的增长飞轮。

1 | 曲线定位：企业正处于哪一段 S-Curve？

① 规模延伸，云 / SaaS 渗透率<30%，主靠新增席位，单位经济稳定、ARR 线性上行，已过：O365 MAU≈ >380 M；Azure 客户> 95% Fortune 500

② 结构升级，存量基座上，AI 模块 ASP 抬升，产品重定价 / 捆绑，首批付费客户快速扩散，以copilot最为典型，主势段：Copilot $30 /Seat / 月，230 k 组织落地，渗透率~5%，仍低于 Teams 65% 渗透率；

③ 加速度赛段，AI-Native 产品，渗透率<5%，YoY >100%，客户数 & 使用量倍增，商业模型仍在探索，Windows AI Foundry / Edge SLM 本地推理正冲曲线③

结论 1：MSFT 正处于 ②→③ 过渡（云存量重定价 + 本地小模型边缘推理打开新 TAM）；AI-Native 应用整体仍在 ③，但斜率差异大。

2 | “渗透率斜率 × 客单价弹性” 快速筛选
------------------------

> 渗透率斜率 = 当季新增渗透率 / 历史渗透率
>
> **客单价弹性** = 新 AI 模块 ASP / 基础 Seat ASP


**结论 2**：在可投资、数据透明、机构可承受流动性的范围内——

> ① Microsoft 365 Copilot 与 ServiceNow Gen-AI（Now Assist）目前 “斜率×弹性” 最高，且收入规模已足以驱动 EPS 上修。
>
> **② Windows AI Foundry / Edge SLM** 拥有最大的理论乘数，但仍处种子期，需跟踪 NPU 出货 + ISV 生态。

3 | 4 Rings 评分（网络×现金×平台×韧性）


结论 3：Microsoft 双料项目在 4 Rings 上壁垒最强，斜率×弹性突出，满足“估值放大点”定义；ServiceNow 为云/SaaS 曲线② 的纯 AI 升级，又享强粘性流程网络，亦值得关注。

**所以，当前微软凭借现有云/SaaS 基座 + AI 客单价提升，新收入斜率已显著高于传统 O365；搭配 Windows 端推理打开二次 TAM，****明确处在估值放大点**。

**AI-Native 应用，虽斜率高，但弹性和 4 Rings 壁垒参差不齐；需精选** **结构升级 + 平台护城河** 并存的品种（如 ServiceNow、特定 DevOps 平台）。

**Top pick：****Microsoft 365 Copilot**（短中期）+ **Windows AI Foundry 生态**（中长期），兼顾斜率与安全垄断力，是当前“斜率×弹性”综合得分最高的赛道与标的。

在“曲线② 结构升级”冲向“曲线③ 加速度”之际，拥有庞大存量网络、可刚性提价的 MSFT Copilot，提供了最佳的 斜率×弹性×护城河 组合，堪称 AI 估值放大点的教科书案例。

全文完。
