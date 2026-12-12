---
eid: 0fec00e4c85e2fd237a5a6c46ab7e12461f44aba
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
ARM vs x86云数据库性能深度测评与对比


​


本文来自“[**云数据库RDS MySQL性能深度测评与对比（2024）**](https://mp.weixin.qq.com/s?__biz=MzU1NzQ0NjQ3NA==&mid=2247509173&idx=1&sn=d09b7e1ea37c633d76bea31f20d4c60c&chksm=fc374090cb40c986d702eb49a54d2f1b6f0b5ac28bc087bdcb27ffe816e4d94924324a53ede1&token=754977598&lang=zh_CN&scene=21#wechat_redirect)”，作者：周振兴。基于数据库重点针对ARM，x86架构，华为云、阿里云、AWS等云环境进行深度测试和对比，并给出测试分析结论。

*   不同⼚商的相同规格（例如 4vCPU16GB），他们的性能相同吗？

*   ARM-Based实例总是宣称有更⾼的性价⽐，真的是这样吗？

*   很多⼚商RDS都提供了不同的存储选择，例如ESSD PL0/1/2/3，gp2/gp3/io1，他们性能差别⼤吗？

*   ⾼性能”、”⾼可靠”参数模板，他们性能差别⼤吗？不同的选择我们让渡了什么？

*   “通⽤”、“独享”规格，他们性能差别⼤吗？不同的选择我们让渡了什么？

*   部分云⼚商提供了“专有⽇志盘”功能，是否值得选择，付出了额外的成本，我们会收获什么？


在华为云上， x86和鲲鹏架构实例价格是相同的。 鲲鹏版本相⽐x86约有15~45%的性能差距，考虑到⾃研鲲鹏芯⽚在中国⾃主可控芯⽚中的地位，在国内⼤量⽆法使⽤x86的场景中，这个性能下降通常都是可以接受。

在阿⾥云上，经济版（ARM）⽐标准版（x86）性价⽐要⾼出32%，具体的：选取16并发，ARM版TPS为2185，x86版TPS为2324。价格上，ARM版价格为1.61元/时， x86版价格为2.52元/时，那么对应每1000个TPS的价格分别为：0.74元与1.08元。从性价⽐的⻆度来看，经济版提升了31.5%。

在AWS上，Graviton 2实例相⽐x86⼏乎没有什么优势，与宣称的52%性价⽐提升结果相悖。Graviton 3实例性能相⽐Graviton有⾮常⼤提升，Graviton 3实例性能在⾼并发时，相对x86有较明显的性价⽐优势，以128并发为例，m7g vs m6i，Graviton 3 相⽐Graviton 2有⾮常明显的性能优势，这与宣称的27%性价⽐提升是较为⼀致的。

在性能的“⼀致性”上，AWS是典范，有着⾮常产品化的CPU代际管理

AWS通过实例型号，例如m5.xlarge、m6i、m6g、m7g等明确标识了CPU代际与架构。由于CPU代际的差异，阿⾥云、腾讯云都有较明显的性能不⼀致的情况发⽣。

部分⼚商会通过赠送更多的CPU core以获得更好的性能，可能并不是⻓远之计，但短期，开发者和企业依旧会受益。

整体上，x86 vs ARM在不同的平台上的性价⽐会不同

在AWS，m6i vs m7g，m5 vs m6g，低并发时x86实例都有更好的表现；⾼并发m7g性能优势也⽐较明显；阿⾥云的RDS的经济型（ARM）性价⽐要⾼32%。⽬前，鲲鹏架构的优势并不在于性能

理论上，AWS/Azure/GCP，更偏向于“持久性”，华为/阿⾥/腾讯/百度云更偏向于性能，AWS/Azure/GCP都选择了“同步的存储架构”，以保障持久性；华为/阿⾥/腾讯/百度云都选择了semi-sync作为同步架构，以保障持久性。

以下内容来自“[**云数据库RDS MySQL性能深度测评与对比（2024）**](https://mp.weixin.qq.com/s?__biz=MzU1NzQ0NjQ3NA==&mid=2247509173&idx=1&sn=d09b7e1ea37c633d76bea31f20d4c60c&chksm=fc374090cb40c986d702eb49a54d2f1b6f0b5ac28bc087bdcb27ffe816e4d94924324a53ede1&token=754977598&lang=zh_CN&scene=21#wechat_redirect)”。


**GPU技术篇**

**[存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745891&idx=1&sn=ad5bb4a9bdd7932da5757b89b245ef7d&scene=21#wechat_redirect)
**

**[服务器基础知识全解(终极版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740144&idx=1&sn=8ab61c5124467332fed5f808ab18850c&scene=21#wechat_redirect)
**

*   [GPU分析：全球竞争格局与未来发展](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514143&idx=1&sn=4cebf523260f0a61fd3baf14d8d301b9&chksm=faa24015cdd5c903f5ac2d6297ae77204312775bf317123b2186636e856dbd9b1e9be8bb1c5e&scene=21#wechat_redirect)

*   [2023年GPU显卡技术词条报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513898&idx=1&sn=2ee545c10f3717c7fb2e529870430e5b&chksm=faa24f20cdd5c6365eceba7db775b9390cb3e98b1696c8938afae0d189f87496c5803c129735&scene=21#wechat_redirect)

*   [英伟达GPU龙头稳固，国内逐步追赶（详解）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512085&idx=1&sn=6ae114f463ab94cbfc7124f88942d318&chksm=faa2481fcdd5c10902de362a30cd7db7fc1b90921c1c9acd749c234ae2b8027f9568c20b4465&scene=21#wechat_redirect)

*   [GPU/CPU领域散热工艺的发展与路径演绎](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510156&idx=1&sn=a08984a7196a9c666e56c79cdcd96d8a&chksm=faa25086cdd5d990a0b01a97c5f7af309dab1a69e3c5361369655fc486893e8509c8255a9481&scene=21#wechat_redirect)

*   [探析ARM第五代GPU架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509654&idx=1&sn=7e4922d34dc9dc59ab1c873ce9b052a5&chksm=faa25e9ccdd5d78a83f710e0452795874b267b37ef16a87bf602854d90190306ca7b8f13e22e&scene=21#wechat_redirect)

*   [新型GPU云桌面发展白皮书](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509640&idx=1&sn=7d112db9e4ca01957059345e3ef88ec1&chksm=faa25e82cdd5d7942050c59c831e117e79ba457b1e058b44b1e5bf8b7a26ace7822ccfc21f1d&scene=21#wechat_redirect)

*   [十大国产GPU产品及规格概述](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509584&idx=1&sn=1ba56b863b96478ca91f4e6ae1de5e4b&chksm=faa25e5acdd5d74c4b3646c4f84880f2d0b4ca5eb72dbd8971199b392b2a5813fc09eefcfadf&scene=21#wechat_redirect)

*   [GPU平台生态：英伟达CUDA和AMD ROCm对比分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508827&idx=1&sn=5befbf93a19518cafadc353bc915e717&chksm=faa25b51cdd5d247b3cd1debc9f6d4bfb265983b41b5cbc45d54b962e4b494a51616872bbb55&scene=21#wechat_redirect)

*   [GPU竞争壁垒：微架构和平台生态](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508253&idx=1&sn=a1811a1c11ba6e29936bf8440badc426&chksm=faa25917cdd5d001081afcacb44149b8c550eb10ba60c0581745348465827ccfdfc50260fb9e&scene=21#wechat_redirect)

*   [GPU微架构、性能指标、场景、生态链及竞争格局（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508015&idx=1&sn=ccfceba7f964886bd2f152c8d3495b05&chksm=faa25825cdd5d133d0aa68d3510065bf089ce1035672c130d690afaec1edeabd19c9d7363d32&scene=21#wechat_redirect)

*   [大模型训练，绕不开GPU和英伟达](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507549&idx=1&sn=732da6c9dee7405da66cd773deeb4b47&chksm=faa22657cdd5af41b089e73250d7404a5b59b72ef5882ad40ef73975e7bd509b0b157bd0e9bf&scene=21#wechat_redirect)

*   [Nvidia/AMD竞争：GPU架构创新和新兴领域前瞻探索](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247506257&idx=1&sn=02822bc3e60b0e13ca32ccde8b85f772&chksm=faa2215bcdd5a84d61de3c7329a15339c637ba5b9e372e3fca673828310ebf4e66f5778baf5f&scene=21#wechat_redirect)

*   [走进芯时代：AI算力GPU行业深度报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507158&idx=1&sn=9f4a370567cb973c021ccc56d61e1406&chksm=faa224dccdd5adca29edbe3ee98e3544db7a827685f9ffc0c5000a6e0e4bcc7291a27e547d0e&scene=21#wechat_redirect)

*   [独立GPU市场，AMD份额大跌？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505915&idx=1&sn=9494422c159a126b013ce8662f7a4633&chksm=faa22ff1cdd5a6e7f9b3f6b301f8d96ade9f7b82d3f214686f4907cb4f1c77af1690eb615da2&scene=21#wechat_redirect)

*   [CPU渲染和GPU渲染优劣分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505875&idx=1&sn=4df17f8620ab1ecbb3a7e90379a54c99&chksm=faa22fd9cdd5a6cfc92c54e74da2b22b2f36eb4cc6e84909b94f54ddad9d4941306ba4712b7e&scene=21#wechat_redirect)

*   [NVIDIA Hopper GPU：芯片三围、架构、成本和性能分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505715&idx=2&sn=4f79ac9ace79109fc20c1cc743eece87&chksm=faa22f39cdd5a62fcdaa93bfb161f5b288c53ce146dcb5297c1b1851ba92d4a8a3193fcea575&scene=21#wechat_redirect)

*   [国内GPU厂商及细分行业前景（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505711&idx=1&sn=fa01a833977f8533e1227c701c357ee6&chksm=faa22f25cdd5a633849175e8055f5dcf912d22e76538d684b16bde925f9bac92a5496c75b19d&scene=21#wechat_redirect)

*   [ChatGPT对GPU算力的需求测算与分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505639&idx=1&sn=b4c392a2a1476d3ce8d00c8a61856d62&chksm=faa22eedcdd5a7fbf1dbd36cf7d1bfe3e231e01d5560a529603f2c5a4fbe20c78336915dce2f&scene=21#wechat_redirect)

*   [AMD RDNA2 GPU架构详解](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505675&idx=1&sn=8c10b255e602bd6730df78890aa072c7&chksm=faa22f01cdd5a61710c8793538c24eed56034f285237f2f410e098441806e303d0e10536ab57&scene=21#wechat_redirect)

    [GPU研究框架（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505410&idx=1&sn=d83f375bc0e0a5b3fbaa9b9f4c1127de&chksm=faa22e08cdd5a71ec147c6395bb54b9e14ea5f6fcaa0f7c0a19414b14a2495b5bc472ff74990&scene=21#wechat_redirect)


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
