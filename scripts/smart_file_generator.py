import os
import sys
import time
import json
import argparse
from pathlib import Path

# 尝试导入 Quartz 用于 macOS 活跃检测
try:
    import Quartz
    HAS_QUARTZ = True
except ImportError:
    HAS_QUARTZ = False

# 配置路径
DOCUMENTS_DIR = Path("/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/")
PROCESSED_METADATA_DIR = Path("/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/processed_metadata/")
ORIGINAL_MD_DIR = Path("/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/original_md/")

# 用户提醒
print("\n💡 提示：请确保已安装必要依赖：")
print("   pip install pyobjc-framework-Quartz watchdog\n")

def get_idle_time():
    """获取 macOS 系统闲置时间（秒）"""
    if not HAS_QUARTZ:
        return None
    # 返回自上次输入事件以来的秒数
    return Quartz.CGEventSourceSecondsSinceLastEventType(
        Quartz.kCGEventSourceStateCombinedSessionState, 
        Quartz.kCGAnyInputEventType
    )

def is_json_empty(json_path):
    """检查 JSON 文件是否为空（只有 {} 占位符）"""
    if not json_path.exists():
        return True
    try:
        with open(json_path, "r", encoding="utf-8") as f:
            content = f.read().strip()
            # 检查是否为空或只有 {}
            if not content or content == "{}":
                return True
            # 尝试解析 JSON，如果解析后是空字典，也算空
            data = json.loads(content)
            if isinstance(data, dict) and len(data) == 0:
                return True
            return False
    except (json.JSONDecodeError, Exception) as e:
        # 如果无法解析，认为不是空文件
        return False

def scan_and_generate():
    """全量扫描并生成占位 JSON，同时移动已处理的文件"""
    if not DOCUMENTS_DIR.exists():
        print(f"❌ 错误：监控目录不存在 {DOCUMENTS_DIR}")
        return

    # 确保目录存在
    PROCESSED_METADATA_DIR.mkdir(parents=True, exist_ok=True)
    ORIGINAL_MD_DIR.mkdir(parents=True, exist_ok=True)

    count_generated = 0
    count_moved_md = 0
    count_moved_json = 0
    
    # 只扫描根目录下的 .md 文件，排除子目录（processed_metadata 和 original_md）
    for md_file in DOCUMENTS_DIR.glob("*.md"):
        # 跳过已经在子目录中的文件
        if "processed_metadata" in str(md_file) or "original_md" in str(md_file):
            continue
            
        base_name = md_file.stem
        
        # 路径 A: md 文件同级目录下的 json
        json_path_a = md_file.with_suffix(".json")
        
        # 路径 B: processed_metadata 目录下的 json
        json_path_b = PROCESSED_METADATA_DIR / f"{base_name}.json"
        
        # 检查是否存在非空的 JSON 文件
        json_exists_and_not_empty = False
        json_to_move = None
        
        if json_path_b.exists() and not is_json_empty(json_path_b):
            # processed_metadata 中已有非空 JSON
            json_exists_and_not_empty = True
        elif json_path_a.exists() and not is_json_empty(json_path_a):
            # 同级目录中有非空 JSON
            json_exists_and_not_empty = True
            json_to_move = json_path_a
        
        # 如果存在非空的 JSON，移动 md 和 json 文件
        if json_exists_and_not_empty:
            # 移动 md 文件到 original_md
            target_md = ORIGINAL_MD_DIR / md_file.name
            if not target_md.exists():
                try:
                    md_file.rename(target_md)
                    print(f"📦 [移动] MD 文件已移动: {md_file.name} -> original_md/")
                    count_moved_md += 1
                except Exception as e:
                    print(f"❌ [错误] 移动 MD 文件失败 {md_file.name}: {e}")
            else:
                # 目标文件已存在，删除源文件
                try:
                    md_file.unlink()
                    print(f"🗑️  [清理] 删除重复的 MD 文件: {md_file.name}")
                    count_moved_md += 1
                except Exception as e:
                    print(f"❌ [错误] 删除 MD 文件失败 {md_file.name}: {e}")
            
            # 移动 json 文件到 processed_metadata（如果不在那里）
            if json_to_move:
                target_json = PROCESSED_METADATA_DIR / json_to_move.name
                if not target_json.exists():
                    try:
                        json_to_move.rename(target_json)
                        print(f"📦 [移动] JSON 文件已移动: {json_to_move.name} -> processed_metadata/")
                        count_moved_json += 1
                    except Exception as e:
                        print(f"❌ [错误] 移动 JSON 文件失败 {json_to_move.name}: {e}")
                else:
                    # 目标文件已存在，删除源文件
                    try:
                        json_to_move.unlink()
                        print(f"🗑️  [清理] 删除重复的 JSON 文件: {json_to_move.name}")
                        count_moved_json += 1
                    except Exception as e:
                        print(f"❌ [错误] 删除 JSON 文件失败 {json_to_move.name}: {e}")
        else:
            # 如果两个路径下都不存在同名 json，创建占位 JSON
            if not json_path_a.exists() and not json_path_b.exists():
                try:
                    with open(json_path_a, "w", encoding="utf-8") as f:
                        f.write("{}")
                    print(f"✨ [生成] 检测到新研报: {md_file.name}，已生成占位 JSON。")
                    count_generated += 1
                except Exception as e:
                    print(f"❌ [错误] 生成占位 JSON 失败 {md_file.name}: {e}")
    
    # 输出统计信息
    if count_generated > 0:
        print(f"✅ 完成：总计生成 {count_generated} 个占位文件。")
    if count_moved_md > 0:
        print(f"✅ 完成：总计移动 {count_moved_md} 个 MD 文件到 original_md/。")
    if count_moved_json > 0:
        print(f"✅ 完成：总计移动 {count_moved_json} 个 JSON 文件到 processed_metadata/。")
    if count_generated == 0 and count_moved_md == 0 and count_moved_json == 0:
        print("ℹ️  没有需要处理的文件。")

def main():
    parser = argparse.ArgumentParser(description="Smart File Monitor for RAG Metadata")
    parser.add_argument("--now", action="store_true", help="立即执行一次全量扫描")
    args = parser.parse_args()

    if args.now:
        print("🚀 正在执行立即全量扫描...")
        scan_and_generate()
        return

    print("👀 [Smart Watch] 监控脚本启动。模式：智能活跃检测 (macOS)")
    
    while True:
        idle_time = get_idle_time()
        
        if idle_time is None:
            # 兜底方案：无法获取 idle 时间，默认 30 分钟轮询
            print("⚠️ 无法获取系统闲置时间，切换至 30 分钟轮询模式。")
            scan_and_generate()
            time.sleep(1800)
            continue

        if idle_time < 600:
            # 活跃模式：每 10 分钟扫描一次
            print(f"🍏 [Smart Watch] 电脑表现活跃 (闲置: {int(idle_time)}s)，执行扫描...")
            scan_and_generate()
            # 等待 10 分钟 (600s)
            time.sleep(600)
        else:
            # 休眠模式
            sys.stdout.write(f"\r💤 [Smart Watch] 电脑进入休眠模式 (闲置: {int(idle_time)}s)，暂停扫描...")
            sys.stdout.flush()
            # 每分钟检查一次是否恢复活跃
            time.sleep(60)

if __name__ == "__main__":
    main()
