---
eid: 182192f8d822
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:Jensen Huang
- core:黄仁勋
- storage:SK Hynix
- storage:海力士
- storage:Samsung
- storage:三星
- packaging:TSMC
- packaging:台积电
- packaging:ASE
- asic:TPU
priority: 8
research_type: T2
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:52'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1eibScYjcUf7XzVQmC0TbyICFm0Nk48MfLejxrx1aevm6UduG8MG0KDPGde2MzXXgm7pZ4gwxzEAKzQ/0?wx_fmt=jpeg)

OpenAI奥特曼采访中英文版
===============

原创 Nico Nico [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

#### 很多公众号中已经发过翻译的版本中，但星球中有星友私信想看下原始的英文版。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eibScYjcUf7XzVQmC0TbyICF6DoLiakgrfsTwDr7I2JRY7YSoIUSCcFIBLV4AoFO1ZpS9mTmhib0pQiaw/640?wx_fmt=png&from=appmsg)

#### OpenAI’s Unifying Vision OpenAI 的统一愿景

**We only have 30 minutes, I worry that if I attempted to read out all the deals and announcement OpenAI’s made over the last month, that would take up the entire time and I actually am not sure that I’m exaggerating. So to save us all some time, what is the grand unifying theory of all these announcements ranging from what you announced at DevDay to these infrastructure deals? Is there a one sentence or one paragraph answer that captures it all? 我们只有 30 分钟，我担心如果我试图读出 OpenAI 过去一个月宣布的所有交易和公告，那可能会占用全部时间，实际上我不确定我是不是夸张了。为了节省大家的时间，所有这些公告——从你在 DevDay 上宣布的内容到这些基础设施交易——有没有一个总的统一理论？有没有一句话或一段话能概括这一切？**

**SA:** Yeah, we’re trying to build very capable AI, AGI, superintelligence, whatever it’s called these days, and then be able to deploy it in a way that really benefits people and they can use it for all sorts of things and that requires quite a bit on the infrastructure side, also on the product side, obviously on the research side. That’s the one thing we’re trying to do. SA：是的，我们正在努力构建非常强大的人工智能、通用人工智能、超级智能，不管现在怎么称呼，然后能够以真正惠及人们的方式部署它，让人们可以用它做各种事情，这在基础设施方面需要相当多的工作，产品方面也需要，当然还有研究方面。这就是我们正在努力做的事情。

**I posited today on Stratechery my own version of this unifying theory. You’re positioning yourself to be the Windows of AI — and I’m the sort of analyst where that’s a compliment, not derogatory — where on one hand you provide the user interface or at least the API for all end-user interaction both in the consumer space and the enterprise, and on the other hand you’re sort of the target customer for this massive infrastructure build out. It’s sort of like all the OEMs and the processors back in the day, does that seem right to you? 我今天在 Stratechery 上提出了我自己版本的这个统一理论。你正将自己定位为 AI 的 Windows——而我这个分析师认为这是一种赞美，而非贬低——你一方面提供用户界面，或者至少是所有终端用户交互的 API，无论是在消费者领域还是企业领域，另一方面你又是这场庞大基础设施建设的主要目标客户。这有点像当年所有的原始设备制造商（OEM）和处理器厂商，你觉得这样说对吗？**

**SA:** I always struggle with the historical analogies because I always get caught up on where there’s differences that I really care about or whatever. SA：我总是难以接受历史类比，因为我总是会关注那些我真正关心的差异或者其他方面的不同。

The way that I think of it is that most people will want to have one AI service, and that needs to be useful to them across their whole life. And so you’ll use ChatGPT, but you’ll want it to be integrated with other services and so you need to have other apps inside of ChatGPT. We need to have an API business, because you will want to be able to sign in with OpenAI into some service that someone else has built, and you’ll want the kind of continuity of experience and you’ll want it to still know you and have your stuff and know what to share and what not to share. So we want to build this AI helper for people and that’s going to have to — there’s a few pieces that have to fit into that. 我认为大多数人会希望拥有一个 AI 服务，这个服务需要在他们的整个生活中都能为他们提供帮助。所以你会使用 ChatGPT，但你会希望它能与其他服务集成，因此你需要在 ChatGPT 中加入其他应用程序。我们需要有一个 API 业务，因为你会希望能够用 OpenAI 的账号登录到别人开发的某个服务中，你会希望体验的连续性，仍然希望它能记住你、保存你的内容，知道哪些信息可以分享，哪些不可以分享。所以我们想为人们打造这个 AI 助手，而这需要几个方面的配合。

And then on the infrastructure side, this is where I’m spending most of my time now, it’s brutally difficult to have enough infrastructure in place to serve the demand we are seeing and it’s fun, it’s been an interesting new challenge for me, but there’s a lot that has to go into that. 在基础设施方面，这也是我目前花费最多时间的地方，满足我们所看到的需求，建立足够的基础设施是非常困难的，这很残酷，也是一项有趣的新挑战，但这其中需要考虑的因素很多。

And then on the research side, I’ve never been more optimistic than I feel right now about where our research is going and that’s why we’re trying to make such big bets to get the product infrastructure ready. 在研究方面，我从未像现在这样对我们的研究方向感到如此乐观，这也是为什么我们要做出如此大的投入，准备好产品基础设施。

**Yeah, that’s a great framing for the three themes that I want to get to. 是的，这为我想要讨论的三个主题提供了一个很好的框架。**

#### Infrastructure Deals 基础设施交易

**We’ll talk about the infrastructure first. How does it feel to know that you can announce a deal and increase your partner’s market cap by 20% or more? This is truly the Midas Touch for anyone that gets to release a press release with OpenAI in it. 我们先谈谈基础设施。知道你可以宣布一项交易，并使合作伙伴的市值增加 20%或更多，这感觉如何？这对任何能发布带有 OpenAI 的新闻稿的人来说，简直就是点金术。**

**SA:** So strange. This is a very new phenomenon and I think somehow we got — I don’t think it’ll last that long, I think it’s a little silly, but we somehow have to adjust to — three years ago we were like a research lab, three years ago ChatGPT had not launched and we didn’t have to think about impacts we have on markets and it’s kind of a quick adjustment for us in the recent months, but it’s very strange. SA：太奇怪了。这是一种非常新颖的现象，我觉得我们以某种方式——我不认为它会持续太久，我觉得有点荒谬，但我们不得不适应——三年前我们还像一个研究实验室，三年前 ChatGPT 还没有推出，我们也不用考虑对市场的影响，而最近几个月我们经历了一个快速的调整，但这确实非常奇怪。

**If people want exposure to the AI build out — don’t call it a bubble, we’re use another “B” word — do they basically need exposure to you? That seems to be the flip side, but in the context of if you’re going to be this unifying layer, people have an AI that’s with them and you’re going to touch and influence everything from infrastructure to apps, then aren’t you the bubble, and by bubble I mean it complimentary, but that also actually cuts both ways. 如果人们想要了解 AI 的建设进展——不要叫它泡沫，我们用另一个“B”字——他们基本上需要接触到你吗？这似乎是另一面，但在你将成为这个统一层的背景下，人们拥有与你相关的 AI，你将触及并影响从基础设施到应用程序的所有方面，那么你难道不是那个泡沫吗？我指的泡沫是互补的，但这也实际上是双刃剑。**

**SA:** We have a lot of very big, well-funded, very competent competitors. I don’t think this one will be a winner-take-all market or even close to it. SA：我们有许多非常大、资金充裕、非常有能力的竞争对手。我不认为这是一个赢家通吃的市场，甚至都不接近。

**Do you think it’s going to be winner-take-all maybe though on the consumer side? 你认为在消费者方面，这会是一个赢家通吃的局面吗？**

**SA:** I would bet not, I mean obviously it would be nice for us to get a lot of the market share, but I would bet not. We’re certainly going to try to build a very heavily used product that adds a lot of value to a lot of people, and we’ve got ambitious plans there, but I think you will see AI — my favorite analogy for AI, my favorite historical analogy is the transistor, I think we talked about this once before, but I think it will just kind of seep everywhere into every consumer product and every enterprise product too. SA：我猜不会，我的意思是，显然我们获得大量市场份额会很好，但我猜不会。我们肯定会努力打造一个被广泛使用、为许多人带来巨大价值的产品，我们在这方面有雄心壮志，但我认为你会看到人工智能——我对人工智能最喜欢的比喻，我最喜欢的历史比喻是晶体管，我想我们之前谈过这个，但我认为它会像晶体管一样，逐渐渗透到每一个消费产品和企业产品中。

**To the extent these dynamics are true, is actually the worst thing you can do is to not spend as much money as you can or as much money as people are willing to give you? 在这些动态如果属实的情况下，实际上最糟糕的事情就是不花尽可能多的钱，或者不花人们愿意给你的钱。**

**SA:** I don’t know if it’s the worst thing you could do, we’ve been trying to explain this to the world for a while, but I think the world did not take us literally or seriously on this point until recently. We are going to spend a lot on infrastructure, we are going to make a bet, the company scale bet that this is the right time to do it. Given where we are with the research, with our business, with the product, what we see happening and is it the right decision or not? We will find out, but it is the decision we’re going to make. SA：我不知道这是不是你能做的最糟糕的事情，我们一直在试图向世界解释这一点，但我认为直到最近，世界才没有字面上或认真地对待我们。我们将投入大量资金在基础设施上，我们会做出一个赌注，公司规模的赌注，认为现在是采取行动的正确时机。考虑到我们在研究、业务和产品方面的现状，以及我们所看到的趋势，这是否是正确的决定？我们会去验证，但这是我们要做的决定。

**Yeah. Byrne Hobart wrote a book recently, Boom, that expanded on Carlota Perez’s bubble investment dynamics, and I think his important addition was this idea that you need a lot of simultaneous parallel investments and developments, which bubbles make happen at the same time. Is that a burden you feel that you need to force? It’s not just that stuff needs to happen at the same time, it literally can’t happen sequentially over time? 是的。 Byrne Hobart 最近写了一本书，名为《Boom》，扩展了卡洛塔·佩雷斯关于泡沫投资动态的理论，我认为他的重要补充是这个观点：你需要大量同时进行的投资和开发，而泡沫正是让这些事情同时发生的原因。这是不是一种你觉得必须强制推动的负担？不仅仅是这些事情需要同时发生，它们实际上不可能按时间顺序逐步进行？**

**SA:** Yeah. You have to make the electrons, you have to build all of the physical infrastructure, you have to get the power equipment and all of the — everything that’s outside the data hall. You have to get the chip fab capacity on the racks built, you have to have the consumer demand be there and the business to pay for it. It’s a lot of stuff all at once. SA：是的。你必须制造电子元件，建立所有的物理基础设施，获取电力设备，以及所有在数据中心之外的东西。你还得确保芯片制造厂的产能到位，消费者需求存在，商业也愿意为此买单。这些事情都得同时做好。

**Yeah. What do you think about chips? You just announced this deal with AMD. Did Jensen Huang know that Nvidia is going to become an indirect investor in AMD? (laughing) 是的。你怎么看芯片这块？你刚刚宣布了和 AMD 的合作协议。黄仁勋知道英伟达会成为 AMD 的间接投资者吗？（笑）**

**SA:** I don’t know. SA：我不知道。

**Well, with this, the problem with this is both Nvidia and AMD are sourced at the same place, so there’s another solitary entity in the value chain, which is TSMC. Do you see a need and responsibility/opportunity to expand the market there as well? Is this something where when it comes to the question of Intel— 这个问题在于，英伟达和 AMD 都来自同一个供应链，所以价值链中还有另一家孤立的实体——台积电。你是否看到有必要和责任去拓展这个市场？在涉及英特尔的问题上，这是否也是一个机会？**

**SA:** I would like TSMC to just build more capacity. SA：我希望台积电能增加产能。

**What did you think I was asking, about multi-chip suppliers? 你以为我在问关于多芯片供应商的事情吗？**

**SA:** Do I see a need to get TSMC to expand their rate of investment in more capacity? SA：我是否认为有必要让台积电加快投资扩展产能的步伐？

**Got it. 明白了。**

#### The Investor Mindset 投资者心态

**These deals are worth an astronomical amount of money, I think a trillion dollars was what the Financial Times just calculated. Who do you expect to pay for it? Is this a matter of what these deals are about, you guaranteeing you’ll buy the output of it and you need these companies to invest? 这些交易价值天文数字，我记得《金融时报》刚刚计算过，大约是一万亿美元。你预计谁来为此买单？这是否取决于这些交易的内容，你保证会购买其产出，因此需要这些公司进行投资？**

**SA:** Yeah, I expect OpenAI revenue to pay for it. SA：是的，我预计 OpenAI 的收入会支付这些费用。

**But in the meantime, these companies are going to have take on debt presumably. Do you see yourself almost as a financial guarantor who’s helping them secure better interest rates? You say, “Look, there’s a guaranteed purchase agreement, this is going to be used”. 但与此同时，这些公司可能不得不承担债务。你是否将自己几乎看作是一个金融担保人，帮助他们获得更好的利率？你会说：“看，这里有一份有保障的购买协议，这将被用到”。**

**SA:** Yes, but we will help with financing. We are working on plans to be able to help with the financing these companies need at this kind of scale ahead of revenue. We have some interesting ideas there, so we’ll try to sort that out. SA：是的，但我们会协助融资。我们正在制定计划，能够在收入尚未到来之前，帮助这些公司以这种规模进行融资。我们有一些有趣的想法，所以会努力解决这个问题。

**You were long thought of as one of the all time great money raisers in Silicon Valley. Did you appreciate the extent to which that skill was going to come to bear in this space? 你曾被长期认为是硅谷最伟大的融资高手之一。你是否意识到这项技能在这个领域会发挥如此大的作用？**

**SA:** There were all of these things early on in my career that I learned, I won’t even say got good at, but got decent, okay at, that I kind of didn’t think would be such good prep for having to run OpenAI later that have turned out to be super helpful. SA：我职业生涯早期学到的那些东西，我甚至不会说是变得擅长，而是变得还算可以、还算不错的东西，实际上没有想到会成为后来运营 OpenAI 的极大准备，但事实证明这些都非常有帮助。

**Is that top of the list? 那是榜单的第一位吗？**

**SA:** It’s one of them for sure. SA：它当然是其中之一。

**What else is on the list? I’m actually curious about that. 还有什么在榜单上？我其实挺好奇的。**

**SA:** Well, first of all, I think if I got to do the thing I was naturally good at, I would be an investor, not an operator. I am extremely ill-equipped in many ways to have to run a big company, but I have the training as an investor and the framing of really understanding how to think about capital allocation in a world where you can have these crazy exponentials, where you’ve seen the magic a bunch of times and how you pick projects and people and how to think about allocating capital in a world like this. SA：首先，我认为如果我能做我天生擅长的事情，我会成为一名投资者，而不是运营者。我在很多方面都极不适合管理一家大公司，但我有作为投资者的培训，以及真正理解如何在这个可以出现疯狂指数增长的世界中进行资本配置的思维框架，你已经多次见过这种魔力，知道如何挑选项目和人，以及在这样的世界中如何思考资本的分配。

There’s some sense in which OpenAI is betting on a series of startups, but they’re all internal or maybe sometimes they’re products, like the Sora thing. That was unusual, I wouldn’t have thought that was good training for running a company. In fact, I would’ve thought it was probably bad, but it has turned out to be useful. I can do a whole episode on all of the things here, but that’s another example. 在某种意义上，OpenAI 正在押注一系列的初创公司，但它们都是内部项目，或者有时候是产品，比如 Sora 这个。这很不寻常，我本来不会认为这对经营一家公司是个好训练。实际上，我会觉得这可能是坏的，但事实证明它变得很有用。我可以就这里的所有事情做一整集讨论，但那是另一个例子。

**Yeah, I think that’s actually quite interesting. One of the things is to understand the dynamics of infinite upside versus capped downside, that makes a ton of sense. But in that context, what are things, if anything, to the point that actually you should spend as much money as you can get your hands on. Are there things that you do say no to or that are not the right thing to do? 是的，我觉得这实际上非常有趣。理解无限潜力与有限风险的动态，这是非常有意义的。但在这个背景下，有没有一些事情，或者说是否有一些事情，实际上你应该用尽可能多的资金去做？是否有一些你会说不，或者不适合去做的事情？**

**SA:** A lot. So that’s the thing that’s different than doing a lot of early stage startup investing, there are dozens of product ideas that I would like to say yes to, there are dozens of new things that we could go do, and we try to do a very small number of them and that’s a little sad, but I think it’s just important to do the things that we think will matter most really well. SA：很多事情。这和早期创业投资不同，那里有数十个我想说“是”的产品想法，有数十个新项目我们可以去做，我们试图只做少数几个，这有点遗憾，但我认为最重要的是专注于那些我们认为最重要的事情，做到最好。

**I’m curious about hardware in this regard. You did a sit down with Jony Ive yesterday, and this is very exciting, the potential entrant of a new hardware maker. 我对硬件方面很感兴趣。你昨天和 Jony Ive 进行了会谈，这非常令人兴奋，因为有可能会有一家新的硬件制造商加入。**

**I guess the question I have is if ChatGPT or OpenAI or whatever is going to be your friend everywhere, that needs to work across devices, it needs to be not limited to whatever device you make. Did that enter your thought process, a concern that you might get anchored on your own hardware or scare off other potential partners? 我想问的问题是，如果 ChatGPT 或 OpenAI 或其他什么要成为你随时随地的朋友，那就需要能够在各种设备上运行，不能仅限于你自己制造的设备。这会不会让你担心自己会被自己的硬件所束缚，或者吓跑其他潜在的合作伙伴？**

**SA:** It has to work everywhere. It needs to work in browsers and on everyone’s mobile phone and all that. Clearly, it has to do that as do other things. I don’t know, I’m like a real device nerd and I always have wanted to make— SA：它必须能够在任何地方运行。它需要能在浏览器里、在每个人的手机上等等显然都要做到这一点，其他东西也一样。我不知道，我就是个真正的设备迷，我一直都想做——

**I know, but this is the siren call, is everyone’s a device nerd and then they get their device and they get a little distracted from, “Actually no, we need to be everywhere”. There’s another very large company in the Valley who may have been trying to poach some of your researchers that I think can get stuck in this trap. 我知道，但这就是诱惑所在，每个人都是设备迷，然后他们有了自己的设备，就会有点分心，忘了“其实我们需要无处不在”。硅谷还有另一家非常大的公司，可能一直在挖你们的研究人员，我觉得他们也可能会陷入这个陷阱。**

**SA:** Let me have one crack at this one, you’ve got to have a little fun. SA：让我试试这个，你得稍微放点乐趣进去。

No, I think we have the chance to do something really extraordinary, it won’t obviously replace other devices and we have to work across all of them, but the quality of thinking on what new hardware can be has been so… 不，我认为我们有机会做一些真正非凡的事情，显然这不会取代其他设备，我们必须在所有设备上都进行工作，但关于新硬件能带来什么的思考质量已经变得……

**Stagnant. 停滞不前。**

**SA:** Everyone has, yeah, stagnant is a good word for it, everyone has the same few ideas. They’re all trying them, it’s all like — the iPhone I think is the greatest piece of consumer hardware ever made and so I get why we’re in the gravity well, but I think AI, it certainly illustrates the possibility of new things. SA：每个人都是这样，是的，停滞不前是个不错的词，大家都在想同样的几个点子。他们都在尝试，我觉得——iPhone 是有史以来最伟大的消费硬件，所以我理解我们为什么会陷入引力井，但我认为人工智能，确实展示了新事物的可能性。

**One of the surprising deals, just to get in the weeds a little bit, was with Samsung and SK hynix. Obviously memory is a massive constraint as far as building out these chips in the future, is this sort of tied into the AMD deal? That’s one of the questions people had, “Where is AMD going to get memory for these chips?”, or are you still a building your own chip? 其中一个令人惊讶的交易，稍微深入一点，是与三星和 SK 海力士的合作。显然，存储器在未来芯片的建设中是一个巨大的限制，这是否与 AMD 的交易有关？这是人们关心的问题之一，“AMD 会从哪里获得这些芯片的存储器？”或者你们还在自己研发芯片？**

**SA:** Give us a few months and it’ll all make sense and we’ll be able to talk about the whole — we are not as crazy as it seems. There is a plan. SA：给我们几个月时间，一切都会变得清楚，我们也能谈论整个——我们并不像看起来那么疯狂。我们有一个计划。

**I think it all makes sense, to be honest, which kind of scares me about this interview. I feel like there’s actually quite a bit of coherency to what you’re doing even though it’s sort of all over the place. 老实说，我觉得这一切都很有道理，这让我对这次采访感到有点害怕。我觉得你们所做的事情实际上相当有连贯性，虽然看起来有点杂乱。**

**SA:** Why is that scary? Isn’t that better than the alternatives? SA：为什么那会令人害怕？这不是比其他选择更好吗？

**Well, no, because I think there’s maybe a confirmation bias risk. I’m talking to you and I’m like, I feel like I’ve gotten more clarity about you. I think I was probably wrong to complain about you having the API, even though you always run into capacity constraints, and that’s always one of my things that sort of bums me out is like, “Well, if you focused all your capacity on XYZ, you’d be in better shape”. 不，没有，因为我觉得可能存在确认偏差的风险。我在和你交流时，感觉我对你有了更多的了解。我觉得我之前可能错怪你拥有 API，虽然你总是遇到容量限制，但这一直是让我有点失望的事情，比如说，“如果你把所有的容量都集中在 XYZ 上，你的情况会更好”。**

**SA:** We’re getting a lot more capacity! SA：我们正在增加更多的容量！

**Yeah. Well to your point, the capacity is going to come. It’s almost like, wait, it’s like complaining about processors are not being fast enough — it’s going to get faster, the capacity is going to be there and I have more appreciation for the, “Hey, why not try to be everywhere, do everything?”. When you have the opportunity, that opportunity comes along once in a lifetime. 是的。正如你所说，容量会到来的。这就像抱怨处理器不够快——它会变得更快，容量也会到位，我对“为什么不试试无所不在，做所有事情？”有了更多的理解。当机会来临时，那是千载难逢的。**

**SA:** So first of all, I do feel like this is a once in a lifetime opportunity for all of us and well take the run at it. SA：首先，我确实觉得这是我们所有人一生仅有的机会，我们会全力以赴。

**This is the ultimate YOLO, YOLO AI, maybe that should be the name of a new article. 这是终极的 YOLO，YOLO AI，也许这应该成为一篇新文章的标题。**

**SA:** But I think we have a vision, which I kind of talked about, and if you look at everything we do through that vision, when we are done with this new set of deals and get to explain here’s where we’re going and why, I think it will all make sense. People may say it’s too ambitious, it’s too risky, whatever. But at least why we’re doing the stack that we’re doing of stuff I think will make sense. SA：但我认为我们有一个愿景，我之前也谈过这个愿景，如果你用这个愿景来看待我们所做的一切，当我们完成这一系列新交易并能够在这里解释我们的方向和原因时，我认为一切都会变得合理。有人可能会说这太雄心勃勃，太冒险，无论如何。但至少我们为什么要构建这一系列的技术堆栈，我认为会变得合理。

#### Apps in ChatGPT ChatGPT 中的应用

**So you’ve talked in the past, including with me, about how ChatGPT was a surprise. You actually I think referenced that just a few minutes ago. Just looking back, and I think I asked you some variation of this question before, but I’ve been dwelling on it more recently. When did it go from surprise to, “This is a thing”, to, “Actually, this is very leverageable”, because we have all this demand, we can actually, as an example, the API is good, the identity is good, people can sign in with ChatGPT and get their memory, all those things there. But just this week it’s like, “Actually, why don’t the app developers just put their apps in ChatGPT?”. Instead of building weird integrations and stuff that always falls through the cracks, it’ll just be all in one place, that’s where people will be. When did it become clear that you had the power to make that happen? 所以你过去曾经和我谈过，包括我也提到过，ChatGPT 是一个惊喜。你实际上我觉得刚才也提到过这一点。回头看，我想我之前也问过你类似的问题，但我最近一直在思考这个问题。它什么时候从“令人惊讶”变成了“这是一件事”，再到“实际上，这非常具有杠杆作用”，因为我们有这么多的需求，我们实际上可以，比如说，API 很好，身份验证也很好，人们可以用 ChatGPT 登录并获取他们的记忆，所有这些都在里面。但就在这周，它变成了“实际上，为什么应用开发者不直接把他们的应用放在 ChatGPT 里？”而不是构建奇怪的集成和总是会漏掉的东西，这一切都可以集中在一个地方，人们会在那里。当时你意识到你有能力实现这一切，变得清晰了吗？**

**SA:** There were two surprises. One was that — well, I thought ChatGPT was going to do well, but not as well as it did. So one was that ChatGPT did extraordinarily well quickly. SA：有两个惊喜。一个是——我原本以为 ChatGPT 会表现不错，但没有想到会这么好。也就是说，ChatGPT 表现得异常出色，且速度之快。

The second surprise was that very big tech companies that I think of as fairly competent on the whole, for whatever reason, kind of misstepped in the period after that and it let us build up some leverage before people got their acts together. 第二个惊喜是，我认为整体上相当有能力的大型科技公司出于某种原因，在那段时间里出现了失误，这让我们在他们收拾好状态之前积累了一些优势。

But then after those two surprises, the strategy that we wrote down that we have been executing for the two-and-a-half years since those surprises happened has kind of gone exactly like we thought it was going to. I mean, it takes a while, you’ve got to do it step-by-plodding-step, but we’ve been thinking about this infrastructure buildup for a long time. We’ve been thinking about apps and ChatGPT and how we’re going to unify the API and the consumer business for a long time, so that part’s all kind of gone like we thought. 但在这两个惊喜之后，我们制定的策略——自那两次意外发生以来，我们已经执行了两年半——基本上完全按照我们的预期发展。我的意思是，这需要时间，你得一步一个脚印地去做，但我们一直在考虑这个基础设施的建设。我们一直在思考应用程序、ChatGPT，以及如何统一 API 和面向消费者的业务，所以那部分都基本上按我们预想的那样发展。

**When you make the comment about other tech companies, I think at the beginning most people would think of Google. I think Google’s gotten their act together to a decent extent, was the actual company Meta? 当你提到其他科技公司时，我认为一开始大多数人会想到谷歌。我认为谷歌已经在一定程度上振作起来，真正的公司是 Meta 吗？**

**SA:** Well, I don’t want to name specific companies here. SA：嗯，我不想在这里点名具体的公司。

**I thought you said you wanted to have fun! I just brought that in just for you. 我以为你说过你想要玩得开心！我特意为你带来了这个。**

**SA:** Google’s doing incredible work right now, but clearly they didn’t in that first period of time where ChatGPT got to market. SA：谷歌现在做得非常出色，但很明显，在 ChatGPT 刚上市的那段时间里，他们并没有做到。

**Yep. In the long run, for ChatGPT specifically, is consumer or enterprise a larger market? And have you been surprised at how deeply ChatGPT seems to be penetrating enterprise? 没错。从长远来看，特别是对于 ChatGPT 来说，消费者市场还是企业市场更大？你是否对 ChatGPT 在企业中的渗透程度感到惊讶？**

**SA:** There are some differences, but it’s, to go back to Google, it’s not like you use Google at home and a different company at work. SA：有一些差异，但回到谷歌的例子，不像是在家用和工作用用不同的公司。

**Yeah, that’s a great analogy. 是的，这是一个很好的比喻。**

**SA:** Enterprise needs different security stuff, different access to data. Maybe in the consumer world you care more about how good is healthcare and in the enterprise world you care more about how good it is at writing code or legal documents or whatever. But I think they’re going to converge more than people think, and you’ll have the AI tool you use. SA：企业需要不同的安全措施，不同的数据访问方式。也许在消费者领域，你更关心医疗保健的质量；而在企业领域，你更关心它在写代码、法律文件或其他方面的能力。但我认为它们会比人们想象的更趋于融合，你会拥有你使用的 AI 工具。

**Yeah, I think Google is the perfect analogy, there’s really no difference, you just use Google for everything. It’s at work, on your work computer, it’s at home. No employer is blocking access to Google and they can have Bing as the default, but everyone’s still going to google.com. 是的，我认为谷歌是一个完美的比喻，实际上没有区别，你在任何地方都在用谷歌。无论是在工作中、在你的工作电脑上，还是在家里。没有雇主会阻止你访问谷歌，他们可以将必应设为默认搜索引擎，但大家仍然会访问 google.com。**

**So what about for OpenAI as a whole? And this goes back to the API business, or do you think about the API as new companies, new startups building on it or this being an enterprise offering? Or is this the place where there’s still a real role for say Microsoft and Azure and things along those lines? 那么，关于 OpenAI 整体呢？这又回到了 API 业务，还是你把 API 看作是由新公司、新创业公司在其基础上构建的，还是作为一种企业级的产品？还是说这里仍然有微软、Azure 等的真正角色？**

**SA:** Again, I think of it as we’re trying to build this one AI service that is helpful to you everywhere, and I don’t think of it as like ChatGPT Enterprise versus the API. I think it’s like, you’ll think about you have this relationship with this AI thing, sometimes you use it inside of ChatGPT, it’s doing a bunch of stuff for you. Sometimes you’re using Codex in your terminal, sometimes you’re using an API in some other service. SA：我仍然认为，我们试图打造的是一个在任何地方都能帮到你的 AI 服务，我不把它看作是 ChatGPT 企业版与 API 的对立。我觉得，就像你会与你的这个 AI 建立一种关系，有时候你在 ChatGPT 里用它，它会帮你完成很多事情。有时候你在终端里用 Codex，有时候你在其他服务中用 API。

But I think in a couple of years it’ll look like, “Okay, I have this entity that is doing useful work for me across all of these different services”, and I’m glad there’s an API and I’m glad there’s ChatGPT and I’m glad there’s my new device and everything else, but you’ll feel like you just have this one relationship with this entity that’s helping you. 但我认为，几年后，这会变成“好吧，我有这样一个实体，它在所有这些不同的服务中为我做有用的工作”，我很高兴有 API，也很高兴有 ChatGPT，还有我新的设备和其他一切，但你会觉得你只和这个实体有一种关系，它在帮助你。

**You had a great list of partners on stage with the apps in ChatGPT, you’ve taken a few swings at this. I’ve been, I think, enthusiastic about all of them, more, I think in part because I can see the overall vision. You had the connector or I can’t remember what the first one was, plugins or something, and then you had GPTs. 你在台上展示了一个很棒的合作伙伴名单，配合 ChatGPT 中的应用，你也尝试了几次。我一直对它们都很热衷，我觉得部分原因是我能看到整体的愿景。你有那个连接器，或者我记不清第一个是什么，是插件还是别的什么，然后你还有 GPTs。**

**SA:** ChatGPT plugins, that didn’t work. GPTs actually did work, GPTs get a surprising amount of usage, but inside a company or someone for their own workflows or whatever. But hopefully this works better and if it doesn’t, we’ll keep trying. SA：ChatGPT 插件，那个没用。实际上 GPTs 确实起作用，GPTs 的使用量令人惊讶，但主要是在公司内部或某个人的工作流程中，或者其他用途。但希望这次能做得更好，如果不行，我们会继续尝试。

**Well, with these apps in there, is there a sense on your side it’s like, just to go back to the, “We have all this usage, it’s going to be better if I can just use Zillow in the app”? This idea of going somewhere else and Zillow says, “Oh, I’d rather them be in our app, we spent so much time on it”, do you feel you have the power to dictate, “For the user, it’s a better experience and because the users are here, if you’re not there, someone else will be” — and you’re sort of able to, dictate sounds bad, but if it’s a better user experience, that’s better for everyone else? 那么，考虑到这些应用在里面，你是否觉得，回到“我们有这么多的使用量，如果我能在应用中直接使用 Zillow 会更好”这个想法？也就是说，用户去别的地方，Zillow 说：“哦，我更希望他们在我们的应用里，我们花了那么多时间在上面”，你是否觉得你有能力决定，“为了用户，这样做会带来更好的体验，因为用户在这里，如果你不在，别人就会在”——你可以这样说，虽然“决定”这个词听起来不好，但如果这是为了更好的用户体验，那对其他人来说也是更好的？**

**SA:** No. Here’s another place that I think my early career training was useful. There was a version of this we could have done where it was a better user experience, but terrible for the partners. SA：不。这里还有一个我早期职业训练派上用场的地方。有一种情况是，我们可以做得更好，但对合作伙伴来说却非常糟糕。

**What would that look like? 那会是什么样子？**

**SA:** Well, I mean, on that Zillow example, what if you just said like, “Hey, ChatGPT, find me all of the houses that meet these things”, and we said we’re going to control the UI. SA：嗯，我的意思是，以那个 Zillow 的例子来说，如果你只说，“嘿，ChatGPT，帮我找出所有符合这些条件的房子”，而我们说我们要控制界面。

**Oh, right. So there’s no even a presentation layer of the Zillow app, you’re just getting the results. 哦，对，所以甚至没有 Zillow 应用的展示层，你只是得到结果。**

**SA:** Yeah, yeah. But I felt really strongly that when we do this, it’s something that the whole ecosystem benefits from, and specifically that new startups can rocket into existence because of it. So we did this in a way where you very much have the relationship with the other site. You’re calling them by name, we’re suggesting them by name, they’re taking over the UI, they’re linking their account. So I think there was something we could have done that was maybe slightly more user-friendly, but not good for the other companies, and I really didn’t want us to do that. SA：对，对。但我非常坚信，当我们这样做时，整个生态系统都会受益，特别是新创业公司可以因此迅速崛起。所以我们采用了一种方式，你与另一个网站的关系非常紧密。你用名字呼叫他们，我们用名字推荐他们，他们接管界面，链接他们的账户。所以我觉得我们本可以做得更用户友好一些，但那样对其他公司不利，我真的不想那样做。

#### Instant Checkout 即时结账

**Yeah. I think one thing that’s interesting about Instant Checkout, there was some, speaking of analogies, there was discussion when you launched that about how some of the social networks have abandoned in-app checkout just because it didn’t convert as well, the e-commerce sellers want them on their site. Is that a matter of, that’s almost like a bit of incumbent overhang, they have certain things that work and you feel you can do it better, you’re providing so much value to the long tail that’ll be worth it and if you’re going to prioritize who offers Instant Checkout, assuming everything else is the same, you’re not going to be biased in your results, then folks have no choice but to get on board? 是的。我认为关于 Instant Checkout，有一件事挺有趣的，借用一些类比，当你推出这个功能时，有人讨论过一些社交网络放弃了应用内结账，原因是转化率不如预期，电商卖家希望他们在自己的网站上实现。是不是这几乎是一种既得利益的牵制，他们有一些行之有效的方法，而你觉得自己可以做得更好，你为长尾市场提供了如此多的价值，值得去做；如果你要优先考虑谁提供 Instant Checkout，假设其他条件都一样，你的结果不会偏向某一方，那么人们别无选择，只能加入进来？**

**SA:** Two things there. One, I don’t know why the other sites have abandoned instant checkout, because I think it is one of these things that is just like, as long as you let the merchant have the direct relationship with the consumer, which we do, I think it’s just better, that one’s just better for everyone, it’s a better user experience, it’s better for merchants. That one, maybe we will learn some lesson that everybody else learned and we’re just wrong about this, but that one seems really good. SA：这里有两点。第一，我不知道为什么其他网站放弃了即时结账功能，因为我认为只要你让商家与消费者保持直接关系——我们就是这么做的——这其实是件好事，这对所有人来说都更好，用户体验更佳，对商家也更有利。也许我们会从别人那里学到一些教训，发现自己错了，但这项功能看起来真的很不错。

On the second part of the question. I was going to say, if we ever start doing anything that is not our best effort to get the user the best answer we can give them to their question, trust in ChatGPT, which is extremely high on the whole, would fall precipitously. So we have such an incentive not to do that. 关于问题的第二部分。我本来想说，如果我们开始做任何不是尽最大努力为用户提供最佳答案的事情，ChatGPT 的信任度——整体上非常高——将会急剧下降。所以我们有很大的动力不去那样做。

There is a reason people love ChatGPT in a way that they don’t love other large tech companies’ products and I think it is, even when ChatGPT screws up, hallucinates, whatever, you know it’s trying to help you, you know your incentives are aligned. 人们喜欢 ChatGPT 的原因，是其他大型科技公司的产品所不具备的。我认为即使 ChatGPT 出错、产生幻觉什么的，你也知道它是在帮你，你知道我们的利益是一致的。

**Yeah. I think what occurs to me, I’m extremely excited about this, I love anything long tail related. My business is long tail in many respects, and one of the reasons I was always a big Meta defender is because I think the value they provide, the long tail, is huge. It lets merchants find customers, show them products they never would’ve known they wanted otherwise. One of my surprises about moving back to America, I thought Instagram’s ads were good, now they’re \*really\* good, it’s actually unbelievable how much stuff I’ve just bought for the house and things like that. 是的。我觉得让我感到非常兴奋的是，我非常喜欢与长尾相关的任何事物。我的业务在很多方面都是长尾的，这也是我一直非常支持 Meta 的原因之一，因为我认为他们在长尾领域提供的价值非常巨大。它让商家能够找到客户，向他们展示那些他们原本根本不知道自己会想要的产品。我回到美国后感到很惊讶的一点是，我原以为 Instagram 的广告已经很不错了，现在真的非常棒，简直难以置信我为家里买了多少东西之类的。**

**It feels like ChatGPT provides the inverse — it lets consumers with a vague idea of what they want actually hone in on specific products that they didn’t know existed, and the way I think about this is, because you want to be trusted 100%, you’re not going to take anything really from those transactions. If I find a customer and they really want me to go to the website to transact, you’re going to be fine with that. Tech companies throw off a lot of consumer surplus, that’s fine. Where you can monetize is if it’s a product, to your point, that’s available on 10 retailers, well, if you’re a retailer that uses it to Instant Checkout and ChatGPT gets a little bit of that, then they’re the ones that are prioritized. I mean, that’s the way I’m thinking what you’re doing. 这感觉像是 ChatGPT 提供了相反的作用——它让对自己想要什么模糊概念的消费者，实际上能够聚焦于一些他们之前不知道存在的具体产品。我认为，这是因为你希望获得 100%的信任，你不会从这些交易中真正获利。如果我找到一个客户，他们真的希望我去网站进行交易，你也会接受。科技公司会带来大量的消费者剩余，这没问题。你可以变现的地方在于，如果这是一个在 10 个零售商都能买到的产品，正如你所说，如果你是一个使用它进行即时结账的零售商，而 ChatGPT 能从中获得一点分成，那么他们才是被优先考虑的。我的意思是，这就是我对你所做事情的理解。**

**SA:** First of all, on the Instagram ads point, that was actually the thing that made me think, okay, maybe ads don’t always suck. I love Instagram ads, they’ve added value to me, I found stuff I never would’ve found, I bought a bunch of stuff, I actively like Instagram ads. I think there’s many things I respect about Meta, but getting that so right was a surprisingly cool thing for me. Other than that, I viewed ads on the Internet as sort of like a tax. SA：首先，关于 Instagram 广告的那点，其实让我开始思考，也许广告并不总是糟糕的。我喜欢 Instagram 广告，它们为我带来了价值，我发现了我从未发现的东西，买了很多东西，我实际上很喜欢 Instagram 广告。我对 Meta 有很多尊重的地方，但能把这点做得如此出色，对我来说是件令人惊喜的事情。除此之外，我一直把网络上的广告看作是一种税。

**Well, I think that’s the problem is I think search is mostly a tax. Usually the organic results will have what you want, and then I’m going to buy ads to be on top. I’ve always defended Meta, I’m like, I think actually this is the ad model we should be happy about. 嗯，我认为问题在于我觉得搜索基本上是一种税。通常，自然搜索结果会有你想要的内容，然后我会投放广告以确保自己排名靠前。我一直支持 Meta，我觉得实际上这是我们应该感到满意的广告模式。**

**SA:** I agree with that. SA：我同意这个观点。

**So how do you think about your possibilities with business in that context? 那么，在这种情况下，你如何看待你在商业方面的可能性？**

**SA:** I mean, again, I believe there probably is some cool ad product we can do that is a net win to the user and a sort of positive to our relationship with the user. I don’t know what it is yet, I’m not like, “Here is our ad model” already. SA：我的意思是，我相信可能有一些很酷的广告产品，我们可以做出既对用户有益，又能改善我们与用户关系的净收益的产品。我还不知道具体是什么，我还没有说，“这就是我们的广告模型”。

**But affiliate seems like a clear win, it’s not like you have to worry about cannibalizing your ad business. 但联盟似乎是一个明显的胜利，并不需要担心会蚕食你的广告业务。**

**SA:** Yeah. That seems like a clear win. SA：是的。这似乎是一个明显的胜利。

#### Sora

**To go back to the ChatGPT surprise angle, in your post you, meaning OpenAI broadly, I’m not sure who wrote it, you expressed much more confidence about Sora being a hit and I sort of pooh-poohed that, I was totally wrong, I totally missed that. But do you feel like you actually have a repeatable hit creation mechanism in place? 回到关于 ChatGPT 惊喜的角度，在你的帖子中，也就是广义上的 OpenAI，我不确定是谁写的，你表达了对 Sora 会成为大热的信心要高得多，而我则有点不以为然，我完全错了，我完全错过了这个机会。但你觉得你们实际上是否已经建立了一个可重复的热门创造机制？**

**SA:** First of all, the teams here are super talented and the best way to have a repeatable hit creation is to have really talented people that are going to do the work and do great research and build good products around it. SA：首先，这里的团队都非常有才华，想要实现可重复的热门创造，最好的方式就是拥有真正有才华的人，他们会做出出色的研究，并围绕它们打造优质的产品。

But second, Fidji Simo joined us recently and she is an incredible leader, and she’s incredible at a lot of things, product only one of them, but exceptional at product. I’m both a little sad or nostalgic or whatever to be handing over all the product stuff, but I got a lot of other things I’ve got to go do, so it’s fine. But having someone who is so much better than me thinking about the hit after hit after hit she will deliver, I’m very excited for that. 但第二，Fidji Simo 最近加入了我们，她是一位了不起的领导者，她在很多方面都非常出色，产品只是其中之一，但在产品方面尤为卓越。我对把所有产品相关的事情交给她感到既有点难过或怀旧，也无所谓，因为我还有很多其他事情要去做，所以没关系。但有一个比我更擅长思考连续成功的“爆款”的人，我感到非常兴奋。

**So you mentioned the brand halo bit about people trusting ChatGPT, I think that’s such a huge deal. If ChatGPT messes up, it’s like, “It’s okay, you’re trying my little friend”. How important is that in this hit production mechanism? You launched Sora, people assume it’s going to be cool, they’re going to give it a chance, they’re going to forgive any shortcomings. You have competitors that are maybe at a very different boat in that regard. 你提到了品牌光环，关于人们信任 ChatGPT，我觉得这真的是一件大事。如果 ChatGPT 出错了，人们会说，“没关系，你是我的小朋友，正在努力呢”。在这种热门产品机制中，这有多重要？你推出了 Sora，人们会认为它很酷，会给它一个机会，会原谅它的不足。而你的竞争对手在这方面可能处于完全不同的境地。**

**SA:** I don’t think — I think it’s just a good product, I think we understood the key, I think we got the key dynamics right there. OpenAI is not a very well-known brand, ChatGPT is an extremely well-known brand, but the fact that the Sora logo is the same shape as the ChatGPT logo, probably everybody missed and slid by. SA：我不这么认为——我觉得这只是一个好产品，我觉得我们理解了关键，我觉得我们抓住了关键的动态。OpenAI 不是一个非常知名的品牌，ChatGPT 是一个非常知名的品牌，但 Sora 的标志和 ChatGPT 的标志形状相同这件事，可能大家都没注意到，直接忽略了。

**I missed that, didn’t notice. 我没注意到，没发现。**

**SA:** Probably not that many people outside of the tech bubble, hopefully some of them know. But no, I think that one, we just got the dynamics right and so it spread because people thought it was cool. We’re not going to launch a ton of — when we make a device, I think people will buy it because it’s cool, not because of the brand halo, but I’m sure it helps us a little bit. SA：可能技术圈外的人不多知道，希望有些人知道。但不，我觉得我们就是抓住了动态，所以它传播开来是因为人们觉得它很酷。我们不会推出大量产品——当我们做设备时，我觉得人们会因为它很酷而买，而不是因为品牌光环，但我相信这对我们有一点帮助。

**Did you give any consideration to putting Sora in ChatGPT, or was it always clear it was going to be a different app? 你有没有考虑过把 Sora 加入到 ChatGPT 中，还是说一开始就很清楚它会是一个不同的应用？**

**SA:** We did think about it, but it’s such a different frame of mind. ChatGPT is such an intensely personal and private thing for people. SA：我们确实考虑过，但那是完全不同的思维模式。对人们来说，ChatGPT 是如此私密和个人的事情。

**To add in sort of social characteristics, and that would be like- 为了加入一些社交特性，那会像是——**

**SA:** I think it would’ve felt like, “Oh, should I still be telling this about my deepest problems?”. SA：我觉得那会让人觉得，“我还应该继续告诉它我最深层次的问题吗？”。

**Right. Does Sora massively accelerate the need to monetize more quickly? I mean, I can’t imagine how much it costs to do. Is it the answer to the problem it created, like a much better ad potential there? 好的。Sora 是否大大加快了更快实现盈利的需求？我的意思是，我无法想象这需要花费多少成本。它是否是对其所带来问题的解决方案，比如在广告潜力方面有更大的提升？**

**SA:** So this is another thing that’s interesting that you learn as things go. I’m not sure that, I mean, there’s probably some good ad model for Sora, I can think of a lot of cool ideas off the top of my head. But there’s so much usage where people are just making funny memes to send to their three friends and that there is no ad model that can support the cost of that kind of a world. So there will have to be like, I think, people are just going to have to pay for generations in some cases. SA：所以这是另一个随着事情发展你会学到的有趣的点。我不确定，我的意思是，可能确实有一些不错的广告模型适用于 Sora，我可以马上想到很多很酷的点子。但有如此多的使用场景，人们只是制作搞笑的表情包发给他们的三个朋友，没有任何广告模型能支持那样的世界的成本。所以我认为，可能必须有人为某些生成内容付费。

**If we’ve been serially undervaluing — you have talked about, people in AI talk about, “AI is going to help people be more creative”, and it sounds like the boilerplate that you throw out to justify what you want to do along the way, but maybe that’s actually true. I feel like that’s one of my takeaways from Sora is, I wrote actually when DALL-E came out about this unbundling of having an idea and substantiation of the idea, and fitting that into broader framework of the printing press and oral to reading, and all those sorts of things. And I feel like, despite the fact I wrote that, I under-appreciated that. Did you realize that was the case all along? 如果我们一直在被低估——你曾谈到，人工智能领域的人也在谈，“AI 将帮助人们变得更有创造力”，这听起来像是你用来为自己所做的事情辩护的套话，但也许这实际上是真的。我觉得，从 Sora 中我得到的一个启示是，我其实在 DALL-E 推出时写过关于拥有一个想法和验证这个想法的拆解，以及将其融入更广泛的框架，比如印刷术和口述到阅读的演变等等。尽管我写了这些，但我觉得我低估了它。你一直都意识到这是事实吗？**

**SA:** Again, another good training from the startup investing days. There is so much latent creative expression demand in the world that if you give people tools that help them do that a little bit better — maybe it’s really hard to make a great TikTok video the old fashioned way or to do whatever, but if you give people tools that let them go quickly from idea to creative output, that hits at some very deep human need and I’ve seen it work again and again and again. SA：再次感谢创业投资时期的宝贵经验。这个世界上潜藏着如此多的创造性表达需求，如果你能提供一些工具，帮助人们更好地实现这一点——也许用传统方式制作一个精彩的 TikTok 视频真的很难，或者做其他事情，但如果你能提供让人们快速从想法到创意输出的工具，这就触及了人类非常深层次的需求，我见证了这种效果一次又一次。

**Is that a human need that exists independently of sharing with other people? Sometimes you just want to create to create. 这是一个独立于与他人分享而存在的人类需求吗？有时候你只是想单纯地创造。**

**SA:** Sometimes you do. But people like looking at other people’s art and people that make art like showing it to other people. So there is something about the collective appreciation or something like that. You like to create for other people. SA：有时候是的。但人们喜欢欣赏他人的艺术，喜欢展示自己的作品给别人看。所以这其中有一种集体欣赏的感觉，或者类似的东西。你喜欢为他人创造。

This is another thing why I’m not worried long-term about the AI impact on jobs. We love to do stuff for other people. We love to be recognized and appreciated by other people, and so we’ll find things to do to be useful to other people. 这也是我不担心 AI 对就业产生长期影响的另一个原因。我们喜欢为他人做事情。我们喜欢被他人认可和欣赏，所以我们会找到一些事情去帮助他人。

But yeah, on Sora, there were a few dynamics that we observed that were interesting, but one thing that was clear to us from the very beginning, and one of the reasons we were excited to do this and didn’t think it was just going to feel like a mindless slop feed, is that we hoped that if we could bring the activation energy of creating down dramatically, a lot more people would do it than normally create, and I haven’t looked at the numbers in a few days, but in the first few days it was like 30-something percent of active users were active creators, it was just incredible. 但没错，在 Sora 上，我们观察到一些有趣的动态，但从一开始就很清楚的一点，也是我们之所以兴奋去做这件事的原因之一，并且我们并不认为这只会像无脑的喂食一样，是因为我们希望如果能大幅降低创造的激活能量，更多的人会比平常更频繁地进行创造。我几天没看数据了，但在最初的几天，活跃用户中大约有 30 多百分比是活跃的创作者，简直令人难以置信。

**That was my takeaway. There’s that old 90/9/1 rule. I’m like, actually, maybe this rule is just a function of too high of a barrier to creation, actually a lot more people than the 1% would create if they had the possibility. 那是我的体会。还有那个老旧的 90/9/1 规则。我在想，实际上，也许这个规则只是因为创造门槛太高的一个表现，实际上比 1%的人还要多的人如果有可能的话，会去创造。**

**SA:** And I totally agree and a lot of the things we really put effort into the product was, with other AI video creation tools, it’s been hard to create something good. It’s got to do a lot of work and we tried to make the model really good at taking what you wanted and creating something good out of it and I think that really paid off. SA：我完全同意，我们在产品上投入了很多努力，其他的 AI 视频创作工具一直很难做出好的作品。它需要做很多工作，我们试图让模型真正擅长理解你的需求，然后创造出好的内容，我认为这确实取得了成效。

**Do you think that the shift in social networks to actually not being social networks at all, just entertainment feeds pulling from everywhere, is there almost like an umbrella to be social again? 你认为社交网络的转变，实际上不再是真正的社交网络，而只是从各处抽取内容的娱乐信息流，这是否意味着有一种重新成为“社交”的可能性？**

**SA:** It’s funny, I always wish we could do more things, I wish we could do a great entertainment product and a great social product, and I think they’re pretty different. There’s obviously some crossover. SA：很有趣，我总是希望我们能做更多的事情，我希望能做出一个伟大的娱乐产品和一个伟大的社交产品，我认为它们其实是相当不同的。当然，也有一些交叉。

**Which one is Sora? Is that a social product or an entertainment product? 哪个是 Sora？那是一个社交产品还是娱乐产品？**

**SA:** It’s mostly an entertainment product, but there is more of a social use case in these small groups sharing funny memes of each other than we thought, than I thought. But all social products have sort of drifted to entertainment products and messaging is the new social right? SA：它主要是一个娱乐产品，但在这些小群组中分享彼此有趣的表情包的社交用途比我预想的更多一些。所有的社交产品都逐渐演变成娱乐产品，而消息传递也成为了新的社交方式，对吧？

**Yup. 没错。**

**SA:** I think there is a great social product to go do again, but the economic incentives of the world pulled them all to B2B entertainment products. SA：我认为还有一个很棒的社交产品可以再次开发，但这个世界的经济激励把它们都引向了 B2B 娱乐产品。

**Right. But if you’re starting from scratch then you have a long ways to go to worry about those economic incentives. 没错。但如果你是从零开始，那么你还有很长的路要走，才会去担心那些经济激励。**

**SA:** Maybe we’ll go do a great social product next. SA：也许我们接下来会推出一个伟大的社交产品。

#### Copyright and AI 版权与人工智能

**Your last two viral moments have arguably come on the back of copyright holders. There was the Studio Ghibli image generation and then Sora complete with Pikachus and SpongeBobs and sometimes Pikachus and SpongeBobs together. You ultimately quickly clamped down on both, but is this a real validation of the, “Move fast and break things” thesis? 你最后两个病毒式的时刻，或许都得益于版权持有者。一个是吉卜力工作室的图像生成，另一个是 Sora，里面有皮卡丘、海绵宝宝，有时还会同时出现皮卡丘和海绵宝宝。你最终都迅速对这两者进行了限制，但这真的是对“快跑，打破一切”这个论点的真正验证吗？**

**SA:** No. We obviously talked to lots of rights holders before Sora and in image gen we still do a lot of things we won’t do in video, and this is like you’ve got to respond to the co-evolution of society and technology together, but video hits people, particularly rights owners very differently than still images, it turns out. SA：不。我们在 Sora 之前显然与许多权益持有人进行了沟通，在图像生成方面，我们仍然做许多在视频中不会做的事情，这就像你必须应对社会与技术的共同演变，但视频对人们，尤其是权益所有者的影响，远比静态图片要不同，事实证明如此。

**Why is that? 为什么会这样？**

**SA:** I don’t know. They’re very emotionally different things. If you make a funny image of someone versus a real video, the video feels much more real and lifelike and there’s a stronger emotional resonance. Rights holders want a different approach, most of the rights holders that I’ve spoken to are actually extremely excited to get their content in here, they just want to be able to set more restrictions than they would need for images because videos feel different. SA：我也不知道。它们是非常情感上不同的事物。如果你制作一个关于某人的搞笑图片与一个真实的视频，视频会感觉更真实、更生动，也会引发更强烈的情感共鸣。权益持有人希望采取不同的方式，我和大多数权益持有人交谈过，他们实际上非常兴奋能让他们的内容进入这里，他们只是希望能设置比图片更多的限制，因为视频的感觉不同。

So I predict you will see right now there’s a conversation about maybe, “I don’t like content in videos”, I predict in another year, maybe less or something like that, the thing will be, “OpenAI is not being fair to me and not putting my content in enough videos and we need better rules about this”, because people want the deep connection with the fans. 所以我预测，你现在会看到关于“我不喜欢视频中的内容”的讨论，我预测再过一年，或者更短的时间，情况会变成“OpenAI 对我不公平，没有在足够的视频中加入我的内容，我们需要更好的规则”，因为人们希望与粉丝建立更深的联系。

**Well, the other thing that occurs to me is you talked about you’re less worried about jobs because people like being social and doing things for each other. Another thing, you take these viral moments, copyright holders are worried about AI, but there’s a reason why they’re the first thing people go to, it’s a common item that is sort of a totem pole for people to touch on and it seems like as AI creates more and more customized content, things that are common and commonly recognized are going to increase in value and it seems like a big opportunity. 嗯，我想到的另一件事是，你提到你对就业的担忧较少，因为人们喜欢社交和为彼此做事。还有一件事，你提到这些病毒式的瞬间，版权持有者担心 AI，但他们之所以成为人们首先关注的对象，是因为这是一个常见的项目，类似于人们触碰的图腾柱。似乎随着 AI 创造越来越多的定制内容，常见且被广泛认知的事物的价值会不断增加，这似乎是一个巨大的机遇。**

**SA:** I’ve got a biased sample here obviously, I’m sure a lot of people don’t want this, but I’ve had way more rights holders reach out to me with, “This is going to be good for me and I got to make sure that I get enough gens” than “I don’t want it”. Now they all want, not all, most want to set rules and say, “I don’t want my character to say this offensive thing or whatever”, some are just full YOLO. But yeah, I think you will see the center of gravity shift here to people who are like, “This is going to accrue value to me, not the other way around”. SA：我这里的样本显然带有偏见，我相信很多人并不想这样，但我接到的版权持有者联系远远多于“这对我有好处，我必须确保我获得足够的生成内容”的声音，而不是“我不想要”。当然，他们都希望设定规则，比如“我不希望我的角色说出这些冒犯性的话”或类似的，有些人则完全是 YOLO（随意而为）。但我认为，你会看到焦点逐渐转向那些认为“这会为我带来价值，而不是相反”的人。

#### Feedback and the Future 反馈与未来

**OpenAI, I think, can sometimes vaguely overhype everything on Twitter, which I think can rub some people the wrong way. I feel like maybe, I don’t know, maybe helps explain why I was so wrong about Sora. But is this really a matter of, are people overhyping, or is it just you have such a large user base that it takes so much longer to get stuff out from the lab to the real world, and when it gets to the real world, maybe it’s nerfed or not nearly as capable as it might be? I guess this is an infrastructure question if I really squint. 我认为，OpenAI 有时候在推特上可能会模糊地夸大一切，我觉得这可能会让一些人觉得不舒服。我觉得也许，或者说，也许这可以解释为什么我之前对 Sora 的看法完全错误。但这真的是一个被过度炒作的问题吗，还是说你拥有如此庞大的用户基础，以至于从实验室到现实世界的产品推出需要更长的时间，当它真正到达现实世界时，可能被削弱了，或者能力远不如预期？我猜如果我仔细想的话，这更像是一个基础设施的问题。**

**SA:** A few things. One, we should probably hype less on Twitter, we just get excited. Two, if you look at what we have delivered relative to what most people would’ve expected from five years ago, got to say it’s been likely at least somewhat impressive. SA：有几件事。一，我们可能应该少在推特上炒作，我们只是太激动了。二，如果你看看我们交付的成果，相对于大多数人五年前的预期，必须说，这至少在某种程度上是令人印象深刻的。

**You deserve the benefit of the doubt. I think that’s fair. 你值得被给予怀疑的空间。我觉得这是公平的。**

**SA:** I don’t want to quibble on the exact definition of the Turing Test. By the popular conception, we kind of have passed it and most people in 2020 did not think that was going to happen. So now if in the next five years we really deliver on AI, there’s discovery and important new science and we were hyping our progress and our excitement a little bit too much, I think we deserve some grace there, but it’s annoying and we should do less. SA：我不想在图灵测试的确切定义上争论太多。按照大众的认知，我们其实已经通过了这个测试，而大多数人在 2020 年并不认为这会发生。所以如果在接下来的五年里，我们真的实现了 AI 的突破，带来了新的发现和重要的科学进展，而我们又稍微夸大了我们的进展和兴奋之情，我认为我们应当得到一些宽容，但这确实令人恼火，我们应该少一些夸张。

**How do you think about feedback mechanisms in general? I think one of the real challenges of being a massive consumer app in the age of social media is a very small portion of user base can be unhappy but can be very loud and seem very large. How are you thinking about that versus looking at the data of what’s actually working? This seemed to happen with ChatGPT-5. ChatGPT-5, the simplification, was fantastic. You shared numbers about thinking being used by way more people, which I think was a big problem before, particularly for free users, but then there was quite a bit of backtracking and some changing stuff around in a very short amount of time. 你怎么看待反馈机制？我认为在社交媒体时代，作为一个庞大的消费应用，真正的挑战之一是，只有很少一部分用户会感到不满，但他们可能非常吵闹，看起来似乎很多。你是如何看待这种情况的，与此同时你又是如何关注实际有效的数据的？这似乎在 ChatGPT-5 上也发生了。ChatGPT-5 的简化版本非常棒。你分享了关于使用人数大幅增加的数字，我认为这曾是一个大问题，尤其是对免费用户来说，但随后在很短的时间内，团队进行了不少回退和一些变动。**

**SA:** Well, first of all, I think it’s good, not bad, that we listen to users and look at data and change things quickly. We do both, we listen to users now. SA：首先，我认为听取用户意见、关注数据并迅速调整是件好事，而不是坏事。我们确实在做这两件事，现在我们在听用户。

**Right. I think there’s a balance there between data versus listening to a limited segment of self-selected users. 没错。我认为在数据和倾听一部分自选用户之间存在一种平衡。**

**SA:** I care more about the data, but I believe in the principle that if the anecdotes and the data disagree, you’ve got to go look extra hard because the anecdotes are very often right. SA：我更关心数据，但我相信一个原则：如果轶事和数据不一致，你就得格外努力去调查，因为轶事往往是正确的。

**Is online sentiment almost harder to manage these days because the way narratives form and spread on platforms like TikTok, and you don’t want to get the narrative “ChatGPT-5 is bad” established? 如今，在线情绪管理是否变得更难了，因为像 TikTok 这样的平台上，话语的形成和传播方式不同，你不希望“ChatGPT-5 不好”的说法被确立？**

**SA:** It’s definitely a challenge. I mean, there was a real learning for me with GPT-5, which is, the way that active people on the AI corner of Twitter use AI and the way that the normies in most of the world use AI are two extremely different things. SA：这绝对是个挑战。我的确从 GPT-5 中学到了很多，尤其是活跃在 Twitter AI 领域的人们使用 AI 的方式，与大多数普通人使用 AI 的方式截然不同。

**Right. 好的。**

**SA:** And building one product to make them both happy is possible, but not something that we have taken seriously enough. SA：打造一个产品同时让他们都满意是可能的，但这并不是我们足够重视的事情。

**Along those lines, do we underrate still the potential for subscriptions generally? I think tying to the creative bit, people are more creative than we realize. Are people more willing to pay than common sentiment as thought? 沿着这个思路，我们是否仍然低估了订阅的潜力？我认为，结合创意方面，人们比我们想象的更有创造力。人们愿意付费的意愿是否比普遍观点所认为的更高？**

**SA:** I do think ChatGPT has shown that. SA：我确实认为 ChatGPT 已经证明了这一点。

**I think so too. 我也这么认为。**

**SA:** Now, how far we can push that, I don’t know, but should be at least somewhat of an update. SA：现在我不知道我们能把这个推到多远，但应该至少会有一些更新。

**Yeah. This is all amazing, are we going to have enough electricity for all this? 是的。这一切都太棒了，我们的电力供应能满足这些需求吗？**

**SA:** As I said, please give me the grace of a few more months to finish. I promise to tie the whole thing together. SA：正如我所说，请再给我几个月的时间完成。我保证会把整个事情串联起来。

**Okay. The next set of deals to listen for. Sam Altman, it was great to talk to you again. It was amazing month, amazing launch. Congratulations. 好的。接下来要关注的交易。Sam Altman，很高兴再次和你交谈。这是一个了不起的月度，一个了不起的发布会。祝贺你。**

**SA:** Thank you very much. See you. 非常感谢。再见。

  

星球中还有更多的数据。

知识星球

  

  

我们在星球中，每天都会更新行业信息、投行数据和精选分析报告，我们还会把关键的信息整理到网盘中，持续更新。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eibUqLtN7iawQjIPCdH6J5HQQh7Zib1eWicDMjEA4CY7LdQPdKKVj8ydA6ldthd4TC4nFW1c6CcroL8uA/640?wx_fmt=png&from=appmsg&watermark=1&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=1)