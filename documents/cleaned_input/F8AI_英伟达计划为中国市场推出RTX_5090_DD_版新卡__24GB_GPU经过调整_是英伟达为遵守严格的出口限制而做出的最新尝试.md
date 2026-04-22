---
eid: d737c132a996
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:CUDA
- storage:GDDR7
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:07'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLY03IbgzFc9NrhYjSic1Rqx5ibmmh1IJkdibl2CLQHkBJmiajD6xejibJGQKic48huUCNHjicyutJkBXCVQ/0?wx_fmt=jpeg)

英伟达计划为中国市场推出RTX 5090“DD”版新卡——24GB，GPU经过调整，是英伟达为遵守严格的出口限制而做出的最新尝试
================================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLY03IbgzFc9NrhYjSic1RqxyvQ6jkFceAQjaABxnFhleq4ibb5lR7Hib5HSF7zYQPpgo45pp0RRV8TQ/640?wx_fmt=png&from=appmsg)

（图片来源：Nvidia）

  

近期美国出口限制最初针对的是 H20 加速器，现在似乎已扩展到英伟达面向中国的消费级 RTX 5090D。因此，据报道，该公司正在开发一款进一步精简的 RTX 5090DD 作为替代方案。MEGAsizeGPU 报告的细节和Kopite提供的规格表明，GPU 带宽显著降低，这种趋势可能还会延伸到其他更精细的方面，例如 ROP 数量和 AI TOP。

上个月，有报道称，继近期英伟达H20芯片出口禁令之后，英伟达暂停向中国交付其RTX 5090D GPU 。华盛顿方面的主要担忧源于这些GPU（尤其是其高GPU带宽）可能被用于中国的超级计算项目。据报道，在服务器方面，英伟达正在转向基于Blackwell架构、配备GDDR7内存的设计作为H20的继任者，但具体细节仍未公开。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLY03IbgzFc9NrhYjSic1RqxNHWMAREII4ia7Pic7fbl8QCKw1XdsMEGpW1avibF18K0nEbGicyZveZgyQ/640?wx_fmt=png&from=appmsg)

RTX 5090D 于农历新年前夕发布，其中的“D”代表了去年的生肖“龙”。然而，由于今年是蛇年，RTX 5090DD 的命名感觉有点过时，或许 RTX 5090DS 更合适，不过我跑题了。Kopite 声称 RTX 5090DD 将采用 PG145 主板作为主板合作伙伴的参考设计，而不是Nvidia FE（创始人版）级型号的紧凑型 PCB （PG144A）。

规格方面，根据泄露的信息，我们关注的是 GB202-240 芯片，比初代 RTX 5090D 上的 GB202-250 芯片低一个级别。核心数量保持不变，均为 21,760 个 CUDA 核心，或 170 个流多处理器 (SMP)。内存总线宽度大幅缩减，从 512 位缩减至 384 位。此外，可用内存也从 32GB 缩减至 24GB，因此 GPU 带宽也降至 1344 GB/s，比初代 RTX 5090 和 RTX 5090D 慢 25%。TDP 保持不变，为 575W，供电方式可能与初代 RTX 5090 相同，为 12V-2x6 接口。

图形处理器

死

CUDA 核心

短信

总线宽度

显存

带宽

RTX 5090

GB202-300

21760

170/192

512位

32GB

1792 GB/秒

RTX 5090D

GB202-250

21760

170/192

512位

32GB

1792 GB/秒

RTX 5090DD（泄露）

GB202-240

21760

170/192

384位

24GB

1344 GB/秒

RTX 5080

GB203-400

10752

84/84

256位

16 GB

960 GB/秒

RTX 5070 Ti

GB203-200

8960

70/84

256位

16 GB

896 GB/秒

RTX 5070

GB205-300

6144

48/50

192位

12GB

672 GB/秒

RTX 5060 Ti

GB206-300

4352

34/36

128 位

8GB

448 GB/秒

RTX 5060 Ti

GB206-300

4352

34/36

128 位

8GB

448 GB/秒

RTX 5060

GB206-250

3840

30/36

128 位

8GB

448 GB/秒

泄密者暗示会有“惊喜”，可能暗示其他硬件规格会进一步削减，例如 ROP 单元或 AI TOP（可能通过固件实现）。我们将等待官方发布公告或评测，以获取更多有关价格和性能的详细信息。

tomshardware.com