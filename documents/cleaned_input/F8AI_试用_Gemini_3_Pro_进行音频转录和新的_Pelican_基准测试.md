---
eid: 8ab7d534c247
is_stale: false
matched_chains:
- asic:TPU
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:10'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLTwA5WtqdbogjibCTzFg7W3TVnTGvz905ouxTVIyvaO6YDAEBoUJu7shdXpCibnQbKWuticOdHYGQicQ/0?wx_fmt=jpeg)

试用 Gemini 3 Pro 进行音频转录和新的 Pelican 基准测试
======================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Simon Willison

谷歌发布了 Gemini 3 Pro。以下是Sundar Pichai、Demis Hassabis 和 Koray Kavukcuoglu 的公告（https://blog.google/products/gemini/gemini-3/）、Logan Kilpatrick 在开发者博客上的公告（https://blog.google/technology/developers/gemini-3-developers/）、Gemini 3 Pro 模型卡（https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf）以及他们撰写的其他 11 篇文章（https://blog.google/products/gemini/gemini-3-collection/）。这是一次重大发布！

我通过AI Studio提前体验了这个模型几天。最贴切的描述是，它是**Gemini 2.5的升级版，旨在与领先的竞争对手模型相媲美**。

Gemini 3 与 Gemini 2.5 具有相同的底层特性。知识截止时间相同（2025 年 1 月）。它接受 100 万个输入标记，最多可输出 64,000 个标记，并支持文本、图像、音频和视频等多模态输入。

#### 基准测试 

谷歌自己公布的数据（在模型卡片中，https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf）显示，它在大多数标准基准测试中，得分略高于 Claude 4.5 Sonnet 和 GPT-5.1。我一如既往地等待独立机构的验证，但我没有理由怀疑这些数据不准确。

![基准数据表，详见下文。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLTwA5WtqdbogjibCTzFg7W3PHA4TCozWWUaGns5ZLKYjwaiaQb8HUpTL3P79AJV3jjibHsiamgyrG7Sw/640?wx_fmt=jpeg&from=appmsg)

#### 定价 

就价格而言，它比 Gemini 2.5 略贵，但比 Claude Sonnet 4.5 便宜。以下是它与其他几款主流型号的比较：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLTwA5WtqdbogjibCTzFg7W3VUlheyibYRhbAWLnVI6JdexxkId07uROTorNaCbqMGKzgdvbbsuTKXA/640?wx_fmt=png&from=appmsg)

  

#### 尝试用它处理一张复杂的图像

上面那张基准测试的截图看起来很适合用来测试 Gemini 3 的多模态支持能力。我把那张图片的 URL 输入进去，让它生成图片的替代文本：

> `llm -m gemini-3-pro-preview -a https://static.simonwillison.net/static/2025/gemini-3-benchmarks.jpg 'Alt text for this image, include all figures and make them comprehensible to a screen reader user'`

以下是我收到的回复：

一份综合表格，对比了四种人工智能模型在各种性能基准测试中的表现。表格列包括：基准测试名称、描述、Gemini 3 Pro（蓝色高亮显示）、Gemini 2.5 Pro、Claude Sonnet 4.5 和 GPT-5.1。

**人类的最后考试（学术推理）**

*   不使用工具：Gemini 3 Pro 37.5%，Gemini 2.5 Pro 21.6%，Claude Sonnet 4.5 13.7%，GPT-5.1 26.5%。
*   搜索和代码执行：Gemini 3 Pro 45.8%（其他产品没有数据）。

**ARC-AGI-2（视觉推理谜题；ARC 奖项认证）**

*   Gemini 3 Pro 31.1%、Gemini 2.5 Pro 4.9%、Claude Sonnet 4.5 13.6%、GPT-5.1 17.6%。

**GPQA 钻石（科学知识；无需工具）**

*   Gemini 3 Pro 91.9%、Gemini 2.5 Pro 86.4%、克劳德Sonnet 4.5 83.4%、GPT-5.1 88.1%。

**AIME 2025（数学）**

*   不使用任何工具：Gemini 3 Pro 95.0%，Gemini 2.5 Pro 88.0%，Claude Sonnet 4.5 87.0%，GPT-5.1 94.0%。
*   代码执行：Gemini 3 Pro 100%，Claude Sonnet 4.5 100%。

**MathArena Apex（挑战性数学竞赛题）**

*   Gemini 3 Pro 23.4%、Gemini 2.5 Pro 0.5%、Claude Sonnet 4.5 1.6%、GPT-5.1 1.0%。

**MMMU-Pro（多模态理解和推理）**

*   Gemini 3 Pro 81.0%、Gemini 2.5 Pro 68.0%、克劳德Sonnet 4.5 68.0%、GPT-5.1 76.0%。

