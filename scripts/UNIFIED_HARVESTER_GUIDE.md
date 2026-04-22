# Unified Data Harvester - Quick Start Guide

## What It Does
Automates the complete data pipeline: MD vectorization → JSON metadata sync → Dual-database update → Three-way archiving.

## Usage

### Basic Run
```bash
python3 scripts/unified_data_harvester.py
```

### Expected Output
```
🚀 统一数据收割机启动
✅ 向量化组件已就绪
✅ Supabase 已连接
✅ Neo4j 已连接

🔄 开始向量化: example.md
   ✅ 已入库 15 个切片
✅ 双库同步成功: example.json
   📦 JSON 已归档: example.json
   📦 MD 已归档: example.md

📊 收割完成汇总：
   ✅ 成功处理: 13
   ⏳ 待标注: 5
   ⚠️  缺少 MD: 2
   ❌ 处理出错: 0
```

---

## Key Features

### 1. Smart MD Ingestion
- **Auto-detect**: Checks if MD exists in database before processing JSON
- **Auto-vectorize**: Missing MD files are automatically chunked and embedded
- **Semantic splitting**: Uses `RecursiveCharacterTextSplitter` with separators `["\n\n", "\n", "。", "."]`

### 2. Atomic Transaction Protection
```python
# If Neo4j fails, entire transaction rolls back
try:
    update_supabase()
    sync_neo4j()  # ← If this fails...
    conn.commit()
except:
    conn.rollback()  # ← ...everything rolls back
    # Files stay in place for retry
```

### 3. Three-Way Archiving
```
documents/
  ├─ example.json ──→ processed_metadata/example.json
  └─ example.md   ──→ original_md/example.md
```

### 4. Source Path Tracking
JSON metadata now includes:
```json
{
  "entities": [...],
  "relations": [...],
  "source_path": "documents/original_md/example.md"  ← NEW
}
```

---

## Workflow States

| File State | Action | Result |
|------------|--------|--------|
| JSON empty `{}` | Skip | `⏳ [等待中] 尚未标注` |
| JSON complete, MD missing | Skip + warn | `⚠️ 缺少 MD 原文` |
| JSON complete, MD not in DB | Ingest MD first | `🔄 开始向量化` |
| JSON complete, MD in DB | Update metadata only | `✓ MD 已在库中` |
| All success | Archive both | `📦 已归档` |

---

## Error Handling

### Scenario: Neo4j Connection Failed
```
⚠️ Neo4j 连接失败: Connection refused
   将仅执行 Supabase 同步
```
**Result**: Script continues with Supabase-only sync

### Scenario: Neo4j Sync Failed Mid-Transaction
```
❌ Neo4j 同步失败: Constraint violation
   回滚事务，文件保留原位
```
**Result**: Database rollback, files stay in `documents/` for retry

### Scenario: Duplicate Archive File
```
📦 JSON 已归档: example_20260115_0813.json
```
**Result**: Auto-renamed with timestamp

---

## Verification

### Check Supabase Metadata
```sql
SELECT 
    cmetadata->>'source_path' as archive_location,
    jsonb_array_length(cmetadata->'entities') as entity_count
FROM langchain_pg_embedding
WHERE cmetadata->>'source_path' LIKE '%original_md%'
LIMIT 5;
```

### Check Neo4j Nodes
```cypher
MATCH (e:Entity)
WHERE e.created_at > datetime() - duration('PT1H')
RETURN e.name, e.type
```

### Check Archive Folders
```bash
ls -lh documents/processed_metadata/
ls -lh documents/original_md/
```

---

## Troubleshooting

### Issue: "缺少 MD 原文"
**Cause**: JSON exists but corresponding MD file is missing  
**Solution**: Add the MD file to `documents/` and re-run

### Issue: "MD 向量化失败"
**Cause**: NVIDIA API key invalid or quota exceeded  
**Solution**: Check `.env` for `NVIDIA_API_KEY`

### Issue: "事务已回滚，文件保留原位"
**Cause**: Neo4j sync failed during transaction  
**Solution**: 
1. Check Neo4j is running: `docker ps` or Neo4j Desktop
2. Verify connection: `python3 scripts/init_neo4j.py`
3. Re-run harvester after fixing Neo4j

---

## Comparison with Other Scripts

| Script | Purpose | When to Use |
|--------|---------|-------------|
| `sync_manual_metadata.py` | Supabase-only sync | Legacy, JSON-only workflows |
| `sync_to_graph.py` | Dual-database sync | When MD already in database |
| `manage_json_workflow.py` | JSON workflow manager | Lightweight, no MD ingestion |
| **`unified_data_harvester.py`** | **Complete pipeline** | **Default choice for new data** |

---

## Automation

### Run Every 10 Minutes (macOS)
Create `~/Library/LaunchAgents/com.rag.harvester.plist`:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.rag.harvester</string>
    <key>ProgramArguments</key>
    <array>
        <string>/path/to/venv/bin/python3</string>
        <string>/path/to/scripts/unified_data_harvester.py</string>
    </array>
    <key>StartInterval</key>
    <integer>600</integer>
</dict>
</plist>
```

Load with:
```bash
launchctl load ~/Library/LaunchAgents/com.rag.harvester.plist
```
