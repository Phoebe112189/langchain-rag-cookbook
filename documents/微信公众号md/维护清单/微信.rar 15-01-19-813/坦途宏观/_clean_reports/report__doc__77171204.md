# 删除报告：关税冲击下的美元流动性评估与展望.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/坦途宏观/关税冲击下的美元流动性评估与展望.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/坦途宏观/_clean_reports/report__doc__77171204.md

## 统计
- 原始行数: 169
- 正则后行数: 143
- 最终行数: 143
- 正则删除行数(估算): 37
- LLM二次删除行数: 0
- 最终删除行数(估算): 37
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDs0XLI1g9dZ6KPf5nyxHHvn0xJ39Td9C5XicRVgfbibab1SribdEiaNEhKyg/0?wx_fmt=jpeg)
- GMF Research GMF Research [坦途宏观](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- 这两天全球风险资产暴力下跌，不少朋友询问我们美元流动性的状况。这种担忧很合理，因为过去2个交易日风险资产的跌幅在历史上是罕见的——标普500和纳斯达克分别下跌10.5%和11.4%，创下7个和6个标准差事件。欧洲STOXX 50和 KBW区域银行业指数也都跌出了5倍标准差，VIX指数飙升9倍标准差，标普-高盛油价指数下跌超3倍标准差。而传统意义上的避险资产黄金也下跌了接近2倍标准差的幅度。          
- 这一波动跟过去几年市场的“恐慌时刻”相比毫不逊色。图1显示了这些资产过去2个交易日波幅的Z-score与2020年3月疫情冲击时期和2024年8月套息交易崩盘时期的对比，从各个指标看，当前市场波动已经超过了去年8月，基本打平2020年3月7和12日的疫情恐慌时期（当时美股连续熔断）。在这种背景下，担心流动性出问题是很合理的。          
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDskctk6FUflwHFD7kO2icV6CBPfGbkGuBGU0VjOdMHSbHiaxkFPD084Tibw/640?wx_fmt=png)数据来源：Haver,  GMF Research    
- 在本文中，我们系统评估一下目前整个美元体系的流动性状况。需要（再次）指出的有两点。一方面，不存在“唯一/最好的流动性指标”。对于不同资产投资者而言，需要关注的流动性指标是完全不同的。例如股票、加密资产、大宗商品的投资者更（应该）关注宏观流动性，包括美元指数、美债真实利率、VIX等等，而外汇、利率投资者更（应该）关注微观流动性指标，如repo、CP-OIS、XCCY等等。另一方面，一场流动性冲击完全可以只影响局部市场而不扩散，因此区分不同市场是很重要的。例如2019年9月回购市场流动性危机就没有外溢至其他金融资产；而2020年3月的全面流动性危机对回购市场的影响也并不剧烈。本文面向GMF的全体读者，因此会全面讨论各类型的流动性指标。  
- 我们第一个问题是：广义的美元流动性出现了大幅紧缩迹象吗？答案是局部出现了。         
- 对权益、大宗和加密资产投资而言，最重要也最容易高频观测的四个流动性指标是美元指数变动、美债真实利率（TIPS yield）变动、高收益债券利差（HY spread）以及VIX指数。其他指标如全球M2、央行准备金规模等，或者频率不高，或者资产含义不强（伪回归），或者缺乏经济学逻辑支撑。下面，在回顾相关学术文献的基础上，我们分别介绍一下这四个指标的逻辑和投资含义。          
- 美元汇率是全球金融危机后最重要的全球流动性指标之一，也是金融周期的驱动因素之一（Avdjiev et al, 2019; Krishnamurthy and Lustig, 2019; Jiang et al, 2023; Obstfeld and Zhou, 2023）。美元指数的大幅上升可能反映出美联储紧缩的货币政策（Miranda-Agrippino and Rey，2021）,也可能来自于金融机构因美元“融资难、融资贵”而抛售非美资产、囤积美元，即所谓的“涌入流动性”（McCauley and McGuire，2009；Baba and Packer, 2009）。         
- 真实利率对于金融稳定具有重要含义（Akinci, et al, 2023; ECB,2011）。真实利率可以看作是资本回报率的一个替代指标，反映了资金的真实成本和全球流动性状况。当真实利率上升时，风险资产的吸引力相对于无风险资产下降，这往往会导致投资者从风险资产撤资，转向高收益的无风险资产（Bernanke and Kuttner, 2005）。与名义利率不同，真实利率剔除了通胀预期的影响，因此能更准确地反映货币政策对流动性条件的实际影响。研究表明，真实利率上升通常与资产价格下跌、融资条件收紧和风险偏好下降相关联（Hanson and Stein, 2015; Gertler and Karadi, 2015）。          
- 高收益债券利差（HY spread）是市场风险偏好的关键指标。这一指标衡量的是高收益债券（垃圾债）相对于国债的额外收益率，反映了投资者对信用风险的要求补偿。当市场流动性充裕、风险偏好高时，高收益债券利差往往收窄；相反，在流动性紧缩或风险厌恶情绪上升时，利差会显著扩大（Gilchrist and Zakrajšek, 2012）。特别是在市场压力期间，高收益债券利差的变化往往能领先于股票市场的调整，提供早期预警信号（Giesecke et al., 2011）。此外，高收益债券市场的参与者主要是机构投资者，其行为往往反映了更广泛的资产配置决策和流动性状况（López-Salido et al., 2017）。              
- VIX指数即芝加哥期权交易所波动率指数，被广泛称为"恐慌指数"，是衡量市场预期波动性和风险厌恶情绪的重要工具。VIX基于S&P 500指数期权的隐含波动率计算，反映了投资者对未来30天市场波动性的预期（Bloom, 2009）。当VIX上升时，通常表明市场参与者预期更高的波动性，并为这种不确定性要求更高的风险溢价。大量研究表明，VIX与全球资本流动、跨境银行信贷和新兴市场融资条件高度相关（Rey, 2015; Bruno and Shin, 2015）。此外，VIX的突然飙升往往标志着"风险关"事件，即市场从风险追逐转向风险规避的拐点，可能触发全球性的去杠杆和流动性紧缩（Adrian and Shin, 2010; Brunnermeier et al., 2009）。          
- 需要指出，VIX和HY spread虽然通常被认为是风险指标，但也可以视作广义流动性指标，理由是“风险”和“资金”一样都是金融机构的资源和约束。在上述风险指标飙升时，风险平价型机构因风险约束而被迫削减仓位，交易商银行因内、外部监管原因需要减少做市行为，而衍生品头寸的对手方需要征收更高的可变保证金——表观上看这与狭义流动性冲击一致。          
- 我们回测了过去20年上述四个广义流动性指标极端上升后的标普500走势。回测显示，当观察到美元指数、10年期美债真实利率季度环比上升超2倍标准差，或者高收益债券利差、VIX水平超过2倍标准差后，等待20个交易日买入并持有标普500指数1年可以获得较好的超额回报。图2显示了这一策略的中位回报以及25%和75%分位回报分布（蓝、绿、红、紫分别为美元指数、美债真实利率、高收益债券和VIX四个信号对应的回测结果）。              
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsj3QSZ0spn9teC6EOqAwVFMLKuY0dmhVaLCvw8FibaI0MuQsWhCTibHfg/640?wx_fmt=png)
- 2、目前这四个广义美元流动性指标处于什么水平？ 
- 首先看美元汇率和真实利率。截至4月4号，在过去1个季度中，WSJ美元指数下跌约1.4倍标准差，10年期美债真实利率下降约1.8倍标准差（图3,图4）。尽管2个指标昨天均有所反弹但远没有回到正值区间，更不能和2020年3月疫情冲击，以及2022年美联储急速加息时期相提并论。相对疲软的美元和真实利率意味着，目前风险资产的普遍暴跌还未引发系统性的“flight to USD liquidity”。    
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsSkJta0ic9G41p7FKamnNhtO7iaGPIZD7m4wF42ZofIJTNlAibwKSac5TQ/640?wx_fmt=png)数据来源：Haver,  GMF Research   
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDszOfRhVjUoQjLHiauxuibqtYaXaGdicIV1Hbgu3vXCFcFX3rP1ZThGn2BQ/640?wx_fmt=png)数据来源：Haver,  GMF Research
- 然后看VIX和HY spread。截至4月4号，前者升至3.7倍标准差水平。截至4月3号，后者升至大约0附近，但上升速度很快（单日增幅接近6倍标准差）。4月4号的数据还没公布但大概率继续快速上升。这意味着，股票和高收益债市场成为最先出现明显广义流动性紧缩的局部市场。    
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsl7gBQ7maXSHzZe0TSQ06ePMTRMSg14MLB2qF5Uf7ZJpSaAxYoR7uxA/640?wx_fmt=png)数据来源：Haver,  GMF Research          
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDszRwjweFRqiaxSxH2ibW1U8bqYUaM5qroSS4trSicssRh7z1wAYgRScyKw/640?wx_fmt=png)数据来源：Haver,  GMF Research
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDszFXiacGb3jkiaosFUqfuK0Sc0ETBI5iaEBSYeDEEvAt2jtb9woaKp1cSQ/640?wx_fmt=png)
- 数据来源：Haver,  GMF Research  
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsf3PfmW6gskwbTsPpBibvA20pibgotWsats1zgN6pSrndsRqNjOLGG1ww/640?wx_fmt=png)
- 再进一步，我们观察离岸市场的有抵押拆借。非美金融机构往往会通过FX swap来进行融资，它本质上相当于拿非美货币为抵押品借入美元。理论上，由于抛补利率平价（CIP）的存在，因此以其他G7货币为抵押品借入美元的利率应当和直接借入美元的利率是相等的，但由于金融中介监管等因素，二者之间会存在微小差值，即CIP并不成立。例如，以日元为抵押借入美元所需要付出的利率，要略微高于直接借入美元的利率（通常在几十个bps左右）。这一差值叫做货币互换基差（FX swap basis）。互换基差越负，说明这个额外成本越高，也就意味着离岸市场的美元越稀缺（所以出借美元的一方才敢要高价）。通常在美元大幅升值时，互换基差会快速走负，这都是海外美元流动性不足的体现。为了方便起见，我们仅关注日元对美元的货币互换基差。截至4月4号，日元对美元的1年期的货币互换基差大幅回升至-22bps，单日上升17bps。而疫情期间和SVB破产期间，该指标分别骤降至-125bps和120bps附近。这意味着非常有趣的一个现象：目前日本市场上并不是缺美元，而是缺日元。这与日元对美元这两天的大幅升值相匹配，也和2024年8月5号carry trade崩盘时类似——当时日美的互换基差单日出现了超过40bps的大幅回升。这种资产走势的背后，可能反映出日本投资者抛售美股回购日元的行为，以及非美投资者为避险而涌入日本资产。    
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsx5Qia8T0PCk9YZiasy5maWTj8HWjQFkH2CQvMGXPlD2dbSpj6rIHFGzw/640?wx_fmt=png)
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsWDIrMD1dLbZjI7ictWkpuVQzwgGr0GRUYV6JHXH8hNqnDa7EOsz9L9g/640?wx_fmt=png)数据来源：Haver,  GMF Research
- 第三，除了黄金外没有看到其他安全资产出现“普跌”。系统性流动性冲击通常伴随着所有安全资产的普跌，比如2020年3月中旬，黄金和10年期美债价格同步下跌（图11），背后是”现金为王”（dash for cash）下一切安全资产遭受抛售。而过去2个交易日里尽管金价小跌但美债却持续大幅上涨，也不支持流动性问题的推断。    
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDs1icm6qR0qEz7Z3zTVuuPbMoWpD6U3JvTO2gx2MzT4y0BMibSsSoXNysQ/640?wx_fmt=png)数据来源：Haver,  GMF Research
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsXF7ZN37HTuic8qmbUwcOrG4aBUZlSqBTxwVECcNNAYburrY0XWFquHg/640?wx_fmt=png)数据来源：Haver,  GMF Research
- 我们倾向于认为这次调整的触发因素是对等关税豁免黄金后带来的投资者阶段性获利了结。由于对等关税中明确豁免了黄金进口，可能影响了部分“关税-黄金提前进口-黄金价格上涨”的交易逻辑。侧面证据之一是4月3日的COMEX近月合约和LBMA现货价差（可以理解为关税“溢价”）出现了非常明显缩窄（图13）。   
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsaR8FqH5ibBw8280ltRtDQRh1pESA8GK5iaouxicc2WnsbBneppib4ia5IdQ/640?wx_fmt=png)数据来源：Haver,  GMF Research
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/OONibwC1buCLibd5FsRdLu8L9cs2KQmxFK90zaibJopxJib9qTGULRWXDGialMAqL8ickiaqpNDkDvxiaPWvEm6fHEcz7w/640?wx_fmt=jpeg&from=appmsg)  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/OONibwC1buCLibd5FsRdLu8L9cs2KQmxFKxYUfh0snRe5qm3IQbYPPLwnHUQpbQMKukkpNtPux5H7E5j9icufBwkA/640?wx_fmt=jpeg&from=appmsg)  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/OONibwC1buCLibd5FsRdLu8L9cs2KQmxFK6KeVcNWDtntowNXqGuxxeYkw4iaiaacMbKub9E4f3F4A8icWfzg3YpQbQ/640?wx_fmt=jpeg&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDs0XLI1g9dZ6KPf5nyxHHvn0xJ39Td9C5XicRVgfbibab1SribdEiaNEhKyg/0?wx_fmt=jpeg)
- GMF Research GMF Research [坦途宏观](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- 这两天全球风险资产暴力下跌，不少朋友询问我们美元流动性的状况。这种担忧很合理，因为过去2个交易日风险资产的跌幅在历史上是罕见的——标普500和纳斯达克分别下跌10.5%和11.4%，创下7个和6个标准差事件。欧洲STOXX 50和 KBW区域银行业指数也都跌出了5倍标准差，VIX指数飙升9倍标准差，标普-高盛油价指数下跌超3倍标准差。而传统意义上的避险资产黄金也下跌了接近2倍标准差的幅度。          
- 这一波动跟过去几年市场的“恐慌时刻”相比毫不逊色。图1显示了这些资产过去2个交易日波幅的Z-score与2020年3月疫情冲击时期和2024年8月套息交易崩盘时期的对比，从各个指标看，当前市场波动已经超过了去年8月，基本打平2020年3月7和12日的疫情恐慌时期（当时美股连续熔断）。在这种背景下，担心流动性出问题是很合理的。          
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDskctk6FUflwHFD7kO2icV6CBPfGbkGuBGU0VjOdMHSbHiaxkFPD084Tibw/640?wx_fmt=png)数据来源：Haver,  GMF Research    
- 在本文中，我们系统评估一下目前整个美元体系的流动性状况。需要（再次）指出的有两点。一方面，不存在“唯一/最好的流动性指标”。对于不同资产投资者而言，需要关注的流动性指标是完全不同的。例如股票、加密资产、大宗商品的投资者更（应该）关注宏观流动性，包括美元指数、美债真实利率、VIX等等，而外汇、利率投资者更（应该）关注微观流动性指标，如repo、CP-OIS、XCCY等等。另一方面，一场流动性冲击完全可以只影响局部市场而不扩散，因此区分不同市场是很重要的。例如2019年9月回购市场流动性危机就没有外溢至其他金融资产；而2020年3月的全面流动性危机对回购市场的影响也并不剧烈。本文面向GMF的全体读者，因此会全面讨论各类型的流动性指标。  
- 我们第一个问题是：广义的美元流动性出现了大幅紧缩迹象吗？答案是局部出现了。         
- 对权益、大宗和加密资产投资而言，最重要也最容易高频观测的四个流动性指标是美元指数变动、美债真实利率（TIPS yield）变动、高收益债券利差（HY spread）以及VIX指数。其他指标如全球M2、央行准备金规模等，或者频率不高，或者资产含义不强（伪回归），或者缺乏经济学逻辑支撑。下面，在回顾相关学术文献的基础上，我们分别介绍一下这四个指标的逻辑和投资含义。          
- 美元汇率是全球金融危机后最重要的全球流动性指标之一，也是金融周期的驱动因素之一（Avdjiev et al, 2019; Krishnamurthy and Lustig, 2019; Jiang et al, 2023; Obstfeld and Zhou, 2023）。美元指数的大幅上升可能反映出美联储紧缩的货币政策（Miranda-Agrippino and Rey，2021）,也可能来自于金融机构因美元“融资难、融资贵”而抛售非美资产、囤积美元，即所谓的“涌入流动性”（McCauley and McGuire，2009；Baba and Packer, 2009）。         
- 真实利率对于金融稳定具有重要含义（Akinci, et al, 2023; ECB,2011）。真实利率可以看作是资本回报率的一个替代指标，反映了资金的真实成本和全球流动性状况。当真实利率上升时，风险资产的吸引力相对于无风险资产下降，这往往会导致投资者从风险资产撤资，转向高收益的无风险资产（Bernanke and Kuttner, 2005）。与名义利率不同，真实利率剔除了通胀预期的影响，因此能更准确地反映货币政策对流动性条件的实际影响。研究表明，真实利率上升通常与资产价格下跌、融资条件收紧和风险偏好下降相关联（Hanson and Stein, 2015; Gertler and Karadi, 2015）。          
- 高收益债券利差（HY spread）是市场风险偏好的关键指标。这一指标衡量的是高收益债券（垃圾债）相对于国债的额外收益率，反映了投资者对信用风险的要求补偿。当市场流动性充裕、风险偏好高时，高收益债券利差往往收窄；相反，在流动性紧缩或风险厌恶情绪上升时，利差会显著扩大（Gilchrist and Zakrajšek, 2012）。特别是在市场压力期间，高收益债券利差的变化往往能领先于股票市场的调整，提供早期预警信号（Giesecke et al., 2011）。此外，高收益债券市场的参与者主要是机构投资者，其行为往往反映了更广泛的资产配置决策和流动性状况（López-Salido et al., 2017）。              
- VIX指数即芝加哥期权交易所波动率指数，被广泛称为"恐慌指数"，是衡量市场预期波动性和风险厌恶情绪的重要工具。VIX基于S&P 500指数期权的隐含波动率计算，反映了投资者对未来30天市场波动性的预期（Bloom, 2009）。当VIX上升时，通常表明市场参与者预期更高的波动性，并为这种不确定性要求更高的风险溢价。大量研究表明，VIX与全球资本流动、跨境银行信贷和新兴市场融资条件高度相关（Rey, 2015; Bruno and Shin, 2015）。此外，VIX的突然飙升往往标志着"风险关"事件，即市场从风险追逐转向风险规避的拐点，可能触发全球性的去杠杆和流动性紧缩（Adrian and Shin, 2010; Brunnermeier et al., 2009）。          
- 需要指出，VIX和HY spread虽然通常被认为是风险指标，但也可以视作广义流动性指标，理由是“风险”和“资金”一样都是金融机构的资源和约束。在上述风险指标飙升时，风险平价型机构因风险约束而被迫削减仓位，交易商银行因内、外部监管原因需要减少做市行为，而衍生品头寸的对手方需要征收更高的可变保证金——表观上看这与狭义流动性冲击一致。          
- 我们回测了过去20年上述四个广义流动性指标极端上升后的标普500走势。回测显示，当观察到美元指数、10年期美债真实利率季度环比上升超2倍标准差，或者高收益债券利差、VIX水平超过2倍标准差后，等待20个交易日买入并持有标普500指数1年可以获得较好的超额回报。图2显示了这一策略的中位回报以及25%和75%分位回报分布（蓝、绿、红、紫分别为美元指数、美债真实利率、高收益债券和VIX四个信号对应的回测结果）。              
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsj3QSZ0spn9teC6EOqAwVFMLKuY0dmhVaLCvw8FibaI0MuQsWhCTibHfg/640?wx_fmt=png)
- 2、目前这四个广义美元流动性指标处于什么水平？ 
- 首先看美元汇率和真实利率。截至4月4号，在过去1个季度中，WSJ美元指数下跌约1.4倍标准差，10年期美债真实利率下降约1.8倍标准差（图3,图4）。尽管2个指标昨天均有所反弹但远没有回到正值区间，更不能和2020年3月疫情冲击，以及2022年美联储急速加息时期相提并论。相对疲软的美元和真实利率意味着，目前风险资产的普遍暴跌还未引发系统性的“flight to USD liquidity”。    
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsSkJta0ic9G41p7FKamnNhtO7iaGPIZD7m4wF42ZofIJTNlAibwKSac5TQ/640?wx_fmt=png)数据来源：Haver,  GMF Research   
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDszOfRhVjUoQjLHiauxuibqtYaXaGdicIV1Hbgu3vXCFcFX3rP1ZThGn2BQ/640?wx_fmt=png)数据来源：Haver,  GMF Research
- 然后看VIX和HY spread。截至4月4号，前者升至3.7倍标准差水平。截至4月3号，后者升至大约0附近，但上升速度很快（单日增幅接近6倍标准差）。4月4号的数据还没公布但大概率继续快速上升。这意味着，股票和高收益债市场成为最先出现明显广义流动性紧缩的局部市场。    
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsl7gBQ7maXSHzZe0TSQ06ePMTRMSg14MLB2qF5Uf7ZJpSaAxYoR7uxA/640?wx_fmt=png)数据来源：Haver,  GMF Research          
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDszRwjweFRqiaxSxH2ibW1U8bqYUaM5qroSS4trSicssRh7z1wAYgRScyKw/640?wx_fmt=png)数据来源：Haver,  GMF Research
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDszFXiacGb3jkiaosFUqfuK0Sc0ETBI5iaEBSYeDEEvAt2jtb9woaKp1cSQ/640?wx_fmt=png)
- 数据来源：Haver,  GMF Research  
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsf3PfmW6gskwbTsPpBibvA20pibgotWsats1zgN6pSrndsRqNjOLGG1ww/640?wx_fmt=png)
- 再进一步，我们观察离岸市场的有抵押拆借。非美金融机构往往会通过FX swap来进行融资，它本质上相当于拿非美货币为抵押品借入美元。理论上，由于抛补利率平价（CIP）的存在，因此以其他G7货币为抵押品借入美元的利率应当和直接借入美元的利率是相等的，但由于金融中介监管等因素，二者之间会存在微小差值，即CIP并不成立。例如，以日元为抵押借入美元所需要付出的利率，要略微高于直接借入美元的利率（通常在几十个bps左右）。这一差值叫做货币互换基差（FX swap basis）。互换基差越负，说明这个额外成本越高，也就意味着离岸市场的美元越稀缺（所以出借美元的一方才敢要高价）。通常在美元大幅升值时，互换基差会快速走负，这都是海外美元流动性不足的体现。为了方便起见，我们仅关注日元对美元的货币互换基差。截至4月4号，日元对美元的1年期的货币互换基差大幅回升至-22bps，单日上升17bps。而疫情期间和SVB破产期间，该指标分别骤降至-125bps和120bps附近。这意味着非常有趣的一个现象：目前日本市场上并不是缺美元，而是缺日元。这与日元对美元这两天的大幅升值相匹配，也和2024年8月5号carry trade崩盘时类似——当时日美的互换基差单日出现了超过40bps的大幅回升。这种资产走势的背后，可能反映出日本投资者抛售美股回购日元的行为，以及非美投资者为避险而涌入日本资产。    
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsx5Qia8T0PCk9YZiasy5maWTj8HWjQFkH2CQvMGXPlD2dbSpj6rIHFGzw/640?wx_fmt=png)
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsWDIrMD1dLbZjI7ictWkpuVQzwgGr0GRUYV6JHXH8hNqnDa7EOsz9L9g/640?wx_fmt=png)数据来源：Haver,  GMF Research
- 第三，除了黄金外没有看到其他安全资产出现“普跌”。系统性流动性冲击通常伴随着所有安全资产的普跌，比如2020年3月中旬，黄金和10年期美债价格同步下跌（图11），背后是”现金为王”（dash for cash）下一切安全资产遭受抛售。而过去2个交易日里尽管金价小跌但美债却持续大幅上涨，也不支持流动性问题的推断。    
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDs1icm6qR0qEz7Z3zTVuuPbMoWpD6U3JvTO2gx2MzT4y0BMibSsSoXNysQ/640?wx_fmt=png)数据来源：Haver,  GMF Research
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsXF7ZN37HTuic8qmbUwcOrG4aBUZlSqBTxwVECcNNAYburrY0XWFquHg/640?wx_fmt=png)数据来源：Haver,  GMF Research
- 我们倾向于认为这次调整的触发因素是对等关税豁免黄金后带来的投资者阶段性获利了结。由于对等关税中明确豁免了黄金进口，可能影响了部分“关税-黄金提前进口-黄金价格上涨”的交易逻辑。侧面证据之一是4月3日的COMEX近月合约和LBMA现货价差（可以理解为关税“溢价”）出现了非常明显缩窄（图13）。   
- ![](https://mmbiz.qpic.cn/mmbiz_png/OONibwC1buCLqqY7pmwBT2PKhBZkHzsDsaR8FqH5ibBw8280ltRtDQRh1pESA8GK5iaouxicc2WnsbBneppib4ia5IdQ/640?wx_fmt=png)数据来源：Haver,  GMF Research
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/OONibwC1buCLibd5FsRdLu8L9cs2KQmxFK90zaibJopxJib9qTGULRWXDGialMAqL8ickiaqpNDkDvxiaPWvEm6fHEcz7w/640?wx_fmt=jpeg&from=appmsg)  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/OONibwC1buCLibd5FsRdLu8L9cs2KQmxFKxYUfh0snRe5qm3IQbYPPLwnHUQpbQMKukkpNtPux5H7E5j9icufBwkA/640?wx_fmt=jpeg&from=appmsg)  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/OONibwC1buCLibd5FsRdLu8L9cs2KQmxFK6KeVcNWDtntowNXqGuxxeYkw4iaiaacMbKub9E4f3F4A8icWfzg3YpQbQ/640?wx_fmt=jpeg&from=appmsg)
