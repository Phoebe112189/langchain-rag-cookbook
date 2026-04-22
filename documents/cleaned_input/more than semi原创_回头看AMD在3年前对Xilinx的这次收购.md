---
eid: '180253199327'
is_stale: false
matched_chains:
- core:英伟达
- storage:DDR5
priority: 8
research_type: T2
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:52'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1e9huO3iaOhMKDGJ1llZo8OXu1bYmCDXKReglVkQAyIm95meRJvvT95KKhl6HDxGECHiaicAxNyKic2WSA/0?wx_fmt=jpeg)

回头看AMD在3年前对Xilinx的这次收购
======================

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

在2022年的2月14日，AMD以490亿美元的高价收购了Xilinx，现在已经过去3年半了，这篇文章我们就聊一聊收购后的情况。
================================================================

AMD看上XIlinx什么了？
---------------

Xilinx作为全球第一大FPGA厂商，在5G通信、汽车、工业、航天和国防等市场都有很高的影响力，但AMD收购Xilinx，肯定不是为了这些市场。按苏妈的规划，肯定是为了AI、数据中心、边缘计算等未来更有发展前景的领域。

在技术层面，Xilinx的FPGA、可编程SoC和AI引擎技术与AMD的CPU和GPU形成了良好的互补，为数据密集型应用和嵌入式AI提供更高效的解决方案。

而且Xilinx优秀的工程师们和积累已久的众多IP，也都是珍贵的资产，但哪些IP真正能起到1+1> 2的效果，不得而知。

关于FPGA做数据中心
-----------

虽然这篇文章写的是AMD和Xilinx，但我们还是得聊点历史。当年Intel之所以收购Altera，就是被微软忽悠了。微软一直在吹FPGA在数据中心的泡沫，也一直在促使Intel和Altera的这笔收购。在Intel收购后，微软也确实买了很多Intel的高端FPGA用在数据中心，也让在高端FPGA领域，Intel一度领先于XIlinx。但最终的结果我们也看到了，Intel在数据中心上投入了太多的精力，导致FPGA的传统应用场景中，Intel FPGA的市场占有率越来越低。而数据中心领域，微软也发现FPGA并没有达到他们的预期，随着AI大模型训练市场的迅猛发展，英伟达GPU才是市场最终的选择。

被收购之后
-----

AMD在收购后成立了Adaptive and Embedded Computing Group（AECG），由前Xilinx CEO Victor Peng领导，专注于FPGA和SoC的路线图。但跟当初Intel收购Altera后的部门叫PSG不同，Intel的PSG基本就可以认为是Altera了，这次的Altera独立，也就是PSG部门的独立。但根据AMD财报中的内容，除了嵌入式部门，数据中心中也有FPGA的业务。这个我们后面再讲。

首先看下被收购后，Xilinx的产品都有哪些更新，软件的更新都是基于硬件，下面就不列出来了。

Versal Premium系列 Gen 2
----------------------

*   支持PCIe Gen 6和CXL 3.1，数据传输速率达64 Gb/s。
    
*   集成400 Gbps加密引擎和PCIe IDE，确保数据安全。
    
*   支持DDR5 RDIMM和LPDDR5X内存。
    
*   提供1850万逻辑单元，2倍逻辑密度和I/O带宽。
    

Versal RF系列
-----------

*   集成18 GHz RF-ADC/DAC，采样率32 GSPS。
    
*   3倍于竞争对手的单位面积计算能力，优化SWaP。
    
*   包含硬IP、可编程逻辑、DSP和AI引擎。
    

Spartan UltraScale+ FPGA
------------------------

*   16 nm FinFET工艺，功耗降低30%-60%。
    
*   最高I/O与逻辑单元比率，支持PCIe Gen4等协议。
    

Zynq UltraScale+ RFSoC
----------------------

*   优化RF数据转换器和SD-FEC核，降低50%功耗和面积
    
*   集成高速ADC/DAC和ARM Mali-400 GPU
    

从产品更新来看，中规中矩，如果没有被AMD收购，应该也是会按照这个路线去发展。这也非常说得过去，AMD收购Xilinx，肯定是为了两者结合的产品或者Xilinx的优势产品去补充AMD，而不是投入更大力度在FPGA上。在收购前，对FPGA市场的增长预期，就是缓慢的稳定增长，AMD也不会指望FPGA的产品和市场有超出预期的效果。

