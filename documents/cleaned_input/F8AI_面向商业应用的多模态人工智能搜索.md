---
eid: 2e1fa401ffba
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:13'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1ZTRbqx8BVWmXbPHpS6cQNAr8XGL22HfqCLgeo1SRmKtQmxHIpedwpyQ/0?wx_fmt=jpeg)

面向商业应用的多模态人工智能搜索
================

乌迈尔·阿里·汗 乌迈尔·阿里·汗 [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

使企业能够从数据中提取真正的价值
----------------

商业文档（例如复杂报告、产品目录、设计文件、财务报表、技术手册和市场分析报告）通常包含多模态数据（文本以及图形、图表、地图、照片、信息图、图表和蓝图等视觉内容）。要从这些文档中找到正确的信息，需要对客户或公司员工提出的给定查询进行文本和相关图像的语义搜索。例如，公司的产品可能通过其标题、文本描述和图像来描述。同样，项目提案可能包括文本、说明预算分配的图表、显示地理覆盖范围的地图和过去项目的照片的组合。

准确、快速地搜索多模态信息对于提高业务生产力至关重要。业务数据通常以文本和图像格式分布在各种来源中，因此很难有效地检索所有相关信息。而生成式 AI 方法，特别是那些利用 LLM 来增强业务知识管理的方法（例如检索增强生成、图形 RAG等），在访问多模态分散数据方面面临限制。统一不同数据类型的方法允许用户使用自然语言提示查询不同格式。此功能可以使公司内的员工和管理层受益，并改善客户体验。它可以有几种用例，例如聚类相似主题并发现主题趋势、构建推荐引擎、以更相关的内容吸引客户、更快地访问信息以改善决策、提供用户特定的搜索结果、增强用户交互以更直观和自然，并减少查找信息所花费的时间，等等。

在现代人工智能模型中，数据被处理为数字向量，称为嵌入。专门的人工智能模型称为_嵌入模型_，它将数据转换为数字表示，可用于有效捕获和比较含义或特征的相似性。嵌入对于语义搜索和知识映射非常有用，是当今复杂的 LLM 的基础支柱。

本文探讨了嵌入模型（特别是后面介绍的多模态嵌入模型）在增强商业应用中跨多种数据类型的语义搜索方面的潜力。本文首先为不熟悉嵌入在 AI 中如何工作的读者解释嵌入的概念。然后，它讨论了多模态嵌入的概念，解释了如何将多种格式的数据组合成统一的嵌入，以捕获跨模态关系，这对与业务相关的信息搜索任务非常有用。最后，本文探讨了最近推出的用于商业应用语义搜索的多模态嵌入模型。

理解嵌入空间和语义搜索
-----------

嵌入存储在向量空间中，其中相似的概念彼此靠近。将嵌入空间想象成一个图书馆，相关主题的书籍放在一起。例如，在嵌入空间中，“桌子”和“椅子”等单词的嵌入会彼此靠近，而“飞机”和“棒球”会相距较远。这种空间排列使模型能够有效地识别和检索相关项目，并增强推荐、搜索和聚类等多项任务。

为了演示如何计算和可视化嵌入，让我们创建一些不同概念的类别。完整代码可在GitHub上找到。

类别 = {   
    “水果”：\[ “苹果”、“香蕉”、“橙子”、“葡萄”、“芒果”、“桃子”、“菠萝” \],   
    “动物”：\[ “狗”、“猫”、“大象”、“老虎”、“狮子”、“猴子”、“兔子” \],   
    “国家”：\[ “加拿大”、“法国”、“印度”、“日本”、“巴西”、“德国”、“澳大利亚” \],   
    “运动”：\[ “足球”、“篮球”、“网球”、“棒球”、“板球”、“游泳”、“跑步” \],   
    “音乐类型”：\[ “摇滚”、“爵士”、“古典”、“嘻哈” , “流行音乐” ,   “布鲁斯” \],   
    “职业” : \[ “医生” , “工程师” , “老师” , “艺术家” , “厨师” , “律师” , “飞行员” \],   
    “交通工具” : \[ “汽车” , “自行车” , “摩托车” , “飞机” , “火车” , “船” , “公共汽车” \],   
    “家具” : \[ “椅子” , “桌子” , “沙发” , “床” , “书桌” , “书架” , “柜子” \],   
    “情绪” : \[ “快乐” , “悲伤” , “愤怒” ,“恐惧” , “惊讶” , “厌恶” , “平静” \],   
    “天气” : \[ “飓风” , “龙卷风” , “暴风雪” , “热浪” , “雷暴” , “雾” \],   
    “烹饪” : \[ “烧烤” , “煮” , “煎炸” ,“烘焙”、“蒸煮”、“烧烤”、“水煮” \]   
  
}

我现在将使用嵌入模型（Cohere 的_embed-english-v3.0_模型，这是本文的重点，将在本示例之后详细讨论）来计算这些概念的嵌入，如下面的代码片段所示。运行此代码需要安装以下库。

!pip install cohere umap-learn seaborn matplotlib numpy pandas regex altair scikit-learn ipython faiss-cpu

此代码计算上述概念的文本嵌入并将其存储在_NumPy_数组中。

import cohere  
import umap  
import seaborn as sns  
import matplotlib.pyplot as plt  
import numpy as np  
import pandas as pd  
  
\# 初始化 Cohere 客户端  
co = cohere.Client(api\_key=os.getenv( "COHERE\_API\_KEY\_2" ))   
\# 展平类别和概念  
labels = \[\]   
ideas = \[\]   
for category, items in categories.items():   
    labels.extend(\[category\] len (items))   
    ideas.extend(items)   
  
\# 为所有具有更正的输入类型的概念生成文本嵌入  
embeddings = co.embed(   
    texts=concepts,   
    model= "embed-english-v3.0" ,   
    input\_type= "search\_document"   \# 更正后的文本输入类型  
).embeddings   
  
\# 转换为 NumPy 数组  
embeddings = np.array(embeddings)

嵌入可以有数百或数千个维度，无法直接可视化。因此，我们降低嵌入的维数，使高维数据可直观解释。计算嵌入后，以下代码使用 UMAP（均匀_流形近似和投影_）降维方法将嵌入映射到二维空间，以便我们可以绘制和分析相似概念如何聚集在一起。

\# 使用 UMAP 进行降维  
Reducer = umap.UMAP(n\_neighbors= 20 , random\_state= 42 )   
Reducer = Reducer.fit\_transform(embeddings)   
  
\# 创建 DataFrame 进行可视化  
df = pd.DataFrame({   
    "x" : Reduced\_embeddings\[:, 0 \],   
    "y" : Reduced\_embeddings\[:, 1 \],   
    "Category" : Labels,   
    "Concept" : Concepts   
})   
  
\# 使用 Seaborn  
绘图 plt.figure(figsize=( 12 , 8 ))   
sns.scatterplot(data=df, x= "x" , y= "y" , hue= "Category" , style= "Category" , palette= "Set2" , s= 100 )   
  
\# 为每个点添加标签  
for i in  range (df.shape\[ 0 \]):   
    plt.text(df\[ "x" \]\[i\] + 0.02 , df\[ "y" \]\[i\] + 0.02 , df\[ "Concept" \]\[i\], fontsize= 9 )   
  
plt.legend(loc= "lower right" )   
plt.title( "Visualization of Embeddings by Category" )   
plt.xlabel( "UMAP 维度 1" )   
plt.ylabel( "UMAP 维度 2" )   
plt.savefig( "C:/Users/h02317/Downloads/embeddings.png" ,dpi= 600 )   
  
plt.show()

这是这些概念在二维空间中的嵌入的可视化。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1ZicA4qGEofMqic2B8CuebKBeQ8ia5YD5QVLqPAI5HxCIFKhWYxicmvPu2ibA/640?wx_fmt=png&from=appmsg)

