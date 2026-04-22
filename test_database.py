#!/usr/bin/env python3
"""
测试 PostgreSQL 数据库连接和 pgvector 扩展
"""
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

print("="*60)
print("📊 PostgreSQL 数据库连接测试")
print("="*60)
print()

if not DATABASE_URL:
    print("❌ DATABASE_URL 未配置")
    print()
    print("请在 .env 文件中添加：")
    print("DATABASE_URL=postgresql+psycopg://user:pass@host:5432/db")
    print()
    print("获取数据库：")
    print("  - Supabase: https://supabase.com (推荐)")
    print("  - Neon: https://neon.tech")
    print("  - 本地: brew install postgresql@16")
    exit(1)

print(f"✅ DATABASE_URL 已配置")
print(f"连接字符串: {DATABASE_URL[:50]}...")
print()

print("🔌 尝试连接数据库...")
try:
    import psycopg
    
    # 修改连接字符串格式（去掉 +psycopg）
    conn_str = DATABASE_URL.replace("postgresql+psycopg://", "postgresql://")
    
    # 连接数据库
    with psycopg.connect(conn_str) as conn:
        with conn.cursor() as cur:
            # 测试连接
            cur.execute("SELECT version();")
            version = cur.fetchone()[0]
            print(f"✅ 数据库连接成功！")
            print(f"📌 PostgreSQL 版本: {version.split(',')[0]}")
            print()
            
            # 检查 pgvector 扩展
            print("🔍 检查 pgvector 扩展...")
            cur.execute("SELECT * FROM pg_extension WHERE extname = 'vector';")
            result = cur.fetchone()
            
            if result:
                print(f"✅ pgvector 扩展已安装")
                
                # 获取扩展版本
                cur.execute("SELECT extversion FROM pg_extension WHERE extname = 'vector';")
                version = cur.fetchone()[0]
                print(f"📌 pgvector 版本: {version}")
            else:
                print(f"⚠️  pgvector 扩展未安装")
                print()
                print("请在数据库中执行以下 SQL：")
                print("  CREATE EXTENSION IF NOT EXISTS vector;")
                print()
                print("执行方式：")
                print("  - Supabase: SQL Editor → New query → 粘贴并运行")
                print("  - psql: psql your_database -c 'CREATE EXTENSION vector;'")
                exit(1)
            
            print()
            print("="*60)
            print("🎉 数据库配置完成！可以开始使用 RAG 系统了")
            print("="*60)
            print()
            print("下一步：")
            print("  1. 运行数据摄取: python3 rag/ingestion.py")
            print("  2. 启动 RAG 服务: langgraph dev")
            
except ImportError:
    print("❌ psycopg 未安装")
    print()
    print("请安装依赖：")
    print("  pip install psycopg")
    exit(1)
    
except Exception as e:
    print(f"❌ 连接失败: {e}")
    print()
    print("💡 请检查：")
    print("   1. DATABASE_URL 格式是否正确")
    print("      正确格式: postgresql+psycopg://user:pass@host:5432/db")
    print("   2. 数据库服务是否运行")
    print("   3. 用户名和密码是否正确")
    print("   4. 网络连接是否正常（云数据库）")
    print()
    print("详细配置指南请查看: DATABASE_SETUP_GUIDE.md")
    exit(1)

