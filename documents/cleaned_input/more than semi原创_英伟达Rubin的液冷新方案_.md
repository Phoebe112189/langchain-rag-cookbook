---
eid: c9f098019322
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- thermal:液冷
priority: 8
publish_date: '2025-09-16'
research_type: T1
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:52'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1e9wvupTZE2kEcQFrynvprWM0k1rd9bAAG6fMlp6zgM4erIiaEfxianstia4o0UDiaMP6lyHccSxA5ro6g/0?wx_fmt=jpeg)

英伟达Rubin的液冷新方案？
===============

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

从昨天开始，大家都在讨论英伟达Rubin的这个新的液冷方案，热度非常高。盘中JS科技因为3d打印微通道液冷板送样的消息一度还涨停了..

![image-20250916222753421](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9wvupTZE2kEcQFrynvprWMPf3HjS5qwAHlrzKfj1EBzEtb1EVo1fQzQHaHs85ibr7bftmnPyw1GQw/640?wx_fmt=png&from=appmsg)

  

但其实这件事几天就有媒体在报道了，我们星球中三天前就发过这个信息，只是当时市场对这个讨论度并不高。

![image-20250916224224666](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9wvupTZE2kEcQFrynvprWMeGJORPK4t2Y00iauRnOjxWp4icNjdcWCOScHYA46v2KmjiczvhxvSYeFQ/640?wx_fmt=png&from=appmsg)

  

今天突然就有几个球友都在问我关于这个微通道盖板的情况，下面我们先看下JP Morgan和Morgan Stanley是如何分析这个液冷方案，再结合今天实际跟液冷厂的朋友聊的情况来分析一下。

1、投行的观点
-------

大摩和摩根大通的这两份报告还是写了不少分析的，也给了几个比较明确的数据。

### 首先，什么是微通道盖板？

![image-20250916224831268](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9wvupTZE2kEcQFrynvprWMWEnwmWWmJJ72Y5Z5T4HKOBuxeKo5d8Gg2e2mGg6xOvplTm698J1Cog/640?wx_fmt=png&from=appmsg)

image-20250916224831268

按照JP Morgan给出的解释，microchannel lid是封装级直接集成了热扩散器（heat spreader）和冷板（cold plate）的功能，能高效实现热量传导与散发 。它通过在刻有微通道的铜基板上加上盖板，并利用歧管分配冷却液，将芯片产生的热量带走，属于**封装级**的两相直触式芯片冷却方案。

微通道盖板主要由带有微通道的铜基板、顶部盖板以及用于冷却液分配的歧管组成。铜基板上的微通道为冷却液提供流动路径，盖板起到保护和密封作用，歧管则确保冷却液能均匀地在微通道中流动，实现高效散热 。微通道的尺寸效应明显，其通道宽度一般在 100μm 至 1mm 之间，这种极小的尺寸能增加流体与壁面的接触面积，提升传热效率。

相比传统冷板，微通道盖散热效率更高、结构更紧凑。随着芯片功率不断提升，Rubin的TDP 从原预期1800W 提升至 2300W，传统冷板难以满足散热需求，微通道盖能更好地应对高功率芯片的散热挑战 。在制造方面，虽然技术难度较大，涉及高精度的微加工技术，如在薄盖板上蚀刻 / 加工微通道，还需进行严格的封装和密封以防止渗漏。

![image-20250916230108006](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9wvupTZE2kEcQFrynvprWMdVdOK2MWzRJPXOtjOLgyMlHqWEyicegjbO1zykspbeMTxEX9F6nk54w/640?wx_fmt=png&from=appmsg)

  

JP Morgan认为2026 年下半年 Rubin GPU 的双die版本或采用微通道盖替代冷板，单die版本（TDP大概在1200W）及 Vera CPU、交换机 IC 仍将使用冷板。

### 价值量的增加

微通道盖的采用或使 VR 系列计算托盘内 QD（快速断开连接器）用量增至至少 12 个（托盘外 2 个），高于 GB300 计算托盘的 8 个（托盘内 6 个 + 托盘外 2 个）

产品系列

QD 用量（托盘内）

QD 用量（托盘外）

QD 总用量

VR 系列计算托盘（微通道盖方案）

至少 12 个

2 个

至少 14 个

GB300 计算托盘（现有方案）

6 个

2 个

8 个

### 微通道盖对现在液冷供应商的影响如何？

短期影响有限， 一是采用冷板的 Blackwell 系列仍将占据 Nvidia GPU 出货量的相当份额；二是 10-20% 的 Rubin GPU（单芯片版本）仍会使用冷板，冷板需求未大幅萎缩。

但长期看因微通道盖或随 2027 年下半年更多 Kyber 机架应用成为主流冷却方案，冷板市场需求可能逐步被挤压。

### 目前的情况如何？