嵌入空间中不同概念的嵌入的可视化（作者创建的图像）

语义相似的项目在嵌入空间中分组，而含义较远的概念则相距较远（例如，国家聚集在距离其他类别较远的地方）。

为了说明搜索查询如何映射到此空间中的匹配概念，我们首先将嵌入存储在向量数据库（FAISS 向量存储）中。接下来，我们以相同的方式计算查询的嵌入，并在嵌入空间中识别嵌入与查询语义紧密匹配的“邻域”。此接近度是使用查询嵌入与存储在向量数据库中的嵌入之间的欧几里得距离或余弦相似度来计算的。

import cohere   
import numpy as np   
import re   
import pandas as pd   
from tqdm import tqdm   
from datasets import load\_dataset   
import umap   
import altair as alt   
from sklearn.metrics.pairwise import cosine\_similarity   
import warnings   
from IPython.display import display, Markdown   
import faiss   
import numpy as np   
import pandas as pd   
from sklearn.preprocessing import normalize   
warnings.filterwarnings( 'ignore' )   
pd.set\_option( 'display.max\_colwidth' , None )   
  
\# 规范化嵌入（可选，但建议用于余弦相似度）  
embeddings = normalize(np.array(embeddings))   
  
\# 创建 FAISS 索引  
dimension = embeddings.shape\[ 1 \]   
index = faiss.IndexFlatL2(dimension)   \# L2 距离，可以使用 IndexFlatIP 进行内积（余弦相似度）  
 index.add(embeddings)   \# 将嵌入添加到 FAISS 索引  
  

