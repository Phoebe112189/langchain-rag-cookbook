# 架构转换完成文档

## 🎯 转换目标

将系统从"手动运行 Cypher 脚本"升级为"程序驱动的增量同步"架构。

## 📁 新增文件

### 核心模块

1. **record_manager.py** - 实体身份仲裁层
   - 管理全局唯一 EID
   - SQLite 存储实体映射
   - LLM 智能分配 EID

2. **dynamic_topology.py** - 动态拓扑演化引擎
   - 预定义核心关系模板
   - NLP 自动抽取增量关系
   - 处理实体状态转换

3. **incremental_sync.py** - 增量同步调度器
   - 解析 `entity_review_list.md`
   - Hash 校验变更检测
   - 增量写入 Neo4j

### 支持脚本

4. **migrate_align_to_db.py** - 一次性迁移脚本
   - 从 `align.cypher` 提取黄金映射
   - 存入 `entity_identity.db`
   - 导出 `golden_mappings.json`

5. **main.py** - 主入口程序
   - 统一调度所有步骤
   - 支持多种运行模式

6. **test_integration.py** - 集成测试
   - 验证各模块功能
   - 环境配置检查

## 🚀 快速开始

### 1. 环境准备

确保 `.env` 文件包含以下配置：

```env
ANTHROPIC_API_KEY=your_api_key_here
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=your_password_here
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

依赖包括：
- `anthropic` - Claude API
- `neo4j` - Neo4j 数据库驱动
- `python-dotenv` - 环境变量管理

### 3. 运行测试

```bash
python test_integration.py
```

预期输出：
```
✅ 所有测试通过！
```

### 4. 执行完整迁移

```bash
python main.py --mode full
```

这将依次执行：
1. 从 `align.cypher` 迁移黄金映射到 SQLite
2. 应用核心拓扑关系到 Neo4j
3. 增量同步 `entity_review_list.md` 中的实体
4. 验证同步结果

### 5. 增量同步（日常使用）

```bash
# 仅同步新增/变更的实体
python main.py --mode sync --skip-migration

# 限制处理前100个待审查实体
python main.py --mode sync --limit 100
```

## 📊 架构对比

### 之前：手动脚本模式

```
研报 → 人工提取实体 → 手动编写 align.cypher → Neo4j Browser 执行 → 数据入库
```

**痛点**：
- ❌ 重复实体难以识别
- ❌ 需要人工维护 EID 映射
- ❌ 无法追踪变更历史
- ❌ 关系硬编码，难以扩展

### 现在：程序驱动增量同步

```
entity_review_list.md 
  ↓
RecordManager (身份仲裁)
  ↓
TopologyEngine (关系抽取)
  ↓
Neo4j (自动入库)
```

**优势**：
- ✅ 自动去重，Hash 校验
- ✅ EID 由 LLM 智能分配
- ✅ 完整的变更追踪
- ✅ 增量更新，幂等性保证
- ✅ 关系自动发现

## 🔍 验证步骤

### 1. 检查 SQLite 数据库

```bash
sqlite3 entity_identity.db "SELECT COUNT(*) FROM entity_registry;"
```

### 2. 验证 Neo4j 实体

在 Neo4j Browser 中执行：

```cypher
// 查询实体总数
MATCH (n:Entity) RETURN count(n);

// 查询特定实体
MATCH (n {eid: 'TSM_US'}) RETURN n;

// 查询别名映射
MATCH (alias)-[:ALIAS_OF]->(master) 
WHERE master.eid = 'TSM_US' 
RETURN alias.name, master.canonical_name;
```

### 3. 验证关系拓扑

```cypher
// 查询 NVIDIA 的产品关系
MATCH (nvda:Company {eid: 'NVDA_US'})-[r:DEVELOPED]->(product) 
RETURN product.eid;

// 查询 SK Hynix 的供应关系
MATCH (sk {eid: '000660_KS'})-[r:SUPPLIES]->(tech) 
RETURN tech.eid;
```

## 📈 核心功能

### 1. 实体身份管理

```python
from record_manager import RecordManager

manager = RecordManager()

