# 🚀 LangGraph 可视化调试环境 - 快速启动

## ✅ 已完成的配置

1. ✅ 创建了 `agentic_rag_us_stock.py` - 支持关系识别和增强检索
2. ✅ 更新了 `langgraph.json` - 注册了新的 assistant
3. ✅ 创建了测试脚本 `test_high_difficulty_queries.py`
4. ✅ 创建了启动脚本 `start_langgraph_and_test.sh`

---

## 🎯 三个高难度测试问题

### 1. 趋势追踪
```
根据最新的研报（参考 load_time），分析sndk在 2026 年的核心增长驱动力是什么？
```

### 2. 关联识别
```
文档中有提到谷歌和英伟达的竞争或合作关系吗？请引用具体的研报内容。
```

### 3. 细节拷问
```
该公司的毛利率在过去三个季度是如何波动的？
```

---

## 🚀 启动步骤

### 方法1：使用自动化脚本（最简单）

**终端1：启动服务**
```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
./scripts/start_langgraph_and_test.sh
```

**终端2：运行测试**
```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python3 scripts/test_high_difficulty_queries.py
```

### 方法2：手动启动

**步骤1：启动 LangGraph 服务**
```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
langgraph dev
```

**预期输出：**
```
Ready!
- API: http://127.0.0.1:2024
- Docs: http://127.0.0.1:2024/docs
- LangGraph Studio: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
```

**步骤2：在新终端运行测试**
```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python3 scripts/test_high_difficulty_queries.py
```

---

## 🎨 使用 LangGraph Studio（可视化调试）

### 访问地址

```
https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
```

### 使用步骤

1. **打开 LangGraph Studio**
   - 在浏览器中访问上面的链接
   - 确保 LangGraph 服务正在运行

2. **选择 Assistant**
   - 选择 `agentic_rag_us_stock`
   - 这是专门为美股投研优化的版本

3. **输入测试查询**
   - 复制上面的三个测试问题
   - 逐个测试，观察执行流程

4. **观察执行过程**
   - 查看流程图
   - 观察每个节点的执行
   - 查看中间结果和工具调用

5. **分析结果**
   - 查看最终答案
   - 检查检索到的文档
   - 评估检索质量

---

## 📊 预期观察点

### 测试1：趋势追踪

**观察点：**
- ✅ 是否识别了 "最新" 关键词
- ✅ 是否使用了 `filter_by_latest` 参数
- ✅ 是否提取了实体（SNDK, 2026）
- ✅ 是否生成了多查询角度
- ✅ 返回的结果是否按时间排序
- ✅ 答案是否包含具体的增长驱动力

### 测试2：关联识别

**观察点：**
- ✅ 是否识别了多个实体（谷歌、英伟达）
- ✅ 是否触发了多查询融合
- ✅ 是否生成了关系查询（竞争、合作）
- ✅ 是否跨文档检索到相关信息
- ✅ 答案是否包含具体引用

### 测试3：细节拷问

**观察点：**
- ✅ 是否精准命中相关块
- ✅ 块大小是否合理（< 1200 字符）
- ✅ 是否包含完整的财务数据
- ✅ 是否返回了时间序列数据
- ✅ 答案是否清晰展示波动趋势

---

## 🔍 检索过程分析

### 工具调用记录

测试脚本会显示：
- 调用了哪些工具
- 每个工具的输入参数
- 检索到的文档数量
- 工具执行顺序

### 多查询融合

对于复杂查询，系统会：
1. 提取实体（公司、时间、指标）
2. 生成多个查询角度
3. 融合检索结果
4. 去重和排序

---

## 📝 测试报告模板

```
测试1：趋势追踪
- 实体识别：SNDK, 2026
- 查询生成：2 个角度
- 检索结果：5 个文档
- 时间过滤：是
- 答案质量：优秀

测试2：关联识别
- 实体识别：谷歌、英伟达
- 多查询：是（3 个角度）
- 关系识别：成功
- 跨文档：是
- 引用准确性：高

测试3：细节拷问
- 块命中：精准
- 块大小：平均 850 字符
- 数据完整性：完整
- 时间序列：清晰
```

---

## ⚠️ 故障排除

### 问题1：服务无法启动

**检查：**
```bash
# 确保在正确的目录
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook

# 检查 .env 文件
ls -la ../.env

# 检查依赖
pip list | grep langgraph
```

### 问题2：Assistant 未找到

**检查：**
```bash
# 查看 langgraph.json
cat langgraph.json

# 应该包含：
# "agentic_rag_us_stock": "./rag/agentic_rag_us_stock.py:graph"
```

### 问题3：检索无结果

**检查：**
```bash
# 运行质量检测
python3 scripts/rag_quality_check.py

# 确认数据已正确摄取
# 确认集合名称是 "my-documents"
```

---

## 📚 相关文件

- `rag/agentic_rag_us_stock.py` - 美股投研 RAG 实现
- `scripts/test_high_difficulty_queries.py` - 测试脚本
- `scripts/start_langgraph_and_test.sh` - 启动脚本
- `LANGGRAPH_TEST_GUIDE.md` - 详细使用指南

---

## 💡 提示

1. **使用 LangGraph Studio 进行可视化调试**
   - 更直观地看到执行流程
   - 更容易发现问题和优化点

2. **对比测试结果**
   - 记录优化前后的效果
   - 识别需要改进的地方

3. **迭代优化**
   - 根据测试结果调整参数
   - 持续改进检索质量

---

## 🎉 开始测试

现在可以开始测试了！

```bash
# 终端1
./scripts/start_langgraph_and_test.sh

# 终端2
python3 scripts/test_high_difficulty_queries.py
```

或访问 LangGraph Studio 进行可视化调试！


