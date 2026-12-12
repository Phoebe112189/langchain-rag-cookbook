# 删除报告：核心交换机和普通交换机对比.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/核心交换机和普通交换机对比.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/_clean_reports/report__doc__88c7ac1e.md

## 统计
- 原始行数: 236
- 正则后行数: 145
- 最终行数: 145
- 正则删除行数(估算): 23
- LLM二次删除行数: 0
- 最终删除行数(估算): 23
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZCRQmKz5iauvkWUfgHNrI5D2v4Vk2Oy73Icy9EwowrXr0cicichVYahhFNFxrp5ncMo3bnAh9jich2K7w/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZCRQmKz5iauvkWUfgHNrI5D2tFiauuicoibDqAZ08onJKpLJWNKSQ7ibibzLxKj2rqI68ZpWbRXx7ejiaanQ/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif)
- ![](https://mmbiz.qpic.cn/mmbiz_png/p7nzJgwSeoyCTziaE6rSsnLKRJr8EyPibicavrZqFia77WGpMLiakWslg81gKZp19W05CASib9Vv6yOyZSiaUWkACL2DA/640?wx_fmt=png)
- 用户希望SwitchA和SwitchB之间能够提供较大的链路带宽来使相同VLAN间互相通信。同时用户也希望能够提供一定的冗余度，保证数据传输和链路的可靠性。  
- 叠加的交换机之间通过两条环路连接起来。交换机的硬件负责将数据包在双环路上做负载均衡。环路在这里充当了这个大的逻辑交换机的背板的角色，在双环路都正常工作时，数据包在这台逻辑交换机上的传输率为32Gbps。  
- 当一个数据帧需要传输时，交换机的软件会进行计算看哪条环路更可用，然后数据帧会被送到该环路上。如果一条堆叠电缆出故障，故障两端的交换机都会侦测到该故 障，并将受影响的环路断开，而逻辑交换机仍然可以以单环的状态工作，此时的数据包通过率为16Gbps。交换机的堆叠采用菊花链方式，连接的方式参考下图。  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/LvZ5ibWjCFkznSUHMFep9WgodXcFXmYO3jjIzh7jicCG884jhdoiacpX8SBpja8kfxLCEEtmGKgYzXbdticsgIg2kg/640?wx_fmt=jpeg)
- 堆叠增加交换机端口与带宽的稳定性。  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/LvZ5ibWjCFkznSUHMFep9WgodXcFXmYO3rWNtHDzLXNib51xAYl6F3qcd2M4ibk7BR2XwfQmiboSxhwMTotvOL4kvw/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/LvZ5ibWjCFkznSUHMFep9WgodXcFXmYO34cl0RgRTrrZDJjbsIETSOg16vV5eMPPsbWwvegc5JSzWbULgRAB6Jg/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=png)
- **申明：**感谢原创作者的辛勤付出。本号转载的文章均会在文中注明，若遇到版权问题请联系我们处理！
- **推荐阅读**  
- 更多**架构师技术**相关知识请参考“**架构师技术全店资料打包汇总(全)**”电子书(**32本****技术资料打包汇总详情、目录和内容**请通过“**阅读原文**”获取)。  
- 现在下单“**架构师技术全店打包汇总(全)**”，后续可享**全店**内容更新“**免费**”赠阅，疫情活动期间价格仅**249**元(原总价**399**元)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=jpeg)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZCRQmKz5iauvkWUfgHNrI5D2v4Vk2Oy73Icy9EwowrXr0cicichVYahhFNFxrp5ncMo3bnAh9jich2K7w/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZCRQmKz5iauvkWUfgHNrI5D2tFiauuicoibDqAZ08onJKpLJWNKSQ7ibibzLxKj2rqI68ZpWbRXx7ejiaanQ/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif)
- ![](https://mmbiz.qpic.cn/mmbiz_png/p7nzJgwSeoyCTziaE6rSsnLKRJr8EyPibicavrZqFia77WGpMLiakWslg81gKZp19W05CASib9Vv6yOyZSiaUWkACL2DA/640?wx_fmt=png)
- 用户希望SwitchA和SwitchB之间能够提供较大的链路带宽来使相同VLAN间互相通信。同时用户也希望能够提供一定的冗余度，保证数据传输和链路的可靠性。  
- 叠加的交换机之间通过两条环路连接起来。交换机的硬件负责将数据包在双环路上做负载均衡。环路在这里充当了这个大的逻辑交换机的背板的角色，在双环路都正常工作时，数据包在这台逻辑交换机上的传输率为32Gbps。  
- 当一个数据帧需要传输时，交换机的软件会进行计算看哪条环路更可用，然后数据帧会被送到该环路上。如果一条堆叠电缆出故障，故障两端的交换机都会侦测到该故 障，并将受影响的环路断开，而逻辑交换机仍然可以以单环的状态工作，此时的数据包通过率为16Gbps。交换机的堆叠采用菊花链方式，连接的方式参考下图。  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/LvZ5ibWjCFkznSUHMFep9WgodXcFXmYO3jjIzh7jicCG884jhdoiacpX8SBpja8kfxLCEEtmGKgYzXbdticsgIg2kg/640?wx_fmt=jpeg)
- 堆叠增加交换机端口与带宽的稳定性。  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/LvZ5ibWjCFkznSUHMFep9WgodXcFXmYO3rWNtHDzLXNib51xAYl6F3qcd2M4ibk7BR2XwfQmiboSxhwMTotvOL4kvw/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/LvZ5ibWjCFkznSUHMFep9WgodXcFXmYO34cl0RgRTrrZDJjbsIETSOg16vV5eMPPsbWwvegc5JSzWbULgRAB6Jg/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=png)
- **申明：**感谢原创作者的辛勤付出。本号转载的文章均会在文中注明，若遇到版权问题请联系我们处理！
- **推荐阅读**  
- 更多**架构师技术**相关知识请参考“**架构师技术全店资料打包汇总(全)**”电子书(**32本****技术资料打包汇总详情、目录和内容**请通过“**阅读原文**”获取)。  
- 现在下单“**架构师技术全店打包汇总(全)**”，后续可享**全店**内容更新“**免费**”赠阅，疫情活动期间价格仅**249**元(原总价**399**元)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=jpeg)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif)
- [阅读原文](javascript:;)