**ScreenSpot-Pro（屏幕理解）**

*   Gemini 3 Pro 72.7%、Gemini 2.5 Pro 11.4%、Claude Sonnet 4.5 36.2%、GPT-5.1 3.5%。

**CharXiv推理（复杂图表的信息综合）**

*   Gemini 3 Pro 81.4%、Gemini 2.5 Pro 69.6%、克劳德Sonnet 4.5 68.5%、GPT-5.1 69.5%。

**OmniDocBench 1.5（OCR；整体编辑距离，越低越好）**

*   Gemini 3 Pro 0.115、Gemini 2.5 Pro 0.145、克劳德Sonnet 4.5 0.145、GPT-5.1 0.147。

**视频-MMMU（从视频中获取知识）**

*   Gemini 3 Pro 87.6%、Gemini 2.5 Pro 83.6%、克劳德Sonnet 4.5 77.8%、GPT-5.1 80.4%。

**LiveCodeBench Pro（竞技编程题；Elo 评分，越高越好）**

*   Gemini 3 Pro 2,439；Gemini 2.5 Pro 1,775；克劳德Sonnet 4.5 1,418； GPT-5.1 2,243。

**Terminal-Bench 2.0（代理终端编码；Terminus-2 代理）**

*   Gemini 3 Pro 54.2%、Gemini 2.5 Pro 32.6%、Claude Sonnet 4.5 42.8%、GPT-5.1 47.6%。

**SWE-Bench 验证（代理编码；单次尝试）**

*   Gemini 3 Pro 76.2%、Gemini 2.5 Pro 59.6%、Claude Sonnet 4.5 77.2%、GPT-5.1 76.3%。

**t2-bench（代理工具使用）**

*   Gemini 3 Pro 85.4%、Gemini 2.5 Pro 54.9%、克劳德Sonnet 4.5 84.7%、GPT-5.1 80.2%。

**自动售货机-工作台 2（长期智能体任务；净值（平均值），越高越好）**

*   Gemini 3 Pro 5,478.16 美元；Gemini 2.5 Pro 573.64 美元；克劳德Sonnet 4.5 3,838.74 美元； GPT-5.1 1,473.43 美元。

**FACTS 基准测试套件（包含内部基准测试、参数基准测试、MM 基准测试和搜索检索基准测试）**

*   Gemini 3 Pro 70.5%、Gemini 2.5 Pro 63.4%、克劳德Sonnet 4.5 50.4%、GPT-5.1 50.8%。

**SimpleQA 已验证（参数知识）**

*   Gemini 3 Pro 72.1%、Gemini 2.5 Pro 54.5%、Claude Sonnet 4.5 29.3%、GPT-5.1 34.9%。

**MMMLU（多语言问答）**

*   Gemini 3 Pro 91.8%、Gemini 2.5 Pro 89.5%、克劳德Sonnet 4.5 89.1%、GPT-5.1 91.0%。

**全球PIQA（跨越100种语言和文化的常识推理）**

*   Gemini 3 Pro 93.4%、Gemini 2.5 Pro 91.5%、克劳德Sonnet 4.5 90.1%、GPT-5.1 90.9%。

**MRCR v2（8针）（长上下文性能）**

*   128k（平均值）：Gemini 3 Pro 77.0%，Gemini 2.5 Pro 58.0%，Claude Sonnet 4.5 47.1%，GPT-5.1 61.6%。
*   1M（点对点）：Gemini 3 Pro 26.3%，Gemini 2.5 Pro 16.4%，Claude Sonnet 4.5（不支持），GPT-5.1（不支持）。

  

我没有逐行检查，但粗略抽查了一下，我觉得应该是准确的。

该提示需要 1,105 个输入令牌和 3,901 个输出令牌，成本为5.6824 美分。

我运行了以下后续提示：

> `llm -c 'Convert to JSON'`

您可以在这里查看完整输出，输出内容如下所示：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLTwA5WtqdbogjibCTzFg7W3Cec8wCjBa0Rp7ZQicNmnxJoLsWTsA7HoJRHvQBRsXSXQKdksiaV0j18g/640?wx_fmt=png&from=appmsg)

####   

#### 分析一次市议会会议

为了用音频文件进行测试，我从视频“半月湾市议会会议——2025年11月4日”中（https://www.youtube.com/watch?v=qgJ7x7R6gy0）提取了3小时33分钟的音频。我之前是`yt-dlp`这样获取音频的：

yt-dlp -x --audio-format m4a ' https://www.youtube.com/watch?v=qgJ7x7R6gy0 '

这样我就得到了一个 74M 的 m4a 文件，我用 Gemini 3 Pro 处理了一下，步骤如下：

