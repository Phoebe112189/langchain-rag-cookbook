---
eid: f78d8c75d3dd
is_stale: false
matched_chains:
- packaging:ASE
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:10'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLfa5ibDFBibg2iaKP1Px2xfjSTU8hbJIDupu24uLyWRXqk4aXw276hkD2EwArClFNPl3MNOsohOicnLQ/0?wx_fmt=jpeg)

使用大型语言模型进行引导文本生成
================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLfa5ibDFBibg2iaKP1Px2xfjSia9rSwBdYbPejwN6WcmE1MAiaqM27AImLYID0tu1ziaB6FAJNibOxjNGOg/640?wx_fmt=png&from=appmsg)

一只拟人化的骆驼在神秘沙漠世界的贝都因人营地里写日记（StableDifusionXL v1.0）

  

大型语言模型 (LLM) 不仅推动了文本生成领域的发展，还为大多数 NLP 相关任务设定了更高的标准。通过对大量文本数据进行训练，这些模型能够理解和生成通常与人类书写内容难以区分的文本。由于它们能够生成连贯且与上下文相关的响应，这些模型的第一个明显应用是聊天机器人或创意写作助手。

除了聊天机器人之外，LLM 的功能还在各种 NLP 任务中得到了展示，包括语言翻译、文本摘要、问答和一般内容生成。例如，在文档分类、情绪分析和命名实体识别等判别性任务中，LLM 可用于采用上下文学习来获得少样本甚至零样本分类。它们还广泛用于数据增强，为传统模型生成合成训练数据 \[ 1 \]、\[ 2 \] 和 \[ 3 \]。

从能够进行类似人类对话的聊天机器人到能够提供实时翻译的语言翻译服务，LLM 已经改变了我们与软件交互的方式。然而，它们也带来了新的挑战。幻觉、微调限制、上下文大小和内存等问题为确定性系统增加了新的复杂性。

尽管大型语言模型擅长生成连贯的响应，但无法保证其输出符合特定格式。因此，当将语言模型的输出用作另一个系统的输入时，这可能会带来挑战。在这里，我们可能希望获得比文本更多的结构化信息。要将它们用作软件组件，我们需要一个可靠的接口来连接外部工具。这些集成可以通过 JSON 或 XML 等友好的序列化格式实现。

这篇博文的范围是探索受控文本生成的最新发展，更具体地说是生成有效的 JSON 输出。从语言模型生成结构化 JSON 有时可能很棘手且不可靠。生成的 JSON 必须在语法上正确，并且必须符合指定 JSON 结构的模式。这使开发人员能够更可靠地从模型中获取结构化数据。

值得一提的是，Open AI 于 2023 年 6 月推出了函数调用功能，让这项任务变得更加简单。但是，此功能仅适用于不需要与其他模型或提供商互操作的情况。在本文中，我们将重点介绍可以与更广泛的生成模型一起使用的解决方案。

方法 1：提示工程和输出解析器
===============

输出解析器处理语言模型响应，尝试将其放入所需的结构中。我们可以将其视为后处理步骤。我们将在这里介绍的是Langchain提供的一个实现，它依赖于著名的Pydantic 模型来定义数据结构。对于 Langchain 库，输出解析器必须实现两个主要组件：

*   **格式指令**：一种方法，返回一个字符串，其中包含有关如何格式化语言模型输出的指令。
*   **解析器**：一种接收字符串（假定是来自语言模型的响应）并将其解析为某种结构的方法。

Pydantic 输出解析器
--------------

此输出解析器允许用户指定任意 JSON 模式并查询符合该模式的 JSON 输出的 LLM。您必须使用具有足够容量的 LLM 来生成格式正确的 JSON。在 OpenAI 家族中，GPT-3 DaVinci 可能就足够了，而 GPT3 Curie 的能力已经大幅下降。

下面是一个定义对象_Joke 的_简单示例：

from pydantic import BaseModel, Field  
from langchain.output\_parsers import PydanticOutputParser   
  
\# Define your data structure  
class Joke(BaseModel):  
    setup: str = Field(description="question to set up a joke")  
    punchline: str = Field(description="answer to resolve the joke")  
  