\# 嵌入查询   
query = “哪个欧洲国家最大？”

query\_embedding = co.embed(texts=\[query\], model= "embed-english-v3.0" , input\_type= "search\_document" ).embeddings\[ 0 \]   
query\_embedding = normalize(np.array(\[query\_embedding\]))   \# 规范化查询嵌入  
  
\# 搜索最近邻居  
k = 5   \# 最近邻居的数量  
distances, indices = index.search(query\_embedding, k)   
  
\# 格式化并显示结果  
results = pd.DataFrame({   
    'texts' : \[concepts\[i\] for i in indices\[ 0 \]\],   
    'distance' : distances\[ 0 \]   
})   
display(Markdown( f"Query: {query} " ))   
\# 将 DataFrame 转换为 markdown 格式  
def  print\_markdown\_results ( df ):   
    markdown\_text = f"Nearest neighbours:\\n\\n"  
    markdown\_text += "| 文本 | 距离 |\\n"  
    markdown\_text +="|-------|----------|\\n"   
    for \_, row in df.iterrows():   
        markdown\_text += f"| {row\[ 'texts' \]} | {row\[ 'distance' \]: .4 f} |\\n"  
    display(Markdown(markdown\_text))   
  
\# 在 markdown 中显示结果  
print\_markdown\_results(results)

以下是与查询最接近的 5 个匹配项，按其与存储概念中查询嵌入的最小距离排序。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1ZQMcK6peQ6N6WI6MIick1ibM2cc5GYSE670yhDKImatSbv5yia2FEaRHFw/640?wx_fmt=png&from=appmsg)

表示查询与概念相似度的 Top-5 最小距离（图片来自作者）

如图所示，在给定的概念中，法国是此查询的正确匹配。在可视化的嵌入空间中，查询的位置属于“国家”组。

语义搜索的整个过程如下图所示。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1Z03LJnrq32OsyzibnraUEdRkh84afxjLR9B1lHPyhfxokwCubUibzfxOw/640?wx_fmt=png&from=appmsg)

使用文本嵌入进行语义搜索的描述（图片来自作者）

多模态嵌入
-----

文本嵌入已成功用于语义搜索和检索增强生成 (RAG)。为此目的，使用了多种嵌入模型，例如来自OpenAI、Google、Cohere等的模型。同样， Hugging Face平台上提供了多种开源模型，例如all-MiniLM-L6-v2。虽然这些模型对于文本到文本的语义搜索非常有用，但它们无法处理图像数据，而图像数据是商业文档中的重要信息来源。此外，企业通常需要在没有适当元数据的情况下从文档或庞大的图像存储库中快速搜索相关图像。

一些多模态嵌入模型（例如OpenAI 的 CLIP）部分解决了这个问题，该模型将文本和图像连接起来，可用于识别图像中的各种视觉概念并将它们与名称联系起来。但是，它的文本输入能力非常有限，并且在纯文本甚至文本到图像的检索任务中性能较差。

文本和图像嵌入模型的组合也用于将文本和图像数据聚类到单独的空间中；但是，这会导致搜索结果偏向纯文本数据。在多模态 RAG 中，文本嵌入模型和多模态 LLM 的组合用于从文本和图像中回答问题。有关开发多模态 RAG 的详细信息，请阅读我的以下文章。

  

