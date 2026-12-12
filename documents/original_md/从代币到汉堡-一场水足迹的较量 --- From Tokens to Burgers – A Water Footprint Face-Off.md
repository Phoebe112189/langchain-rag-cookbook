# From Tokens to Burgers: A Water Footprint Face-Off

# 从代币到汉堡：一场水足迹的较量

A different perspective on the datacenter water debate, forget tokens/watt or tokens/dollar, it's about tokens/burger, how many In-N-Outs is equivalent to the world's largest datacenter

换个角度看数据中心的水资源争议，别再提代币/瓦特或代币/美元了，关键在于代币/汉堡——全球最大数据中心相当于多少家In-N-Out汉堡店的用水量？

NICOLAS BONTIGUI AND DYLAN PATEL

尼古拉斯·邦蒂吉与迪伦·帕特

JAN162026 2026年1月16日·PAID·付费内容

![](images/35ac8ba25ef39e14b809bc801331beec9623d89ea669f2fe1dacd711454c8c8a.jpg)

![](images/1365d298c21e34a7f955145e251fe85d971c2450ef45b81afe2eb8953072bbe0.jpg)

![](images/70fea989db7a88066cb8832cd0636e0760a34ccac5585091bef80017d4c6adeb.jpg)

![](images/9ad9e192abb697a686fb77a41e7f1887d503382340348dad982dee324f9ab232.jpg)

Tokens and burgers are not two ideas you often see paired in the same title. If you're wondering what they could possibly have in common, stick with us for this short piece, because today we're putting them face to face in a duel over a hot topic - datacenter water usage. If you want a different perspective on what a datacenter actually consumes, plus a couple of new cool metrics to use in your Friday evenings (did you hear about tokens per burger?), stay tuned. This one's a meaty post.

代币和汉堡，这两个概念很少会出现在同一个标题里。如果你好奇它们之间究竟有什么共同点，不妨花几分钟读完这篇短文——今天，我们将让它们在数据中心用水量这个热门话题上展开正面交锋。如果你想换个角度了解数据中心究竟消耗什么资源，顺便掌握几个周五夜晚聊天时能用上的新奇指标（听说过"每个汉堡对应的代币数"吗？），请继续往下看。这篇内容可是干货满满。

# What the Numbers Overlook

# 数字背后的盲点

Datacenter water usage is under increasing scrutiny, with projects even paused or canceled. See recent discussions in Arizona. We think the debate is overstated, as the

numbers are often misleading and key variables are frequently ignored. By this we mean the cooling architecture (one of the main drivers of water usage), power source, location and local water scarcity or water source, among others. In addition, datacenter water consumption is often taken at face value and rarely put in perspective versus other everyday industries.

数据中心的水资源消耗正受到日益严格的审视，甚至有项目因此暂停或取消。近期亚利桑那州的讨论便是例证。我们认为这场争论被夸大了，因为相关数据常常具有误导性，且关键变量屡遭忽视。具体而言，这包括冷却架构（水资源消耗的主要驱动因素之一）、电力来源、地理位置以及当地水资源稀缺性或水源状况等。此外，数据中心的水资源消耗往往被直接采信，而鲜少与其他日常行业进行客观对比。

Besides, there's no standard for water accounting, which makes comparisons messy. Do you include training runs and embedded supply-chain water, or only onsite evaporation and consumption? A lot of nuances that makes the "datacenters are choking the world" headline hard to assess.

此外，水资源核算缺乏统一标准，导致比较变得混乱。你是计入训练运行和供应链中的隐含用水，还是只计算现场蒸发和消耗？许多细微差别使得“数据中心正在扼杀世界”这样的标题难以评估。

To contribute a different angle to the debate, we decided to put face to face one of the world's biggest datacenters (want to know which place? Watch our latest Youtube video!) and one of the most loved elements in humanity, burgers. More specifically, we'll calculate and compare the overall water footprint of Elon Musk's Colossus 2 Memphis datacenter, the Macrohard one, and an average In-N-Out store. Does Macrohard's beat an In-N-Out store? Let the duel begin.

