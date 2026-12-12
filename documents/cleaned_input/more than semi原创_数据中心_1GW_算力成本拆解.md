---
eid: 528c799e04a0
is_stale: false
matched_chains:
- core:英伟达
- core:B200
- core:GB200
- storage:HBM
- optical:共封装光学
- thermal:液冷
- M7:英伟达
- M7:META
- M7:Meta
priority: 8
research_type: T3
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:52'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1e8b8pLpXjggM1ycKNcVzpp7EoxJ6ibwhworFcO18CNur0uJsWhO2L65Z8T19ypzicYYUVoYbbBrMRfw/0?wx_fmt=jpeg)

数据中心 1GW 算力成本拆解
===============

原创 Nico Nico [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

这个问题其实之前老黄说过，差不多1GW的Capex是500-600亿美元，高盛的报告中也提到过老黄的这个说法：

![](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8b8pLpXjggM1ycKNcVzpp7eCl7toendRsAjfL88xKBSFaia2b5RmnwG3Shr1icalYO50pG6icCQYUzg/640?wx_fmt=png&from=appmsg)

但Bernstein的一个测算中，只给出了350亿美元的结果，跟老黄差了150亿美元，看下Bernstein具体咋拆分的。

一个典型的 GB200/NVL72 机架，单架成本约 340 万美元，再加上每架 250 万美元的物理基础设施费用，单架总成本能达到 590 万美元。如果换算成 1GW 算力规模，整体资本开支（Capex）大概是 350 亿美元。这个数字比英伟达在 2026 年二季度财报电话会议里提到的 500-600 亿美元低不少，英伟达可能是考虑了未来几轮 GPU 迭代后的成本，毕竟技术更新大概率会推高单架和单 GW 成本。

成本结构里最突出的就是 GPU，占总开支的 38.8%。更值得注意的是英伟达的毛利， 按其约 70% 的毛利率计算，英伟达的毛利额能占到 AI 数据中心总支出的 29%，这比例快赶上整个机电设备（31.9%）的占比了。就算换成 ASIC 芯片，情况也没差太多：假设 ASIC 和 GPU 的生产成本相同，但 ASIC 毛利率降到 50%，那么加速计算的成本会从约 230 万美元降到 120 万美元，总资本开支能省 19%，但 ASIC 依然会占数据中心总开支的 24%，还是最大单项成本。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8b8pLpXjggM1ycKNcVzpp7mJGVH1aFR33oFict348ZicLbpcFMnbQibSHjtMY0ibib66NTj1HrsGGWXkA/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8b8pLpXjggM1ycKNcVzpp7LJiaABQksCuoBceJoy8l0FrHSyf3bCZtwhHFKS2zM9Kia4ez1BuzgUnw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8b8pLpXjggM1ycKNcVzpp7ibVicibDjqCr9nbWrXoXbMticWpsehRkv4u7NTjdp1Dnic6b9kxnjZBibBnA/640?wx_fmt=png&from=appmsg)

除了 GPU，网络设备是第二大支出项，占 13%，不过这笔钱花得比较分散。交换机是其中占比最高的，约 3.1%，而且不管是网络设备厂商还是交换机芯片设计商，这部分的利润率都不低。另外像铜缆（2.1%）、背板连接器（1.7%）、DPU（3.2%）这些也都是网络支出里的重要部分，尤其是随着共封装光学技术的普及，未来这些设备的单架含量可能还会变化。

相比之下，存储的占比就小多了，只占总开支的 1.4%（这里的存储不包含HBM）。有行业人士提到，一个典型机架大概配 2PB 存储，如果用硬盘（HDD），按每 GB 0.01 美元算，单架存储成本才 2 万美元，占比仅 0.6%。这也能理解为什么数据中心运营商更看重功耗效率而非存储单价，毕竟存储成本在整体开支里分量太轻，为了降低功耗，就算多花点钱用 QLC NAND 闪存也划算，Meta 之前提过要用 QLC NAND 替代 HDD，大概也是这个逻辑。不,存储可能会间接受益于 AI 发展，比如企业要部署 AI，可能需要升级存储架构，这会带动企业存储的更新周期。

再看上游供应商的分润情况，GPU 和 ASIC 路线下，晶圆厂、HBM和 WFE供应商的收益差异很大。以 GB200 为例，晶圆厂通过 GPU、网络芯片等能拿到数据中心总开支的 2.5%-3%，如果加上 CPU 代工，还能多 1%，换算成 1GW 就是 11 亿美元，加 CPU 的话再增 3 亿美元。HBM 供应商占 3%-3.5%（11 亿美元 / GW），WFE 供应商占 3%-4%（12 亿美元 / GW）。要是换成 ASIC，情况就不一样了，ASIC 厂商毛利率低，同样的资本开支能买更多芯片，上游供应商的份额自然会更高，比如亚洲的联发科或Alchip这类 ASIC 厂商，要是毛利率低于 50%，晶圆厂、内存和 WFE 供应商的收益还会再涨。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8b8pLpXjggM1ycKNcVzpp7pcehOCnU8twhxK7WRwaSYXEU30icWowiaKiax3bcdZ7ibaQreSmLseokDg/640?wx_fmt=png&from=appmsg)

机电设备的支出虽然占比 31.9%，但没有特别集中的单项。其中备用柴油和燃气发电机、涡轮机占 6%，UPS占 4%，变压器占 5%。散热管理占 4%，目前还是风冷和液冷并存，但未来会更多转向液冷 ，毕竟随着算力密度提升，液冷在散热效率上的优势会更明显。还有个细节是电源组件， 2027 年 Rubin Ultra 机架采用 800V HVDC设计后，机架内电源组件的含量会是现在的 7-8 倍，这对电源设备厂商来说可能是个机会。

下面是Bernstein给的总的测算结果，总结一下就是1GW需要5929个Rack，一个Rack大概是3.4M，所以1GW需要的Rack就是3.4 \* 5929=20Billion，而如果按上面提到的单架总成本59M美元来算的话，那就是5.9 \* 5929 = 35Billion.

![](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8b8pLpXjggM1ycKNcVzpp7iaaFB7rQEgGZKh1ZT78qeM4pyBMmK81d39gXe5JWsNbbvhZKMwYhNWQ/640?wx_fmt=png&from=appmsg)

最后聊聊运营成本和折旧。IT 硬件（比如服务器、网络设备）的折旧年限比机电设备或土地建筑短得多，而且运营成本本身不高，所以实际经济成本会比表面的资本开支更偏向服务器和网络设备。以电费为例，就算按每千瓦时 0.15 美元的高价算，1GW 算力一年的电费也就 1.3 亿美元。人力成本更省，有案例提到 20GW 规模的数据中心，8-10 个人就能运营，每人年薪 3-8 万美元，摊到每 GW 上几乎可以忽略。

  

关注我们，后续会分享更多高质量内容。