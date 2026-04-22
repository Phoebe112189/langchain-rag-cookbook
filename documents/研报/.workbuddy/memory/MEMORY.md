# 研报分流 Agent — 长期记忆

## 目录结构

```
研报/
├── 美股个股/        # 单一美股上市公司研报
│   └── 待确认美股/  # 美股个股/美国行业/美国宏观等待人工复核
├── 日韩股/          # 韩国个股/市场、日本相关
├── 台股/            # 台湾个股/市场
├── AH股/            # A股、H股、中国相关
│   └── 待确认/      # AH股/中国行业/宏观等待人工复核
├── 美国宏观经济/    # 美国经济/利率/通胀/消费者/宏观评论
├── 大宗商品/        # 原油/农产品/化肥/煤炭价格与供需（金属已独立）
├── 金属/            # 黄金/白银/铜/铝/锂/稀土/矿业等金属行业研究
├── 能源/            # 电力/公用事业/石油/天然气/核能/能源行业研究
├── 交易台/          # 交易策略/市场情绪/资金流向/日终总结
│   └── 待确认/      # 规律推演的，待人工复核
├── 复核区/          # 探针扫描的问题文件夹
└── (根目录)         # 未分类
```

## 分流规则（严格按文件夹名称匹配）

### 美股个股
- 以明确美股公司名开头：博通/AVGO、甲骨文/Oracle、特斯拉/TSLA、奈飞/Netflix、微软/MSFT、康宁/GLW、Palantir/PLTR、MRVL、OpenAI、Anthropic、xAI
- 英伟达/NVIDIA/NVDA、美光/Micron/MU、AMD、亚马逊/Amazon/AMZN 开头
- 投行前缀+美股代码：`UBS-NVIDIA Corp`、`UBS-Advanced Micro Devices`、`Morgan Stanley-Ciena`、`J.P. Morgan-Hardware & Networking`（含CIEN/CSCO等）
- 排除：多公司对比报告（如 InferenceX NVIDIA vs AMD vs Hopper）、WIRED 新闻稿

### 美国行业研究（新增 2026-04-21）
- `Americas Technology_` 开头系列（Hardware/Internet/Software/Semiconductors）
- `US Semiconductors` / `US Communications Equipment` / `US Equity Strategy` / `US Internet` 开头
- `North America Hardware & Storage` / `North American Energy and Utilities` / `North America Midstream Energy` 开头
- `Global I/O Memory Semis`（全球存储半导体-HBM）→ 美国半导体行业
- `Global Tech Platforms_ Digital ad`（全球科技平台数字广告）→ 美国互联网行业
- `BERNSTEIN：美国半导体` / `Barclays-IT Hardware` / `CITI-2Q26 IT Hardware` 开头
- `模拟芯片前瞻` / `半导体设备与存储前瞻` → Americas Technology Semiconductors
- `硬件与网络` / `花旗：Dell'Oro` → 美国通信设备/硬件行业
- `英伟达相关评论：暖通空调OEM...NVDA comments` → 美国多行业（非个股）
- `能源与公用事业-AI与数据中心` / `能源基建` → North American Energy

### 日韩股
- SK海力士、三星电子、三星代工、South Korea 专题
- 排除：全球存储技术周刊（周报性质覆盖面广）

### 台股
- "台湾科技"开头的行业报告
- **台积电/TSMC 专题**：台积电（2330.TW/TSM）相关研报归入台股，包括：
  - `台积电`/`TSMC`/`TSM` 开头的个股研报
  - `Greater China Technology Hardware` / `Greater China Semiconductors` 系列中，以台积电为主要标的的研报 → 台股
  - 碳化硅先进封装等虽提到台积电但更偏行业分析的 → 仍归台股（台积电是行业核心标的）
- **原则：台积电是台湾公司，不属于中国，凡以台积电为主要标的的研报一律归台股**
- 排除：全球半导体行业周报（覆盖面广，不以台积电为主体）

### AH股
- 中国相关个股（赣锋锂业/宁德时代/阿里巴巴/哔哩哔哩/华虹半导体/阳光电源/地平线机器人/潍柴动力/MiniMax）
- 腾讯控股（0700.HK）系列
- "中国XXX"开头的宏观行业报告、两会解读、香港市场、汇丰中国、中金公司
- 跨资产简报涉及中国股市的
- `Greater China Technology Hardware` / `Greater China Semiconductors` 系列 → 大中华行业研究（**注意：如以台积电为主体则归台股**）
- `SEMICON China` + 中国AI产业 → 中国行业
- `Buy Meitu, Sensetime` / `China Software` / `China Macro Themes` → 中国个股/宏观

### 美国宏观经济
- `美国经济`/`美国利率策略`/`美国消费者`/`2026美国经济` 开头
- `宏观研究关注重点_美国增长` → 美国宏观
- `美联储表态` / `Fed speak` → 美国宏观
- `彭博：全球经济形势分析：美联储抑制降息预期` → 美国宏观
- 大摩美国通胀专题
- 全球宏观 Commentary（非交易思路类），如：全球宏观：中东局势/滞胀担忧/杰克逊霍尔/风险释放等
- GS Equity Radar 类宏观周报
- 排除：全球宏观策略：观点与交易思路（→交易台）

### 大宗商品
- 原油/石油：`原油`/`石油`开头（分析/评论/追踪）、实物油价、Bernstein Oil & Gas、全球油气及炼油
- 天然气/LNG：`天然气`开头、全球天然气与电力、LNG供应浪潮
- 农产品/煤炭：全球农业策略师、尿素/钾肥/大豆、煤炭评论
- 排除：能源股研究、电力股/数据中心电力需求、铝电解电容、核能行业股、燃料电池
- 排除：金属相关（已独立为金属目录）

