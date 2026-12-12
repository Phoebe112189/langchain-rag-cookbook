# 🔐 如何配置环境变量

## 📋 文件说明

### 当前项目中的文件：

1. **`.env.example`** 和 **`.env.template`** 
   - 这些是**模板文件**，仅供参考
   - 不要在这些文件中写真实的 API 密钥
   - 它们会被提交到 Git 供其他人参考

2. **`.env`** （需要你创建）
   - 这是**实际使用**的配置文件
   - **在这里写你的真实 API 密钥**
   - 被 `.gitignore` 忽略，不会泄露到 Git

## ✅ 正确的操作步骤

### 方法1：在 Cursor 中创建（推荐）

1. **创建文件**
   - 在左侧文件浏览器中右键点击 `langchain-rag-cookbook` 文件夹
   - 选择 "New File"
   - 输入文件名：`.env`

2. **复制以下内容到 `.env` 文件**：

```bash
# ====================================
# DeepSeek + NVIDIA 嵌入配置
# ====================================

# DeepSeek API 密钥（聊天模型）
# 从 https://platform.deepseek.com/api_keys 获取
DEEPSEEK_API_KEY=sk-在这里填写你的deepseek密钥
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1

# NVIDIA API 密钥（嵌入模型 - NV-Embed-v2）
# 从 https://build.nvidia.com/explore/discover 获取
NVIDIA_API_KEY=nvapi-在这里填写你的nvidia密钥

# PostgreSQL 数据库连接字符串
# 本地：postgresql+psycopg://localhost:5432/rag_db
# 云数据库：postgresql+psycopg://user:password@host:5432/dbname
DATABASE_URL=postgresql+psycopg://localhost:5432/rag_db

# 可选：LangSmith 调试追踪
# LANGCHAIN_TRACING_V2=true
# LANGCHAIN_API_KEY=your-langsmith-api-key
# LANGCHAIN_PROJECT=my-rag-project
```

3. **替换占位符为真实密钥**
   - 把 `sk-在这里填写你的deepseek密钥` 替换为实际的 DeepSeek API Key
   - 把 `nvapi-在这里填写你的nvidia密钥` 替换为实际的 NVIDIA API Key

4. **保存文件**：`Cmd + S` (Mac) 或 `Ctrl + S` (Windows)

### 方法2：使用终端创建

在 Cursor 终端中运行：

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook

# 从模板复制
cp .env.template .env

# 使用编辑器打开
nano .env
# 或
vim .env
# 或
code .env
```

然后修改其中的密钥。

## ⚠️ 重要提醒

### ✅ 正确做法
```
.env                    ← 在这里写真实 API 密钥 ✅
├─ DEEPSEEK_API_KEY=sk-abc123...（真实密钥）
├─ NVIDIA_API_KEY=nvapi-xyz789...（真实密钥）
└─ DATABASE_URL=postgresql+...
```

### ❌ 错误做法
```
.env.example            ← 不要修改这个 ❌
.env.template           ← 不要修改这个 ❌
```

## 🔒 安全说明

### `.env` 文件的安全性

- ✅ `.env` 文件已被 `.gitignore` 忽略
- ✅ 不会被提交到 Git 仓库
- ✅ 真实密钥只存在于你的本地机器

### 验证 `.env` 是否被忽略

运行以下命令确认：

```bash
git status .env
# 如果显示：fatal: pathspec '.env' did not match any files
# 说明文件被正确忽略 ✅
```

## 🧪 验证配置

创建 `.env` 文件后，运行测试：

```bash
# 测试 DeepSeek
python3 test_deepseek.py

# 测试 NVIDIA 嵌入
python3 test_nvidia_embeddings.py
```

## 📝 快速参考

### 获取 API 密钥的链接

1. **DeepSeek**
   - 网址：https://platform.deepseek.com/api_keys
   - 注册后即可生成 API Key

2. **NVIDIA**
   - 网址：https://build.nvidia.com/explore/discover
   - 搜索 "NV-Embed-v2" 并点击 "Get API Key"

3. **PostgreSQL 数据库（可选）**
   - Supabase: https://supabase.com （推荐）
   - Neon: https://neon.tech
   - Railway: https://railway.app

## ❓ 常见问题

### Q: 我应该提交 `.env` 文件到 Git 吗？
**A:** ❌ **绝对不要！** `.env` 包含真实密钥，不应提交。`.gitignore` 已经配置好会自动忽略它。

### Q: `.env.example` 和 `.env.template` 有什么区别？
**A:** 功能相同，都是模板文件。你只需要参考其中一个创建 `.env` 即可。

### Q: 如果我不小心删除了 `.env` 文件怎么办？
**A:** 从 `.env.template` 重新复制一份，再填入你的密钥即可：
```bash
cp .env.template .env
nano .env  # 编辑并填入密钥
```

### Q: 如何检查 `.env` 是否生效？
**A:** 运行测试脚本：
```bash
python3 -c "from dotenv import load_dotenv; import os; load_dotenv(); print('DeepSeek:', 'OK' if os.getenv('DEEPSEEK_API_KEY') else 'Missing')"
```

## 🎯 总结

| 问题 | 答案 |
|------|------|
| **在哪个文件中写真实 API 密钥？** | `.env` （需要自己创建） |
| **`.env.example` 要改吗？** | ❌ 不要改，只是参考 |
| **`.env.template` 要改吗？** | ❌ 不要改，只是参考 |
| **`.env` 会被提交到 Git 吗？** | ❌ 不会，已被忽略 |
| **如何验证配置正确？** | 运行 `test_deepseek.py` |

