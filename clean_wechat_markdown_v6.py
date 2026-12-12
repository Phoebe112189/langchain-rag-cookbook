#!/usr/bin/env python3
"""
Clean noise from WeChat Official Account exported Markdown files.
Removes promotional content, excessive whitespace, and platform-specific artifacts.
"""

import re
import sys
from pathlib import Path


def clean_wechat_markdown(content: str) -> str:
    """
    Clean noise from WeChat article Markdown.
    
    Args:
        content: Raw Markdown content from WeChat export
        
    Returns:
        Cleaned Markdown content with noise removed
    """
    lines = content.split('\n')
    cleaned_lines = []

    def normalize_text(text: str) -> str:
        # Strip common markdown emphasis so pattern checks are more reliable
        return re.sub(r'[\*_`]+', '', text).strip()

    def is_image_line(text: str) -> bool:
        stripped = text.strip()
        if not stripped:
            return False
        stripped = stripped.strip('*_')
        return bool(re.match(r'^!\[.*?\]\([^)]*\)\s*$', stripped, re.IGNORECASE))

    def is_link_line(text: str) -> bool:
        stripped = text.strip()
        if not stripped:
            return False
        if stripped.startswith('http'):
            return True
        if re.match(r'^\[.+\]\(.+\)\s*$', stripped):
            return True
        if re.match(r'^[\*\-\d\.]+\s+\[.+\]\(.+\)\s*$', stripped):
            return True
        return False

    def is_reference_header(text: str) -> bool:
        norm = normalize_text(text)
        header = norm.rstrip('：:').strip()
        return header in {
            '相关阅读',
            '相关内容',
            '相关链接',
            '相关文章',
            '推荐阅读',
            '延伸阅读',
            '扩展阅读',
            '参考资料',
            '参考文献',
        }

    def is_disclaimer_line(text: str) -> bool:
        norm = normalize_text(text)
        if re.match(r'^(免责申明|免责声明|转载申明|转载声明|申明|声明)[:：]', norm):
            return True
        if '版权' in norm and ('问题' in norm or '联系' in norm or '删除' in norm):
            return True
        return False

    def is_promo_line(text: str) -> bool:
        norm = normalize_text(text)
        if not norm:
            return False
        if ('扫码' in norm or '扫描' in norm) and '二维码' in norm:
            return True
        if '关注' in norm and '公众号' in norm:
            return True
        if '阅读原文' in norm:
            return True
        if '微店' in norm or '店铺' in norm or '小店' in norm:
            return True
        if '已领' in norm and '请忽略' in norm:
            return True
        if '更新下载' in norm or '更新提醒' in norm or '更新预告' in norm:
            return True
        if norm.startswith('提醒') and any(k in norm for k in ['更新', '下载', '领取', '忽略']):
            return True
        if ('全店' in norm and any(k in norm for k in ['打包', '资料', '汇总', '合集'])):
            return True
        if ('资料' in norm and any(k in norm for k in ['打包', '汇总', '合集'])):
            return True
        if ('购买' in norm or '下单' in norm) and any(k in norm for k in ['全店', '资料', '打包', '合集']):
            return True
        if any(k in norm for k in ['价格', '原价', '优惠', '折扣', '仅需', '仅收']) and '元' in norm:
            return True
        if any(k in norm for k in ['PDF', 'PPT', '电子书']) and any(k in norm for k in ['资料', '打包', '汇总', '合集']):
            return True
        if '架构师技术全店' in norm:
            return True
        if '全店内容' in norm and '更新' in norm:
            return True
        if re.match(r'^以下文章来源于', norm):
            return True
        if re.match(r'^(作者|来源|微信号|原标题|编辑|责编|排版|审核)[:：]', norm):
            return True
        if re.match(r'^聚焦.+(知识分享|专业知识分享)', norm):
            return True
        return False
    
    # Exact match patterns - must match the entire line (after stripping)
    exact_noise_patterns = [
        r'^原创\s*$',
        r'^阅读原文\s*$',
        r'^阅读\s+\d+\s*$',  # Read count like "阅读 999"
        r'^点个在看你最好看\s*$',
        r'^喜欢此内容的人还喜欢\s*$',
        r'^微信扫一扫\s*$',
        r'^关注该公众号\s*$',
        r'^收录于合集\s*$',
        r'^#.+\d+个\s*$',  # Collection count like "#专题 3个"
        r'^长按二维码\s*$',
        r'^扫码关注\s*$',
        r'^分享\s*$',
        r'^收藏\s*$', 
        r'^点赞\s*$',
        r'^在看\s*$',
        r'^分享\s+收藏\s+点赞\s+在看\s*$',
        r'^!\[\]\(data:image/svg\+xml',  # SVG placeholder images
        r'^在小说阅读器中沉浸阅读\s*$',
        r'^\[\s*\]$',
    ]
    
    # Section header patterns - common promotional section headers
    # These will be removed along with subsequent promotional content
    # BUT only if they appear near the end of the file
    # Section header patterns - common promotional section headers
    # These will be removed along with subsequent promotional content
    # BUT only if they appear near the end of the file
    # NOTE: Order matters! Earlier patterns are checked first
    promotional_section_headers = [
        r'^\*\*相关阅读[：:]\*\*',  # **相关阅读：** - CHECK FIRST
        r'^相关阅读[：:]',  # 相关阅读： - CHECK FIRST
        r'^\*\*相关内容[：:]\*\*',
        r'^相关内容[：:]',
        r'^\*\*相关链接[：:]\*\*',
        r'^相关链接[：:]',
        r'^\*\*更新提醒[：:]\*\*',  
        r'^更新提醒[：:]',
        r'^\*\*转载申明[：:]\*\*',
        r'^转载申明[：:]',
        r'^\*\*免责申明[：:]\*\*',
        r'^免责申明[：:]',
        r'^\*\*免责声明[：:]\*\*',
        r'^免责声明[：:]',
        r'^\*\*申明[：:]\*\*',
        r'^申明[：:]',
        r'^\*\*声明[：:]\*\*',
        r'^声明[：:]',
        r'^\*\*推荐阅读\*\*',
        r'^推荐阅读',
        r'^\*\*温馨提示[：:]\*\*',
        r'^温馨提示[：:]',
    ]
    
    # Partial match patterns - can appear anywhere in line
    partial_noise_patterns = [
        r'!\[图片\]\(data:image',  # Base64 encoded placeholder images
        r'!\[.*?\]\(data:image',  # Any data:image inline images
        r'qrcode',  # QR code related
        r'!\[.*?\]\(https?://mmbiz\.qpic\.cn/',  # WeChat CDN images
        r'!\[.*?\]\(https?://wx\.qlogo\.cn/',  # WeChat avatar images
        r'!\[.*?\]\(https?://mmbiz\.qlogo\.cn/',  # WeChat avatar images (alt domain)
        r'\[.*?\]\(javascript:void\\?\(0\\?\);?\)',  # JavaScript void links anywhere in the line
        r'\[.*?\]\(javascript:[^)]+\)',  # Any javascript: links (e.g., javascript:;)
    ]
    
    # Line patterns that match specific formats (using fullmatch on stripped line)
    line_format_patterns = [
        # (Moved JavaScript void pattern to partial_noise_patterns to catch it anywhere in line)
    ]
    
    # Header metadata patterns (only apply to first 30 lines)
    header_patterns = [
        r'^\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}',  # Timestamps
        r'^原文链接[:：]',
        r'^!\[cover_image\]',  # Cover image in first line
        r'^以下文章来源于',
        r'^作者[:：]',
        r'^来源[:：]',
        r'^微信号[:：]',
    ]
    
    consecutive_empty = 0
    max_consecutive_empty = 2
    found_first_heading = False
    line_count = 0
    
    # Detect where the main content starts (章节标题)
    content_start_line = -1
    front_reference_start = -1  # Track reference block in the front section
    
    # First pass: find content start and front references
    for i, line in enumerate(lines):
        stripped = line.strip()
        
        # Detect main content start markers (chapter titles)
        if content_start_line == -1:
            # Pattern 1: Chinese chapter numbers with bold or colon
            if re.match(r'^\*\*[一二三四五六七八九十]+、', stripped):  # **一、**
                content_start_line = i
                break
            # Pattern 2: Chinese chapter numbers plain
            if re.match(r'^[一二三四五六七八九十]+、', stripped):  # 一、
                content_start_line = i
                break
            # Pattern 3: Markdown headers with Chinese numbers
            if re.match(r'^#{1,3}\s*[一二三四五六七八九十]+、', stripped):  # ## 一、
                content_start_line = i
                break
            # Pattern 4: Numbered sections with bold
            if re.match(r'^\*\*\d+[\.\、]', stripped):  # **1.** or **1、**
                content_start_line = i
                break
            # Pattern 5: Consecutive numbered lists (at least 3 items)
            if re.match(r'^1[\.\、]\s*\*\*', stripped):  # 1. **something** or 1、**something**
                # Check if followed by 2. and 3.
                if i + 2 < len(lines):
                    next1 = lines[i+1].strip()
                    next2 = lines[i+2].strip()
                    if re.match(r'^2[\.\、]', next1) and re.match(r'^3[\.\、]', next2):
                        content_start_line = i
                        break
    
    # Track reference block in front section (before content start)
    if content_start_line != -1:
        for i in range(min(content_start_line, 120)):  # Only check first 120 lines
            stripped = lines[i].strip()
            if is_reference_header(stripped):
                front_reference_start = i
                break

    in_reference_block = False
    in_bracket_block = False
    
    # Second pass: clean lines
    for i, line in enumerate(lines):
        stripped = line.strip()
        line_count += 1
        
        # Skip "相关阅读" section in the front (before main content)
        if front_reference_start != -1 and content_start_line != -1:
            if i >= front_reference_start and i < content_start_line:
                # Skip lines in the "相关阅读" block
                # But preserve text that's NOT part of the reference list
                # Only skip if it's: the header, links, or separator lines
                if (is_link_line(stripped) or 
                    is_reference_header(stripped) or
                    stripped.startswith('=') or
                    not stripped):  # empty lines
                    continue
                # If it's substantial text (>50 chars, not a link), keep it (it's intro/summary)
                if len(stripped) > 50 and not stripped.startswith('[') and not stripped.startswith('http'):
                    pass  # Keep this line, it's intro text
                else:
                    continue  # Skip other reference-related lines
        
        # Mark when we found the actual article title (ATX or Setext heading)
        if not found_first_heading:
            if stripped.startswith('#'):
                found_first_heading = True
            elif re.match(r'^[=\-]{3,}\s*$', stripped):
                found_first_heading = True

        # Apply header patterns only before first heading and within first 30 lines
        if not found_first_heading and line_count <= 30:
            if any(re.search(pattern, stripped) for pattern in header_patterns):
                continue

        # Skip bracket-style attribution blocks (often author/channel cards)
        if in_bracket_block:
            if stripped.startswith('](') or stripped == ']':
                in_bracket_block = False
            continue
        if stripped == '[' and line_count <= 80:
            in_bracket_block = True
            continue

        # Skip reference blocks triggered by headers (相关阅读/相关内容/推荐阅读)
        if in_reference_block:
            if not stripped:
                continue
            if is_link_line(stripped) or is_image_line(stripped) or stripped.startswith(('=', '-', '*', '·', '•')):
                continue
            # Exit block on first substantive non-link line
            in_reference_block = False

        if is_reference_header(stripped):
            in_reference_block = True
            continue
        
        # Skip exact noise patterns
        if any(re.fullmatch(pattern, stripped, re.IGNORECASE) for pattern in exact_noise_patterns):
            continue

        # Skip disclaimer/metadata/promotional lines
        if is_disclaimer_line(stripped) or is_promo_line(stripped):
            continue

        # Skip standalone image lines
        if is_image_line(stripped):
            continue
        
        # Skip partial noise patterns
        if any(re.search(pattern, stripped, re.IGNORECASE) for pattern in partial_noise_patterns):
            continue
            
        # Handle empty lines - limit consecutive empty lines
        if not stripped:
            consecutive_empty += 1
            if consecutive_empty <= max_consecutive_empty:
                cleaned_lines.append(line)
            continue
        else:
            consecutive_empty = 0
            
        cleaned_lines.append(line)
    
    # Join lines
    result = '\n'.join(cleaned_lines)
    
    # Smart footer detection - only remove promotional sections at the END of the file
    # Strategy: Find the last occurrence of promotional headers, verify it's actually at the end
    
    # Pattern 1: Find "往期推荐" or similar followed by links (these are always at the end)
    result = re.sub(
        r'\n+·?往期.*?·?\s*\n+(\[.+?\]\(.+?\)\s*\n*)+',
        '\n',
        result,
        flags=re.IGNORECASE
    )
    
    # Pattern 2: Lines with mostly "=" signs (separator lines) - only if near the end
    # Find all separator line positions
    separator_positions = [m.start() for m in re.finditer(r'\n={50,}\n', result)]
    if separator_positions:
        last_separator = separator_positions[-1]
        # Check if there's substantial content (>200 chars) after the last separator
        content_after = result[last_separator:].strip()
        # If content after separator is mostly links/short lines, it's promotional
        lines_after = [l.strip() for l in content_after.split('\n') if l.strip()]
        link_count = sum(1 for l in lines_after if l.startswith('[') or l.startswith('http'))
        
        # If >70% are links or there's <5 substantial lines, consider it promotional
        if len(lines_after) > 0 and (link_count / len(lines_after) > 0.7 or len(lines_after) < 5):
            result = result[:last_separator].rstrip() + '\n'
    
    # Pattern 3: Common promotional footers - check in last 50% of document
    doc_length = len(result)
    last_50_percent_start = int(doc_length * 0.5)
    
    # Find promotional headers in last 50%
    promotional_footer_start = -1
    for pattern in promotional_section_headers:
        matches = list(re.finditer(pattern, result[last_50_percent_start:], re.MULTILINE | re.IGNORECASE))
        if matches:
            # Found a promotional header in the last 50%
            # Check if content after it is mostly links/promotional
            match_pos_in_full = last_50_percent_start + matches[0].start()
            content_after = result[match_pos_in_full:].strip()
            lines_after = [l.strip() for l in content_after.split('\n') if l.strip() and l.strip() not in ['', '='*20]]
            
            if len(lines_after) > 0:
                # Count links and short promotional lines
                link_or_promo_count = sum(1 for l in lines_after 
                                         if l.startswith('[') 
                                         or l.startswith('http')
                                         or re.match(r'^[\*\-]\s+\[.+\]', l)  # List item with link
                                         or re.match(r'^\*\*[^*]+\*\*\s*$', l)  # Bold headers like **转载申明：**
                                         or '下载' in l or '获取' in l or '关注' in l or '购买' in l
                                         or len(l) < 30)  # Very short lines
                
                # Count substantive content lines (long text without promotional keywords)
                substantive_lines = sum(1 for l in lines_after 
                                       if len(l) > 80 
                                       and not l.startswith('[')
                                       and not re.match(r'^\*\*[^*]+\*\*', l)
                                       and not any(kw in l for kw in ['购买', '下载', '获取', '关注', '扫描', '二维码', '微店', '公众号']))
                
                
                # If >70% is promotional OR there are <3 substantive lines, mark as footer
                if (link_or_promo_count / len(lines_after) > 0.7) or substantive_lines < 3:
                    if promotional_footer_start == -1 or match_pos_in_full < promotional_footer_start:
                        promotional_footer_start = match_pos_in_full
    
    # Truncate at promotional footer if found
    if promotional_footer_start != -1:
        result = result[:promotional_footer_start].rstrip() + '\n'
    
    # Pattern 4: Specific footer patterns at document end
    footer_removal_patterns = [
        r'\n+感兴趣.+?(下载|获取|回复).+$',
        r'\n+关注.+?公众号.+?(回复|对话框).+$',
    ]
    
    for pattern in footer_removal_patterns:
        result = re.sub(pattern, '', result, flags=re.DOTALL | re.IGNORECASE)
    
    # Clean up multiple consecutive empty lines (more than 2)
    result = re.sub(r'\n{4,}', '\n\n\n', result)
    
    # Remove trailing whitespace from each line
    result = '\n'.join(line.rstrip() for line in result.split('\n'))
    
    # Ensure file ends with single newline
    result = result.rstrip() + '\n'
    
    return result


