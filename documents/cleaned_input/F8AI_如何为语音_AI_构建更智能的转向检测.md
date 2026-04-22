---
eid: d4e565f23b01
is_stale: false
matched_chains:
- asic:TPU
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:21'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKBFLzoGLReWVJFLeGS0dONQtAibgp4jsGv1nfC6PfKlTm8gQAfu2CMDmNYos1rM4t6SmBVUI00fibg/0?wx_fmt=jpeg)

如何为语音 AI 构建更智能的转向检测
===================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKBFLzoGLReWVJFLeGS0dONqiaKhEEg57ooBibUo9kTe4cMgKN6OhGVqrMvFNDJHLKyNA1YVZgruQyw/640?wx_fmt=png&from=appmsg)

与语音AI对话时，没有什么比仅仅因为停顿思考而被打断更令人沮丧的了。作为人类，我们自然会通过各种线索来判断对方是否说完了话——肢体语言、语气、语境，甚至是呼吸的细微变化。

但对于机器来说，这是一个更棘手的问题。仅仅等待**固定的500毫秒的静默时间是不够的**，而且这会很快赶走用户。

这篇文章旨在让语音转向检测更加智能。我将向您讲解为什么语义语音转向检测比单纯的“监听静音”有显著提升，以及指令调优的小型语言模型 (SLM) 如何完美地胜任这项工作，并分享一个使用开源 SLM 的实用代码示例，帮助您快速上手。

如果您正在构建语音 AI，这种方法可以减少那些恼人的过早中断，节省 API 成本，并使您的语音代理听起来更人性化。让我们深入了解一下。

* * *

传统方法通常依靠语音活动检测 (VAD)来检测话语的结束，该技术通过监听声音模式的变化来识别语音边界。但问题在于——VAD**只能理解音频模式**。

它知道_什么时候_有说话，什么时候没有说话。但它不知道_为什么_会有停顿。对方是在思考？在查找什么？还是真的说完了？VAD 不知道，问题就出在这里。

例如，考虑以下交互：

> 代理：“您能提供您的 8 位数客户 ID 吗？”

> 顾客：“当然是 123764…（停下来查看笔记）”

> 客服人员（打断）：“抱歉，我没听清楚。您能重复一下您的完整客户ID吗？”

在这种情况下，**基于 VAD 的系统会误将停顿当成回合结束**，从而过早介入。但人类不会只是等待——他们会识别上下文。我们知道，人们经常会停下来回忆某事，或者查看手机或笔记。理解停顿的原因，让人类有信心保持更长时间的沉默。而这种智能是 VAD 自身无法提供的。

语义转向检测
------

要解决这个问题，我们需要的不仅仅是一双倾听沉默的耳朵。我们需要一个**能够理解含义的模型**。这就是语言模型的用武之地。

与传统的 VAD 模型不同，现代大型语言模型 (LLM) 是基于海量文本数据（包括对话）进行训练的。这种广泛的接触使它们能够捕捉人类对话的微妙结构——不仅是单词的发音时间，还包括单词的发音原因和连接方式。

![语音代理管道](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKBFLzoGLReWVJFLeGS0dON56ECHsuqI5FvYS3hyJ5MyGlgJXYVQPRzFwiaoTicOmicaJicwS5DGt5HPQ/640?wx_fmt=png&from=appmsg)

_具有语义转向检测的语音代理管道_

你可能会想：为什么不直接用前沿LLM，让它充当转弯检测器呢？技术上是可以的，但实际操作起来却很容易出错。语音AI对延迟极其敏感。如果语音交互超过一秒钟，就会感觉像机器人一样。而现实情况是，在STT、LLM和TTS之间，大部分（甚至全部）延迟预算都已经被考虑到了。

因此，我们不能再浪费 500 毫秒来调用 API，仅仅是为了判断用户是否说完了话。因此，使用**小型语言模型 (SLM)**来完成这项任务更为合理。SLM 通常包含少于 100 亿个参数，这使得它们比大型 LLM 更快、更高效，同时仍然能够提供足够的语义感知能力，在不影响响应时间的情况下检测出思考的结束。