多模态嵌入模型应该能够在单个数据库中包含图像和文本数据，与维护两个单独的数据库相比，这将降低复杂性。这样，模型将优先考虑数据背后的含义，而不是偏向特定模态。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1ZQ8kjYbRxTic16xWAWYEyqqydUnILjmJkWl8lMqmNw2nQ54A2wMdhnEA/640?wx_fmt=png&from=appmsg)

在共享嵌入空间中存储文本和图像嵌入的多模态嵌入模型（图片来自作者）

通过将所有模态存储在单个嵌入空间中，该模型将能够将文本与相关图像连接起来，并检索和比较不同格式的信息。这种统一的方法增强了搜索相关性，并允许更直观地探索共享嵌入空间内的互连信息。

探索业务用例的多模式嵌入模型
--------------

Cohere 最近推出了一个多模态嵌入模型_Embed 3_，它可以从文本和图像生成嵌入并将其存储在统一的嵌入空间中。根据 Cohere 的博客，该模型在各种多模态任务（如零样本、文本转图像、图形和图表、电子商务目录和设计文件等）中表现出色。

在本文中，我将探讨 Cohere 的多模式嵌入模型，该模型适用于文本转图像、文本转文本和图像转图像检索任务，适用于客户使用文本查询或图像从在线产品目录中搜索产品的业务场景。在在线产品目录中使用文本转图像、文本转文本和图像转图像检索为企业和客户带来了多种优势。这种方法允许客户以灵活的方式搜索产品，无论是通过键入查询还是上传图像。例如，看到自己喜欢的商品的客户可以上传照片，然后模型将从目录中检索外观相似的产品以及有关该产品的所有详细信息。同样，客户可以通过描述产品特征而不是使用确切的产品名称来搜索特定产品。

此用例涉及以下步骤。

1.  _演示如何使用LlamaParse_从产品目录中解析多模式数据（文本和图像）。
    
2.  _使用 Cohere 的多模式模型embed-english-v3.0_创建多模式索引。
    
3.  创建一个多模式检索器并针对给定的查询对其进行测试。
    
4.  创建具有提示模板的多模态查询引擎，以查询多模态矢量数据库以进行文本到文本和文本到图像任务（组合）
    
5.  从矢量数据库中检索相关图像和文本，并将其发送到 LLM 以生成最终响应。
    
6.  测试图像到图像的检索任务。
    

我使用 OpenAI 的 DALL-E 图像生成器生成了一个虚构公司的家具目录示例。该目录包含 4 个类别，共 36 张带说明的产品图片。以下是产品目录第一页的快照。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1Zxo1QKDCfN081AUBdBaibHQzqTKzQ8yYzmxYudSUQ7AibM0GIWDRQabAw/640?wx_fmt=png&from=appmsg)

合成产品目录首页（图片由作者提供）

完整的代码和示例数据可以在GitHub上找到。我们来一步一步讨论一下。

Cohere 的嵌入模型的使用方式如下。

model\_name = "embed-english-v3.0"“embed-english-v3.0”  
api\_key = “COHERE\_API\_KEY”  
input\_type\_embed = “search\_document”  #对于图像嵌入，input\_type\_embed = “image”   
\# 创建一个 cohere 客户端。  
co = cohere.Client(api\_key)   
text = \[ 'apple' , 'chair' , 'mango' \]   
embeddings = co.embed(texts= list (text),   
                  model=model\_name,   
                  input\_type=input\_type\_embed).embeddings

可以通过在 Cohere网站上创建一个免费帐户，使用其试用 API 密钥来测试该模型。

为了演示如何提取多模态数据，我使用_LlamaParse_从目录中提取产品图像和文本。这个过程在我之前的文章中有详细介绍。可以在_Llama Cloud 网站__上创建一个帐户来获取 API 密钥，从而使用LlamaParse_。免费 API 密钥允许每天 1000 页的信用额度。

运行本文中的代码需要安装以下库。

!pip install nest-asyncio python-dotenv llama-parse qdrant-client

以下代码从环境文件 (.env _)_加载 Llama Cloud、Cohere 和 OpenAI 的 API 密钥。OpenAI 的多模态 LLM _GPT-4o_用于生成最终响应。

import os  
import time  
import nest\_asyncio  
from typing import List  
from dotenv import load\_dotenv  
  
