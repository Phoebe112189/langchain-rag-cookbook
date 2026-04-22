# 删除报告：ModernBERT_针对文本嵌入的全新改进型_BERT.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/trash_bin/ModernBERT_针对文本嵌入的全新改进型_BERT.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/trash_bin/_clean_reports/report__ModernBERT___BERT__e0fad873.md

## 统计
- 原始行数: 113
- 正则后行数: 102
- 最终行数: 102
- 正则删除行数(估算): 24
- LLM二次删除行数: 0
- 最终删除行数(估算): 24
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5xtSV22EQeLt9icMSmuK7Wertt9IwThRKBeRZibot84t3h30qLmPPHx8g/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5lnicdIRibnKtialVRQ10eibjgGMVAzNl4uH0UyX7S0nicdiaaTdr6wBVKfDQ/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5X0orgvIzAmtXYN8W2aMiap7M4UaXzazqjrTfKDeIr9gc5cmMd7kQDuw/640?wx_fmt=png&from=appmsg)
- > 
- > 
- > 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5fTVDOicw0D4OAn2NUyn8w3Dkf99oFxyfBlbT1dNfvH0Radb2z1Rw59A/640?wx_fmt=png&from=appmsg)
- > 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB51L3icv9H6t8TOEUvMKzmib2baeaWunDXCO24j6Dm4Aw35icHgkCYAHibZw/640?wx_fmt=png&from=appmsg)
- !pip install flash-attn git+https://github.com/huggingface/transformers.git  
- from transformers import AutoTokenizer, AutoModelForMaskedLM  
- model\_id = "answerdotai/ModernBERT-base"  
- tokenizer = AutoTokenizer.from\_pretrained(model\_id)  
- model = AutoModelForMaskedLM.from\_pretrained(model\_id)  
- text = "The capital of France is \[MASK\]."  
- inputs = tokenizer(text, return\_tensors="pt")  
- outputs = model(\*\*inputs)  
- \# To get predictions for the mask:  
- masked\_index = inputs\["input\_ids"\]\[0\].tolist().index(tokenizer.mask\_token\_id)  
- predicted\_token\_id = outputs.logits\[0, masked\_index\].argmax(axis=-1)  
- predicted\_token = tokenizer.decode(predicted\_token\_id)  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5YOnDIREEictP251iaibICkXjxiaHfCYYo1nibyOvkhWAIlCBX2maric8Unxw/640?wx_fmt=png&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5xtSV22EQeLt9icMSmuK7Wertt9IwThRKBeRZibot84t3h30qLmPPHx8g/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5lnicdIRibnKtialVRQ10eibjgGMVAzNl4uH0UyX7S0nicdiaaTdr6wBVKfDQ/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5X0orgvIzAmtXYN8W2aMiap7M4UaXzazqjrTfKDeIr9gc5cmMd7kQDuw/640?wx_fmt=png&from=appmsg)
- > 
- > 
- > 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5fTVDOicw0D4OAn2NUyn8w3Dkf99oFxyfBlbT1dNfvH0Radb2z1Rw59A/640?wx_fmt=png&from=appmsg)
- > 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB51L3icv9H6t8TOEUvMKzmib2baeaWunDXCO24j6Dm4Aw35icHgkCYAHibZw/640?wx_fmt=png&from=appmsg)
- !pip install flash-attn git+https://github.com/huggingface/transformers.git  
- from transformers import AutoTokenizer, AutoModelForMaskedLM  
- model\_id = "answerdotai/ModernBERT-base"  
- tokenizer = AutoTokenizer.from\_pretrained(model\_id)  
- model = AutoModelForMaskedLM.from\_pretrained(model\_id)  
- text = "The capital of France is \[MASK\]."  
- inputs = tokenizer(text, return\_tensors="pt")  
- outputs = model(\*\*inputs)  
- \# To get predictions for the mask:  
- masked\_index = inputs\["input\_ids"\]\[0\].tolist().index(tokenizer.mask\_token\_id)  
- predicted\_token\_id = outputs.logits\[0, masked\_index\].argmax(axis=-1)  
- predicted\_token = tokenizer.decode(predicted\_token\_id)  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5YOnDIREEictP251iaibICkXjxiaHfCYYo1nibyOvkhWAIlCBX2maric8Unxw/640?wx_fmt=png&from=appmsg)
