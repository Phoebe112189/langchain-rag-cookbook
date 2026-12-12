import os
import re
import json

# --- 配置区 ---
# 指向你图片中显示的文件夹根目录
BASE_DIR = r"/Users/phoebewong/Downloads/研报/公众号"
# 重新下载的清单路径
RE_DOWNLOAD_LIST = "re_download_urls.txt"

def get_article_url(content):
    """从 Markdown 头部或正文提取原始 URL"""
    # 匹配常见的 url: 字段或微信原文链接
    url_pattern = r"(https?://mp\.weixin\.qq\.com/s/[a-zA-Z0-9_-]+)"
    match = re.search(url_pattern, content)
    return match.group(1) if match else None

def is_content_empty(content, file_size):
    """判定内容是否属于‘抓取失败’"""
    # 1. 物理大小判定：小于 1KB 基本是碎片
    if file_size < 1024:
        return True, "文件体积过小"
    
    # 2. 关键词判定：识别常见的反爬或错误提示
    fail_keywords = ["操作过于频繁", "内容已被删除", "请在微信内打开", "请输入验证码"]
    for kw in fail_keywords:
        if kw in content:
            return True, f"命中错误词: {kw}"
            
    # 3. 语义判定：如果正文扣除标题后字数太少
    clean_text = re.sub(r'#.*?\n', '', content).strip()
    if len(clean_text) < 100:
        return True, "有效正文字数不足"
        
    return False, "OK"

def main():
    fail_count = 0
    re_download_urls = []

    print(f"🚀 开始审计目录: {BASE_DIR}...")

    # 递归遍历下穿所有文件夹
    for root, dirs, files in os.walk(BASE_DIR):
        for file in files:
            if file.endswith(".md"):
                file_path = os.path.join(root, file)
                file_size = os.path.getsize(file_path)
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    is_fail, reason = is_content_empty(content, file_size)
                    
                    if is_fail:
                        url = get_article_url(content)
                        if url:
                            re_download_urls.append(url)
                            print(f"❌ [失败] {file} | 原因: {reason}")
                        else:
                            print(f"⚠️ [告警] {file} 内容异常但未找到 URL，请手动检查")
                        fail_count += 1
                except Exception as e:
                    print(f"🚨 [报错] 无法读取文件 {file}: {e}")

    # 保存重下载清单
    with open(RE_DOWNLOAD_LIST, 'w', encoding='utf-8') as f:
        for url in set(re_download_urls): # 去重
            f.write(f"{url}\n")

    print(f"\n--- 审计结束 ---")
    print(f"统计：共发现 {fail_count} 篇异常文章。")
    print(f"清单已生成至: {RE_DOWNLOAD_LIST}，你可以直接将其喂给 MinerU 重新抓取。")

if __name__ == "__main__":
    main()