from llama\_parse import LlamaParse  
from llama\_index.core.schema import ImageDocument, TextNode  
from llama\_index.embeddings.cohere import CohereEmbedding  
from llama\_index.multi\_modal\_llms.openai import OpenAIMultiModal  
from llama\_index.core import Settings  
from llama\_index.core.indices import MultiModalVectorStoreIndex  
from llama\_index.vector\_stores.qdrant import QdrantVectorStore  
from llama\_index.core import StorageContext  
import qdrant\_client  
from llama\_index.core import SimpleDirectoryReader  
\# 加载环境变量  
load\_dotenv()   
nest\_asyncio.apply()   
  
\# 设置 API 密钥  
COHERE\_API\_KEY = os.getenv( "COHERE\_API\_KEY" )   
LLAMA\_CLOUD\_API\_KEY = os.getenv( "LLAMA\_CLOUD\_API\_KEY" )   
OPENAI\_API\_KEY = os.getenv( "OPENAI\_API\_KEY" )

_以下代码使用LlamaParse_从目录中提取文本和图像节点。提取的文本和图像保存到指定路径。

\# 提取文本节点  
def  get\_text\_nodes ( json\_list: List \[ dict \] ) -> List \[TextNode\]:   
    return \[TextNode(text=page\[ "text" \], metadata={ "page" : page\[ "page" \]}) for page in json\_list\]   
  
\# 提取图片节点  
def  get\_image\_nodes ( json\_objs: List \[ dict \], download\_path: str ) -> List \[ImageDocument\]:   
    image\_dicts = parser.get\_images(json\_objs, download\_path=download\_path)   
    return \[ImageDocument(image\_path=image\_dict\[ "path" \]) for image\_dict in image\_dicts\]   
  
\# 将文本节点中的文本保存到文件中  
def  save\_texts\_to\_file ( text\_nodes, file\_path ):   
    texts = \[node.text for node in text\_nodes\]   
    all\_text = "\\n\\n" .join(texts)   
    with  open (file\_path, "w" , encoding= "utf-8" ) as file:   
        file.write(all\_text)   
  
\# 定义文件路径  
FILE\_NAME = "furniture.docx"  
IMAGES\_DOWNLOAD\_PATH = "parsed\_data"   
  
\# 初始化 LlamaParse 解析器  
parser = LlamaParse(   
    api\_key=LLAMA\_CLOUD\_API\_KEY,   
    result\_type= "markdown" ,   
)   
  
\# 解析文档并提取 JSON 数据  
json\_objs = parser.get\_json\_result(FILE\_NAME)   
json\_list = json\_objs\[ 0 \]\[ "pages" \]   
  
#获取文本节点  
text\_nodes = get\_text\_nodes(json\_list)   
  
#将图像提取到指定路径  
image\_documents = get\_image\_nodes(json\_objs, IMAGES\_DOWNLOAD\_PATH)   
  
\# 将提取的文本保存到 .txt 文件  
file\_path = "parsed\_data/extracted\_texts.txt"  
save\_texts\_to\_file(text\_nodes, file\_path)

这是显示其中一个节点的提取文本和元数据的快照。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1Z0XEqNbS00fMibUg5InKlVOIcJ1eqcQOcI5dP3qNp4PGKjwVxNnj2NOQ/640?wx_fmt=png&from=appmsg)

LlamaParse 提取的文本节点（图片来自作者）

我将文本数据保存到_.txt文件中。以下是__.txt_文件中的文本。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1ZWicK2icbQYrP4VS3ttyRT9sEqFDibDjKH04cKxFe1xA6Qnu95bHZbN6mQ/640?wx_fmt=png&from=appmsg)

.txt 文件中存储的文本快照（图片来自作者）

以下是文件夹内解析数据的结构

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1Zu6Pp7pnmEx8sfttuKatL6eBhSpeLL1YZFQEbs4r7bfsNkAVJ7HE4wg/640?wx_fmt=png&from=appmsg)

提取的产品图像及其文字描述

请注意，文本描述与它们各自的图像没有任何联系。其目的是证明嵌入模型可以检索文本以及相关图像以响应查询，这是因为共享的嵌入空间中文本和相关图像彼此靠近存储。

Cohere 的试用 API 允许有限的 API 速率（每分钟 5 次 API 调用）。为了将所有图像嵌入目录中，我创建了以下自定义类，以一定延迟（30 秒，也可以测试更小的延迟）将提取的图像发送到嵌入模型。

