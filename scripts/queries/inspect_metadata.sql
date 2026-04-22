/* ================================================================
RAG 系统元数据同步验证工具箱 (PostgreSQL / Supabase)
用途：验证 JSON 三元组是否正确注入到向量数据库的 cmetadata 字段中
================================================================
*/

-- 1. 整体覆盖率看板：查看有多少切片已完成结构化增强
SELECT 
    count(*) FILTER (WHERE cmetadata->'entities' IS NOT NULL) as count_with_entities,
    count(*) FILTER (WHERE cmetadata->'relations' IS NOT NULL) as count_with_relations,
    count(*) as total_chunks,
    round(count(*) FILTER (WHERE cmetadata->'entities' IS NOT NULL) * 100.0 / count(*), 2) as coverage_percentage
FROM langchain_pg_embedding;

-- 2. 特定实体细节探测：查看 NVIDIA 相关的所有事实、文本及关系
-- 注意：这里使用了修正后的 'document' 字段，而非 'content'
SELECT 
    cmetadata->>'source' as source_file,
    document, 
    cmetadata->'entities' as entities,
    cmetadata->'relations' as relations
FROM langchain_pg_embedding
WHERE cmetadata->'entities' @> '[{"name": "NVIDIA"}]' -- 使用 JSONB 包含操作符进行高效匹配
ORDER BY cmetadata->>'source' ASC
LIMIT 10;

-- 3. 逻辑分歧排查：查找所有包含“营收预测 (Revenue)”且具有不同预测值的关系
SELECT 
    cmetadata->>'source' as source_file,
    rel->'properties'->>'year' as forecast_year,
    rel->'properties'->>'value' as forecast_value,
    rel->'properties'->>'logic' as forecast_logic,
    document as context_snippet
FROM langchain_pg_embedding,
     jsonb_array_elements(cmetadata->'relations') rel
WHERE rel->>'type' ILIKE '%Financial_Forecast%' -- 模糊匹配关系类型
   OR rel->>'type' ILIKE '%Revenue%'
ORDER BY forecast_year DESC;

-- 4. 待处理清单：找出尚未注入元数据的源文件列表
SELECT DISTINCT 
    cmetadata->>'source' as pending_files
FROM langchain_pg_embedding
WHERE cmetadata->'entities' IS NULL;