\# Set up a parser  
parser = PydanticOutputParser(pydantic\_object=Joke)  
parser.get\_format\_instructions()

输出格式说明如下：

The output should be formatted as a JSON instance that conforms to the JSON schema below.  
  
As an example, for the schema {"properties": {"foo": {"title": "Foo", "description": "a list of strings", "type": "array", "items": {"type": "string"}}}, "required": \["foo"\]}  
the object {"foo": \["bar", "baz"\]} is a well-formatted instance of the schema. The object {"properties": {"foo": \["bar", "baz"\]}} is not well-formatted.  
  
Here is the output schema:  
  
{"properties": {"setup": {"description": "question to set up a joke", "title": "Setup", "type": "string"}, "punchline": {"description": "answer to resolve the joke", "title": "Punchline", "type": "string"}}, "required": \["setup", "punchline"\]}

我们要做的就是将指令字符串连接到最终的提示中。

prompt\_template = f"""  
Answer the user query.  
{query}  
  
Output format:  
{format\_instructions}\\n  
"""  
  
\# And a query intended to prompt a language model to populate the data structure.  
prompt = prompt\_template.format({  
   query="Tell me a joke.",  
   format\_instructions=parser.get\_format\_instructions()  
   })  

实例化LLM模型并使用提示进行查询。

from langchain.llms import OpenAI  
model = OpenAI(model\_name='text-davinci-003', temperature=0.0)  
  
output = model(prompt)

输出的 JSON 字符串将如下所示：

{  
"setup":"Why did the chicken cross the road?",  
"punchline":"To get to the other side!"  
}

使用我们定义的“PydanticOutputParser”实例，我们将 JSON 字符串转换为“Joke”模型。

parser.parse(output)

输出将是“Joke”的一个实例：

Joke(setup='Why did the chicken cross the road?',   
  punchline='To get to the other side!')

好处
--

1.  自动生成输出指令。
2.  将生成的 JSON 字符串解析到模型中。
3.  易于互操作。它可以在任何有能力的大型语言模型上使用。

限制
--

1.  使用提示指令并不能保证获得所需的输出。
2.  能力较差的模型可能难以遵循指令。您肯定需要一个循环来不断尝试，直到模型生成解析器接受的合适候选者。
3.  模式越复杂，模型出错的可能性就越大。
4.  鲁棒性较差。模型将逐个生成 token，这增加了出现语法错误的可能性，例如无法生成有效的 JSON 字符串。
5.  上下文大小。复杂的模式可能需要上下文中过多的标记，从而限制了实际提示可用的上下文大小，在某些情况下还限制了输出。

  

方法 2：Jsonformer
===============

基于输出解析的方法容易出错且不太可靠。它们依赖于快速工程、微调和后处理，但在某些情况下仍无法生成语法正确的 JSON。尤其是规模较小且功能较差的 LLM。

在结构化数据中，许多标记都是固定且可预测的。理想情况下，我们不需要生成我们已经知道的标记，例如括号和字段名称。Jsonformer**_是_**Hugging Face 转换器的包装器，它在生成过程中填充这些固定标记，并且仅将内容标记（实际字段值）的生成委托给语言模型。这使得它比提示工程和输出解析器更高效、更强大。

该方法背后的想法是通过监控 logits 和 tokens 采样来指导文本生成。

在对 token 进行采样时，它将首先检查 token 是否符合预期要求。例如：

*   生成**布尔值**：比较\*\*true\*\*和\*\*false\*\*的逻辑值
*   生成**数字**：在采样之前压缩非数字标记的逻辑值
*   生成**字符串**：在第二个\*\*”\*\*处停止生成
*   生成**数组**：比较“\[”，“，”，“\]”的逻辑回归

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLfa5ibDFBibg2iaKP1Px2xfjS8Jg4DraBLfUx7Qn8NgIxYA94gwbn31VrSng9fics8bEglGG0XXQa0bw/640?wx_fmt=png&from=appmsg)

  

下面是如何生成遵循指定 JSON 模式的 JSON 字符串的示例：

from jsonformer import Jsonformer  
from transformers import AutoModelForCausalLM, AutoTokenizer  
  
model = AutoModelForCausalLM.from\_pretrained("databricks/dolly-v2-3b")  
tokenizer = AutoTokenizer.from\_pretrained("databricks/dolly-v2-3b")  
  
