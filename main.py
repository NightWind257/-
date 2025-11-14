import dashscope

# 配置阿里API密钥
dashscope.api_key = "你的阿里API-KEY"

# 调用qwen-flash
response = dashscope.Generation.call(
    model="qwen-flash",  # Qwen3系列Flash模型
    prompt="写3条实习周报标题",
    temperature=0.3,  # 控制生成随机性
    max_tokens=100
)

print("回复：", response.output.text)