为了给这场辩论带来不同的视角，我们决定将全球最大的数据中心之一（想知道是哪个地方吗？观看我们最新的YouTube视频！）与人类最喜爱的元素之一——汉堡包——进行正面比较。更具体地说，我们将计算并比较埃隆·马斯克的巨像2号孟菲斯数据中心、Macrohard数据中心以及一家普通的In-N-Out汉堡店的总水足迹。Macrohard能胜过In-N-Out汉堡店吗？让这场对决开始吧。

# Round 1: Colossus 2 第一轮：巨无霸 2 号

Let's start with Colossus 2, xAI's datacenter that will power future generations of Grok. As we covered in our report on Colossus 2 and recent media posts, based on our satellite footage and the cooling equipment in the facility, the datacenter is in near term progress to get to a Critical IT Capacity of 400MW. Although it is expected to expand to more than 1GW, for now we'll calculate the water footprint in its current state.

让我们从Colossus2开始，这是xAI的数据中心，将为未来几代Grok提供动力。正如我们在关于Colossus2的报告和最近的媒体帖子中所提到的，根据我们的卫星图像和该设施的冷却设备，该数据中心近期正在朝着达到400兆瓦的关键IT容量迈进。尽管预计未来将扩展到超过1吉瓦，但目前我们将基于其当前状态计算水足迹。

What can we expect initially? A quick search gives the first hints: “Colossus 2 could consume as much as 1 million gallons of water per day”. That sounds like a lot, but when you try to see how that figure is derived, you rarely get much detail. That’s why we decided to do run some numbers and see what we get.

我们最初能期待什么？快速搜索给出了初步线索：“Colossus 2 每天可能消耗高达 100 万加仑的水”。这听起来很多，但当你试图了解这个数字是如何得出时，却很少能得到详细解释。这就是为什么我们决定进行一些计算，看看能得到什么结果。

Let's first define what we mean by water footprint, and what we will consider in our calculation. When studying a datacenter's overall water usage, we can consider both direct and indirect water footprint sources. More specifically, we will split water usage into direct (primarily cooling, initial loop fill and power generation) and indirect (water usage embedded in the supply chain, mainly chip manufacturing, although you could also consider construction water, etc.). For simplicity, we will focus on the three most materials components: cooling, power generation, and chip manufacturing.

首先，我们来定义水足迹的含义以及计算中需要考虑的因素。在研究数据中心的总体用水量时，我们可以考虑直接和间接的水足迹来源。更具体地说，我们将用水量分为直接用水（主要是冷却、初始循环填充和发电）和间接用水（供应链中隐含的用水，主要是芯片制造，当然也可以考虑建筑用水等）。为简化起见，我们将重点关注三个最重要的组成部分：冷却、发电和芯片制造。

You are all aware that chip power translates into heat that needs to be dissipated to guarantee good performance, and different cooling architectures can be used, as we've covered in previous articles. The most relevant point for our analysis here is the

