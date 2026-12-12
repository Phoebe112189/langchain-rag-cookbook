# Cursor Composer 自动化集成指令

## 📋 任务清单

### 任务 1: 创建 RecordManager 模块
**文件**: `record_manager.py`

**要求**:
1. 复制 Artifact `record_manager` 中的完整代码
2. 修改数据库路径为 `./data/entity_identity.db`
3. 添加环境变量支持:
   ```python
   from dotenv import load_dotenv
   load_dotenv()
   anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
   ```
4. 运行初始化测试:
   ```bash
   python record_manager.py
   ```
   预期输出: 
   ```
   ✅ 台积电 EID: TSM_US
   ✅ Rubin EID: PROD_RUBIN
   ```

---

### 任务 2: 创建 TopologyEngine 模块
**文件**: `dynamic_topology.py`

**要求**:
1. 复制 Artifact `dynamic_topology` 中的完整代码
2. 从 `.env` 读取 Neo4j 连接信息:
   ```python
   NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
   NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
   NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")
   ```
3. 修改 `core_templates` 以匹配现有 `align.cypher` 中的关系
4. 运行核心拓扑应用:
   ```bash
   python dynamic_topology.py
   ```
   验证: 在 Neo4j Browser 运行 `MATCH ()-[r:DEVELOPED]->() RETURN count(r)`

---

### 任务 3: 创建增量同步调度器
**文件**: `incremental_sync.py`

**要求**:
1. 复制 Artifact `incremental_sync` 中的完整代码
2. 修改 `_parse_md_entities` 以适配实际的 `entity_review_list.md` 格式
3. 添加日志输出到文件:
   ```python
   import logging
   logging.basicConfig(
       filename='sync.log',
       level=logging.INFO,
       format='%(asctime)s - %(levelname)s - %(message)s'
   )
   ```
4. 首次运行 (处理前 100 条):
   ```bash
   python incremental_sync.py --limit 100
   ```

---

### 任务 4: 集成到现有 Agent 工作流
**文件**: 修改现有的 `main.py` 或主入口

**要求**:
1. 替换原有的"人工触发 Agent 生成 Cypher"逻辑为:
   ```python
   from incremental_sync import IncrementalSyncScheduler
   
   scheduler = IncrementalSyncScheduler()
   stats = scheduler.run_incremental_sync()
   print(f"同步完成: {stats}")
   ```

2. 添加定时任务支持 (可选):
   ```python
   import schedule
   
   def job():
       scheduler.run_incremental_sync()
   
   schedule.every().day.at("02:00").do(job)  # 每天凌晨 2 点同步
   
   while True:
       schedule.run_pending()
       time.sleep(60)
   ```

---

### 任务 5: 数据验证与测试
**测试脚本**: `test_integration.py`

```python
import pytest
from record_manager import RecordManager
from dynamic_topology import TopologyEngine

def test_record_manager_deduplication():
    """测试实体去重"""
    manager = RecordManager(db_path=":memory:")  # 内存数据库
    
    # 第一次注册
    r1 = manager.register_entity("test:1", ["TSMC", "台积电"])
    
    # 第二次注册相同实体
    r2 = manager.register_entity("test:2", ["Taiwan Semiconductor", "2330.TW"])
    
    assert r1.eid == r2.eid, "相同实体应返回相同 EID"
    assert r1.entity_hash == r2.entity_hash

def test_incremental_sync_idempotence():
    """测试增量同步的幂等性"""
    from incremental_sync import IncrementalSyncScheduler
    
    scheduler = IncrementalSyncScheduler()
    
    # 第一次同步
    stats1 = scheduler.run_incremental_sync()
    
    # 第二次同步 (无新数据)
    stats2 = scheduler.run_incremental_sync()
    
    assert stats2['new_entities'] == 0, "无新数据时不应处理任何实体"

def test_topology_extraction():
    """测试关系抽取"""
    from record_manager import RecordManager
    
    manager = RecordManager(db_path=":memory:")
    engine = TopologyEngine(manager, "bolt://localhost:7687", ("neo4j", "test"))
    
    text = "NVIDIA 推出 H200,采用 TSMC 的 CoWoS 封装"
    known = ["NVDA_US", "PROD_H200", "TSM_US", "TECH_COWOS"]
    
    candidates = engine.extract_relationships_from_text(text, known)
    
    assert len(candidates) > 0, "应至少识别出 1 条关系"
    assert any(c.rel_type.value == "DEVELOPED" for c in candidates)

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

运行测试:
```bash
pytest test_integration.py -v
```

---

## 🚨 常见问题解决

### 问题 1: LLM 生成的 EID 不一致
**症状**: 同一实体在不同批次中被分配不同 EID

**解决方案**:
1. 在 `RecordManager._llm_resolve_eid` 中添加缓存:
   ```python
   @lru_cache(maxsize=1000)
   def _llm_resolve_eid_cached(self, names_tuple, context):
       # 使用 tuple 作为缓存键
       ...
   ```

2. 建立"黄金标准映射表" `golden_mappings.json`:
   ```json
   {
     "TSMC|台积电|2330.TW": "TSM_US",
     "Goldman Sachs|高盛": "GS_US"
   }
   ```

### 问题 2: Neo4j 连接超时
**症状**: `ServiceUnavailable: Unable to retrieve routing information`

**解决方案**:
1. 检查 Neo4j Desktop 是否启动
2. 修改连接配置:
   ```python
   driver = GraphDatabase.driver(
       uri,
       auth=auth,
       max_connection_lifetime=3600,  # 1小时
       connection_timeout=30
   )
   ```

### 问题 3: 增量同步漏处理
**症状**: `sync_state.json` 中记录了实体,但 Neo4j 中不存在

**解决方案**:
1. 启用事务日志:
   ```python
   with self.neo4j_driver.session() as session:
       with session.begin_transaction() as tx:
           try:
               tx.run(stmt)
               tx.commit()
           except Exception as e:
               tx.rollback()
               logging.error(f"事务失败: {e}")
   ```

2. 添加校验脚本 `verify_sync.py`:
   ```python
   # 对比 RecordManager 和 Neo4j 的实体数量
   manager_count = manager.conn.execute("SELECT COUNT(*) FROM entity_registry").fetchone()[0]
   neo4j_count = session.run("MATCH (n:Entity) RETURN count(n)").single()[0]
   
   if manager_count != neo4j_count:
       print(f"⚠️ 数据不一致: RecordManager({manager_count}) vs Neo4j({neo4j_count})")
   ```

---

## ✅ 验收标准

完成以上任务后,系统应满足:

1. **身份一致性**: 
   - 运行 `python -c "from record_manager import RecordManager; m = RecordManager(); print(m.get_eid_by_name('台积电'))"`
   - 输出: `TSM_US`

2. **增量同步**:
   - 在 `entity_review_list.md` 末尾添加新实体 `## Entity: Test Company`
   - 运行 `python incremental_sync.py`
   - 验证: `sync_state.json` 中 `processed_hashes` 增加 1 条

3. **关系演化**:
   - 在研报中提到 "Rubin 将于 2026 年量产"
   - 运行同步后,在 Neo4j 中查询:
     ```cypher
     MATCH (r {eid: 'PROD_RUBIN'})
     RETURN r.state
     ```
   - 应返回: `量产中`

4. **性能要求**:
   - 处理 1000 条实体 < 5 分钟
   - Neo4j 查询响应 < 100ms
