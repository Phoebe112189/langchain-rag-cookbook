import os
import streamlit as st
import re
import json
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# 1. 导入 RAG 核心逻辑
# 注意：确保 rag 文件夹在 python path 中
from rag.agentic_rag_us_stock import graph, master_entities, DATABASE_URL

# 页面配置
st.set_page_config(
    page_title="美股投研 Agentic RAG",
    page_icon="📈",
    layout="wide"
)

# 加载环境变量
load_dotenv()

# --- 侧边栏：系统状态 ---
with st.sidebar:
    st.title("🎛️ 系统控制台")
    
    # 数据库状态检查
    st.subheader("📡 数据库状态")
    try:
        engine = create_engine(DATABASE_URL)
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        st.success("Connected to Supabase")
    except Exception as e:
        st.error(f"DB Connection Failed: {e}")

    # 实体加载状态
    st.subheader("🏢 实体库状态")
    comp_count = len(master_entities.get("companies", []))
    st.info(f"已加载 {comp_count} 家核心美股公司")
    
    with st.expander("查看所有监控公司"):
        for comp in master_entities.get("companies", []):
            st.text(f"{comp['ticker']} - {comp['name']}")

    # 清除对话历史
    if st.button("🗑️ 清除对话历史"):
        st.session_state.messages = []
        st.rerun()

# --- 主界面 ---
st.title("📈 美股投研智能助理 (v3.9)")
st.caption("支持 2026 研报深度解析、结构化事实溯源及多路召回重排")

# 初始化聊天记录
if "messages" not in st.session_state:
    st.session_state.messages = []

# 显示聊天历史
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "context" in message and message["context"]:
            with st.expander("🔍 查看参考 Context"):
                st.code(message["context"])

# 聊天输入
if prompt := st.chat_input("输入关于美股预测或对比的问题..."):
    # 1. 显示用户消息
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. 调用 RAG 引擎并显示回答
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        info_placeholder = st.empty()
        full_response = ""
        raw_contexts = []
        is_knowledge_aware = False

        # 流式处理 Graph 事件
        with st.status("🚀 正在思考并检索深度研报...", expanded=True) as status:
            for event in graph.stream({"messages": [("user", prompt)]}):
                # 捕获检索节点获取的 Context
                if "retriever" in event:
                    tool_content = event["retriever"]["messages"][0].content
                    raw_contexts.append(tool_content)
                    if "[结构化事实汇总]" in tool_content:
                        is_knowledge_aware = True
                
                # 捕获生成的最终回答
                if "respond" in event:
                    full_response = event["respond"]["messages"][0].content
            
            status.update(label="✅ 分析完成", state="complete", expanded=False)

        # 知识增强提醒
        if is_knowledge_aware:
            info_placeholder.info("💡 系统已检测到结构化事实，正在优先使用元数据增强回答命中率。")

        # 溯源标签高亮处理 (CSS 模拟高亮)
        # 将 (基于结构化元数据) 包装在特殊的 markdown 格式中
        highlighted_response = full_response.replace(
            "(基于结构化元数据)", 
            " :orange-background[(基于结构化元数据)]"
        )
        
        response_placeholder.markdown(highlighted_response)

        # 展示原始上下文
        all_context = "\n---\n".join(raw_contexts)
        with st.expander("🔍 查看本轮检索到的原始 Context 片段"):
            st.markdown(all_context)

        # 保存到会话状态
        st.session_state.messages.append({
            "role": "assistant", 
            "content": highlighted_response,
            "context": all_context
        })