### 金属（新增 2026-04-22）
- **黄金/白银**：`黄金`/`金价`/`白银`/`银价`/`Gold`/`Silver` 开头、贵金属分析
  - `全球黄金：...Gold 6K` → 金属
  - `白银即将崩盘`/`白银泡沫是否即将破裂`/`芝加哥商品交易所会出手抢购白银` → 金属
  - `能源与黄金市场展望` → 金属（黄金为主题）
- **铜/铝/基础金属**：`基础金属`/`铜`/`铝行业`/`有色金属`/`Base Metals`/`Copper`/`Alumin` 开头
  - `基础金属-铜`/`基础金属-铝` → 金属
  - `铜_上调...价格预测`/`铝行业：中东供应风险` → 金属
  - `有色金属：聚焦：铝` → 金属
- **金属市场综合**：`金属`/`Metal Matters`/`Metals Weekly`/`metal&ROCK` 开头
  - `金属市场观察`/`金属要闻`/`金属：白银表现`/`金属：铝业` → 金属
  - `金属与大宗商品` → 金属
  - `高盛闭门会-中东事件对金属价格` → 金属
- **锂/稀土/矿业**：`锂`/`稀土`/`矿业`/`Lithium`/`Rare Earth`/`Mining` 开头
  - `全球锂市场在行动 2026` → 金属
  - `稀土回归基本面` → 金属
  - `矿业策略_中国需求` → 金属
- **注意**：`金属：铀类公用事业板块重启` → 金属（铀价/供需分析，非能源行业运营）
- 排除：`铝电解电容`（电子元器件→半导体/行业）、黄金作为宏观指标的交易台报告

### 能源（新增 2026-04-21）
- **石油/原油**：`原油库存`/`原油监测`/`石油手册`/`石油传染风险`/`Oil Monitor`/`Oil Manual`
- **天然气/LNG**：`卡塔尔液化天然气`/`全球天然气`/`LNG`
- **核能**：`核能_能源`/`核电要点`/`Nuclear`/`SMR`/`铀`
- **电力/公用事业**：`电力`/`Power`/`公用事业`/`Utilities`/`US Power & Utilities`
  - `AI 数据中心电力需求 GS SUSTAIN` → 能源
  - `智能体AI提振电力需求` → 能源
  - `摩根士丹利：Meta签署数据中心电力` → 能源（Constellation Energy个股）
  - `人工智能实验室如何解决电力危机` → 能源
  - `瑞银清洁能源AI数据中心` → 能源
  - `高盛发电机CAT涡轮机` → 能源
- **能源行业综合**：`能源-`/`能源与电力`/`能源与矿业`/`能源大宗商品`/`Energy & Power`/`Energy Commodities`/`美洲能源`
- **高盛能源会议系列**：`高盛闭门会-能源/电力/电网`
- 排除：`AI 数据中心电源半导体`(→半导体)、`电力与冷却解决方案-伊顿`(→大中华硬件)、`亚洲经济与能源`(→宏观)、`宏观核心议题-霍尔木兹与能源价格`(→宏观)

### 交易台
- **EOD日终**：`EOD` 开头
- **隔夜美股**：`昨夜美股`/`隔夜美股` 开头
- **ZeroHedge市场评论**：`ZeroHedge` 结尾（排除纯军事/地缘新闻、排除宏观类转美国宏观经济）
- **资金流向**：`资金流向`/`Flow of Funds`/`Flow show`
- **宏观交易思路**：`全球宏观策略` + `交易思路`/`Trade Ideas` + `buy the dip`
- **跨资产配置监测**：`跨资产动态`/`跨资产聚焦`/`跨资产配置`/`Cross-Asset Spotlight`（排除主题展望类）
- **量化分析**：`量化分析`/`Quantifying Market`
- **市场情绪/压力**：`市场压力`/`压力监测`/`过度持仓`/`极度看涨`/`失血`/`MAGs`/`风险偏好`/`Risk-On`/`Risk-Off`
- **市场判断**：`见底`/`反弹`/`泡沫`/`做空`/`崩盘`/`恐慌`/`逢低`/`逢高`/`buy dip`
- **期权/衍生品**：`期权到期`/`GOAL风险追踪`
- **事件驱动**：`股市对战争`/`风险重定价`
- **PM月报**：`投资组合经理月报`/`Portfolio Manager`
- **技术策略**：`技术策略` 开头
- **投资者情绪**：`投资者情绪调研`/`investor pulse`
- **主题量化**：`主题浪潮`/`Thematic Tides`
- **宏观会议**：`宏观会议要点`/`Global Macro Conference`
- **Hartnett系列**：`Bofa Hartnett`/`哈特内特`
- 排除：ZeroHedge纯军事新闻、跨资产主题展望、中东地缘政治投资手册（偏地缘策略）

## Agent 工作流

1. `classify_folders.py` — 初次批量分流脚本，基于文件夹名称
2. `probe_markdown.py` — 探针脚本，检查文件夹内 .md 质量
3. 人工确认 → 提取规律 → 推演候选 → 待确认 → 复核归档
4. 分类原则：仅凭文件夹名"高度确信"才移动，不确定一律不动
5. 规则变更需持久化到 MEMORY.md 和代码后才执行

## 文件名截断记录 (2026-04-19)

**问题**: Docker构建失败，文件名超长（部分>350字符）

**处理**:
- 扫描研报目录下所有.md和.json文件
- 截断超过150字符的文件名
- 优先从文件名中提取日期保留

**结果**:
- 总文件数: 2840
- 最大文件名长度: 150字符
- 问题已解决

**回滚文件**:
- `filename_rollback_20260419_163444.md` - 批量回滚命令
- `filename_rollback_20260419_163444.json` - JSON映射
- `filename_truncate_summary.md` - 处理总结