这里也涉及到**成本问题**。如果你的语音代理的“大脑”是由LLM驱动的，尤其是由外部提供商托管的LLM，那么**不必要的干扰会迅速增加成本**。每次你的语音代理过早介入，都会触发LLM API调用，并生成一个响应，而这个响应通常会在用户更正或澄清其输入时被丢弃。

当这种情况发生时，您实际上要付出两次代价：一次是过早的回应，另一次是后续的行动，而这一切都是因为代理误读了停顿。

通过在话轮检测中引入语义理解，可以避免这种浪费。你的代理就像一个优秀的对话伙伴，知道何时倾听，何时说话。

使用小型语言模型
--------

在深入探讨如何使用 SLM 进行轮转检测之前，我们先澄清一下，我们这里提到的 SLM 指的是经过**指令调整的模型**，而不仅仅是基于原始文本训练的基础模型。这种区别很重要，因为经过指令调整的模型旨在遵循明确的对话指令，这使得它们特别适合轮转检测任务。

现在，我们先来清楚了解一下语言模型是如何“看待”对话的。

虽然我们通常认为对话是用户和助手之间清晰的来回交流，但语言模型实际上将对话视为一个连续的词条流。每个词条都对应一个唯一的 ID，该 ID 来自语言模型训练所用的词汇表。

以下是一个例子：

> 用户：你好

> 助理：今天我能为您做些什么？

> 用户：我可以要两块麦乐鸡和

从 LM 的角度来看，此对话以 ChatML 格式显示如下：

![LLM 代币对话](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKBFLzoGLReWVJFLeGS0dONE7RuU7ylHeW2XBKKD8M31PjYZnX40u8KSfcSBddPlfUbibWZLJ1d34Q/640?wx_fmt=png&from=appmsg)

注意特殊标记：`<|im_start|>`、`<|im_end|>`和`<|im_sep|>`。这些并不是随机的——它们明确标记了对话的结构。`<|im_start|>`和`<|im_end|>`指示消息的开始和结束位置，而 将`<|im_sep|>`角色（用户或助手）与实际消息分开。

SLM 的主要任务是预测下一个 token 是什么。它会逐个查看对话 token，并尝试猜测最有可能的下一个 token。这就是我们通常所说的自回归生成，因为每个预测的 token 都会作为输入反馈回来，用于预测下一个 token。

通常情况下，我们只会选择概率最高的下一个 token 作为模型的输出。但为了**检测回合的结束，我们不会简单地选择概率最高的 token，而是会专门检查下一个 token 出现的可能性`<|im_end|>`**。

![法学硕士 (LLM) 中的下一个标记预测](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKBFLzoGLReWVJFLeGS0dON449Jn3xFKNunt5co43C5vEm2CgibI1alZXhvp3hZSpekRKAbe0iaTYXA/640?wx_fmt=png&from=appmsg)

_查看第一个输出令牌的概率来确定回合的结束_

为什么？因为如果概率`<|im_end|>`很高，这是一个强烈的信号，表明用户已经说完了，现在轮到助手说话了。例如，在这句话中：

`<|im_start|>user<|im_sep|>Can I have two chicken McNuggets and`

我们预计下一个令牌出现的概率`<|im_end|>`相对较低，因为用户可能尚未完成订购。然而，在：

`<|im_start|>user<|im_sep|>I have a problem with my card`

我们预计下一个标记出现的概率更高，`<|im_end|>`因为这很可能是一个完整的想法。

`<|im_end|>`通过分析用户输入后第一个输出标记的概率，我们有效地使用 SLM 作为检测回合结束的语义信号。

这就是利用指令调整的 SLM 进行语义转向检测背后的直觉！

实现基于 SLM 的语义转向检测
----------------

> 想要直接查看完整示例？请查看Github 上的完整实现。（https://github.com/aaronng91/semantic-turn-detection）

好了，我们来看一下如何使用语言模型实际实现轮次检测。这部分我们会将之前的直觉与一些实际的代码联系起来。

注：我们将使用Hugging Face 的指令调优SmolLM2-360M-Instruct模型。这款紧凑型模型专为提高效率而设计，可在 CPU 上高效运行。

### 1.对话

