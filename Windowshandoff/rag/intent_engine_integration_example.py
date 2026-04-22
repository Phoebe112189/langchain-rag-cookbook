"""
IntentEngine 集成示例
展示如何在 agentic_rag_us_stock.py 中集成 IntentEngine
"""
from typing import List
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langgraph.graph import MessagesState

# 导入 IntentEngine
from rag.intent_engine import IntentEngine, create_intent_engine

# 假设这是从 agentic_rag_us_stock.py 导入的
# from rag.agentic_rag_us_stock import retriever, multi_query_retriever, graph


def integrate_intent_engine_example():
    """
    集成示例：在 agentic_rag_us_stock.py 中使用 IntentEngine
    """
    
    # ============================================
    # 步骤 1: 初始化 IntentEngine
    # ============================================
    intent_engine = create_intent_engine(
        model="deepseek-chat",
        # api_key 和 base_url 会从环境变量自动读取
    )
    
    # ============================================
    # 步骤 2: 修改 query_gen 节点，使用 IntentEngine
    # ============================================
    def enhanced_query_gen(state: MessagesState):
        """
        增强的查询生成节点，使用 IntentEngine 进行意图识别和查询改写
        """
        user_message = state["messages"][-1]
        user_input = user_message.content if hasattr(user_message, 'content') else str(user_message)
        
        # 获取对话历史（用于解析指代）
        chat_history = state["messages"][:-1]  # 排除当前消息
        
        # 使用 IntentEngine 处理查询（启用所有优化）
        result = intent_engine.process_query(
            user_input,
            chat_history,
            enable_memory=True,  # 启用存量缓存
            enable_rerank=True   # 启用重排序
        )
        
        # 【优化 A】检查是否使用缓存答案
        if result.get('use_cache'):
            logger.info("使用存量答案，跳过检索")
            return {
                "messages": [AIMessage(content=result['cached_answer'])]
            }
        
        # 记录意图和策略
        logger.info(f"意图识别: {result['intent']['intent_type']}")
        logger.info(f"改写策略: {result['strategy']}")
        logger.info(f"清洁查询: {result.get('clean_query', user_input)}")
        logger.info(f"改写后的查询数: {len(result['rewritten_queries'])}")
        
        # 根据策略选择检索工具
        rewritten_queries = result['rewritten_queries']
        
        if result['strategy'] == 'multi_query':
            # 使用 multi_query_retriever
            # 这里需要调用 multi_query_retriever 工具
            # 注意：实际集成时需要根据你的 graph 结构调整
            tool_message = {
                "type": "tool",
                "content": f"使用 multi_query 策略，查询: {', '.join(rewritten_queries)}"
            }
        elif result['strategy'] == 'decomposition':
            # 对于 decomposition，可以顺序检索每个子问题
            tool_message = {
                "type": "tool",
                "content": f"使用 decomposition 策略，子问题: {', '.join(rewritten_queries)}"
            }
        else:  # step_back
            # 对于 step_back，可以同时检索原查询和宏观查询
            tool_message = {
                "type": "tool",
                "content": f"使用 step_back 策略，查询: {rewritten_queries[0] if rewritten_queries else user_input}"
            }
        
        # 返回消息，触发工具调用
        # 实际实现中，这里需要根据你的 graph 结构返回适当的消息格式
        return {"messages": [AIMessage(content=str(tool_message))]}
    
    # ============================================
    # 步骤 3: 完整的集成示例（伪代码）
    # ============================================
    """
    在 agentic_rag_us_stock.py 中的集成方式：
    
    # 1. 在文件顶部导入
    from rag.intent_engine import IntentEngine, create_intent_engine
    
    # 2. 初始化 IntentEngine（在全局作用域）
    intent_engine = create_intent_engine()
    
    # 3. 修改 query_gen 节点
    def enhanced_query_gen(state: MessagesState):
        user_message = state["messages"][-1]
        user_input = user_message.content
        
        # 获取对话历史
        chat_history = state["messages"][:-1]
        
        # 使用 IntentEngine 处理
        result = intent_engine.process_query(user_input, chat_history)
        
        # 根据策略选择工具
        if result['strategy'] == 'multi_query':
            # 调用 multi_query_retriever
            return {
                "messages": [
                    llm.bind_tools([multi_query_retriever]).invoke([
                        HumanMessage(content=f"请使用 multi_query_retriever 检索以下查询: {', '.join(result['rewritten_queries'])}")
                    ])
                ]
            }
        elif result['strategy'] == 'decomposition':
            # 对于 decomposition，可以顺序处理每个子问题
            # 或者并行处理（需要更复杂的逻辑）
            queries_str = ', '.join(result['rewritten_queries'])
            return {
                "messages": [
                    llm.bind_tools([retriever, multi_query_retriever]).invoke([
                        HumanMessage(content=f"请检索以下子问题: {queries_str}")
                    ])
                ]
            }
        else:  # step_back
            # 使用 step_back 查询
            step_back_query = result['rewritten_queries'][0] if result['rewritten_queries'] else user_input
            return {
                "messages": [
                    llm.bind_tools([retriever]).invoke([
                        HumanMessage(content=step_back_query)
                    ])
                ]
            }
    
    # 4. 替换原来的 query_gen 节点
    builder.add_node("query_gen", enhanced_query_gen)
    """
    
    return intent_engine


