import os
import config
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

def test_qwen_api():
    print("-" * 50)
    print("🚀 开始测试阿里云 Qwen API 连接...")
    print("-" * 50)
    
    # 1. 检查配置
    api_key = config.QWEN_API_KEY
    if not api_key:
        print("❌ 错误: 未找到 API Key。请在 project/config.py 中配置 QWEN_API_KEY。")
        return

    print(f"✅ API Key 已配置 (前缀: {api_key[:8]}...)")
    print(f"📡 Base URL: {config.QWEN_BASE_URL}")
    print(f"🤖 模型名称: {config.LLM_MODEL}")

    # 2. 初始化客户端
    try:
        llm = ChatOpenAI(
            model=config.LLM_MODEL,
            temperature=0,
            api_key=api_key,
            base_url=config.QWEN_BASE_URL
        )
        print("✅ 客户端初始化成功")
    except Exception as e:
        print(f"❌ 客户端初始化失败: {e}")
        return

    # 3. 发送测试请求
    print("\n⏳ 正在发送测试请求 (你好, Qwen!)...")
    try:
        response = llm.invoke([HumanMessage(content="你好，请用一句话介绍你自己。")])
        print("\n🎉 测试成功! 来自 Qwen 的回复:")
        print("-" * 50)
        print(response.content)
        print("-" * 50)
    except Exception as e:
        print(f"\n❌ API 调用失败: {e}")
        print("💡 可能原因: API Key 无效、余额不足或网络连接问题。")

if __name__ == "__main__":
    test_qwen_api()
