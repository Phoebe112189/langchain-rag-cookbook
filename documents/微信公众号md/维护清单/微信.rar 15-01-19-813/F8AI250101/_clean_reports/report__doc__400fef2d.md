# 删除报告：向量嵌入的视觉介绍.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/向量嵌入的视觉介绍.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__doc__400fef2d.md

## 统计
- 原始行数: 226
- 正则后行数: 183
- 最终行数: 183
- 正则删除行数(估算): 30
- LLM二次删除行数: 0
- 最终删除行数(估算): 30
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDn5vHBu54P1c4cMBJia2ymaGicYYYYaRCBNicdGrSHIwUXyJT1uic8a9Miag/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDxt81NERiaSrRiaPgzqAzfpoIL3oC9hXPlopoXKyjA7rRcpe6ReZib4C5A/640?wx_fmt=png&from=appmsg)
- 长期以来，word2vec 是最著名的嵌入模型。它只能接受单个单词，但易于在任何机器上训练，并且非常擅长表示单词的语义。一个典型的 word2vec 模型输出 300 维的向量，不过你可以在训练过程中自定义维度。下图展示了在 Google 新闻数据集上训练的 word2vec 模型中，单词“queen”的 300 个维度：  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD1owSAdicEkpv1hB7uzkU3HBgI6KldtdQH55sibC1gJmQGphrqgxeKegA/640?wx_fmt=png&from=appmsg)
- OpenAI 在推出聊天模型时，也提供了嵌入模型，例如2022 年发布的text-embedding-ada-002 。该模型功能强大、速度快，而且比之前的模型便宜得多，至今仍被许多开发者使用。text-embedding-ada-002 模型最多接受 8192 个“token”，每个“token”是模型的计量单位（通常对应一个单词或音节），并输出 1536 个维度。以下是单词“queen”的 1536 个维度：  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDXRWCCvKFFdFncEKWaQj8wHC4O8WNU1N957vRL8nelHZlic741KMxNlA/640?wx_fmt=png&from=appmsg)
- 2024 年，OpenAI宣布了两个新的嵌入模型：text-embedding-3-small 和 text-embedding-3-large，它们再次比之前的模型更快、更便宜。在本文中，我们将以 text-embedding-3-small 模型为例。与之前的模型一样，它接受 8192 个 token，默认输出 1536 个维度。正如我们稍后将看到的，它允许您选择输出更少的维度。以下是单词“queen”的 1536 个维度：![图表显示 x 轴上有 1536 个维度，y 值从 -0.1 到 0.1](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDz1Y0iaq8iaf6LjELOZaN9BSQwjtcYqUt24xrp1dLDwdrgvRlk7MJxp9Q/640?wx_fmt=png&from=appmsg)这次，没有向下的峰值，所有值看起来都均匀地分布在正值和负值之间。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDy6kEozNwrg1M8doqNPkRlApHpe1JftoDG8VJoCwEW9XIVxGlRbAZpg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD1hXZXhNrCZJpzeyrwdaDPuWUF4M7fn1jFSx4d7icv6FOicMnyyLr09ibg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDDGWm7aQN4YpAxMtz2wFSIDfcm6Qic6vZa5JuzMVVCkytRQOmXCf0yPg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDichLQVgd8U5btARz6839Jm6rLZftkS9IqCn9mSd13Lr1icV3RYUP7hRw/640?wx_fmt=png&from=appmsg)
- 这是余弦相似度的正式定义：  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDd6GFkebIgbu1Bh2Cap7icB4Qejywo7RlQpFD0GgT27KyHxaicrMkFDkg/640?wx_fmt=png&from=appmsg)
- 点**积**是一种可以单独用来衡量相似度的指标。点积是将对应向量元素的乘积相加：  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDcHqR5sicic8uIicWbFfrCcKzcbxiaFy2BTjcGayV1ia1GJOlgOBCCqlIiapw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDlgy3jYJY5tHf9DN5DgPZCh5OuIcl7K4LcFsIOicRHd4sedxApMWPFMw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDg3jRkKu75JNZlW1sydKdvfrMBEO46XiceBYGnwvNDFRgzWHvDlhgfbA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDYiaGW28CUrLxxLz6ZeqyTsibMhQnWlbPZElL6ylvZEicpnicEF2lpvnSyg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD6FTvwMgeT7rYM0sG6cjTZibKC4lLI4PQjhr0jLiboVIMVicBMgXzqfEOQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDUZ3nQM4jaNorJLibbnHqsWV4ma0oab58zvByiaE05jwkVZnd6bCJQPmQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDZpCuT1vRFPlM3Hu3qz4Gl9VB2fRBSVoOHQiaPA3aMwqusE0gDJjt4icA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDLicutJcNmuEYgRx7KI35bGFzhGtzZYlY7yNLpo126OR4HkpzXQEialXw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDuibNrRRIxDRtVFcYzRIOSia6v8T0opVsIgpeFytga2xX35AcrerAe7ag/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDPtYDIzaIjudEOmwIz3icKl1yXbK0pSQHoWYb2PlFGibjjYicgN2UkkRtg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDVgMVrU00G4gbcMxCXSx5SC04L2E4AOMMCnOPN0R9mEyC63bhAhAaSQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD1RJUSKq2P4SyFIfTEefI7KCa2r7cibluZ6GzMiaF6Nb61otibF9FZgrPw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDviaYxPWciaiaiciazMVHXC5PRndw566ApKoc5Ip2rpGiaQ22XIv1arSrNv1g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD2VDE9Ufic0POeyJNCuOGdUrxWK4cJiaFzqH1MMB94Hjia2gMHvcolVLIA/640?wx_fmt=png&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDn5vHBu54P1c4cMBJia2ymaGicYYYYaRCBNicdGrSHIwUXyJT1uic8a9Miag/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDxt81NERiaSrRiaPgzqAzfpoIL3oC9hXPlopoXKyjA7rRcpe6ReZib4C5A/640?wx_fmt=png&from=appmsg)
- 长期以来，word2vec 是最著名的嵌入模型。它只能接受单个单词，但易于在任何机器上训练，并且非常擅长表示单词的语义。一个典型的 word2vec 模型输出 300 维的向量，不过你可以在训练过程中自定义维度。下图展示了在 Google 新闻数据集上训练的 word2vec 模型中，单词“queen”的 300 个维度：  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD1owSAdicEkpv1hB7uzkU3HBgI6KldtdQH55sibC1gJmQGphrqgxeKegA/640?wx_fmt=png&from=appmsg)
- OpenAI 在推出聊天模型时，也提供了嵌入模型，例如2022 年发布的text-embedding-ada-002 。该模型功能强大、速度快，而且比之前的模型便宜得多，至今仍被许多开发者使用。text-embedding-ada-002 模型最多接受 8192 个“token”，每个“token”是模型的计量单位（通常对应一个单词或音节），并输出 1536 个维度。以下是单词“queen”的 1536 个维度：  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDXRWCCvKFFdFncEKWaQj8wHC4O8WNU1N957vRL8nelHZlic741KMxNlA/640?wx_fmt=png&from=appmsg)
- 2024 年，OpenAI宣布了两个新的嵌入模型：text-embedding-3-small 和 text-embedding-3-large，它们再次比之前的模型更快、更便宜。在本文中，我们将以 text-embedding-3-small 模型为例。与之前的模型一样，它接受 8192 个 token，默认输出 1536 个维度。正如我们稍后将看到的，它允许您选择输出更少的维度。以下是单词“queen”的 1536 个维度：![图表显示 x 轴上有 1536 个维度，y 值从 -0.1 到 0.1](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDz1Y0iaq8iaf6LjELOZaN9BSQwjtcYqUt24xrp1dLDwdrgvRlk7MJxp9Q/640?wx_fmt=png&from=appmsg)这次，没有向下的峰值，所有值看起来都均匀地分布在正值和负值之间。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDy6kEozNwrg1M8doqNPkRlApHpe1JftoDG8VJoCwEW9XIVxGlRbAZpg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD1hXZXhNrCZJpzeyrwdaDPuWUF4M7fn1jFSx4d7icv6FOicMnyyLr09ibg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDDGWm7aQN4YpAxMtz2wFSIDfcm6Qic6vZa5JuzMVVCkytRQOmXCf0yPg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDichLQVgd8U5btARz6839Jm6rLZftkS9IqCn9mSd13Lr1icV3RYUP7hRw/640?wx_fmt=png&from=appmsg)
- 这是余弦相似度的正式定义：  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDd6GFkebIgbu1Bh2Cap7icB4Qejywo7RlQpFD0GgT27KyHxaicrMkFDkg/640?wx_fmt=png&from=appmsg)
- 点**积**是一种可以单独用来衡量相似度的指标。点积是将对应向量元素的乘积相加：  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDcHqR5sicic8uIicWbFfrCcKzcbxiaFy2BTjcGayV1ia1GJOlgOBCCqlIiapw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDlgy3jYJY5tHf9DN5DgPZCh5OuIcl7K4LcFsIOicRHd4sedxApMWPFMw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDg3jRkKu75JNZlW1sydKdvfrMBEO46XiceBYGnwvNDFRgzWHvDlhgfbA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDYiaGW28CUrLxxLz6ZeqyTsibMhQnWlbPZElL6ylvZEicpnicEF2lpvnSyg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD6FTvwMgeT7rYM0sG6cjTZibKC4lLI4PQjhr0jLiboVIMVicBMgXzqfEOQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDUZ3nQM4jaNorJLibbnHqsWV4ma0oab58zvByiaE05jwkVZnd6bCJQPmQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDZpCuT1vRFPlM3Hu3qz4Gl9VB2fRBSVoOHQiaPA3aMwqusE0gDJjt4icA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDLicutJcNmuEYgRx7KI35bGFzhGtzZYlY7yNLpo126OR4HkpzXQEialXw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDuibNrRRIxDRtVFcYzRIOSia6v8T0opVsIgpeFytga2xX35AcrerAe7ag/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDPtYDIzaIjudEOmwIz3icKl1yXbK0pSQHoWYb2PlFGibjjYicgN2UkkRtg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDVgMVrU00G4gbcMxCXSx5SC04L2E4AOMMCnOPN0R9mEyC63bhAhAaSQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD1RJUSKq2P4SyFIfTEefI7KCa2r7cibluZ6GzMiaF6Nb61otibF9FZgrPw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDviaYxPWciaiaiciazMVHXC5PRndw566ApKoc5Ip2rpGiaQ22XIv1arSrNv1g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD2VDE9Ufic0POeyJNCuOGdUrxWK4cJiaFzqH1MMB94Hjia2gMHvcolVLIA/640?wx_fmt=png&from=appmsg)
