# 🗄️ PostgreSQL 数据库配置指南

## 📋 数据库需求说明

### 为什么需要 PostgreSQL？

RAG 系统使用 **pgvector** 扩展来存储和检索文档的嵌入向量：

```
文档 → 分块 → 嵌入向量（1024维）→ 存入 PostgreSQL → 相似度检索
```

### 什么时候需要配置？

| 操作 | 是否需要数据库 |
|------|---------------|
| 测试 DeepSeek API | ❌ 不需要 |
| 测试 NVIDIA 嵌入 | ❌ 不需要 |
| **运行 `ingestion.py`** | ✅ **必须** |
| **启动 `langgraph dev`** | ✅ **必须** |

## 🎯 推荐方案对比

| 方案 | 难度 | 成本 | 配置时间 | 适合场景 |
|------|------|------|----------|----------|
| **Supabase** | ⭐ 简单 | 免费 | 5分钟 | 推荐！最简单 |
| **Neon** | ⭐ 简单 | 免费 | 5分钟 | 备选方案 |
| **Railway** | ⭐⭐ 中等 | $5/月 | 10分钟 | 需要稳定性能 |
| **本地 PostgreSQL** | ⭐⭐⭐ 复杂 | 免费 | 15-30分钟 | 学习/开发用 |

---

## 🚀 方案1：Supabase（推荐）

### 优点
- ✅ 完全免费（500MB 存储 + 2GB 传输）
- ✅ 自带 pgvector 扩展
- ✅ 图形化管理界面
- ✅ 自动备份

### 配置步骤

#### 1. 注册账号
访问：https://supabase.com
- 使用 GitHub 账号登录（最快）
- 或使用邮箱注册

#### 2. 创建项目
1. 点击 "New project"
2. 填写项目信息：
   - **Name**: `rag-project`（随便起名）
   - **Database Password**: 设置一个强密码（记住它！）
   - **Region**: 选择离你最近的区域
     - East Asia (Tokyo) - 日本
     - Southeast Asia (Singapore) - 新加坡
3. 点击 "Create new project"
4. 等待 1-2 分钟创建完成

#### 3. 获取连接字符串

1. 项目创建完成后，点击左侧 **"Database"**
2. 点击 **"Connection string"** 
3. 选择 **"URI"** 标签页
4. 复制连接字符串，格式类似：
   ```
   postgresql://postgres.xxxxx:password@aws-0-region.pooler.supabase.com:6543/postgres
   ```

#### 4. 修改连接字符串格式

⚠️ **重要**：需要修改格式以适配 pgvector

**原始格式：**
```
postgresql://postgres.xxxxx:密码@aws-0-region.pooler.supabase.com:6543/postgres
```

**修改为（添加 `+psycopg`）：**
```
postgresql+psycopg://postgres.xxxxx:密码@aws-0-region.pooler.supabase.com:6543/postgres
```

#### 5. 更新 .env 文件

打开 `.env` 文件，更新：

```bash
DATABASE_URL=postgresql+psycopg://postgres.xxxxx:你的密码@aws-0-region.pooler.supabase.com:6543/postgres
```

#### 6. 启用 pgvector 扩展（重要！）

在 Supabase 控制台：
1. 点击左侧 **"SQL Editor"**
2. 点击 **"New query"**
3. 粘贴以下 SQL：

```sql
-- 启用 pgvector 扩展
CREATE EXTENSION IF NOT EXISTS vector;

-- 验证安装
SELECT * FROM pg_extension WHERE extname = 'vector';
```

4. 点击 **"Run"** 执行
5. 如果看到输出，说明成功！

---

## 🌟 方案2：Neon

### 优点
- ✅ 完全免费（0.5GB 存储）
- ✅ 支持 pgvector
- ✅ 无服务器架构（自动休眠节省资源）

### 配置步骤

#### 1. 注册账号
访问：https://neon.tech
- 使用 GitHub 账号登录
- 或使用邮箱注册

#### 2. 创建项目
1. 点击 "Create a project"
2. 填写：
   - **Project name**: `rag-database`
   - **PostgreSQL version**: 选择最新版本（16）
   - **Region**: 选择离你最近的区域