# ============================================
# 使用示例
# ============================================
if __name__ == "__main__":
    import logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    
    # 创建 IntentEngine
    engine = create_intent_engine()
    
    # 示例 1: 模糊查询（应该使用 multi-query）
    print("=" * 60)
    print("示例 1: 模糊查询")
    print("=" * 60)
    result1 = engine.process_query("AI芯片怎么样？")
    print(f"意图: {result1['intent']['intent_type']}")
    print(f"策略: {result1['strategy']}")
    print(f"改写后的查询: {result1['rewritten_queries']}")
    
    # 示例 2: 复杂查询（应该使用 decomposition）
    print("\n" + "=" * 60)
    print("示例 2: 复杂查询")
    print("=" * 60)
    result2 = engine.process_query("比较台积电和英伟达的AI战略差异")
    print(f"意图: {result2['intent']['intent_type']}")
    print(f"策略: {result2['strategy']}")
    print(f"改写后的查询: {result2['rewritten_queries']}")
    
    # 示例 3: 特定查询（应该使用 step-back）
    print("\n" + "=" * 60)
    print("示例 3: 特定查询")
    print("=" * 60)
    result3 = engine.process_query("台积电2026年Q1毛利率是多少？")
    print(f"意图: {result3['intent']['intent_type']}")
    print(f"策略: {result3['strategy']}")
    print(f"改写后的查询: {result3['rewritten_queries']}")
    
    # 示例 4: 带对话历史的查询（测试指代解析）
    print("\n" + "=" * 60)
    print("示例 4: 带对话历史的查询")
    print("=" * 60)
    chat_history = [
        HumanMessage(content="台积电的AI芯片业务如何？"),
        AIMessage(content="台积电在AI芯片领域表现强劲...")
    ]
    result4 = engine.process_query("它的毛利率是多少？", chat_history)
    print(f"意图: {result4['intent']['intent_type']}")
    print(f"策略: {result4['strategy']}")
    print(f"改写后的查询: {result4['rewritten_queries']}")
    
    # 示例 5: 存量缓存测试（优化 A）
    print("\n" + "=" * 60)
    print("示例 5: 存量缓存测试")
    print("=" * 60)
    test_query = "台积电2026年Q1毛利率是多少？"
    
    # 第一次查询（会进行 RAG）
    result5a = engine.process_query(test_query)
    print(f"第一次查询策略: {result5a['strategy']}")
    print(f"使用缓存: {result5a.get('use_cache', False)}")
    
    # 保存答案到记忆
    engine.save_answer_to_memory(
        query=result5a['clean_query'],
        answer="台积电2026年Q1毛利率为55.2%，超出市场预期。",
        confidence=0.9
    )
    
    # 第二次查询（应该使用缓存）
    result5b = engine.process_query(test_query)
    print(f"第二次查询策略: {result5b['strategy']}")
    print(f"使用缓存: {result5b.get('use_cache', False)}")
    if result5b.get('use_cache'):
        print(f"缓存答案: {result5b.get('cached_answer')}")
    
    # 示例 6: 查询重排序测试（优化 B）
    print("\n" + "=" * 60)
    print("示例 6: 查询重排序测试")
    print("=" * 60)
    queries = [
        "台积电AI芯片业务发展",
        "台积电财务数据",
        "台积电技术路线图"
    ]
    ranked = engine.rerank_queries("台积电AI芯片业务如何？", queries)
    print("重排序结果:")
    for q, score in ranked:
        print(f"  {score:.2f}: {q}")
    
    # 示例 7: LLM 原生指代解析测试（优化 C）
    print("\n" + "=" * 60)
    print("示例 7: LLM 原生指代解析测试")
    print("=" * 60)
    chat_history = [
        HumanMessage(content="台积电的AI芯片业务如何？"),
        AIMessage(content="台积电在AI芯片领域表现强劲...")
    ]
    result7 = engine.contextual_rewrite("它的毛利率是多少？", chat_history)
    print(f"原始查询: 它的毛利率是多少？")
    print(f"清洁查询: {result7.get('clean_query')}")
    print(f"意图类型: {result7.get('intent_type')}")
    
    # 示例 8: 冲突检测
    print("\n" + "=" * 60)
    print("示例 8: 冲突检测")
    print("=" * 60)
    old_answer = "台积电2025年Q4毛利率为53.5%"
    new_delta = "台积电2025年Q4毛利率为55.2%"
    collision = engine.check_knowledge_collision(old_answer, new_delta)
    print(f"是否有冲突: {collision['has_collision']}")
    print(f"冲突类型: {collision['collision_type']}")
    print(f"详情: {collision['details']}")
