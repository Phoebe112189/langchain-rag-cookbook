# 🎨 LangGraph Studio 测试指南

## 📌 关于 LangSmith API Key

**重要：LangSmith API Key 是可选的！**

- ✅ **可以忽略警告** - LangGraph Studio 的基本功能不需要 LangSmith API key
- 🔍 **LangSmith 的作用** - 主要用于运行追踪和调试（高级功能）
- 🚀 **不影响测试** - 你可以直接在 Studio 中测试所有功能

**如果你想消除警告（可选）：**
1. 访问 https://smith.langchain.com/ 注册账号
2. 获取 API key
3. 在 `.env` 文件中添加：`LANGSMITH_API_KEY=your_key_here`

---

## 🎯 在 Studio 中测试 agentic_rag_us_stock

### 步骤 1：切换到正确的 Assistant

在 LangGraph Studio 界面中：

1. **查看顶部栏** - 应该显示 "Studio 工作室 / naive_rag"
2. **点击 "New Thread 新帖" 下拉菜单**（或类似的选择器）
3. **选择 `agentic_rag_us_stock`** - 这是用于美股投研的 Assistant

**或者：**
- 在 URL 中直接指定：`https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024&assistant=agentic_rag_us_stock`

### 步骤 2：在 Studio 中直接测试

#### 方法 A：使用 Chat 界面（推荐）

1. **切换到 "Chat 聊天" 标签页**
2. **在输入框中输入测试问题**，例如：
   ```
   根据最新的研报（参考 load_time），分析sndk在 2026 年的核心增长驱动力是什么？
   ```
3. **点击 "Submit 提交"** 或按 Enter
4. **观察执行过程**：
   - 查看工具调用（retriever, multi_query_retriever）
   - 查看检索到的文档
   - 查看最终答案

#### 方法 B：使用 Graph 界面（可视化调试）

1. **保持在 "Graph 图形" 标签页**
2. **在底部输入框输入问题**
3. **点击 "Submit 提交"**
4. **观察图形执行流程**：
   - 节点会按执行顺序高亮
   - 可以看到数据在节点间的流动
   - 可以点击节点查看详细信息

---

## 🧪 三个高难度测试问题

### 测试 1：趋势追踪
```
根据最新的研报（参考 load_time），分析sndk在 2026 年的核心增长驱动力是什么？
```
**预期行为：**
- 调用 `retriever` 工具，使用 `filter_by_latest=True`
- 检索包含 "sndk" 和 "2026" 的文档
- 分析增长驱动力

### 测试 2：关联识别
```
文档中有提到谷歌和英伟达的竞争或合作关系吗？请引用具体的研报内容。
```
**预期行为：**
- 检测到多个实体（谷歌、英伟达）
- 使用 `multi_query_retriever` 进行多角度检索
- 生成关系查询（如 "谷歌 英伟达 关系 合作 竞争"）
- 返回包含具体引用的答案

### 测试 3：细节拷问
```
该公司的毛利率在过去三个季度是如何波动的？
```
**预期行为：**
- 使用标准 `retriever` 检索
- 精准命中包含毛利率数据的文档块
- 返回时间序列分析

---

## 🔍 如何观察检索过程

### 在 Studio 中查看工具调用

1. **执行查询后**，查看右侧面板
2. **展开 "Messages 消息"** 或 "Tool Calls 工具调用"
3. **查看以下信息**：
   - `retriever` - 标准检索工具
   - `multi_query_retriever` - 多查询融合工具
   - 每个工具的输入和输出

### 查看检索到的文档

在工具调用的输出中，你会看到：
- 文档来源（source）
- 加载时间（load_time）
- 文档内容片段

---

## ⚠️ 常见问题

### Q1: 看不到工具调用？
**A:** 
- 确保选择了 `agentic_rag_us_stock` Assistant
- 检查 Graph 标签页，查看节点执行情况
- 查看右侧的 "Messages" 面板

### Q2: 返回 "未找到相关文档"？
**A:**
- 确保已运行数据摄取：`python3 rag/ingestion_custom.py`
- 检查数据库连接是否正常
- 确认集合名称是 `my-documents`

### Q3: 如何查看完整的执行流程？
**A:**
- 使用 Graph 标签页，可以看到完整的执行图
- 点击节点查看详细信息
- 查看右侧的 "Memory 记忆" 标签页

---

## 🚀 快速测试命令

如果你想用命令行测试（不推荐，Studio 更直观）：

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python3 scripts/test_high_difficulty_queries.py
```

但**强烈推荐使用 Studio 界面**，因为：
- ✅ 可视化执行流程
- ✅ 实时查看工具调用
- ✅ 可以调试和修改
- ✅ 更直观易懂

