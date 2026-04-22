-- Phase 3: Neo4j 性能索引优化
-- 消除 Entity.eid Cartesian Product 警告

-- 1. 为 Entity.eid 创建唯一性约束（自动创建索引）
CREATE CONSTRAINT entity_eid_unique IF NOT EXISTS
FOR (e:Entity)
REQUIRE e.eid IS UNIQUE;

-- 2. 为 Entity.canonical_name 创建索引（加速名称查询）
CREATE INDEX entity_canonical_name IF NOT EXISTS
FOR (e:Entity)
ON (e.canonical_name);

-- 3. 为 Entity.type 创建索引（加速类型过滤）
CREATE INDEX entity_type IF NOT EXISTS
FOR (e:Entity)
ON (e.type);

-- 4. 为 Entity.source_file 创建索引（加速来源追溯）
CREATE INDEX entity_source_file IF NOT EXISTS
FOR (e:Entity)
ON (e.source_file);

-- 5. 为 Entity.community_id 创建索引（加速社区查询）
CREATE INDEX entity_community_id IF NOT EXISTS
FOR (e:Entity)
ON (e.community_id);

-- 6. 关系属性覆盖检查（诊断用）
-- 检查关系类型分布
-- MATCH ()-[r]->() RETURN type(r) AS rel_type, count(r) AS cnt ORDER BY cnt DESC;
-- 检查 evidence/confidence 属性覆盖率
-- MATCH ()-[r]->() WITH count(r) AS total, count(r.evidence) AS has_ev, count(r.confidence) AS has_conf
-- RETURN total, has_ev, has_conf;

-- 验证约束和索引是否创建成功
SHOW CONSTRAINTS;
SHOW INDEXES;