在AMD的财报中，并没有查到哪个系列的FPGA营收是最好的，笔者也只能根据身边的情况来说一下。目前来看，营收最多的应该还是Ultrascale(+)系列，被寄予厚望的Versal系列，目前还并没有见国内有大批量的使用。

这里补充一点，Intel当年收购Altera之后，Intel曾有过一些Xeon+FPGA的芯片SKU，但他们都很快就被淘汰了，所以x86 CPU + FPGA的王炸产品也一直没有问世，也说明了这个技术可行度不大，两者都是高功耗，拼在一起的功耗、散热、软件适配等都是问题。

FPGA的营收情况
---------

被收购前，Xilinx在2021财年的总营收为31.5亿美元，与2020财年的31.6亿美元相比基本持平。尽管当时面临全球供应链挑战和贸易限制，Xilinx在多个关键市场实现了增长，尤其是在数据中心（DCG）、无线通信（WWG）和汽车（ABC）领域。

我们前面讲到AMD的数据中心和嵌入式的业务中都有FPGA：

![image-20250622193945648](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9huO3iaOhMKDGJ1llZo8OXumcRZf59PEzmLicTwTf5ZDK9MX8ibP2sibFhUwH9OhM8GJsJq5ic0iakEjGg/640?wx_fmt=png&from=appmsg)

  

这两个部门的FPGA业务有什么区别呢？还是看财报中的解释：

![image-20250622194411696](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9huO3iaOhMKDGJ1llZo8OXuvRtct3Ku0amKev8icrfgibVpNfR1V5lueNOEcEsTrZsL039Lqq3GFbkA/640?wx_fmt=png&from=appmsg)

  

![image-20250622194355544](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9huO3iaOhMKDGJ1llZo8OXupZia6PmlZTpyL9xTlTEGCcvyyd8tibib2eRoHFlQ3MsibUtRUlfSghjvpg/640?wx_fmt=png&from=appmsg)

  

所以很难单独列出来FPGA的营收情况。我们先看被收购后的嵌入式业务营收情况如下，也就是传统的FPGA应用场景。

#### 2022年营收

2022年的Embedded业务段营收未直接在财报中列出，但通过2023年的财务报告可以推算。由于2023年的Embedded业务段营收为53亿美元，同比增长17%，这表明2022年的营收为53亿美元/1.17 ≈ 45.3亿美元。因此，2022年的Xilinx营收约为45.3亿美元。但需要注意的是，收购于2022年2月完成，因此2022年的数据仅包括从2月到12月的部分年份。

#### 2023年营收

根据AMD 2023年第四季度及全年财务报告，2023年的Embedded业务段营收为53亿美元，同比增长17%。财报明确指出，这一增长主要归因于全年包含了Xilinx的营收，显示了收购整合的初步成效。

#### 2024年营收

根据AMD 2024年第四季度及全年财务报告，2024年的Embedded业务段营收为36亿美元，同比2023年下降33%。报告提到，这一下降可能由于市场需求混合、客户库存水平正常化等因素。

当然跟美国的禁令也有很大关系，目前高端FPGA是无法卖到国内的。虽然我们实际是可以买到的，但也意味着成本的增加，以及需求量的减少。

而且随着我国中低端FPGA的发展，已经越来越多公司都开始使用国产FPGA了。

![image-20250622190047622](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9huO3iaOhMKDGJ1llZo8OXuM5OCdj4kkb3gI3neNpXthYfG7zGCRwyeHzvMhTghT423nY1vRqiaTQA/640?wx_fmt=png&from=appmsg)

  

云计算业务
-----

我们上面也提到过，收购Xilinx肯定是为了在AI、云计算等业务。根据2024年财务报告，AMD的数据中心业务在2024年实现了显著增长，收入达到126亿美元，同比增长94%，这一增长主要得益于AMD Instinct GPU和EPYC CPU的销量。由于并未查到FPGA技术在云计算业务中的使用情况，所以也无法评估其贡献。

  

总结一下，AMD在收购Xilinx的三年后，我们还并没有看到让科技界眼前一亮的产品，FPGA的发展目前来看是中规中矩；AMD的数据中心业务在去年发展很快，但并不清楚FPGA在里面的作用有多大。而传统的FPGA应用市场，AMD的营收在去年下降了33%。