json\_schema = {  
    "type": "object",  
    "properties": {  
        "name": {"type": "string"},  
        "age": {"type": "number"},  
        "is\_student": {"type": "boolean"},  
        "courses": {  
            "type": "array",  
            "items": {"type": "string"}  
        }  
    }  
}  
  
prompt = "Generate a person's information based on the following schema:"  
jsonformer = Jsonformer(model, tokenizer, json\_schema, prompt)  
generated\_data = jsonformer()

好处
--

1.  这种方法甚至适用于小型且性能较差的模型。3B 参数模型（对于 LLM 标准来说很小）已经能够从这种方法中受益。
2.  它支持具有嵌套对象的 JSON 模式。
3.  效率。通过仅生成内容标记并填充固定标记，此方法比生成完整的 JSON 字符串并进行解析更有效。
4.  灵活且可扩展。该库建立在 Hugging Face 转换器库之上，使其与任何支持 Hugging Face 接口的模型兼容。

限制
--

1.  官方实现仅提供对 HuggingFace 转换器的支持，这也是**_Jsonformer_**名称的由来。理论上，它可以适应与 OpenAI API 或其他库一起使用，只要它们提供逻辑。一些贡献者已经提出了解决方案，但自从 OpenAI 发布了函数调用后，这不再那么重要了。
2.  它目前仅支持 JSON 模式类型的有限子集（数字、布尔值、字符串、数组、对象）。
3.  看起来该项目目前没有得到积极维护。

  

方法 3：大纲
=======

**_Outlines_**是一个框架，它提供了定义语言模型生成的文本补全的顶级限制的方法。我们可以根据类型约束、预定义的可接受标记列表甚至正则表达式来限制输出标记。本文详细介绍了作者如何根据有限状态机的状态转换重新表述文本生成问题。

高效的 JSON 生成
-----------

**_Outlines_**提供的实现可以指导生成过程，以便“保证”输出遵循 JSON 模式或Pydantic 模型：

from typing importList  
from enum import Enum  
from pydantic import BaseModel, constr  
  
import outlines.models as models  
import outlines.text.generate as generate  
  
  
classWeapon(str, Enum):  
    sword = "sword"  
    axe = "axe"  
    mace = "mace"  
    spear = "spear"  
    bow = "bow"  
    crossbow = "crossbow"  
  
  
classArmor(str, Enum):  
    leather = "leather"  
    chainmail = "chainmail"  
    plate = "plate"  
  
  
classCharacter(BaseModel):  
    name: constr(max\_length=10)  
    age: int  
    armor: Armor  
    weapon: Weapon  
    strength: int  
  
  
model = models.transformers("gpt2-medium")  
  
#specific method to generate json  
sequence = generate.json(model, Character)("Give me a character description")  
  

输出序列如下：

{  
   "name": "ranbelt",  
   "age": 26,  
   "armor": "chainmail",  
   "weapon": "bow",  
   "strength": 5  
}

现在让我们解析 JSON 字符串：

Character.model\_validate\_json(sequence)

解析对象：

Character(name=' City of W',   
age=50,   
armor=<Armor.chainmail: 'chainmail'>,   
weapon=<Weapon.mace: 'mace'>,   
strength=26)

好处
--

1.  该方法适用于联合类型、可选类型、数组、嵌套模式等。某些字段约束尚不受支持，您可以在此处找到详细信息。
2.  只要您可以屏蔽逻辑，该方法就与模型无关。可以使用开源 LLM。
3.  与 HuggingFace 变压器模型集成。
4.  项目正在积极开发中。

限制
--

1.  目前，由于 API 限制，它不支持 OpenAI 等 API。更多详细信息请见此处。

  

方法 4：指导
=======

Microsoft **_Guidance_**是另一个很有前途的框架，它为提示提供了领域特定语言 (DSL)。它融合了模板和逻辑控制，使更复杂、更巧妙的提示成为可能。

使用模板语言可以确保生成的 JSON 始终有效。下面我们每次都为游戏生成一个具有完美语法的随机角色配置文件。包含完整示例的 Jupyter Notebook 可在此处获取。