`llm -m gemini-3-pro-preview -a /tmp/HMBCC\ 11⧸4⧸25\ -\ Half\ Moon\ Bay\ City\ Council\ Meeting\ -\ November\ 4,\ 2025\ \[qgJ7x7R6gy0\].m4a 'Output a Markdown transcript of this meeting. Include speaker names and timestamps. Start with an outline of the key meeting sections, each with a title and summary and timestamp and list of participating names. Note in bold if anyone raised their voices, interrupted each other or had disagreements. Then follow with the full transcript.'`

结果失败，并显示“遇到内部错误”的消息，所以我使用以下命令将文件缩小到更易于管理的 38MB `ffmpeg`：

ffmpeg -i " /private/tmp/HMB.m4a " -ac 1 -ar 22050 -c:a aac -b:a 24k " /private/tmp/HMB\_compressed.m4a "

`--attachment-type`然后我又运行了一遍，这次不知为何必须这样：

`llm -m gemini-3-pro-preview --attachment-type /tmp/HMB_compressed.m4a 'audio/aac' 'Output a Markdown transcript of this meeting. Include speaker names and timestamps. Start with an outline of the key meeting sections, each with a title and summary and timestamp and list of participating names. Note in bold if anyone raised their voices, interrupted each other or had disagreements. Then follow with the full transcript.'`

这次成功了！完整的输出结果在这里，但开头是这样的：

以下是半月湾市议会会议的文字记录。

#### 会议大纲

**1\. 会议开始、最新情况汇报和公众论坛**

*   **摘要：**布朗斯通市长宣布会议开始。市政经理奇德斯特报告称，闭门会议没有需要报告的事项。会议宣布了有关粮食安全志愿者和排灯节庆祝活动的事项。在公众论坛环节，市议员彭罗斯（以市民身份发言）警告不要搞独裁。市民们就租赁协议、市中心维护、当地音乐活动和无家可归者援助统计数据等问题发表了意见。
*   **时间戳：** 00:00:00—00:13:25
*   **参与者：**布朗斯通市长、马修·奇德斯特、艾尔玛·阿科斯塔、黛博拉·彭罗斯、詹妮弗·摩尔、桑迪·维拉、华金·希门尼斯、安妮塔·里斯。

**2\. 同意日历**

*   **摘要：**理事会批准了上次会议纪要和一项授权海马牧场许可协议的决议。理事会成员约翰逊更正了关于会议纪要中弃权票的拉取请求。
*   **时间戳：** 00:13:25—00:15:15
*   **参与者：**市长布朗斯通、市议员约翰逊、市议员彭罗斯、副市长鲁迪克、市议员纳根加斯特。

**3\. 条例引言：商业活力（第9A项）**

*   **摘要：**工作人员提出一项新条例，旨在解决商铺门面疏于维护和空置的问题，并制定维护和展示标准。议员们讨论了执法机制、橱窗清洁标准，以及制定客观指导文件以避免主观执法的必要性。
*   **时间戳：** 00:15:15—00:30:45
*   **参与者：** Karen Decker、市议员 Johnson、市议员 Nagengast、副市长 Ruddick、市议员 Penrose。

**4\. 条例引言：建筑标准与电气化（第9B项）**

*   **摘要：**工作人员介绍了2025年建筑规范的更新内容。其中一项重大变更是根据第九巡回法院的裁决（_加州餐饮协会诉伯克利市案_），废除了该市的全电气化建筑要求。**公众发言人迈克·费雷拉对“未经选举产生的州政府机构”强迫市政府修改其法令表示强烈不满和反对。**
*   **时间戳：** 00:30:45—00:45:00
*   **参与者：** Ben Corrales、Keith Weiner、Joaquin Jimenez、Jeremy Levine、Mike Ferreira、市议员 Penrose、副市长 Ruddick。

**5\. 住房要素更新与采纳（第9C项）**

*   **摘要：**工作人员提交了住房要素草案第五稿，其中指出州住房和社区发展部（HCD）要求修改附属住宅单元（ADU）的分配比例，并就“D提案”的增长上限进行投票表决。**议员鲁迪克和彭罗斯对州政府要求举行投票表决的规定持强烈反对意见。**公众发言者就“D提案”的可执行性展开辩论。**迈克·费雷拉打破了僵局，强烈表达了对HCD干预地方法律的不满。**市议会投票通过了该要素，但删除了有关举行投票表决的条款。
*   **时间戳：** 00:45:00—01:05:00
*   **参与者：** Leslie（工作人员）、Joaquin Jimenez、Jeremy Levine、Mike Ferreira、市议员 Penrose、副市长 Ruddick、市议员 Johnson。

* * *

#### 文字稿

**布朗斯通市长**\[00:00:00\] 各位晚上好，欢迎参加11月4日半月湾市议会会议。提醒各位，我们提供现场和Zoom线上西班牙语口译服务。

