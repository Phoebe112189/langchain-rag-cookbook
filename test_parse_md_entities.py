"""
独立测试脚本：验证 _parse_md_entities 函数
不依赖其他模块，直接测试解析逻辑
"""
import re
from pathlib import Path
from typing import List, Dict

def _parse_md_entities(md_path: str = "entity_review_list.md") -> List[Dict]:
    """
    解析 entity_review_list.md - 标准 Markdown 表格格式
    
    支持两种表格格式:
    1. 待审查实体: | 序号 | 原始名称 | 来源库 | 权重 | 字段/标签 | ...
    2. 已存在实体: | 序号 | 原始名称 | 来源库 | 权重 | 标准名 | Ticker | 状态 |
    """
    entities = []
    current_section = None
    
    md_file = Path(md_path)
    if not md_file.exists():
        print(f"❌ 文件不存在: {md_path}")
        return []
    
    with open(md_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    for i, line in enumerate(lines):
        line = line.strip()
        
        # 识别章节
        if "## 待审查实体" in line:
            current_section = "pending"
            continue
        elif "## 已存在实体" in line:
            current_section = "existing"
            continue
        
        # 跳过表头和分隔符
        if line.startswith("| 序号") or line.startswith("|---"):
            continue
        
        # 解析表格行
        if line.startswith("|") and current_section:
            # 分割表格单元格
            cells = [cell.strip() for cell in line.split("|")[1:-1]]
            
            if len(cells) < 4:
                continue
            
            try:
                seq_num = int(cells[0]) if cells[0].isdigit() else 0
                name = cells[1]
                source = cells[2]
                weight = int(cells[3]) if cells[3].isdigit() else 0
                
                if not name or name == "":
                    continue
                
                entity = {
                    "name": name,
                    "names": [name],
                    "source": source,
                    "weight": weight,
                    "section": current_section
                }
                
                # 待审查实体
                if current_section == "pending":
                    entity["status"] = "❓ 待审查"
                    if len(cells) >= 6:
                        suggested_name = cells[5].strip()
                        suggested_ticker = cells[6].strip() if len(cells) >= 7 else ""
                        if suggested_name:
                            entity["suggested_canonical"] = suggested_name
                        if suggested_ticker:
                            entity["suggested_ticker"] = suggested_ticker
                
                # 已存在实体
                elif current_section == "existing":
                    if len(cells) >= 7:
                        canonical_name = cells[4].strip()
                        ticker = cells[5].strip()
                        status = cells[6].strip()
                        
                        entity["canonical_name"] = canonical_name
                        entity["ticker"] = ticker
                        entity["status"] = status
                        
                        # 添加别名
                        if canonical_name:
                            entity["names"].append(canonical_name)
                        if ticker:
                            entity["names"].append(ticker)
                
                entities.append(entity)
                
            except (ValueError, IndexError) as e:
                # 跳过解析失败的行
                continue
    
    return entities


if __name__ == "__main__":
    print("\n" + "="*60)
    print("🚀 测试 _parse_md_entities 函数")
    print("="*60 + "\n")
    
    try:
        # 测试解析
        entities = _parse_md_entities()
        
        if not entities:
            print("❌ 未解析到任何实体")
            exit(1)
        
        print(f"✅ 成功解析 {len(entities)} 个实体\n")
        
        # 统计
        existing = [e for e in entities if e.get('status') == '✅ 已存在']
        pending = [e for e in entities if e.get('status') == '❓ 待审查']
        
        print(f"📊 统计信息:")
        print(f"  - 已存在实体: {len(existing)}")
        print(f"  - 待审查实体: {len(pending)}")
        
        # 显示前5个已存在实体
        if existing:
            print(f"\n📋 前5个已存在实体:")
            for i, entity in enumerate(existing[:5], 1):
                ticker = entity.get('ticker', 'N/A')
                canonical = entity.get('canonical_name', 'N/A')
                print(f"  {i}. {entity.get('name')} → {canonical} ({ticker}) [权重: {entity.get('weight')}]")
        
        # 显示前5个待审查实体
        if pending:
            print(f"\n📋 前5个待审查实体:")
            for i, entity in enumerate(pending[:5], 1):
                suggested = entity.get('suggested_canonical', 'N/A')
                print(f"  {i}. {entity.get('name')} [建议: {suggested}] [权重: {entity.get('weight')}]")
        
        # 验证数据完整性
        print(f"\n🔍 数据完整性检查:")
        issues = []
        
        # 检查已存在实体是否有 ticker
        existing_without_ticker = [e for e in existing if not e.get('ticker')]
        if existing_without_ticker:
            issues.append(f"⚠️  {len(existing_without_ticker)} 个已存在实体缺少 ticker")
        
        # 检查权重分布
        weights = [e.get('weight', 0) for e in entities]
        if weights:
            print(f"  - 权重范围: {min(weights)} - {max(weights)}")
            print(f"  - 平均权重: {sum(weights) / len(weights):.1f}")
        
        if issues:
            for issue in issues:
                print(f"  {issue}")
        else:
            print("  ✅ 数据完整性检查通过")
        
        print("\n" + "="*60)
        print("✅ 测试通过！_parse_md_entities 函数工作正常")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        exit(1)