根据大摩的说法，目前是ODM正在测试的阶段，最终采用与否将在一两个月内确定。此外，AVC 公司也在研发微通道盖，但产能扩充可能需要一定时间。

![image-20250916231301899](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9wvupTZE2kEcQFrynvprWMqDwgPsCChDjpicyibibic1DRFFwA1qNxZHkrxWO33Fx8S8Q7lGLClAoceA/640?wx_fmt=png&from=appmsg)

  

2、产业界的说法
--------

今天跟液冷厂的朋友咨询了一下关于这个微通道盖板的信息，也第一时间在星球中发过，再结合业内的一些信息，再总结一下。跟两家投行给的信息还有些不同。

1.  关于微通道盖这一方案，摩根大通是在9月初就提到了，但其实 8 月下旬就已经在讨论了，当时市场已开始流传英伟达 Rubin GPU 可能采用该方案的消息。
    
    ![image-20250916232111130](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9wvupTZE2kEcQFrynvprWMqUGsBm962dXL0YZGbW2aBPWE46UP6GvbIuICWIdmfgTfTIHpsOb3xg/640?wx_fmt=png&from=appmsg)
    
      
    
    Jentech作为英伟达盖板产品的核心供应商，Jentech的市场表现往往与英伟达相关技术迭代及订单变动存在一定关联，股价的波动也能侧面反映市场对微通道盖方案落地预期的变化。
    
    ![image-20250916233724559](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9wvupTZE2kEcQFrynvprWMj3PrrEgNwOypFVA9nyMaIKaYQdqicVicdznYyFDFug2Z7UY1htI1Heeg/640?wx_fmt=png&from=appmsg)
    
      
    
2.  从不同散热方案的技术成熟度来看，当前呈现 “单相冷板显著领先，双相冷板与浸没式散热基本持平，微通道盖（MCL）相对滞后” 的排序，即单相冷板 >> 双相冷板 = 浸没 > MCL；而从客户接受度维度排序，结果略有不同：单相冷板凭借成熟的技术体系和稳定的应用表现，仍占据最高接受度，随后依次为双相冷板、微通道盖（MCL），浸没式散热因应用场景限制及成本等因素，客户接受度相对最低，具体为单相冷板 >> 双相冷板 > MCL>> 浸没。
    
3.  在近期外资举办的行业论坛中，冷板供应商 AVC 明确表态：其参与的微通道盖相关方案，大概率需等到 Rubin Ultra 型号推出时才有可能被采用，当前 Rubin GPU 整个产业链的进度已无法支撑该方案在现有 Rubin 型号上落地；另一家冷板供应商双鸿也表达了类似观点，认为短期内微通道盖难以适配当前 Rubin 系列的量产节奏，需等待后续产品迭代窗口。
    
4.  目前，盖板领域的核心企业Jentech、冷板领域的头部厂商 AVC 与 Auras 等，均已针对微通道盖（MCL）展开前沿技术研究，但现阶段尚无法判断哪家企业能最终在该领域占据主导地位 。关键仍取决于谁能率先突破技术瓶颈，推出性能稳定、可靠性达标的量产级产品。从竞争优势来看，冷板供应商的核心竞争力在于两方面：一是此前在冷板层级积累的微通道加工技术经验，二是经过市场验证的大规模量产能力与供应链稳定性；而盖板供应商的核心优势则在于 “先发卡位”—— 凭借在盖板产品领域与英伟达的长期合作基础，在微通道盖这一 “盖板 + 散热” 融合产品的研发与客户沟通中，具备天然的合作黏性与需求响应优势。同时需强调的是，当前处于预研阶段的微通道盖方案，并非要完全替代冷板，而是与冷板形成共存关系，二者将根据不同产品的 TDP 需求、应用场景进行差异化搭配。
    
5.  除微通道盖外，3D 打印方案也是当前散热领域的前沿研究方向之一。从技术能力来看，3D 打印能够实现更精细尺寸的散热结构加工，其较高的加工精度与灵活的定制化能力，恰好能满足微通道设计中 “更小流道、更高散热效率” 的新需求。
    

最后提一下，目前业内的消息是有几家公司已经送样，但送样不等于采购，即便是送样通过了，也不等于马上就采购。欢迎大家来星球讨论。

  

星球中最近刚放了国外CSP大厂的ASIC情况：Google、Meta、xAI等自研芯片的进展、出货量、价格等，有兴趣的读者可以来星球查看。

知识星球

  

  

我们在星球中，每天都会更新行业信息、投行数据和精选分析报告，我们还会把关键的信息整理到网盘中，持续更新。

  

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9PF1MvicymbeI2RP7k3pWwJFlNXE6ZvEAIFB2jGbylcWbar8ZicM7hW425DefOjxKhocqlVUQ1148g/640?wx_fmt=png&from=appmsg&watermark=1&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=9)