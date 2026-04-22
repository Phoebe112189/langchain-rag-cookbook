# 删除报告：英伟达股票的卖空案例.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/英伟达股票的卖空案例.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__doc__654fb437.md

## 统计
- 原始行数: 301
- 正则后行数: 289
- 最终行数: 289
- 正则删除行数(估算): 10
- LLM二次删除行数: 0
- 最终删除行数(估算): 10
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMq7TWZq5kicQzJM5IRuwM3KqTIjFnRLianHjnuwukZPJxptQPnt75YJEw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMpcHUs5adQZCRqlibC91VNsnE9ia9ickTZsgcjs52DibxIA62eJibDiaNULQg/640?wx_fmt=png&from=appmsg)
- 事实上，OpenAI 每月 20 美元的 ChatGPT Plus 订阅中使用的 O1 模型与其新推出的 ChatGPT Pro 订阅中使用的 O1-Pro 模型基本相同，新订阅的价格是前者的 10 倍（每月 200 美元，这引起了开发者社区的广泛关注）；主要区别在于，O1-Pro 在响应之前会思考更长时间，从而生成更多的 COT 逻辑令牌，并且每次响应都会消耗大量的推理计算。
- 要理解这一点，首先要真正理解为什么 Nvidia 目前占据了如此大的市场份额。毕竟，他们并不是唯一一家生产 GPU 的公司。AMD 生产的 GPU 质量不错，理论上晶体管数量相当，采用类似的工艺节点制造，等等。当然，它们的速度和先进程度不如 Nvidia 的 GPU，但这并不意味着 Nvidia GPU 的速度快 10 倍或类似。事实上，从每 FLOP 的美元成本来看，AMD GPU 的价格大约是 Nvidia GPU 的一半。
- 2019 年，Nvidia 做出了一个非常明智的决定，以区区 69 亿美元的价格收购了以色列公司 Mellanox，这次收购为他们带来了业界领先的互连技术。请注意，互连速度与训练过程的关系比推理过程（包括 COT 推理）要密切得多，在训练过程中，你必须同时整合数千个 GPU 的输出，而在推理过程中，你只需要少量 GPU — 你所需要的只是足够的 VRAM 来存储已训练模型的量化（压缩）模型权重。
- 但更根本的是，处理请求的速度越快，循环速度就越快，硬件的繁忙程度也就越高。虽然 Groq 的硬件非常昂贵，单台服务器的价格高达 200 万到 300 万美元，但如果您有足够的需求让硬件一直保持繁忙，那么满足每个请求的成本就会低得多。
- Meta 最新的 Llama3 模型有几种大小，例如：10 亿参数版本（最小）、70B 参数模型（最常部署的模型），甚至还有 405B 参数的大型模型。对于大多数用户来说，这种最大的模型实用性有限，因为您需要在计算机中安装价值数万美元的 GPU 才能以可接受的速度运行推理，至少如果您部署的是简单的全精度版本。因此，这些开源模型在现实世界中的大多数使用和兴奋点都在 8B 参数或高度量化的 70B 参数级别，因为这正是消费级 Nvidia 4090 GPU 可以容纳的，而您现在可以以不到 1,000 美元的价格购买它。
- Twitter 和 Blind（一家企业谣言网站）最近有传言称，这些模型让 Meta 措手不及，而且它们的表现比仍在训练中的新 Llama4 模型更好。显然，Meta 内部的 Llama 项目吸引了高级技术主管的大量关注，因此他们有大约 13 个人从事 Llama 项目，每个人每年的总薪酬都高于表现优于它的 DeepSeek-V3 模型的总培训成本。你如何面不改色地向扎克伯格解释这一点？扎克伯格为何在向 Nvidia 投入数十亿美元购买 10 万台 H100 的同时保持微笑，而一个更好的模型仅用 2000 台 H100 就能训练出来，价格略高于 500 万美元？

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMq7TWZq5kicQzJM5IRuwM3KqTIjFnRLianHjnuwukZPJxptQPnt75YJEw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMpcHUs5adQZCRqlibC91VNsnE9ia9ickTZsgcjs52DibxIA62eJibDiaNULQg/640?wx_fmt=png&from=appmsg)
- 事实上，OpenAI 每月 20 美元的 ChatGPT Plus 订阅中使用的 O1 模型与其新推出的 ChatGPT Pro 订阅中使用的 O1-Pro 模型基本相同，新订阅的价格是前者的 10 倍（每月 200 美元，这引起了开发者社区的广泛关注）；主要区别在于，O1-Pro 在响应之前会思考更长时间，从而生成更多的 COT 逻辑令牌，并且每次响应都会消耗大量的推理计算。
- 要理解这一点，首先要真正理解为什么 Nvidia 目前占据了如此大的市场份额。毕竟，他们并不是唯一一家生产 GPU 的公司。AMD 生产的 GPU 质量不错，理论上晶体管数量相当，采用类似的工艺节点制造，等等。当然，它们的速度和先进程度不如 Nvidia 的 GPU，但这并不意味着 Nvidia GPU 的速度快 10 倍或类似。事实上，从每 FLOP 的美元成本来看，AMD GPU 的价格大约是 Nvidia GPU 的一半。
- 2019 年，Nvidia 做出了一个非常明智的决定，以区区 69 亿美元的价格收购了以色列公司 Mellanox，这次收购为他们带来了业界领先的互连技术。请注意，互连速度与训练过程的关系比推理过程（包括 COT 推理）要密切得多，在训练过程中，你必须同时整合数千个 GPU 的输出，而在推理过程中，你只需要少量 GPU — 你所需要的只是足够的 VRAM 来存储已训练模型的量化（压缩）模型权重。
- 但更根本的是，处理请求的速度越快，循环速度就越快，硬件的繁忙程度也就越高。虽然 Groq 的硬件非常昂贵，单台服务器的价格高达 200 万到 300 万美元，但如果您有足够的需求让硬件一直保持繁忙，那么满足每个请求的成本就会低得多。
- Meta 最新的 Llama3 模型有几种大小，例如：10 亿参数版本（最小）、70B 参数模型（最常部署的模型），甚至还有 405B 参数的大型模型。对于大多数用户来说，这种最大的模型实用性有限，因为您需要在计算机中安装价值数万美元的 GPU 才能以可接受的速度运行推理，至少如果您部署的是简单的全精度版本。因此，这些开源模型在现实世界中的大多数使用和兴奋点都在 8B 参数或高度量化的 70B 参数级别，因为这正是消费级 Nvidia 4090 GPU 可以容纳的，而您现在可以以不到 1,000 美元的价格购买它。
- Twitter 和 Blind（一家企业谣言网站）最近有传言称，这些模型让 Meta 措手不及，而且它们的表现比仍在训练中的新 Llama4 模型更好。显然，Meta 内部的 Llama 项目吸引了高级技术主管的大量关注，因此他们有大约 13 个人从事 Llama 项目，每个人每年的总薪酬都高于表现优于它的 DeepSeek-V3 模型的总培训成本。你如何面不改色地向扎克伯格解释这一点？扎克伯格为何在向 Nvidia 投入数十亿美元购买 10 万台 H100 的同时保持微笑，而一个更好的模型仅用 2000 台 H100 就能训练出来，价格略高于 500 万美元？