3. 点击 "Create project"

#### 3. 获取连接字符串
1. 项目创建后会自动显示连接信息
2. 复制 **"Connection string"**
3. 格式类似：
   ```
   postgresql://user:password@ep-xxx.region.aws.neon.tech/neondb
   ```

#### 4. 修改格式
添加 `+psycopg`：
```bash
postgresql+psycopg://user:password@ep-xxx.region.aws.neon.tech/neondb
```

#### 5. 启用 pgvector
在 Neon SQL Editor 中执行：
```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

---

## 💻 方案3：本地 PostgreSQL

### 适合场景
- 学习和开发
- 不依赖网络
- 完全控制

### Mac 配置步骤

#### 1. 安装 PostgreSQL

```bash
# 使用 Homebrew 安装
brew install postgresql@16

# 启动服务
brew services start postgresql@16

# 验证安装
psql --version
```

#### 2. 创建数据库

```bash
# 创建数据库
createdb rag_db

# 连接到数据库
psql rag_db
```

#### 3. 安装 pgvector

在 psql 中执行：

```sql
-- 创建扩展
CREATE EXTENSION IF NOT EXISTS vector;

-- 验证
SELECT * FROM pg_extension WHERE extname = 'vector';

-- 退出
\q
```

#### 4. 配置 .env

```bash
DATABASE_URL=postgresql+psycopg://localhost:5432/rag_db
```

如果有用户名和密码：
```bash
DATABASE_URL=postgresql+psycopg://用户名:密码@localhost:5432/rag_db
```

### Windows 配置步骤

#### 1. 下载并安装
1. 访问：https://www.postgresql.org/download/windows/
2. 下载 PostgreSQL 16 安装器
3. 运行安装，记住设置的密码（postgres 用户密码）

#### 2. 使用 pgAdmin 创建数据库
1. 打开 pgAdmin（安装时自动安装）
2. 连接到本地服务器
3. 右键 "Databases" → "Create" → "Database"
4. 名称：`rag_db`

#### 3. 安装 pgvector
在 pgAdmin 的 SQL 工具中执行：
```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

#### 4. 配置 .env
```bash
DATABASE_URL=postgresql+psycopg://postgres:你的密码@localhost:5432/rag_db
```

---

## ✅ 验证数据库配置

### 方法1：使用 Python 测试

创建测试文件 `test_database.py`：

```python
#!/usr/bin/env python3
import os
from dotenv import load_dotenv
import psycopg

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
print(f"📊 测试数据库连接...")
print(f"连接字符串: {DATABASE_URL[:50]}...")

try:
    # 修改连接字符串格式（去掉 +psycopg）
    conn_str = DATABASE_URL.replace("postgresql+psycopg://", "postgresql://")
    
    # 连接数据库
    with psycopg.connect(conn_str) as conn:
        with conn.cursor() as cur:
            # 测试连接
            cur.execute("SELECT version();")
            version = cur.fetchone()[0]
            print(f"✅ 数据库连接成功！")
            print(f"PostgreSQL 版本: {version.split(',')[0]}")
            
            # 检查 pgvector 扩展
            cur.execute("SELECT * FROM pg_extension WHERE extname = 'vector';")
            result = cur.fetchone()
            if result:
                print(f"✅ pgvector 扩展已安装")
            else:
                print(f"⚠️  pgvector 扩展未安装，请运行:")
                print(f"   CREATE EXTENSION IF NOT EXISTS vector;")
                
except Exception as e:
    print(f"❌ 连接失败: {e}")
    print("\n💡 请检查：")
    print("   1. DATABASE_URL 格式是否正确")
    print("   2. 数据库服务是否运行")
    print("   3. 用户名和密码是否正确")
```

运行测试：
```bash
python3 test_database.py
```

### 方法2：使用 psql 命令行

```bash
# 使用连接字符串连接（去掉 +psycopg 部分）
psql "postgresql://user:password@host:5432/database"

# 在 psql 中执行
\dx vector    # 查看 pgvector 扩展
\l            # 列出所有数据库
\q            # 退出
```

---

## 🔍 连接字符串格式详解

### 通用格式

```
postgresql+psycopg://用户名:密码@主机:端口/数据库名
```

