#!/usr/bin/env python3
"""
诊断 Supabase 数据库连接问题
"""
import os
from dotenv import load_dotenv
import urllib.parse

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

print("="*70)
print("🔍 Supabase 数据库连接诊断")
print("="*70)
print()

if not DATABASE_URL:
    print("❌ DATABASE_URL 未配置")
    exit(1)

print("📋 连接字符串分析：")
print()

# 解析连接字符串
try:
    # 移除协议前缀
    url = DATABASE_URL.replace("postgresql+psycopg://", "")
    
    # 分解 URL
    parts = url.split("@")
    if len(parts) != 2:
        print("❌ 连接字符串格式错误")
        print("正确格式: postgresql+psycopg://user:password@host:port/database")
        exit(1)
    
    # 获取认证部分
    auth_part = parts[0]
    host_part = parts[1]
    
    # 分解认证信息
    if ":" in auth_part:
        username, password = auth_part.split(":", 1)
    else:
        username = auth_part
        password = "(未提供密码)"
    
    # 分解主机信息
    host_and_db = host_part.split("/")
    host_port = host_and_db[0]
    database = host_and_db[1] if len(host_and_db) > 1 else "(未指定)"
    
    # 显示信息
    print(f"✅ 用户名: {username}")
    print(f"✅ 密码长度: {len(password)} 字符")
    print(f"✅ 主机: {host_port.split(':')[0]}")
    print(f"✅ 端口: {host_port.split(':')[1] if ':' in host_port else '5432'}")
    print(f"✅ 数据库: {database}")
    print()
    
    # 检查密码中的特殊字符
    print("🔍 密码特殊字符检查：")
    special_chars = ['@', '/', ':', '?', '#', '[', ']', '%', '&', '=']
    found_special = [char for char in special_chars if char in password]
    
    if found_special:
        print(f"⚠️  发现特殊字符: {', '.join(found_special)}")
        print(f"   特殊字符需要 URL 编码！")
        print()
        print("🔧 密码编码建议：")
        encoded_password = urllib.parse.quote(password, safe='')
        print(f"   原始密码: {password}")
        print(f"   编码后: {encoded_password}")
        print()
        print("✅ 修正后的连接字符串：")
        fixed_url = f"postgresql+psycopg://{username}:{encoded_password}@{host_part}"
        print(f"   {fixed_url}")
        print()
        print("💡 请将上面的连接字符串复制到 .env 文件中")
    else:
        print("✅ 密码不包含需要编码的特殊字符")
        print()
        print("可能的问题：")
        print("  1. 密码复制时有遗漏或多余空格")
        print("  2. Supabase 项目密码设置错误")
        print("  3. 使用了错误的连接字符串类型")
        print()
        print("解决方案：")
        print("  1. 重新从 Supabase 复制连接字符串")
        print("  2. 或者重置数据库密码")
    
    print()
    print("="*70)
    print("📖 详细步骤")
    print("="*70)
    print()
    print("方案1：重新获取正确的连接字符串")
    print("  1. 访问 Supabase 项目: https://supabase.com/dashboard")
    print("  2. 选择你的项目")
    print("  3. 左侧 Database → Connection string → URI")
    print("  4. 点击眼睛图标显示密码")
    print("  5. 完整复制连接字符串")
    print("  6. 在开头添加 '+psycopg'")
    print()
    print("方案2：重置数据库密码")
    print("  1. 访问项目 Settings → Database")
    print("  2. Database Password → Reset password")
    print("  3. 保存新密码（简单点，无特殊字符）")
    print("  4. 更新 .env 中的 DATABASE_URL")
    print()
    
except Exception as e:
    print(f"❌ 解析失败: {e}")
    print()
    print("连接字符串格式应该是：")
    print("postgresql+psycopg://username:password@host:port/database")