delay = 3030   
\# 定义自定义嵌入类，每次嵌入后都有固定的延迟  
class  DelayCohereEmbedding ( CohereEmbedding ):   
    def  get\_image\_embedding\_batch ( self, img\_file\_paths, show\_progress= False ):   
        embeddings = \[\]   
        for img\_file\_path in img\_file\_paths:   
            embedding = self.get\_image\_embedding(img\_file\_path)   
            embeddings.append(embedding)   
            print ( f"sleeping for {delay} seconds" )   
            time.sleep(tsec)   \# 每次嵌入后添加固定的 12 秒延迟  
        return embeddings   
  
\# 在设置中设置自定义嵌入模型  
Settings.embed\_model = DelayCohereEmbedding(   
    api\_key=COHERE\_API\_KEY,   
    model\_name= "embed-english-v3.0"  
 )

以下代码从目录加载已解析的文档并创建多模式_Qdrant_ Vector 数据库和索引（采用自LlamaIndex 实现）。

\# 从目录加载文档   
documents = SimpleDirectoryReader("parsed\_data",   
                                  required\_exts=\[ ".jpg" , ".png" , ".txt" \],   
                                  exclude\_hidden= False ).load\_data()   
  
\# 设置 Qdrant 矢量存储  
client = qdrant\_client.QdrantClient(path= "furniture\_db" )   
text\_store = QdrantVectorStore(client=client, collection\_name= "text\_collection" )   
image\_store = QdrantVectorStore(client=client, collection\_name= "image\_collection" )   
storage\_context = StorageContext.from\_defaults(vector\_store=text\_store, image\_store=image\_store)   
  
\# 创建多模态矢量索引  
index = MultiModalVectorStoreIndex.from\_documents(   
    documents,   
    storage\_context=storage\_context,   
    image\_embed\_model=Settings.embed\_model,   
)

最后，创建一个多模态检索器，从多模态向量数据库中检索匹配的文本和图像节点。检索到的文本节点和图像的数量由_similarity\_top\_k_和_image\_similarity\_top\_k_定义。

retriever\_engine = index.as\_retriever(similarity\_top\_k=4, image\_similarity\_top\_k=4)

让我们测试一下查询“_帮我找一把带金属支架的椅子_”的检索器。辅助函数_display\_images_绘制了检索到的图像。

###测试检索器  
from llama\_index.core.response.notebook\_utils import display\_source\_node  
from llama\_index.core.schema import ImageNode  
import matplotlib.pyplot as plt  

from PIL import Image  
def  display\_images ( file\_list, grid\_rows= 2 , grid\_cols= 3 , limit= 9 ):

    """  
    在网格中的文件路径列表中显示图像。  
    参数：  
        - file\_list：图像文件路径列表。  
        - grid\_rows：网格中的行数。  
        - grid\_cols：网格中的列数。  
        - limit：要显示的最大图像数。  
    """  
     plt.figure(figsize=( 16 , 9 ))   
    count = 0   
      
    for idx, file\_path in  enumerate (file\_list):   
        if os.path.isfile(file\_path) and count < limit:   
            img = Image.打开（file\_path）  
            plt.subplot（grid\_rows，grid\_cols，count + 1）  
            plt.imshow（img）  
            plt.axis（'off'）  
            count += 1  
  
     plt.tight\_layout（）  
    plt.show（）  
  
query = "Find me a chair with metal stands"  
retrieval\_results = tries\_engine.retrieve（query）  
  
retrieved\_image = \[\]   
for res\_node in retrieval\_results:   
    if  isinstance（res\_node.node，ImageNode）：  
        retrieved\_image.append（res\_node.node.metadata \[ “file\_path” \]）  
    else：  
        display\_source\_node（res\_node，source\_length = 200）  
  
display\_images（retrieved\_image）

文本节点和检索器检索到的图像如下所示。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1ZUaZkIBM7XngNZGkDy8aoywWkwAfqL9Nj9lz5h9Siax67bR1FvWp4jGw/640?wx_fmt=png&from=appmsg)

多模态检索器检索的文本节点和图像

