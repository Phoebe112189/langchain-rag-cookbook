"""
迁移脚本：从 align.cypher 提取黄金映射并存入 entity_identity.db
用途：一次性将现有的 EID 和别名映射导入到 RecordManager 中
"""

import re
import json
from pathlib import Path
from typing import Dict, List, Tuple
from record_manager import RecordManager
from datetime import datetime

class AlignCypherMigrator:
    def __init__(self, cypher_path: str = "align.cypher"):
        self.cypher_path = Path(cypher_path)
        self.record_manager = RecordManager()
        
    def extract_entity_mappings(self) -> List[Dict]:
        """
        从 align.cypher 中提取所有实体映射
        
        解析模式:
        MERGE (m:Entity:Company {eid: 'GS_US'})
        SET m.official_name_en = 'The Goldman Sachs Group, Inc.',
            m.official_name_cn = '高盛集团',
            m.ticker = 'GS'
        MATCH (n:Entity) WHERE n.name IN ['Goldman Sachs', 'Goldman Sachs & Co. LLC']
        """
        if not self.cypher_path.exists():
            raise FileNotFoundError(f"找不到文件: {self.cypher_path}")
        
        with open(self.cypher_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        entities = []
        
        # 正则模式1: 提取 MERGE 语句中的 EID
        # MERGE (m:Entity:Company {eid: 'GS_US'})
        merge_pattern = r"MERGE\s+\(m:Entity[^{]*\{eid:\s*'([^']+)'\}\)"
        
        # 正则模式2: 提取 SET 语句中的属性
        # SET m.official_name_en = 'xxx', m.ticker = 'yyy'
        set_pattern = r"SET\s+m\.([a-z_]+)\s*=\s*'([^']+)'"
        
        # 正则模式3: 提取 MATCH ... WHERE n.name IN [...] 中的别名
        # MATCH (n:Entity) WHERE n.name IN ['Goldman Sachs', 'Goldman Sachs & Co. LLC']
        alias_pattern = r"MATCH\s+\(n:Entity\)\s+WHERE\s+n\.name\s+IN\s+\[([^\]]+)\]"
        
        # 分割成独立的实体块
        blocks = re.split(r'\n\n+', content)
        
        for block in blocks:
            # 查找 MERGE 语句
            merge_match = re.search(merge_pattern, block)
            if not merge_match:
                continue
            
            eid = merge_match.group(1)
            
            # 提取属性
            properties = {}
            for match in re.finditer(set_pattern, block):
                prop_name = match.group(1)
                prop_value = match.group(2)
                properties[prop_name] = prop_value
            
            # 提取别名
            aliases = []
            alias_match = re.search(alias_pattern, block)
            if alias_match:
                alias_str = alias_match.group(1)
                # 解析数组: ['name1', 'name2', ...]
                alias_list = re.findall(r"'([^']+)'", alias_str)
                aliases.extend(alias_list)
            
            # 构建实体记录
            entity = {
                "eid": eid,
                "canonical_name": properties.get("official_name_en", ""),
                "canonical_name_cn": properties.get("official_name_cn", ""),
                "ticker": properties.get("ticker", ""),
                "sector": properties.get("sector", ""),
                "aliases": aliases
            }
            
            # 合并所有名称（去重）
            all_names = set()
            if entity["canonical_name"]:
                all_names.add(entity["canonical_name"])
            if entity["canonical_name_cn"]:
                all_names.add(entity["canonical_name_cn"])
            if entity["ticker"]:
                all_names.add(entity["ticker"])
            all_names.update(aliases)
            
            entity["all_names"] = list(all_names)
            
            entities.append(entity)
        
        return entities
    
    def migrate_to_record_manager(self, entities: List[Dict]) -> Dict:
        """
        将提取的实体批量导入到 RecordManager
        
        Returns:
            统计信息字典
        """
        stats = {
            "total": len(entities),
            "success": 0,
            "skipped": 0,
            "errors": []
        }
        
        for i, entity in enumerate(entities):
            try:
                # 检查是否已存在
                existing_eid = self.record_manager.get_eid_by_name(entity["canonical_name"])
                
                if existing_eid:
                    print(f"⏭️  跳过已存在实体: {entity['canonical_name']} ({existing_eid})")
                    stats["skipped"] += 1
                    continue
                
                # 强制使用 align.cypher 中定义的 EID
                record = self.record_manager.register_entity(
                    source_id=f"align:cypher:{i}",
                    names=entity["all_names"],
                    context=f"Sector: {entity.get('sector', 'N/A')}",
                    force_eid=entity["eid"]  # 强制使用黄金标准 EID
                )
                
                print(f"✅ 导入成功: {entity['canonical_name']} → {record.eid}")
                stats["success"] += 1
                
                # 每100条输出进度
                if (i + 1) % 100 == 0:
                    print(f"进度: {i + 1}/{len(entities)} ({(i+1)/len(entities)*100:.1f}%)")
                
            except Exception as e:
                error_msg = f"导入失败: {entity.get('canonical_name', 'Unknown')} - {str(e)}"
                print(f"❌ {error_msg}")
                stats["errors"].append(error_msg)
        
        return stats
    
    def run_migration(self):
        """执行完整迁移流程"""
        print("=" * 60)
        print("🚀 开始迁移 align.cypher 中的实体映射")
        print("=" * 60)
        
        # 步骤1: 提取实体
        print("\n📖 步骤1: 解析 align.cypher...")
        entities = self.extract_entity_mappings()
        print(f"✅ 提取到 {len(entities)} 个实体")
        
        # 步骤2: 导入到 RecordManager
        print("\n💾 步骤2: 导入到 entity_identity.db...")
        stats = self.migrate_to_record_manager(entities)
        
        # 步骤3: 输出统计信息
        print("\n" + "=" * 60)
        print("📊 迁移统计:")
        print(f"  总计: {stats['total']}")
        print(f"  成功: {stats['success']}")
        print(f"  跳过: {stats['skipped']}")
        print(f"  失败: {len(stats['errors'])}")
        
        if stats['errors']:
            print("\n⚠️ 错误详情:")
            for error in stats['errors'][:10]:  # 只显示前10个错误
                print(f"  - {error}")
        
        print("=" * 60)
        print("✅ 迁移完成!")
        
        return stats
    
    def export_golden_mappings(self, output_path: str = "golden_mappings.json"):
        """导出黄金标准映射表（用于快速查询）"""
        entities = self.extract_entity_mappings()
        
        mappings = {}
        for entity in entities:
            eid = entity["eid"]
            for name in entity["all_names"]:
                mappings[name.lower()] = eid
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(mappings, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 黄金映射表已导出: {output_path}")
        return mappings


# ============= 使用示例 =============
if __name__ == "__main__":
    migrator = AlignCypherMigrator()
    
    # 执行迁移
    stats = migrator.run_migration()
    
    # 可选：导出黄金映射表
    migrator.export_golden_mappings()
    
    # 验证：测试查询
    print("\n🔍 验证迁移结果:")
    test_names = ["TSMC", "Goldman Sachs", "NVIDIA", "台积电"]
    for name in test_names:
        eid = migrator.record_manager.get_eid_by_name(name)
        print(f"  {name} → {eid}")
