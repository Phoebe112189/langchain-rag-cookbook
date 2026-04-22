"""
自定义数据摄取脚本 - 加载本地 Markdown 文件
使用方法：将你的 Markdown 文件放到 documents/ 文件夹中
"""
import os
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

# 加载 .env 文件（支持父目录的 .env）
load_dotenv(dotenv_path=Path(__file__).parent.parent.parent / ".env")
load_dotenv()  # 也尝试当前目录的 .env

from langchain.indexes import SQLRecordManager, index
from langchain_community.document_loaders import DirectoryLoader, UnstructuredMarkdownLoader
from langchain_community.vectorstores import PGVector
from langchain_experimental.text_splitter import SemanticChunker
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings
from rich import print

# 配置：你的文档所在文件夹
DOCUMENTS_FOLDER = "documents"  # 把你的 Markdown 文件放这里

print(f"📂 从文件夹加载文档: {DOCUMENTS_FOLDER}")

# 方法1：加载文件夹中的所有 Markdown 文件
loader = DirectoryLoader(
    DOCUMENTS_FOLDER,
    glob="**/*.md",  # 递归查找所有 .md 文件
    loader_cls=UnstructuredMarkdownLoader,
    show_progress=True
)

# 方法2：如果是单个文件（取消注释使用）
# from langchain_community.document_loaders import UnstructuredMarkdownLoader
# loader = UnstructuredMarkdownLoader("path/to/your/document.md")

# 方法3：如果是 PDF 文件（取消注释使用）
# from langchain_community.document_loaders import PyPDFLoader
# loader = PyPDFLoader("path/to/your/document.pdf")

# 方法4：如果是 Word 文档（取消注释使用）
# from langchain_community.document_loaders import Docx2txtLoader
# loader = Docx2txtLoader("path/to/your/document.docx")

try:
    docs = loader.load()
    print(f"✅ 加载了 {len(docs)} 个文档")
    
    # 指令 B：为每个文档添加 load_time 元数据（ISO 格式时间戳）
    load_time = datetime.now().isoformat()
    for doc in docs:
        if "load_time" not in doc.metadata:
            doc.metadata["load_time"] = load_time
    
    print(f"✅ 已为所有文档添加 load_time 元数据: {load_time}")
    
except Exception as e:
    print(f"❌ 加载失败: {e}")
    print(f"\n💡 请确保:")
    print(f"   1. {DOCUMENTS_FOLDER} 文件夹存在")
    print(f"   2. 文件夹中有 .md 文件")
    print(f"   3. 已安装: pip install unstructured")
    exit(1)

# 使用 NVIDIA NV-Embed-v2 嵌入模型
embeddings = NVIDIAEmbeddings(
    model="nvidia/nv-embedqa-e5-v5",
    api_key=os.getenv("NVIDIA_API_KEY"),
    truncate="END"
)

# 指令 A：优化语义分块器配置，减少过长块
print("🔪 正在分割文档...")
print("   配置：breakpoint_threshold_amount=60 (降低阈值，更精细分割)")
print("   限制：max_chunk_size=1200 (最大块长度限制)")

# 第一步：使用优化后的 SemanticChunker 进行语义分割
semantic_splitter = SemanticChunker(
    embeddings=embeddings,
    add_start_index=True,
    breakpoint_threshold_type="gradient",
    breakpoint_threshold_amount=60,  # 从 75 降低到 60，使分割更精细
    min_chunk_size=500,
)

chunks = semantic_splitter.split_documents(docs)
print(f"✅ 语义分割完成，生成 {len(chunks)} 个块")

# 第二步：对过长的块进行二次分割（max_chunk_size=1200）
max_chunk_size = 1200
chunk_overlap = 200
long_chunks = [c for c in chunks if len(c.page_content) > max_chunk_size]

if long_chunks:
    print(f"⚠️  发现 {len(long_chunks)} 个过长块（>{max_chunk_size} 字符），进行二次分割...")
    
    # 使用 RecursiveCharacterTextSplitter 分割过长的块
    recursive_splitter = RecursiveCharacterTextSplitter(
        chunk_size=max_chunk_size,
        chunk_overlap=chunk_overlap,
        add_start_index=True,
    )
    
    final_chunks = []
    for chunk in chunks:
        if len(chunk.page_content) > max_chunk_size:
            # 分割过长块，保留元数据
            sub_chunks = recursive_splitter.split_documents([chunk])
            # 确保子块继承父块的元数据
            for sub_chunk in sub_chunks:
                sub_chunk.metadata.update(chunk.metadata)
                # 标记这是二次分割的块
                sub_chunk.metadata["split_type"] = "recursive"
            final_chunks.extend(sub_chunks)
        else:
            chunk.metadata["split_type"] = "semantic"
            final_chunks.append(chunk)
    
    chunks = final_chunks
    print(f"✅ 二次分割完成，最终生成 {len(chunks)} 个块")
else:
    print(f"✅ 所有块长度都在限制内（≤{max_chunk_size} 字符）")
    for chunk in chunks:
        chunk.metadata["split_type"] = "semantic"

# 显示统计信息
chunk_lengths = [len(c.page_content) for c in chunks]
avg_length = sum(chunk_lengths) / len(chunk_lengths) if chunk_lengths else 0
max_length = max(chunk_lengths) if chunk_lengths else 0
min_length = min(chunk_lengths) if chunk_lengths else 0
over_limit = sum(1 for l in chunk_lengths if l > max_chunk_size)

print(f"\n📊 块长度统计:")
print(f"   - 总块数: {len(chunks)}")
print(f"   - 平均长度: {avg_length:.0f} 字符")
print(f"   - 最短: {min_length} 字符")
print(f"   - 最长: {max_length} 字符")
print(f"   - 超过 {max_chunk_size} 字符: {over_limit} 个 ({over_limit/len(chunks)*100:.1f}%)")

if over_limit == 0:
    print(f"   ✅ 所有块都在限制内！")
else:
    print(f"   ⚠️  仍有 {over_limit} 个块超过限制")

# 显示前3个块的示例
print(f"\n📋 前3个块示例:")
for i, c in enumerate(chunks[:3]):
    print(f"  块 {i+1} 长度: {len(c.page_content)} 字符 (类型: {c.metadata.get('split_type', 'unknown')})")

# 配置向量数据库
COLLECTION_NAME = "my-documents"  # 你的文档集合名称
DATABASE_URL = os.getenv("DATABASE_URL")

vector_store = PGVector.from_documents(
    documents=[],
    embedding=embeddings,
    connection_string=DATABASE_URL,
    collection_name=COLLECTION_NAME,
    create_extension=True,
    use_jsonb=True,
)

# 使用索引 API 进行智能更新
print("📊 正在建立索引...")
namespace = f"pgvector/{COLLECTION_NAME}"
record_manager = SQLRecordManager(namespace=namespace, db_url=DATABASE_URL)
record_manager.create_schema()

result = index(
    docs_source=chunks,
    record_manager=record_manager,
    vector_store=vector_store,
    cleanup="incremental",  # 增量更新：新增、更新、删除
    source_id_key="source",
    key_encoder="sha512",
)

print()
print("="*60)
print("🎉 数据摄取完成！")
print("="*60)
print(f"✅ 新增: {result['num_added']}")
print(f"🔄 更新: {result['num_updated']}")
print(f"⏭️  跳过: {result['num_skipped']}")
print(f"🗑️  删除: {result['num_deleted']}")
print()
print("下一步：")
print(f"  1. 修改 RAG 配置使用集合名称: {COLLECTION_NAME}")
print(f"  2. 启动服务: langgraph dev")

