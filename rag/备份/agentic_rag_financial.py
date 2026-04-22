"""
金融投研场景的 Agentic RAG
支持基于元数据的智能过滤：公司、日期、文档类型等
"""
import os
from typing import Literal, Optional, Dict, Any

from langchain.tools import tool
from langchain_community.vectorstores import PGVector
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition
from pydantic import BaseModel, Field

# 使用 NVIDIA NV-Embed-v2 嵌入模型
embeddings = NVIDIAEmbeddings(
    model="nvidia/nv-embedqa-e5-v5",
    api_key=os.getenv("NVIDIA_API_KEY"),
    truncate="END"
)

DATABASE_URL = os.getenv("DATABASE_URL")
COLLECTION_NAME = "financial-kb"  # 统一的金融知识库集合

# 初始化向量存储（全局复用）
vector_store = PGVector(
    collection_name=COLLECTION_NAME,
    connection_string=DATABASE_URL,
    use_jsonb=True,  # 支持 JSON 元数据过滤
    embedding_function=embeddings,
)

GENERATE_ANSWER_PROMPT = (
    "You are an assistant for financial research and analysis. "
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

EXTRACT_FILTERS_PROMPT = (
    "You are an AI assistant that extracts structured filters from user queries for financial document retrieval.\n"
    "Analyze the user's question and extract relevant metadata filters.\n\n"
    "User question: {question}\n\n"
    "Extract the following if mentioned:\n"
    "- company: Company name (e.g., '腾讯', '阿里巴巴', 'TENCENT')\n"
    "- year: Year (e.g., 2023, 2024)\n"
    "- quarter: Quarter (e.g., 'Q1', 'Q2', 'Q3', 'Q4')\n"
    "- doc_type: Document type (e.g., '财报', '年报', '研报')\n"
    "- source: Source (e.g., 'public', 'internal')\n\n"
    "Return a JSON object with the extracted filters. If a filter is not mentioned, omit it.\n"
    "Example: {{\"company\": \"腾讯\", \"year\": 2023, \"quarter\": \"Q3\"}}"
)


class MetadataFilters(BaseModel):
    """元数据过滤器"""
    company: Optional[str] = Field(None, description="公司名称")
    year: Optional[int] = Field(None, description="年份")
    quarter: Optional[str] = Field(None, description="季度 (Q1/Q2/Q3/Q4)")
    doc_type: Optional[str] = Field(None, description="文档类型 (财报/年报/研报)")
    source: Optional[str] = Field(None, description="来源 (public/internal)")


def extract_metadata_filters(question: str) -> Dict[str, Any]:
    """
    从用户查询中提取元数据过滤条件
    使用 LLM 理解自然语言查询
    """
    llm = ChatOpenAI(
        model="deepseek-chat",
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
        temperature=0
    )
    
    try:
        # 使用结构化输出提取过滤器
        filter_llm = llm.with_structured_output(MetadataFilters)
        prompt = EXTRACT_FILTERS_PROMPT.format(question=question)
        filters_obj = filter_llm.invoke([HumanMessage(content=prompt)])
        
        # 转换为字典，移除 None 值
        filters = {
            k: v for k, v in filters_obj.dict().items() 
            if v is not None
        }
        
        if filters:
            print(f"🔍 提取的过滤条件: {filters}")
        
        return filters
    except Exception as e:
        print(f"⚠️ 提取过滤条件失败: {e}")
        return {}


# Setup Retriever Tool - 支持元数据过滤
@tool
def retriever(query: str) -> list[str]:
    """
    从金融知识库中检索相关文档。
    自动识别查询中的公司、日期、文档类型等信息进行过滤。
    
    示例：
    - "腾讯 2023 年 Q3 财报的营收数据" → 自动过滤：company=腾讯, year=2023, quarter=Q3
    - "阿里巴巴最新的研报" → 自动过滤：company=阿里巴巴, doc_type=研报
    """
    # 从查询中提取元数据过滤条件
    metadata_filter = extract_metadata_filters(query)
    
    # 构建检索器
    if metadata_filter:
        # 使用元数据过滤的检索器
        vector_retriever = vector_store.as_retriever(
            search_kwargs={
                "k": 5,
                "filter": metadata_filter  # 传递过滤条件
            }
        )
    else:
        # 无过滤条件，全局检索
        vector_retriever = vector_store.as_retriever(search_kwargs={"k": 5})
    
    docs = vector_retriever.invoke(query)
    
    # 返回文档内容，包含元数据信息
    results = []
    for doc in docs:
        metadata_str = f"[{doc.metadata.get('company', 'N/A')} - {doc.metadata.get('year', 'N/A')} {doc.metadata.get('quarter', '')}]"
        results.append(f"{metadata_str}\n{doc.page_content}")
    
    return results


# 使用 DeepSeek 作为聊天模型
llm = ChatOpenAI(
    model="deepseek-chat",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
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

