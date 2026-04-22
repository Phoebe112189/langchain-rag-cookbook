import os
from dotenv import load_dotenv
from zhipuai import ZhipuAI

# 1. 加载 .env 文件中的环境变量
load_dotenv()

# 2. 从环境变量获取 API Key
api_key = os.getenv("ZHIPUAI_API_KEY")

if not api_key:
    print("❌ 错误: 未在 .env 文件中找到 ZHIPUAI_API_KEY")
else:
    try:
        # 3. 初始化客户端
        client = ZhipuAI(api_key=api_key)

        # 4. 发起一个简单的测试请求
        print("正在连接智谱 AI...")
        response = client.chat.completions.create(
            model="glm-4-flash", # 使用最轻量级的模型进行测试
            messages=[
                {"role": "user", "content": "连接测试，请回复：OK"}
            ],
        )
        
        # 5. 打印结果
        res_content = response.choices[0].message.content
        print(f"✅ 连接成功！模型回复: {res_content}")

    except Exception as e:
        print(f"❌ 连接失败，错误信息: {e}")