在此示例中，我们不仅指定 JSON 格式，还使用 DSL 指定每个属性的约束。请注意，“ **_age_** ”必须遵循正则表达式模式“ **_\[0–9\]+_** ”，而“ **_weapons_** ”必须仅接受“ **_valid\_weapons_** ”列表中的值。

\# load a model locally. GPT-style model will do  
guidance.llm = guidance.llms.Transformers("databricks/dolly-v2-7b", device=0)  
  
\# we can pre-define valid option sets  
valid\_weapons = \["sword", "axe", "mace", "spear", "bow", "crossbow"\]  
  
\# define the prompt  
program = guidance("""The following is a character profile for an RPG game in JSON format.  
\`\`\`json  
{  
    "description": "{{description}}",  
    "name": "{{gen 'name'}}",  
    "age": {{gen 'age' pattern='\[0-9\]+' stop=','}},  
    "armor": "{{#select 'armor'}}leather{{or}}chainmail{{or}}plate{{/select}}",  
    "weapon": "{{select 'weapon' options=valid\_weapons}}",  
    "class": "{{gen 'class'}}",  
    "mantra": "{{gen 'mantra'}}",  
    "strength": {{gen 'strength' pattern='\[0-9\]+' stop=','}},  
    "items": \[{{#geneach 'items' num\_iterations=3}}  
        "{{gen 'this'}}",{{/geneach}}  
    \]  
}\`\`\`""")  
  
\# execute the prompt  
out = program(description="A quick and nimble fighter.", valid\_weapons=valid\_weapons)

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLfa5ibDFBibg2iaKP1Px2xfjSv7IWiaqkaBibmbdicLTtnHDSSRq7QccpFqJRPWAMDWs4VhsGicCSSrKX4w/640?wx_fmt=png&from=appmsg)

  

输出为简单的 Python 字典：

out.variables()  
  
{  
    "description": "A quick and nimble fighter.",  
    "name": "Ranger",  
    "age": 20,  
    "armor": "plate",  
    "weapon": "sword",  
    "class": "fighter",  
    "mantra": "I am the ranger.",  
    "strength": 10,  
    "items": \[  
        "dagger",  
        "shield",  
        "bow",  
    \]  
}

好处
--

1.  它提供了强大的领域特定语言来提示，从而可以轻松构建 JSON 响应的模板。

限制
--

1.  它不适用于小型 LLM。我们至少需要 Llama-7b 才能使其工作。
2.  由于它不适用于较小的模型，因此它占用大量内存。

  

总结
==

传统的快速工程方法采用 JSON 模式解析器（如 Langchain 的 Pydantic 输出解析器），这是一种廉价的方法，可以与任何有能力的 LLM 一起使用。它不适用于小型模型，并且即使使用 GPT-3 也不能保证 100% 的时间都能正常工作。如果您打算仅使用 OpenAI API 并且不希望以后转向其他模型，只需使用函数调用即可。

如果您使用transformers， Jsonformer 可能比普通的提示工程更可靠。即使使用功能较弱的模型，此库也可以处理复杂度有限的 JSON 模式。主要优点是它不会从结构生成标记，而只生成属性值。缺点是它仅支持 JSON 模式类型的子集，并且最近没有积极维护。

Guidance 是另一个很有前途的 LLM 框架。它的主要贡献是创建复杂模板的 DSL，我们可以使用它来构造有效的 JSON 响应。但是，它需要更大的模型才能有效运行，并且会占用大量内存。我很难让它与较小的模型一起工作。根据我的经验，你至少需要一个 70 亿参数的模型。

Outlines 是最完整的解决方案，例如，您可以使用正则表达式模式或预定义词汇来约束 token 生成。它可以毫无问题地生成符合 Pydantic 模型的 JSON，为 JSON 生成提供了一种比简单的提示工程更复杂的方法。在积极开发中，这个库不仅为 JSON 响应提供了最先进的解决方案，还为各种其他引导文本生成用例提供了最先进的解决方案。在我写这篇文章的时候，**_Outlines_**是我最喜欢的选择，而 Guidance 也在我的考虑范围内，用于其他用例。

此外，该领域中值得一提的项目还有LMQL（语言模型查询语言）和护栏。两者都有各自的优点和局限性，值得一试。