第一步是将对话分词为模型能够理解的格式。对于像我们正在使用的指令调优模型来说，这意味着使用 ChatML 格式化对话。以下代码为此设置了一个简单的 Python 类：

    classEndOfTurnModel:    HF_MODEL_ID ="HuggingFaceTB/SmolLM2-360M-Instruct"    MAX_HISTORY =4# Maximum number of messages to consider in history    DEFAULT_THRESHOLD =0.03# Default probability threshold for determining end of turndef__init__(self, threshold:float= DEFAULT_THRESHOLD):        self.threshold = threshold        self.tokenizer = AutoTokenizer.from_pretrained(self.HF_MODEL_ID, truncation_side="left")        self.model = AutoModelForCausalLM.from_pretrained(self.HF_MODEL_ID)        self.model.to("cpu")        self.model.eval()def_convert_messages_to_chatml(self, messages:list[dict[str, Any]])->str:"""        Converts a list of messages into a single string in ChatML format.        The EOT token (<|im_end|>) is removed from the last utterance, as the model        is expected to predict its presence.        Args:            messages (list[dict[str, Any]]): A list of message dictionaries, each with "role" and "content".        Returns:            str: A string representing the conversation in ChatML format.        """ifnot messages:return""# Apply the chat template to format messages (e.g., adding special tokens like <|im_start|>)        tokenized_convo = self.tokenizer.apply_chat_template(            messages,            add_generation_prompt=False,            add_special_tokens=False,            tokenize=False,)# Important: Remove the end-of-turn token from the very end of the latest utterance,# as we want the model to predict this token.        eot_token ="<|im_end|>"        last_eot_index = tokenized_convo.rfind(eot_token)if last_eot_index !=-1:            text = tokenized_convo[:last_eot_index]return textreturn tokenized_convo

  

在此代码片段中，`_convert_messages_to_chatml`将消息列表格式化为单个 ChatML 字符串，`<|im_end|>`从最终用户消息中删除标记，因为这是我们希望模型预测的内容。

### 2\. 进行LM推理

格式化消息后，您需要将它们传递给模型以获取下一个标记的对数概率：

    defget_next_token_logprobs(self, prompt_text:str)->dict[str,float]:"""    Performs local inference to get log probabilities for the next token.    Args:        prompt_text (str): The formatted conversation text.    Returns:        dict[str, float]: Dictionary mapping tokens to their log probabilities.    """    inputs = self.tokenizer(prompt_text, return_tensors="pt", add_special_tokens=False).to("cpu")with torch.no_grad():        outputs = self.model(**inputs)    next_token_logits = outputs.logits[0,-1,:]# Batch size 1, last token position    log_softmax_probs = torch.nn.functional.log_softmax(next_token_logits, dim=-1)    k =20# Get top N logprobs (e.g., 20)    top_logprobs_vals, top_logprobs_ids = torch.topk(log_softmax_probs, k)    top_logprobs_dict ={}# dict of token -> logprobfor i inrange(k):        token_id = top_logprobs_ids[i].item()# Decode the token ID to its string representation        token_str = self.tokenizer.decode([token_id])        logprob_val = top_logprobs_vals[i].item()        top_logprobs_dict[token_str]= logprob_valreturn top_logprobs_dict

  

此函数使用格式化的消息作为输入，直接向语言模型 (LM) 查询下一个 token 的对数概率 (logprobs)。它使用模型的最后一层 logits 来计算对数概率。

### 3\. 提取回合结束概率

最后，您需要解释这些对数概率来检测用户是否可能已经说完了：

    defprocess_result(self, top_logprobs:dict[str,float], target_tokens:list[str]=["<|im_end|>"])->tuple[float,str]:"""    Processes the model's output to find the maximum probability    among specified target tokens (e.g., EOT markers, punctuation).    Args:        top_logprobs (dict[str, float]): Dictionary mapping tokens to their log probabilities.        target_tokens (list[str], optional): A list of tokens to look for.    Returns:        tuple[float, str]: A tuple containing the maximum probability found for any                            target token, and the token itself. Returns (0.0, "") if                            no target tokens are found.    """    token_probs ={token:f"{math.exp(logprob):.4f}"for token, logprob in top_logprobs.items()}    max_prob =0.0    best_token =""for token_str, logprob in top_logprobs.items():# The tokenizer might add leading spaces to tokens, so strip them.        stripped_token = token_str.strip()if stripped_token in target_tokens:# Convert log probability back to probability (exp(logprob)).            prob = math.exp(logprob)if prob > max_prob:                max_prob = prob                best_token = stripped_tokenreturn max_prob, best_token

  