# 注册新实体
record = manager.register_entity(
    source_id="review:1",
    names=["TSMC", "台积电", "2330.TW"],
    context="全球最大晶圆代工厂"
)

# 查询 EID
eid = manager.get_eid_by_name("台积电")
print(eid)  # 输出: TSM_US
```

### 2. 拓扑关系管理

```python
from dynamic_topology import TopologyEngine

engine = TopologyEngine(record_manager=manager)

# 应用核心拓扑
engine.apply_core_topology()

# 自动抽取关系
text = "NVIDIA 推出 H200,采用 TSMC 的 CoWoS 封装"
candidates = engine.extract_relationships_from_text(
    text=text,
    known_eids=["NVDA_US", "PROD_H200", "TSM_US", "TECH_COWOS"]
)

# 增量更新
engine.incremental_update(candidates)
```

### 3. 增量同步调度

```python
from incremental_sync import IncrementalSyncScheduler

scheduler = IncrementalSyncScheduler()

# 执行增量同步
stats = scheduler.run_incremental_sync()

print(f"新增实体: {stats['new_pending']}")
print(f"新增关系: {stats['new_relationships']}")
```

## 🔧 故障排除

### 问题1: LLM 生成的 EID 不一致

**症状**: 同一实体多次运行产生不同 EID

**解决方案**:
1. 使用 `force_eid` 参数强制指定 EID
2. 先运行迁移脚本导入黄金映射
3. 检查 `golden_mappings.json` 是否存在

### 问题2: Neo4j 连接失败

**症状**: `ServiceUnavailable: Unable to retrieve routing information`

**解决方案**:
1. 确认 Neo4j Desktop 已启动
2. 检查 `.env` 中的连接参数
3. 测试连接: `python -c "from neo4j import GraphDatabase; GraphDatabase.driver('bolt://localhost:7687', auth=('neo4j', 'password'))"`

### 问题3: Hash 冲突

**症状**: 不同实体生成相同 Hash

**解决方案**:
1. 检查 `_compute_entity_hash` 的实现
2. 增加 Hash 长度: 将 `[:16]` 改为 `[:32]`
3. 手动修复冲突实体

### 问题4: Cypher 执行失败

**症状**: `⚠️ Cypher 执行失败`

**解决方案**:
1. 检查语法校验日志
2. 验证实体名称中是否包含特殊字符（单引号、反斜杠）
3. 使用 `_escape_cypher_string` 转义

## 📝 开发指南

### 扩展关系类型

在 `dynamic_topology.py` 中添加新的关系类型：

```python
class RelationType(Enum):
    SUPPLIES = "SUPPLIES"
    MANUFACTURES = "MANUFACTURES"
    # 添加新类型
    PARTNERS_WITH = "PARTNERS_WITH"
    ACQUIRES = "ACQUIRES"
```

### 自定义解析规则

在 `incremental_sync.py` 中修改 `_parse_md_entities`：

```python
def _parse_md_entities(self) -> List[Dict]:
    # 添加自定义解析逻辑
    if "自定义标记" in line:
        # 处理自定义格式
        pass
```

### 添加新的核心模板

在 `dynamic_topology.py` 的 `_load_core_templates` 中添加：

```python
"new_category": [
    ("SOURCE_EID", "TARGET_EID", RelationType.DEVELOPED),
    # 更多关系...
]
```

## 🎓 最佳实践

1. **增量优先**: 优先使用增量同步，避免全量重建
2. **定期备份**: 备份 `entity_identity.db` 和 `sync_state.json`
3. **监控日志**: 关注 `sync.log` 中的警告和错误
4. **批量处理**: 使用 `--limit` 参数分批处理大量实体
5. **验证结果**: 每次同步后运行验证步骤

## 📚 相关文档

- [原始设计文档](cursor_integration.md)
- [align.cypher 规范](align.cypher)
- [实体审查清单](entity_review_list.md)

## 🙏 致谢

本架构转换基于以下技术栈：
- **Anthropic Claude**: 实体解析和关系抽取
- **Neo4j**: 图数据库存储
- **SQLite**: 实体身份索引
- **Python 3.10+**: 核心实现语言

---

**最后更新**: 2026-01-21  
**版本**: 2.0  
**状态**: ✅ 生产就绪
