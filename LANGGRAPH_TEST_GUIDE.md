# 🚀 LangGraph 可视化调试环境使用指南

## 📋 概述

本指南介绍如何使用 LangGraph 可视化调试环境测试高难度问题，验证关系识别和增强检索能力。

---

## 🎯 测试目标

### 三个高难度场景

1. **趋势追踪**
   - 查询：`根据最新的研报（参考 load_time），分析sndk在 2026 年的核心增长驱动力是什么？`
   - 测试点：基于时间元数据的过滤和趋势分析

2. **关联识别**
   - 查询：`文档中有提到谷歌和英伟达的竞争或合作关系吗？请引用具体的研报内容。`
   - 测试点：多实体关系识别和跨文档关联检索

3. **细节拷问**
   - 查询：`该公司的毛利率在过去三个季度是如何波动的？`
   - 测试点：优化后的切片是否能精准命中财务指标细节

---

## 🚀 快速开始

### 方法1：使用自动化脚本（推荐）

**步骤1：启动 LangGraph 服务**

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
./scripts/start_langgraph_and_test.sh
```

**步骤2：在新终端运行测试**

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python3 scripts/test_high_difficulty_queries.py
```

### 方法2：手动启动

**步骤1：启动服务**

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
langgraph dev
```

**步骤2：访问可视化界面**

- **API 文档：** http://127.0.0.1:2024/docs
- **LangGraph Studio：** https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024

**步骤3：运行测试**

```bash
python3 scripts/test_high_difficulty_queries.py
```

---

## 📊 可用的 Assistant

### agentic_rag_us_stock（推荐）

**特性：**
- ✅ 关系识别（多实体关联）
- ✅ 增强检索（多查询融合）
- ✅ 元数据过滤（load_time, source）
- ✅ 查询重写和相关性评分

**使用场景：**
- 美股投研分析
- 多公司关系查询
- 时间序列分析
- 财务指标细节查询

### 其他 Assistant

- `naive_rag` - 简单 RAG（基础检索）
- `agentic_rag` - 标准 Agentic RAG（查询重写）

---

## 🔍 测试脚本说明

### test_high_difficulty_queries.py

**功能：**
- 自动测试三个高难度问题
- 显示检索过程（工具调用记录）
- 分析检索效果
- 格式化输出结果

**输出内容：**
1. 查询和说明
2. 响应流（事件追踪）
3. 工具调用记录
4. 最终答案
5. 检索过程分析

---

## 🎨 LangGraph Studio 使用

### 访问地址

```
https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
```

### 功能

1. **可视化流程图**
   - 查看 RAG 流程的每个步骤
   - 查看数据流转

2. **实时调试**
   - 输入查询
   - 观察每个节点的执行
   - 查看中间结果

3. **追踪历史**
   - 查看所有测试记录
   - 对比不同查询的效果
   - 分析性能指标

### 使用步骤

1. 打开 LangGraph Studio
2. 选择 `agentic_rag_us_stock` assistant
3. 输入测试查询
4. 观察执行流程
5. 查看最终结果

---

## 📈 预期测试结果

### 测试1：趋势追踪

**预期行为：**
- ✅ 识别 "最新" 关键词，触发 `filter_by_latest=True`
- ✅ 提取实体：SNDK, 2026
- ✅ 生成多查询：`SNDK 2026 增长驱动力` + `SNDK 最新 2026`
- ✅ 返回按时间排序的结果
- ✅ 答案包含具体的增长驱动力和引用

**验证点：**
- 是否使用了 load_time 过滤
- 是否返回了最新的研报
- 答案是否包含具体数据

### 测试2：关联识别

**预期行为：**
- ✅ 识别多个实体：谷歌（GOOGL）、英伟达（NVDA）
- ✅ 触发多查询融合：`谷歌 英伟达 关系` + `GOOGL NVDA 竞争 合作`
- ✅ 跨文档检索相关信息
- ✅ 答案包含具体引用和关系描述

**验证点：**
- 是否识别了多个实体
- 是否生成了多个查询角度
- 是否找到了相关关系信息
- 答案是否包含具体引用

### 测试3：细节拷问

**预期行为：**
- ✅ 识别财务指标：毛利率
- ✅ 识别时间范围：过去三个季度
- ✅ 精准检索到优化后的切片
- ✅ 返回时间序列数据

**验证点：**
- 是否精准命中相关块
- 块大小是否合理（< 1200 字符）
- 是否包含完整的财务数据
- 答案是否包含时间序列

---

## 🔧 故障排除

### 问题1：无法连接到服务

**错误：** `ConnectionError`

**解决：**
```bash
# 确保服务已启动
langgraph dev

# 检查端口是否被占用
lsof -i :2024
```

### 问题2：Assistant 未找到

**错误：** `Assistant not found`

**解决：**
```bash
# 检查 langgraph.json 配置
cat langgraph.json

# 确保 agentic_rag_us_stock 已注册
```

### 问题3：检索无结果

**可能原因：**
- 数据未正确摄取
- 集合名称不匹配
- 数据库连接问题

**解决：**
```bash
# 检查数据
python3 scripts/rag_quality_check.py

# 验证集合名称
# 确保 COLLECTION_NAME = "my-documents"
```

---

## 📝 测试报告模板

### 测试结果记录

```
测试1：趋势追踪
- 检索工具调用：2 次
- 查询角度：3 个
- 返回结果：5 个
- 相关性：高
- 答案质量：优秀

测试2：关联识别
- 实体识别：2 个（GOOGL, NVDA）
- 多查询生成：是
- 跨文档检索：是
- 关系识别：成功
- 引用准确性：高

测试3：细节拷问
- 块命中率：100%
- 块大小：平均 850 字符
- 数据完整性：完整
- 时间序列：清晰
```

---

## 🎯 下一步

测试完成后，建议：

1. **分析检索效果**
   - 哪些查询效果好？
   - 哪些需要优化？

2. **优化配置**
   - 调整检索参数（k 值）
   - 优化查询重写策略
   - 改进实体提取

3. **扩展测试**
   - 添加更多测试用例
   - 测试边界情况
   - 性能基准测试

---

## 📚 相关文档

- `OPTIMIZATION_SUMMARY.md` - 数据优化总结
- `FINANCIAL_RAG_GUIDE.md` - 金融 RAG 指南
- `scripts/README_QUALITY_CHECK.md` - 质量检测说明

---

## 💡 提示

1. **使用 LangGraph Studio 进行可视化调试**
   - 更直观地看到执行流程
   - 更容易发现问题和优化点

2. **记录测试结果**
   - 对比优化前后的效果
   - 识别需要改进的地方

3. **迭代优化**
   - 根据测试结果调整参数
   - 持续改进检索质量