此函数检查是否有任何顶部预测标记与`<|im_end|>`标记匹配，并将其对数概率转换为实际概率以便于解释。

### 4.整合

以下是在实践中如何使用它：

    defpredict_eot_prob(self, messages:list[dict[str, Any]])->float:"""    Predicts the probability that the current turn is complete.    Args:        messages (list[dict[str, Any]]): The list of messages.    Returns:        float: The probability (0.0 to 1.0) that the turn is complete.    """# Consider only the most recent messages, up to MAX_HISTORY.    truncated_messages = messages[-self.MAX_HISTORY:]# Convert messages to the ChatML string format required by the model.    text_input = self._convert_messages_to_chatml(truncated_messages)print(f"EOT Input: '...{text_input}'")# Get log probabilities for the next token    top_logprobs = self.get_next_token_logprobs(text_input)# Process the result to extract the probability of an EOT-indicating token.    eot_prob, _ = self.process_result(top_logprobs)print(f"EOT Probability: {eot_prob:.4f}")return eot_prob

  

该方法将所有内容联系在一起，检查回合结束的概率是否足够高以完成用户的输入。

差不多就是这样了！现在你应该拥有一个完整的回合结束模型，它使用了现成的指令调优 SLM。完整的实现可以在Github 仓库中找到。

实际挑战与优化
-------

### 用于检测的

虽然最简单的方法是只监控特殊标记的概率`<|im_end|>`，但这可能会错过一些自然的对话线索。句号 (.)、问号 (?) 和感叹号 (!) 等标点符号也可以表示思维的结束，并捕捉更多上下文完整的转折。

考虑这些标记的混合方法可以提高准确性，尽管也可能根据上下文引入噪音。

### 语义转向检测与VAD

您当然可以单独使用语义话轮检测，但通常与语音转折检测 (VAD) 配合使用效果最佳。例如，如果 VAD 检测到停顿，但语义话轮检测 (SLM) 认为对方仍在思考中，您可以稍微延长“宽限期”，以免打断对方。您甚至可以根据用户的语速调整这个宽限期，让整个体验更加个性化。

虽然语音辅助检测 (VAD) 通过可靠地检测说话者何时说话来提供高召回率，但语义话轮检测 (Semantic Turn Detection) 才是**提高准确率的**关键。它添加了必要的语境信息，以避免误报，减少不必要的干扰，并创造更流畅的对话流程。因此，要找到合适的平衡点，需要进行一些实际测试。

### 确定阈值

我在之前的代码示例中使用了 0.03 的默认阈值，但这实际上只是一个起点。最佳阈值取决于您的具体 SLM，并且不同模型之间可能存在显著差异。如果您要与 VAD 结合使用，则需要优先考虑精度，以避免不必要的干扰。最好的方法是构建一个具有代表性的测试集，并反复微调阈值以提高精度。

### 扩展到多种语言

如果您的语音代理需要支持多种语言，您需要一个能够处理不同语言之间差异化的语法和会话规范的多语言SLM。这意味着您需要选择一个经过多样化、多语言数据训练的SLM。

### 微调以提高准确性

虽然一般的 SLM 应该对对话动态有扎实的掌握，但根据自己的对话数据进行微调可以进一步提高准确性。如果您的用例涉及专业语言或行业特定术语，这一步骤将非常有价值。

总结：我们下一步
--------

这仅仅是个开始。虽然将语义话轮检测与语音听觉检测 (VAD) 相结合可以改善语音理解效果，但它仍然会忽略人类语音的细微差别。**真正的对话理解不仅仅需要阅读文本或听出空隙**——它需要一个能够捕捉语调、节奏以及诸如犹豫和强调等隐含线索的音频原生模型。

人类天生就能做到这一点，他们会结合语法、语速和语调来感知何时轮到自己说话。构建能够反映这种理解水平的系统是语音AI的下一个前沿领域。

https://blog.speechmatics.com/semantic-turn-detection