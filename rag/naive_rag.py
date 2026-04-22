import os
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

from langchain_community.vectorstores import PGVector
from langchain_core.tools import tool
from rag.llm_factory import build_primary_llm
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from rag.embedding_engine import get_embeddings

# Setup vector store
# 使用统一 Embedding Engine（V2 开关由 EMBEDDING_PIPELINE_V2 控制）
embeddings = get_embeddings()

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

# 使用 PGVector 构造函数，而不是 from_documents（避免模块导入时连接数据库）
vector_store = PGVector(
    collection_name=COLLECTION_NAME,
    connection_string=DATABASE_URL,
    use_jsonb=True,
    embedding_function=embeddings,
)


# Setup Retriever Tool
@tool
def retriever(query: str) -> list[str]:
    """Retrieve relevant documents related to Vercel's AI SDK from the vector store based on the query."""
    vector_retriever = vector_store.as_retriever(search_kwargs={"k": 5})
    docs = vector_retriever.invoke(query)
    return docs


# Setup LLM - 使用 DeepSeek（兼容 OpenAI API）
llm = build_primary_llm(
    temperature=0.7,
    tools=[retriever],
    deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
    deepseek_api_key=os.getenv("DEEPSEEK_API_KEY"),
    deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
)


# Setup an agent node
def agent(state: MessagesState):
    response = llm.invoke(state["messages"])
    return {"messages": [response]}


# Setup a tool node
tool_node = ToolNode(tools=[retriever])

# Setup a graph
graph = StateGraph(MessagesState)

graph.add_node("agent", agent)
graph.add_node("tools", tool_node)

graph.add_conditional_edges("agent", tools_condition)
graph.add_edge("tools", "agent")
graph.add_edge(START, "agent")

graph.compile()