此处检索到的文本节点和图像与查询嵌入接近，但并非所有都相关。下一步是将这些文本节点和图像发送到多模态 LLM，以优化选择并生成最终响应。提示模板_qa\_tmpl\_str_指导 LLM 在此选择和响应生成过程中的行为。

import logging  
from llama\_index.core.schema import NodeWithScore, ImageNode, MetadataMode  
  
\# 使用明确指令定义模板  
qa\_tmpl\_str = (   
    "上下文信息如下。\\n"   
    "---------------------\\n"   
    "{context\_str}\\n"   
    "---------------------\\n"   
    "使用提供的上下文和图像（不是先前知识），"   
    "回答查询。仅包括与答案直接相关的图像的图像路径。\\n"   
    "您的响应应格式化为以下形式：\\n"   
    "结果：\[根据上下文提供答案\]\\n"   
    "相关图像路径：仅用逗号分隔的相关图像的图像路径数组\\n"   
    "查询：{query\_str}\\n"   
    "答案："  
 )   
  
qa\_tmpl = PromptTemplate(qa\_tmpl\_str)   
\# 初始化多模态 LLM  
 multimodal\_llm = OpenAIMultiModal(model= "gpt-4o" ,temperature= 0.0 , max\_tokens= 1024 )   
\# 使用检索器和提示模板设置查询引擎  
query\_engine = index.as\_query\_engine(   
    llm=multimodal\_llm,   
    text\_qa\_template=qa\_tmpl,   
    retreiver=retriever\_engine   
)

以下代码通过准备具有有效路径和元数据的图像节点，为提示模板_qa\_tmpl\_str_创建上下文字符串_ctx\_st_ r 。它还将查询字符串嵌入提示模板。然后，将提示模板连同嵌入的上下文一起发送到 LLM 以生成最终响应。

\# 提取底层节点  
nodes = \[node.node for node in retrieval\_results\]   
  
\# 使用有效路径和元数据创建 ImageNode 实例  
image\_nodes = \[\]   
for n in nodes:   
    if  "file\_path"  in n.metadata and n.metadata\[ "file\_path" \].lower().endswith(( '.png' , '.jpg' )):   
        \# 按照 LLM 的预期，添加仅具有路径和 mimetype 的 ImageNode  
        image\_node = ImageNode(   
            image\_path=n.metadata\[ "file\_path" \],   
            image\_mimetype= "image/jpeg"  if n.metadata\[ "file\_path" \].lower().endswith( '.jpg' ) else  "image/png"  
         )   
        image\_nodes.append(NodeWithScore(node=image\_node))   
        login.info( f"ImageNode created for path: {n.metadata\[ 'file\_path' \]} " )   
  
login.info( f"Total ImageNodes ready for LLM: { len (image\_nodes)} " )   
  
\# 为提示创建上下文字符串  
ctx\_str = "\\n\\n" .join(   
    \[n.get\_content(metadata\_mode=MetadataMode.LLM).strip() for n in nodes\]   
)   
  
\# 格式化提示  
fmt\_prompt = qa\_tmpl.格式（context\_str=ctx\_str，query\_str=query）  
  
\# 使用多模式 LLM 生成响应  
llm\_response = multimodal\_llm.complete（  
    prompt=fmt\_prompt，  
    image\_documents=\[image\_node.node for image\_node in image\_nodes\]，   \# 仅传递路径为  

    max\_tokens= 300）

  
\# 将响应转换为文本并处理它  
response\_text = llm\_response.text   \# 从 LLM 响应中提取实际的文本内容  
  
\# 提取“相关图像路径：”后的图像路径  
image\_paths = re.findall(r'Relevant Image Paths:\\s\*(.\*)', response\_text)  
if image\_paths：  
    \# 如果有多个路径，则用逗号分隔路径并删除任何多余的空格  
    image\_paths = \[path.strip() for path in image\_paths\[ 0 \].split( "," )\]   
  
\# 从显示的响应中过滤掉“相关图像路径”部分  
filtered\_response = re.sub( r'Relevant Image Paths:.\*' , '' , response\_text).strip()   
  
display(Markdown( f"\*\*Query\*\*: {query} " ))   
  
\# 打印不带图像路径的过滤响应  
display(Markdown( f" {filtered\_response} " ))   
  
if image\_paths!=\[ '' \]:   
    \# 使用 image\_paths 数组中收集的路径绘制图像  
    display\_images(image\_paths)

