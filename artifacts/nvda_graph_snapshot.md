# NVDA Graph Snapshot

- Generated at: 2026-03-11T17:29:26.199988
- Neo4j: `bolt://localhost:7687` / DB `nvda`
- Seed EID: `NVDA`

## 1-hop Relation Types
- PRODUCT_LAUNCH: 8
- HAS_HYPEREDGE: 7
- MARKET_LEADERSHIP: 4
- STOCK_RATING: 4
- FINANCIAL_FORECAST: 2
- EQUITY_VALUATION: 2
- SUPPLY_CHAIN: 2
- COMPETITIVE_LANDSCAPE: 2
- PRODUCT_REVENUE_DRIVER: 2
- STOCK_SENTIMENT: 2
- TECHNOLOGY_PARTNERSHIP: 2
- SHIPMENT_FORECAST: 2
- PRODUCT_SCHEDULE: 2
- CUSTOMER_DEMAND: 2
- EARNINGS_FORECAST: 2
- ECONOMIC_IMPACT: 2
- REVENUE_DRIVER: 2
- PRODUCT_ROADMAP: 2
- PRODUCT_UPGRADE: 2
- SUPPLY_CHAIN_LEADER: 2
- PRODUCT_CERTIFICATION: 2
- SUPPLY_CHAIN_STABILITY: 2
- CROWDING_ANALYSIS: 2
- PARTNERSHIP: 2
- COLLABORATION: 2
- PRODUCT_UPDATE: 2
- TECHNICAL_RATING: 2
- SUPPLY_CHAIN_DEPENDENCY: 1
- SUPPLY_CHAIN_RELATION: 1

## 1-hop Evidence Coverage
- edges_total: 71
- with_evidence: 33
- with_source_file: 64

## 2-hop Stats
- distinct_targets: 121
- distinct_rels: 178
- path_count: 158

