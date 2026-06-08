import requests
import json

# 汇率：1美元 ≈ 7.2 人民币
RATE = 7.2

# DeepSeek 模型价格
PRICE_MAP = {
    "deepseek-chat": {"input": 0.001, "output": 0.002},
    "deepseek-v3": {"input": 0.0005, "output": 0.0015},
    "deepseek-coder": {"input": 0.001, "output": 0.002}
}

def get_multiline_input():
    """
    支持多行输入！
    输入/粘贴完所有内容后，单独一行输入 ==== 再回车即可发送
    """
    print("\n你（可粘贴多行内容，输完后单独一行输入 ==== 并回车）：")
    lines = []
    while True:
        line = input()
        if line.strip() == "====":
            break
        lines.append(line)
    return "\n".join(lines)

def start_ai_chat():
    print("=" * 65)
    print("           🌟 DeepSeek AI 多轮对话工具 🌟")
    print("           ✅ 支持复制粘贴多行文本 ✅")
    print("=" * 65)

    # 1. 输入API Key
    api_key = input("\n请输入你的 DeepSeek API Key：").strip()
    while not api_key:
        print("⚠️ 不能为空，请重新输入！")
        api_key = input("请输入你的 DeepSeek API Key：").strip()

    # 2. 选择模型
    print("\n📌 请选择模型：")
    print("1：deepseek-v4（推荐）")
    print("2：deepseek-v3")
    print("3：deepseek-coder")
    choice = input("输入 1/2/3 并回车：").strip()
    model_map = {"1": "deepseek-chat", "2": "deepseek-v3", "3": "deepseek-coder"}
    model = model_map.get(choice, "deepseek-chat")
    print(f"✅ 已选择模型：{model}")

    # 3. 设置创意程度
    print("\n🎨 创意程度 0.0~2.0（直接回车使用默认 0.7）")
    temp_input = input("请输入数值：").strip()
    temperature = float(temp_input) if temp_input else 0.7
    print(f"✅ 创意程度已设置：{temperature}")

    # 4. 是否显示费用
    show_fee = input("\n是否显示Token消耗和费用？(y/n)：").strip().lower() == "y"

    # 对话上下文（保证多轮连贯）
    messages = []
    url = "https://api.deepseek.com/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    print("\n" + "="*55)
    print("    进入对话模式（输入 quit 退出）")
    print("  输入/粘贴完内容后，单独一行输入 ==== 发送")
    print("="*55)

    while True:
        # ✅ 关键：使用多行输入函数！支持复制粘贴带换行的内容
        user_input = get_multiline_input().strip()
        
        if user_input.lower() == "quit":
            print("\n👋 对话结束！")
            break
        if not user_input:
            print("⚠️ 内容不能为空！")
            continue

        # 加入上下文
        messages.append({"role": "user", "content": user_input})

        data = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "stream": True
        }

        print("\nAI：", end="", flush=True)
        full_response = ""
        prompt_tokens = 0
        completion_tokens = 0

        try:
            with requests.post(url, headers=headers, json=data, stream=True, timeout=120) as resp:
                resp.raise_for_status()
                for line in resp.iter_lines():
                    if not line:
                        continue
                    line_str = line.decode("utf-8").strip()
                    if line_str == "data: [DONE]":
                        break
                    if line_str.startswith("data: "):
                        js = json.loads(line_str[6:])
                        delta = js["choices"][0]["delta"].get("content", "")
                        full_response += delta
                        print(delta, end="", flush=True)

                        usage = js.get("usage", {})
                        prompt_tokens = usage.get("prompt_tokens", 0)
                        completion_tokens = usage.get("completion_tokens", 0)

            # 把AI回答存入上下文
            messages.append({"role": "assistant", "content": full_response})

            # 显示费用
            if show_fee and (prompt_tokens + completion_tokens) > 0:
                p = PRICE_MAP[model]
                cost = (prompt_tokens/1000*p["input"] + completion_tokens/1000*p["output"]) * RATE
                print(f"\n\n📊 本次消耗：输入 {prompt_tokens} | 输出 {completion_tokens} | 费用：{cost:.4f} 元")

        except Exception as e:
            print(f"\n❌ 出错：{str(e)}")

if __name__ == "__main__":
    start_ai_chat()