# 删除报告：SemiAnalysis的TPU报告解析__谷歌产业链信息更新.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/AI产业链研究250101转载/SemiAnalysis的TPU报告解析__谷歌产业链信息更新.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/AI产业链研究250101转载/_clean_reports/report__SemiAnalysis_TPU__0dc57048.md

## 统计
- 原始行数: 288
- 正则后行数: 255
- 最终行数: 255
- 正则删除行数(估算): 29
- LLM二次删除行数: 0
- 最终删除行数(估算): 29
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvadqDGcDpxAy61UkPCtQb5nSuwUhUvT1DkCGgYJg3OJmbluLkHLSq7aQ/0?wx_fmt=jpeg)
- [AI产业链研究](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- 以下文章来源于傅里叶的猫 ，作者猫叔
- [
- ![](http://wx.qlogo.cn/mmhead/Q3auHgzwzM7UmBgaXgI4Yvooia2Uuv6wQRfseIwu1xTTdIp7aLVnTOw/0)
- **傅里叶的猫** .
- 曾任芯片EDA大厂资深工程师，聊技术、聊产业、聊投资
- ](#)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaf9ULQS4TG5C0YZjicpep7NB3GTVt4gdmpeGkdc4VshQOwj5V8FN3XPg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaiabsm9FAwunFqNTCYdSVYXPfyyanOK03XmRnukqNg3XjgRdhcHbayNg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaDdUxaFgV5Pa4Bic7ZV1Q19kDKhmktsgQdrZen11kOGPBuLQpc8DsSDw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPva15POY5icEg0yl0b5RrWw9vCLmKtibDmKMlZrSNboFvibHTNXM9icmib0Z7A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaZfF3XqRKWez2NtT549IMmDvFIU48OKr17b9CPouPOfPV8epyRXKIIg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaRviaYYfPRwNTibBhUWI10bEjchU7bndv16hk8goE9Fogo0icHP1eMVXdA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvavrKgE4LjpLQlLEoJX3nf7emibpLEhEjzWZibWCCca6RKW2hEBjsS9kcg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaQNfMaxtlGIvprA3L0jfKniauAL3FEsA14iaz6yhV51eP0R82qjPyoMLA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaLsZcSZFQhGj8LaHOPx5su8oF2V6OaelJjbicvvicWQibaxSsuLr1Xqp6g/640?wx_fmt=png&from=appmsg)
- > 
- > ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPva6ia5hPbxJOweYMQTX0ACOX6iaG9ETqbjLIdmYe7tgickuOzVPwhuPSt5g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaPkGjhIQzOGyNx7HVQUlaVskhYm0BMoC5ORXubx1sd3iaiakbwWVmuSEg/640?wx_fmt=png&from=appmsg)
- 当前TPU的推理优化仍有提升空间，例如在分布式预填充解码上，仅支持单主机场景，多主机场景尚未覆盖，也未与VERL等主流强化学习框架完成集成。值得注意的是，近期有基准测试称TPUv6e每美元性能仅为英伟达GPU的1/5，这一结论存在明显局限：一方面，vLLM on TPU刚推出数月，性能优化尚未到位，而谷歌内部Gemini和Anthropic的工作负载已基于定制推理栈实现了更优性价比；另一方面，测试采用了2.7美元/小时的TPUv6e标价，而大型客户实际签约价远低于此。云厂商的标价往往偏高，以便通过大幅折扣吸引客户，真实市场租金需结合合同期限综合判断。
- > 
- > ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaWGib9WGibTibglQAeGMfHm8XLLCVaeXb3Be2sSqL5ZFShOdhzfW4h5DvQ/640?wx_fmt=png&from=appmsg)
- 2027年：谷歌TPU V7及以上出货量预计超500万颗，且随着技术/功耗等升级液冷单柜价值量可能会提升至9-10万美金，对应70-80亿美金液冷市场空间。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/xyPWCmK8lS0RXjD618bqVze4AKzxu9ribLHU5ZJCK4sb6ricu2OEjDXdU4INC4ZfC2Pd1cbII1MXB2r2Jfic1dbFw/640)
- END  
- ![](https://mmbiz.qpic.cn/mmbiz_png/al8v8P4qGllZtn1t5ibkom8T4dibDtRB5GV6cGwXazP5ajJCNhfxwKN1jWVwrMz3K58MCy4D4VImKkic80lx23wVw/640)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/3uIsTJib7LFoze5xDhjDQY5Fva0zkwicxbcxW81aD3qnasSesxkk8v7gKc2xOGWD4sSk9rA2tLeKeib67csxfic2tA/640?wx_fmt=png&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvadqDGcDpxAy61UkPCtQb5nSuwUhUvT1DkCGgYJg3OJmbluLkHLSq7aQ/0?wx_fmt=jpeg)
- [AI产业链研究](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- 以下文章来源于傅里叶的猫 ，作者猫叔
- [
- ![](http://wx.qlogo.cn/mmhead/Q3auHgzwzM7UmBgaXgI4Yvooia2Uuv6wQRfseIwu1xTTdIp7aLVnTOw/0)
- **傅里叶的猫** .
- 曾任芯片EDA大厂资深工程师，聊技术、聊产业、聊投资
- ](#)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaf9ULQS4TG5C0YZjicpep7NB3GTVt4gdmpeGkdc4VshQOwj5V8FN3XPg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaiabsm9FAwunFqNTCYdSVYXPfyyanOK03XmRnukqNg3XjgRdhcHbayNg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaDdUxaFgV5Pa4Bic7ZV1Q19kDKhmktsgQdrZen11kOGPBuLQpc8DsSDw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPva15POY5icEg0yl0b5RrWw9vCLmKtibDmKMlZrSNboFvibHTNXM9icmib0Z7A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaZfF3XqRKWez2NtT549IMmDvFIU48OKr17b9CPouPOfPV8epyRXKIIg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaRviaYYfPRwNTibBhUWI10bEjchU7bndv16hk8goE9Fogo0icHP1eMVXdA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvavrKgE4LjpLQlLEoJX3nf7emibpLEhEjzWZibWCCca6RKW2hEBjsS9kcg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaQNfMaxtlGIvprA3L0jfKniauAL3FEsA14iaz6yhV51eP0R82qjPyoMLA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaLsZcSZFQhGj8LaHOPx5su8oF2V6OaelJjbicvvicWQibaxSsuLr1Xqp6g/640?wx_fmt=png&from=appmsg)
- > 
- > ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPva6ia5hPbxJOweYMQTX0ACOX6iaG9ETqbjLIdmYe7tgickuOzVPwhuPSt5g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaPkGjhIQzOGyNx7HVQUlaVskhYm0BMoC5ORXubx1sd3iaiakbwWVmuSEg/640?wx_fmt=png&from=appmsg)
- 当前TPU的推理优化仍有提升空间，例如在分布式预填充解码上，仅支持单主机场景，多主机场景尚未覆盖，也未与VERL等主流强化学习框架完成集成。值得注意的是，近期有基准测试称TPUv6e每美元性能仅为英伟达GPU的1/5，这一结论存在明显局限：一方面，vLLM on TPU刚推出数月，性能优化尚未到位，而谷歌内部Gemini和Anthropic的工作负载已基于定制推理栈实现了更优性价比；另一方面，测试采用了2.7美元/小时的TPUv6e标价，而大型客户实际签约价远低于此。云厂商的标价往往偏高，以便通过大幅折扣吸引客户，真实市场租金需结合合同期限综合判断。
- > 
- > ![](https://mmbiz.qpic.cn/mmbiz_png/bmUD0vQPK9tHhj8J38icUqe7KgLD6zPvaWGib9WGibTibglQAeGMfHm8XLLCVaeXb3Be2sSqL5ZFShOdhzfW4h5DvQ/640?wx_fmt=png&from=appmsg)
- 2027年：谷歌TPU V7及以上出货量预计超500万颗，且随着技术/功耗等升级液冷单柜价值量可能会提升至9-10万美金，对应70-80亿美金液冷市场空间。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/xyPWCmK8lS0RXjD618bqVze4AKzxu9ribLHU5ZJCK4sb6ricu2OEjDXdU4INC4ZfC2Pd1cbII1MXB2r2Jfic1dbFw/640)
- END  
- ![](https://mmbiz.qpic.cn/mmbiz_png/al8v8P4qGllZtn1t5ibkom8T4dibDtRB5GV6cGwXazP5ajJCNhfxwKN1jWVwrMz3K58MCy4D4VImKkic80lx23wVw/640)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/3uIsTJib7LFoze5xDhjDQY5Fva0zkwicxbcxW81aD3qnasSesxkk8v7gKc2xOGWD4sSk9rA2tLeKeib67csxfic2tA/640?wx_fmt=png&from=appmsg)