## Sample Edges
- NVDA -[SUPPLY_CHAIN_DEPENDENCY]-> TSMC | source_file=2026 年展望：偏好 AI 领域而非非 AI 领域；逻辑芯片与存储芯片均具吸引力-2026 Outlook Prefer AI to Non-AI; Both Logic and Memory Are Attractive.json
- NVDA -[FINANCIAL_FORECAST]-> REVENUE | source_file=2026 年科技与 AI 革命展望.json
- NVDA -[FINANCIAL_FORECAST]-> N_67362DFB | source_file=2026 年科技与 AI 革命展望.json
- NVDA -[EQUITY_VALUATION]-> N_662A5B06 | source_file=半导体 - CES 2026 要点：AI 势头延续；模拟芯片数据边际向好_ Semiconductors_ CES 2026 Takeaways_ AI strength continues; incrementally positive analog datapoints.json
- NVDA -[EQUITY_VALUATION]-> TARGET PRICE | source_file=半导体 - CES 2026 要点：AI 势头延续；模拟芯片数据边际向好_ Semiconductors_ CES 2026 Takeaways_ AI strength continues; incrementally positive analog datapoints.json
- NVDA -[SUPPLY_CHAIN]-> N_0590B7D8 | source_file=半导体_AI 芯片测试-先进封装时代背后的隐形基础设施_MPI 相关举措：买入评级，风险较高-Semiconductors AI Chip Testing - The Hidden Infrastructure Behind the Age of Advanced Packaging Initiate on MPI at BuyHigh Risk .json
- NVDA -[SUPPLY_CHAIN]-> ASE TECHNOLOGY HOLDING | source_file=半导体_AI 芯片测试-先进封装时代背后的隐形基础设施_MPI 相关举措：买入评级，风险较高-Semiconductors AI Chip Testing - The Hidden Infrastructure Behind the Age of Advanced Packaging Initiate on MPI at BuyHigh Risk .json
- NVDA -[PRODUCT_REVENUE_DRIVER]-> N_20CEDCEB | source_file=美国半导体-2026 年行业及个股十大速览表-U.S. Semiconductors & Semicap Equipment - Ten cheat sheets for our sector & stocks in 2026.json
- NVDA -[PRODUCT_REVENUE_DRIVER]-> BLACKWELL | source_file=美国半导体-2026 年行业及个股十大速览表-U.S. Semiconductors & Semicap Equipment - Ten cheat sheets for our sector & stocks in 2026.json
- NVDA -[TECHNOLOGY_PARTNERSHIP]-> N_EECFCF93 | source_file=美国半导体与半导体设备・SemiBytes：CES 前瞻、2025 回顾US Semiconductors and Semi Equipment_ SemiBytes_ CES Preview, 2025 in Retrospective.json
- NVDA -[TECHNOLOGY_PARTNERSHIP]-> GROQ | source_file=美国半导体与半导体设备・SemiBytes：CES 前瞻、2025 回顾US Semiconductors and Semi Equipment_ SemiBytes_ CES Preview, 2025 in Retrospective.json
- NVDA -[SHIPMENT_FORECAST]-> N_E5F49591 | source_file=英伟达-H200 上行空间，Vera Rubin 助力再跃升.json
- NVDA -[SHIPMENT_FORECAST]-> H200 | source_file=英伟达-H200 上行空间，Vera Rubin 助力再跃升.json
- NVDA -[EARNINGS_FORECAST]-> N_CE8E4A18 | source_file=英伟达-H200 上行空间，Vera Rubin 助力再跃升.json
- NVDA -[EARNINGS_FORECAST]-> EPS | source_file=英伟达-H200 上行空间，Vera Rubin 助力再跃升.json
- NVDA -[ECONOMIC_IMPACT]-> REVENUE MULTIPLIER | source_file=2026 年科技与 AI 革命展望-1e3c46e00f48.json
- NVDA -[ECONOMIC_IMPACT]-> N_EE5FE8B6 | source_file=2026 年科技与 AI 革命展望-1e3c46e00f48.json
- NVDA -[PRODUCT_UPDATE]-> KYBER PLATFORM | source_file=GF-PCB.json
- NVDA -[PRODUCT_UPDATE]-> N_4985AC10 | source_file=GF-PCB.json
- NVDA -[MARKET_LEADERSHIP]-> AI REVOLUTION | source_file=2026 年科技与 AI 革命展望-1e3c46e00f48.json
- NVDA -[MARKET_LEADERSHIP]-> N_12FD5F43 | source_file=2026 年科技与 AI 革命展望-1e3c46e00f48.json
- NVDA -[MARKET_LEADERSHIP]-> N_8F6834D4 | source_file=科技硬件：CES 2026 _ AI定义端侧硬件，云端硬件革新重构-260109-19页.json
- NVDA -[MARKET_LEADERSHIP]-> CLOUD HARDWARE | source_file=科技硬件：CES 2026 _ AI定义端侧硬件，云端硬件革新重构-260109-19页.json
- NVDA -[TECHNICAL_RATING]-> N_62219A32 | source_file=技术策略 2026 年展望：押注晴天，仍备雨伞-Technical Strategy_ 2026 Year-Ahead Outlook_ Betting on Sunshine, Still Packing an Umbrella. Thu Nov 20 2025_副本.json
- NVDA -[TECHNICAL_RATING]-> BULLISH TREND | source_file=技术策略 2026 年展望：押注晴天，仍备雨伞-Technical Strategy_ 2026 Year-Ahead Outlook_ Betting on Sunshine, Still Packing an Umbrella. Thu Nov 20 2025_副本.json
- NVDA -[PRODUCT_ROADMAP]-> VR300 (KYBER) | source_file=GF-PCB-fc9fcb09d5fd.json
- NVDA -[PRODUCT_ROADMAP]-> N_0F81F832 | source_file=GF-PCB-fc9fcb09d5fd.json
- NVDA -[PRODUCT_LAUNCH]-> N_5C9F8A18 | source_file=全球半导体：英伟达采用推理上下文内存存储，NAND 供应短缺预计进一步加剧-Global Semiconductors NAND Supply Shortage Expected to Deepen Further as Nvidia Adopts Inference Context Memory Storage.json
- NVDA -[PRODUCT_LAUNCH]-> N_D47669C7 | source_file=半导体 - CES 2026 要点：AI 势头延续；模拟芯片数据边际向好_ Semiconductors_ CES 2026 Takeaways_ AI strength continues; incrementally positive analog datapoints.json
- NVDA -[PRODUCT_LAUNCH]-> N_262F0278 | source_file=半导体 - CES 2026 要点：AI 势头延续；模拟芯片数据边际向好_ Semiconductors_ CES 2026 Takeaways_ AI strength continues; incrementally positive analog datapoints.json