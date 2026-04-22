---
eid: ef44d16096ff14480d42b8a24b4b6d9d6eb38857
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
复盘与分析：Sora是如何成功的？
=================


本文来自“[**技术复盘与分析：Sora是如何成功的？**](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247516331&idx=1&sn=d3d4fac493891a4a3bb17a50f5908878&chksm=faa278a1cdd5f1b7553cc75444c412c705c71ee8dd1a62c1d22ec040076f83b82567a439d78b&token=1010102168&lang=zh_CN&scene=21#wechat_redirect)”，报告深入分析了Sora的各项能力、采用的技术路线和创新性的工作。我们认为Sora是将之前的研究工作上进行了很好的综合，并在强大的算力、工程能力以及GPT和DALL·E模型技术积累下诞生的。

随着OpenAI将这种具有开创性的技术路径走通，国内模型和应用厂商有望快速迭代出类Sora的视频生成模型和应用产品。

Sora的突破可以概括为以下几点：

➢ 从生成效果看，突破此前视频生成模型的时长限制，能够生成60s时长、分辨率1080p的视频，可用性极高。

➢ 从技术路线看，依旧遵从LLM范式“大力出奇迹”，通过patches向量化与transformer架构结合，使得训练数据能够使用大小、尺寸、分辨率不同的视频，能够让模型学习到视频的规律乃至世界的规律；使用GPT生成prompt，在训练和推理过程中解决了模态之间的对齐问题，大大提升了生成效果。

➢ 从产业发展看，Sora通用性极强，有望统一视频生成生态；能够进一步赋能与促进下游应用发展，未来有望成为真正的“世界模拟器” 。


Sora的诞生无异是产业的里程碑，以其为代表的“多模型协同”方式是接近AGI的可行道路。与Gemini这样的多模态模型不同，Sora的核心能力依旧在视频生成领域，且在推理时需要调用GPT的能力重述prompt。这种方式可能不如Gemini符合直觉，但效果非常显著，大大加速了产业走向AGI的过程。

Sora代表LLM的通用和涌现范式在视频领域的成功复现，因此算力依旧是模型与应用厂商布局的关键。通过巧妙的patches嵌入方法，Sora能够运用高效的Transformer架构在海量的视频上进行训练，因此也涌现了模拟现实世界的能力。在其他技术路径的模型获得更好的效果之前，这种“大力出奇迹”的训练方式将依旧是产业的主流，算力需求将持续迎来更大的爆发。

Sora可能成为视频生成领域的Base Model，模型层的竞争格局可能走向收敛。相比其他轻应用，Sora的生成时长更长、质量更高，能够完全替代这些轻应用。因此在多数场景下，Sora都能取代其他的生成模型和应用，最终使视频模型格局走向收敛。

**GPU技术篇**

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

*   [GPU研究框架（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505410&idx=1&sn=d83f375bc0e0a5b3fbaa9b9f4c1127de&chksm=faa22e08cdd5a71ec147c6395bb54b9e14ea5f6fcaa0f7c0a19414b14a2495b5bc472ff74990&scene=21#wechat_redirect)


更新提醒：“[**存储系统基础知识全解（终极版）**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”和“[**服务器基础知识全解(终极版)**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740144&idx=1&sn=8ab61c5124467332fed5f808ab18850c&chksm=83e8d3d1b49f5ac70927726b4c2e0f63a16204ec74ba056669b2425e02fea83793ffd10ca6d8&scene=21#wechat_redirect)”已经更新发布，还没有获取的读者，请在点击“原文链接”在微店留言获取（PDF阅读版本）。


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
