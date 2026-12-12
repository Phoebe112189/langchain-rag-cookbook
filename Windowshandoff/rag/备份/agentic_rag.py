import os
from typing import Literal
from pathlib import Path
from dotenv import load_dotenv

# 显式加载环境变量（支持父目录的 .env 文件）
# 优雅处理：如果文件不存在或无法访问，不会报错
env_paths = [
    Path(__file__).parent.parent / ".env",  # langchain-rag-cookbook/.env
    Path(__file__).parent.parent.parent / ".env",  # langchainRAG/.env
]
for env_path in env_paths:
    if env_path.exists():
        try:
            load_dotenv(dotenv_path=env_path, override=False)
        except (PermissionError, OSError):
            pass  # 如果无法访问，跳过
load_dotenv(override=False)  # 也尝试当前目录的 .env（如果存在）

from langchain.tools import tool
from langchain_community.vectorstores import PGVector
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition
from pydantic import BaseModel, Field

# 使用 NVIDIA NV-Embed-v2 嵌入模型（必须与 ingestion.py 一致）
embeddings = NVIDIAEmbeddings(
    model="nvidia/nv-embedqa-e5-v5",  # NV-Embed-v2
    api_key=os.getenv("NVIDIA_API_KEY"),
    truncate="END"
)

COLLECTION_NAME = "ai-sdk-docs"
DATABASE_URL = os.getenv("DATABASE_URL")

# 防御性检查：确保 DATABASE_URL 不为空
if not DATABASE_URL:
    raise ValueError(
        "DATABASE_URL 环境变量未设置。请检查 .env 文件是否包含 DATABASE_URL，"
        "格式：DATABASE_URL=postgresql://user:password@host:port/database"
    )

# 兼容性处理：将 postgres:// 替换为 postgresql://（SQLAlchemy 2.0+ 要求）
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

vector_store = PGVector(
    collection_name=COLLECTION_NAME,
    connection_string=DATABASE_URL,
    use_jsonb=True,
    embedding_function=embeddings,
)

GENERATE_ANSWER_PROMPT = (
    "You are an assistant for question-answering tasks. "
    "Use the following pieces of retrieved context to answer the question. "
    "If you don't know the answer, just say that you don't know. \n"
    "Question: {question} \n"
    "Context: {context}"
)

GRADE_PROMPT = (
    "You are a grader assessing relevance of a retrieved document to a user question. \n "
    "Here is the retrieved document: \n\n {context} \n\n"
    "Here is the user question: {question} \n"
    "If the document contains keyword(s) or semantic meaning related to the user question, grade it as relevant. \n"
    "Give a binary score 'yes' or 'no' score to indicate whether the document is relevant to the question."
)

REWRITE_QUESTION_PROMPT = (
    "Look at the input and try to reason about the underlying semantic intent / meaning.\n"
    "Here is the initial question:"
    "\n ------- \n"
    "{question}"
    "\n ------- \n"
    "Formulate an improved question:"
)


# Setup Retriever Tool
# =========================================================
# 核心检索工具组：图谱事实 + 语义向量
# =========================================================

@tool
def graph_fact_retriever(query: str) -> str:
    """
    【图谱检索】专门用于查询金融事实、财务预测、公司间关系和具体财务指标（如PE、营收）。
    当你需要精确数字或确认实体之间的关联（例如：A公司持股B公司）时，必须使用此工具。
    """
    # 注意：这里的逻辑应该是调用 Neo4j 查询
    # 这里是一个伪代码占位，实际运行时会执行 Cypher 查询
    # 结合你的 tagblueprint.md，这里会处理别名映射（如 SNDK -> WDC）
    
    # 实际开发时，这里会连接 driver 并执行 session.run(...)
    return "从知识图谱中提取的事实：[此处连接 Neo4j 获取 DocETL 加工后的数据]"


@tool
def semantic_vector_retriever(query: str) -> list[str]:
    """
    【向量检索】用于检索研报中的详细描述、分析师观点、行业背景以及不包含在图谱中的长文本。
    当问题涉及“为什么”、“如何看待”、“行业趋势”等描述性内容时，使用此工具。
    """
    # 继承你之前的 PGVector 逻辑
    # 注意：COLLECTION_NAME 需确保与 ingestion_financial.py 一致
    vector_retriever = vector_store.as_retriever(search_kwargs={"k": 5})
    docs = vector_retriever.invoke(query)
    
    # 返回 page_content 列表供 LLM 处理
    return [doc.page_content for doc in docs]


# =========================================================
# LangGraph 节点绑定逻辑 (更新版)
# =========================================================

def generate_retrieval_query_or_respond(state: MessagesState):
    """
    根据用户问题，智能决定是查图谱、查向量，还是直接回答。
    """
    # 将两个核心工具绑定到 LLM
    tools = [semantic_vector_retriever, graph_fact_retriever]
    llm_with_tools = llm.bind_tools(tools)
    
    response = llm_with_tools.invoke(state["messages"])
    
    # LangGraph 会根据 response.tool_calls 自动决定下一步走向
    return {"messages": [response]}


# 使用 DeepSeek 作为聊天模型（兼容 OpenAI API）
llm = ChatOpenAI(
    model="deepseek-chat",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),  # 注意：必须加 /v1
    temperature=0.7
)


def generate_retrieval_query_or_respond(state: MessagesState):
    llm_with_retriever = llm.bind_tools([retriever])
    response = llm_with_retriever.invoke(state["messages"])
    return {"messages": [response]}


class Grade(BaseModel):
    binary_score: str = Field(
        description="Relevance score: 'yes' if relevant, or 'no' if not relevant"
    )


def grade_documents(
    state: MessagesState,
) -> Literal["generate_answer", "rewrite_question"]:
    question = state["messages"][0].content
    retrieved_documents = state["messages"][-1].content

    prompt = GRADE_PROMPT.format(context=retrieved_documents, question=question)
    grade_llm = llm.with_structured_output(Grade)
    response = grade_llm.invoke([HumanMessage(content=prompt)])
    grade = response.binary_score

    if grade == "yes":
        return "generate_answer"
    else:
        return "rewrite_question"


def generate_answer(state: MessagesState):
    question = state["messages"][0].content
    retrieved_documents = state["messages"][-1].content
    prompt = GENERATE_ANSWER_PROMPT.format(
        question=question, context=retrieved_documents
    )
    response = llm.invoke([HumanMessage(content=prompt)])
    return {"messages": [response]}


def rewrite_question(state: MessagesState):
    question = state["messages"][0].content
    prompt = REWRITE_QUESTION_PROMPT.format(question=question)
    response = llm.invoke([HumanMessage(content=prompt)])
    return {"messages": [HumanMessage(content=response.content)]}


builder = StateGraph(MessagesState)

builder.add_node(
    "generate_retrieval_query_or_respond", generate_retrieval_query_or_respond
)
builder.add_node("generate_answer", generate_answer)
builder.add_node("rewrite_question", rewrite_question)
builder.add_node("retriever", ToolNode(tools=[retriever]))

builder.add_edge(START, "generate_retrieval_query_or_respond")
builder.add_conditional_edges(
    "generate_retrieval_query_or_respond",
    tools_condition,
    {"tools": "retriever", END: END},
)
builder.add_conditional_edges("retriever", grade_documents)
builder.add_edge("rewrite_question", "generate_retrieval_query_or_respond")
builder.add_edge("generate_answer", END)

graph = builder.compile()