distinction between dry, wet and adiabatic cooling systems. Dry cooling is largely closed loop (there's an irrelevant amount of tiny evaporation in the pipes) and uses little water beyond the initial fill. Wet cooling uses evaporation in open-loop systems and can consume significant water. A hybrid solution are adiabatic cooling systems, which use a controlled water mist to pre-cool intake air, improving heat rejection during hot conditions and using less water than  $100\%$  wet evaporative cooling.

众所周知，芯片功耗会转化为热量，必须通过散热来确保良好性能，正如我们在之前的文章中所述，可以采用不同的冷却架构。我们分析中最关键的一点在于区分干式、湿式和绝热冷却系统。干式冷却基本采用闭环设计（管道中仅有微量蒸发可忽略不计），除初始注水外几乎不消耗水资源。湿式冷却在开环系统中利用蒸发原理，可能消耗大量水资源。绝热冷却系统则是一种混合解决方案，通过受控水雾对进气进行预冷却，在高温环境下提升散热效率，同时比纯湿式蒸发冷却消耗更少的水。

![](images/3ea14359d7cfa1c6a2e35524a0cd8508d60f70fce6aba2a1c26e890e0ddef863.jpg)

# SemiAnalysis

# Datacenter Anatomy Part 2 – Cooling Systems

# 数据中心剖析第二部分——冷却系统

Cluster deployments are an order of magnitude larger in scale with Gigawatt-scale datacenters coming online at full capacity much faster than most believe. As such, there are considerable design changes that Datacenter developers planning future sites must consider. We previously covered the...

集群部署的规模呈数量级增长，千兆瓦级数据中心以远超大多数人预期的速度全面投入运营。因此，数据中心开发者在规划未来站点时必须考虑重大的设计变革。我们此前曾探讨过……

# Read more

# 阅读更多

a year ago  $\cdot$  10 likes  $\cdot$  Jeremie Eliahou Ontiveros, Dylan Patel, Daniel Nishball, and Reyk Knuhtsen

一年前·10个赞·Jeremie Eliahou Ontiveros、Dylan Patel、Daniel Nishball和Reyk Knuhtsen

What's interesting about Colossus 2 is that it uses both dry and adiabatic cooling units. In a recent social media post, we indicated how the 400MW Critical IT capacity will be supported by a hybrid cooling system with around 130 dry coolers and around 135 adiabatic cooling units. Let's see how this translates into gallons of water consumed.

Colossus 2 的独特之处在于它同时采用了干式和绝热冷却单元。在最近的一篇社交媒体帖子中，我们说明了 400 兆瓦的关键 IT 容量将如何通过混合冷却系统来支持，该系统包含约 130 台干式冷却器和约 135 台绝热冷却单元。现在，让我们看看这如何转化为消耗的加仑水量。

![](images/d64ee49f7afc8d7b23e70d80438eabb109de7e59c447bcd980c240db4a39a544.jpg)

来源：SemiAnalysis 数据中心行业模型

We will assume a Critical IT capacity of 400MW, a PUE of 1.15, and a utilization rate of  $70\%$ . This translates into 2.8 TWh of generated heat per year that must be rejected. Let's also consider a wet operation time with adiabatic assist of  $30\%$ , given the cooling layout and Memphis climate, an evaporation rate of 0.45 gal/kWh and a adiabatic share of  $70\%$ , reflecting the heat that is actually handled via evaporation during adiabatic-assist operation. This leads to 267 million gallons of water evaporated during the cooling process in a year. Besides, tower-like blowdown cycles may be reduced or replaced by flush or discharge behavior depending on whether the adiabatic equipment is once-through (no basin) or recirculating. In our example we assume an additional flush rate of  $25\%$  of evaporation, which translates into 66 million gallons withdrawn - not evaporated or consumed - annually.

我们假设关键IT容量为400兆瓦，PUE为1.15，利用率为  $70\%$  。这意味着每年必须散发的热量为2.8太瓦时。考虑到冷却布局和孟菲斯的气候，我们还将湿式运行时间（带绝热辅助）设为  $30\%$  ，蒸发率为0.45加仑/千瓦时，绝热份额为  $70\%$  ，这反映了在绝热辅助运行期间实际通过蒸发处理的热量。这导致冷却过程中每年蒸发2.67亿加仑的水。此外，塔式排污周期可能会根据绝热设备是直流式（无水池）还是循环式而减少或被冲洗或排放行为取代。在我们的示例中，我们假设额外的冲洗率为蒸发量的 $25\%$  ，这意味着每年额外抽取（而非蒸发或消耗）6600万加仑的水。

Note wet chillers are significantly more power efficient than dry which is why the US should strive to make sure all regulations allow and encourage wet chillers rather than dry.

请注意，湿式冷却器比干式冷却器的能效显著更高，这就是为什么美国应努力确保所有法规都允许并鼓励使用湿式冷却器而非干式冷却器。

Then we have water used during power generation. In the case of Colossus 2, the datacenter currently uses aeroderivative simple-cycle turbines from Solar Turbines with no steam or combined cycle, which means no water is consumed during the power generation process. The water profile could change if future CCGT turbines are

included, but for now let's keep the current layout.

接下来是发电过程中的用水。以Colossus2为例，该数据中心目前使用索拉透平公司的航空衍生型简单循环涡轮机，不涉及蒸汽或联合循环，这意味着发电过程中不消耗水资源。若未来引入燃气联合循环涡轮机，用水情况可能发生变化，但目前我们仍按现有配置计算。

An additional one-off direct water consumption source is the initial filling of the cooling loops, and although this is not very material, we will account for it in our numbers too. For the IT loop filling, we consider around 40 gallons per rack, a 2x ratio for the out/return of the pipes, and some buffer tanks. For the initial cooling tower fill, we consider the previous wet operation rates and a 10 minute fill inventory of the overall required flow.

一次性直接耗水的另一个来源是冷却回路的初始注水，尽管这部分水量并不显著，我们仍会将其纳入计算。对于IT回路的注水，我们按每个机架约40加仑计算，并考虑管道进出水2:1的比例以及部分缓冲水箱的容量。至于冷却塔的初始注水，我们参考之前的湿式运行速率，并按总需求流量的10分钟储备量进行估算。

Finally, we get to the water footprint embedded in the nucleus of every datacenter - the chips. During the chip manufacturing process, ultra-pure water (obtained after several water purification stages) is used for wafer cleaning and conditioning. To determine implied wafer count for Colossus, we will consider that  $90\%$  of the overall IT capacity is allocated to compute. Assuming all GB200 NVL72 equivalent racks with an energy consumption of  $130\mathrm{kW / rack}$ , we get 2,769 racks. For simplicity, we will focus on the GPUs, CPU, and HBM here - reaching  $\sim 200\mathrm{k}$  GPUs/100k CPUs/1.6 million HBM3e stacks. To turn these into die numbers we'll consider  $300\mathrm{mm}^2$  wafers, some die sizes and yield assumptions, and apply factor correction for edges, getting a total of more than  $32\mathrm{k}$  wafers used. At 1,800-2,200 gallons per wafer, that's around 64 million

最后，我们来到了每个数据中心核心的水足迹——芯片。在芯片制造过程中，超纯水（经过多级水净化后获得）被用于晶圆清洗和调节。为了确定Colossus的隐含晶圆数量，我们将假设  $90\%$  的总体IT容量分配给计算。假设所有机架均为GB200NVL72等效配置，每机架能耗130千瓦，我们得到2,769个机架。为简化起见，我们将重点关注GPU、CPU和HBM3e堆栈——达到约20万个GPU/10万个CPU/160万个HBM3e堆栈。为了将这些转换为晶圆数量，我们将考虑300平方毫米的晶圆、一些芯片尺寸和良率假设，并对边缘进行因子校正，得出总共使用了超过3.2万片晶圆。按每片晶圆1,800至2,200加仑计算，这大约是6,400万加仑，我们将按5年进行摊销。

Everything considered, we obtain an annual water footprint of 346 million gals/year (1,310 million liters/year) or 0.9 million gal/day, which is close to our initial expectations, and implies a WUE of  $0.51\mathrm{L} / \mathrm{kWh}$ . Now that we have our first fighter in the ring, let's leave the semiconductors for a moment and turn to the burgers.

综合考虑，我们得出每年水足迹为3.46亿加仑（13.1亿升），即每日0.9百万加仑，这与我们最初的预期相近，并意味着水利用效率为0.51升/千瓦时。既然我们的第一位选手已登上擂台，让我们暂且搁置半导体，转向汉堡的话题。

<table><tr><td colspan="5">Colossus 2 Annual Water Footprint @400MW Critical IT ; 30% Wet Operation</td></tr><tr><td></td><td>Units</td><td>L / year</td><td>Gal / year</td><td>Gal / day</td></tr><tr><td>Direct usage I Cooling towers - Withdrawal</td><td>M</td><td>1,009</td><td>267</td><td>0.7</td></tr><tr><td>Direct usage I Cooling towers - Blowdown</td><td>M</td><td>252</td><td>67</td><td>0.2</td></tr><tr><td>Direct water usage - IT loop and tower loop initial filling (10yr)</td><td>M</td><td>0.4</td><td>0.1</td><td>0.0</td></tr><tr><td>Implied WUE - full footprint (withdrawal)</td><td>L/kWh</td><td>0.51</td><td></td><td></td></tr><tr><td>Implied WUE - w/o blowdown</td><td>L/kWh</td><td>0.41</td><td></td><td></td></tr><tr><td>Direct water usage - Onsite energy production</td><td>M</td><td></td><td></td><td></td></tr><tr><td>Indirect water usage - Chip manufacturing (Amortized 5yr)</td><td>M</td><td>48</td><td>13</td><td>0.0</td></tr><tr><td>Annual water footprint (withdrawal)</td><td></td><td>1,310</td><td>346</td><td>0.9</td></tr><tr><td>Annual Water consumption (w/o blowdown)</td><td>M</td><td>1,058</td><td>279</td><td>0.8</td></tr></table>

Source: SemiAnalysis 来源：SemiAnalysis

# Round 2: In-N-Out 第二轮：In-N-Out

Public estimates put burgers at  $\sim 650 - 700$  gallons each (around 2,650 liters), but as we did with Colossus, we wanted to ran our own estimate.

公众普遍估计每个汉堡的耗水量约为 650-700 加仑（约 2650 升），但正如我们对待巨像项目那样，我们希望进行自己的估算。

First, let's distinguish between green water, blue water, and grey water consumption. Put simply, green water means rainfall that gets absorbed by the soil, blue water is surface or groundwater that can be drinkable or usable in industry, and grey water is used water that may contain impurities. For our water footprint calculations, and to keep a fair apples-to-apples comparison with Colossus, we will stick only with blue water footprint levels.

首先，我们来区分绿水、蓝水和灰水的消耗。简而言之，绿水是指被土壤吸收的降雨，蓝水是地表或地下水，可供饮用或工业使用，而灰水是可能含有杂质的已使用水。在我们的水足迹计算中，为了与Colossus进行公平的同类比较，我们将仅关注蓝水足迹水平。

Now we want to calculate the annual water footprint of an average In-N-Out store. For simplicity, let's assume a burgers-only scenario, ignoring the water footprint of other menu items and any water used in cooking. More specifically, we'll calculate the footprint of In-N-Out's most famous burger, the Double-Double, and then approximate how many of them a store sells in a year.

现在我们要计算一家普通 In-N-Out 门店的年水足迹。为简化计算，我们假设仅考虑汉堡类产品，忽略其他菜单项的水足迹以及烹饪过程中的用水量。具体而言，我们将先计算 In-N-Out 最著名的双层牛肉汉堡（Double-Double）的水足迹，再估算一家门店每年售出的数量。

Our methodology is simple, break down each ingredient of the Double-Double, calculate the water intensity (L/kg) for each one, and weight it by its mass to get the burger's total footprint. Again, we dug deep, and while we don't want to bore you with all the research papers we reviewed along the way (see the source of each one in the summary picture), let's focus on the contributor of  $95\%$  of the burger's footprint - the beef.

我们的方法很简单：分解双层芝士汉堡的每种成分，计算每种成分的用水强度（升/公斤），再根据其质量加权，从而得出整个汉堡的总水足迹。我们再次深入挖掘，虽然不想用一路上审阅的所有研究论文来烦扰您（详见汇总图中每项数据的来源），但让我们聚焦于贡献了汉堡  $95\%$  水足迹的成分——牛肉。

Around  $95\%$  of the water footprint of the beef patties comes from the water the cattle consumes, mostly indirectly through irrigation used to grow alfalfa, corn, and other crops for feeding and raising the animal. As a result, big differences in beef water footprint can appear across regions. Some benefit from wetter climates where less irrigation is needed, while drier regions have much higher intensity. This is well illustrated in the paper we used as a data point, by Rotz et al (2019), where you can identify the blue water intensity (in  $\mathrm{L/kg}$ ) is substantially higher in the Southwest than in other regions of the US. Given In-N-Out's West Coast presence and their claim that all beef is fresh and never frozen, we believe it's reasonable to use these figures in our calculations. For the remaining ingredients we also used West Coast specific blue-water intensity estimates, such as for California fresh tomatoes and iceberg lettuce.

牛肉饼约  $95\%$  的水足迹来自牛只的消耗用水，其中大部分是通过灌溉种植苜蓿、玉米及其他饲料作物间接产生的。因此，不同地区的牛肉水足迹存在显著差异：气候湿润地区因灌溉需求较低而具有优势，干旱地区的水资源消耗强度则远高于前者。我们引用的 Rotz 等人（2019 年）研究数据清晰展示了这一现象——美国西南地区的蓝水强度（升/公斤）明显高于其他区域。考虑到 In-N-Out 汉堡店集中于西海岸运营，且宣称所用牛肉均为新鲜非冷冻产品，我们认为在计算中采用这些数据是合理的。其余配料也采用了西海岸特定作物的蓝水强度估算值，例如加州产新鲜番茄和卷心莴苣。

Putting it all together and considering the weight of each ingredient in a Double-Double burger, we get to a water footprint of 245 gals/burger, or 927 liters. That's lower than our initial expectations, but while we don't have full support for the calculations behind the public claims, we suspect those figures include green water footprint (a big part of cattle's total water intensity) and skip nuances like intensity per carcass weight vs boneless beef.

综合考量双层芝士汉堡中每种成分的重量后，我们得出其水足迹为245加仑/个，即927升。这个数字低于我们最初的预期，尽管我们无法完全验证公开声明背后的计算依据，但我们怀疑那些数据包含了绿水足迹（占牛只总水足迹的很大部分），并忽略了诸如每单位胴体重量与去骨牛肉的水足迹强度等细节差异。

Let's get to the burger sales. Public sources indicate average store revenues in the order of $5.8M per year. Assuming burgers are 60% of revenue and an average sandwich price of $5.80, we get to around 600k "Double-Double equivalent" burgers sold per year. Multiply that by the water footprint per burger, and we get a total

现在来看汉堡销售数据。公开资料显示，单店年均营收约为580万美元。假设汉堡类产品占总营收的  $60\%$  ，且单个汉堡均价5.80美元，可推算出每家门店每年约售出60万个"双层芝士堡等效汉堡"。将此数量乘以单只汉堡的水足迹，即可得出单店年用水总量——1.47亿加仑！

<table><tr><td colspan="6">In-N-Out Annual Water Footprint; Avg Store: Burgers Only</td></tr><tr><td></td><td>Weight (gr)</td><td>Blue-water Int (L/kg)</td><td>L / Burger</td><td>Gal / Burger</td><td>Source</td></tr><tr><td>Beef (2x)</td><td>113</td><td>7,754</td><td>876</td><td>231</td><td>Rotz et al. 2019</td></tr><tr><td>Bun</td><td>65</td><td>92</td><td>6</td><td>2</td><td>Mekonnen et al. 2010</td></tr><tr><td>American Cheese</td><td>38</td><td>1,071</td><td>41</td><td>11</td><td>Rotz et al. 2021</td></tr><tr><td>Lettuce</td><td>15</td><td>25</td><td>0</td><td>0</td><td>UC Vegetable Research</td></tr><tr><td>Tomato</td><td>30</td><td>70</td><td>2</td><td>1</td><td>UCN, USDA</td></tr><tr><td>Onion</td><td>15</td><td>88</td><td>1</td><td>0</td><td>Mekonnen et al. 2021</td></tr><tr><td>Spread</td><td>11</td><td></td><td></td><td></td><td></td></tr><tr><td>Double-Double</td><td>287</td><td>9,100</td><td>927</td><td>245</td><td></td></tr><tr><td>Double-Double (eq.) sales / store</td><td></td><td></td><td>600,000</td><td>600,000</td><td>NRN; InNout</td></tr><tr><td>Total water footprint / store / year (M)</td><td></td><td></td><td>556</td><td>147</td><td></td></tr></table>

Source: SemiAnalysis

来源：SemiAnalysis

# The Verdict 最终裁决

The duel is on. Colossus 2's blue water footprint is around 346 million gallons per year, while an average In-N-Out store (yes, burgers only) comes in at around 147 million gallons. That's roughly a  $\sim 2.5:1$  ratio. We'll let the reader decide what to make of the important information that one the largest datacenters in the world only consumes as much water as 2.5 In-N-Out's.

对决正式开始。Colossus 2 数据中心的蓝水足迹约为每年 3.46 亿加仑，而一家普通的 In-N-Out 门店（没错，仅计算汉堡业务）的用水量约为每年 1.47 亿加仑。两者比例大致为 2.5:1。我们留给读者自行解读这个重要信息：全球最大的数据中心之一，其耗水量仅相当于 2.5 家 In-N-Out 门店。

Given there's well over 400 In-N-Out's and hundreds of thousands of other burger joints the only rational argument is that people clammering for slowing down datacenters because of water consumption are looking at the wrong problem.

考虑到全美已有超过400家In-N-Out汉堡店和数十万家其他汉堡连锁店，唯一合理的结论是：那些因耗水量问题而呼吁放缓数据中心建设的人，显然找错了矛头所向。

We're sure that at this point many of you are thinking, "Well, yes, but burgers are food, which is a basic need!" To that, we'd respond that we shouldn't dodge the harder question of assigning an economic value to each token a datacenter can produce. At a time when models are becoming increasingly capable and increasingly intelligent, the value of a token, as a basic unit of intelligence, can be very high.

我们确信此刻许多人都在想：“没错，但汉堡是食物，是基本需求！”对此，我们的回应是：我们不应回避这个更棘手的问题——为数据中心能产生的每个代币赋予经济价值。在模型能力日益增强、智能水平不断提升的时代，作为智能基本单位的代币，其价值可能非常高。

Before we wrap up, let's run a few more numbers. Using the same assumptions on Colossus as before, plus a few additional technical assumptions on prefetch/decode throughput and input/think/out token sequences, we estimate up to 3.9 quadrillion output tokens could be generated per year. This translates into 8.9 million tokens per gallon of footprint. At 245 gallons per burger, that's 2.7 billion output tokens per burger (!). Even more, if we assume a daily request number of 30 queries per day and an average output length of 375 tokens, we get to the conclusion that a single burger's water footprint equals using Grok for 668 years, 30 times a day, every single day.

在结束之前，让我们再计算几个数字。沿用之前对Colossus的假设，再加上关于预填充/解码吞吐量以及输入/思考/输出令牌序列的一些额外技术假设，我们估计每年最多可以生成3.9千万亿个输出令牌。这相当于每加仑水足迹可产生890万个令牌。按每个汉堡245加仑水计算，每个汉堡相当于27亿个输出令牌（！）。更进一步，如果我们假设每天有30次查询请求，平均输出长度为375个令牌，那么可以得出结论：一个汉堡的水足迹相当于使用Grok668年，每天30次，天天如此。

<table><tr><td colspan="3">Summary</td></tr><tr><td colspan="3">Unit</td></tr><tr><td>In-N-Out</td><td>M gals / year</td><td>147</td></tr><tr><td>Colossus2 - Total footprint (withdrawal)</td><td>M gals / year</td><td>346</td></tr><tr><td>Colossus : In-N-Out Ratio</td><td>x</td><td>2.4x</td></tr><tr><td>Total output tokens - 200k B200 in a year @70% ut</td><td>Tokens / year</td><td>3.87712E+15</td></tr><tr><td>Output tokens / gallon</td><td>Tokens / gal</td><td>11,202,930</td></tr><tr><td>Galons/burger</td><td>Gal / burger</td><td>245</td></tr><tr><td>Total output tokens / burger</td><td>Token / burger</td><td>2,742,445,483</td></tr><tr><td>Total requests / burger (375 avg. Output token)</td><td>Request / burger</td><td>7,313,188</td></tr><tr><td>Years @30 request per day</td><td>Years</td><td>668</td></tr></table>

Oh, one last thing - Elon's ace up his sleeve - the water treatment plant. xAI is already building a water recycling plant to provide water for the tower cooling process by recycling municipal wastewater from T.E. Maxson that otherwise would be discharged into the Mississippi River. The plant is expected to more than exceed the cooling water needs, so Colossus 2 could even be considered a net zero water datacenter.

哦，还有最后一件事——埃隆的杀手锏——水处理厂。xAI 已经在建设一个水回收厂，通过回收 T.E. Maxson 原本要排入密西西比河的城市废水，为塔式冷却过程提供水源。该厂预计将远超冷却水的需求，因此 Colossus 2 甚至可以被视为一个净零水耗的数据中心。

This was nothing more than our lighthearted, researched take on an important issue. Water usage matter, but we think the debate is often overstated and needs to be put into context. Next time you hear about datacenter water consumption, think about that last hamburger.

这不过是我们对一个重要议题的轻松研究视角。水资源消耗确实重要，但我们认为相关讨论常被夸大，需要结合具体情境来看待。下次听到数据中心耗水时，不妨想想你最近吃的那只汉堡。

This post is in no way anti-beef propaganda, and has no relation to SemiAnalysis being founded and owned by an Indian man who was raised Hindu.

本文绝非反牛肉宣传，亦与 SemiAnalysis 由一位印度教背景的印度人创立并持有的事实无关。