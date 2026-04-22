---
eid: 57658eb8f8d0
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:08'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLft8nKEG3ViciaXRTrcCvzhJ1pN0tVcF1LAJ8ZicVbjRfM5QwsicgIBxGdLJktn5RNaYxS8A19yiapkUg/0?wx_fmt=jpeg)

Python 地图
=========

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

PyPi 是 Python 软件基金会的软件包存储库，包含超过 50 万个开源项目。由于我每天都会使用其中的许多项目，因此有必要更好地了解这组软件包并表示赞赏。索引网站提供了很好的搜索和过滤功能，这在寻找特定内容时非常有用。不过在这里，我们想一次查看每个软件包，构建一个可视化效果，甚至可能发现一些很酷的新软件包。

为了可视化该集合，我们需要找出它的结构。幸运的是，PyPi 提供了一个不错的 JSON API（例如，请参阅此处的 numpy 条目），更幸运的是， BigQuery上有一个副本，这样我们就不必用超过 600,000 个请求来打扰可怜的 PyPi 服务器了。

执行一次 SQL 查询后，我们得到了一个包含所有所需元数据的 .jsonl。那么我们想要什么元数据呢？由于我们想要揭示数据集的内部结构，因此我们将重点放在开源的定义特征上，并查看每个包的依赖关系。这给出了一个自然的有向图拓扑。这一次，依赖地狱实际上是有帮助的！

对于交互式图表来说，50 万个节点已经很多了 - 这是一个很好的动机，让我们更仔细地查看数据。与所有大型数据集一样，BigQuery 镜像也很混乱，包含许多不那么经典的 Python 包，如“the-sims-freeplay-hack”、“cda-shuju-fenxishi-202209-202302”和其他附属包。这些似乎已被 PyPi 检测并删除，因为它们没有包网站。为了得到一个合理大小的数据集，我们过滤了一些重要列不为空的包。这让我们的数据降到了 100000 左右，所以我们有点随意地过滤了具有超过 2 个依赖项的包（并让它们告诉我们它们所依赖的包），以获得一个较小的测试数据集。我们使用所有依赖项，包括实验、开发和测试依赖项。

图形布局是一个经典的计算机科学问题，我们可以使用专为此类任务设计的便捷软件，例如Gephi。这让我们可以使用我们选择的算法，在尝试了几种算法之后，我发现默认的Force Atlas 2（迭代弹簧能量最小化）效果最好。这是意料之中的！（如果您还没有喜欢力导向图形布局，Daniel Spielman 的精彩演讲将说服您喜欢它。）

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLft8nKEG3ViciaXRTrcCvzhJlMkrN0j2QTBUDichkLX7t1SyP3w2e9PAYoMBySesrkZWVSwUbNUxS2w/640?wx_fmt=png&from=appmsg)

我原本以为结果会是一个以最常见的软件包为中心的非常紧密的云，几乎没有聚类。这或多或少就是这种情况 - 两个维度不足以捕捉高度连通图的邻域。平均度数为 4.97。但这并不是全部。

我们获得了依赖于同一组软件包的软件包集群。有些是无害的：例如，仅依赖于 numpy 是一件非常好的事情，事实上我希望这个集群更大。然而，另一个集群只包含依赖于“peppercorn”、“check-manifest”和“coverage”的软件包。在那里，我们找到了名为“among-us-always-imposter-hack”的软件包。我想，通过了之前的筛选，干得好！这些是从名为pqc的模板 python 包中复制而来的，并且未初始化就上传了。那些名字明显是垃圾的包被删除了，但有些奇怪的包仍然存在。自 2019 年 5 月上传以来，一个名为“python-smshub-org”变体的 10 个软件包的子集群一直在那里。据我所知，目前没有在线软件包包含恶意代码，但我觉得这是一个概念证明，即图形绘制可以发现异常。太棒了！

一些组织生成了大量 Python 包。例如，一家名为 Triton 的企业软件杂项公司推出了 300 多个以他们的名字命名的包。它们都依赖于同一个基础包，因此在可视化时会紧密相连。也许最大的一家是另一家企业软件公司 Odoo，其主包有 3000 多个子包。类似的分组包括一家名为 Airbyte 的数据管道公司（有 320 个包）、Objective C 桥 PyObjC（有 167 个包）和内容管理系统 Plone。一个名为 aiobotocore 的企业 API 客户端显然只为其类型使用了 421 个包。

基于能量的布局还可以找到可识别的语义邻域。有些我更了解，例如 numpy 以北，scikit-learn、seaborn 和 tensorflow 都在这里。其他的我不太了解，比如密码学周围的区域。这已经是一种很好的展示一些软件包的方式，但我非常确定这只是触及了这个数据集的表面。一些进一步的步骤将是很好地可视化递归依赖树，提高性能，并添加搜索。

https://fi-le.net/pypi/

https://github.com/lennart-finke/pypi-map