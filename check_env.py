"""
检查环境变量配置
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# 尝试加载 .env 文件
env_paths = [
    Path(__file__).parent.parent / ".env",  # 父目录
    Path(__file__).parent / ".env",         # 当前目录
]

print("🔍 检查环境变量配置...")
print()

for env_path in env_paths:
    if env_path.exists():
        print(f"✅ 找到 .env 文件: {env_path}")
        load_dotenv(env_path)
        break
else:
    print("⚠️  未找到 .env 文件，尝试默认位置...")
    load_dotenv()

print()
print("📋 环境变量状态：")
print()

# 检查必需的 API Keys
required_vars = {
    "NVIDIA_API_KEY": "NVIDIA 嵌入模型 API Key",
    "DEEPSEEK_API_KEY": "DeepSeek 聊天模型 API Key",
    "DEEPSEEK_BASE_URL": "DeepSeek Base URL",
    "DATABASE_URL": "PostgreSQL 数据库连接字符串",
}

all_ok = True
for var_name, description in required_vars.items():
    value = os.getenv(var_name)
    if value:
        # 隐藏敏感信息，只显示前几位
        if "KEY" in var_name or "URL" in var_name:
            if "URL" in var_name:
                # URL 显示完整（但隐藏密码部分）
                if "@" in value:
                    parts = value.split("@")
                    if len(parts) == 2:
                        masked = parts[0].split(":")[0] + ":***@" + parts[1]
                    else:
                        masked = value[:20] + "..." if len(value) > 20 else value
                else:
                    masked = value[:30] + "..." if len(value) > 30 else value
            else:
                masked = value[:10] + "..." if len(value) > 10 else value
            print(f"✅ {var_name}: {masked}")
        else:
            print(f"✅ {var_name}: {value}")
    else:
        print(f"❌ {var_name}: 未设置")
        print(f"   {description}")
        all_ok = False

print()
if all_ok:
    print("🎉 所有必需的环境变量都已配置！")
else:
    print("⚠️  请检查缺失的环境变量")
    print()
    print("💡 提示：")
    print("   1. 确保 .env 文件在正确的位置")
    print("   2. 检查 .env 文件中的 API Key 是否正确")
    print("   3. 如果 .env 在父目录，脚本会自动加载")

