# 删除报告：关于_SSM_和_Transformer_的权衡.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/关于_SSM_和_Transformer_的权衡.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__SSM___Transformer__8d9ab8b8.md

## 统计
- 原始行数: 458
- 正则后行数: 407
- 最终行数: 407
- 正则删除行数(估算): 35
- LLM二次删除行数: 0
- 最终删除行数(估算): 35
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibkJdzMZicyol6qZxibNruQyKKV3WeIMpCIfHIFwYLv19zIzYgWtlibriaLQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibKNIic4zTfonBU5TFws9lMmTTIaXSkBVJy3KtlskGIuOhTtGib2GXutew/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwib8anmqaOaicjumiaLrpWXRGXMkExhib9I59XvhibgSvZyOjsM3bQGdpiawiag/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibMdib9ZgDIEfTY4KzwjR6OP82mK58onGypTpKuSUfjpFiaTvhiaHeHpbbg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibvibUtu8qvTL2TRU3icQOWnML5WajibE8K0TkXuQFgo5Aul7BxJegmd0ug/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwib6yZ8viciawt6bOZCe07rusRTeuZibJ3MU6ylbnTq2j7ia0AAo3f60yAiaGA/640?wx_fmt=png&from=appmsg)
- > 
- > 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwib78Tlic6P1o0aclrPep5n8ayCZw8ic6Tjibl8riaLwlozn0ugYxOWPFdsvA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibmeuf9pDlyLhGwIKdhBP3Q334vSLlHmWZhV0AibicbiaCeYDNXMicUiaJia8g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibM71deLRic4iabvwF96icwO7ViaKT7IcXLBBS80RmeNQaTLNv7odib2QgcuQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibIt8v88QEeoT63QtIeTP3uAblUzcqkwg5qeMAHDDeYBK3H3GJTvtXUw/640?wx_fmt=png&from=appmsg)
- 但正如我之前所说，Transformer 的弱点不仅仅在于效率，还在于建模能力。这张图（尤其关注全局注意力机制）值得注意的是，**当匹配_数据_而非计算时，Transformer 可以使用更多的 FLOP，而 SSM 的表现仍然始终优于它**！ 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibWySicA0q8orAVqqHWofdLQkyLQ51ONC0YpEjg63k7mVUfqnR7CNibkuQ/640?wx_fmt=png&from=appmsg)
- 这些问题指向以下想法：**每个单独的标记在语义上是否有意义？**例如，在阅读语言时，我们会关注单词（或前缀/后缀等子单词）级别的单位，这些单位是_有意义_的。但另一方面，当这种情况不成立时——例如，我们在阅读时很少会关注单个_字符_——注意力的表现就会受到影响。 
- ![：重勾标记：](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibXG72QCwcBeV5DMpShWrA4oT7sx6hd5hteqBsxj6VzibQCztnoS2TdSg/640?wx_fmt=png&from=appmsg "：重勾标记：")
- ![：x：](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibax0OuSjcggRRqTOl1vIZPxbcrN1tm8j7H4OfbKicPojbrnttJaicgHrw/640?wx_fmt=png&from=appmsg "：x：")
- ![：x：](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibax0OuSjcggRRqTOl1vIZPxbcrN1tm8j7H4OfbKicPojbrnttJaicgHrw/640?wx_fmt=png&from=appmsg "：x：")
- ![：问题：](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibo2nhuzrSElY0ShicicXTbyngxcY9rR8ibOVg06t4KEasMaNZIklzbaXfQ/640?wx_fmt=png&from=appmsg "：问题：")
- ![：问题：](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibo2nhuzrSElY0ShicicXTbyngxcY9rR8ibOVg06t4KEasMaNZIklzbaXfQ/640?wx_fmt=png&from=appmsg "：问题：")
- 这就是为什么我确实认为注意力对于标记化语言之类的数据是不可或缺的，这些数据在很大程度上已经被处理到一定程度的意义。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibXYdg1iaGhTCw5yCGDaKDWOex1ndEicKeH1XTu2WG52cdiclA34ZbntXfA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibu8nLm4ehlvZqn5Q1JeDWbvsLBuicCElYQjsiaiafibibunLiat9QxTHCg0TA/640?wx_fmt=png&from=appmsg)
- SSM 更好：增加，内存就不会增长。但这实际上也不能完全解决问题，因为_任何_标准架构的计算扩展会随着（因为每个 token 都会被整个模型处理）。所以所有 LLM 都会受到这种噪声和冗余的影响。 
- > 
- 稍微扯点题外话，我最初在几年前就提出了上图中的思想实验，当时是为了说服自己卷积不适用于语言建模。S4 发布后，社区对其在各种模态上的潜力感到兴奋，并引发了一波关于纯卷积语言模型的后续研究。 
- > 
- > 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibph3pmxF93y723dYyicqF0o9hAmHoJyOJXsQPicAeuSDrhmVmHHLOUFyw/640?wx_fmt=png&from=appmsg)
- > 
- > 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibJ6XdkmysN6B6ABTJrPo9hP7ibOjouXPQoOUmRKR25t82Qx8jbcZGx3Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibKe8GdUFKcC0dYXH7ib6qIa2dKgPhcPc4PicZVPlBpEp2rGBwbWN3ibxGQ/640?wx_fmt=jpeg&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibkJdzMZicyol6qZxibNruQyKKV3WeIMpCIfHIFwYLv19zIzYgWtlibriaLQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibKNIic4zTfonBU5TFws9lMmTTIaXSkBVJy3KtlskGIuOhTtGib2GXutew/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwib8anmqaOaicjumiaLrpWXRGXMkExhib9I59XvhibgSvZyOjsM3bQGdpiawiag/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibMdib9ZgDIEfTY4KzwjR6OP82mK58onGypTpKuSUfjpFiaTvhiaHeHpbbg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibvibUtu8qvTL2TRU3icQOWnML5WajibE8K0TkXuQFgo5Aul7BxJegmd0ug/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwib6yZ8viciawt6bOZCe07rusRTeuZibJ3MU6ylbnTq2j7ia0AAo3f60yAiaGA/640?wx_fmt=png&from=appmsg)
- > 
- > 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwib78Tlic6P1o0aclrPep5n8ayCZw8ic6Tjibl8riaLwlozn0ugYxOWPFdsvA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibmeuf9pDlyLhGwIKdhBP3Q334vSLlHmWZhV0AibicbiaCeYDNXMicUiaJia8g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibM71deLRic4iabvwF96icwO7ViaKT7IcXLBBS80RmeNQaTLNv7odib2QgcuQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibIt8v88QEeoT63QtIeTP3uAblUzcqkwg5qeMAHDDeYBK3H3GJTvtXUw/640?wx_fmt=png&from=appmsg)
- 但正如我之前所说，Transformer 的弱点不仅仅在于效率，还在于建模能力。这张图（尤其关注全局注意力机制）值得注意的是，**当匹配_数据_而非计算时，Transformer 可以使用更多的 FLOP，而 SSM 的表现仍然始终优于它**！ 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibWySicA0q8orAVqqHWofdLQkyLQ51ONC0YpEjg63k7mVUfqnR7CNibkuQ/640?wx_fmt=png&from=appmsg)
- 这些问题指向以下想法：**每个单独的标记在语义上是否有意义？**例如，在阅读语言时，我们会关注单词（或前缀/后缀等子单词）级别的单位，这些单位是_有意义_的。但另一方面，当这种情况不成立时——例如，我们在阅读时很少会关注单个_字符_——注意力的表现就会受到影响。 
- ![：重勾标记：](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibXG72QCwcBeV5DMpShWrA4oT7sx6hd5hteqBsxj6VzibQCztnoS2TdSg/640?wx_fmt=png&from=appmsg "：重勾标记：")
- ![：x：](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibax0OuSjcggRRqTOl1vIZPxbcrN1tm8j7H4OfbKicPojbrnttJaicgHrw/640?wx_fmt=png&from=appmsg "：x：")
- ![：x：](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibax0OuSjcggRRqTOl1vIZPxbcrN1tm8j7H4OfbKicPojbrnttJaicgHrw/640?wx_fmt=png&from=appmsg "：x：")
- ![：问题：](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibo2nhuzrSElY0ShicicXTbyngxcY9rR8ibOVg06t4KEasMaNZIklzbaXfQ/640?wx_fmt=png&from=appmsg "：问题：")
- ![：问题：](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibo2nhuzrSElY0ShicicXTbyngxcY9rR8ibOVg06t4KEasMaNZIklzbaXfQ/640?wx_fmt=png&from=appmsg "：问题：")
- 这就是为什么我确实认为注意力对于标记化语言之类的数据是不可或缺的，这些数据在很大程度上已经被处理到一定程度的意义。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibXYdg1iaGhTCw5yCGDaKDWOex1ndEicKeH1XTu2WG52cdiclA34ZbntXfA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibu8nLm4ehlvZqn5Q1JeDWbvsLBuicCElYQjsiaiafibibunLiat9QxTHCg0TA/640?wx_fmt=png&from=appmsg)
- SSM 更好：增加，内存就不会增长。但这实际上也不能完全解决问题，因为_任何_标准架构的计算扩展会随着（因为每个 token 都会被整个模型处理）。所以所有 LLM 都会受到这种噪声和冗余的影响。 
- > 
- 稍微扯点题外话，我最初在几年前就提出了上图中的思想实验，当时是为了说服自己卷积不适用于语言建模。S4 发布后，社区对其在各种模态上的潜力感到兴奋，并引发了一波关于纯卷积语言模型的后续研究。 
- > 
- > 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibph3pmxF93y723dYyicqF0o9hAmHoJyOJXsQPicAeuSDrhmVmHHLOUFyw/640?wx_fmt=png&from=appmsg)
- > 
- > 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibJ6XdkmysN6B6ABTJrPo9hP7ibOjouXPQoOUmRKR25t82Qx8jbcZGx3Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibKe8GdUFKcC0dYXH7ib6qIa2dKgPhcPc4PicZVPlBpEp2rGBwbWN3ibxGQ/640?wx_fmt=jpeg&from=appmsg)
