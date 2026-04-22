"""
Intent Engine - 查询意图识别与改写引擎（优化版）
整合 multi-query、decomposition 和 step-back 三种查询改写策略

优化特性：
A. 存量 vs 增量动态路由：智能缓存管理
B. 逻辑权重排序：查询和文档重排序
C. LLM 原生指代解析：上下文感知的查询补全
"""
import os
import json
import re
import logging
from typing import List, Dict, Any, Optional, Literal, Tuple
from pathlib import Path
from datetime import datetime, timedelta
from dotenv import load_dotenv

# 加载环境变量
env_paths = [Path(__file__).parent.parent / ".env", Path(__file__).parent.parent.parent / ".env"]
for env_path in env_paths:
    if env_path.exists():
        try:
            load_dotenv(dotenv_path=env_path, override=False)
        except:
            pass
load_dotenv(override=False)

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage
from rag.llm_factory import build_primary_llm

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class UserMemory:
    """
    用户记忆存储：管理存量答案缓存
    """
    
    def __init__(self, memory_file: Optional[str] = None):
        """
        初始化用户记忆存储
        
        Args:
            memory_file: 记忆文件路径（用于持久化）
        """
        self.memory_file = memory_file or str(Path(__file__).parent.parent / "user_memory.json")
        self.memory: Dict[str, Dict[str, Any]] = self._load_memory()
    
    def _load_memory(self) -> Dict[str, Dict[str, Any]]:
        """从文件加载记忆"""
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                logger.warning(f"加载记忆文件失败: {e}")
        return {}
    
    def _save_memory(self):
        """保存记忆到文件"""
        try:
            with open(self.memory_file, 'w', encoding='utf-8') as f:
                json.dump(self.memory, f, ensure_ascii=False, indent=2)
        except Exception as e:
            logger.error(f"保存记忆文件失败: {e}")
    
    def get(self, query_key: str) -> Optional[Dict[str, Any]]:
        """
        获取记忆中的答案
        
        Args:
            query_key: 查询键（规范化后的查询）
        
        Returns:
            记忆条目，包含 answer, confidence, timestamp 等
        """
        return self.memory.get(query_key)
    
    def set(self, query_key: str, answer: str, confidence: float = 0.8, metadata: Dict[str, Any] = None):
        """
        设置记忆
        
        Args:
            query_key: 查询键
            answer: 答案
            confidence: 置信度
            metadata: 额外元数据
        """
        self.memory[query_key] = {
            "answer": answer,
            "confidence": confidence,
            "timestamp": datetime.now().isoformat(),
            "metadata": metadata or {}
        }
        self._save_memory()
    
    def is_recent(self, memory_entry: Dict[str, Any], hours: int = 24) -> bool:
        """
        检查记忆是否在指定时间内
        
        Args:
            memory_entry: 记忆条目
            hours: 小时数（默认24小时）
        
        Returns:
            是否在时间范围内
        """
        if "timestamp" not in memory_entry:
            return False
        try:
            timestamp = datetime.fromisoformat(memory_entry["timestamp"])
            return datetime.now() - timestamp < timedelta(hours=hours)
        except:
            return False
    
    def _normalize_query(self, query: str) -> str:
        """规范化查询作为键"""
        # 移除多余空格，转换为小写
        return re.sub(r'\s+', ' ', query.strip().lower())


