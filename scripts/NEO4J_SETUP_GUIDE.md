# Neo4j Graph Sync - Setup & Verification Guide

## Quick Start

### 1. Install Dependencies
```bash
pip install neo4j
```

### 2. Configure Environment Variables
Add to your `.env` file:
```bash
# Neo4j Configuration
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=your_password_here
```

### 3. Start Neo4j Database

**Option A: Neo4j Desktop (Recommended for Development)**
1. Download from https://neo4j.com/download/
2. Create a new database
3. Set password
4. Click "Start"

**Option B: Docker (Quick Setup)**
```bash
docker run \
    --name neo4j \
    -p 7474:7474 -p 7687:7687 \
    -e NEO4J_AUTH=neo4j/your_password \
    neo4j:latest
```

Access Neo4j Browser at: http://localhost:7474

---

## Running the Sync Script

### Basic Usage
```bash
python3 scripts/sync_to_graph.py
```

### Expected Output
```
✅ 成功连接到 Supabase (PostgreSQL)
✅ 成功连接到 Neo4j 图数据库
已加载 21 条数据库源路径
检测到 8 个待确认文件，开始双数据库同步...
✅ 双库同步完成: full.json -> documents/full.md (47 个切片)
============================================================
🎉 同步完成！
============================================================
✅ 成功处理文件: 13
📊 Supabase 更新切片: 598
🕸️ Neo4j 图同步文件: 13
============================================================
```

---

## Verification Queries

### Neo4j Browser Queries (http://localhost:7474)

#### 1. Check Total Node Count
```cypher
MATCH (e:Entity) 
RETURN count(e) as total_entities
```

#### 2. View Sample Entities
```cypher
MATCH (e:Entity)
RETURN e.name, e.type
LIMIT 20
```

#### 3. Check Relationships
```cypher
MATCH (source:Entity)-[r]->(target:Entity)
RETURN source.name, type(r), target.name, r.properties
LIMIT 10
```

#### 4. Find Company Forecasts
```cypher
MATCH (company:Entity {type: "Company"})-[r:FORECAST]->(metric)
RETURN company.name, 
       r.properties.year as forecast_year,
       r.properties.value as forecast_value,
       r.properties.logic as reasoning
ORDER BY forecast_year DESC
```

#### 5. Explore Company Relationships
```cypher
MATCH (nvidia:Entity {name: "NVIDIA"})-[r]-(related)
RETURN nvidia.name, type(r), related.name, r.properties
```

#### 6. Check for Duplicate Nodes (Should be 0)
```cypher
MATCH (e:Entity)
WITH e.name, e.type, count(*) as cnt
WHERE cnt > 1
RETURN e.name, e.type, cnt
```

---

## Supabase Verification

### SQL Queries (Supabase SQL Editor)

#### 1. Check Metadata Coverage
```sql
SELECT 
    count(*) FILTER (WHERE cmetadata->'entities' IS NOT NULL) as with_entities,
    count(*) FILTER (WHERE cmetadata->'relations' IS NOT NULL) as with_relations,
    count(*) as total_chunks,
    round(count(*) FILTER (WHERE cmetadata->'entities' IS NOT NULL) * 100.0 / count(*), 2) as coverage_pct
FROM langchain_pg_embedding;
```

#### 2. View Sample Metadata
```sql
SELECT 
    cmetadata->>'source' as source_file,
    jsonb_array_length(cmetadata->'entities') as entity_count,
    jsonb_array_length(cmetadata->'relations') as relation_count
FROM langchain_pg_embedding
WHERE cmetadata->'entities' IS NOT NULL
LIMIT 5;
```

---

## Troubleshooting

### Issue: "Neo4j connection failed"
**Solution:**
1. Check if Neo4j is running: `docker ps` or check Neo4j Desktop
2. Verify credentials in `.env`
3. Test connection: `bolt://localhost:7687`
4. **Note:** Script will continue with Supabase-only sync if Neo4j fails

### Issue: "No module named 'neo4j'"
**Solution:**
```bash
pip install neo4j
```

### Issue: Duplicate nodes in Neo4j
**Solution:** Create unique constraint
```cypher
CREATE CONSTRAINT entity_unique IF NOT EXISTS
FOR (e:Entity) REQUIRE (e.name, e.type) IS UNIQUE
```

### Issue: Slow Neo4j queries
**Solution:** Create indexes
```cypher
CREATE INDEX entity_name IF NOT EXISTS FOR (e:Entity) ON (e.name)
CREATE INDEX entity_type IF NOT EXISTS FOR (e:Entity) ON (e.type)
```

---

## Next Steps

### 1. Enable Graph Retrieval in RAG
Add to `rag/agentic_rag_us_stock.py`:
```python
from neo4j import GraphDatabase

@tool
def graph_retriever(query: str) -> str:
    """Query knowledge graph for entity relationships."""
    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
    with driver.session() as session:
        result = session.run("""
            MATCH (e:Entity)-[r]->(related)
            WHERE e.name CONTAINS $query
            RETURN e.name, type(r), related.name, r.properties
            LIMIT 5
        """, query=query)
        return str([dict(record) for record in result])
```

### 2. Visualize Graph in Neo4j Browser
```cypher
// Show all NVIDIA relationships
MATCH path = (nvidia:Entity {name: "NVIDIA"})-[*1..2]-(related)
RETURN path
LIMIT 50
```

### 3. Monitor Sync Performance
Check logs in `sync_to_graph_errors.log`

---

## Architecture Benefits

**Hybrid Retrieval:**
- **Vector Search (Supabase)**: Semantic similarity for long-form content
- **Graph Traversal (Neo4j)**: Precise relationship queries (e.g., "Who invested in X?")

**Example Query Flow:**
1. User asks: "What's the relationship between NVIDIA and CoreWeave?"
2. Vector search finds relevant documents
3. Graph query finds direct relationships
4. LLM synthesizes both sources