**维克多·埃尔南德斯（翻译）** \[00:00:35\] 谢谢市长先生、市议会、所有市政工作人员、以及各位市民。_\[已提供关于如何在Zoom和会议室中使用同声传译频道的西班牙语说明。\]_非常感谢。

这段文字记录的前两行已经说明了有趣的事情：Gemini 3 Pro 没有包含西班牙语说明的原文，而是将其概括为“\[关于在 Zoom 和会议室中访问同声传译频道的西班牙语说明。\]”。

我没有逐一核对整个3小时33分钟的会议记录，但已确认时间戳对不上。会议记录的结尾如下：

> **布朗斯通市长**\[01:04:00\] 会议结束。祝大家晚安。

实际上，这件事发生在3点31分5秒，市长说：

> 好的。感谢各位公众的参与。感谢工作人员。感谢各位议员。会议到此结束。祝大家晚安。

我对时间戳感到失望，因为时间戳不匹配使得跳转到正确的位置并确认摘要记录是否准确反映了所说内容变得更加困难。

这需要 320,087 个输入代币和 7,870 个输出代币，总成本为1.42 美元。

#### 以及鹈鹕的新基准

Gemini 3 Pro 引入了“思考级别”的新概念，可以设置为低或高（默认为高）。我分别在低和高级别下测试了我经典的“生成鹈鹕骑自行车的 SVG”提示。

这里是低位——Gemini决定添加一顶俏皮的小帽子（SVG 中附有注释`<!-- Hat (Optional Fun Detail) -->`）：

![鹈鹕戴着一顶蓝色的帽子。它的喙画得很好。自行车有点不太对劲，但总体来说很不错。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLTwA5WtqdbogjibCTzFg7W3VwrVSqwA7YzNiceuAJuIib77sUjia2iaL9lS4ByUzx0OVy2gDfGuQXBCoA/640?wx_fmt=png&from=appmsg)

还有，这只鹈鹕真棒！这只鹈鹕的造型非常精美，而且它的自行车车架形状也至少是正确的：

![鹈鹕没戴帽子。它的喙画得很好。自行车画得准确又精致。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLTwA5WtqdbogjibCTzFg7W3Cicogl6YqicC2ZSUhzhI5UG2A5cYgWtjhXydpYWIwuk1GZgGypCnoC4A/640?wx_fmt=png&from=appmsg)

说实话，我的 Pelican 基准测试程序感觉有点太基础了。所以我决定升级它。这是基准测试程序的 v2 版本，我计划以后都用这个版本：

`Generate an SVG of a California brown pelican riding a bicycle. The bicycle must have spokes and a correctly shaped bicycle frame. The pelican must have its characteristic large pouch, and there should be a clear indication of feathers. The pelican must be clearly pedaling the bicycle. The image should show the full breeding plumage of the California brown pelican.`

作为参考，这是我最近拍摄的一张加州褐鹈鹕的照片（可惜它没有自行车）：

![一只美丽的加州棕鹈鹕栖息在水边的岩石上。它的头部略带黄色，喉咙附近有一块红点。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLTwA5WtqdbogjibCTzFg7W3urAtMaadcr4lIeBxjmW70GfHEfsiaS89Bia9HSicAn7NFQhH9tK9stQZg/640?wx_fmt=jpeg&from=appmsg)

以下是 Gemini 3 Pro对这一新提示的高层次思考尝试：

![它显然是一只鹈鹕。它具备所有要求的特征。不过，它的造型有点抽象。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLTwA5WtqdbogjibCTzFg7W3iccTFUXSlEWuicsh4t7sUfA8UROm6JDjXD4DMchTV8vKL6V6sWl2YXOw/640?wx_fmt=png&from=appmsg)

为了更清楚地说明问题，这里是针对 GPT-5.1 的相同提示——它生成了这个矮胖的小家伙：

![这只鹈鹕体型圆滚滚的，它的身体几乎完全盖住了自行车。它有一种傻乎乎的魅力。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLTwA5WtqdbogjibCTzFg7W3MQcsasLpuaw4TKVxWK8e9Vc8Xwicn1ElGug3XIR5ZWJlL0e9Pg3vg0A/640?wx_fmt=png&from=appmsg)

还有克劳德的Sonnet 4.5，这首诗的成绩就没那么好了：

![哎呀。虽然所有需要的部件都齐全，但是自行车有点不对劲，鹈鹕的摆放位置也很别扭。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLTwA5WtqdbogjibCTzFg7W3lQ55uXE7tP6ql4ljaiab1zRntMUKAQufJSSCGr0p4GwvaPla3dslf1Q/640?wx_fmt=png&from=appmsg)

似乎没有哪个模型注意到一个关键细节：加州棕鹈鹕实际上并不是棕色的。