class IntentEngine:
    """
    意图引擎：识别查询类型并应用相应的改写策略（优化版）
    
    支持三种改写策略：
    1. Multi-query: 生成多个查询变体（适用于模糊/简短查询）
    2. Decomposition: 拆解复杂问题为子问题（适用于对比、多步骤推理）
    3. Step-back: 生成更宏观的概念性问题（适用于需要背景知识）
    
    优化特性：
    A. 存量 vs 增量动态路由
    B. 逻辑权重排序
    C. LLM 原生指代解析
    """
    
    def __init__(
        self,
        model: str = "deepseek-chat",
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        temperature: float = 0.3,
        memory_file: Optional[str] = None
    ):
        """
        初始化 Intent Engine
        
        Args:
            model: LLM 模型名称
            api_key: API 密钥（默认从环境变量读取）
            base_url: API 基础 URL（默认从环境变量读取）
            temperature: 温度参数
            memory_file: 用户记忆文件路径
        """
        self.model = model
        self.api_key = api_key or os.getenv("DEEPSEEK_API_KEY")
        self.base_url = base_url or os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
        self.temperature = temperature
        
        # 初始化 LLM（STEP 优先，超时回退 DeepSeek；DeepSeek JSON 模式）
        self.llm = build_primary_llm(
            temperature=self.temperature,
            json_mode_for_deepseek=True,
            deepseek_model=self.model,
            deepseek_api_key=self.api_key,
            deepseek_base_url=self.base_url,
        )
        
        # 初始化用户记忆存储
        self.user_memory = UserMemory(memory_file)
        
        logger.info(f"IntentEngine 初始化完成，使用模型: {self.model}")
    
    def _parse_json_response(self, response_text: str, schema_name: str) -> Dict[str, Any]:
        """
        解析 LLM 的 JSON 响应（DeepSeek 使用 JSON 模式）
        
        Args:
            response_text: LLM 返回的文本
            schema_name: Schema 名称（用于错误提示）
        
        Returns:
            解析后的字典
        """
        # 尝试提取 JSON（可能包含 markdown 代码块）
        json_match = re.search(r'```json\s*(\{.*?\})\s*```', response_text, re.DOTALL)
        if json_match:
            response_text = json_match.group(1)
        else:
            # 尝试直接查找 JSON 对象
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                response_text = json_match.group(0)
        
        try:
            return json.loads(response_text)
        except json.JSONDecodeError as e:
            logger.error(f"解析 {schema_name} JSON 失败: {e}")
            logger.error(f"原始响应: {response_text}")
            # 返回默认值
            if schema_name == "contextual_rewrite":
                return {
                    "intent_type": "vague",
                    "confidence": 0.5,
                    "reasoning": "解析失败",
                    "clean_query": response_text.strip()
                }
            elif schema_name == "multi_query":
                return {"queries": [response_text.strip()]}
            elif schema_name == "decomposition":
                return {"queries": [response_text.strip()]}
            elif schema_name == "step_back":
                return {"query": response_text.strip()}
            return {}
    
    def _check_update_request(self, user_input: str) -> bool:
        """
        检测用户是否要求更新答案
        
        Args:
            user_input: 用户输入
        
        Returns:
            是否要求更新
        """
        update_keywords = ["更新", "刷新", "最新", "重新", "再次", "update", "refresh", "latest", "recheck"]
        return any(keyword in user_input.lower() for keyword in update_keywords)
    
    def contextual_rewrite(
        self,
        user_input: str,
        chat_history: List[BaseMessage] = None
    ) -> Dict[str, Any]:
        """
        【优化 C】上下文感知的查询改写：LLM 原生指代解析
        
        在判断意图的同时，直接输出补全了指代的"清洁查询"
        
        Args:
            user_input: 用户输入
            chat_history: 对话历史
        
        Returns:
            包含 intent_type, confidence, reasoning, clean_query 的字典
        """
        # 构建对话历史上下文
        history_context = ""
        if chat_history:
            recent_history = chat_history[-5:]  # 最近5条消息
            history_texts = []
            for msg in recent_history:
                role = "用户" if isinstance(msg, HumanMessage) else "助手"
                content = msg.content if hasattr(msg, 'content') else str(msg)
                history_texts.append(f"{role}: {content}")
            history_context = "\n".join(history_texts)
        
        prompt = ChatPromptTemplate.from_template("""
你是一个专业的查询意图分析专家。请分析以下用户查询，完成以下任务：

1. **判断查询类型**：
   - vague（模糊型）: 查询简短、模糊，需要从多个角度理解
   - complex（复合型）: 查询包含多个子问题、对比或需要多步推理
   - specific（特定型）: 查询针对特定数值、事实或需要深度背景知识

2. **解析指代**：如果查询中包含指代词（如"它"、"那家公司"、"这个"等），请根据对话历史将其替换为具体的实体名称。

3. **输出清洁查询**：输出一个补全了指代、清晰明确的查询。

**对话历史**（用于解析指代）：
{history_context}

**用户查询**：
{query}

请以 JSON 格式返回结果：
{{
    "intent_type": "vague|complex|specific",
    "confidence": 0.0-1.0,
    "reasoning": "判断理由",
    "clean_query": "补全了指代的清洁查询"
}}

Response must be a valid JSON object.
""")
        
        try:
            messages = [HumanMessage(content=prompt.format(
                query=user_input,
                history_context=history_context or "（无对话历史）"
            ))]
            
            response = self.llm.invoke(messages)
            
            result = self._parse_json_response(response.content, "contextual_rewrite")
            
            # 确保 clean_query 存在
            if "clean_query" not in result:
                result["clean_query"] = user_input
            
            logger.info(f"上下文改写: {result.get('intent_type')} -> {result.get('clean_query')}")
            return result
            
        except Exception as e:
            logger.error(f"上下文改写失败: {e}")
            return {
                "intent_type": "vague",
                "confidence": 0.5,
                "reasoning": f"改写失败: {str(e)}",
                "clean_query": user_input
            }
    
    def multi_query_rewrite(self, query: str, chat_history: List[BaseMessage] = None) -> List[str]:
        """
        Multi-query 改写：生成 3-5 个不同角度的查询变体
        
        Args:
            query: 原始查询（应该是 clean_query）
            chat_history: 对话历史
        
        Returns:
            查询变体列表
        """
        prompt = ChatPromptTemplate.from_template("""
你是一个专业的查询改写专家。请将以下用户查询改写为 3-5 个不同角度的查询变体，以便从向量数据库中检索更多相关文档。

改写原则：
1. 保持核心意图不变
2. 从不同角度表达（技术、市场、财务、战略等）
3. 使用不同的关键词和表达方式
4. 每个变体应该能够独立检索到相关文档

原始查询：{query}

请以 JSON 格式返回结果：
{{
    "queries": ["查询变体1", "查询变体2", "查询变体3", ...]
}}

Response must be a valid JSON object.
""")
        
        try:
            messages = [HumanMessage(content=prompt.format(query=query))]
            response = self.llm.invoke(messages)
            result = self._parse_json_response(response.content, "multi_query")
            queries = result.get("queries", [query])
            logger.info(f"Multi-query 改写: 生成 {len(queries)} 个查询变体")
            return queries[:5]  # 最多返回 5 个
        except Exception as e:
            logger.error(f"Multi-query 改写失败: {e}")
            return [query]
    
    def decomposition_rewrite(self, query: str, chat_history: List[BaseMessage] = None) -> List[str]:
        """
        Decomposition 改写：将复杂问题拆解为子问题
        
        Args:
            query: 原始查询（应该是 clean_query）
            chat_history: 对话历史
        
        Returns:
            子问题列表
        """
        prompt = ChatPromptTemplate.from_template("""
你是一个专业的问题分解专家。请将以下复杂查询拆解为多个可以独立回答的子问题。

分解原则：
1. 识别查询中的多个子问题或对比点
2. 每个子问题应该可以独立检索和回答
3. 保持子问题之间的逻辑关系
4. 子问题数量控制在 3-5 个

原始查询：{query}

请以 JSON 格式返回结果：
{{
    "queries": ["子问题1", "子问题2", "子问题3", ...]
}}

Response must be a valid JSON object.
""")
        
        try:
            messages = [HumanMessage(content=prompt.format(query=query))]
            response = self.llm.invoke(messages)
            result = self._parse_json_response(response.content, "decomposition")
            queries = result.get("queries", [query])
            logger.info(f"Decomposition 改写: 拆解为 {len(queries)} 个子问题")
            return queries[:5]  # 最多返回 5 个
        except Exception as e:
            logger.error(f"Decomposition 改写失败: {e}")
            return [query]
    
    def step_back_rewrite(self, query: str, chat_history: List[BaseMessage] = None) -> str:
        """
        Step-back 改写：生成更宏观的概念性问题
        
        Args:
            query: 原始查询（应该是 clean_query）
            chat_history: 对话历史
        
        Returns:
            改写后的宏观查询
        """
        prompt = ChatPromptTemplate.from_template("""
你是一个专业的查询改写专家。请将以下特定查询改写为更宏观、更概念性的问题，以便检索到更多背景知识和相关文档。

改写原则：
1. 提取查询中的核心概念和主题
2. 将具体问题提升到更宏观的层面
3. 关注背景知识、原理、趋势等
4. 保持与原始查询的相关性

原始查询：{query}

请以 JSON 格式返回结果：
{{
    "query": "改写后的宏观查询"
}}

Response must be a valid JSON object.
""")
        
        try:
            messages = [HumanMessage(content=prompt.format(query=query))]
            response = self.llm.invoke(messages)
            result = self._parse_json_response(response.content, "step_back")
            rewritten_query = result.get("query", query)
            logger.info(f"Step-back 改写: {rewritten_query}")
            return rewritten_query
        except Exception as e:
            logger.error(f"Step-back 改写失败: {e}")
            return query
    
    def rerank_queries(
        self,
        original_query: str,
        rewritten_queries: List[str],
        top_k: int = 3
    ) -> List[Tuple[str, float]]:
        """
        【优化 B】逻辑权重排序：根据查询变体与原始意图的相似度排序
        
        Args:
            original_query: 原始查询
            rewritten_queries: 改写后的查询列表
            top_k: 返回前 k 个查询
        
        Returns:
            排序后的查询列表，每个元素为 (query, score) 元组
        """
        if not rewritten_queries:
            return []
        
        prompt = ChatPromptTemplate.from_template("""
请评估以下查询变体与原始查询的相似度和相关性。

**原始查询**：{original_query}

**查询变体**：
{queries_list}

请为每个查询变体打分（0.0-1.0），分数越高表示与原始意图越相似、越核心。

请以 JSON 格式返回结果：
{{
    "scores": [
        {{"query": "查询1", "score": 0.9}},
        {{"query": "查询2", "score": 0.7}},
        ...
    ]
}}

Response must be a valid JSON object.
""")
        
        queries_list = "\n".join([f"{i+1}. {q}" for i, q in enumerate(rewritten_queries)])
        
        try:
            messages = [HumanMessage(content=prompt.format(
                original_query=original_query,
                queries_list=queries_list
            ))]
            
            response = self.llm.invoke(messages)
            
            result = self._parse_json_response(response.content, "rerank")
            scores = result.get("scores", [])
            
            # 构建查询-分数映射
            query_scores = {}
            for item in scores:
                query_scores[item.get("query", "")] = item.get("score", 0.5)
            
            # 为没有评分的查询设置默认分数
            scored_queries = []
            for q in rewritten_queries:
                score = query_scores.get(q, 0.5)
                scored_queries.append((q, score))
            
            # 按分数排序
            scored_queries.sort(key=lambda x: x[1], reverse=True)
            
            logger.info(f"查询重排序完成: 返回前 {top_k} 个查询")
            return scored_queries[:top_k]
            
        except Exception as e:
            logger.error(f"查询重排序失败: {e}")
            # 返回原始顺序，默认分数
            return [(q, 0.5) for q in rewritten_queries[:top_k]]
    
    def rerank_documents(
        self,
        original_query: str,
        documents: List[Dict[str, Any]],
        top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """
        【优化 B】文档重排序：根据文档与核心逻辑的相关性排序
        
        Args:
            original_query: 原始查询
            documents: 文档列表，每个文档包含 content 和 metadata
            top_k: 返回前 k 个文档
        
        Returns:
            排序后的文档列表，每个文档包含 weight 字段
        """
        if not documents:
            return []
        
        # 简化版：使用查询关键词匹配
        # 完整版可以使用更复杂的语义相似度计算
        
        query_keywords = set(re.findall(r'\b\w+\b', original_query.lower()))
        
        scored_docs = []
        for doc in documents:
            content = doc.get("content", "") or doc.get("page_content", "")
            metadata = doc.get("metadata", {})
            
            # 计算关键词匹配度
            content_words = set(re.findall(r'\b\w+\b', content.lower()))
            keyword_overlap = len(query_keywords & content_words)
            keyword_score = keyword_overlap / max(len(query_keywords), 1)
            
            # 检查是否包含结构化事实（优先级更高）
            fact_weight = 2.0 if "[结构化事实汇总]" in content else 1.0
            
            # 综合权重
            weight = keyword_score * fact_weight
            
            doc_copy = doc.copy()
            doc_copy["weight"] = weight
            scored_docs.append(doc_copy)
        
        # 按权重排序
        scored_docs.sort(key=lambda x: x.get("weight", 0), reverse=True)
        
        logger.info(f"文档重排序完成: 返回前 {top_k} 个文档")
        return scored_docs[:top_k]
    
    def process_query(
        self,
        user_input: str,
        chat_history: List[BaseMessage] = None,
        enable_memory: bool = True,
        enable_rerank: bool = True
    ) -> Dict[str, Any]:
        """
        核心处理函数：完整的查询处理流程（优化版）
        
        流程：
        1. 【优化 C】Contextual Rewrite: LLM 原生指代解析 + 意图分类
        2. 【优化 A】存量检查: 如果是 specific 类型，检查 user_memory
        3. Rewrite: 根据类型应用相应的改写策略
        4. 【优化 B】Rerank: 对查询和文档进行重排序
        
        Args:
            user_input: 用户输入
            chat_history: 对话历史（用于解析指代）
            enable_memory: 是否启用记忆缓存
            enable_rerank: 是否启用重排序
        
        Returns:
            包含改写结果的字典
        """
        logger.info(f"处理查询: {user_input}")
        
        # 【优化 C】第一步：上下文感知的查询改写（LLM 原生指代解析）
        contextual_result = self.contextual_rewrite(user_input, chat_history)
        clean_query = contextual_result.get("clean_query", user_input)
        intent_type = contextual_result.get("intent_type", "vague")
        confidence = contextual_result.get("confidence", 0.5)
        
        # 【优化 A】第二步：存量 vs 增量动态路由
        use_cached_answer = False
        cached_answer = None
        
        if enable_memory and intent_type == "specific":
            # 检查是否要求更新
            requires_update = self._check_update_request(user_input)
            
            if not requires_update:
                # 检查存量答案
                query_key = self.user_memory._normalize_query(clean_query)
                memory_entry = self.user_memory.get(query_key)
                
                if memory_entry:
                    # 检查置信度和时间
                    mem_confidence = memory_entry.get("confidence", 0)
                    is_recent = self.user_memory.is_recent(memory_entry, hours=24)
                    
                    if mem_confidence >= 0.8 and is_recent:
                        use_cached_answer = True
                        cached_answer = memory_entry.get("answer")
                        logger.info(f"使用存量答案（置信度: {mem_confidence:.2f}, 时间: {memory_entry.get('timestamp')}）")
        
        # 如果使用缓存答案，直接返回
        if use_cached_answer:
            return {
                "intent": contextual_result,
                "rewritten_queries": [clean_query],
                "strategy": "cached",
                "original_query": user_input,
                "clean_query": clean_query,
                "cached_answer": cached_answer,
                "use_cache": True
            }
        
        # 第三步：根据意图类型应用改写策略
        rewritten_queries = []
        strategy = None
        
        if intent_type == "vague":
            rewritten_queries = self.multi_query_rewrite(clean_query, chat_history)
            strategy = "multi_query"
        elif intent_type == "complex":
            rewritten_queries = self.decomposition_rewrite(clean_query, chat_history)
            strategy = "decomposition"
        else:  # specific
            step_back_query = self.step_back_rewrite(clean_query, chat_history)
            rewritten_queries = [clean_query, step_back_query]
            strategy = "step_back"
        
        # 【优化 B】第四步：查询重排序
        if enable_rerank and len(rewritten_queries) > 1:
            ranked_queries = self.rerank_queries(clean_query, rewritten_queries, top_k=3)
            rewritten_queries = [q for q, _ in ranked_queries]
            logger.info(f"查询重排序: 保留 {len(rewritten_queries)} 个核心查询")
        
        result = {
            "intent": contextual_result,
            "rewritten_queries": rewritten_queries,
            "strategy": strategy,
            "original_query": user_input,
            "clean_query": clean_query,
            "use_cache": False
        }
        
        logger.info(f"查询处理完成: 策略={strategy}, 生成查询数={len(rewritten_queries)}")
        return result
    
    def save_answer_to_memory(
        self,
        query: str,
        answer: str,
        confidence: float = 0.8,
        metadata: Dict[str, Any] = None
    ):
        """
        【优化 A】保存答案到记忆
        
        Args:
            query: 查询（应该是 clean_query）
            answer: 答案
            confidence: 置信度
            metadata: 额外元数据
        """
        query_key = self.user_memory._normalize_query(query)
        self.user_memory.set(query_key, answer, confidence, metadata)
        logger.info(f"答案已保存到记忆: {query_key}")
    
    def check_knowledge_collision(
        self,
        old_answer: str,
        new_delta: str
    ) -> Dict[str, Any]:
        """
        冲突预警接口：检查新旧知识之间的逻辑碰撞
        
        Args:
            old_answer: 之前的回答（存量知识）
            new_delta: 新的信息（增量知识）
        
        Returns:
            冲突检测结果
        """
        prompt = ChatPromptTemplate.from_template("""
请分析以下两段文本是否存在逻辑冲突或矛盾：

**之前的回答（存量知识）**：
{old_answer}

**新的信息（增量知识）**：
{new_delta}

请以 JSON 格式返回分析结果：
{{
    "has_collision": true/false,
    "collision_type": "contradiction|inconsistency|update|none",
    "details": "冲突详情说明"
}}

Response must be a valid JSON object.
""")
        
        try:
            messages = [HumanMessage(content=prompt.format(old_answer=old_answer, new_delta=new_delta))]
            response = self.llm.invoke(messages)
            result = self._parse_json_response(response.content, "collision")
            return result
        except Exception as e:
            logger.error(f"冲突检测失败: {e}")
            return {
                "has_collision": False,
                "collision_type": "none",
                "details": f"检测失败: {str(e)}"
            }


# 便捷函数：创建默认的 IntentEngine 实例
def create_intent_engine(
    model: str = "deepseek-chat",
    api_key: Optional[str] = None,
    base_url: Optional[str] = None,
    memory_file: Optional[str] = None
) -> IntentEngine:
    """
    创建默认的 IntentEngine 实例
    
    Args:
        model: 模型名称
        api_key: API 密钥
        base_url: API 基础 URL
        memory_file: 记忆文件路径
    
    Returns:
        IntentEngine 实例
    """
    return IntentEngine(model=model, api_key=api_key, base_url=base_url, memory_file=memory_file)
