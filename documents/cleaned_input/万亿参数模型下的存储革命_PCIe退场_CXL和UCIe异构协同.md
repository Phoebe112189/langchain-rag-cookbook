---
eid: 814e03310edac516a05bbd935391292ef257f749
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: []
---
万亿参数模型下的存储革命：PCIe退场，CXL和UCIe异构协同


数据中心4件套（存储、网络、SSD、服务器）全解系列PPT和PDF姊妹篇已全部发布。请通过“架构师技术全店资料打包汇总(全)”获取（之前购买过的读者，从打包链接或微店留言免费获取）。

——以下正文——

当 GPT-4 的 1.8 万亿参数让存储带宽需求呈指数级飙升，当 Meta 的万卡 A100 集群因 PCIe 瓶颈导致训练效率骤降 58%，AI 存储系统正站在从 “PCIe 主导” 到 “异构互连” 的历史性转折点。

经过对现有的人工智能系统的公开资料的分析难就，我们对 AI应用系统细分为八个阶段，划分如下：

1. 数据摄取：原始语料→对象存储；

2. 预处理：Tokenizer、Filter、Shuffle，输出 MDS/Parquet；

3. 训练：前向+反向+梯度同步；

4\. Checkpoint：周期性保存；

5. 微调：LoRA/QLoRA/RLHF；

6. 推理：Token 生成；

7. 边缘服务：城市级 CDN 节点缓存；

8. 终端离线：手机/PC 本地运行。