def main():
    """Interactive batch processing mode with default path support."""
    import os
    
    # Interactive mode - ask for input path
    print("=" * 60)
    print("WeChat Markdown Cleaner - Interactive Mode")
    print("=" * 60)
    
    default_path = "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/AI产业链"
    
    print(f"\n请输入要清理的文件或目录路径")
    print(f"（直接回车使用默认路径）")
    print(f"默认路径: {default_path}")
    
    user_input = input("\n路径: ").strip()
    
    # Use default path if empty
    input_path = Path(user_input) if user_input else Path(default_path)
    input_path = Path(os.path.expanduser(str(input_path)))  # Expand ~ if present
    
    if not input_path.exists():
        print(f"\n❌ 错误: 路径不存在: {input_path}")
        sys.exit(1)
    
    # Collect all markdown files
    md_files = []
    
    if input_path.is_file():
        # Single file
        if input_path.suffix == '.md':
            md_files.append(input_path)
        else:
            print(f"\n❌ 错误: 不是 Markdown 文件: {input_path}")
            sys.exit(1)
    else:
        # Directory - recursively find all .md files
        print(f"\n🔍 正在搜索 Markdown 文件...")
        md_files = list(input_path.rglob('*.md'))
        
        if not md_files:
            print(f"\n❌ 错误: 在 {input_path} 中未找到 Markdown 文件")
            sys.exit(1)
    
    # Show found files and confirm
    print(f"\n📁 找到 {len(md_files)} 个 Markdown 文件:")
    for i, file in enumerate(md_files[:10], 1):  # Show first 10
        try:
            rel_path = file.relative_to(input_path if input_path.is_dir() else input_path.parent)
        except ValueError:
            rel_path = file.name
        print(f"  {i}. {rel_path}")
    
    if len(md_files) > 10:
        print(f"  ... 还有 {len(md_files) - 10} 个文件")
    
    # Confirm
    print(f"\n⚠️  警告: 这将直接修改原文件（覆盖原内容）")
    confirm = input(f"确认要清理这 {len(md_files)} 个文件? (y/n): ").strip().lower()
    
    if confirm != 'y':
        print("\n❌ 已取消")
        sys.exit(0)
    
    # Process files
    print(f"\n🚀 开始清理...")
    print("=" * 60)
    
    success_count = 0
    error_count = 0
    
    for i, file_path in enumerate(md_files, 1):
        try:
            rel_path = file_path.relative_to(input_path if input_path.is_dir() else input_path.parent)
        except ValueError:
            rel_path = file_path.name
        
        print(f"\n[{i}/{len(md_files)}] 处理: {rel_path}")
        
        try:
            # Read input
            content = file_path.read_text(encoding='utf-8')
            
            # Clean
            cleaned = clean_wechat_markdown(content)
            
            # Write back to same file (overwrite)
            file_path.write_text(cleaned, encoding='utf-8')
            
            # Calculate stats
            original_lines = content.count('\n')
            cleaned_lines = cleaned.count('\n')
            removed = original_lines - cleaned_lines
            
            print(f"  ✅ 完成! 删除了 {removed} 行 ({original_lines} → {cleaned_lines})")
            success_count += 1
            
        except Exception as e:
            print(f"  ❌ 错误: {e}")
            error_count += 1
    
    # Summary
    print("\n" + "=" * 60)
    print(f"✨ 清理完成!")
    print(f"  成功: {success_count} 个文件")
    if error_count > 0:
        print(f"  失败: {error_count} 个文件")
    print("=" * 60)


if __name__ == '__main__':
    main()
