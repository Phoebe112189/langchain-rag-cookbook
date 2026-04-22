# 删除报告：一文通俗理解国产CPU指令集.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/一文通俗理解国产CPU指令集.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/_clean_reports/report__CPU__6d82f372.md

## 统计
- 原始行数: 188
- 正则后行数: 135
- 最终行数: 135
- 正则删除行数(估算): 26
- LLM二次删除行数: 0
- 最终删除行数(估算): 26
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZCibfw6CWiaCeO0UZGgd9dUsD68aYiawVGia0sjHbhZQSU56O2sSOX1u1ouXibiarMXJla3fLswY3sWksMA/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZDJE9LayQdQQ2xyjdyb2sL0FnuedFt12GgibDTBFcoV3icszKmGRVPHXoUy3fMmZDyNwwpFDpL8nklg/640?wx_fmt=png)
- **![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1)**
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZDJE9LayQdQQ2xyjdyb2sL0y1f69z6chIicUVYD2FpbZFZ9LeAQ4xzyicPzMr4l4Q6CQcyzshAAbzPw/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XgXUh6fQ1fziaPwkfGk7NeSibM1y7o2fyhyCkTYyrfK1kqjQDdsGnUr3SpLZZAypuXTPuZ0W1faSVLJrn5Z8ONaA/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XgXUh6fQ1fziaPwkfGk7NeSibM1y7o2fyhvslTQ8pM6Q7Cb6bwBxaYzqEFWteBKnynbHb42bARiaop8zPq0R5hLdw/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XgXUh6fQ1fziaPwkfGk7NeSibM1y7o2fyhra8NwojUofS7g8ibgaShSo4AqaZibpmKwg3pib65V96Guibj7HoKPtCuOw/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- 关于RISC-V深入知识，请参考文章“[RISC-V科普：理解开源ISA架构](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650733414&idx=1&sn=ca0cfb5a4a1fa44acafad783a35fc279&chksm=83e93d07b49eb411887d2be171c020493c55934f0d6922ba1a589a9f706d06ca0075a7907a8d&scene=21#wechat_redirect)”、“[玄铁RISC-V处理器入门及实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742328&idx=1&sn=626ba8b0e38b4b668855ff7dc0f1d561&chksm=83e8d859b49f514f14fc0502562ebe15e9a6476c4704713cfe816c822c50e9db04ab634a67d0&scene=21#wechat_redirect)”、“[开放指令集与开源芯片发展报告（RISC-V和MPIS）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728803&idx=1&sn=6ff5a8708c311da848fc3637a9076c0d&chksm=83e92f02b49ea6141e9b82d5bfd821a13c16c30ab2958c1b4646dc1a9e7f9d514c69a2dff868&scene=21#wechat_redirect)”、“[关于RISC-V和开源处理器误区解读](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728567&idx=1&sn=0845ea9373c0af118c1e452c74591f31&chksm=83e92e16b49ea7004c6e789e66e34bb5ca2971f3d5de08633b3bd6a3dddc0de73bf351a19fc4&scene=21#wechat_redirect)”、“[深度：RISC-V指令集架构和全球落地](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728067&idx=2&sn=3bf1a34adfbc1080bb2ed1d6d11a7352&chksm=83e920e2b49ea9f4e81992c5b8913d00d8333a10966c1ff1a8db1558a21746a24a8c3ed414d5&scene=21#wechat_redirect)”、“[深度：RISC-V技术和指令集架构](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728540&idx=2&sn=cb74fe5f6ccec6f04718c4245ebcf1c8&chksm=83e92e3db49ea72b71dec86af4402cc1cdb8612fb4bddcd846b989780736d34305bb10dfb638&scene=21#wechat_redirect)”和“[深度报告：RISC-V架构分析（50页PPT)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650727966&idx=1&sn=fe306c6601f1f3c577f707d619ce338f&chksm=83e9207fb49ea9698c6ea41a6a3e84eef4bad89178bbfa5b62ac6e6a0ba1b2a6bfe2d9d17ae6&scene=21#wechat_redirect)”。  
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/4cXGRO3yCxJNPelaADiaY0RnkzQTx2xR468wmadvk7P6ckiaDicibibuViaiaOENuL4gSOiatS0CBwBFPqz2wxqanBXLtg/640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1)
- **相关阅读：**
- [IA-64与x86-64处理器介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745279&idx=1&sn=93ee4ab4fa63e8dff89bc36fe72a0853&chksm=83e8efdeb49f66c8c447c97423b631d41cfb596389f870dcc60708ca9db5f59efdf304a61bc6&scene=21#wechat_redirect)  
- [从X86到ARM，跨越CPU架构鸿沟](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745252&idx=1&sn=7b6bf25a5a5bfe2fc705f89f44060699&chksm=83e8efc5b49f66d3d8e91018d473844378216ce70bfa2b1825d0ace4be904b8245037d040d77&scene=21#wechat_redirect)  
- [2023年服务器计算机CPU行业报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745237&idx=1&sn=eb307f474a6df8eaef1fd3dbf9f5d99d&chksm=83e8eff4b49f66e2101bac70d6046e388f36af596c39e679630181934cd8acb98f9663e42848&scene=21#wechat_redirect)  
- [2023年机架式服务器行业洞察](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744924&idx=1&sn=08116f9b46b9a83fef7a3937c258e901&chksm=83e8ee3db49f672b51a4137fc74d812b30631eb548871fb2592f20cea3b949862d50dd9fc85a&scene=21#wechat_redirect)  
- [ARM与x86：有何区别？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744890&idx=1&sn=16a070431e1b54ea72b58d2e9f99d90e&chksm=83e8ee5bb49f674db5f6a0c1ad2817c0c94ab7b844355a5af2c30f5abd634e14636864df6e56&scene=21#wechat_redirect)  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1)
- **申明：**感谢原创作者的辛勤付出。本号转载的文章均会在文中注明，若遇到版权问题请联系我们处理。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**41本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- 全店内容持续更新，现下单“****架构师技术全店资料打包汇总(全)****”一起发送“[服务器基础知识全解(终极版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741318&idx=1&sn=109db31f0a49f20170ec5744b9c7a67e&chksm=83e8dc27b49f5531df8627770d66f835cc62954228702fde80e0f1c82c02cf9175bf83efbd2d&scene=21#wechat_redirect)”和“[存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”pdf及ppt版本，后续可享**全店**内容更新“**免费**”赠阅，价格仅收**249**元(原总价**439**元)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=jpeg&wxfrom=5&wx_lazy=1&wx_co=1)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZCibfw6CWiaCeO0UZGgd9dUsD68aYiawVGia0sjHbhZQSU56O2sSOX1u1ouXibiarMXJla3fLswY3sWksMA/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZDJE9LayQdQQ2xyjdyb2sL0FnuedFt12GgibDTBFcoV3icszKmGRVPHXoUy3fMmZDyNwwpFDpL8nklg/640?wx_fmt=png)
- **![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1)**
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZDJE9LayQdQQ2xyjdyb2sL0y1f69z6chIicUVYD2FpbZFZ9LeAQ4xzyicPzMr4l4Q6CQcyzshAAbzPw/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XgXUh6fQ1fziaPwkfGk7NeSibM1y7o2fyhyCkTYyrfK1kqjQDdsGnUr3SpLZZAypuXTPuZ0W1faSVLJrn5Z8ONaA/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XgXUh6fQ1fziaPwkfGk7NeSibM1y7o2fyhvslTQ8pM6Q7Cb6bwBxaYzqEFWteBKnynbHb42bARiaop8zPq0R5hLdw/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XgXUh6fQ1fziaPwkfGk7NeSibM1y7o2fyhra8NwojUofS7g8ibgaShSo4AqaZibpmKwg3pib65V96Guibj7HoKPtCuOw/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- 关于RISC-V深入知识，请参考文章“[RISC-V科普：理解开源ISA架构](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650733414&idx=1&sn=ca0cfb5a4a1fa44acafad783a35fc279&chksm=83e93d07b49eb411887d2be171c020493c55934f0d6922ba1a589a9f706d06ca0075a7907a8d&scene=21#wechat_redirect)”、“[玄铁RISC-V处理器入门及实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742328&idx=1&sn=626ba8b0e38b4b668855ff7dc0f1d561&chksm=83e8d859b49f514f14fc0502562ebe15e9a6476c4704713cfe816c822c50e9db04ab634a67d0&scene=21#wechat_redirect)”、“[开放指令集与开源芯片发展报告（RISC-V和MPIS）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728803&idx=1&sn=6ff5a8708c311da848fc3637a9076c0d&chksm=83e92f02b49ea6141e9b82d5bfd821a13c16c30ab2958c1b4646dc1a9e7f9d514c69a2dff868&scene=21#wechat_redirect)”、“[关于RISC-V和开源处理器误区解读](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728567&idx=1&sn=0845ea9373c0af118c1e452c74591f31&chksm=83e92e16b49ea7004c6e789e66e34bb5ca2971f3d5de08633b3bd6a3dddc0de73bf351a19fc4&scene=21#wechat_redirect)”、“[深度：RISC-V指令集架构和全球落地](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728067&idx=2&sn=3bf1a34adfbc1080bb2ed1d6d11a7352&chksm=83e920e2b49ea9f4e81992c5b8913d00d8333a10966c1ff1a8db1558a21746a24a8c3ed414d5&scene=21#wechat_redirect)”、“[深度：RISC-V技术和指令集架构](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728540&idx=2&sn=cb74fe5f6ccec6f04718c4245ebcf1c8&chksm=83e92e3db49ea72b71dec86af4402cc1cdb8612fb4bddcd846b989780736d34305bb10dfb638&scene=21#wechat_redirect)”和“[深度报告：RISC-V架构分析（50页PPT)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650727966&idx=1&sn=fe306c6601f1f3c577f707d619ce338f&chksm=83e9207fb49ea9698c6ea41a6a3e84eef4bad89178bbfa5b62ac6e6a0ba1b2a6bfe2d9d17ae6&scene=21#wechat_redirect)”。  
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/4cXGRO3yCxJNPelaADiaY0RnkzQTx2xR468wmadvk7P6ckiaDicibibuViaiaOENuL4gSOiatS0CBwBFPqz2wxqanBXLtg/640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1)
- **相关阅读：**
- [IA-64与x86-64处理器介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745279&idx=1&sn=93ee4ab4fa63e8dff89bc36fe72a0853&chksm=83e8efdeb49f66c8c447c97423b631d41cfb596389f870dcc60708ca9db5f59efdf304a61bc6&scene=21#wechat_redirect)  
- [从X86到ARM，跨越CPU架构鸿沟](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745252&idx=1&sn=7b6bf25a5a5bfe2fc705f89f44060699&chksm=83e8efc5b49f66d3d8e91018d473844378216ce70bfa2b1825d0ace4be904b8245037d040d77&scene=21#wechat_redirect)  
- [2023年服务器计算机CPU行业报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745237&idx=1&sn=eb307f474a6df8eaef1fd3dbf9f5d99d&chksm=83e8eff4b49f66e2101bac70d6046e388f36af596c39e679630181934cd8acb98f9663e42848&scene=21#wechat_redirect)  
- [2023年机架式服务器行业洞察](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744924&idx=1&sn=08116f9b46b9a83fef7a3937c258e901&chksm=83e8ee3db49f672b51a4137fc74d812b30631eb548871fb2592f20cea3b949862d50dd9fc85a&scene=21#wechat_redirect)  
- [ARM与x86：有何区别？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744890&idx=1&sn=16a070431e1b54ea72b58d2e9f99d90e&chksm=83e8ee5bb49f674db5f6a0c1ad2817c0c94ab7b844355a5af2c30f5abd634e14636864df6e56&scene=21#wechat_redirect)  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1)
- **申明：**感谢原创作者的辛勤付出。本号转载的文章均会在文中注明，若遇到版权问题请联系我们处理。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**41本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- 全店内容持续更新，现下单“****架构师技术全店资料打包汇总(全)****”一起发送“[服务器基础知识全解(终极版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741318&idx=1&sn=109db31f0a49f20170ec5744b9c7a67e&chksm=83e8dc27b49f5531df8627770d66f835cc62954228702fde80e0f1c82c02cf9175bf83efbd2d&scene=21#wechat_redirect)”和“[存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”pdf及ppt版本，后续可享**全店**内容更新“**免费**”赠阅，价格仅收**249**元(原总价**439**元)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=jpeg&wxfrom=5&wx_lazy=1&wx_co=1)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1)