LLM 针对上述查询生成的最终（过滤后的）响应如下所示。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1ZW61bhOqickwL5picibrJLxvNeGrhLYzG8kbrRtiakfTOnSHibkBBIVG7C8A/640?wx_fmt=png&from=appmsg)

LLM 的最终（过滤后）回复（图片来自作者）

这表明嵌入模型成功地将文本嵌入与图像嵌入连接起来并检索相关结果，然后通过 LLM 进一步细化。

下面显示了更多测试查询的结果。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1ZYBz66HfeobYF9cInC0fMpKy3skGPnAXwEfDxVDSDQxick5tSnje9zJw/640?wx_fmt=png&from=appmsg)

木制餐桌与木制椅子的搜索结果（图片来自作者）

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1ZEhUdW14icorKWxZ3ZlicuAtjRW6MVDKP2mfKllhKgLz3mUBSOAy6nwEA/640?wx_fmt=png&from=appmsg)

光滑办公桌的搜索结果（图片来自作者）

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1ZUOwu5NxlvRNzGsYPTrpBj5iczK5N1CMb5PE3Ff0ibfgyYe5TlS8xE2bg/640?wx_fmt=png&from=appmsg)

经典、老式床头柜的搜索结果

现在让我们测试多模态嵌入模型以完成图像到图像任务。我们使用不同的产品图像（不在目录中），并使用检索器来获取匹配的产品图像。以下代码使用修改后的辅助函数_display\_images_检索匹配的产品图像。

import matplotlib.pyplot as plt  
from PIL import Image  
import os  
  
def  display\_images ( input\_image\_path,matched\_image\_paths ):   
    """  
    使用适当的标签绘制输入图像以及匹配图像。  
    """   
    \# 要显示的图像总数（输入 + 第一个匹配）  
     total\_images = 1 + len (matched\_image\_paths)   
  
    \# 定义图形大小  
    plt.figure(figsize=( 7 , 7 ))   
  
    \# 显示输入图像  
    plt.subplot( 1 , total\_images, 1 )   
    if os.path.isfile(input\_image\_path):   
        input\_image = Image. open (input\_image\_path)   
        plt.imshow(input\_image)   
        plt.title( "Given Image" )   
        plt.axis( "off" )   
  
    \# 显示匹配图像  
    for idx, img\_path in  enumerate (matched\_image\_paths):   
        if os.path.isfile(img\_path):   
            matches = Image. open (img\_path)   
            plt.subplot( 1 , total\_images, idx + 2 )   
            plt.imshow(matched\_image)   
            plt.title( "Match Found" )   
            plt.axis( "off" )   
  
    plt.tight\_layout()   
    plt.show()   
  
\# 指定路径的示例用法  
input\_image\_path = 'C:/Users/h02317/Downloads/trial2.png'  
  
 retrieval\_results = tries\_engine.image\_to\_image\_retrieve(input\_image\_path)   
tries\_images = \[\]   
for res in retrieval\_results:   
    tries\_images.append(res.node.metadata\[ "file\_path" \])   
  
\# 调用函数并排显示图像  
display\_images(input\_image\_path, tries\_images\[: 2 \])  
  

下面显示了输入和输出（匹配）图像的一些结果。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1Zias64rPdm3gEQmiaZTlPJZq1z0Ijtt9hIwHfI2voIJK5icicCY1CsUj7pQ/640?wx_fmt=png&from=appmsg)

输入图像和由多模态检索器检索到的匹配图像（图片来自作者）

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIof0ibLtncctC3aiaHVbXib1ZBDoSNLpicY6DnW431UBoicadIBDw2oNxGeqyrImYicu6Q4uzFse505FSQ/640?wx_fmt=png&from=appmsg)

输入图像和多模态检索器检索到的匹配图像（图片来自作者）

这些结果表明，这种多模态嵌入模型在文本到文本、文本到图像和图像到图像任务中提供了令人印象深刻的性能。可以进一步探索此模型以用于具有大型文档的多模态 RAG，以增强对各种数据类型的检索体验。

此外，多模态嵌入模型在个性化推荐、内容审核、跨模态搜索引擎和客户服务自动化等各种业务应用中都具有良好的潜力。这些模型可以帮助企业开发更丰富的用户体验和更高效的知识检索系统。