### 各部分说明

| 部分 | 说明 | 示例 |
|------|------|------|
| `postgresql+psycopg://` | 协议（必须加 +psycopg） | 固定格式 |
| `用户名` | 数据库用户 | `postgres` |
| `密码` | 用户密码 | `mypassword123` |
| `主机` | 服务器地址 | `localhost` 或 `db.supabase.co` |
| `端口` | 数据库端口 | `5432`（默认）或 `6543` |
| `数据库名` | 数据库名称 | `rag_db` 或 `postgres` |

### 示例

**本地数据库：**
```bash
postgresql+psycopg://localhost:5432/rag_db
```

**本地带认证：**
```bash
postgresql+psycopg://postgres:mypass@localhost:5432/rag_db
```

**Supabase：**
```bash
postgresql+psycopg://postgres.xxxxx:password@aws-0-region.pooler.supabase.com:6543/postgres
```

**Neon：**
```bash
postgresql+psycopg://user:password@ep-xxx.region.aws.neon.tech/neondb
```

---

## 🐛 常见问题

### 问题1：连接被拒绝

**错误信息：**
```
connection refused
```

**解决方法：**
1. 检查数据库服务是否运行
2. 检查主机地址和端口是否正确
3. 检查防火墙设置

**本地 PostgreSQL：**
```bash
# Mac
brew services list
brew services restart postgresql@16

# 检查端口
lsof -i :5432
```

### 问题2：认证失败

**错误信息：**
```
password authentication failed
```

**解决方法：**
1. 检查用户名和密码是否正确
2. 确认密码中的特殊字符是否需要转义
3. Supabase 检查是否复制了完整密码

### 问题3：pgvector 未安装

**错误信息：**
```
type "vector" does not exist
```

**解决方法：**
连接数据库并执行：
```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

### 问题4：数据库不存在

**错误信息：**
```
database "rag_db" does not exist
```

**解决方法：**
```bash
# 创建数据库
createdb rag_db

# 或在 psql 中
CREATE DATABASE rag_db;
```

---

## 📊 数据库使用量估算

### 存储空间计算

假设处理 100 篇文档：

```
文档数量: 100
平均分块数: 10 块/文档
总块数: 1000

每个块存储：
- 嵌入向量: 1024 维 × 4 字节 = 4KB
- 文本内容: ~2KB
- 元数据: ~1KB
- 总计: ~7KB

总存储: 1000 × 7KB = 7MB
```

### 免费额度充足吗？

| 服务 | 免费存储 | 可存储文档块数 |
|------|----------|---------------|
| Supabase | 500MB | ~70,000 块 |
| Neon | 500MB | ~70,000 块 |

**结论**：对于中小型项目完全够用！

---

## 🎯 推荐配置流程

### 新手推荐（最简单）

```bash
1. 注册 Supabase → 5分钟
2. 创建项目 → 2分钟
3. 复制连接字符串 → 1分钟
4. 启用 pgvector → 1分钟
5. 更新 .env 文件 → 1分钟
━━━━━━━━━━━━━━━━━━━━━━━
总计：10分钟搞定！✅
```

### 开发者推荐（本地开发）

```bash
1. 安装 PostgreSQL → 5分钟
2. 创建数据库 → 2分钟
3. 安装 pgvector → 2分钟
4. 配置 .env → 1分钟
━━━━━━━━━━━━━━━━━━━━━━━
总计：10分钟
```

---

## 📝 配置检查清单

配置完成后，确认以下项目：

- [ ] DATABASE_URL 已添加到 .env 文件
- [ ] 连接字符串包含 `+psycopg`
- [ ] 可以成功连接到数据库
- [ ] pgvector 扩展已安装
- [ ] 测试脚本运行通过

全部打勾后，就可以运行 `ingestion.py` 了！

---

## 🚀 下一步

数据库配置完成后：

```bash
# 1. 测试数据库连接
python3 test_database.py

# 2. 运行数据摄取
python3 rag/ingestion.py

# 3. 启动 RAG 服务
langgraph dev
```

需要帮助？查看 `QUICKSTART_DEEPSEEK.md` 获取完整流程指导。

